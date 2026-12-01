"""Run byte, process, pipe, descriptor, linking and interleaving checks."""

from contextlib import ExitStack
from itertools import combinations
from pathlib import Path
import os
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Lock, Thread


BINARY = getattr(os, 'O_BINARY', 0)


def check(label, actual, expected):
    if actual != expected:
        raise AssertionError(f'{label}: expected {expected!r}, got {actual!r}')
    print(f'{label}: {actual}')


def write_all(writer, data):
    position = 0
    while position < len(data):
        try:
            count = writer(data[position:])
        except InterruptedError:
            continue
        if not 0 < count <= len(data) - position:
            raise OSError('invalid or stalled write')
        position += count
    return position


def read_all(reader):
    result = bytearray()
    while True:
        try:
            data = reader()
        except InterruptedError:
            continue
        if not data:
            return bytes(result)
        result.extend(data)


def position(fd):
    return os.lseek(fd, 0, os.SEEK_CUR)


def descriptor_examples(directory):
    story = directory / 'lesson.bin'
    story.write_bytes(b'kiloHOT')
    with ExitStack() as cleanup:
        a = os.open(story, os.O_RDONLY | BINARY)
        cleanup.callback(os.close, a)
        c = os.open(story, os.O_RDONLY | BINARY)
        cleanup.callback(os.close, c)
        b = os.dup(a)
        try:
            first = os.read(a, 2)
            second = os.read(b, 3)
            third = os.read(c, 2)
            located = os.lseek(b, 1, os.SEEK_SET)
            fourth = os.read(a, 2)
            offsets = tuple(map(position, (a, b, c)))
        finally:
            os.close(b)
        check('Lesson | four reads, seek, offsets a/b/c, read after b closed',
              (first, second, third, fourth, located, offsets, os.read(a, 1)),
              (b'ki', b'loH', b'ki', b'il', 1, (3, 3, 2), b'o'))

    story.write_bytes(b'abcdefgh')
    with ExitStack() as cleanup:
        c = os.open(story, os.O_RDONLY | BINARY)
        cleanup.callback(os.close, c)
        a = os.open(story, os.O_RDONLY | BINARY)
        try:
            b = os.dup(a)
            cleanup.callback(os.close, b)
            chunks = (os.read(b, 2), os.read(a, 3), os.read(c, 1))
            offsets = tuple(map(position, (a, b, c)))
        finally:
            os.close(a)
        check('SP-E05 | reads, offsets and surviving duplicate',
              (chunks, offsets, os.read(b, 1)), ((b'ab', b'cde', b'a'), (5, 5, 1), b'f'))


def linking_example(directory):
    compiler = next((candidate for name in ('cc', 'gcc', 'clang')
                     if (candidate := shutil.which(name)) is not None), None)
    check('SP-E03 | arithmetic reference twice(21)', 2 * 21, 42)
    if compiler is None:
        print('SP-E03 | compiler test skipped: no cc, gcc or clang on PATH')
        return
    (directory / 'main.c').write_text(
        '#include <stdio.h>\nunsigned twice(unsigned);\n'
        'int main(void) { printf("%u\\n", twice(21)); return 0; }\n', encoding='utf-8')
    (directory / 'helper.c').write_text(
        'unsigned twice(unsigned n) { return 2*n; }\n', encoding='utf-8')
    for filename in ('main.c', 'helper.c'):
        subprocess.run([compiler, '-std=c11', '-Wall', '-Wextra', '-Werror', '-c', filename],
                       cwd=directory, check=True)
    exe_name = 'demo.exe' if os.name == 'nt' else 'demo'
    incomplete = subprocess.run([compiler, 'main.o', '-o', exe_name],
                                cwd=directory, capture_output=True, check=False)
    assert incomplete.returncode != 0 and b'twice' in incomplete.stderr
    subprocess.run([compiler, 'main.o', 'helper.o', '-o', exe_name], cwd=directory, check=True)
    complete = subprocess.run([str(directory / exe_name)], cwd=directory,
                              capture_output=True, text=True, check=True)
    check('SP-E03 | missing symbol detected, executable stdout',
          (incomplete.returncode != 0, complete.stdout), (True, '42\n'))


def enumerate_interleavings():
    results = []
    for first_thread_slots in combinations(range(4), 2):
        first = iter(('Ar', 'Aw'))
        second = iter(('Br', 'Bw'))
        sequence = [next(first if i in first_thread_slots else second) for i in range(4)]
        shared = 4
        values = {}
        for thread, action in sequence:
            if action == 'r':
                values[thread] = shared
            else:
                shared = values[thread] + (2 if thread == 'A' else 3)
        results.append((sequence, shared))
    return results


def copy_project(input_path, output_path, chunk_size=3, write_operation=os.write):
    count = 0
    reads = 0
    writes = 0
    with ExitStack() as cleanup:
        src = os.open(input_path, os.O_RDONLY | BINARY)
        cleanup.callback(os.close, src)
        dst = os.open(output_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | BINARY, 0o600)
        cleanup.callback(os.close, dst)

        def counted_writer(chunk):
            nonlocal writes
            writes += 1
            return write_operation(dst, chunk)

        while True:
            reads += 1
            try:
                data = os.read(src, chunk_size)
            except InterruptedError:
                continue
            if not data:
                return count, reads, writes
            count += write_all(counted_writer, data)


