"""Seat 224, batch 23, Round 3: grey residual cell 4 (agent 195
section 1A item 4) -- traversal-order match scans.

Pre-registration: agents/ROSTER3.md batch 23, seat 224; cell defined
by experiments/batch-20/agent-195.md section 1A.4, ranked earlier by
agent 130 section 2.4/3.5: column-major and serpentine
(boustrophedon) scan order under the match / match-count predicate.
Grey hint (2026-12-11): grey digits 10219675314392290314 are a map
telling which characters to take, and in what order; the sentence
does not state the order in which the grid itself is scanned.

Overlap audit (read before writing; exact prior offers are excluded
below and counted, never regenerated under a renamed axis):
  * Seat 153 DID state the transpose reading under the match
    predicate, contrary to agent 195's "unless 151-153 stated it"
    hedge: transpose pair order is exactly column-major (columns
    top-down, left-to-right), and 153 ran pair_scan_letter (20
    picks) and pair_scan_pair (20 picks = 40 chars), continuous,
    identity transform, E1/E2/E3, for real + M/G/N/shuffled. So
    column-major first-match continuous at identity length 20
    (letter) and its E2 frame (pair, frame depends only on the
    first 20 chars) are already dead and excluded here.
  * Seat 092 ran column-major first-match continuous take-letter,
    real source only: length 20 under exact/lower/reversed/repair
    transforms hashed sha256/sha256d/blake2s, and length 52 under
    exact/lower/reversed/repair hashed sha256 plus a literal-WIF
    gate on exact/repair. The offers of ours that coincide (real,
    length 20, T2/T3 E1/E3 -- T3 equals T2 on a letter-only
    extract; real, length 52, T1/T2 E1; real, length 52, T1
    literal gate) are excluded. Reversed/repair/blake2s forms are
    not in this seat's axes at all.
  * Seat 157 ran match-count only on forward and both_rev pools;
    seat 122 restart only in reading order; seat 093 hashed
    boustrophedon readings as passphrases, never as scan picks.
    Serpentine under either predicate, match-count under any
    traversal order, and restart under any traversal order are
    therefore new coverage, as are pair take at 52, lengths
    36/51, and T2-T4 on every traversal extract except the 092
    cells named above.

Declared generation (fixed before any count exists; identical
pipeline for every source, counts separate, never merged):
  Traversals (pool = all 525 pairs, permuted; asserted):
    col_major       c 0..24 outer, r 0..20 inner (down columns)
    row_serpentine  r 0..20; c ascending on even r, descending
                    on odd r (boustrophedon rows)
    col_serpentine  c 0..24; r ascending on even c, descending
                    on odd c (boustrophedon columns)
    Forward traversal only: reversed traversals, row/column-
    reversed-only orders (dihedral, seats 151-153) and char-grid
    scans are declared out of scope, not silently dropped.
  Semantics:
    match        first pair whose digit equals the sought digit
                 (seat 074/121 predicate, new pool orders)
    match_count  the d-th such pair (seat 157 predicate and axes
                 verbatim: zero rule first/tenth/nopick)
    State continuous (pointer starts at traversal index 0, moves
    past each pick, wraps) / restart (rescan from index 0 per
    pick; a repeated digit re-picks the same pair -- stated
    degeneracy, counted as duplicates, not signal). Take letter
    or pair (digit-take excluded: it returns the sought digit).
    Counting wraps around the pool, so a d-th match always
    exists (each source digit occurs at its own anchor pair).
  Sources (5): real grey O digits in original reading order
    (source-order variants are residual cell 3, not this seat),
    control_M / control_G / control_N (that letter's pair digits,
    reading order), control_shuffled (random.Random(20261211)
    shuffle of the grey digit list, batches 11-12 convention).
    Pool is unrestricted all-525 for every source: pool-restricted
    scans are residual cell 1, neighbour takes cell 5.
  Extracts: 3 traversals x (match 2 states x 2 takes +
    match_count 2 states x 3 zero rules x 2 takes) = 48 per
    source, 240 total, each 52 chars (52 letter picks or 26 pair
    picks); take lengths 20/36/51/52 are prefixes.
  Transforms (ROSTER2 canonical, seat 121): T1 identity;
    T2 lowercase; T3 lowercase + 0->o; T4 O->0 first, then
    swapcase. Extract reversal is out of scope (seat 152
    territory), a stated limit. Known degeneracies (harness
    counts duplicates, not signal): T3 == T2 on letter-only
    extracts; E2 frame depends only on the first 20 chars.
  Lanes per shaped extract: E1 sha256 and E3 sha256d at each
    length 20/36/51/52; E2 sha256(mask frame: head6 + '9vw04' +
    middle20 + '9vw04' = 36 chars, seat 121 convention) once, at
    length 20 (identical frame at other lengths, declared);
    literal-WIF gate at lengths 51/52 (gate-failed counted, never
    oracle-checked; gate-passed offered via the harness wif lane).
    No KDF tail (dead, seats 182/184 via agent 195) and no
    fragment census (seat 190 lane, separate programme).

Counts (exact by construction, asserted in code): per extract
4 transforms x 9 encoding offers = 36, plus 8 literal gate
evaluations. Gross encoding offers 240 x 36 = 8,640; excluded
overlap 26 (letter cell: T1 length-20 E1/E2/E3 x 5 sources = 15,
plus real-only T2/T3 length-20 E1/E3 and T1/T2 length-52 E1 = 6;
pair cell: T1 E2 x 5 sources = 5), so offered = 8,614 (real
1,718; each control 1,724). Literal gate evaluations 240 x 8 - 1
excluded (real T1 length 52) = 1,919 (real 383; controls 384).
Even if every gate passed, total offers 8,614 + 1,919 = 10,533
<= cap 20,000, so truncated = 0 by construction; the harness cap
is a backstop, not a truncation plan.

CI-only (workspace law: no local runs; not run by its author).
Output is counts/hits only; candidate strings, scalars and keys
are never printed, logged or put in an assertion message. Exit
code is harness.run(...): 0 = exhausted, hits 0; 2 = hit or
relation hit (bare HIT / RELATION_HIT, reproduced privately from
the deterministic order: family real, control_M, control_G,
control_N, control_shuffled; within a family traversal
col_major/row_serpentine/col_serpentine, semantics
match/match_count, state continuous/restart, zero rule
first/tenth/nopick (match_count only), take letter/pair,
transform T1-T4, length 20/36/51/52, lanes E1, E2 (length 20
only), E3, literal gate (51/52 only), minus the excluded cells).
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
SHUFFLE_SEED = 20261211
LENGTHS = (20, 36, 51, 52)
TRANSFORMS = ("T1", "T2", "T3", "T4")
TRAVERSALS = ("col_major", "row_serpentine", "col_serpentine")
CAP = 20000


def load_pair_grid():
    """21 rows x 25 pairs of (letter, digit int), reading order."""
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), \
        "grid shape"
    grid = []
    for row in rows:
        pairs = []
        for i in range(0, 50, 2):
            letter, digit = row[i], row[i + 1]
            assert letter.isalpha() and digit.isdigit(), "pair shape"
            pairs.append((letter, int(digit)))
        assert len(pairs) == 25, "row pair count"
        grid.append(pairs)
    return grid


GRID = load_pair_grid()
PAIRS = [pair for row in GRID for pair in row]
assert len(PAIRS) == 525, "pair count"


def traversal_coords(name):
    """(row, col) visit order for one declared traversal."""
    if name == "col_major":
        coords = [(r, c) for c in range(25) for r in range(21)]
    elif name == "row_serpentine":
        coords = []
        for r in range(21):
            cols = range(25) if r % 2 == 0 else range(24, -1, -1)
            coords.extend((r, c) for c in cols)
    elif name == "col_serpentine":
        coords = []
        for c in range(25):
            rows = range(21) if c % 2 == 0 else range(20, -1, -1)
            coords.extend((r, c) for r in rows)
    else:
        raise ValueError("unknown traversal")  # name is ours, safe
    assert len(coords) == 525, "traversal length"
    assert sorted(coords) == [(r, c) for r in range(21)
                               for c in range(25)], \
        "traversal is a permutation of the grid"
    return coords


def pool_for(name):
    return [GRID[r][c] for (r, c) in traversal_coords(name)]


POOLS = OrderedDict((name, pool_for(name)) for name in TRAVERSALS)
# The three orders are genuinely distinct sequences of cells, and
# col_major is not reading order (else this seat would be a re-run).
assert len(set(tuple(traversal_coords(n)) for n in TRAVERSALS)) == 3, \
    "traversal orders distinct"
assert traversal_coords("col_major") != [(r, c) for r in range(21)
                                          for c in range(25)], \
    "col_major differs from reading order"


def digits_for(letter):
    """Digit sequence of one letter's pairs, reading order."""
    digits = [digit for ltr, digit in PAIRS if ltr == letter]
    assert len(digits) == 20, "digit count"
    return digits


