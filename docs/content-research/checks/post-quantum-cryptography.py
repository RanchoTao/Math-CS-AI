"""Recompute toy distances and sizes from the cited standards' tables."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product


def check(label, result, expected):
    assert result == expected, (label, result, expected)
    print(f'{label}  {result}')


def distance(x, y, q):
    forward = (x - y) % q
    return min(forward, q - forward)


q, centers = 17, (0, 8)


def distances(received):
    return tuple(distance(received, c, q) for c in centers)


def decode(row):
    if row[0] == row[1]:
        return None
    return min(range(len(row)), key=row.__getitem__)


received = [(centers[m] + error) % q for m, error in [(1, -2), (0, -3)]]
check('PQC-example', (distance(*centers, q), received, list(map(distances, received)),
                      [decode(distances(r)) for r in received]), (8, [6, 14], [(6, 2), (3, 6)], [1, 0]))
secret, row, e = (3, 5), (2, 4), -2
dot = sum(u * v for u, v in zip(secret, row))
noisy = (dot + e) % q
symmetric = (noisy - dot + q // 2) % q - q // 2
check('PQC-E01', (dot, dot % q, noisy, symmetric), (26, 9, 7, -2))
rows = [distances(r) for r in (4, 12)]
check('PQC-E02', (rows, list(map(decode, rows))), ([(4, 4), (5, 4)], [None, 1]))
fixtures = [(m, distances((centers[m] + e) % q)) for m, e in product(range(2), range(-3, 4))]
check('PQC-E03', (len(fixtures), sum(decode(row) == m for m, row in fixtures),
                  min(row[1 - m] - row[m] for m, row in fixtures)), (14, 14, 2))

# FIPS 203 §8 Table 3: encapsulation key, ciphertext, shared secret.
kem = {'512': (800, 768, 32), '768': (1184, 1088, 32), '1024': (1568, 1568, 32)}
ek, ct, ss = kem['768']
check('PQC-E04', (ek + ct, ss), (2272, 32))
wire = {name: ek + ct for name, (ek, ct, _) in kem.items()}
fits = [name for name, count in wire.items() if count <= 2300]
check('PQC-E05', (list(wire.values()), fits, [name for name in fits if name in {'768', '1024'}]),
      ([1568, 2272, 3136], ['512', '768'], ['768']))
# FIPS 204 §4 Table 2: public key, signature.
sizes = [pk + 2 * sig for pk, sig in [(1312, 2420), (1952, 3309)]]
check('PQC-E06', (sizes, sizes[1] - sizes[0]), ([6152, 8570], 2418))
# FIPS 205 §11 Table 2: public key, signature.
sizes = [(name, 32 + sig) for name, sig in [('128s', 7856), ('128f', 17088)]]
check('PQC-E07', (sizes, [name for name, size in sizes if size <= 10000]), ([('128s', 7888), ('128f', 17120)], ['128s']))


def leaf(x):
    return sha256(bytes([0]) + x).digest()


def node(left, right):
    return sha256(bytes([1]) + left + right).digest()


a, b, c, d = map(leaf, [b'A', b'B', b'C', b'D'])
ab, cd = node(a, b), node(c, d)
root = node(ab, cd)
check('PQC-E08', (len(d) + len(ab), node(ab, node(c, d)) == root, node(ab, node(c, b)) == root),
      (64, True, False))
encoded = [len(('甲' * count).encode('utf-8')) for count in [85, 86]]
check('PQC-E09', (encoded, [n <= 255 for n in encoded]), ([255, 258], [True, False]))
tag, first, second = b'pqc-demo', bytes(32), bytes([1]) * 32
frame = tag + len(first).to_bytes(2, 'big') + first + len(second).to_bytes(2, 'big') + second
check('PQC-E10', len(frame), 76)
profiles, horizon = [(8, 3), (2, 2)], 10
check('PQC-E11', [duration + migration - horizon for duration, migration in profiles], [1, -6])
counts = [184, 10, 6]
check('PQC-E12', [F(n, sum(counts)) for n in counts], [F(23, 25), F(1, 20), F(3, 100)])
