#!/usr/bin/env python3
"""Seat 163, batch 17, Round 2: colour-order = reduction order.

Rainbow-table reinterpretation: the R1-R3 reduction functions of the
author's chain diagram are read as colour-class sequencing. Colour is
a pure function of the letter (agent 158): default white/pink 445
pairs, blue M+G 40, lavender N 20, grey O 20, of 525 pairs. The four
classes are ordered, extraction takes characters class-by-class with
the grey map (2026-12-11 hint: grey numbers tell which characters to
take, and in what order), and chained reductions switch the active
class pool per round (R1, then R2, then R3).

Pre-registered orders (bounded, fixed before any run):
  Spectrum cycle S = (grey, lavender, blue, default): achromatic,
  then violet/lavender, then blue, then the pink/white default, i.e.
  increasing wavelength with grey at the achromatic end. REAL orders
  are the 8 dihedral orders of S: its 4 rotations and the 4 rotations
  of its reverse (a reduction cycle may start at any class and run
  either way round the spectrum). The other 16 permutations of the
  four classes are CONTROL orders, identical pipeline, reported as
  separate families and never merged into real totals. For R1-R3
  triples (3 distinct classes, one omitted), REAL triples are the 8
  contiguous length-3 segments of S or its reverse; the other 16
  ordered triples are controls.

Families (extracts built in memory, never printed):
  A block:          class pools concatenated in the given order,
                    within-class forward/reverse, letters/digits/pairs.
  B pool_greymap:   canonical cursor (advance by v+base mod pool, take)
                    over the class-ordered concatenation of all 525
                    pairs; map = grey digits (real) or M/G/N/shuffled
                    digits (controls, shuffled seed 20261211);
                    base 0/1, listed/sorted map, 3 representations.
  C chain_block:    R1-R3 chained reduction, block form: map digits
                    split 7/7/6 across the three rounds, each round's
                    cursor runs inside that round's class pool only;
                    cursor reset per round or carried (mod pool size);
                    base 0/1, 3 representations, map as in B.
  D chain_interleave: R1-R3 chained reduction, interleaved form: step
                    i takes from triple[i mod 3]'s pool, so the
                    reduction changes every step; single carried cursor
                    or one cursor per class; base 0/1, 3
                    representations, map as in B.

Encodings (ROSTER2 canonical): E1 sha256(extract); E2 sha256 of the
36-char mask frame (first 6 of extract tiled + token + extract
tiled/truncated to 20 + token); E3 sha256(sha256(extract)).

Budget (asserted before checking): 4,464 extracts (336 real,
672 permutation-control, 3,456 map-control) x 3 encodings = 13,392
planned oracle offers <= cap 20,000; truncated must print 0 (asserted
after the grind). Oracle checking goes through tools/ci/harness.py;
this script prints only counts/statistics/hits, never an extract,
candidate, scalar or key. On a hit the harness prints counters plus a
bare HIT line and this script exits 2 without naming the family or
candidate.

Usage (CI): python3 tools/ci/check_163_rainbow.py [path/to/grid.txt]
"""

import itertools
import random
import sys
from collections import Counter, OrderedDict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from harness import Harness  # noqa: E402

ROWS, COLS = 21, 25
NPAIRS = ROWS * COLS
CAP = 20000
TOKEN = "9vw04"
GREY_DIGITS = "10219675314392290314"
SHUFFLE_SEED = 20261211
CLASSES = ("grey", "lavender", "blue", "default")
CLASS_OF_LETTER = {"O": "grey", "N": "lavender", "M": "blue", "G": "blue"}
EXPECTED_SIZES = {"grey": 20, "lavender": 20, "blue": 40, "default": 445}
# Spectrum cycle and its reverse; real orders are their rotations.
SPECTRUM = ("grey", "lavender", "blue", "default")


def rotations(seq):
    return [tuple(seq[i:] + seq[:i]) for i in range(len(seq))]


