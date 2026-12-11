"""Seat 128, batch 13, Round 2: two-digit chunk scan semantics.

Pre-registration: agents/ROSTER2.md batch 13, agent 128: "Two-digit
chunk scan: chunk = absolute pair index / row+col coordinate /
offset from anchor". Relation to prior seats: agent 054 computed
coordinate/index outputs arithmetically with 0 oracle checks and
found whole-pair row/column invalid, tens/ones confined to the
top-left 10x10, flat/pair index confined to the first rows, and at
most isolated 2-char token fragments; agent 066 ranked coordinate
rules low by author-plausibility. This seat does not re-shop
groupings or scaled forms (5v/10v, cumulative sums: excluded as
invented / covered by the batches 11-12 cursor walk). It
oracle-checks one fixed canonical subset of 054's readings plus
the offset-from-anchor family 054 did not compute, under the
batches 11-12 transform/mirror/encoding axes, with controls.

Fixed inputs (no variant shopping beyond this list):
  Digits   20 digits of the source letter's grid pairs, reading
           order. Real source is grey O: 10219675314392290314.
  Chunks   10 two-digit chunks v = 10a + b from consecutive digit
           pairs (real: 10,21,96,75,31,43,92,29,03,14). Chunk i is
           formed from source pairs 2i and 2i+1; those pairs are
           its first/second anchors for offset semantics.
  Grid     21 rows x 50 chars = 525 letter+digit pairs, pair index
           0..524 reading order, pair column 0..24.

Semantics (32, in generation order; each maps the 10 chunks to 10
targets, a target being a pair or a single char cell):
  A. Absolute pair index (4, pair targets):
     abs_v            idx = v
     abs_v_minus1     idx = v - 1          (1-based index)
     abs_mirror_v     idx = 524 - v        (mirror of 0-based)
     abs_mirror_v1    idx = 525 - v        (mirror of 1-based)
  B. Row+col coordinate (12):
     coord_ab_0 / coord_ba_0    char cell (row, charcol) = (a, b)
                                / (b, a), 0-based
     coord_ab_1 / coord_ba_1    same, 1-based: (a-1, b-1) / (b-1, a-1)
     paircol_ab_0 / paircol_ba_0  pair (row, paircol) = (a, b)/(b, a)
     paircol_ab_1 / paircol_ba_1  same, 1-based
     divmod25_pair    pair (row, paircol) = divmod(v, 25)
     divmod50_char    char cell (row, charcol) = divmod(v, 50)
     mod21_50_char    char cell (v mod 21, v mod 50)   [mod rescue]
     mod21_25_pair    pair (v mod 21, v mod 25)        [mod rescue]
  C. Offset from anchor (16, pair targets). Anchor is chunk i's
     first or second source pair:
     offset_{first,second}_{plus,minus}_{strict,mod} (8)
       flat pair index = anchor_index +/- v; strict = range gate,
       mod = taken mod 525 [mod rescue]
     coord_offset_{first,second}_{ab,ba}_{strict,mod} (8)
       (row, paircol) = anchor (row, paircol) + (a, b) or + (b, a);
       strict = range gate, mod = row mod 21, paircol mod 25
       [mod rescue]

Validity gates (the point of the seat):
  Strict-all: if ANY of the 10 chunks lands out of range under a
  semantics, that whole extract is gate-failed: counted, never
  oracle-checked, never repaired by dropping the chunk (dropping
  would silently change length and order). Mod variants are the
  only rescue, are labelled as such above, and their validity is
  by construction, so it is no evidence for them (agent 054).
  Known in advance for the real chunks: all A forms pass
  (3 <= v <= 96, v >= 1); B 0-based/divmod/mod pass; every B
  1-based form gate-fails strict-all because chunk 10 has b = 0
  and chunk 03 has a = 0. C strict outcomes are whatever the
  printed census says; they are not pre-claimed here.

Take modes: pair targets yield 3 extracts (both chars = 20 chars,
letter only = 10, digit only = 10); char targets yield 1 extract
(10 chars). Per source at most 84 extracts (A 12 + B 24 + C 48).

Axes per extract (batches 11-12 canonical, for comparability):
  Transform T1 identity; T2 lowercase; T3 lowercase + 0->o;
            T4 O->0 first, then swapcase.
  Mirror    M0 as-is; M1 reversed.
  Encoding  E1 sha256(extract); E2 sha256(mask-frame: first 6 of
            extract tiled + '9vw04' + extract tiled/truncated to
            20 + '9vw04' = 36 chars); E3 sha256(sha256(extract)).
  Literal-WIF lane gated on 51/52 chars: extracts are 10/20 chars,
  so it gate-fails on every transformed string; those counts are
  reported, not oracle-checked.

Controls, identical pipeline (own anchors for M/G/N; shuffled
keeps the O anchors and shuffles only the digits, breaking the
digit-anchor pairing), counts reported separately:
  control_M / control_G / control_N
      that letter's 20 digits and 20 anchor positions
  control_shuffled
      random.Random(20261211).shuffle of the grey digit list

Accounting bound, asserted before any check: 5 sources x 84
extracts x 4 transforms x 2 mirrors x 3 encodings = 10,080 offered
scalar lanes at most (gate failures and harness duplicates only
reduce checked), under the hard cap 20,000 (real+controls),
harness-enforced. Exceeding the cap = truncated counters, a stop
and report, never a silent raise.

CI-only (workspace law: no local runs). Output is counts/hits
only; candidate strings, scalars and keys are never printed.
Exit code is harness.run(...): 0 = exhausted, hits 0; 2 = hit
(bare "HIT", reproduced privately from the deterministic
generation order: family real, control_M, control_G, control_N,
control_shuffled; within a family semantics in the order above,
take both/letter/digit or char, transform T1-T4, mirror M0/M1,
literal-WIF gate, then encoding E1-E3).
"""
import os
import random
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..")
GREY_DIGITS = "10219675314392290314"
GREY_CHUNKS = [10, 21, 96, 75, 31, 43, 92, 29, 3, 14]
SHUFFLE_SEED = 20261211
CAP = 20000

