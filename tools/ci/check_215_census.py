"""Seat 215 census: post-text + token-frame extracts, lengths 29-40.

Counts only. No extract, candidate string, scalar or key is printed,
logged or put in an assertion message. Candidates oracle-checked: 0.
Cap: 20,000 distinct census objects total (real + controls);
distinct objects beyond the cap are counted as truncated and printed.
Not run locally by its author; CI is the judge, coordinator wires it.

Family A (post_text): every sliding window of lengths 29..40 over
the 267-char alnum-stripped original-post pool (the POST_POOL of
check_131_mask.py, rebuilt here from its word segmentation and
asserted to length 267), under two transforms: identity and
lowercase with 0->o repair.

Family B (token_frame): canonical repaired-token frames
head6 + 9vwo4 + middle + 9vwo4 at total lengths 29..40, so the
middle length is L-16 (13..24); head6 = middle[:6] as in agent
196 tier 2. Middles start at the 54 word-boundary offsets of the
post pool. Literal-token frames (9vw04 in both slots) contain the
digit zero and can never be Base58-clean; they are counted
separately and excluded from the census cap, as agent 196 did for
E2 literal frames.

Controls (never merged with real, same extraction coordinates):
control_shuffled is a character shuffle of the pool (seed
20261211, the programme shuffle seed) and control_word_shuffled
is a word-order shuffle of the same segmentation (same seed).
Both preserve the pool character multiset exactly (asserted), so
any F_clean separation is order, not charset composition.

F_clean = distinct Base58-clean count. Placement pricing is seat
216; this seat only censuses. Offers per source are bounded by
construction: family A 2 * sum_{L=29}^{40} (268-L) = 5604, family
B 54 starts * 12 lengths = 648, total 6252 per source, 18756 over
the three sources, under the cap; truncated is printed either way.
"""
import random
import sys
from collections import OrderedDict

CAP = 20000
LENGTHS = tuple(range(29, 41))
SOURCES = ("real", "control_shuffled", "control_word_shuffled")
SHUFFLE_SEED = 20261211
TOKEN_LITERAL = "9vw04"
TOKEN_REPAIRED = "9vwo4"
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
B58_SET = frozenset(B58)

# Word segmentation of the alnum-stripped original post, in order.
# Joining gives the 267-char POST_POOL asserted in check_131_mask.py.
WORDS = (
    "Today", "I", "wanted", "to", "do", "something", "special",
    "Ive", "been", "in", "Bitcoin", "for", "many", "years", "now",
    "And", "Ive", "loved", "it",
    "I", "want", "to", "have", "you", "all", "the", "chance",
    "to", "win",
    "002bitcoin200000",
    "best", "of", "luck", "to", "you", "all",
    "Everything", "for", "the", "private", "key", "can", "be",
    "found", "within", "this", "message",
    "Address", "showing", "proof", "of", "funds", "9vw04",
    "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v",
)


def is_clean(s):
    return 29 <= len(s) <= 40 and all(c in B58_SET for c in s)


def word_starts(words):
    starts = []
    offset = 0
    for word in words:
        starts.append(offset)
        offset += len(word)
    return starts


def build_pools():
    real = "".join(WORDS)
    assert len(real) == 267, "post pool length"
    chars = list(real)
    random.Random(SHUFFLE_SEED).shuffle(chars)
    shuffled = "".join(chars)
    words = list(WORDS)
    random.Random(SHUFFLE_SEED).shuffle(words)
    word_shuffled = "".join(words)
    pools = {"real": real,
             "control_shuffled": shuffled,
             "control_word_shuffled": word_shuffled}
    for source in SOURCES:
        assert len(pools[source]) == 267, "control pool length"
        assert sorted(pools[source]) == sorted(real), \
            "control pool character multiset"
    return pools


def transform(name, s):
    if name == "identity":
        return s
    assert name == "lower_0o", "declared transform"
    return s.lower().replace("0", "o")