REAL_ORDERS = rotations(SPECTRUM) + rotations(SPECTRUM[::-1])
ALL_ORDERS = list(itertools.permutations(CLASSES))
# Real R1-R3 triples: contiguous length-3 segments of the spectrum
# cycle or its reverse, at any starting point.
REAL_TRIPLES = []
for cycle in (SPECTRUM, SPECTRUM[::-1]):
    doubled = cycle + cycle
    for i in range(len(cycle)):
        REAL_TRIPLES.append(tuple(doubled[i:i + 3]))
ALL_TRIPLES = list(itertools.permutations(CLASSES, 3))


def class_of(letter):
    return CLASS_OF_LETTER.get(letter, "default")


def load_pairs(path):
    lines = [ln.strip() for ln in Path(path).read_text(
        encoding="utf-8").splitlines() if ln.strip()]
    assert len(lines) == ROWS, "expected 21 grid rows"
    pairs = []
    for ln in lines:
        assert len(ln) == 2 * COLS, "expected 50 chars per grid row"
        for c in range(COLS):
            letter, digit = ln[2 * c], ln[2 * c + 1]
            assert letter.isalpha() and letter.isupper(), "pair letter"
            assert digit.isdigit(), "pair digit"
            pairs.append((letter, int(digit)))
    assert len(pairs) == NPAIRS
    sizes = Counter(class_of(letter) for letter, _ in pairs)
    assert dict(sizes) == EXPECTED_SIZES, "colour class sizes drift"
    letter_counts = Counter(letter for letter, _ in pairs)
    for letter in ("M", "G", "N", "O"):
        assert letter_counts[letter] == 20, "special letter count"
    grey = "".join(str(d) for letter, d in pairs if letter == "O")
    assert grey == GREY_DIGITS, "grey digit sequence drift"
    return pairs


def represent(pair_list, mode):
    if mode == "letters":
        return "".join(letter for letter, _ in pair_list)
    if mode == "digits":
        return "".join(str(d) for _, d in pair_list)
    if mode == "pairs":
        return "".join(letter + str(d) for letter, d in pair_list)
    raise ValueError("unknown representation")


