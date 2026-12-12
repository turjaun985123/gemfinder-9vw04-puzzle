#!/usr/bin/env python3
"""Agent 231 (batch 24): Python random / Mersenne-Twister fingerprint.

Statistics only. No oracle candidates, no seed search against the grid,
no simulated stream, candidate, key, or hitting seed printed. Counts
and aggregate percentiles only.

Question: if the author generated the 525 digits with a short Python
script (agent-188 process shape), which idiomatic `random` models are
even fingerprint-compatible with the real stream (lag-1..3 equality 0,
+1 step 6 vs -1 step 28, +-3/+-4 share ~62.6%, P-phase distinct 5,
lag-28/29 equality ~105)? Agent-147 killed plain PRNG extraction as a
class; this seat prices the exact Python idioms separately, including
draw consumption between digits (letter/colour draws), allowed-list
choice, step-list choice, shuffle/sample bags, per-row reset/reseed,
and column-major generation read row-major.

Pre-registered cap: total simulated streams <= 20,000 (asserted,
truncated=0). Stdlib only, deterministic simulation seeds (not printed,
never compared to the grid beyond aggregate fingerprint statistics).

Usage (CI): python tools/ci/check_231_gen.py [path/to/grid.txt]
"""

import random
import statistics
import sys
from pathlib import Path

N_DIGITS = 525
ROWS, COLS = 21, 25
CAP = 20000
REPS = 400
P_PHASE = 17  # index of P in the letter cycle below
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"

METRICS = (
    "count_range", "plus1_mod", "minus1_mod", "share34_mod",
    "mean_abs_step", "lag_eq_1", "lag_eq_2", "lag_eq_3",
    "lag_eq_9", "lag_eq_10", "lag_eq_19", "lag_eq_28", "lag_eq_29",
    "gap_mean", "gap_max", "p_distinct", "p_best5arc_frac",
    "mean_phase_distinct",
)
CORE = (
    "count_range", "plus1_mod", "minus1_mod", "share34_mod",
    "lag_eq_1", "lag_eq_2", "lag_eq_3", "lag_eq_28", "lag_eq_29",
)


def best_arc_frac(digits, arc=5):
    counts = [0] * 10
    for d in digits:
        counts[d] += 1
    best = max(sum(counts[(s + k) % 10] for k in range(arc))
               for s in range(10))
    return best / len(digits)


def fingerprint(d):
    n = len(d)
    counts = [0] * 10
    for x in d:
        counts[x] += 1
    step_mod = [0] * 10
    abs_total = 0
    for i in range(n - 1):
        s = d[i + 1] - d[i]
        step_mod[s % 10] += 1
        abs_total += abs(s)

    def lag_eq(lag):
        return sum(1 for i in range(n - lag) if d[i] == d[i + lag])

    gaps = []
    last = {}
    for i, x in enumerate(d):
        if x in last:
            gaps.append(i - last[x])
        last[x] = i
    phase_distinct = [len(set(d[ph::26])) for ph in range(26)]
    return {
        "count_range": max(counts) - min(counts),
        "plus1_mod": step_mod[1],
        "minus1_mod": step_mod[9],
        "share34_mod": (step_mod[3] + step_mod[4] + step_mod[6]
                        + step_mod[7]) / (n - 1),
        "mean_abs_step": abs_total / (n - 1),
        "lag_eq_1": lag_eq(1),
        "lag_eq_2": lag_eq(2),
        "lag_eq_3": lag_eq(3),
        "lag_eq_9": lag_eq(9),
        "lag_eq_10": lag_eq(10),
        "lag_eq_19": lag_eq(19),
        "lag_eq_28": lag_eq(28),
        "lag_eq_29": lag_eq(29),
        "gap_mean": statistics.fmean(gaps),
        "gap_max": max(gaps),
        "p_distinct": phase_distinct[P_PHASE],
        "p_best5arc_frac": best_arc_frac(d[P_PHASE::26]),
        "mean_phase_distinct": sum(phase_distinct) / 26.0,
    }