def main():
    # Alphabet self-test on synthetic strings only.
    assert len(B58) == 58 and len(B58_SET) == 58, "base58 size"
    assert is_clean("1" * 29), "synthetic clean string"
    assert not is_clean("0" * 29), "zero is not base58"
    assert not is_clean("O" * 29), "capital O is not base58"
    assert not is_clean("l" * 29), "lowercase L is not base58"
    assert not is_clean("1" * 28), "below census length range"

    pools = build_pools()
    starts = word_starts(WORDS)
    assert len(starts) == 54, "word-boundary start count"

    # cells[(family, variant, length, source)] -> [offers, OrderedDict]
    cells = OrderedDict()
    # Literal-token frames: counted separately, excluded from cap.
    literal = OrderedDict()
    # Distinct census objects in first-seen order, for cap admission.
    # Generation loops interleave sources within each length/family,
    # so any truncation is spread across sources, not loaded on the
    # last control.
    distinct_global = OrderedDict()  # (source, string) -> (family, length)

    def offer(family, variant, length, source, s):
        assert len(s) == length, "census object length"
        key = (family, variant, length, source)
        if key not in cells:
            cells[key] = [0, OrderedDict()]
        cells[key][0] += 1
        cells[key][1][s] = None
        if (source, s) not in distinct_global:
            distinct_global[(source, s)] = (family, length)

    for length in LENGTHS:
        # Family A: sliding post-text windows, both transforms.
        for variant in ("identity", "lower_0o"):
            for source in SOURCES:
                pool = pools[source]
                for offset in range(len(pool) - length + 1):
                    window = pool[offset:offset + length]
                    offer("post_text", variant, length, source,
                          transform(variant, window))
        # Family B: token frames over word-boundary middles.
        middle_len = length - 16
        assert 13 <= middle_len <= 24, "token-frame middle length"
        for source in SOURCES:
            pool = pools[source]
            lit_key = (length, source)
            if lit_key not in literal:
                literal[lit_key] = [0, OrderedDict()]
            for start in starts:
                middle = pool[start:start + middle_len]
                assert len(middle) == middle_len, "middle available"
                head = middle[:6]
                frame = head + TOKEN_REPAIRED + middle + TOKEN_REPAIRED
                offer("token_frame", "repaired", length, source, frame)
                lit_frame = head + TOKEN_LITERAL + middle + TOKEN_LITERAL
                assert len(lit_frame) == length, "literal frame length"
                literal[lit_key][0] += 1
                literal[lit_key][1][lit_frame] = None

    # Cap admission over distinct objects, first-seen order.
    admitted = set()
    truncated = dict((src, 0) for src in SOURCES)
    for (source, s) in distinct_global:
        if len(admitted) < CAP:
            admitted.add((source, s))
        else:
            truncated[source] += 1
    truncated_total = sum(truncated.values())

    # Per-cell census (censused = admitted under the cap).
    for (family, variant, length, source), (offers, distinct) in \
            cells.items():
        censused = [s for s in distinct if (source, s) in admitted]
        f_clean = sum(1 for s in censused if is_clean(s))
        rate = (f_clean / len(censused)) if censused else 0.0
        print("cell family={} variant={} length={} source={} "
              "offers={} distinct_generated={} distinct_censused={} "
              "F_clean={} clean_rate={:.4f}".format(
                  family, variant, length, source, offers,
                  len(distinct), len(censused), f_clean, rate))

    # Literal-token frames: F_clean asserted 0 by construction.
    for (length, source), (offers, distinct) in literal.items():
        f_clean = sum(1 for s in distinct if is_clean(s))
        assert f_clean == 0, "literal token frame clean count"
        print("literal_frames length={} source={} offers={} "
              "distinct={} F_clean={}".format(
                  length, source, offers, len(distinct), f_clean))

    # Unions per source, per family and per length; controls separate.
    for source in SOURCES:
        for scope in ("all", "post_text", "token_frame"):
            generated = [s for (src, s), (family, _length)
                         in distinct_global.items()
                         if src == source
                         and (scope == "all" or family == scope)]
            censused = [s for s in generated
                        if (source, s) in admitted]
            f_clean = sum(1 for s in censused if is_clean(s))
            print("union scope={} source={} distinct_generated={} "
                  "distinct_censused={} F_clean={}".format(
                      scope, source, len(generated), len(censused),
                      f_clean))
        for length in LENGTHS:
            generated = [s for (src, s), (_family, ln)
                         in distinct_global.items()
                         if src == source and ln == length]
            censused = [s for s in generated
                        if (source, s) in admitted]
            f_clean = sum(1 for s in censused if is_clean(s))
            print("union_length length={} source={} "
                  "distinct_generated={} distinct_censused={} "
                  "F_clean={}".format(
                      length, source, len(generated), len(censused),
                      f_clean))

    print("total census_objects_admitted={} cap={} truncated={} "
          "word_starts={} oracle_checked=0 hits=0".format(
              len(admitted), CAP, truncated_total, len(starts)))
    for source in SOURCES:
        admitted_src = sum(1 for (src, _s) in admitted
                           if src == source)
        print("source_total source={} admitted={} truncated={}".format(
            source, admitted_src, truncated[source]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
