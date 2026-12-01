"""Reproduce the Bash and Git exercises in a verified temporary sandbox."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile


def find_bash(git_executable):
    if os.name == 'nt':
        for parent in list(git_executable.parents)[:3]:
            candidate = parent / 'bin' / 'bash.exe'
            if candidate.is_file():
                return candidate
    installed = shutil.which('bash')
    if installed:
        return Path(installed)
    raise SystemExit('Install Bash or Git for Windows before running this check.')


def write_text(path, content):
    path.write_text(content, encoding='utf-8', newline='\n')


def changed_lines(diff):
    return [line for line in diff.splitlines() if line.startswith(('+', '-')) and not line.startswith(('+++', '---'))]


class Sandbox:
    def __init__(self, root, git_executable, bash_executable):
        self.root = root
        self.git_executable = git_executable
        self.bash_executable = bash_executable
        null_config = root / 'empty-config'
        null_config.touch()
        self.template = root / 'empty-template'
        self.template.mkdir()
        self.env = {
            key: value for key, value in os.environ.items()
            if not key.upper().startswith('GIT_')
            and key.upper() not in {'BASH_ENV', 'ENV', 'CDPATH', 'SHELLOPTS', 'BASHOPTS'}
        }
        self.env.update({
            'GIT_CONFIG_NOSYSTEM': '1', 'GIT_CONFIG_GLOBAL': str(null_config),
            'GIT_TERMINAL_PROMPT': '0', 'LC_ALL': 'C',
        })

    def run(self, cwd, arguments, expected=0):
        resolved = cwd.resolve(strict=True)
        if not resolved.is_relative_to(self.root) or not resolved.is_dir():
            raise RuntimeError(f'Working directory is outside the test sandbox: {resolved}')
        result = subprocess.run(
            list(map(str, arguments)), cwd=resolved, env=self.env,
            capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=25,
        )
        assert result.returncode == expected, (arguments, result.returncode, result.stdout, result.stderr)
        return result

    def git(self, cwd, *arguments, expected=0):
        command = [self.git_executable, '-c', 'protocol.allow=never', '-c', 'protocol.file.allow=always', *arguments]
        return self.run(cwd, command, expected).stdout.rstrip('\n')

    def bash(self, cwd, command):
        return self.run(cwd, [self.bash_executable, '--noprofile', '--norc', '-c', command])

    def configure_repo(self, repo):
        self.git(repo, 'config', '--local', 'user.name', 'Atlas fixture')
        self.git(repo, 'config', '--local', 'user.email', 'fixture@example.invalid')
        self.git(repo, 'config', '--local', 'core.autocrlf', 'false')

    def make_repo(self, name):
        repo = self.root / name
        repo.mkdir()
        self.git(repo, 'init', '-b', 'main', f'--template={self.template}')
        self.configure_repo(repo)
        return repo

    def add_commit(self, repo, path, content, message):
        write_text(repo / path, content)
        self.git(repo, 'add', '--', path)
        self.git(repo, 'commit', '-m', message)


git_path = shutil.which('git')
if not git_path:
    raise SystemExit('Install Git before running this check.')
git_executable = Path(git_path).resolve(strict=True)
bash_executable = find_bash(git_executable)
temporary_parent = Path(tempfile.gettempdir()).resolve(strict=True)

with tempfile.TemporaryDirectory(prefix='atlas-command-line-git-', dir=temporary_parent) as temporary:
    root = Path(temporary).resolve(strict=True)
    if root.parent != temporary_parent or not root.name.startswith('atlas-command-line-git-'):
        raise RuntimeError('Unexpected temporary sandbox location.')
    sandbox = Sandbox(root, git_executable, bash_executable)
    git, bash = sandbox.git, sandbox.bash
    git_version = git(root, '--version')
    bash_version = bash(root, 'printf %s "$BASH_VERSION"').stdout
    print(f'Verification: {git_version}; Bash {bash_version}')

    lesson = sandbox.make_repo('lesson')
    name = 'notes draft.txt'
    sandbox.add_commit(lesson, name, 'base\n', 'start draft')
    write_text(lesson / name, 'reviewed\n')
    git(lesson, 'add', '--', name)
    write_text(lesson / name, 'experiment\n')
    assert git(lesson, 'status', '--short').startswith('MM ')
    assert changed_lines(git(lesson, 'diff', '--cached', '--', name)) == ['-base', '+reviewed']
    assert changed_lines(git(lesson, 'diff', '--', name)) == ['-reviewed', '+experiment']
    git(lesson, 'commit', '-m', 'record reviewed draft')
    assert git(lesson, 'show', 'HEAD:notes draft.txt') == 'reviewed'
    assert git(lesson, 'diff', '--cached') == ''
    assert changed_lines(git(lesson, 'diff', '--', name)) == ['-reviewed', '+experiment']
    assert git(lesson, 'status', '--short').startswith(' M ')
    assert bash(lesson, "cat -- 'notes draft.txt'").stdout == 'experiment\n'
    print('Lesson: base -> reviewed staged, reviewed -> experiment unstaged; commit reviewed, worktree experiment')

    shell_work = root / 'shell'
    shell_work.mkdir()
    write_text(shell_work / '-draft note.txt', 'ready\n')
    quote_run = bash(shell_work, r'''
name='-draft note.txt'
show_args() { printf '<%s>\n' "$@"; }
cat -- "$name"
show_args "$name"
show_args $name
''')
    assert quote_run.stdout.splitlines() == ['ready', '<-draft note.txt>', '<-draft>', '<note.txt>']
    assert quote_run.stderr == ''
    print(f'CG-E01: {quote_run.stdout.splitlines()}')

    path_run = bash(shell_work, r'''
mkdir -p 'runs/day one'
cd 'runs/day one' || exit 1
printf '%s\n' 'samples=3' > 'result preview.txt'
printf '%s\n' 'errors=1' >> 'result preview.txt'
pwd
''')
    assert path_run.stdout.rstrip('\n').endswith('/runs/day one')
    result_file = shell_work / 'runs' / 'day one' / 'result preview.txt'
    assert result_file.read_text(encoding='utf-8') == 'samples=3\nerrors=1\n'
    print('CG-E02: runs/day one/result preview.txt contains samples=3 followed by errors=1')

    write_text(shell_work / 'events.txt', 'retry\nok\nretried\nretry\nerror\n')
    pipes = bash(shell_work, r'''
grep -xF -- 'retry' events.txt | wc -l
set +o pipefail
grep -xF -- 'absent' events.txt | wc -l
rc=$?
printf '%s\n' "$rc"
set -o pipefail
grep -xF -- 'absent' events.txt | wc -l
rc=$?
printf '%s\n' "$rc"
''')
    assert pipes.stdout.split() == ['2', '0', '0', '0', '1']
    print('CG-E03: exact count 2; absent counts 0 and 0, statuses 0 and 1')

    streams = bash(shell_work, r'''
probe() { printf '%s\n' data; printf '%s\n' warn >&2; }
probe > normal.txt 2> warnings.txt
cat -- normal.txt warnings.txt
probe > normal.txt
''')
    assert streams.stdout == 'data\nwarn\n' and streams.stderr == 'warn\n'
    assert (shell_work / 'normal.txt').read_text(encoding='utf-8') == 'data\n'
    assert (shell_work / 'warnings.txt').read_text(encoding='utf-8') == 'warn\n'
    print('CG-E04: stdout file data, stderr file warn; unredirected stderr receives warn')

    environment = bash(shell_work, r'''
MODE=slow
MODE=fast bash -c 'printf "%s\n" "$MODE"; exit 7'
rc=$?
printf '%s %s\n' "$MODE" "$rc"
''')
    assert environment.stdout.splitlines() == ['fast', 'slow 7']
    print(f'CG-E05: {environment.stdout.splitlines()}')

    staging = sandbox.make_repo('exercise-06')
    sandbox.add_commit(staging, 'config.txt', 'jobs=2\n', 'start config')
    write_text(staging / 'config.txt', 'jobs=3\n')
    git(staging, 'add', '--', 'config.txt')
    write_text(staging / 'config.txt', 'jobs=5\n')
    assert git(staging, 'status', '--short') == 'MM config.txt'
    assert changed_lines(git(staging, 'diff', '--cached', '--', 'config.txt')) == ['-jobs=2', '+jobs=3']
    assert changed_lines(git(staging, 'diff', '--', 'config.txt')) == ['-jobs=3', '+jobs=5']
    git(staging, 'commit', '-m', 'record selected jobs')
    assert git(staging, 'show', 'HEAD:config.txt') == 'jobs=3'
    print('CG-E06: MM config.txt; staged 2 -> 3, worktree 3 -> 5, committed 3')

    history = sandbox.make_repo('exercise-07')
    sandbox.add_commit(history, 'readings.txt', 'temperature=14\n', 'add readings')
    sandbox.add_commit(history, 'README.md', 'Record temperature\n', 'add instructions')
    sandbox.add_commit(history, 'readings.txt', 'temperature=16\n', 'correct temperature')
    file_history = git(history, 'log', '--format=%s', '--', 'readings.txt').splitlines()
    assert file_history == ['correct temperature', 'add readings']
    assert git(history, 'rev-list', '--count', 'HEAD') == '3'
    assert changed_lines(git(history, 'diff', 'HEAD^', 'HEAD', '--', 'readings.txt')) == ['-temperature=14', '+temperature=16']
    print(f'CG-E07: path-limited messages {file_history}, full history has 3 commits')

    fast_forward = sandbox.make_repo('exercise-08')
    sandbox.add_commit(fast_forward, 'initial.txt', 'begin\n', 'start main')
    git(fast_forward, 'switch', '-c', 'topic')
    sandbox.add_commit(fast_forward, 'topic.txt', 'added\n', 'add topic')
    git(fast_forward, 'switch', 'main')
    assert git(fast_forward, 'rev-list', '--count', 'HEAD') == '1'
    assert not (fast_forward / 'topic.txt').exists()
    git(fast_forward, 'merge', '--ff-only', 'topic')
    main, topic = git(fast_forward, 'rev-parse', 'main', 'topic').splitlines()
    assert main == topic and git(fast_forward, 'rev-list', '--count', 'HEAD') == '2'
    print('CG-E08: main commits 1 -> 2; main and topic share their final tip')

    conflict = sandbox.make_repo('exercise-09')
    sandbox.add_commit(conflict, 'prefs.txt', 'theme=light\n', 'start theme')
    git(conflict, 'branch', 'topic')
    sandbox.add_commit(conflict, 'prefs.txt', 'theme=dark\n', 'set dark')
    git(conflict, 'switch', 'topic')
    sandbox.add_commit(conflict, 'prefs.txt', 'theme=auto\n', 'set auto')
    git(conflict, 'switch', 'main')
    git(conflict, 'merge', 'topic', expected=1)
    assert git(conflict, 'status', '--short') == 'UU prefs.txt'
    contents = (conflict / 'prefs.txt').read_text(encoding='utf-8')
    assert all(part in contents for part in ('<<<<<<<', 'theme=dark', '=======', 'theme=auto', '>>>>>>>'))
    write_text(conflict / 'prefs.txt', 'theme=auto\n')
    git(conflict, 'add', '--', 'prefs.txt')
    assert changed_lines(git(conflict, 'diff', '--cached', '--', 'prefs.txt')) == ['-theme=dark', '+theme=auto']
    git(conflict, 'commit', '-m', 'resolve theme choice')
    assert len(git(conflict, 'show', '-s', '--format=%P', 'HEAD').split()) == 2
    assert git(conflict, 'show', 'HEAD:prefs.txt') == 'theme=auto' and git(conflict, 'status', '--short') == ''
    print('CG-E09: reproduced UU; resolved to theme=auto with two merge parents and clean status')

    unstage = sandbox.make_repo('exercise-10')
    sandbox.add_commit(unstage, 'report.txt', 'count=1\n', 'start report')
    write_text(unstage / 'report.txt', 'count=2\n')
    git(unstage, 'add', '--', 'report.txt')
    assert git(unstage, 'status', '--short') == 'M  report.txt'
    git(unstage, 'restore', '--staged', '--', 'report.txt')
    assert git(unstage, 'status', '--short') == ' M report.txt'
    assert git(unstage, 'diff', '--cached', '--', 'report.txt') == ''
    assert changed_lines(git(unstage, 'diff', '--', 'report.txt')) == ['-count=1', '+count=2']
    assert (unstage / 'report.txt').read_text(encoding='utf-8') == 'count=2\n'
    print('CG-E10: cached difference removed, worktree preserves count=2')

    remote = root / 'test-remote.git'
    clone_a = root / 'clone-a'
    clone_b = root / 'clone-b'
    git(root, 'init', '--bare', '-b', 'main', f'--template={sandbox.template}', remote)
    git(root, 'clone', f'--template={sandbox.template}', remote, clone_a)
    sandbox.configure_repo(clone_a)
    sandbox.add_commit(clone_a, 'shared.txt', 'reading=17\n', 'start readings')
    git(clone_a, 'push', 'origin', 'main')
    git(root, 'clone', f'--template={sandbox.template}', remote, clone_b)
    sandbox.configure_repo(clone_b)
    sandbox.add_commit(clone_a, 'shared.txt', 'reading=19\n', 'record reading')
    git(clone_a, 'push', 'origin', 'main')
    git(clone_b, 'fetch', 'origin')
    assert git(clone_b, 'log', '--format=%s', 'HEAD..origin/main') == 'record reading'
    assert git(clone_b, 'show', 'HEAD:shared.txt') == 'reading=17'
    assert git(clone_b, 'show', 'origin/main:shared.txt') == 'reading=19'
    assert (clone_b / 'shared.txt').read_text(encoding='utf-8') == 'reading=17\n'
    git(clone_b, 'merge', '--ff-only', 'origin/main')
    assert git(clone_b, 'show', 'HEAD:shared.txt') == git(clone_b, 'show', 'origin/main:shared.txt') == 'reading=19'
    assert (clone_b / 'shared.txt').read_text(encoding='utf-8') == 'reading=19\n'
    print('CG-E11: local fetch left reading=17 checked out; fast-forward updated it to reading=19')

    revert = sandbox.make_repo('exercise-12')
    sandbox.add_commit(revert, 'limits.txt', 'limit=4\n', 'add defaults')
    sandbox.add_commit(revert, 'limits.txt', 'limit=9\n', 'set wrong limit')
    old_tip = git(revert, 'rev-parse', 'HEAD')
    assert git(revert, 'status', '--short') == ''
    git(revert, 'revert', '--no-edit', 'HEAD')
    reverted_history = git(revert, 'log', '--reverse', '--format=%s').splitlines()
    assert reverted_history == ['add defaults', 'set wrong limit', 'Revert "set wrong limit"']
    assert git(revert, 'show', f'{old_tip}:limits.txt') == 'limit=9'
    assert git(revert, 'show', 'HEAD:limits.txt') == 'limit=4' and git(revert, 'status', '--short') == ''
    print(f'CG-E12: {reverted_history}, restored limit=4')

    project = sandbox.make_repo('project')
    write_text(project / 'seed data.txt', 'a\nb\n')
    original_script = "printf '%s\\n' 'sample'\n"
    improved_script = "printf 'lines=%s\\n' \"$(wc -l < \"$1\")\"\n"
    write_text(project / 'tool.sh', original_script)
    git(project, 'add', '--', 'seed data.txt', 'tool.sh')
    git(project, 'commit', '-m', 'define sample')
    git(project, 'switch', '-c', 'feature')
    sandbox.add_commit(project, 'tool.sh', improved_script, 'report line count')
    feature_tip = git(project, 'rev-parse', 'HEAD')
    git(project, 'switch', 'main')
    git(project, 'switch', '-c', 'docs')
    sandbox.add_commit(project, 'README.md', 'Shell exercise\n', 'document exercise')
    git(project, 'switch', 'main')
    git(project, 'merge', '--ff-only', 'docs')
    git(project, 'merge', '--no-edit', 'feature')
    assert len(git(project, 'show', '-s', '--format=%P', 'HEAD').split()) == 2
    assert bash(project, "bash tool.sh 'seed data.txt'").stdout == 'lines=2\n'
    git(project, 'revert', '--no-edit', feature_tip)
    assert bash(project, "bash tool.sh 'seed data.txt'").stdout == 'sample\n'
    assert git(project, 'show', 'HEAD:README.md') == 'Shell exercise' and git(project, 'status', '--short') == ''
    print('Project: two-parent merge, quoted data path gives lines=2, revert restores sample and preserves README')
