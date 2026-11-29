"""Recompute the original information retrieval exercises from invented examples."""

from collections import Counter, defaultdict
from fractions import Fraction
from math import isclose, log, log2, sqrt
from statistics import mean


def show(label, value):
    print(f"{label}: {value}")


documents = {
    1: "fossil shell shell".split(),
    2: "fossil shell scan archive archive".split(),
    3: "meteor scan archive".split(),
    4: "shell catalog".split(),
    5: "fossil fossil catalog".split(),
}


def build_postings(corpus):
    terms = defaultdict(lambda: defaultdict(list))
    for doc_id in sorted(corpus):
        for position, token in enumerate(corpus[doc_id]):
            terms[token][doc_id].append(position)
    return {term: dict(entries) for term, entries in terms.items()}


def intersect(left, right):
    i = j = 0
    ids, compared = [], []
    while i < len(left) and j < len(right):
        a, b = left[i], right[j]
        compared.append((a, b))
        if a == b:
            ids.append(a)
            i += 1
            j += 1
        elif a < b:
            i += 1
        else:
            j += 1
    return ids, compared


def phrase(postings, words):
    by_term = [postings.get(word, {}) for word in words]
    candidates = list(by_term[0])
    for entries in by_term[1:]:
        candidates, _ = intersect(candidates, list(entries))
    return [
        doc for doc in candidates
        if any(all(start + i in entries[doc] for i, entries in enumerate(by_term))
               for start in by_term[0][doc])
    ]


def bm25_core(count, length, average, k1, b):
    a = k1 * (1 - b + b * length / average)
    return (k1 + 1) * count / (count + a)


def inverse_df_ratio(n, df):
    return 1 + Fraction(2 * (n - df) + 1, 2 * df + 1)


def order(scores):
    return sorted(scores, key=lambda doc: (-scores[doc], doc))


def bm25_from_postings(query, postings, lengths, average, k1, b):
    scores = defaultdict(float)
    for word in sorted(set(query)):
        entries = postings.get(word)
        if not entries:
            continue
        idf = log(inverse_df_ratio(len(lengths), len(entries)))
        for doc, positions in entries.items():
            scores[doc] += idf * bm25_core(len(positions), lengths[doc], average, k1, b)
    return dict(scores)


def brute_force_bm25(query, corpus, average, k1, b):
    scores = {}
    for doc_id, tokens in corpus.items():
        counts = Counter(tokens)
        terms = sorted(counts.keys() & set(query))
        if terms:
            scores[doc_id] = sum(
                log(inverse_df_ratio(len(corpus), sum(word in doc for doc in corpus.values())))
                * bm25_core(counts[word], len(tokens), average, k1, b)
                for word in terms
            )
    return scores


def dot(a, b):
    if len(a) != len(b):
        raise ValueError("vector dimensions must match")
    return sum(x * y for x, y in zip(a, b))


def cosine(q, v):
    q_norm, v_norm = dot(q, q), dot(v, v)
    if not q_norm or not v_norm:
        raise ValueError("cosine requires nonzero vectors")
    return dot(q, v) / sqrt(q_norm * v_norm)


def precision_recall(retrieved, relevant, cutoff):
    hits = len(set(retrieved[:cutoff]) & relevant)
    return Fraction(hits, cutoff), Fraction(hits, len(relevant))


def average_precision(results, relevant):
    prefix_hits = 0
    contributions = []
    for i, doc in enumerate(results, 1):
        if doc in relevant:
            prefix_hits += 1
            contributions.append(Fraction(prefix_hits, i))
    return sum(contributions) / len(relevant), contributions


def dcg(grades, cutoff):
    return sum(gain / log2(i + 1) for i, gain in enumerate(grades[:cutoff], 1))


postings = build_postings(documents)
lengths = {doc: len(tokens) for doc, tokens in documents.items()}
avg = Fraction(sum(lengths.values()), len(lengths))
k1, b = Fraction(1), Fraction(1, 2)
query = ("fossil", "shell")
assert list(lengths.values()) == [3, 5, 3, 2, 3] and avg == Fraction(16, 5)
assert [len(postings[word]) for word in query] == [3, 3]
assert inverse_df_ratio(len(documents), 3) == Fraction(12, 7)
consts = [1 - b + b * length / avg for length in (3, 5, 2)]
assert consts == [Fraction(31, 32), Fraction(41, 32), Fraction(13, 16)]
coefficients = {
    doc: sum(bm25_core(tokens.count(word), lengths[doc], avg, k1, b) for word in query)
    for doc, tokens in documents.items()
}
assert coefficients == {1: Fraction(64, 63) + Fraction(128, 95), 2: Fraction(128, 73),
                        3: 0, 4: Fraction(32, 29), 5: Fraction(128, 95)}
