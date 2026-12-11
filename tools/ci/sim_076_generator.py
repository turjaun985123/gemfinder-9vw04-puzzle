#!/usr/bin/env python3
"""Agent 076: digit-generator simulation vs the real grid fingerprint.

Simulates constrained digit generators (shuffle-bag, rejection with
no-repeat lag 1-3, balanced windows, Markov step-suppressed, plus an
iid baseline) at the real stream length (525 digits), with fixed
seeds, and compares each generator's fingerprint distribution against
the real grid (data/grid.txt, row-major, letters stripped).

Fingerprint: mod-10 step distribution, +1 suppression (mod and signed),
step autocorrelation, lag-equality profile, repeat-gap distribution,
local window balance, row balance, digit-count spread, and the P-arc
(phase 17 mod 26: distinct digits and best contiguous 5-arc coverage,
both at phase 17 specifically and extremised over all 26 phases).

Prints summary statistics only. No oracle candidates are generated.
Stdlib only. Deterministic: one seeded RNG per generator.

Usage (CI):  python tools/ci/sim_076_generator.py [path/to/grid.txt]
"""

import random
import statistics
import sys
from pathlib import Path

N_DIGITS = 525
REPLICATES = 1000
BASE_SEED = 76076
LAGS = (1, 2, 3, 4, 5, 9, 10, 19, 26, 28, 29)
P_PHASE = 17  # index of letter P in the 26-letter cycle (0-based)

# Scalar fingerprint metrics reported per generator, in print order.
METRICS = (
    "count_range",
    "step0_mod",
    "plus1_mod",
    "minus1_mod",
    "plus1_signed",
    "minus1_signed",
    "share34_mod",
    "mean_abs_step",
    "step_acf1",
    "lag_eq_1",
    "lag_eq_2",
    "lag_eq_3",
    "lag_eq_4",
    "lag_eq_5",
    "lag_eq_9",
    "lag_eq_10",
    "lag_eq_19",
    "lag_eq_26",
    "lag_eq_28",
    "lag_eq_29",
    "gap_mean",
    "gap_sd",
    "gap_min",
    "gap_max",
    "frac_gap_8_11",
    "per_digit_gap_range",
    "win10_spread_mean",
    "win10_spread_max",
    "frac_win5_distinct",
    "rows_balanced",
    "p_distinct",
    "p_best5arc_frac",
    "p_best6arc_frac",
    "min_phase_distinct",
    "max_phase_best5arc_frac",
    "step_l1_vs_real",
)


def load_digits(path):
    text = Path(path).read_text(encoding="utf-8")
    return [int(ch) for ch in text if ch.isdigit()]


def best_arc_frac(digits, arc=5):
    """Largest fraction of digits inside any contiguous arc mod 10."""
    counts = [0] * 10
    for d in digits:
        counts[d] += 1
    best = 0
    for start in range(10):
        total = sum(counts[(start + k) % 10] for k in range(arc))
        if total > best:
            best = total
    return best / len(digits)