ROWS, CHARCOLS, PAIRCOLS, PAIRS_N = 21, 50, 25, 525
TRANSFORMS = ("T1", "T2", "T3", "T4")
MIRRORS = ("M0", "M1")
ENCODINGS = ("E1", "E2", "E3")
TAKE_MODES = ("both", "letter", "digit")  # pair targets; char: 1


def load_pairs():
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == ROWS and all(len(r) == CHARCOLS for r in rows), \
        "grid shape"
    pairs = []
    for row in rows:
        for i in range(0, CHARCOLS, 2):
            letter, digit = row[i], row[i + 1]
            assert letter.isalpha() and digit.isdigit(), "pair shape"
            pairs.append((letter, int(digit)))
    assert len(pairs) == PAIRS_N, "pair count"
    return pairs


PAIRS = load_pairs()
FLAT = "".join(letter + str(digit) for letter, digit in PAIRS)
assert len(FLAT) == ROWS * CHARCOLS, "flat length"


def source_for(letter):
    """(digits, anchor pair indices) for one letter, reading order."""
    digits = [d for ltr, d in PAIRS if ltr == letter]
    anchors = [i for i, (ltr, _d) in enumerate(PAIRS) if ltr == letter]
    assert len(digits) == 20 and len(anchors) == 20, "source size"
    return digits, anchors


def chunk_list(digits):
    """10 chunks as (a, b, v) from consecutive digit pairs."""
    assert len(digits) == 20, "digit count"
    return [(digits[i], digits[i + 1],
             10 * digits[i] + digits[i + 1])
            for i in range(0, 20, 2)]


# --- Semantics -----------------------------------------------------
# Each returns a list of 10 targets or None (strict-all gate fail).
# Pair target: ("pair", pair_index). Char target: ("char", flat_idx).

def pair_targets(indices):
    if any(not 0 <= idx < PAIRS_N for idx in indices):
        return None
    return [("pair", idx) for idx in indices]


def char_targets(cells):
    if any(not (0 <= r < ROWS and 0 <= c < CHARCOLS)
           for r, c in cells):
        return None
    return [("char", r * CHARCOLS + c) for r, c in cells]


def paircol_targets(cells):
    if any(not (0 <= r < ROWS and 0 <= pc < PAIRCOLS)
           for r, pc in cells):
        return None
    return [("pair", r * PAIRCOLS + pc) for r, pc in cells]


