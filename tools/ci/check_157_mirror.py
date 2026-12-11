"""Seat 157, batch 16, Round 2: mirror + fixed-N skip cipher, plus
the match-count scan sub-family ranked top untested by agent 130.

Pre-registration: agents/ROSTER2.md batch 16, agent 157. Hints used:
mirror (2025-01-04; 2026-12-11 identical-faces image), skip cipher
(2026-03-01 "Every Nth character ... fixed interval skip cipher"),
grey map (2026-12-11: grey digits 10219675314392290314 tell which
characters to take, and in what order). Agent 130 section 2.4/3.1:
match-count scan (take the d-th matching pair) is the strongest
scan cell neither seat 074 nor batch 13 stated; it is included here
as a named sub-family with its own variants and controls.

FAMILY 1: mirror_skip (no digit source, hence no M/G/N control).
  Mirrored sequences (10), pair grid P[r][c], r in 0..20, c in 0..24:
    row_rev  P[r][24-c]   (left-right mirror, reading order)
    col_rev  P[20-r][c]   (top-bottom mirror, reading order)
    both_rev P[20-r][24-c] (180-degree turn; equals the reversed
             525-pair sequence, stated as a degeneracy, not hidden)
  Units per mirror op (3): letters (525 chars), pairs (525 units of
  2 chars, letter then digit), digits (525 chars). Plus post_rev:
  the 267-char alnum post pool of check_109/check_124, reversed.
  Total sequences 3*3 + 1 = 10.
  Fixed-N every-Nth extraction, N pre-registered in two tiers:
    Tier A: N = 2..12, every offset 0..N-1 (exhaustive offset;
            sum of N over 2..12 = 77 combos). Small N is where a
            by-eye skip and the length closures live (525/10 ~ 52,
            525/15 ~ 36, 525/26 ~ 20).
    Tier B: N = 13..52, offsets {0, N-1} only (80 combos): the two
            canonical readings, "take the 1st, then every Nth" and
            "take the Nth, 2Nth, ...". Other Tier-B offsets are
            declared out of scope for this seat, not shopped later.
  Extract = units at indices offset, offset+N, offset+2N, ...,
  enough units for 52 chars (52 units, or 26 pair-units), joined
  and truncated to 52 chars. Take lengths 20/36/51/52 are prefixes.
  Wrap vs no-wrap: where offset+(needed-1)*N < sequence length the
  two forms are character-identical, so the extract is offered once
  and counted nowrap_full; where no-wrap would run short, only the
  wrap form (indices mod sequence length) is offered and the cell
  is counted wrap_needed. No duplicate offers, no short extracts.
  Extracts: 10 sequences * (77 + 80) = 1,570.

FAMILY 2: match_count (agent 130 ranked-remaining item 1).
  For each source digit d in order (cycling): scan the pair pool,
  count pairs whose digit equals d, take the d-th such pair.
  Variants, pre-registered as a full cross-product (24 per source):
    direction  forward pool / mirrored pool (both_rev pair order)
    state      continuous pointer (starts at pool index 0, moves
               past each pick, wraps) / restart (every pick scans
               from pool index 0)
    zero rule  d=0 reads as first match / tenth match / no pick
               (digit skipped, cycling continues until the take
               length is reached; extract length unchanged)
    take unit  letter / pair (digit-take excluded by construction:
               it returns the source digit itself, no information)
  Take lengths 20/36/51/52 chars as prefixes of the 52-char extract
  (52 letter picks, or 26 pair picks truncated to 52 chars).
  Sources (5), identical pipeline, counts separate, never merged:
  real grey O digits, control_M, control_G, control_N (that
  letter's pair digits, reading order), control_shuffled
  (random.Random(20261211).shuffle of the grey digit list).
  Extracts: 5 sources * 24 = 120.

LANES (both families, identity transform only):
  E1 sha256(extract) at each length 20/36/51/52 (4 offers);
  E2 sha256(mask frame) offered once per extract, at length 20:
     head6 + '9vw04' + middle20 + '9vw04' = 36 chars, head/middle
     tiled from the extract (check_121 convention). For lengths
     36/51/52 the frame is identical (same first 20 chars), so
     re-offering would be pure duplicates; declared, not hidden.
  E3 sha256(sha256(extract)) at each length (4 offers).
  Literal-WIF gate at lengths 51/52: gate-failed counted, never
  oracle-checked; gate-passed offered through the wif lane.
  Per extract: 9 encoding offers + 2 literal gate evaluations.

COUNTS (exact by construction, asserted in code):
  mirror_skip encoding offers 1,570*9 = 14,130; literal gates 3,140.
  match_count encoding offers 120*9 = 1,080 (216 per source);
  literal gates 240 (48 per source).
  Total encoding offers 15,210. Even if every literal gate passed
  (3,380 more), total offers 18,590 <= cap 20,000, so truncated
  must be 0; the harness cap is a backstop, not a truncation plan.
  No priority truncation is needed and none is applied.

Overlap: forward first-match scanning (seat 074 A / seat 121) is
not regenerated: match-count picks differ whenever any source
digit exceeds 1, which holds for every source here. Forward-pool
skip extraction (seat 124 territory) is not regenerated: family 1
sequences are mirrored only. Lowercase/0-repair transforms are out
of scope for this seat (identity only); that is a stated limit.

CI-only (workspace law: no local runs). Output is counts/hits
only; candidate strings, scalars and keys are never printed.
Exit code is harness.run(...): 0 = exhausted, hits 0; 2 = hit
(bare "HIT", reproduced privately from the deterministic order:
family mirror_skip, mc_real, mc_control_M, mc_control_G,
mc_control_N, mc_control_shuffled; within mirror_skip: sequence
row_rev/col_rev/both_rev x letters/pairs/digits, then post_rev;
then Tier A N ascending, offset ascending; then Tier B likewise;
within match_count: direction, state, zero rule, take unit, in
the orders listed above; within an extract: length 20/36/51/52,
lanes E1, E2 (length 20 only), E3, literal gate (51/52 only)).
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
CAP = 20000

# Post pool: alnum chars of the original post text, exactly as
# defined and asserted in check_109_cross.py (public post text).
POST_POOL = (
    "TodayIwantedtodosomethingspecial"
    "IvebeeninBitcoinformanyyearsnow"
    "AndIvelovedit"
    "Iwanttohaveyouallthechancetowin"
    "002bitcoin200000"
    "bestoflucktoyouall"
    "Everythingfortheprivatekeycanbefoundwithinthismessage"
    "Addressshowingproofoffunds9vw04"
    "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v"
)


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
assert len(POST_POOL) == 267, "post pool length"


def mirrored_pairs(op):
    """Pair sequence under one mirror op, reading order."""
    if op == "row_rev":
        seq = [GRID[r][24 - c] for r in range(21) for c in range(25)]
    elif op == "col_rev":
        seq = [GRID[20 - r][c] for r in range(21) for c in range(25)]
    elif op == "both_rev":
        seq = [GRID[20 - r][24 - c]
               for r in range(21) for c in range(25)]
    else:
        raise ValueError("unknown mirror op")  # name is ours, safe
    assert len(seq) == 525, "mirrored sequence length"
    return seq


def units_for(pairs, unit):
    if unit == "letters":
        return [letter for letter, _digit in pairs]
    if unit == "pairs":
        return [letter + str(digit) for letter, digit in pairs]
    if unit == "digits":
        return [str(digit) for _letter, digit in pairs]
    raise ValueError("unknown unit")  # name is ours, safe


def sequences():
    """Ordered name -> unit list for the 10 mirrored sequences."""
    seqs = OrderedDict()
    for op in ("row_rev", "col_rev", "both_rev"):
        pairs = mirrored_pairs(op)
        for unit in ("letters", "pairs", "digits"):
            seqs[op + "_" + unit] = units_for(pairs, unit)
    seqs["post_rev"] = list(POST_POOL[::-1])
    assert len(seqs) == 10, "sequence count"
    return seqs


def skip_combos():
    """Pre-registered (N, offset) list: Tier A then Tier B."""
    combos = []
    for n in range(2, 13):                    # Tier A: all offsets
        for offset in range(n):
            combos.append((n, offset))
    assert len(combos) == 77, "tier A combo count"
    for n in range(13, 53):                   # Tier B: 0 and N-1
        combos.append((n, 0))
        combos.append((n, n - 1))
    assert len(combos) == 157, "skip combo count"
    return combos


def units_needed(length, unit_chars):
    return (length + unit_chars - 1) // unit_chars


def skip_extract(units, n, offset):
    """52-char wrap-form extract; also the no-wrap census per length.

    Returns (extract52, nowrap_full_cells, wrap_needed_cells) where
    the census counts the 4 take lengths: a length is nowrap_full
    iff its last index stays inside the sequence (then wrap and
    no-wrap extracts are identical for that length).
    """
    unit_chars = len(units[0])
    need = units_needed(52, unit_chars)
    picked = [units[(offset + i * n) % len(units)]
              for i in range(need)]
    extract = "".join(picked)[:52]
    assert len(extract) == 52, "skip extract length"
    nowrap_full = 0
    wrap_needed = 0
    for length in LENGTHS:
        last = offset + (units_needed(length, unit_chars) - 1) * n
        if last < len(units):
            nowrap_full += 1
        else:
            wrap_needed += 1
    assert nowrap_full + wrap_needed == len(LENGTHS), "census cells"
    return extract, nowrap_full, wrap_needed


def digits_for(letter):
    """Digit sequence of one letter's pairs, reading order."""
    digits = [digit for ltr, digit in PAIRS if ltr == letter]
    assert len(digits) == 20, "digit count"
    return digits