def tile(text, n):
    assert text, "empty extract"
    return (text * (n // len(text) + 1))[:n]


def mask_frame(extract):
    frame = tile(extract, 6) + TOKEN + tile(extract, 20) + TOKEN
    assert len(frame) == 36
    return frame


def cursor_extract(pool_pairs, map_digits, base, order, mode):
    """Canonical grey-map cursor: advance by v+base mod pool, take."""
    values = list(map_digits)
    if order == "sorted":
        values = sorted(values)
    elif order != "listed":
        raise ValueError("unknown order")
    cursor = 0
    taken = []
    for v in values:
        cursor = (cursor + v + base) % len(pool_pairs)
        taken.append(pool_pairs[cursor])
    return represent(taken, mode)


def chain_block_extract(pools, triple, map_digits, base, cursor_mode,
                        mode):
    """R1-R3 block chain: map digits split 7/7/6 across the rounds.

    Each round's cursor runs inside that round's class pool. Cursor
    mode "reset" restarts at 0 each round; "carried" keeps the cursor
    value, reduced modulo the new pool's size at the round switch.
    """
    assert len(map_digits) == 20, "map sequence length"
    chunks = ((0, 7), (7, 14), (14, 20))
    cursor = 0
    taken = []
    for round_idx, cls in enumerate(triple):
        pool = pools[cls]
        if cursor_mode == "reset":
            cursor = 0
        elif cursor_mode == "carried":
            cursor = cursor % len(pool)
        else:
            raise ValueError("unknown cursor mode")
        lo, hi = chunks[round_idx]
        for v in map_digits[lo:hi]:
            cursor = (cursor + v + base) % len(pool)
            taken.append(pool[cursor])
    return represent(taken, mode)


def chain_interleave_extract(pools, triple, map_digits, base,
                             cursor_mode, mode):
    """R1-R3 interleaved chain: step i takes from triple[i mod 3].

    Cursor mode "carried" keeps one cursor, reduced modulo the active
    pool's size at each step; "reset" keeps one cursor per class,
    each starting at 0 and advancing only on its own steps.
    """
    cursor = 0
    per_class = {cls: 0 for cls in triple}
    taken = []
    for i, v in enumerate(map_digits):
        cls = triple[i % 3]
        pool = pools[cls]
        if cursor_mode == "carried":
            cursor = (cursor % len(pool) + v + base) % len(pool)
            taken.append(pool[cursor])
        elif cursor_mode == "reset":
            per_class[cls] = (per_class[cls] + v + base) % len(pool)
            taken.append(pool[per_class[cls]])
        else:
            raise ValueError("unknown cursor mode")
    return represent(taken, mode)


def family_name(kind, is_real_order, map_label):
    """Real only for spectrum order + grey map; controls stay split."""
    if map_label is not None and map_label != "grey":
        return "control_map_%s_%s" % (map_label, kind)
    if not is_real_order:
        return "control_perm_%s" % kind
    return "real_%s" % kind


def build_extracts(pairs):
    """Ordered (family, extract) list; extracts never leave memory."""
    pools = {cls: [p for p in pairs if class_of(p[0]) == cls]
             for cls in CLASSES}
    for cls in CLASSES:
        assert len(pools[cls]) == EXPECTED_SIZES[cls], "pool size"
    by_letter = {letter: [d for lt, d in pairs if lt == letter]
                 for letter in ("M", "G", "N", "O")}
    shuffled_grey = list(by_letter["O"])
    random.Random(SHUFFLE_SEED).shuffle(shuffled_grey)
    map_sequences = OrderedDict([
        ("grey", by_letter["O"]),
        ("M", by_letter["M"]),
        ("G", by_letter["G"]),
        ("N", by_letter["N"]),
        ("shuffled", shuffled_grey),
    ])
    modes = ("letters", "digits", "pairs")
    out = []

    # A. Class-block extraction: pools concatenated in class order.
    for order in ALL_ORDERS:
        family = family_name("block", order in REAL_ORDERS, None)
        for direction in ("fwd", "rev"):
            plist = []
            for cls in order:
                block = pools[cls]
                plist.extend(block if direction == "fwd" else block[::-1])
            assert len(plist) == NPAIRS
            for mode in modes:
                out.append((family, represent(plist, mode)))

    # B. Grey map over the class-ordered 525-pair pool.
    for order in ALL_ORDERS:
        pool = []
        for cls in order:
            pool.extend(pools[cls])
        assert len(pool) == NPAIRS
        for map_label, seq in map_sequences.items():
            family = family_name("pool_greymap", order in REAL_ORDERS,
                                 map_label)
            for base in (0, 1):
                for map_order in ("listed", "sorted"):
                    for mode in modes:
                        out.append((family, cursor_extract(
                            pool, seq, base, map_order, mode)))

    # C/D. Chained R1-R3 reductions over ordered class triples.
    for triple in ALL_TRIPLES:
        is_real = triple in REAL_TRIPLES
        for map_label, seq in map_sequences.items():
            for base in (0, 1):
                for cursor_mode in ("reset", "carried"):
                    for mode in modes:
                        out.append((
                            family_name("chain_block", is_real, map_label),
                            chain_block_extract(
                                pools, triple, seq, base, cursor_mode,
                                mode)))
                        out.append((
                            family_name("chain_interleave", is_real,
                                        map_label),
                            chain_interleave_extract(
                                pools, triple, seq, base, cursor_mode,
                                mode)))
    return out, map_sequences


def reach_analysis(map_sequences):
    """Cursor-reach bound for family B (counts only).

    The cursor starts at 0 and only advances, by v+base per step, so
    after 20 steps it sits at sum(map)+20*base unless it wrapped. For
    every map here that bound is far below 525, so no wrap occurs and
    only the first (bound+1) positions of the class-ordered pool can
    ever be taken: classes placed after that prefix are unreachable,
    and permutations sharing a reachable prefix can duplicate.
    """
    for label, seq in map_sequences.items():
        total = sum(seq)
        bound = total + 20  # base=1 worst case
        assert bound < NPAIRS, "cursor could wrap the 525 pool"
        print("reach map=%s digit_sum=%d max_cursor_index_base1=%d "
              "pool=%d wraps=0" % (label, total, bound, NPAIRS))
    grey_bound = sum(map_sequences["grey"]) + 20
    reachable_counts = Counter()
    first_default = 0
    for order in ALL_ORDERS:
        offset = 0
        reachable = 0
        for cls in order:
            if offset <= grey_bound:
                reachable += 1
            offset += EXPECTED_SIZES[cls]
        reachable_counts[reachable] += 1
        if order[0] == "default":
            first_default += 1
    print("reach grey_base1 bound=%d orders_by_reachable_class_count=%s "
          "orders_default_first=%d"
          % (grey_bound, dict(sorted(reachable_counts.items())),
             first_default))


def main(argv):
    if len(argv) > 1:
        grid_path = argv[1]
    else:
        grid_path = str(Path(__file__).resolve().parents[2]
                        / "data" / "grid.txt")
    pairs = load_pairs(grid_path)

    # Pre-registration sanity: 8 real orders of 24, 8 real triples
    # of 24, all distinct.
    assert len(REAL_ORDERS) == 8 and len(set(REAL_ORDERS)) == 8
    assert len(ALL_ORDERS) == 24
    assert len(REAL_TRIPLES) == 8 and len(set(REAL_TRIPLES)) == 8
    assert len(ALL_TRIPLES) == 24
    print("agent-163 colour-order = reduction order: spectrum orders, "
          "class-by-class grey map, chained R1-R3")
    print("classes grey=20 lavender=20 blue=40 default=445 total=525 "
          "real_orders=8 control_orders=16 real_triples=8 "
          "control_triples=16")

    extracts, map_sequences = build_extracts(pairs)
    reach_analysis(map_sequences)

    categories = Counter()
    for family, _extract in extracts:
        if family.startswith("real_"):
            categories["real"] += 1
        elif family.startswith("control_perm_"):
            categories["control_perm"] += 1
        else:
            categories["control_map"] += 1
    # A 144 + B 1440 + C 1440 + D 1440 = 4464 extracts.
    assert len(extracts) == 4464, "planned extract count drift"
    assert categories["real"] == 336, "real extract count drift"
    assert categories["control_perm"] == 672, "perm control drift"
    assert categories["control_map"] == 3456, "map control drift"
    planned_offers = 3 * len(extracts)  # E1 + E2 + E3 per extract
    print("planned_extracts=%d real=%d control_perm=%d control_map=%d "
          "planned_oracle_offers=%d cap=%d"
          % (len(extracts), categories["real"],
             categories["control_perm"], categories["control_map"],
             planned_offers, CAP))
    assert planned_offers <= CAP, "pre-registered cap exceeded"

    families = OrderedDict()
    for family, extract in extracts:
        families.setdefault(family, []).append(extract)

    def make_runner(family, family_extracts):
        def run_family(harness):
            for extract in family_extracts:
                # E1 sha256 + E3 sha256d on the extract itself.
                harness.check_string(extract, family,
                                     lanes=("sha256", "sha256d"))
                # E2 sha256 of the 36-char mask frame.
                harness.check_string(mask_frame(extract), family,
                                     lanes=("sha256",))
        return run_family

    runners = OrderedDict()
    for family, family_extracts in families.items():
        runners[family] = make_runner(family, family_extracts)

    harness = Harness(cap=CAP)
    result = harness.run(runners)
    if result == 2:
        return 2
    truncated = sum(st["truncated"] for st in harness.stats.values())
    print("done truncated=%d hits=0" % truncated)
    assert truncated == 0, "truncation must be zero"
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