def semantics_list():
    """Ordered (name, group, take_count, fn(chunks, anchors))."""
    sems = []

    def add(name, group, take_count, fn):
        sems.append((name, group, take_count, fn))

    # A. Absolute pair index.
    add("abs_v", "A", 3,
        lambda ch, an: pair_targets([v for _a, _b, v in ch]))
    add("abs_v_minus1", "A", 3,
        lambda ch, an: pair_targets([v - 1 for _a, _b, v in ch]))
    add("abs_mirror_v", "A", 3,
        lambda ch, an: pair_targets([524 - v for _a, _b, v in ch]))
    add("abs_mirror_v1", "A", 3,
        lambda ch, an: pair_targets([525 - v for _a, _b, v in ch]))

    # B. Row+col coordinate.
    add("coord_ab_0", "B", 1,
        lambda ch, an: char_targets([(a, b) for a, b, _v in ch]))
    add("coord_ba_0", "B", 1,
        lambda ch, an: char_targets([(b, a) for a, b, _v in ch]))
    add("coord_ab_1", "B", 1,
        lambda ch, an: char_targets([(a - 1, b - 1)
                                     for a, b, _v in ch]))
    add("coord_ba_1", "B", 1,
        lambda ch, an: char_targets([(b - 1, a - 1)
                                     for a, b, _v in ch]))
    add("paircol_ab_0", "B", 3,
        lambda ch, an: paircol_targets([(a, b) for a, b, _v in ch]))
    add("paircol_ba_0", "B", 3,
        lambda ch, an: paircol_targets([(b, a) for a, b, _v in ch]))
    add("paircol_ab_1", "B", 3,
        lambda ch, an: paircol_targets([(a - 1, b - 1)
                                        for a, b, _v in ch]))
    add("paircol_ba_1", "B", 3,
        lambda ch, an: paircol_targets([(b - 1, a - 1)
                                        for a, b, _v in ch]))
    add("divmod25_pair", "B", 3,
        lambda ch, an: paircol_targets([divmod(v, PAIRCOLS)
                                        for _a, _b, v in ch]))
    add("divmod50_char", "B", 1,
        lambda ch, an: char_targets([divmod(v, CHARCOLS)
                                     for _a, _b, v in ch]))
    add("mod21_50_char", "B", 1,
        lambda ch, an: char_targets([(v % ROWS, v % CHARCOLS)
                                     for _a, _b, v in ch]))
    add("mod21_25_pair", "B", 3,
        lambda ch, an: paircol_targets([(v % ROWS, v % PAIRCOLS)
                                        for _a, _b, v in ch]))

    # C. Offset from anchor: flat index +/- v, strict or mod.
    for which, slot in (("first", 0), ("second", 1)):
        for sign_name, sign in (("plus", 1), ("minus", -1)):
            for wrap in ("strict", "mod"):
                def flat_offset(ch, an, slot=slot, sign=sign,
                                wrap=wrap):
                    idx = [an[2 * i + slot] + sign * ch[i][2]
                           for i in range(10)]
                    if wrap == "mod":
                        idx = [x % PAIRS_N for x in idx]
                    return pair_targets(idx)
                add("offset_{}_{}_{}".format(which, sign_name, wrap),
                    "C", 3, flat_offset)
    # C. Offset from anchor: (row, paircol) + (a, b) / (b, a).
    for which, slot in (("first", 0), ("second", 1)):
        for order in ("ab", "ba"):
            for wrap in ("strict", "mod"):
                def coord_offset(ch, an, slot=slot, order=order,
                                 wrap=wrap):
                    cells = []
                    for i in range(10):
                        a, b, _v = ch[i]
                        dr, dc = (a, b) if order == "ab" else (b, a)
                        ar, ac = divmod(an[2 * i + slot], PAIRCOLS)
                        r, pc = ar + dr, ac + dc
                        if wrap == "mod":
                            r, pc = r % ROWS, pc % PAIRCOLS
                        cells.append((r, pc))
                    return paircol_targets(cells)
                add("coord_offset_{}_{}_{}".format(which, order, wrap),
                    "C", 3, coord_offset)

    assert len(sems) == 32, "semantics count"
    assert sum(t for _n, _g, t, _f in sems) == 84, "extract bound"
    return sems


SEMANTICS = semantics_list()


def extracts_for(targets):
    """Extract strings for one semantics result, in take order."""
    if targets[0][0] == "char":
        assert all(t[0] == "char" for t in targets), "target kind"
        return ["".join(FLAT[idx] for _k, idx in targets)]
    assert all(t[0] == "pair" for t in targets), "target kind"
    both = "".join(PAIRS[idx][0] + str(PAIRS[idx][1])
                   for _k, idx in targets)
    letter = "".join(PAIRS[idx][0] for _k, idx in targets)
    digit = "".join(str(PAIRS[idx][1]) for _k, idx in targets)
    return [both, letter, digit]