def match_count_extract(digits, pool, state, zero_rule, take):
    """52-char extract: take the d-th matching pair per source digit.

    digits cycles; pool wraps while counting matches, so a d-th
    match always exists (each source digit occurs in the pool at
    least at its own anchor pair). Continuous state moves the
    pointer past each pick; restart rescans from pool index 0.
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
        assert guard <= 10000, "match-count guard"
        d = digits[k % len(digits)]
        k += 1
        if d == 0 and zero_rule == "nopick":
            continue
        if d == 0 and zero_rule == "first":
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
            raise AssertionError("match-count search bound")
        letter, digit = pool[idx]
        picked.append(letter + str(digit) if take == "pair"
                      else letter)
        ptr = (idx + 1) % 525
    extract = "".join(picked)[:52]
    assert len(extract) == 52, "match-count extract length"
    return extract


def tile_to(s, length):
    reps = (length + len(s) - 1) // len(s)
    return (s * reps)[:length]


def mask_frame(shaped20):
    """36 chars: head6 + '9vw04' + middle20 + '9vw04'."""
    assert len(shaped20) == 20, "frame input length"
    frame = tile_to(shaped20, 6) + "9vw04" + shaped20 + "9vw04"
    assert len(frame) == 36, "mask frame length"
    return frame


def offer_extract(h, family, extract52, counters):
    """Offer one extract at lengths 20/36/51/52 through E1/E2/E3
    plus the literal-WIF gate at 51/52. Counts only."""
    assert len(extract52) == 52, "offer extract length"
    for length in LENGTHS:
        shaped = extract52[:length]
        h.check_string(shaped, family, lanes=("sha256",))       # E1
        counters["encoding_offers"] += 1
        if length == 20:
            h.check_string(mask_frame(shaped), family,
                           lanes=("sha256",))                    # E2
            counters["encoding_offers"] += 1
        h.check_string(shaped, family, lanes=("sha256d",))      # E3
        counters["encoding_offers"] += 1
        if length in (51, 52):
            counters["literal_gate_evals"] += 1
            if harness.literal_wif_scalar(shaped) is None:
                counters["literal_gate_failed"] += 1
            else:
                counters["literal_gate_passed"] += 1
                h.check_string(shaped, family, lanes=("wif",))


def new_counters():
    return {"extracts": 0, "encoding_offers": 0,
            "literal_gate_evals": 0, "literal_gate_failed": 0,
            "literal_gate_passed": 0}


def mirror_skip_runner():
    seqs = sequences()
    combos = skip_combos()

    def run(h):
        counters = new_counters()
        nowrap_full_cells = 0
        wrap_needed_cells = 0
        for _name, units in seqs.items():
            for n, offset in combos:
                extract, full, needed = skip_extract(units, n, offset)
                nowrap_full_cells += full
                wrap_needed_cells += needed
                counters["extracts"] += 1
                offer_extract(h, "mirror_skip", extract, counters)
        assert counters["extracts"] == 1570, "mirror extract count"
        assert counters["encoding_offers"] == 14130, "mirror offers"
        assert counters["literal_gate_evals"] == 3140, "mirror gates"
        assert nowrap_full_cells + wrap_needed_cells == 1570 * 4, \
            "mirror census total"
        print("family=mirror_skip extracts={} encoding_offers={} "
              "literal_gate_evals={} literal_gate_failed={} "
              "literal_gate_passed={} nowrap_full_cells={} "
              "wrap_needed_cells={}".format(
                  counters["extracts"], counters["encoding_offers"],
                  counters["literal_gate_evals"],
                  counters["literal_gate_failed"],
                  counters["literal_gate_passed"],
                  nowrap_full_cells, wrap_needed_cells))

    return run


def match_count_runner(family, digits):
    pools = OrderedDict([
        ("forward", PAIRS),
        ("mirrored", mirrored_pairs("both_rev")),
    ])

    def run(h):
        counters = new_counters()
        for _direction, pool in pools.items():
            for state in ("continuous", "restart"):
                for zero_rule in ("first", "tenth", "nopick"):
                    for take in ("letter", "pair"):
                        extract = match_count_extract(
                            digits, pool, state, zero_rule, take)
                        counters["extracts"] += 1
                        offer_extract(h, family, extract, counters)
        assert counters["extracts"] == 24, "match-count extracts"
        assert counters["encoding_offers"] == 216, "match-count offers"
        assert counters["literal_gate_evals"] == 48, "match-count gates"
        print("family={} extracts={} encoding_offers={} "
              "literal_gate_evals={} literal_gate_failed={} "
              "literal_gate_passed={}".format(
                  family, counters["extracts"],
                  counters["encoding_offers"],
                  counters["literal_gate_evals"],
                  counters["literal_gate_failed"],
                  counters["literal_gate_passed"]))

    return run


def main():
    grey = digits_for("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"

    shuffled = list(grey)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey), "shuffled is a permutation"

    families = OrderedDict([
        ("mirror_skip", mirror_skip_runner()),
        ("mc_real", match_count_runner("mc_real", grey)),
        ("mc_control_M",
         match_count_runner("mc_control_M", digits_for("M"))),
        ("mc_control_G",
         match_count_runner("mc_control_G", digits_for("G"))),
        ("mc_control_N",
         match_count_runner("mc_control_N", digits_for("N"))),
        ("mc_control_shuffled",
         match_count_runner("mc_control_shuffled", shuffled)),
    ])
    return harness.Harness(cap=CAP).run(families)


if __name__ == "__main__":
    sys.exit(main())
