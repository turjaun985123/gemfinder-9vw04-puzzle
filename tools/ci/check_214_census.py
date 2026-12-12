"""Seat 214, batch 22: census of mirror/dihedral reading extracts
as WIF fragments of lengths 29-40, F_clean per source and length.

Scope: the reading-extract core of batch 16 (seat 151 mirror
readings, seat 153 dihedral D4 readings), re-censused as fragment
inventory for the batch-22 fragment census / seat-216 placement
pricing / seat-220 ranked list. This is a census, not a search:
nothing is oracle-checked, hits are 0 by construction, and a
Base58-clean fragment is not signal (agent 196 pre-registration:
charset passers are expected in real and controls alike; F_clean
only sizes a later union MITM). Batch 16 demoted mirror to
imagery-only; this seat does not revive it, it inventories the
declared reading extracts at fragment lengths nobody has counted.

Declared generation (fixed before any count exists; identical
pipeline for every source, counts separate, never merged):

  Sources   real (grey O digits, asserted against the grid),
            control_M / control_G / control_N (that letter's 20
            pair digits, original reading order),
            control_shuffled (grey digits shuffled with
            random.Random(20261211), batches 11-12 convention).
            Source digits are always taken from the ORIGINAL
            grid (seat 153 convention); seat 151's traversal-order
            map axis is declared out of scope, not silently dropped.
  Readings  the 7 non-identity dihedral transforms of the pair
            grid (21x25 pairs) and the char grid (21x50 chars):
            rot90, rot180, rot270, flipH, flipV, transpose, anti.
            Identity is excluded: it is the batches 11-13 baseline
            and belongs to seats 211/213, not to mirror readings.
            Dimension-swapping transforms yield pair 25x21 /
            char 50x21; every transform preserves all 525 pairs /
            1,050 chars (asserted by multiset equality).
  Streams   9 canonical extraction streams per reading, each
            exactly 40 chars (seat 153 methods extended to the
            fragment window; digit sequence cycles where more
            than 20 picks are needed, as seat 151's scan cycled):
              pair_cursor_letter_b0/b1  cursor over pair letters,
                                        base 0/1, 40 picks
              pair_cursor_pair_b0/b1    cursor over pairs, 20 picks
              pair_scan_letter          next-matching scan
                                        (pair digit = sought digit,
                                        continuous, wrap, pointer
                                        past match), take letter,
                                        40 picks
              pair_scan_pair            same scan, take pair,
                                        20 picks
              char_cursor_b0/b1         cursor over the char
                                        stream, base 0/1, 40 picks
              char_scan_preceding       next-matching scan on the
                                        char stream (char = sought
                                        digit char), take preceding
                                        char (wrapping), 40 picks
            Cursor semantics are batches 11-12 canonical: cursor
            starts at pool index 0; per value v, cursor += v+base
            (mod pool length); take the element at the cursor.
  Shaping   T1 identity; T2 lowercase; T3 lowercase + 0->o;
            T4 O->0 first, then swapcase (ROSTER2 canonical).
            Reversed extracts (seat 152 territory), mask frames,
            mirror doubling, reversed pools, skip-cipher and
            colour-partner extracts (seats 152/155/156/157/158)
            and the missing mirror image (seat 159, NOT_RUN) are
            declared out of scope: this seat is reading extracts.
  Fragments prefixes of each shaped 40-char stream at every
            length L = 29..40 (take-length-as-prefix, seat 157
            convention). No tiling, no suffixes, no windows:
            a fragment is exactly what a longer reading extract
            would have started with.

Accounting: 7 transforms x 9 streams x 4 shapings x 12 lengths
= 3,024 fragment offers per source, 15,120 over 5 sources.
Distinct census objects are counted per source (the same string
in real and in a control is two source objects, as in seat 196),
so distinct <= offers = 15,120 < cap 20,000 and truncated = 0 by
construction; the script asserts this rather than assuming it.

Output: counts only -- per source x length, per source x grid x
length, and per source x transform: offers, distinct, F_clean
(distinct Base58-clean fragments), clean rate. No candidate
string, scalar or key is printed, logged or put in an assertion
message. Oracle-checked: 0. Hits: 0. Not run locally by its
author (workspace law: CI is the judge); coordinator wires it.
"""
import os
import random
import sys
from collections import Counter, OrderedDict

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..")
CAP = 20000
GREY_DIGITS = "10219675314392290314"
SHUFFLE_SEED = 20261211
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
B58_SET = frozenset(B58)
SOURCES = ("real", "control_M", "control_G", "control_N",
           "control_shuffled")
SOURCE_LETTER = {"real": "O", "control_M": "M", "control_G": "G",
                 "control_N": "N", "control_shuffled": "O"}