def transform(s, name):
    if name == "T1":
        return s
    if name == "T2":
        return s.lower()
    if name == "T3":
        return s.lower().replace("0", "o")
    if name == "T4":
        return s.replace("O", "0").swapcase()
    raise ValueError("unknown transform")  # name is ours, safe


def tile_to(s, length):
    reps = (length + len(s) - 1) // len(s)
    return (s * reps)[:length]


def mask_frame(extract):
    """36 chars: head6 + '9vw04' + middle20 + '9vw04'."""
    frame = tile_to(extract, 6) + "9vw04" + tile_to(extract, 20) \
        + "9vw04"
    assert len(frame) == 36, "mask frame length"
    return frame


def check_encoding(h, family, extract, encoding):
    if encoding == "E1":
        h.check_string(extract, family, lanes=("sha256",))
    elif encoding == "E2":
        h.check_string(mask_frame(extract), family, lanes=("sha256",))
    elif encoding == "E3":
        h.check_string(extract, family, lanes=("sha256d",))
    else:
        raise ValueError("unknown encoding")  # name is ours, safe


def family_runner(digits, anchors):
    """Callable(harness, family) running all 32 semantics."""
    chunks = chunk_list(digits)
    assert len(anchors) == 20, "anchor count"

    def run(h, family):
        sem_valid = {"A": 0, "B": 0, "C": 0}
        sem_failed = {"A": 0, "B": 0, "C": 0}
        extracts_valid = 0
        extracts_gate_failed = 0
        literal_gate_failed = 0
        offered = 0
        for _name, group, take_count, fn in SEMANTICS:
            targets = fn(chunks, anchors)
            if targets is None:
                sem_failed[group] += 1
                extracts_gate_failed += take_count
                continue
            assert len(targets) == 10, "target count"
            sem_valid[group] += 1
            extracts = extracts_for(targets)
            assert len(extracts) == take_count, "take count"
            for extracted in extracts:
                assert len(extracted) in (10, 20), "extract length"
                extracts_valid += 1
                for tname in TRANSFORMS:
                    shaped = transform(extracted, tname)
                    for mirror in MIRRORS:
                        extract = shaped if mirror == "M0" \
                            else shaped[::-1]
                        # Literal-WIF lane, gated on 51/52 chars.
                        if len(extract) in (51, 52):
                            h.check_string(extract, family,
                                           lanes=("wif",))
                        else:
                            literal_gate_failed += 1
                        for encoding in ENCODINGS:
                            offered += 1
                            check_encoding(h, family, extract,
                                           encoding)
        assert extracts_valid + extracts_gate_failed == 84, \
            "extract accounting"
        assert offered == extracts_valid * 4 * 2 * 3, \
            "offered accounting"
        print("family={} semantics_valid_A={} semantics_valid_B={} "
              "semantics_valid_C={} semantics_gate_failed_A={} "
              "semantics_gate_failed_B={} semantics_gate_failed_C={} "
              "extracts_valid={} extracts_gate_failed={} "
              "literal_gate_failed={} offered={}".format(
                  family, sem_valid["A"], sem_valid["B"],
                  sem_valid["C"], sem_failed["A"], sem_failed["B"],
                  sem_failed["C"], extracts_valid,
                  extracts_gate_failed, literal_gate_failed, offered))

    return run


def main():
    grey_digits, grey_anchors = source_for("O")
    assert "".join(str(d) for d in grey_digits) == GREY_DIGITS, \
        "grey digits"
    assert [v for _a, _b, v in chunk_list(grey_digits)] \
        == GREY_CHUNKS, "grey chunks"

    shuffled = list(grey_digits)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey_digits), \
        "shuffled is a permutation"

    sources = OrderedDict([
        ("real", (grey_digits, grey_anchors)),
        ("control_M", source_for("M")),
        ("control_G", source_for("G")),
        ("control_N", source_for("N")),
        ("control_shuffled", (shuffled, grey_anchors)),
    ])
    # Pre-registered accounting bound, before any oracle check.
    assert len(sources) * 84 * 4 * 2 * 3 == 10080 < CAP, "cap bound"

    runners = {name: family_runner(digits, anchors)
               for name, (digits, anchors) in sources.items()}
    # harness.run passes only the harness to each callable; bind the
    # family name per source, preserving insertion (generation) order.
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            runners[name], name))
        for name in sources)

    return harness.Harness(cap=CAP).run(families)


if __name__ == "__main__":
    sys.exit(main())
