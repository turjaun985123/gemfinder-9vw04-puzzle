#!/usr/bin/env python3
"""Seat 234, batch 24: spreadsheet-generation fingerprints vs real.

Question: could the 525-digit stream have been produced by an
Excel / Google Sheets workflow -- RAND / RANDBETWEEN / RANDARRAY
formulas, relative-reference copy/fill patterns, helper-column
shuffles, conditional-format manual fix-up -- and if so, which
specific formula shape?  Each lane below is one named spreadsheet
workflow, simulated as 21x25 digit grids (25 pairs/row, stream =
row-major), and scored against the recorded real fingerprint
(agent-150 F1-F8, agent-188 process census).  This is a provenance
test only: no candidate is constructed, no oracle is consulted,
candidates_checked=0.  Identifying a generator would not by itself
yield key material (agent-150 section 5).

Lanes (formula in words; RAND/RANDBETWEEN are volatile, so every
lane implicitly ends in paste-values or a screenshot before recalc):
  iid_uniform            =RANDBETWEEN(0,9) filled across/down.
                         Distributionally identical to
                         =INT(RAND()*10) and integer RANDARRAY;
                         those spellings are not separate lanes.
  round_rand9            =ROUND(RAND()*9,0): endpoints 0 and 9 at
                         half weight (1/18 vs 1/9 for 1..8).
  step_randbetween_1_9   =MOD(prev+RANDBETWEEN(1,9),10), prev =
                         digit two cells left (relative reference).
  step_randbetween_2_8   =MOD(prev+RANDBETWEEN(2,8),10).
  if_equal_plus1         amateur no-repeat fix:
                         =IF(draw=prev,MOD(draw+1,10),draw) with
                         draw=RANDBETWEEN(0,9) in a helper cell.
  bump_until_allowed     draw iid; while it repeats any of the
                         previous 3, add 1 mod 10 (nested-IF fix /
                         manual bump after conditional formatting).
  lag3_reject_stream     uniform among digits absent from previous
                         3 stream cells (helper FILTER/INDEX over
                         allowed list, or manual re-roll fix-up;
                         sequential manual replacement with a
                         uniform allowed digit is this same law).
  lag3_reject_row_reset  same, but the formula only references
                         cells in its own row, so each row start
                         is unconstrained (natural copy-across).
  lag3_reject_column     same ban applied down each digit column
                         (references cells above; fill-down first,
                         or a transposed paste), read row-major.
  shuffle_bag_blocks10   helper RAND key + SORT of 0..9, copied in
                         blocks of 10 down the stream.
  shuffle_row_2perm5     per row: two sorted-by-RAND permutations
                         of 0..9 plus the first 5 of a third.
  copy_row_down          one iid row of 25 filled/copied to all
                         21 rows (fill-handle / paste error).
  copy_col_across        one iid column of 21 copied across all
                         25 digit columns.
  sorted_rows            iid digits, each row then sorted
                         ascending (Data > Sort copy pattern).
  fill_series_plus1      start digit, then =MOD(prev+1,10) filled
                         (drag-fill increment series).

Scoring, fixed before any run.  Real values (agent-150): counts
43..61, lag-1/2/3 equality 0/0/0, mod-10 step +1 = 6, step -1
(step 9) = 28, steps {3,4,6,7} = 328/524, repeat-gap min 4 /
max 22, every length-10 window digit-count spread <= 2,
lag-10 equality 92, vertical (lag-25) equality 16/500, letter-P
phase digits inside the 6-arc {6,7,8,9,0,1} 20/20, rows with
every digit 2..3 times 17/21.  The script recomputes all of
these from data/grid.txt and asserts them, so a definition drift
fails CI instead of silently rescoring.

Per lane it prints counts only: how many of 1,200 replicates pass
each single-feature band, and how many pass the joint core
conjunction C = lag123_zero AND step1<=12 AND step9>=20 AND
pm34>=300 AND maxgap<=26 AND window10_spread<=2 AND
lag10_eq>=75 AND vertical_eq<=28 AND p_arc>=19.  The real grid
passes C.  Reading rules are pre-registered in agent-234.md:
a lane with joint count 0 is killed as the sole mechanism by
this conjunction (the per-feature counts name the killing
feature); a nonzero joint count means only "not killed by C",
never identification, and would owe transfer-metric scoring.

Cap: 15 lanes x 1,200 replicates = 18,000 simulated grids,
under the 20,000 cap.  Deterministic per-lane seeds.  Output is
counts only; no simulated grid, candidate, or key is printed.
CI-only per workspace law: not run locally by the author.
"""
import collections
import os
import random
import sys

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..")
ROWS, COLS, N = 21, 25, 525
REPS = 1200
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
P_PHASE = CYCLE.index("P")          # 17
P_ARC = frozenset((6, 7, 8, 9, 0, 1))
FEATURES = (
    "lag123_zero", "step1_le12", "step9_ge20", "pm34_ge300",
    "maxgap_le26", "window10_spread_le2", "lag10_eq_ge75",
    "vertical_eq_le28", "p_arc_ge19", "rows_balanced_ge15",
    "count_range_real_like",
)