TRANSFORMS = ("rot90", "rot180", "rot270", "flipH", "flipV",
              "transpose", "anti")
LENGTHS = tuple(range(29, 41))
SHAPINGS = ("T1", "T2", "T3", "T4")
STREAM_LEN = 40


def is_clean(s):
    return all(c in B58_SET for c in s)


def load_grid():
    """Return (pair_rows, char_rows) with shape assertions."""
    path = os.path.join(REPO, "data", "grid.txt")
    with open(path) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21, "grid row count"
    assert all(len(row) == 50 for row in rows), "grid row width"
    pair_rows = []
    char_rows = []
    for row in rows:
        pairs = []
        for col in range(25):
            letter, digit = row[2 * col], row[2 * col + 1]
            assert letter.isalpha() and letter.isupper(), "pair letter"
            assert digit.isdigit(), "pair digit"
            pairs.append((letter, int(digit)))
        pair_rows.append(pairs)
        char_rows.append(list(row))
    return pair_rows, char_rows


def transform(matrix, name):
    """Dihedral transform of a rectangular matrix (list of lists).

    rot90/rot270/transpose/anti swap dimensions; flipH/flipV/rot180
    preserve them. Identity is implemented for the self-test only
    and is not part of the census readings.
    """
    rows = len(matrix)
    cols = len(matrix[0])
    if name == "identity":
        return [list(row) for row in matrix]
    if name == "flipH":
        return [list(reversed(row)) for row in matrix]
    if name == "flipV":
        return [list(row) for row in reversed(matrix)]
    if name == "rot180":
        return [list(reversed(row)) for row in reversed(matrix)]
    if name == "transpose":
        return [[matrix[r][c] for r in range(rows)]
                for c in range(cols)]
    if name == "rot90":
        return [[matrix[rows - 1 - j][i] for j in range(rows)]
                for i in range(cols)]
    if name == "rot270":
        return [[matrix[j][cols - 1 - i] for j in range(rows)]
                for i in range(cols)]
    if name == "anti":
        return [[matrix[rows - 1 - j][cols - 1 - i]
                 for j in range(rows)] for i in range(cols)]
    raise ValueError("unknown transform")  # name is ours, safe


def flatten(matrix):
    return [cell for row in matrix for cell in row]


def source_digits(flat_pairs, source):
    letter = SOURCE_LETTER[source]
    digits = [d for (let, d) in flat_pairs if let == letter]
    assert len(digits) == 20, "source digit count"
    if source == "real":
        assert "".join(str(d) for d in digits) == GREY_DIGITS, \
            "grey digits reconstruction"
    if source == "control_shuffled":
        shuffled = list(digits)
        random.Random(SHUFFLE_SEED).shuffle(shuffled)
        assert sorted(shuffled) == sorted(digits), \
            "shuffle is a permutation"
        return shuffled
    return digits


def cursor_stream(pool, digits, base, picks):
    """Batches 11-12 cursor: advance by value+base, take element.

    Pool elements are strings (1 char, or 2 for pairs); the digit
    sequence cycles when picks exceed its length.
    """
    cursor = 0
    out = []
    for i in range(picks):
        cursor = (cursor + digits[i % len(digits)] + base) % len(pool)
        out.append(pool[cursor])
    return "".join(out)


def scan_pick_indices(flat_pairs, digits, picks):
    """Next-matching scan pick positions in the pair reading."""
    pool_digits = set(d for (_let, d) in flat_pairs)
    assert all(d in pool_digits for d in digits), "scan digit present"
    pointer = 0
    indices = []
    for i in range(picks):
        sought = digits[i % len(digits)]
        while flat_pairs[pointer][1] != sought:
            pointer = (pointer + 1) % len(flat_pairs)
        indices.append(pointer)
        pointer = (pointer + 1) % len(flat_pairs)
    return indices


def char_scan_stream(flat_chars, digits, picks):
    """Next-matching scan on chars; take the preceding char."""
    assert all(str(d) in flat_chars for d in digits), \
        "char scan digit present"
    pointer = 0
    out = []
    for i in range(picks):
        sought = str(digits[i % len(digits)])
        while flat_chars[pointer] != sought:
            pointer = (pointer + 1) % len(flat_chars)
        out.append(flat_chars[(pointer - 1) % len(flat_chars)])
        pointer = (pointer + 1) % len(flat_chars)
    return "".join(out)


