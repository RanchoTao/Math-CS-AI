"""Recalculate all networking examples on synthetic input without network access."""

from fractions import Fraction
from heapq import heappop, heappush
from ipaddress import ip_address, ip_network
from itertools import product


def link_schedule(arrivals, send_time, propagation):
    available = 0
    starts, ready, waits = [], [], []
    for arrival in arrivals:
        start = max(arrival, available)
        available = start + send_time
        starts.append(start)
        ready.append(available + propagation)
        waits.append(start - arrival)
    return starts, ready, waits


def switching_trace(ports, frames):
    learned = {}
    egress = []
    for entry, source, destination in frames:
        learned[source] = entry
        if destination not in learned:
            egress.append([port for port in ports if port != entry])
        else:
            target = learned[destination]
            egress.append([] if target == entry else [target])
    return egress, learned


def longest_prefix(destination, table):
    address = ip_address(destination)
    hits = [(network.prefixlen, label) for network, label in table if address in network]
    return max(hits)[1] if hits else None


def shortest_path(edges, source, target):
    adjacency = {}
    for left, right, cost in edges:
        adjacency.setdefault(left, []).append((right, cost))
        adjacency.setdefault(right, []).append((left, cost))
    settled = set()
    work = [(0, (source,))]
    while work:
        cost, path = heappop(work)
        node = path[-1]
        if node in settled:
            continue
        if node == target:
            return cost, path
        settled.add(node)
        for neighbor, weight in adjacency[node]:
            if neighbor not in settled:
                heappush(work, (cost + weight, path + (neighbor,)))
    return None


def decode_chunks(chunks):
    buffer = b""
    deliveries = []
    leftover = []
    for chunk in chunks:
        buffer += chunk
        new_messages = []
        while buffer and len(buffer) >= 1 + buffer[0]:
            end = 1 + buffer[0]
            new_messages.append(buffer[1:end])
            buffer = buffer[end:]
        deliveries.append(new_messages)
        leftover.append(buffer)
    return deliveries, leftover


def ack_trace(first, segments):
    pending = set()
    acknowledgments = []
    delivered = []
    for left, right in segments:
        pending.update(range(max(left, first), right))
        while first in pending:
            pending.remove(first)
            delivered.append(first)
            first += 1
        acknowledgments.append(first)
    return acknowledgments, delivered