def main():
    with TemporaryDirectory() as directory_path:
        directory = Path(directory_path)
        descriptor_examples(directory)
        linking_example(directory)

        little_bytes = (0x0A12B4C6).to_bytes(4, 'little')
        check('SP-E01 | little-endian bytes and big-endian read',
              (little_bytes.hex(' '), hex(int.from_bytes(little_bytes, 'big'))),
              ('c6 b4 12 0a', '0xc6b4120a'))

        static_count = 2
        local = 5
        allocated = [9]
        allocated.clear()  # A simulation of the allocated object's lifetime.
        check('SP-E02 | computed result, simulated allocated value freed',
              (local + static_count, len(allocated)), (7, 0))

        responses = iter((2, 1, 3))
        requests = []
        offsets = []

        def simulated_writer(chunk):
            requests.append(chunk)
            count = next(responses)
            offsets.append((offsets[-1] if offsets else 0) + count)
            return count

        check('SP-E04 | total, writes and offsets',
              (write_all(simulated_writer, b'ABCDEF'), requests, offsets),
              (6, [b'ABCDEF', b'CDEF', b'DEF'], [2, 3, 6]))
        try:
            write_all(lambda _: 0, b'!')
        except OSError:
            print('SP-E04 | zero progress rejected')
        else:
            raise AssertionError('write_all accepted zero progress')

        if hasattr(os, 'fork'):
            parent_value = 4
            pid = os.fork()
            if pid == 0:
                os._exit(parent_value + 3)
            waited_pid, status = os.waitpid(pid, 0)
            assert waited_pid == pid and os.WIFEXITED(status)
            check('SP-E06 | POSIX parent variable and child exit',
                  (parent_value, os.WEXITSTATUS(status)), (4, 7))
        else:
            parent_value = 4
            child = subprocess.run([sys.executable, '-c', 'raise SystemExit(4 + 3)'],
                                   timeout=10, check=False)
            check('SP-E06 | portable child exit check, parent and child values',
                  (parent_value, child.returncode), (4, 7))

        r, w = os.pipe()
        try:
            try:
                assert os.write(w, b'kiw') == 3
            finally:
                os.close(w)
            reads = (os.read(r, 2), os.read(r, 2), os.read(r, 2))
        finally:
            os.close(r)
        check('SP-E07 | two-byte pipe reads and EOF', reads, (b'ki', b'w', b''))

        traces = enumerate_interleavings()
        check('SP-E08 | outcomes and multiset across six interleavings',
              (sorted({value for _, value in traces}), sorted(value for _, value in traces)),
              ([6, 7, 9], [6, 6, 7, 7, 9, 9]))
        print('SP-E08 | traces:', traces)

        counters = [0, 0]
        lock = Lock()
        shared = 4

        def increment(index):
            nonlocal shared
            for _ in range(37):
                with lock:
                    before = shared
                    shared = before + 1
                    counters[index] += 1

        threads = [Thread(target=increment, args=(index,)) for index in range(2)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        check('SP-E09 | per-thread counts and final locked result', (counters, shared), ([37, 37], 78))

        offsets = [1000 + index*4 for index in (0, 2, 4)]
        check('SP-E10 | addresses and in-array status',
              (offsets, [1000 <= offset < 1016 for offset in offsets]),
              ([1000, 1008, 1016], [True, True, False]))

        reads = iter((b'Q', InterruptedError('interrupted'), b'RS', b''))
        attempts = []

        def simulated_reader():
            response = next(reads)
            attempts.append(response)
            if isinstance(response, Exception):
                raise response
            return response

        check('SP-E11 | retried read stream and actual attempts',
              (read_all(simulated_reader), len(attempts)), (b'QRS', 4))

        def unavailable_reader():
            raise PermissionError('deliberate test')

        try:
            read_all(unavailable_reader)
        except PermissionError:
            print('SP-E11 | unrelated errors propagate')
        else:
            raise AssertionError('read_all swallowed a permission error')

        child_program = (
            'import sys\n'
            'values = sys.argv[1:]\n'
            'if len(values) != 1 or len(values[0]) < 3:\n'
            '    raise SystemExit(2)\n'
            'print(len(values[0]))\n'
        )
        cases = []
        for argv in (['ki'], ['iris'], []):
            proc = subprocess.run([sys.executable, '-c', child_program, *argv], capture_output=True,
                                  text=True, timeout=10, check=False)
            cases.append((proc.returncode, proc.stdout))
        check('SP-E12 | three child return codes and outputs', cases, [(2, ''), (0, '4\n'), (2, '')])

        for index, data in enumerate((b'', b'\0\xff', b'a\0bcdefg')):
            src = directory / f'input-{index}.bin'
            dst = directory / f'output-{index}.bin'
            src.write_bytes(data)
            expected_chunks = (len(data) + 2) // 3
            check(f'Project | exact binary copy {index}, byte/read/write counts',
                  (copy_project(src, dst), dst.read_bytes()),
                  ((len(data), expected_chunks + 1, expected_chunks), data))

        def forced_write_error(fd, data):
            raise PermissionError('deliberate test')

        failed = directory / 'failed.bin'
        try:
            copy_project(src, failed, write_operation=forced_write_error)
        except PermissionError:
            check('Project | write error propagated, no bytes accepted', failed.read_bytes(), b'')
        else:
            raise AssertionError('copy_project swallowed a write error')

    print('PASS: lesson, all 12 exercises and copy project')


if __name__ == '__main__':
    main()
