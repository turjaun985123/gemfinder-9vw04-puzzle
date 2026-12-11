#!/usr/bin/env python3
"""Agent 144 (batch 15): shuffle-bag / permutation-block generators.

Simulates permutation-block digit generators at block sizes
B in {10, 20, 25, 26, 50} against the real 525-digit stream
(data/grid.txt, row-major, letters stripped):

  plain                 fresh shuffled bag per block, no constraints
                        (independent blocks; boundary unconstrained)
  greedy_internal       sequential draw without replacement from the
                        bag, uniform among remaining copies whose
                        digit is not among the previous 3 *within the
                        block*; block restarted on dead end. Boundary
                        pairs are unconstrained, so lag-1..3 equality
                        can only occur across a boundary.
  greedy_boundary       same, but the previous-3 ban carries across
                        the block boundary (no replacement of recent
                        digits across the boundary either).
  rejection_boundary    whole-block reshuffle until internal+boundary
                        lag-1..3 equality is absent (uniform over
                        constrained blocks; B=10,20 only -- acceptance
                        is ~e^-5 or worse for larger B).
  *_fixed (B=25,26)     extra copies always on digits 0..rem-1 instead
                        of a uniformly random extra set per block
                        (label-asymmetric composition control).

Bag composition: base = B//10 copies of every digit, plus one extra
copy of rem = B%10 digits (random set per block, or fixed set).

Also a deterministic census of the REAL stream over every block
alignment offset for each B: fraction of full blocks exactly matching
bag composition, mean within-block count spread, boundary lag-1
equality and boundary +1-step counts. This tests block-boundary
alignment in the real data (including a cropped-stream offset)
without any simulation.

Pre-registered caps: 21 variants x 500 replicates = 10,500 simulated
streams (hard cap 20,000); cumulative per-variant block-attempt
budget 200,000 (greedy/plain) or 1,000,000 (rejection reshuffles,
whose acceptance rate is a few percent); a variant exceeding its
budget is reported truncated and marked inconclusive, never silently
dropped. Statistics only: no oracle candidates, nothing key-shaped.
Stdlib only, deterministic seeds. Not run locally (workspace law).
"""

import random
import statistics
import sys
from pathlib import Path

N_DIGITS = 525
REPLICATES = 500
STREAM_CAP = 20000
ATTEMPT_BUDGET = 200000
REJECTION_ATTEMPT_BUDGET = 1000000
BASE_SEED = 144144
BLOCKS = (10, 20, 25, 26, 50)
P_PHASE = 17  # letter P in the 26-cycle, 0-based (agent-045/076)

METRICS = (
    "count_range",
    "lag_eq_1",
    "lag_eq_2",
    "lag_eq_3",
    "lag_eq_block",
    "step0_mod",
    "plus1_mod",
    "minus1_mod",
    "share34_mod",
    "mean_abs_step",
    "gap_min",
    "frac_gap_8_11",
    "win10_spread_max",
    "rows_balanced",
    "p_distinct",
    "p_best5arc_frac",
    "p_best6arc_frac",
    "min_phase_distinct",
    "max_phase_best5arc_frac",
    "block_spread_mean",
    "exact_block_frac",
    "boundary_eq",
    "boundary_plus1",
)

# Core metrics for the plausibility verdict (agent file, pre-registered).
CORE = (
    "count_range", "lag_eq_1", "lag_eq_2", "lag_eq_3", "plus1_mod",
    "share34_mod", "gap_min", "win10_spread_max", "rows_balanced",
    "p_best6arc_frac", "max_phase_best5arc_frac", "block_spread_mean",
)


def load_digits(path):
    text = Path(path).read_text(encoding="utf-8")
    return [int(ch) for ch in text if ch.isdigit()]


def best_arc_frac(digits, arc):
    counts = [0] * 10
    for d in digits:
        counts[d] += 1
    best = 0
    for start in range(10):
        total = sum(counts[(start + k) % 10] for k in range(arc))
        if total > best:
            best = total
    return best / len(digits)