def units_needed(length, unit_chars):
    return (length + unit_chars - 1) // unit_chars


def scan_extract(digits, pool, semantics, state, zero_rule, take):
    """52-char extract under match or match-count over one pool.

    digits cycles; counting wraps around the pool. Continuous
    state moves the pointer past each pick; restart rescans from
    pool index 0. zero_rule applies to match_count only (match
    always takes the first matching pair, including for d = 0).
    """
    assert len(digits) == 20, "source digit count"
    assert len(pool) == 525, "pool size"
    unit_chars = 2 if take == "pair" else 1
    need = units_needed(52, unit_chars)
    picked = []
    ptr = 0
    k = 0
    guard = 0
    while len(picked) < need:
        guard += 1
        assert guard <= 10000, "scan guard"
        d = digits[k % len(digits)]
        k += 1
        if semantics == "match":
            target = 1
        elif d == 0 and zero_rule == "nopick":
            continue
        elif d == 0 and zero_rule == "first":
            target = 1
        elif d == 0 and zero_rule == "tenth":
            target = 10
        else:
            target = d
        start = 0 if state == "restart" else ptr
        seen = 0
        idx = start
        for step in range(525 * 11):
            idx = (start + step) % 525
            if pool[idx][1] == d:
                seen += 1
                if seen == target:
                    break
        else:
            raise AssertionError("scan search bound")
        letter, digit = pool[idx]
        picked.append(letter + str(digit) if take == "pair"
                      else letter)
        ptr = (idx + 1) % 525
    extract = "".join(picked)[:52]
    assert len(extract) == 52, "scan extract length"
    return extract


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