def fingerprint(d, real_step_mod=None):
    """Summary fingerprint of one digit stream (list of ints 0-9)."""
    n = len(d)
    counts = [0] * 10
    for x in d:
        counts[x] += 1

    steps = [d[i + 1] - d[i] for i in range(n - 1)]
    step_mod = [0] * 10
    for s in steps:
        step_mod[s % 10] += 1

    mean_step = sum(steps) / len(steps)
    var_step = sum((s - mean_step) ** 2 for s in steps) / len(steps)
    if var_step > 0:
        cov1 = sum(
            (steps[i] - mean_step) * (steps[i + 1] - mean_step)
            for i in range(len(steps) - 1)
        ) / (len(steps) - 1)
        step_acf1 = cov1 / var_step
    else:
        step_acf1 = 0.0

    fp = {}
    fp["count_range"] = max(counts) - min(counts)
    fp["step0_mod"] = step_mod[0]
    fp["plus1_mod"] = step_mod[1]
    fp["minus1_mod"] = step_mod[9]
    fp["plus1_signed"] = sum(1 for s in steps if s == 1)
    fp["minus1_signed"] = sum(1 for s in steps if s == -1)
    fp["share34_mod"] = (
        step_mod[3] + step_mod[4] + step_mod[6] + step_mod[7]
    ) / len(steps)
    fp["mean_abs_step"] = sum(abs(s) for s in steps) / len(steps)
    fp["step_acf1"] = step_acf1

    for lag in LAGS:
        fp["lag_eq_%d" % lag] = sum(
            1 for i in range(n - lag) if d[i] == d[i + lag]
        )

    last_seen = {}
    gaps = []
    gaps_by_digit = [[] for _ in range(10)]
    for i, x in enumerate(d):
        if x in last_seen:
            gap = i - last_seen[x]
            gaps.append(gap)
            gaps_by_digit[x].append(gap)
        last_seen[x] = i
    fp["gap_mean"] = sum(gaps) / len(gaps)
    fp["gap_sd"] = statistics.pstdev(gaps)
    fp["gap_min"] = min(gaps)
    fp["gap_max"] = max(gaps)
    fp["frac_gap_8_11"] = sum(1 for g in gaps if 8 <= g <= 11) / len(gaps)
    mean_gaps = [
        sum(g) / len(g) for g in gaps_by_digit if g
    ]
    fp["per_digit_gap_range"] = max(mean_gaps) - min(mean_gaps)

    # Sliding length-10 window digit-count spread.
    win_counts = [0] * 10
    for x in d[:10]:
        win_counts[x] += 1
    spreads = [max(win_counts) - min(win_counts)]
    for i in range(10, n):
        win_counts[d[i - 10]] -= 1
        win_counts[d[i]] += 1
        spreads.append(max(win_counts) - min(win_counts))
    fp["win10_spread_mean"] = sum(spreads) / len(spreads)
    fp["win10_spread_max"] = max(spreads)

    fp["frac_win5_distinct"] = sum(
        1 for i in range(n - 4) if len(set(d[i:i + 5])) == 5
    ) / (n - 4)

    # Rows of 25 digits (21 rows): each digit exactly 2 or 3 times.
    rows_balanced = 0
    for r in range(21):
        row_counts = [0] * 10
        for x in d[r * 25:(r + 1) * 25]:
            row_counts[x] += 1
        if all(2 <= c <= 3 for c in row_counts):
            rows_balanced += 1
    fp["rows_balanced"] = rows_balanced

    # Phase structure mod 26: P phase specifically, extremes over all.
    phase_distinct = []
    phase_best5 = []
    for phase in range(26):
        sub = d[phase::26]
        phase_distinct.append(len(set(sub)))
        phase_best5.append(best_arc_frac(sub))
    fp["p_distinct"] = phase_distinct[P_PHASE]
    fp["p_best5arc_frac"] = phase_best5[P_PHASE]
    # Real P digits {0,1,6,7,8} fill the 6-arc 6,7,8,9,0,1 exactly.
    fp["p_best6arc_frac"] = best_arc_frac(d[P_PHASE::26], arc=6)
    fp["min_phase_distinct"] = min(phase_distinct)
    fp["max_phase_best5arc_frac"] = max(phase_best5)

    if real_step_mod is None:
        fp["step_l1_vs_real"] = 0.0
    else:
        fp["step_l1_vs_real"] = sum(
            abs(step_mod[k] - real_step_mod[k]) for k in range(10)
        ) / len(steps)

    fp["_step_mod"] = step_mod
    fp["_counts"] = counts
    return fp


def weighted_choice(rng, weights):
    """Pick an index 0..9 with probability proportional to weights."""
    total = sum(weights)
    pick = rng.random() * total
    acc = 0.0
    for i, w in enumerate(weights):
        acc += w
        if pick < acc:
            return i
    return 9


# --- Generators: each takes (rng, n, fitted_step_weights) -> list[int] ---

def gen_iid(rng, n, fitted):
    return [rng.randrange(10) for _ in range(n)]


def gen_shuffle_bag(rng, n, fitted):
    out = []
    while len(out) < n:
        bag = list(range(10))
        rng.shuffle(bag)
        out.extend(bag)
    return out[:n]


def make_rejection(lag):
    def gen(rng, n, fitted):
        out = []
        while len(out) < n:
            banned = set(out[-lag:]) if out else set()
            allowed = [x for x in range(10) if x not in banned]
            out.append(rng.choice(allowed))
        return out
    return gen


def make_balanced(window, no_repeat=0):
    def gen(rng, n, fitted):
        out = []
        while len(out) < n:
            recent = out[-window:]
            counts = [0] * 10
            for x in recent:
                counts[x] += 1
            banned = set(out[-no_repeat:]) if no_repeat else set()
            candidates = [x for x in range(10) if x not in banned]
            low = min(counts[x] for x in candidates)
            tied = [x for x in candidates if counts[x] == low]
            out.append(rng.choice(tied))
        return out
    return gen


def make_markov(step_weights, no_repeat=0):
    """Order-1 Markov chain whose transition weights depend only on
    the mod-10 step from the current digit."""
    def gen(rng, n, fitted):
        weights = fitted if step_weights is None else step_weights
        out = [rng.randrange(10)]
        while len(out) < n:
            cur = out[-1]
            banned = set(out[-no_repeat:]) if no_repeat else set()
            digit_weights = [0.0] * 10
            for nxt in range(10):
                if nxt not in banned:
                    digit_weights[nxt] = weights[(nxt - cur) % 10]
            out.append(weighted_choice(rng, digit_weights))
        return out
    return gen


# Generic suppression only: step 0 banned, step +1 downweighted x0.1,
# every other mod-10 step equally likely. Not fitted to the grid.
SUPPRESS_WEIGHTS = [0.0, 0.1, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]

