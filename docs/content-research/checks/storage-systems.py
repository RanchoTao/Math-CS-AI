"""Recompute the storage example and ST exercises with an in-memory block model."""

from collections import Counter
from dataclasses import dataclass, field
from fractions import Fraction as Q
from itertools import combinations
from zlib import crc32


OLD = {"D": "", "I": 0, "M": 0}
NEW = {"D": "tile", "I": 1, "M": 1}
LOGGED = ("log D", "log I", "log M", "commit", "home D", "home I", "home M", "clear")
INSTALL = ("home D", "home I", "home M", "clear")


def check(label, value, expected):
    assert value == expected, (label, value, expected)
    print(f"{label}: {value}")


@dataclass
class Device:
    home: dict = field(default_factory=lambda: OLD.copy())
    log: dict = field(default_factory=dict)
    marked: bool = False

    def update(self, command):
        target, _, block = command.partition(" ")
        if target == "log":
            assert not self.marked
            self.log[block] = NEW[block]
        elif target == "commit":
            assert self.log == NEW
            self.marked = True
        elif target == "home":
            assert self.marked
            self.home[block] = self.log[block]
        elif target == "clear":
            assert self.home == NEW
            self.marked = False
        else:
            raise ValueError(command)

    def apply(self, commands):
        for command in commands:
            self.update(command)

    def recover(self):
        # Only stable state is modeled, so a restart preserves this object's fields.
        if self.marked:
            self.apply(INSTALL)
        return classify(self.home)


def classify(home):
    if home == OLD:
        return "old"
    if home == NEW:
        return "new"
    return "mixed"


def byte_read(offset, count, block_size, mapping):
    stop = offset + count
    while offset < stop:
        logical, local = divmod(offset, block_size)
        end = min(block_size, local + stop - offset)
        yield (mapping[logical], local, end)
        offset += end - local


def lookup(path, directories):
    inode = 2
    visited = [inode]
    for name in path.strip("/").split("/"):
        if inode not in directories:
            return "not a directory", visited, name
        if name not in directories[inode]:
            return "missing entry", visited, name
        inode = directories[inode][name]
        visited.append(inode)
    return "ok", visited, inode