def block_stats(d, block, start):
    """Composition/boundary stats for full blocks beginning at start."""
    spreads = []
    exact = 0
    boundary_eq = 0
    boundary_plus1 = 0
    pos = start
    while pos + block <= len(d):
        counts = [0] * 10
        for x in d[pos:pos + block]:
            counts[x] += 1
        spread = max(counts) - min(counts)
        spreads.append(spread)
        if spread <= (1 if block % 10 else 0):
            exact += 1
        if pos > 0:
            if d[pos] == d[pos - 1]:
                boundary_eq += 1
            if (d[pos] - d[pos - 1]) % 10 == 1:
                boundary_plus1 += 1
        pos += block
    nblocks = len(spreads)
    return {
        "nblocks": nblocks,
        "block_spread_mean": sum(spreads) / nblocks if nblocks else 0.0,
        "exact_block_frac": exact / nblocks if nblocks else 0.0,
        "boundary_eq": boundary_eq,
        "boundary_plus1": boundary_plus1,
    }


def fingerprint(d, block):
    n = len(d)
    counts = [0] * 10
    for x in d:
        counts[x] += 1
    steps = [d[i + 1] - d[i] for i in range(n - 1)]
    step_mod = [0] * 10
    for s in steps:
        step_mod[s % 10] += 1

    fp = {}
    fp["count_range"] = max(counts) - min(counts)
    for lag in (1, 2, 3):
        fp["lag_eq_%d" % lag] = sum(
            1 for i in range(n - lag) if d[i] == d[i + lag])
    fp["lag_eq_block"] = sum(
        1 for i in range(n - block) if d[i] == d[i + block])
    fp["step0_mod"] = step_mod[0]
    fp["plus1_mod"] = step_mod[1]
    fp["minus1_mod"] = step_mod[9]
    fp["share34_mod"] = (
        step_mod[3] + step_mod[4] + step_mod[6] + step_mod[7]) / len(steps)
    fp["mean_abs_step"] = sum(abs(s) for s in steps) / len(steps)

    last_seen = {}
    gaps = []
    for i, x in enumerate(d):
        if x in last_seen:
            gaps.append(i - last_seen[x])
        last_seen[x] = i
    fp["gap_min"] = min(gaps)
    fp["frac_gap_8_11"] = sum(1 for g in gaps if 8 <= g <= 11) / len(gaps)

    win_counts = [0] * 10
    for x in d[:10]:
        win_counts[x] += 1
    spread_max = max(win_counts) - min(win_counts)
    for i in range(10, n):
        win_counts[d[i - 10]] -= 1
        win_counts[d[i]] += 1
        spread = max(win_counts) - min(win_counts)
        if spread > spread_max:
            spread_max = spread
    fp["win10_spread_max"] = spread_max

    rows_balanced = 0
    for r in range(21):
        row_counts = [0] * 10
        for x in d[r * 25:(r + 1) * 25]:
            row_counts[x] += 1
        if all(2 <= c <= 3 for c in row_counts):
            rows_balanced += 1
    fp["rows_balanced"] = rows_balanced

    phase_distinct = []
    phase_best5 = []
    for phase in range(26):
        sub = d[phase::26]
        phase_distinct.append(len(set(sub)))
        phase_best5.append(best_arc_frac(sub, 5))
    fp["p_distinct"] = phase_distinct[P_PHASE]
    fp["p_best5arc_frac"] = phase_best5[P_PHASE]
    fp["p_best6arc_frac"] = best_arc_frac(d[P_PHASE::26], 6)
    fp["min_phase_distinct"] = min(phase_distinct)
    fp["max_phase_best5arc_frac"] = max(phase_best5)

    stats = block_stats(d, block, 0)
    fp["block_spread_mean"] = stats["block_spread_mean"]
    fp["exact_block_frac"] = stats["exact_block_frac"]
    fp["boundary_eq"] = stats["boundary_eq"]
    fp["boundary_plus1"] = stats["boundary_plus1"]
    return fp


# --- Generators -------------------------------------------------------
# Each returns (stream, attempts, truncated_flag). attempts counts
# block constructions (1 per block normally; more on restart/reshuffle).

def bag_counts(rng, block, fixed_extra):
    base, rem = divmod(block, 10)
    counts = [base] * 10
    if rem:
        extra = range(rem) if fixed_extra else rng.sample(range(10), rem)
        for digit in extra:
            counts[digit] += 1
    return counts