def streams_for(flat_pairs, flat_chars, digits):
    """The 9 declared 40-char streams for one reading and source.

    Returns an ordered list of (grid, method, stream).
    """
    letters = [let for (let, _d) in flat_pairs]
    pairs = [let + str(d) for (let, d) in flat_pairs]
    scan40 = scan_pick_indices(flat_pairs, digits, STREAM_LEN)
    scan20 = scan40[:20]
    streams = [
        ("pair", "pair_cursor_letter_b0",
         cursor_stream(letters, digits, 0, STREAM_LEN)),
        ("pair", "pair_cursor_letter_b1",
         cursor_stream(letters, digits, 1, STREAM_LEN)),
        ("pair", "pair_cursor_pair_b0",
         cursor_stream(pairs, digits, 0, 20)),
        ("pair", "pair_cursor_pair_b1",
         cursor_stream(pairs, digits, 1, 20)),
        ("pair", "pair_scan_letter",
         "".join(flat_pairs[i][0] for i in scan40)),
        ("pair", "pair_scan_pair",
         "".join(pairs[i] for i in scan20)),
        ("char", "char_cursor_b0",
         cursor_stream(flat_chars, digits, 0, STREAM_LEN)),
        ("char", "char_cursor_b1",
         cursor_stream(flat_chars, digits, 1, STREAM_LEN)),
        ("char", "char_scan_preceding",
         char_scan_stream(flat_chars, digits, STREAM_LEN)),
    ]
    for _grid, _method, stream in streams:
        assert len(stream) == STREAM_LEN, "stream length"
    return streams


def shape(stream, name):
    if name == "T1":
        return stream
    if name == "T2":
        return stream.lower()
    if name == "T3":
        return stream.lower().replace("0", "o")
    if name == "T4":
        return stream.replace("O", "0").swapcase()
    raise ValueError("unknown shaping")  # name is ours, safe


def self_test():
    # Alphabet and clean predicate, synthetic strings only.
    assert len(B58) == 58 and len(B58_SET) == 58, "base58 size"
    assert is_clean("1" * 36), "synthetic clean"
    assert not is_clean("0" * 36), "zero not base58"
    assert not is_clean("O" * 36), "capital O not base58"
    assert not is_clean("I" * 36), "capital I not base58"
    assert not is_clean("l" * 36), "lowercase l not base58"

    # Dihedral transforms on a synthetic 2x3 matrix.
    m = [[1, 2, 3], [4, 5, 6]]
    assert transform(m, "identity") == m, "identity"
    assert transform(m, "flipH") == [[3, 2, 1], [6, 5, 4]], "flipH"
    assert transform(m, "flipV") == [[4, 5, 6], [1, 2, 3]], "flipV"
    assert transform(m, "rot180") == [[6, 5, 4], [3, 2, 1]], "rot180"
    assert transform(m, "transpose") == [[1, 4], [2, 5], [3, 6]], \
        "transpose"
    assert transform(m, "rot90") == [[4, 1], [5, 2], [6, 3]], "rot90"
    assert transform(m, "rot270") == [[3, 6], [2, 5], [1, 4]], \
        "rot270"
    assert transform(m, "anti") == [[6, 3], [5, 2], [4, 1]], "anti"
    for name in TRANSFORMS:
        once = transform(m, name)
        assert sorted(flatten(once)) == [1, 2, 3, 4, 5, 6], \
            "transform preserves cells"
    assert transform(transform(m, "rot90"), "rot270") == m, \
        "rot90 inverse"
    assert transform(transform(m, "transpose"), "transpose") == m, \
        "transpose involution"
    assert transform(transform(m, "anti"), "anti") == m, \
        "anti involution"

    # Cursor and scan semantics on synthetic pools.
    assert cursor_stream(list("abcd"), [1, 0], 0, 3) == "bbc", \
        "cursor synthetic"
    assert cursor_stream(list("abcd"), [1, 0], 1, 2) == "cd", \
        "cursor base synthetic"
    synth_pairs = [("A", 1), ("B", 2), ("C", 1)]
    assert scan_pick_indices(synth_pairs, [1, 2], 3) == [0, 1, 2], \
        "scan synthetic"
    assert char_scan_stream(list("A1B2"), [1, 2], 2) == "AB", \
        "char scan synthetic"

    # Shaping on a synthetic string.
    assert shape("O0L", "T1") == "O0L", "T1 synthetic"
    assert shape("O0L", "T2") == "o0l", "T2 synthetic"
    assert shape("O0L", "T3") == "ool", "T3 synthetic"
    assert shape("O0L", "T4") == "00l", "T4 synthetic"
    print("self_test=ok")