def mask_frame(shaped20):
    """36 chars: head6 + '9vw04' + middle20 + '9vw04'."""
    assert len(shaped20) == 20, "frame input length"
    frame = tile_to(shaped20, 6) + "9vw04" + shaped20 + "9vw04"
    assert len(frame) == 36, "mask frame length"
    return frame


def is_excluded(is_real, traversal, semantics, state, take,
                transform_name, length, lane):
    """Exact prior offers (seats 092/153), counted, not re-run.

    Only the column-major first-match continuous cell overlaps;
    lane is E1/E2/E3 or GATE. See the module docstring audit.
    """
    if (traversal, semantics, state) != ("col_major", "match",
                                         "continuous"):
        return False
    if take == "letter":
        if transform_name == "T1" and length == 20 \
                and lane in ("E1", "E2", "E3"):
            return True            # seat 153, all sources
        if is_real and length == 20 \
                and transform_name in ("T2", "T3") \
                and lane in ("E1", "E3"):
            return True            # seat 092 lower (T3 == T2 here)
        if is_real and length == 52 \
                and transform_name in ("T1", "T2") and lane == "E1":
            return True            # seat 092 exact/lower sha256
        if is_real and length == 52 and transform_name == "T1" \
                and lane == "GATE":
            return True            # seat 092 literal gate, exact
        return False
    # take == "pair": seat 153 hashed the 40-char pair extract;
    # only its E2 frame (first-20-chars only) coincides with ours.
    return transform_name == "T1" and length == 20 and lane == "E2"


def new_counters():
    return {"extracts": 0, "encoding_offers": 0,
            "excluded_overlap": 0, "literal_gate_evals": 0,
            "literal_gate_excluded": 0, "literal_gate_failed": 0,
            "literal_gate_passed": 0}