# --- generation helpers ----------------------------------------------------

def allowed_choice(rng, predicate):
    """rng.choice over digits satisfying predicate(d); None if empty."""
    pool = [d for d in range(10) if predicate(d)]
    return rng.choice(pool) if pool else None


def sequential(rng, rule, reset_every=None):
    """Build 525 digits; rule(rng, out) -> next digit.

    reset_every: rule sees only the current block of that length
    (per-row reset of the recent-window memory).
    """
    out = []
    while len(out) < N_DIGITS:
        if reset_every:
            start = (len(out) // reset_every) * reset_every
            view = out[start:]
        else:
            view = out
        out.append(rule(rng, view))
    return out


def rule_reroll_last3(rng, out):
    while True:
        d = rng.randint(0, 9)
        if d not in out[-3:]:
            return d


def rule_choice_not_last3(rng, out):
    return allowed_choice(rng, lambda d: d not in out[-3:])


def rule_reroll_prev(rng, out):
    while True:
        d = rng.randint(0, 9)
        if not out or d != out[-1]:
            return d


def rule_choice_dist2(rng, out):
    if not out:
        return rng.randint(0, 9)
    return allowed_choice(rng, lambda d: abs(d - out[-1]) >= 2)


def rule_choice_dist2_not_last3(rng, out):
    if not out:
        return rng.randint(0, 9)
    return allowed_choice(
        rng, lambda d: abs(d - out[-1]) >= 2 and d not in out[-3:])


def rule_choice_dist3_not_last3(rng, out):
    if not out:
        return rng.randint(0, 9)
    return allowed_choice(
        rng, lambda d: abs(d - out[-1]) >= 3 and d not in out[-3:])


def rule_choice_dist34_not_last3(rng, out):
    if not out:
        return rng.randint(0, 9)
    return allowed_choice(
        rng, lambda d: 3 <= abs(d - out[-1]) <= 4
        and d not in out[-3:])


def rule_reroll_last3_ban_plus1(rng, out):
    while True:
        d = rng.randint(0, 9)
        if d in out[-3:]:
            continue
        if out and d == (out[-1] + 1) % 10:
            continue
        return d


def step_rule(steps, ban_last3=False):
    def rule(rng, out):
        if not out:
            return rng.randint(0, 9)
        for _ in range(1000):
            d = (out[-1] + rng.choice(steps)) % 10
            if not ban_last3 or d not in out[-3:]:
                return d
        raise AssertionError("step rule failed to terminate")
    return rule


def column_major(digits):
    """Generation filled column by column; grid read row-major."""
    grid = [[None] * COLS for _ in range(ROWS)]
    for idx, d in enumerate(digits):
        col, row = divmod(idx, ROWS)
        grid[row][col] = d
    return [grid[r][c] for r in range(ROWS) for c in range(COLS)]


# --- models: each (rng, seed) -> 525 digits --------------------------------
# Plain idioms differ in MT draw consumption (_randbelow vs random()
# float vs getrandbits) but are all iid-uniform in distribution; the
# simulation prices that claim instead of assuming it.

def m_randint(rng, seed):
    return [rng.randint(0, 9) for _ in range(N_DIGITS)]


def m_randrange(rng, seed):
    return [rng.randrange(10) for _ in range(N_DIGITS)]


def m_choice_range(rng, seed):
    return [rng.choice(range(10)) for _ in range(N_DIGITS)]


def m_choice_str(rng, seed):
    return [int(rng.choice("0123456789")) for _ in range(N_DIGITS)]


def m_choices_k(rng, seed):
    return rng.choices(range(10), k=N_DIGITS)


def m_int_random10(rng, seed):
    return [int(rng.random() * 10) for _ in range(N_DIGITS)]


def m_getrandbits32_mod10(rng, seed):
    return [rng.getrandbits(32) % 10 for _ in range(N_DIGITS)]


def m_getrandbits4_reject(rng, seed):
    out = []
    while len(out) < N_DIGITS:
        v = rng.getrandbits(4)
        if v < 10:
            out.append(v)
    return out


def m_randint_discard_random(rng, seed):
    out = []
    for _ in range(N_DIGITS):
        out.append(rng.randint(0, 9))
        rng.random()  # interleaved non-digit draw (e.g. colour/letter)
    return out


def m_randint_discard_letter(rng, seed):
    out = []
    for _ in range(N_DIGITS):
        rng.choice(CYCLE)  # letter draw before each digit
        out.append(rng.randint(0, 9))
    return out


def m_randint_discard_colour(rng, seed):
    out = []
    for _ in range(N_DIGITS):
        out.append(rng.randint(0, 9))
        rng.randint(0, 255)
    return out


def m_shuffle_alphabet_first(rng, seed):
    letters = list(CYCLE)
    rng.shuffle(letters)  # one-time alphabet shuffle, then digits
    return [rng.randint(0, 9) for _ in range(N_DIGITS)]


def m_burn_624(rng, seed):
    for _ in range(624):  # discard one full MT state block
        rng.getrandbits(32)
    return [rng.randint(0, 9) for _ in range(N_DIGITS)]


def m_shuffle_bag10(rng, seed):
    out = []
    while len(out) < N_DIGITS:
        bag = list(range(10))
        rng.shuffle(bag)
        out.extend(bag)
    return out[:N_DIGITS]


def m_sample10_blocks(rng, seed):
    out = []
    while len(out) < N_DIGITS:
        out.extend(rng.sample(range(10), 10))
    return out[:N_DIGITS]


def m_sample7_blocks(rng, seed):
    out = []
    while len(out) < N_DIGITS:
        out.extend(rng.sample(range(10), 7))
    return out[:N_DIGITS]


def m_shuffle_bag20(rng, seed):
    out = []
    while len(out) < N_DIGITS:
        bag = list(range(10)) * 2
        rng.shuffle(bag)
        out.extend(bag)
    return out[:N_DIGITS]


def m_reroll_last3_reset_row(rng, seed):
    return sequential(rng, rule_reroll_last3, reset_every=COLS)


def m_reroll_last3_colmajor(rng, seed):
    return column_major(sequential(rng, rule_reroll_last3))


def m_dist2_last3_colmajor(rng, seed):
    return column_major(sequential(rng, rule_choice_dist2_not_last3))


def m_per_row_reseed(rng, seed):
    out = []
    for row in range(ROWS):
        row_rng = random.Random(seed + row)
        out.extend(row_rng.randint(0, 9) for _ in range(COLS))
    return out


def m_per_digit_reseed(rng, seed):
    # srand(i)-style: first draw of a fresh Random per position.
    return [random.Random(seed + i).randint(0, 9)
            for i in range(N_DIGITS)]


def m_shuffle_cycle_each_block(rng, seed):
    out = []
    while len(out) < N_DIGITS:
        letters = list(CYCLE)
        rng.shuffle(letters)  # reshuffled letter cycle each 26 pairs
        for _ in range(26):
            if len(out) < N_DIGITS:
                out.append(rng.randint(0, 9))
    return out


def weighted_rule(kind):
    """random.choices with per-digit weights, last-3 banned.

    gap_age: weight grows with time since the digit last appeared
    (the only idiom here that can make a repeat clock).
    abs_dist: weight = |d - prev|. forward_step: weight = (d-prev)%10.
    """
    def rule(rng, out):
        if not out:
            return rng.randint(0, 9)
        weights = []
        for d in range(10):
            if d in out[-3:]:
                weights.append(0)
            elif kind == "gap_age":
                age = next((i + 1 for i, x in enumerate(reversed(out))
                            if x == d), len(out) + 10)
                weights.append(age)
            elif kind == "abs_dist":
                weights.append(abs(d - out[-1]))
            else:  # forward_step
                weights.append((d - out[-1]) % 10)
        return rng.choices(range(10), weights=weights)[0]
    return rule


def seq(rule):
    return lambda rng, seed: sequential(rng, rule)


# (name, model, reps) -- reps reduced only where construction cost is
# per-digit reseeding; total asserted against the cap below.
MODELS = (
    ("plain_randint", m_randint, REPS),
    ("plain_randrange", m_randrange, REPS),
    ("plain_choice_range", m_choice_range, REPS),
    ("plain_choice_str", m_choice_str, REPS),
    ("plain_choices_k525", m_choices_k, REPS),
    ("plain_int_random10", m_int_random10, REPS),
    ("plain_getrandbits32_mod10", m_getrandbits32_mod10, REPS),
    ("plain_getrandbits4_reject", m_getrandbits4_reject, REPS),
    ("interleave_discard_random", m_randint_discard_random, REPS),
    ("interleave_discard_letter_choice", m_randint_discard_letter, REPS),
    ("interleave_discard_colour_randint", m_randint_discard_colour, REPS),
    ("shuffle_alphabet_first_then_randint", m_shuffle_alphabet_first, REPS),
    ("burn_624_then_randint", m_burn_624, REPS),
    ("reroll_not_in_last3", seq(rule_reroll_last3), REPS),
    ("choice_not_in_last3", seq(rule_choice_not_last3), REPS),
    ("reroll_not_prev", seq(rule_reroll_prev), REPS),
    ("choice_abs_dist_ge2", seq(rule_choice_dist2), REPS),
    ("choice_abs_dist_ge2_not_last3", seq(rule_choice_dist2_not_last3), REPS),
    ("choice_abs_dist_ge3_not_last3", seq(rule_choice_dist3_not_last3), REPS),
    ("choice_abs_dist_3to4_not_last3", seq(rule_choice_dist34_not_last3), REPS),
    ("reroll_last3_ban_plus1", seq(rule_reroll_last3_ban_plus1), REPS),
    ("step_choice_234_pm", seq(step_rule([2, 3, 4, -2, -3, -4])), REPS),
    ("step_choice_34_pm", seq(step_rule([3, 4, -3, -4])), REPS),
    ("step_choice_2334_pm", seq(step_rule([2, 3, 3, 4, -2, -3, -3, -4])), REPS),
    ("step_choice_pm_randint24",
     seq(lambda rng, out: rng.randint(0, 9) if not out else
         (out[-1] + rng.choice([-1, 1]) * rng.randint(2, 4)) % 10), REPS),
    ("step_choice_mod_excl_0_5",
     seq(step_rule([1, 2, 3, 4, 6, 7, 8, 9])), REPS),
    ("step_choice_234_pm_ban_last3",
     seq(step_rule([2, 3, 4, -2, -3, -4], ban_last3=True)), REPS),
    ("shuffle_bag10", m_shuffle_bag10, REPS),
    ("sample10_blocks", m_sample10_blocks, REPS),
    ("sample7_blocks", m_sample7_blocks, REPS),
    ("shuffle_bag20", m_shuffle_bag20, REPS),
    ("reroll_last3_reset_each_row", m_reroll_last3_reset_row, REPS),
    ("reroll_last3_column_major", m_reroll_last3_colmajor, REPS),
    ("dist2_last3_column_major", m_dist2_last3_colmajor, REPS),
    ("per_row_reseed_randint", m_per_row_reseed, REPS),
    ("per_digit_reseed_randint", m_per_digit_reseed, 40),
    ("shuffle_cycle_each_26_then_randint", m_shuffle_cycle_each_block, REPS),
    ("choices_weights_gap_age_ban_last3", seq(weighted_rule("gap_age")), REPS),
    ("choices_weights_abs_dist_ban_last3",
     seq(weighted_rule("abs_dist")), REPS),
    ("choices_weights_forward_step_ban_last3",
     seq(weighted_rule("forward_step")), REPS),
)


def score_model(name, model, reps, base_seed, real_fp):
    samples = {m: [] for m in METRICS}
    joint = 0
    for rep in range(reps):
        seed = base_seed + rep
        digits = model(random.Random(seed), seed)
        assert len(digits) == N_DIGITS
        assert all(0 <= d <= 9 for d in digits)
        fp = fingerprint(digits)
        for m in METRICS:
            samples[m].append(fp[m])
        if (fp["lag_eq_1"] == 0 and fp["lag_eq_2"] == 0
                and fp["lag_eq_3"] == 0
                and fp["plus1_mod"] <= real_fp["plus1_mod"]
                and fp["share34_mod"] >= real_fp["share34_mod"]
                and fp["p_distinct"] <= real_fp["p_distinct"]):
            joint += 1
    extreme, core_extreme = [], []
    for m in METRICS:
        pct = sum(1 for v in samples[m] if v <= real_fp[m]) / reps
        if pct <= 0.005 or pct >= 0.995:
            extreme.append(m)
            if m in CORE:
                core_extreme.append(m)
    print(
        "model=%s reps=%d mean_plus1=%.2f mean_minus1=%.2f "
        "mean_share34=%.3f mean_lag1=%.2f mean_lag2=%.2f mean_lag3=%.2f "
        "mean_lag28=%.2f mean_lag29=%.2f mean_gap_max=%.2f "
        "mean_p_distinct=%.2f mean_count_range=%.2f "
        "frac_joint_fingerprint=%.4f extreme=%d core_extreme=%d %s"
        % (name, reps,
           statistics.fmean(samples["plus1_mod"]),
           statistics.fmean(samples["minus1_mod"]),
           statistics.fmean(samples["share34_mod"]),
           statistics.fmean(samples["lag_eq_1"]),
           statistics.fmean(samples["lag_eq_2"]),
           statistics.fmean(samples["lag_eq_3"]),
           statistics.fmean(samples["lag_eq_28"]),
           statistics.fmean(samples["lag_eq_29"]),
           statistics.fmean(samples["gap_max"]),
           statistics.fmean(samples["p_distinct"]),
           statistics.fmean(samples["count_range"]),
           joint / reps, len(extreme), len(core_extreme),
           ",".join(extreme) if extreme else "-"))
    return len(extreme), len(core_extreme), joint


def main(argv):
    if len(argv) > 1:
        grid_path = argv[1]
    else:
        grid_path = str(Path(__file__).resolve().parents[2]
                        / "data" / "grid.txt")
    real = [int(ch) for ch in Path(grid_path).read_text(encoding="utf-8")
            if ch.isdigit()]
    assert len(real) == N_DIGITS, "expected 525 digits"
    real_fp = fingerprint(real)
    # Parse sanity vs published counts (batch-15 / agent-150, -194).
    assert real_fp["lag_eq_1"] == 0
    assert real_fp["lag_eq_2"] == 0
    assert real_fp["lag_eq_3"] == 0
    assert real_fp["plus1_mod"] == 6
    assert real_fp["minus1_mod"] == 28
    assert real_fp["p_distinct"] == 5

    planned = sum(reps for _, _, reps in MODELS)
    assert planned <= CAP, "pre-registered cap exceeded"
    print("agent-231 Python random/MT digit models vs real fingerprint")
    print("models=%d planned_sims=%d cap=%d truncated=0"
          % (len(MODELS), planned, CAP))
    for m in METRICS:
        print("real %s=%s" % (m, real_fp[m]))

    done = 0
    models_any_extreme = 0
    models_core_extreme = 0
    models_joint_positive = 0
    for idx, (name, model, reps) in enumerate(MODELS):
        n_ext, n_core, joint = score_model(
            name, model, reps, 231000 + idx * 10000, real_fp)
        done += reps
        models_any_extreme += 1 if n_ext else 0
        models_core_extreme += 1 if n_core else 0
        models_joint_positive += 1 if joint else 0

    assert done == planned
    assert done <= CAP
    print("summary models=%d models_any_extreme=%d "
          "models_core_extreme=%d models_joint_positive=%d"
          % (len(MODELS), models_any_extreme, models_core_extreme,
             models_joint_positive))
    print("total sims=%d cap=%d truncated=0 checked=0 hits=0"
          % (done, CAP))
    print("done: statistics only, no oracle candidates")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