GENERATORS = (
    ("iid_baseline", gen_iid),
    ("shuffle_bag_0_9", gen_shuffle_bag),
    ("rejection_norepeat_lag1", make_rejection(1)),
    ("rejection_norepeat_lag2", make_rejection(2)),
    ("rejection_norepeat_lag3", make_rejection(3)),
    ("balanced_window10", make_balanced(10)),
    ("balanced_window20", make_balanced(20)),
    ("balanced_window10_norepeat3", make_balanced(10, no_repeat=3)),
    ("markov_step_suppressed", make_markov(SUPPRESS_WEIGHTS)),
    # Fitted variants use the real mod-10 step counts (+0.5 smoothing).
    # Their step distribution matches by construction (circular for
    # step metrics); the test is transfer to lag/gap/balance/P-arc.
    ("markov_step_fitted", make_markov(None)),
    ("markov_step_fitted_norepeat3", make_markov(None, no_repeat=3)),
)


def fmt(value):
    if isinstance(value, float):
        return "%.4f" % value
    return str(value)


def main(argv):
    if len(argv) > 1:
        grid_path = argv[1]
    else:
        grid_path = str(
            Path(__file__).resolve().parents[2] / "data" / "grid.txt"
        )
    real = load_digits(grid_path)
    assert len(real) == N_DIGITS, "expected 525 digits, got %d" % len(real)

    real_fp = fingerprint(real)
    real_step_mod = real_fp["_step_mod"]

    # Parse sanity vs agent-045's exact counts; a failure here means
    # the stream extraction changed, not that a generator won.
    assert real_fp["step0_mod"] == 0
    assert real_fp["plus1_mod"] == 6
    assert real_fp["minus1_mod"] == 28
    assert real_fp["plus1_signed"] == 5
    assert real_fp["minus1_signed"] == 26
    assert real_fp["lag_eq_1"] == 0
    assert real_fp["lag_eq_2"] == 0
    assert real_fp["lag_eq_3"] == 0
    assert real_fp["p_distinct"] == 5
    assert real_fp["p_best5arc_frac"] == 0.85
    assert real_fp["p_best6arc_frac"] == 1.0

    fitted_weights = [c + 0.5 for c in real_step_mod]

    print("agent-076 generator simulation vs real fingerprint")
    print("replicates per generator: %d, stream length: %d, base seed: %d"
          % (REPLICATES, N_DIGITS, BASE_SEED))
    print("real digit counts: %s" % (real_fp["_counts"],))
    print("real mod-10 step counts: %s" % (real_step_mod,))
    print("real fingerprint:")
    for metric in METRICS:
        if metric == "step_l1_vs_real":
            continue
        print("  %-28s %s" % (metric, fmt(real_fp[metric])))
    print()
    print("pctile = fraction of replicates with value <= real value.")
    print("*** flags pctile <= 0.005 or >= 0.995 (real in extreme tail).")
    print("step_l1_vs_real: L1 distance of mod-10 step counts to real,")
    print("  per step; its pctile is taken against the real value 0, so")
    print("  read the mean/sd as the typical distance, not the flag.")

    for index, (name, gen) in enumerate(GENERATORS):
        rng = random.Random(BASE_SEED + index)
        samples = {metric: [] for metric in METRICS}
        step_mod_totals = [0] * 10
        for _ in range(REPLICATES):
            stream = gen(rng, N_DIGITS, fitted_weights)
            fp = fingerprint(stream, real_step_mod)
            for metric in METRICS:
                samples[metric].append(fp[metric])
            for k in range(10):
                step_mod_totals[k] += fp["_step_mod"][k]

        mean_step_mod = [t / REPLICATES for t in step_mod_totals]
        print()
        print("== %s (seed %d) ==" % (name, BASE_SEED + index))
        print("  mean mod-10 step counts: %s"
              % (["%.1f" % v for v in mean_step_mod],))
        print("  %-28s %10s %10s %10s %8s"
              % ("metric", "real", "sim_mean", "sim_sd", "pctile"))
        extreme = []
        for metric in METRICS:
            values = samples[metric]
            mean = sum(values) / len(values)
            sd = statistics.pstdev(values)
            real_value = real_fp[metric]
            pctile = sum(1 for v in values if v <= real_value) / len(values)
            flag = ""
            if metric != "step_l1_vs_real" and (
                pctile <= 0.005 or pctile >= 0.995
            ):
                flag = " ***"
                extreme.append(metric)
            print("  %-28s %10s %10.4f %10.4f %8.3f%s"
                  % (metric, fmt(real_value), mean, sd, pctile, flag))
        print("  extreme-tail metrics (%d): %s"
              % (len(extreme), ", ".join(extreme) if extreme else "none"))

    print()
    print("done: summary statistics only, no oracle candidates, hits 0")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
