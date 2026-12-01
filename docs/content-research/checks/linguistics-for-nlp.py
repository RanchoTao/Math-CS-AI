"""Recompute the tiny grammars, annotations, and truth conditions for this page."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product


def parse_categories(categories, allow_verb_attachment=True):
    productions = {
        'S': [('NP', 'VP')],
        'NP': [('PN',), ('Det', 'N'), ('NP', 'PP')],
        'VP': [('V', 'NP')],
        'PP': [('P', 'NP')],
    }
    if allow_verb_attachment:
        productions['VP'].append(('VP', 'PP'))

    @lru_cache(maxsize=None)
    def trees(symbol, start, stop):
        if symbol not in productions:
            return (start,) if stop == start + 1 and categories[start] == symbol else ()
        results = []
        for rule in productions[symbol]:
            if len(rule) == 1:
                results.extend((symbol, child) for child in trees(rule[0], start, stop))
                continue
            for cut in range(start + 1, stop):
                left = trees(rule[0], start, cut)
                right = trees(rule[1], cut, stop)
                results.extend((symbol, l_child, r_child) for l_child, r_child in product(left, right))
        return tuple(results)

    return trees('S', 0, len(categories))


def format_tree(tree, words):
    if isinstance(tree, int):
        return words[tree]
    symbol, *children = tree
    return f"[{symbol} {' '.join(format_tree(child, words) for child in children)}]"


def leaves(tree):
    if isinstance(tree, int):
        return [tree]
    return [item for child in tree[1:] for item in leaves(child)]


def check_heads(heads):
    if any(not 0 <= head <= len(heads) for head in heads):
        return 'out-of-range'
    if heads.count(0) != 1:
        return 'root-count'
    for start in range(1, len(heads) + 1):
        visited = set()
        position = start
        while position != 0:
            if position in visited:
                return 'cycle'
            visited.add(position)
            position = heads[position - 1]
    return 'valid'


def head_path(heads, start):
    path = [start]
    while path[-1] != 0:
        path.append(heads[path[-1] - 1])
    return path


categories = ('PN', 'V', 'Det', 'N', 'P', 'Det', 'N')
trees = parse_categories(categories)
words = 'Lina filmed the guide with a phone'.split()
example_set = {format_tree(tree, words) for tree in trees}
assert len(trees) == 2 and all(leaves(tree) == list(range(7)) for tree in trees)
assert example_set == {
    '[S [NP Lina] [VP [VP filmed [NP the guide]] [PP with [NP a phone]]]]',
    '[S [NP Lina] [VP filmed [NP [NP the guide] [PP with [NP a phone]]]]]',
}
verb_attachment = [2, 0, 4, 2, 7, 7, 2]
noun_attachment = [2, 0, 4, 2, 7, 7, 4]
assert check_heads(verb_attachment) == check_heads(noun_attachment) == 'valid'
assert [head_path(heads, 5) for heads in (verb_attachment, noun_attachment)] == [[5, 7, 2, 0], [5, 7, 4, 2, 0]]
print(f"Lesson: {len(trees)} trees with seven matching leaves; phone heads 2/4; with head 7")


morpheme_solutions = [('repainted', ('re', 'paint', 'ed')), ('painters', ('paint', 'er', 's'))]
assert all(''.join(parts) == word and len(parts) == 3 for word, parts in morpheme_solutions)
print(f"LN-E01: form and boundary checks {morpheme_solutions}")


def offsets(parts, text):
    assert ''.join(parts) == text
    index = 0
    spans = []
    for part in parts:
        stop = index + len(part)
        spans.append((index, stop))
        index = stop
    return spans


original = '\u56e2\u8d2d\u5238\u5230\u671f\u4e86'
a = offsets([original[:2], original[2:3], original[3:5], original[5:]], original)
b = offsets([original[:3], original[3:5], original[5:]], original)
overlap = set(a) & set(b)
score = Fraction(2 * len(overlap), len(a) + len(b))
assert a == [(0, 2), (2, 3), (3, 5), (5, 6)]
assert b == [(0, 3), (3, 5), (5, 6)]
assert overlap == {(3, 5), (5, 6)} and score == Fraction(4, 7)
print(f"LN-E02: spans {a} and {b}, common {sorted(overlap)}, score {score}")


gold_tags = ('VERB', 'NOUN')
frequencies = Counter(gold_tags)
fixed_accuracy = max(Fraction(frequencies[tag], len(gold_tags)) for tag in ('VERB', 'NOUN', 'ADJ'))
assert fixed_accuracy == Fraction(1, 2)
print(f"LN-E03: labels {gold_tags}; best form-only accuracy {fixed_accuracy}")


base_sentence = 'The small crate by the door fell'.split()
full_subject_substituted = ' '.join(['It', *base_sentence[6:]])
partial_substituted = ' '.join([*base_sentence[:2], 'it', *base_sentence[4:]])
assert full_subject_substituted == 'It fell'
assert partial_substituted == 'The small it the door fell'
print(f"LN-E04: constructed substitution strings '{full_subject_substituted}' and '{partial_substituted}'")


exercise_words = 'Omar photographed the cyclist near the station'.split()
exercise_before = {format_tree(tree, exercise_words) for tree in parse_categories(categories)}
exercise_after = {format_tree(tree, exercise_words) for tree in parse_categories(categories, allow_verb_attachment=False)}
noun_tree = '[S [NP Omar] [VP photographed [NP [NP the cyclist] [PP near [NP the station]]]]]'
verb_tree = '[S [NP Omar] [VP [VP photographed [NP the cyclist]] [PP near [NP the station]]]]'
assert exercise_before == {noun_tree, verb_tree} and exercise_after == {noun_tree}
print(f"LN-E05: {len(exercise_before)} trees before and {len(exercise_after)} tree after rule removal; {noun_tree}")


dependency_words = 'Rui moved a crate into the shed'.split()
dependency_annotations = [
    ('moved', 'nsubj'), (None, 'root'), ('crate', 'det'), ('moved', 'obj'),
    ('shed', 'case'), ('shed', 'det'), ('moved', 'obl'),
]
ids = {word: i for i, word in enumerate(dependency_words, 1)}
heads = [0 if head is None else ids[head] for head, _ in dependency_annotations]
relations = tuple(relation for _, relation in dependency_annotations)
assert heads == [2, 0, 4, 2, 7, 7, 2] and check_heads(heads) == 'valid'
assert relations == ('nsubj', 'root', 'det', 'obj', 'case', 'det', 'obl')
assert head_path(heads, 5) == [5, 7, 2, 0]
print(f"LN-E06: heads {heads}, labels {relations}; into path {head_path(heads, 5)}")


cases = [[2, 0, 2, 3], [2, 0, 4, 3], [2, 0, 5, 3], [0, 2], [0, 0]]
results = [check_heads(candidate) for candidate in cases]
assert results == ['valid', 'cycle', 'out-of-range', 'cycle', 'root-count']
print(f"LN-E07: validator results {results}")


samples, sensors = ('A', 'B', 'C'), ('M', 'N')
checked = {('M', 'A'), ('M', 'C'), ('N', 'B')}
witnesses = tuple(next(y for y in sensors if (y, x) in checked) for x in samples)
pointwise = all(any((y, x) in checked for y in sensors) for x in samples)
uniform = any(all((y, x) in checked for x in samples) for y in sensors)
assert (pointwise, uniform, witnesses) == (True, False, ('M', 'N', 'M'))
matrix_cells = tuple(product(sensors, samples))
for bits in product((False, True), repeat=len(matrix_cells)):
    scenario = set(pair for pair, active in zip(matrix_cells, bits, strict=True) if active)
    all_samples_covered = all(any((y, x) in scenario for y in sensors) for x in samples)
    one_sensor_covers_all = any(all((y, x) in scenario for x in samples) for y in sensors)
    assert not one_sensor_covers_all or all_samples_covered
print(f"LN-E08: pointwise {pointwise}, uniform {uniform}, witnesses {witnesses}; all 64 models support the forward implication")


active_slots = ('Shen', 'blue box', 'Ge')
passive_slots = ('blue box', 'Shen', 'Ge')
active_roles = dict(zip(('agent', 'theme', 'recipient'), active_slots, strict=True))
passive_roles = dict(zip(('theme', 'agent', 'recipient'), passive_slots, strict=True))
assert active_slots[0] != passive_slots[0] and active_roles == passive_roles
print(f"LN-E09: different subjects; consistent hand-assigned roles {active_roles}")


literal = tuple(int(count >= 1) for count in range(4))
enriched = tuple(int(1 <= count < 3) for count in range(4))
assert literal == (0, 1, 1, 1) and enriched == (0, 1, 1, 0)
print(f"LN-E10: literal {literal}, pragmatically enriched {enriched}; total count 3 is the counterexample")


context_cues = [('building rules', 'permission'), ('speaker distant, listener at window', 'indirect request')]
assert {tag for _, tag in context_cues} == {'permission', 'indirect request'}
print(f"LN-E11: qualitative checks, manually assigned context cues {context_cues}")


annotator_a = ('EN', 'IM', 'NO', 'IM', 'EN', 'NO', 'EN', 'IM')
annotator_b = ('EN', 'NO', 'NO', 'IM', 'IM', 'NO', 'EN', 'IM')
agree, disagree = [], []
for position, (a_label, b_label) in enumerate(zip(annotator_a, annotator_b, strict=True), 1):
    if a_label == b_label:
        agree.append(position)
    else:
        disagree.append((position, a_label, b_label))
agreement = Fraction(len(agree), len(annotator_a))
assert agree == [1, 3, 4, 6, 7, 8]
assert disagree == [(2, 'IM', 'NO'), (5, 'EN', 'IM')] and agreement == Fraction(3, 4)
print(f"LN-E12: agree {agree}, disagreements {disagree}, agreement {agreement}")