def offer_extract(h, family, is_real, traversal, semantics, state,
                  take, extract52, counters):
    """Offer one extract: T1-T4 x lengths x E1/E2/E3 + gate."""
    assert len(extract52) == 52, "offer extract length"
    for transform_name in TRANSFORMS:
        shaped52 = transform(extract52, transform_name)
        for length in LENGTHS:
            shaped = shaped52[:length]
            lanes = [("E1", shaped, ("sha256",))]
            if length == 20:
                lanes.append(("E2", mask_frame(shaped),
                              ("sha256",)))
            lanes.append(("E3", shaped, ("sha256d",)))
            for lane, text, harness_lanes in lanes:
                if is_excluded(is_real, traversal, semantics, state,
                               take, transform_name, length, lane):
                    counters["excluded_overlap"] += 1
                    continue
                h.check_string(text, family, lanes=harness_lanes)
                counters["encoding_offers"] += 1
            if length in (51, 52):
                if is_excluded(is_real, traversal, semantics, state,
                               take, transform_name, length, "GATE"):
                    counters["literal_gate_excluded"] += 1
                    continue
                counters["literal_gate_evals"] += 1
                if harness.literal_wif_scalar(shaped) is None:
                    counters["literal_gate_failed"] += 1
                else:
                    counters["literal_gate_passed"] += 1
                    h.check_string(shaped, family, lanes=("wif",))


def family_runner(family, digits):
    is_real = family == "real"

    def run(h):
        counters = new_counters()
        for traversal in TRAVERSALS:
            pool = POOLS[traversal]
            variants = []
            for state in ("continuous", "restart"):
                for take in ("letter", "pair"):
                    variants.append(("match", state, None, take))
            for state in ("continuous", "restart"):
                for zero_rule in ("first", "tenth", "nopick"):
                    for take in ("letter", "pair"):
                        variants.append(("match_count", state,
                                         zero_rule, take))
            assert len(variants) == 16, "variants per traversal"
            for semantics, state, zero_rule, take in variants:
                extract = scan_extract(digits, pool, semantics,
                                       state, zero_rule, take)
                counters["extracts"] += 1
                offer_extract(h, family, is_real, traversal,
                              semantics, state, take, extract,
                              counters)
        assert counters["extracts"] == 48, "extracts per source"
        want_offers = 1718 if is_real else 1724
        want_excluded = 10 if is_real else 4
        want_gates = 383 if is_real else 384
        assert counters["encoding_offers"] == want_offers, \
            "encoding offers per source"
        assert counters["excluded_overlap"] == want_excluded, \
            "excluded overlap per source"
        assert counters["literal_gate_evals"] == want_gates, \
            "literal gates per source"
        assert counters["literal_gate_excluded"] == \
            (1 if is_real else 0), "excluded gates per source"
        assert counters["literal_gate_failed"] \
            + counters["literal_gate_passed"] == want_gates, \
            "gate accounting"
        print("family={} extracts={} encoding_offers={} "
              "excluded_overlap={} literal_gate_evals={} "
              "literal_gate_excluded={} literal_gate_failed={} "
              "literal_gate_passed={}".format(
                  family, counters["extracts"],
                  counters["encoding_offers"],
                  counters["excluded_overlap"],
                  counters["literal_gate_evals"],
                  counters["literal_gate_excluded"],
                  counters["literal_gate_failed"],
                  counters["literal_gate_passed"]))

    return run


def main():
    grey = digits_for("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"

    shuffled = list(grey)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey), "shuffled permutation"

    families = OrderedDict([
        ("real", family_runner("real", grey)),
        ("control_M", family_runner("control_M", digits_for("M"))),
        ("control_G", family_runner("control_G", digits_for("G"))),
        ("control_N", family_runner("control_N", digits_for("N"))),
        ("control_shuffled",
         family_runner("control_shuffled", shuffled)),
    ])
    # Worst case (every literal gate passes) stays under the cap:
    # 8,614 encoding offers + 1,919 gate offers = 10,533 <= 20,000.
    assert 8614 + 1919 <= CAP, "pre-registered cap"
    print("pre_registered_encoding_offers=8614 "
          "literal_gate_evals=1919 excluded_overlap=26 cap={}"
          .format(CAP))
    return harness.Harness(cap=CAP).run(families)


if __name__ == "__main__":
    sys.exit(main())