scores = bm25_from_postings(query, postings, lengths, avg, k1, b)
assert scores == brute_force_bm25(query, documents, avg, k1, b)
assert order(scores) == [1, 2, 5, 4]
assert scores == bm25_from_postings(("fossil", "fossil", "shell", "none"), postings, lengths, avg, k1, b)
for doc, score in scores.items():
    assert isclose(score, float(coefficients[doc]) * log(Fraction(12, 7)))
show("worked BM25 corpus mean, shared IDF argument, coefficients, ranking",
     (avg, Fraction(12, 7), coefficients, order(scores)))

increments = [bm25_core(f + 1, 3, avg, k1, b) - bm25_core(f, 3, avg, k1, b) for f in range(10)]
assert all(a > b > 0 for a, b in zip(increments, increments[1:]))
a = consts[0]
assert increments == [(k1 + 1) * a / ((f + a) * (f + 1 + a)) for f in range(10)]
show("derivation exact first and tenth term-frequency gains", (increments[0], increments[-1]))

assert postings["shell"] == {1: [1, 2], 2: [1], 4: [0]}
assert postings["archive"] == {2: [3, 4], 3: [2]}
hits, _ = intersect(list(postings["shell"]), list(postings["archive"]))
frequencies = [len(positions) for positions in postings["shell"].values()]
assert hits == [2] and frequencies == [2, 1, 1]
show("IR-E01 positional lists, term frequencies, AND", (postings["shell"], postings["archive"], frequencies, hits))

hits, steps = intersect([1, 4, 5, 9], [2, 4, 8, 9, 12])
assert hits == [4, 9] and steps == [(1, 2), (4, 2), (4, 4), (5, 8), (9, 8), (9, 9)]
assert len(steps) == 6 and intersect([], [1, 2]) == ([], [])
show("IR-E02 result and pairs compared", (hits, steps))

phrases = [tuple(words.split()) for words in ("fossil shell", "shell fossil", "shell shell")]
results = [phrase(postings, words) for words in phrases]
assert results == [[1, 2], [], [1]]
for words, hits in zip(phrases, results):
    assert hits == [doc for doc, tokens in documents.items() if
                   any(tokens[i:i + len(words)] == list(words) for i in range(len(tokens)))]
show("IR-E03 phrase hits", list(zip(phrases, results)))

df = {word: len(postings[word]) for word in ("fossil", "meteor", "archive")}
assert df == {"fossil": 3, "meteor": 1, "archive": 2}
idf = {word: log(len(documents) / count) for word, count in df.items()}
assert sorted(idf, key=idf.get, reverse=True) == ["meteor", "archive", "fossil"]
term_scores = {doc: sum(tokens.count(word) * idf[word] for word in ("fossil", "meteor"))
               for doc, tokens in documents.items()}
exact_log_arguments = {doc: Fraction(5, 3) ** tokens.count("fossil") * 5 ** tokens.count("meteor")
                       for doc, tokens in documents.items()}
assert exact_log_arguments == {1: Fraction(5, 3), 2: Fraction(5, 3), 3: 5, 4: 1, 5: Fraction(25, 9)}
assert order({doc: x for doc, x in term_scores.items() if x}) == [3, 5, 1, 2]
show("IR-E04 document frequencies, log arguments, ranked IDs", (df, exact_log_arguments, [3, 5, 1, 2]))

values = [[bm25_core(1, lengths[doc], avg, k1, b_value) for doc in (2, 4)] for b_value in (Fraction(0), b)]
assert values == [[1, 1], [Fraction(64, 73), Fraction(32, 29)]]
show("IR-E05 D2 and D4 coefficients for b=0 and b=1/2", values)

q = (1, 0)
vectors = {"A": (2, 2), "B": (1, 0), "C": (-1, 0)}
dot_scores = {name: dot(q, vector) for name, vector in vectors.items()}
cos_scores = {name: cosine(q, vector) for name, vector in vectors.items()}
assert list(dot_scores.values()) == [2, 1, -1] and order(dot_scores) == ["A", "B", "C"]
assert isclose(cos_scores["A"], 1 / sqrt(2), rel_tol=1e-15)
assert cos_scores["B"] == 1 and cos_scores["C"] == -1 and order(cos_scores) == ["B", "A", "C"]
for name, v in vectors.items():
    distance_sq = sum((x / sqrt(dot(q, q)) - y / sqrt(dot(v, v))) ** 2 for x, y in zip(q, v))
    assert isclose(distance_sq, 2 - 2 * cos_scores[name], abs_tol=1e-15)