def gen_plain(rng, block, fixed_extra, budget):
    out = []
    attempts = 0
    while len(out) < N_DIGITS:
        counts = bag_counts(rng, block, fixed_extra)
        bag = []
        for digit in range(10):
            bag.extend([digit] * counts[digit])
        rng.shuffle(bag)
        attempts += 1
        out.extend(bag)
    return out[:N_DIGITS], attempts, False


def gen_greedy(rng, block, fixed_extra, budget, carry_boundary):
    out = []
    attempts = 0
    while len(out) < N_DIGITS:
        take = min(block, N_DIGITS - len(out))
        while True:
            attempts += 1
            if attempts > budget:
                return out, attempts, True
            counts = bag_counts(rng, block, fixed_extra)
            # Partial final block: draw from a full bag, stop early.
            prev = out[-3:] if carry_boundary else []
            drawn = []
            dead = False
            for _ in range(take):
                banned = set(prev[-3:])
                allowed = [dgt for dgt in range(10)
                           if counts[dgt] > 0 and dgt not in banned]
                if not allowed:
                    dead = True
                    break
                total = sum(counts[dgt] for dgt in allowed)
                pick = rng.randrange(total)
                chosen = allowed[-1]
                for dgt in allowed:
                    if pick < counts[dgt]:
                        chosen = dgt
                        break
                    pick -= counts[dgt]
                counts[chosen] -= 1
                drawn.append(chosen)
                prev = prev + [chosen]
            if not dead:
                out.extend(drawn)
                break
    return out[:N_DIGITS], attempts, False


def lag123_ok(segment, prev):
    seq = prev + segment
    offset = len(prev)
    for i in range(offset, len(seq)):
        for lag in (1, 2, 3):
            if i - lag >= 0 and seq[i] == seq[i - lag]:
                return False
    return True


def gen_rejection(rng, block, fixed_extra, budget):
    out = []
    attempts = 0
    while len(out) < N_DIGITS:
        take = min(block, N_DIGITS - len(out))
        while True:
            attempts += 1
            if attempts > budget:
                return out, attempts, True
            counts = bag_counts(rng, block, fixed_extra)
            bag = []
            for digit in range(10):
                bag.extend([digit] * counts[digit])
            rng.shuffle(bag)
            segment = bag[:take]
            if lag123_ok(segment, out[-3:]):
                out.extend(segment)
                break
    return out[:N_DIGITS], attempts, False


def make_variant(kind, block, fixed_extra):
    name = "%s_B%d%s" % (kind, block, "_fixed" if fixed_extra else "")
    if kind == "plain":
        def run(rng, budget):
            return gen_plain(rng, block, fixed_extra, budget)
    elif kind == "greedy_internal":
        def run(rng, budget):
            return gen_greedy(rng, block, fixed_extra, budget, False)
    elif kind == "greedy_boundary":
        def run(rng, budget):
            return gen_greedy(rng, block, fixed_extra, budget, True)
    elif kind == "rejection_boundary":
        def run(rng, budget):
            return gen_rejection(rng, block, fixed_extra, budget)
    else:
        raise ValueError("unknown variant kind")
    budget = (REJECTION_ATTEMPT_BUDGET if kind == "rejection_boundary"
              else ATTEMPT_BUDGET)
    return name, block, run, budget


def variant_list():
    variants = []
    for block in BLOCKS:
        for kind in ("plain", "greedy_internal", "greedy_boundary"):
            variants.append(make_variant(kind, block, False))
    for block in (25, 26):
        variants.append(make_variant("plain", block, True))
        variants.append(make_variant("greedy_boundary", block, True))
    for block in (10, 20):
        variants.append(make_variant("rejection_boundary", block, False))
    return variants


def fmt(value):
    if isinstance(value, float):
        return "%.4f" % value
    return str(value)