def load_real():
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == ROWS and all(len(r) == 50 for r in rows), \
        "grid shape"
    letters, digits = [], []
    for row in rows:
        for i in range(0, 50, 2):
            assert row[i].isalpha() and row[i + 1].isdigit(), \
                "pair shape"
            letters.append(row[i])
            digits.append(int(row[i + 1]))
    assert len(digits) == N, "digit count"
    assert all(letters[i] == CYCLE[i % 26] for i in range(N)), \
        "letter cycle"
    return rows, digits


def metrics(d):
    """Fingerprint features of one 525-digit stream (counts)."""
    assert len(d) == N, "stream length"
    counts = collections.Counter(d)
    lag_eq = {k: sum(1 for i in range(k, N) if d[i] == d[i - k])
              for k in (1, 2, 3, 10, 25)}
    steps = collections.Counter((d[i] - d[i - 1]) % 10
                                for i in range(1, N))
    last, gaps = {}, []
    for i, v in enumerate(d):
        if v in last:
            gaps.append(i - last[v])
        last[v] = i
    # Every length-10 window has digit-count spread <= 2?
    win = collections.Counter(d[:10])
    spread_ok = max(win.get(v, 0) for v in range(10)) - \
        min(win.get(v, 0) for v in range(10)) <= 2
    i = 10
    while spread_ok and i < N:
        win[d[i - 10]] -= 1
        win[d[i]] += 1
        spread_ok = max(win.get(v, 0) for v in range(10)) - \
            min(win.get(v, 0) for v in range(10)) <= 2
        i += 1
    p_digits = [d[i] for i in range(P_PHASE, N, 26)]
    rows_balanced = 0
    for r in range(ROWS):
        rc = collections.Counter(d[r * COLS:(r + 1) * COLS])
        if all(2 <= rc.get(v, 0) <= 3 for v in range(10)):
            rows_balanced += 1
    return {
        "count_min": min(counts.get(v, 0) for v in range(10)),
        "count_max": max(counts.get(v, 0) for v in range(10)),
        "lag1_eq": lag_eq[1], "lag2_eq": lag_eq[2],
        "lag3_eq": lag_eq[3], "lag10_eq": lag_eq[10],
        "vertical_eq": lag_eq[25],
        "step1": steps.get(1, 0), "step9": steps.get(9, 0),
        "pm34": sum(steps.get(s, 0) for s in (3, 4, 6, 7)),
        "gap_min": min(gaps), "gap_max": max(gaps),
        "window10_spread_le2": bool(spread_ok),
        "p_arc": sum(1 for v in p_digits if v in P_ARC),
        "p_n": len(p_digits),
        "rows_balanced": rows_balanced,
    }


def feature_pass(m):
    return {
        "lag123_zero": m["lag1_eq"] == 0 and m["lag2_eq"] == 0
                       and m["lag3_eq"] == 0,
        "step1_le12": m["step1"] <= 12,
        "step9_ge20": m["step9"] >= 20,
        "pm34_ge300": m["pm34"] >= 300,
        "maxgap_le26": m["gap_max"] <= 26,
        "window10_spread_le2": m["window10_spread_le2"],
        "lag10_eq_ge75": m["lag10_eq"] >= 75,
        "vertical_eq_le28": m["vertical_eq"] <= 28,
        "p_arc_ge19": m["p_arc"] >= 19,
        "rows_balanced_ge15": m["rows_balanced"] >= 15,
        "count_range_real_like": m["count_min"] >= 40
                                 and m["count_max"] <= 64,
    }


CORE = ("lag123_zero", "step1_le12", "step9_ge20", "pm34_ge300",
        "maxgap_le26", "window10_spread_le2", "lag10_eq_ge75",
        "vertical_eq_le28", "p_arc_ge19")


# --- spreadsheet lanes: each returns one 525-digit stream --------

def gen_iid(rng):
    return [rng.randrange(10) for _ in range(N)]


def gen_round_rand9(rng):
    return [int(rng.random() * 9 + 0.5) for _ in range(N)]


def gen_step(rng, lo, hi):
    d = [rng.randrange(10)]
    for _ in range(N - 1):
        d.append((d[-1] + rng.randint(lo, hi)) % 10)
    return d


def gen_if_equal_plus1(rng):
    d = [rng.randrange(10)]
    for _ in range(N - 1):
        draw = rng.randrange(10)
        d.append((draw + 1) % 10 if draw == d[-1] else draw)
    return d


def gen_bump(rng):
    d = []
    for _ in range(N):
        v = rng.randrange(10)
        while v in d[-3:]:
            v = (v + 1) % 10
        d.append(v)
    return d


def _allowed_draw(rng, banned):
    allowed = [v for v in range(10) if v not in banned]
    return allowed[rng.randrange(len(allowed))]


def gen_lag3_stream(rng):
    d = []
    for _ in range(N):
        d.append(_allowed_draw(rng, set(d[-3:])))
    return d