show("IR-E06 dot products, cosines, opposite rankings", (dot_scores, cos_scores, order(dot_scores), order(cos_scores)))

relevant = {1, 4, 5}
candidates = {1, 2} | {5, 2}
full = Fraction(len(candidates & relevant), len(relevant))
first = Fraction(min(1, len(candidates & relevant)), len(relevant))
assert (sorted(candidates), full, first) == ([1, 2, 5], Fraction(2, 3), Fraction(1, 3))
show("IR-E07 candidate set and both recall ceilings", (sorted(candidates), full, first))

results = [1, 2, 5, 4]
p3, r3 = precision_recall(results, relevant, 3)
ap, contributions = average_precision(results, relevant)
first_hit = next(i for i, doc in enumerate(results, 1) if doc in relevant)
rr = Fraction(1, first_hit)
assert (p3, r3, ap, rr) == (Fraction(2, 3), Fraction(2, 3), Fraction(29, 36), 1)
assert contributions == [1, Fraction(2, 3), Fraction(3, 4)]
show("IR-E08 rank metrics and hit precisions", ((p3, r3, ap, rr), contributions))

rels = {1: 3, 2: 0, 5: 1, 4: 2}
current = dcg([rels[doc] for doc in results], 3)
ideal = dcg(sorted(rels.values(), reverse=True), 3)
ndcg = current / ideal
assert current == 3.5 and isclose(ideal, 3.5 + 2 / log2(3), rel_tol=1e-15)
assert round(ndcg, 3) == 0.735
show("IR-E09 DCG, IDCG, nDCG, rounded", (current, ideal, ndcg, round(ndcg, 3)))

exact, approx, relevant10 = {5, 4, 1}, {5, 4, 3}, {1, 2}
overlap_recall = Fraction(len(exact & approx), len(exact))
r_exact = Fraction(len(exact & relevant10), len(relevant10))
r_approx = Fraction(len(approx & relevant10), len(relevant10))
assert (overlap_recall, r_exact, r_approx) == (Fraction(2, 3), Fraction(1, 2), 0)
show("IR-E10 exact-neighbor overlap and exact/approx relevance recall", (overlap_recall, r_exact, r_approx))

metrics = [[], []]
for query11, relevant11 in [(("fossil", "shell"), {1, 4, 5}), (("shell",), {1, 4})]:
    raw_scores = {doc: sum(tokens.count(word) for word in set(query11)) for doc, tokens in documents.items()}
    rankings = [order({doc: x for doc, x in raw_scores.items() if x}),
                order(bm25_from_postings(query11, postings, lengths, avg, k1, b))]
    for method, ranking in enumerate(rankings):
        metrics[method].append((ranking[:2], precision_recall(ranking, relevant11, 2)))
assert metrics == [[([1, 2], (Fraction(1, 2), Fraction(1, 3))), ([1, 2], (Fraction(1, 2), Fraction(1, 2)))],
                   [([1, 2], (Fraction(1, 2), Fraction(1, 3))), ([1, 4], (1, 1))]]
macro = [tuple(map(mean, zip(*(scores for _, scores in method)))) for method in metrics]
assert macro == [(Fraction(1, 2), Fraction(5, 12)), (Fraction(3, 4), Fraction(2, 3))]
show("IR-E11 per-query ranking scores then macro means", (metrics, macro))

q = (1, 1)
vectors = {1: (2, 1), 2: (1, 2), 3: (-1, 1), 4: (2, 0), 5: (0, 0)}
scores = {doc: cosine(q, v) for doc, v in vectors.items() if dot(v, v)}
assert scores[1] == scores[2] and isclose(scores[1], 3 / sqrt(10), rel_tol=1e-15)
assert scores[3] == 0 and isclose(scores[4], 1 / sqrt(2), rel_tol=1e-15)
top = order(scores)[:3]
assert top == [1, 2, 4] and 5 not in scores
try:
    cosine((0, 0), vectors[1])
except ValueError:
    pass
else:
    raise AssertionError("zero query was unexpectedly scored")
show("IR-E12 exact cosine scores and top-three", (scores, top))