def main():
    logged_results = []
    for k in range(len(LOGGED) + 1):
        device = Device()
        device.apply(LOGGED[:k])
        before = tuple(device.home.values())
        marked = device.marked
        result = device.recover()
        assert result == ("old" if k < 4 else "new")
        assert device.recover() == result
        print(f"Example cut {k}: home={before}, committed={marked}, recovered={result}")
        logged_results.append(result)
    check("Example cut counts", Counter(logged_results), {"old": 4, "new": 5})

    byte_ranges = list(byte_read(4093, 4103, 4096, (7, 21, 22)))
    check("ST-E01 physical ranges and bytes",
          (byte_ranges, sum(end - start for _, start, end in byte_ranges)),
          ([(7, 4093, 4096), (21, 0, 4096), (22, 0, 4)], 4103))

    directory = {2: {"lab": 11}, 11: {"run": 38}, 38: {"a.dat": 57}}
    queries = ("/lab/run/a.dat", "/lab/run/missing", "/lab/run/a.dat/x")
    check("ST-E02 path outcomes",
          [lookup(path, directory) for path in queries],
          [("ok", [2, 11, 38, 57], 57), ("missing entry", [2, 11, 38], "missing"),
           ("not a directory", [2, 11, 38, 57], "x")])

    per_block = Q("0.04")
    sequential = 2 + 8 * per_block
    split = sum(2 + per_block for _ in range(8))
    check("ST-E03 elapsed ms and ratio", (sequential, split, split / sequential),
          (Q("2.32"), Q("16.32"), Q(204, 29)))

    outcomes = []
    for k in (2, 4, 6, 8):
        device = Device()
        device.apply(LOGGED[:k])
        outcomes.append((tuple(device.home.values()), device.marked, device.recover()))
    check("ST-E04 prior states, replay decisions and recovered classification", outcomes,
          [(("", 0, 0), False, "old"), (("", 0, 0), True, "new"),
           (("tile", 1, 0), True, "new"), (("tile", 1, 1), False, "new")])

    def transaction_actions(nblocks):
        return ["log"] * nblocks + ["commit"] + ["home"] * nblocks + ["clear"]

    combined = len(transaction_actions(4))
    separate = sum(len(transaction_actions(1)) for _ in range(4))
    check("ST-E05 grouped and separated write counts", (combined, separate), (10, 16))

    overwritten, incremented = [10], [10]
    for _ in range(2):
        overwritten.append(13)
        incremented.append(incremented[-1]+3)
    check("ST-E06 repeated fixed and relative paths",
          (overwritten, incremented), ([10, 13, 13], [10, 13, 16]))

    scanned = 2 * 8
    copied = len([*range(2), *range(5)])
    gained = scanned - copied
    actual_device_writes = copied + gained
    check("ST-E07 reads, re-writes, new writes, write ratio and total I/O ratio",
          (scanned, copied, gained, Q(actual_device_writes, gained),
           Q(scanned + actual_device_writes, gained)),
          (16, 7, 9, Q(16, 9), Q(32, 9)))

    index = {("A", 0): 44, ("A", 1): 37, ("B", 0): 42}
    summary = ((35, ("A", 0)), (37, ("A", 1)), (41, ("B", 0)),
               (42, ("B", 0)), (43, ("B", 1)))
    live = [address for address, key in summary if index.get(key) == address]
    check("ST-E08 live addresses and fraction", (live, Q(len(live), len(summary))),
          ([37, 42], Q(2, 5)))

    pairs = (("D0", "D1"), ("D2", "D3"))
    failures = list(combinations([disk for pair in pairs for disk in pair], 2))
    survives = [loss for loss in failures
                if all(set(pair) - set(loss) for pair in pairs)]
    check("ST-E09 usable TiB, block positions and surviving pairs",
          (sum(2 for _ in pairs), tuple((disk, 11//2) for disk in pairs[11 % 2]),
           len(failures), len(survives)),
          (4, (("D2", 5), ("D3", 5)), 6, 4))
    print("ST-E09 surviving pair list:", survives)

    chunks = [min(64, 150 - start) for start in range(0, 150, 64)]
    rack_set = {"rack1", "rack2", "rack3"}
    layout = [rack_set.copy() for _ in chunks]
    readable = {rack: [len(copies - {rack}) for copies in layout] for rack in sorted(rack_set)}
    check("ST-E10 chunk MiB, replicated MiB and per-rack-loss counts",
          (chunks, sum(size * len(copies) for size, copies in zip(chunks, layout, strict=True)), readable),
          ([64, 64, 22], 450, {rack: [2, 2, 2] for rack in rack_set}))

    v4, v3 = b"scene-4", b"scene-3"
    replicas = {"A": (4, b"scEne-4", crc32(v4)),
                "B": (3, v3, crc32(v3)),
                "C": (4, v4, crc32(v4))}
    readable = [ch for ch, (ver, content, recorded) in replicas.items()
                if ver == 4 and crc32(content) == recorded]
    check("ST-E11 CRC validity, read source and two-confirmation threshold",
          ({ch: crc32(content) == recorded for ch, (_, content, recorded) in replicas.items()},
           readable, len(readable) >= 2),
          ({"A": False, "B": True, "C": True}, ["C"], False))

    direct = OLD.copy()
    direct_results = [classify(direct)]
    for name, value in NEW.items():
        direct[name] = value
        direct_results.append(classify(direct))
    resumed = []
    for k in range(4, 8):
        for n in range(len(INSTALL) + 1):
            device = Device()
            device.apply(LOGGED[:k])
            device.apply(INSTALL[:n])
            resumed.append(device.recover())
    check("ST-E12 direct cuts, logged cuts and second cuts",
          (Counter(direct_results), Counter(logged_results), Counter(resumed)),
          ({"old": 1, "mixed": 2, "new": 1}, {"old": 4, "new": 5}, {"new": 20}))


if __name__ == "__main__":
    main()