def gen_lag3_row_reset(rng):
    d = []
    for _ in range(ROWS):
        row = []
        for _ in range(COLS):
            row.append(_allowed_draw(rng, set(row[-3:])))
        d.extend(row)
    return d


def gen_lag3_column(rng):
    grid = [[0] * COLS for _ in range(ROWS)]
    for c in range(COLS):
        col = []
        for r in range(ROWS):
            v = _allowed_draw(rng, set(col[-3:]))
            col.append(v)
            grid[r][c] = v
    return [grid[r][c] for r in range(ROWS) for c in range(COLS)]


def _perm(rng):
    p = list(range(10))
    rng.shuffle(p)
    return p


def gen_shuffle_blocks10(rng):
    d = []
    while len(d) < N:
        d.extend(_perm(rng))
    return d[:N]


def gen_shuffle_row(rng):
    d = []
    for _ in range(ROWS):
        d.extend(_perm(rng) + _perm(rng) + _perm(rng)[:5])
    assert len(d) == N, "row shuffle length"
    return d


def gen_copy_row_down(rng):
    return [rng.randrange(10) for _ in range(COLS)] * ROWS


def gen_copy_col_across(rng):
    col = [rng.randrange(10) for _ in range(ROWS)]
    return [col[r] for r in range(ROWS) for _ in range(COLS)]


def gen_sorted_rows(rng):
    d = []
    for _ in range(ROWS):
        d.extend(sorted(rng.randrange(10) for _ in range(COLS)))
    return d


def gen_fill_series(rng):
    start = rng.randrange(10)
    return [(start + i) % 10 for i in range(N)]


LANES = (
    ("iid_uniform", gen_iid),
    ("round_rand9", gen_round_rand9),
    ("step_randbetween_1_9", lambda rng: gen_step(rng, 1, 9)),
    ("step_randbetween_2_8", lambda rng: gen_step(rng, 2, 8)),
    ("if_equal_plus1", gen_if_equal_plus1),
    ("bump_until_allowed", gen_bump),
    ("lag3_reject_stream", gen_lag3_stream),
    ("lag3_reject_row_reset", gen_lag3_row_reset),
    ("lag3_reject_column", gen_lag3_column),
    ("shuffle_bag_blocks10", gen_shuffle_blocks10),
    ("shuffle_row_2perm5", gen_shuffle_row),
    ("copy_row_down", gen_copy_row_down),
    ("copy_col_across", gen_copy_col_across),
    ("sorted_rows", gen_sorted_rows),
    ("fill_series_plus1", gen_fill_series),
)


def main():
    rows, real = load_real()
    m = metrics(real)
    # Recorded fingerprint (agent-150 F1-F6); definition check.
    assert (m["count_min"], m["count_max"]) == (43, 61), m
    assert (m["lag1_eq"], m["lag2_eq"], m["lag3_eq"]) == (0, 0, 0), m
    assert (m["step1"], m["step9"], m["pm34"]) == (6, 28, 328), m
    assert (m["gap_min"], m["gap_max"]) == (4, 22), m
    assert m["window10_spread_le2"], m
    assert m["lag10_eq"] == 92 and m["vertical_eq"] == 16, m
    assert (m["p_arc"], m["p_n"]) == (20, 20), m
    assert m["rows_balanced"] == 15, m
    real_pass = feature_pass(m)
    assert all(real_pass[f] for f in CORE), real_pass
    digit_rows = ["".join(row[1::2]) for row in rows]
    digit_cols = ["".join(digit_rows[r][c] for r in range(ROWS))
                  for c in range(COLS)]
    print("real count_min={count_min} count_max={count_max} "
          "lag123_eq={lag1_eq}/{lag2_eq}/{lag3_eq} "
          "step1={step1} step9={step9} pm34={pm34} "
          "gap_min={gap_min} gap_max={gap_max} lag10_eq={lag10_eq} "
          "vertical_eq={vertical_eq} p_arc={p_arc}/{p_n} "
          "rows_balanced={rows_balanced} "
          "distinct_digit_rows={} distinct_digit_cols={}".format(
              len(set(digit_rows)), len(set(digit_cols)), **m))

    assert len(LANES) * REPS <= 20000, "simulation cap"
    total = 0
    for idx, (name, gen) in enumerate(LANES):
        rng = random.Random(20261212 + 234 * 1000 + idx)
        passes = collections.Counter()
        joint = 0
        for _ in range(REPS):
            fp = feature_pass(metrics(gen(rng)))
            for f in FEATURES:
                passes[f] += 1 if fp[f] else 0
            joint += 1 if all(fp[f] for f in CORE) else 0
        total += REPS
        print("lane={} reps={} joint_core={} ".format(
            name, REPS, joint) + " ".join(
            "{}={}".format(f, passes[f]) for f in FEATURES))
    print("simulated_grids={} lanes={} reps_per_lane={} "
          "candidates_checked=0 hits=0".format(
              total, len(LANES), REPS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
