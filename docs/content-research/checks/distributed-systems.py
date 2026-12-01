"""Verify the original examples with exact, deterministic local event traces."""

from fractions import Fraction as Q
from itertools import combinations, permutations, product


def check(label, got, expected):
    if got != expected:
        raise AssertionError(f"{label}: expected {expected!r}; got {got!r}")
    print(f"{label}: {got}")


def threshold(n):
    return n // 2 + 1


class Elections:
    def __init__(self, members):
        self.members = set(members)
        self.votes = {}
        self.receipts = {}

    def vote(self, term, voter, candidate):
        if voter not in self.members or candidate not in self.members:
            return False
        key = term, voter
        decision = self.votes.setdefault(key, candidate)
        if decision != candidate:
            return False
        self.receipts.setdefault((term, candidate), set()).add(voter)
        return True

    def reboot(self, voter, stable=True):
        if not stable:
            self.votes = {key: value for key, value in self.votes.items() if key[1] != voter}

    def winners(self, term):
        return {candidate for (round_id, candidate), voters in self.receipts.items()
                if round_id == term and len(voters) >= threshold(len(self.members))}


def example(stable):
    election = Elections("ABCDE")
    for voter in "ABC":
        assert election.vote(8, voter, "A")
    # Repeating the same message cannot create a second receipt.
    assert election.vote(8, "B", "A")
    for voter in "DE":
        assert election.vote(8, voter, "D")
    election.reboot("C", stable)
    decision = election.vote(8, "C", "D")
    counts = [len(election.receipts[(8, candidate)]) for candidate in "AD"]
    return counts, decision, election.winners(8)


def legal_history(history):
    # A candidate total order must respect every nonoverlapping operation pair.
    for sequence in permutations(history):
        earlier = [end for _, end, _, _ in sequence]
        if any(later[0] >= their_end for i, later in enumerate(sequence)
               for their_end in earlier[i + 1:]):
            continue
        register = 0
        for _, _, action, value in sequence:
            if action == "write":
                register = value
            elif register != value:
                break
        else:
            return True
    return False


def advance_commit(known_index, leader_term, term_at_index, match_indices):
    direct_commit = [index for index, term in term_at_index.items()
                     if term == leader_term and
                     sum(matched >= index for matched in match_indices) >= threshold(len(match_indices))]
    return max([known_index, *direct_commit])


def advance_applied(state, commit_index, additions):
    value, last = state
    if commit_index < last:
        raise ValueError("Applied position cannot run backwards")
    for index in range(last + 1, commit_index + 1):
        value += additions[index]
    return value, commit_index


def main():
    check("主例：票数、C 接受第二人、获胜集合", example(True), ([3, 2], False, {"A"}))
    pairs = 0
    for n in range(1, 9):
        groups = [set(group) for group in combinations(range(n), threshold(n))]
        for left, right in product(groups, repeat=2):
            assert len(left & right) >= 2*threshold(n) - n >= 1
            pairs += 1
    print(f"推导：大小 1–8 的 {pairs} 个最小多数有序对均相交")

    a, b = [1, 2, 3, 4], [1]
    b.append(max(b[-1], a[2]) + 1)
    b.extend((b[-1] + 1, b[-1] + 2))
    a.append(max(a[-1], b[-1]) + 1)
    check("DS-E01：A 与 B 的事件标号", (a, b), ([1, 2, 3, 4, 7], [1, 4, 5, 6]))
    value_set = 4
    value_added = 4
    stored = {}
    value_dedup = 4
    observed = []
    for identifier in ("job-1", "job-1"):
        value_set = 9
        value_added += 2
        if identifier not in stored:
            value_dedup += 2
            stored[identifier] = value_dedup
        observed.append(stored[identifier])
    check("DS-E02：设置、重复加、去重结果和两次响应", (value_set, value_added, value_dedup, observed),
          (9, 8, 6, [6, 6]))

    write = (1, 2, "write", 7)
    separated_read = (3, 4, "read", 0)
    overlapping_read = (Q(3, 2), 4, "read", 0)
    read_point, write_point = Q(8, 5), Q(9, 5)
    assert overlapping_read[0] <= read_point < write_point <= write[1]
    check("DS-E03：不重叠与重叠的可线性化判定", (legal_history([write, separated_read]),
          legal_history([write, overlapping_read]), (read_point, write_point)), (False, True, (Q(8, 5), Q(9, 5))))
    writes = set("ABC")
    check("DS-E04：3 写 2 读与 3 写 3 读的见证", (writes & set("DE"), writes & set("CDE")), (set(), {"C"}))

    election = Elections("abcdefg")
    for voter in "abcd":
        assert election.vote(3, voter, "a")
    for voter in "efg":
        assert election.vote(3, voter, "e")
    election.reboot("a")
    accepted = election.vote(3, "a", "e")
    check("DS-E05：门槛、e 的票数、a 重启后接受及获胜者",
          (threshold(7), len(election.receipts[(3, "e")]), accepted, election.winners(3)), (4, 3, False, {"a"}))
    groups = [set(group) for group in combinations(range(1, 8), 4)]
    overlaps = [len(x & y) for x, y in product(groups, repeat=2)]
    check("DS-E06：名单、有序对及最小交集", (len(groups), len(overlaps), min(overlaps)), (35, 1225, 1))

    voter_key = (3, 6)
    candidates = [(5, 4), (8, 2), (6, 3), (5, 3)]
    check("DS-E07：按末条任期与索引比较", [(term, index) >= voter_key for index, term in candidates],
          [True, False, True, False])
    logs = {5: 3, 6: 4}
    phase_one = advance_commit(4, 4, logs, [6, 6, 5, 4, 4])
    phase_two = advance_commit(phase_one, 4, logs, [6, 6, 6, 4, 4])
    check("DS-E08：两阶段已知提交索引", (phase_one, phase_two), (4, 6))
    additions = {3: 5, 4: 7}
    committed = advance_applied((10, 2), 3, additions)
    restored = advance_applied(tuple(committed), 3, additions)
    final = advance_applied(restored, 4, additions)
    check("DS-E09：持久状态、重启和下一次提交", (committed, restored, final), ((15, 3), (15, 3), (22, 4)))

    sides = [set("AB"), set("CDE")]
    check("DS-E10：两分区满足确认门槛的条件", [len(side) >= threshold(5) for side in sides], [False, True])
    commands = (lambda x: x+3, lambda x: 2*x, lambda x: x-1)
    traces = []
    for order in ((0, 1, 2), (1, 0, 2)):
        value, trace = 0, []
        for index in order:
            value = commands[index](value)
            trace.append(value)
        traces.append(trace)
    check("DS-E11：同序与交换后的状态", traces, [[3, 6, 5], [0, 3, 2]])
    disrupted = [n >= threshold(5) for n in [2, 3, 1, 4]]
    baseline = [n >= threshold(5) for n in [5]*4]
    check("DS-E12：故障轨迹、故障成功率、正常成功率",
          (disrupted, Q(sum(disrupted), len(disrupted)), Q(sum(baseline), len(baseline))),
          ([False, True, False, True], Q(1, 2), Q(1)))

    check("项目：丢失投票状态双当选的失败检测", example(False), ([3, 3], True, {"A", "D"}))
    check("项目：只观察重复事件且无新提交，绝不再应用",
          advance_applied(advance_applied((10, 2), 3, additions), 3, additions), (15, 3))


if __name__ == "__main__":
    main()