def aimd(start, congestion):
    window = start
    trace = []
    for signal in congestion:
        window = max(1, window // 2) if signal else window + 1
        trace.append(window)
    return trace


def main():
    cases = 0
    for s1, s2, d1, d2 in product(range(1, 7), range(1, 7), range(4), range(4)):
        _, at_hop, _ = link_schedule([0] * 8, s1, d1)
        _, at_end, _ = link_schedule(at_hop, s2, d2)
        expected = [s1 + s2 + d1 + d2 + k * max(s1, s2) for k in range(8)]
        assert at_end == expected
        cases += 1
    assert cases == 576
    print("lesson derivation:", cases, "combinations")

    length = 8 * 1200
    s1 = Fraction(1000 * length, 12 * 10**6)
    s2 = Fraction(1000 * length, 6 * 10**6)
    assert (length, s1, s2) == (9600, Fraction("0.8"), Fraction("1.6"))
    _, at_hop, _ = link_schedule([0, 0], s1, 3)
    starts, at_end, waits = link_schedule(at_hop, s2, 5)
    assert at_hop == list(map(Fraction, ("3.8", "4.6")))
    assert starts == list(map(Fraction, ("3.8", "5.4")))
    assert at_end == list(map(Fraction, ("10.4", "12")))
    assert waits == [0, Fraction("0.8")]
    print("lesson example (arrival, start, destination, queue), ms:",
          [tuple(float(value) for value in row) for row in zip(at_hop, starts, at_end, waits)])

    data_bytes = 850
    tcp_bytes = data_bytes + 20
    ip_bytes = tcp_bytes + 20
    frame_bytes = 14 + ip_bytes + 4
    fraction = Fraction(data_bytes, frame_bytes)
    assert (tcp_bytes, ip_bytes, frame_bytes, fraction) == (870, 890, 908, Fraction(425, 454))
    print("CN-E01 (TCP, IP, frame, payload ratio):", tcp_bytes, ip_bytes, frame_bytes, fraction)

    frames = [(1, "A", "C"), (3, "C", "A"), (2, "B", "C")]
    egress, learned = switching_trace(range(1, 5), frames)
    assert egress == [[2, 3, 4], [1], [3]] and learned == {"A": 1, "B": 2, "C": 3}
    print("CN-E02:", egress, learned)

    a, b = map(ip_address, ("192.0.2.10", "198.51.100.20"))
    gateway_near = ip_address("192.0.2.1")
    gateway_far = ip_address("198.51.100.1")
    near, far = map(ip_network, ("192.0.2.0/24", "198.51.100.0/24"))
    assert a in near and gateway_near in near and b not in near
    assert b in far and gateway_far in far
    h1 = b if b in near else gateway_near
    h2 = b if b in far else None
    mac = {a: "MA", gateway_near: "MR1", gateway_far: "MR2", b: "MB"}
    rows = [(str(h1), mac[a], mac[h1], str(a), str(b), 7),
            (str(h2), mac[gateway_far], mac[h2], str(a), str(b), 7 - 1)]
    assert rows == [
        ("192.0.2.1", "MA", "MR1", "192.0.2.10", "198.51.100.20", 7),
        ("198.51.100.20", "MR2", "MB", "192.0.2.10", "198.51.100.20", 6),
    ]
    print("CN-E03 (ARP target, source/destination MAC, source/destination IP, TTL):", rows)

    table = [(ip_network(prefix), label) for prefix, label in [
        ("0.0.0.0/0", "D"), ("203.0.113.0/24", "A"),
        ("203.0.113.128/25", "B"), ("203.0.113.192/26", "C"),
    ]]
    inputs = ["203.0.113.95", "203.0.113.150", "203.0.113.193", "198.51.100.8"]
    chosen = [longest_prefix(address, table) for address in inputs]
    assert chosen == ["A", "B", "C", "D"]
    assert chosen == [longest_prefix(address, table[::-1]) for address in inputs]
    missing = longest_prefix(inputs[-1], table[1:])
    assert missing is None
    assert sum(ip_address(inputs[2]) in network for network, _ in table) == 4
    print("CN-E04:", chosen, "without default:", missing)

    edges = [("S", "A", 2), ("A", "B", 1), ("S", "B", 5), ("A", "T", 7)]
    routes = [shortest_path(edges + [("B", "T", weight)], "S", "T") for weight in (3, 9)]
    assert routes == [(6, ("S", "A", "B", "T")), (9, ("S", "A", "T"))]
    print("CN-E05:", routes)

    _, upstream, _ = link_schedule([0, 0, 0], 1, 2)
    original = link_schedule(upstream, 3, 1)
    _, swapped_upstream, _ = link_schedule([0, 0, 0], 3, 2)
    swapped = link_schedule(swapped_upstream, 1, 1)
    assert upstream == [3, 4, 5] and swapped_upstream == [5, 8, 11]
    assert original == ([3, 6, 9], [7, 10, 13], [0, 2, 4])
    assert swapped == ([5, 8, 11], [7, 10, 13], [0, 0, 0])
    print("CN-E06 (link 2 starts, destination arrivals, link 2 waits):", original, swapped)

    chunks = [bytes.fromhex(value) for value in ("03 63", "61 74 02", "6f 78")]
    messages, leftover = decode_chunks(chunks)
    assert messages == [[], [b"cat"], [b"ox"]] and leftover == [b"\x03c", b"\x02", b""]
    complete = b"".join(chunks)
    for cuts in product((False, True), repeat=len(complete) - 1):
        boundaries = [0] + [i for i, cut in enumerate(cuts, 1) if cut] + [len(complete)]
        split = [complete[i:j] for i, j in zip(boundaries, boundaries[1:])]
        got, left = decode_chunks(split)
        assert [item for part in got for item in part] == [b"cat", b"ox"] and not left[-1]
    print("CN-E07:", messages, "leftover", leftover)

    isn_a, isn_b = 700, 5000
    seq_a, seq_b = isn_a + 1, isn_b + 1
    handshake = [("A->B", "SYN", isn_a, None), ("B->A", "SYN+ACK", isn_b, seq_a),
                 ("A->B", "ACK", seq_a, seq_b)]
    assert handshake == [("A->B", "SYN", 700, None), ("B->A", "SYN+ACK", 5000, 701),
                         ("A->B", "ACK", 701, 5001)]
    print("CN-E08:", handshake, "first data", seq_a, seq_b)

    segments = [(1001, 1101), (1101, 1201), (1201, 1301)]
    order = [segments[index] for index in (1, 2, 0, 1)]
    acks, delivered = ack_trace(1001, order)
    first_unacked = next(pair for pair in segments if pair[1] > acks[1])
    assert acks == [1001, 1001, 1301, 1301]
    assert delivered == list(range(1001, 1301)) and first_unacked == (1001, 1101)
    print("CN-E09:", acks, "first unacknowledged interval at timeout", first_unacked)

    states = [(4800, 3200, 2000), (2600, 3200, 2000 - 1000), (2600, 600, 1000)]
    available = [max(0, min(rwnd, cwnd) - flight) for rwnd, cwnd, flight in states]
    assert available == [1200, 1600, 0]
    print("CN-E10:", available)

    mixed = aimd(4, [False, False, True, False, True])
    congested = aimd(4, [True] * 4)
    assert mixed == [5, 6, 3, 4, 2] and congested == [2, 1, 1, 1]
    print("CN-E11:", mixed, congested)

    capacity, rtt = 40 * 10**6, Fraction(30, 1000)
    required = capacity * rtt / 8
    throughput = [min(capacity, 8 * window / rtt) for window in (90000, 60000, 180000)]
    assert required == 150000 and throughput == [24 * 10**6, 16 * 10**6, 40 * 10**6]
    print("CN-E12 (throughputs Mbit/s, minimum window bytes):",
          [int(rate / 10**6) for rate in throughput], required)
    print("PASS: lesson and all 12 exercise checks")


if __name__ == "__main__":
    main()