def main():
    self_test()
    pair_rows, char_rows = load_grid()
    flat_pairs0 = flatten(pair_rows)
    flat_chars0 = flatten(char_rows)
    assert len(flat_pairs0) == 525, "pair count"
    assert len(flat_chars0) == 1050, "char count"

    # Readings are source-independent; build once per transform.
    readings = OrderedDict()
    for name in TRANSFORMS:
        flat_pairs = flatten(transform(pair_rows, name))
        flat_chars = flatten(transform(char_rows, name))
        assert Counter(flat_pairs) == Counter(flat_pairs0), \
            "pair reading preserves pairs"
        assert Counter(flat_chars) == Counter(flat_chars0), \
            "char reading preserves chars"
        readings[name] = (flat_pairs, flat_chars)

    # Census bookkeeping: distinct fragment sets per slice.
    by_source_len = dict(((src, length), set())
                         for src in SOURCES for length in LENGTHS)
    by_source_grid_len = dict(
        ((src, grid, length), set())
        for src in SOURCES for grid in ("pair", "char")
        for length in LENGTHS)
    by_source_transform = dict(((src, name), set())
                               for src in SOURCES
                               for name in TRANSFORMS)
    offers_source_len = Counter()
    offers_source_grid_len = Counter()
    offers_source_transform = Counter()
    total_offers = 0

    for source in SOURCES:
        digits = source_digits(flat_pairs0, source)
        for name in TRANSFORMS:
            flat_pairs, flat_chars = readings[name]
            for grid, _method, stream in streams_for(
                    flat_pairs, flat_chars, digits):
                for shaping in SHAPINGS:
                    shaped = shape(stream, shaping)
                    assert len(shaped) == STREAM_LEN, "shaped length"
                    for length in LENGTHS:
                        fragment = shaped[:length]
                        assert len(fragment) == length, \
                            "fragment length"
                        total_offers += 1
                        offers_source_len[(source, length)] += 1
                        offers_source_grid_len[
                            (source, grid, length)] += 1
                        offers_source_transform[(source, name)] += 1
                        by_source_len[(source, length)].add(fragment)
                        by_source_grid_len[
                            (source, grid, length)].add(fragment)
                        by_source_transform[(source, name)].add(
                            fragment)

    expected_offers = (len(SOURCES) * len(TRANSFORMS) * 9
                       * len(SHAPINGS) * len(LENGTHS))
    assert total_offers == expected_offers, "offer accounting"
    assert total_offers == 15120, "declared offer total"
    distinct_total = sum(len(by_source_len[(src, length)])
                         for src in SOURCES for length in LENGTHS)
    assert distinct_total <= total_offers, "distinct bounded by offers"
    assert distinct_total <= CAP, "distinct within cap"
    truncated = 0  # by construction: distinct <= offers < cap

    print("census sources={} transforms={} methods=9 shapings={} "
          "lengths={}-{} offers={} cap={}".format(
              len(SOURCES), len(TRANSFORMS), len(SHAPINGS),
              LENGTHS[0], LENGTHS[-1], total_offers, CAP))

    f_by_source = {}
    for source in SOURCES:
        f_total = 0
        distinct_source = 0
        for length in LENGTHS:
            fragments = by_source_len[(source, length)]
            f_clean = sum(1 for s in fragments if is_clean(s))
            f_total += f_clean
            distinct_source += len(fragments)
            rate = (f_clean / len(fragments)) if fragments else 0.0
            print("source={} length={} offers={} distinct={} "
                  "F_clean={} clean_rate={:.4f}".format(
                      source, length,
                      offers_source_len[(source, length)],
                      len(fragments), f_clean, rate))
        f_by_source[source] = f_total
        print("source_total source={} distinct={} F_clean={}".format(
            source, distinct_source, f_total))

    for source in SOURCES:
        for grid in ("pair", "char"):
            for length in LENGTHS:
                fragments = by_source_grid_len[(source, grid, length)]
                f_clean = sum(1 for s in fragments if is_clean(s))
                print("source={} grid={} length={} offers={} "
                      "distinct={} F_clean={}".format(
                          source, grid, length,
                          offers_source_grid_len[(source, grid, length)],
                          len(fragments), f_clean))

    for source in SOURCES:
        for name in TRANSFORMS:
            fragments = by_source_transform[(source, name)]
            f_clean = sum(1 for s in fragments if is_clean(s))
            print("source={} transform={} offers={} distinct={} "
                  "F_clean={}".format(
                      source, name,
                      offers_source_transform[(source, name)],
                      len(fragments), f_clean))

    print("total offers={} distinct_census_objects={} cap={} "
          "truncated={} oracle_checked=0 hits=0".format(
              total_offers, distinct_total, CAP, truncated))
    for source in SOURCES:
        print("F_clean_total source={} F_clean={}".format(
            source, f_by_source[source]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