def main(argv):
    if len(argv) > 1:
        grid_path = argv[1]
    else:
        grid_path = str(
            Path(__file__).resolve().parents[2] / "data" / "grid.txt")
    real = load_digits(grid_path)
    assert len(real) == N_DIGITS, "expected 525 digits"

    variants = variant_list()
    total_streams = len(variants) * REPLICATES
    assert total_streams <= STREAM_CAP, "stream cap exceeded"

    # Parse sanity vs agent-045/076 exact counts.
    real_fp10 = fingerprint(real, 10)
    assert real_fp10["lag_eq_1"] == 0
    assert real_fp10["lag_eq_2"] == 0
    assert real_fp10["lag_eq_3"] == 0
    assert real_fp10["plus1_mod"] == 6
    assert real_fp10["minus1_mod"] == 28
    assert real_fp10["count_range"] == 18
    assert real_fp10["p_distinct"] == 5
    assert real_fp10["p_best6arc_frac"] == 1.0

    print("agent-144 shuffle-bag / permutation-block simulation")
    print("variants=%d replicates=%d streams=%d cap=%d "
          "attempt_budget=%d rejection_attempt_budget=%d"
          % (len(variants), REPLICATES, total_streams, STREAM_CAP,
             ATTEMPT_BUDGET, REJECTION_ATTEMPT_BUDGET))
    print("pctile = fraction of replicates with value <= real value; "
          "*** flags pctile <= 0.01 or >= 0.99")

    # Deterministic real-data boundary-offset census (no simulation).
    print()
    print("== real stream: block-alignment census over all offsets ==")
    for block in BLOCKS:
        rows = []
        for start in range(block):
            rows.append((start, block_stats(real, block, start)))
        lag_block = sum(1 for i in range(N_DIGITS - block)
                        if real[i] == real[i + block])
        best_spread = min(rows, key=lambda r: r[1]["block_spread_mean"])
        best_exact = max(rows, key=lambda r: r[1]["exact_block_frac"])
        zero = rows[0][1]
        print("B=%d lag_eq_block=%d offset0: spread_mean=%.3f "
              "exact_frac=%.3f boundary_eq=%d boundary_plus1=%d | "
              "min spread_mean=%.3f at offset %d | max exact_frac=%.3f "
              "at offset %d"
              % (block, lag_block, zero["block_spread_mean"],
                 zero["exact_block_frac"], zero["boundary_eq"],
                 zero["boundary_plus1"],
                 best_spread[1]["block_spread_mean"], best_spread[0],
                 best_exact[1]["exact_block_frac"], best_exact[0]))

    for index, (name, block, run, budget) in enumerate(variants):
        real_fp = fingerprint(real, block)
        rng = random.Random(BASE_SEED + index)
        samples = {metric: [] for metric in METRICS}
        attempts_total = 0
        budget_left = budget
        truncated = 0
        done = 0
        for _ in range(REPLICATES):
            stream, attempts, was_truncated = run(rng, budget_left)
            attempts_total += attempts
            budget_left -= attempts
            if was_truncated or len(stream) < N_DIGITS:
                truncated += 1
                continue
            fp = fingerprint(stream, block)
            for metric in METRICS:
                samples[metric].append(fp[metric])
            done += 1
        print()
        print("== %s (seed %d) replicates_done=%d truncated=%d "
              "block_attempts=%d =="
              % (name, BASE_SEED + index, done, truncated, attempts_total))
        if done == 0:
            print("  INCONCLUSIVE: attempt budget exhausted, no streams")
            continue
        extreme_core = []
        for metric in METRICS:
            values = samples[metric]
            mean = sum(values) / len(values)
            sd = statistics.pstdev(values)
            pctile = sum(1 for v in values
                         if v <= real_fp[metric]) / len(values)
            flag = ""
            if pctile <= 0.01 or pctile >= 0.99:
                flag = " ***"
                if metric in CORE:
                    extreme_core.append(metric)
            print("  %-24s real=%8s sim_mean=%10.4f sim_sd=%9.4f "
                  "pctile=%6.3f%s"
                  % (metric, fmt(real_fp[metric]), mean, sd, pctile, flag))
        print("  extreme core metrics (%d): %s"
              % (len(extreme_core),
                 ", ".join(extreme_core) if extreme_core else "none"))

    print()
    print("done: statistics only, oracle_checked=0 hits=0")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
