#!/usr/bin/env python3
"""Seat 143, batch 15, Round 2: step-kernel Markov models.

Question: is a memoryless step kernel (iid mod-10 steps fitted to the
real step histogram), or a full order-1 digit transition matrix,
sufficient to reproduce the digit-stream fingerprint -- in particular
the exact absence of equal digits at lags 2 and 3 and the letter-phase
(P) arc -- or is longer memory (step-pair / order-2 context, or an
explicit lag-2/3 ban) required?

CIRCULARITY DISCIPLINE (pre-registered, see agent-143.md):
  * Step histogram / +1 rate are FITTED for every step-based model and
    are reported only as a sanity check, never as evidence.
  * Verdict metrics are held-out structure the fit does not target:
    lag equality 1-5/9/10/19/26/28/29, P(min lag2=0 and lag3=0),
    letter-phase arcs (P phase and extremes over all 26 phases),
    repeat-gap and count-range statistics.
  * Two genuinely out-of-sample tests are included: (a) 5-fold blocked
    cross-validated predictive log-likelihood and mean probability
    mass assigned to the lag-2 / lag-3 digit (which never occurs);
    (b) split-half fit/simulate: fit on one half, simulate the other
    half's length and phase offset, score against that half.

Models (all smoothing constants fixed in advance):
  iid_marginal        digit marginals, alpha=0.5          (control)
  step_iid            iid mod-10 steps, alpha=0.5         (memoryless kernel)
  order1_digit        full 10x10 transition matrix, alpha=0.5
  step_pair           P(step_t | step_{t-1}), alpha=0.5   (1-step memory)
  order2_backoff      P(d_t | d_{t-2}, d_{t-1}), backoff to order1,
                      beta=5 pseudo-counts               (2-digit memory)
  step_iid_ban23      step_iid + hard rejection of lag-2/3 repeats
  order1_ban23        order1_digit + hard rejection of lag-2/3 repeats
  shuffled_steps      real step multiset permuted, digits rebuilt
                      (exact step histogram by construction; destroys
                      all step ORDER -- the null for memory in steps)

Budget: 8 models x 1500 full-length replicates + split-half
3 models x 2 halves x 1000 = 18,000 replicates <= 20,000 cap.
Statistics only: no oracle candidates are generated, nothing
key-shaped is printed. Deterministic seeds. Stdlib only.

Usage (CI): python3 tools/ci/check_143_gen.py [path/to/grid.txt]
"""

import bisect
import math
import random
import statistics
import sys
from pathlib import Path

CAP = 20000
FULL_REPLICATES = 1500
SPLIT_REPLICATES = 1000
BASE_SEED = 143143
ALPHA = 0.5
BETA = 5.0
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
P_PHASE = 17  # index of P in CYCLE
LAGS = (1, 2, 3, 4, 5, 9, 10, 19, 26, 28, 29)
METRICS = (
    "lag_eq_1", "lag_eq_2", "lag_eq_3", "lag_eq_4", "lag_eq_5",
    "lag_eq_9", "lag_eq_10", "lag_eq_19", "lag_eq_26", "lag_eq_28",
    "lag_eq_29", "plus1_mod", "count_range", "gap_min",
    "frac_gap_8_11", "p_distinct", "p_best5arc_frac",
    "min_phase_distinct", "n_phase_distinct_le5",
    "max_phase_best5arc_frac",
)
# Metrics a step-fitted model matches by construction: sanity only.
CIRCULAR = ("plus1_mod",)


def load_grid(path):
    text = Path(path).read_text(encoding="utf-8")
    letters = [ch for ch in text if ch.isalpha()]
    digits = [int(ch) for ch in text if ch.isdigit()]
    return letters, digits


def best_arc_frac(digits, arc=5):
    counts = [0] * 10
    for d in digits:
        counts[d] += 1
    best = 0
    for start in range(10):
        total = sum(counts[(start + k) % 10] for k in range(arc))
        if total > best:
            best = total
    return best / len(digits) if digits else 0.0


def fingerprint(d, phase_offset=0):
    """Held-out-structure fingerprint of one digit stream.

    phase_offset is the absolute grid position of d[0], so letter
    phases stay aligned when scoring a stream segment.
    """
    n = len(d)
    counts = [0] * 10
    for x in d:
        counts[x] += 1
    fp = {}
    for lag in LAGS:
        fp["lag_eq_%d" % lag] = sum(
            1 for a, b in zip(d, d[lag:]) if a == b)
    fp["plus1_mod"] = sum(
        1 for i in range(n - 1) if (d[i + 1] - d[i]) % 10 == 1)
    fp["count_range"] = max(counts) - min(counts)
    last_seen = {}
    gaps = []
    for i, x in enumerate(d):
        if x in last_seen:
            gaps.append(i - last_seen[x])
        last_seen[x] = i
    fp["gap_min"] = min(gaps) if gaps else 0
    fp["frac_gap_8_11"] = (
        sum(1 for g in gaps if 8 <= g <= 11) / len(gaps)) if gaps else 0.0
    buckets = [[] for _ in range(26)]
    for i, x in enumerate(d):
        buckets[(phase_offset + i) % 26].append(x)
    phase_distinct = [len(set(sub)) for sub in buckets]
    phase_best5 = [best_arc_frac(sub) for sub in buckets]
    fp["p_distinct"] = phase_distinct[P_PHASE]
    fp["p_best5arc_frac"] = phase_best5[P_PHASE]
    fp["min_phase_distinct"] = min(phase_distinct)
    fp["n_phase_distinct_le5"] = sum(1 for v in phase_distinct if v <= 5)
    fp["max_phase_best5arc_frac"] = max(phase_best5)
    return fp


# --- Model fitting -------------------------------------------------------
# A fitted model is a dict of probability rows. next_probs(model, hist)
# returns P(next digit) given the digit history so far.

def _norm(weights):
    total = sum(weights)
    return [w / total for w in weights]


def fit_models(d, train_idx=None):
    """Fit every model on transitions i in train_idx (i -> i+1).

    train_idx=None means all transitions. Context-dependent models use
    transition i only when its context exists (i>=1 step-pair, i>=2
    order-2); cross-validation evaluates all models on the same i>=2
    set, so this does not favour any model there.
    """
    n = len(d)
    idx = list(range(n - 1)) if train_idx is None else sorted(train_idx)
    marg = [ALPHA] * 10
    step_c = [ALPHA] * 10
    trans = [[ALPHA] * 10 for _ in range(10)]
    step_pair = [[ALPHA] * 10 for _ in range(10)]
    order2 = {}
    for i in idx:
        a, b = d[i], d[i + 1]
        marg[b] += 1
        step_c[(b - a) % 10] += 1
        trans[a][b] += 1
        if i >= 1:
            step_pair[(a - d[i - 1]) % 10][(b - a) % 10] += 1
        if i >= 2:
            key = (d[i - 1], a)
            row = order2.setdefault(key, [0] * 10)
            row[b] += 1
    models = {}
    models["iid_marginal"] = {"kind": "iid", "row": _norm(marg)}
    models["step_iid"] = {"kind": "step", "row": _norm(step_c)}
    order1_rows = [_norm(r) for r in trans]
    models["order1_digit"] = {"kind": "order1", "rows": order1_rows}
    models["step_pair"] = {
        "kind": "step_pair", "rows": [_norm(r) for r in step_pair],
        "fallback": _norm(step_c)}
    models["order2_backoff"] = {
        "kind": "order2", "counts": order2, "order1": order1_rows}
    models["step_iid_ban23"] = {"kind": "step", "row": _norm(step_c),
                                "ban23": True}
    models["order1_ban23"] = {"kind": "order1", "rows": order1_rows,
                              "ban23": True}
    return models


def next_probs(model, hist):
    kind = model["kind"]
    if kind == "iid":
        probs = list(model["row"])
    elif kind == "step":
        cur = hist[-1]
        probs = [model["row"][(x - cur) % 10] for x in range(10)]
    elif kind == "order1":
        probs = list(model["rows"][hist[-1]])
    elif kind == "step_pair":
        if len(hist) >= 2:
            prev_step = (hist[-1] - hist[-2]) % 10
            step_probs = model["rows"][prev_step]
        else:
            step_probs = model["fallback"]
        cur = hist[-1]
        probs = [step_probs[(x - cur) % 10] for x in range(10)]
    elif kind == "order2":
        if len(hist) >= 2:
            key = (hist[-2], hist[-1])
            counts = model["counts"].get(key, [0] * 10)
            base = model["order1"][hist[-1]]
            total = sum(counts)
            probs = [(counts[x] + BETA * base[x]) / (total + BETA)
                     for x in range(10)]
        else:
            probs = list(model["order1"][hist[-1]])
    else:
        raise ValueError("unknown model kind")
    if model.get("ban23"):
        if len(hist) >= 2:
            probs[hist[-2]] = 0.0
        if len(hist) >= 3:
            probs[hist[-3]] = 0.0
        probs = _norm(probs)
    return probs


def simulate(model, rng, n, start):
    """One stream of length n beginning with the given start digits."""
    hist = list(start)
    while len(hist) < n:
        probs = next_probs(model, hist)
        cdf = []
        acc = 0.0
        for p in probs:
            acc += p
            cdf.append(acc)
        pick = bisect.bisect_left(cdf, rng.random() * acc)
        hist.append(min(pick, 9))
    return hist[:n]


def simulate_shuffled_steps(rng, steps, start_digit):
    perm = list(steps)
    rng.shuffle(perm)
    out = [start_digit]
    for s in perm:
        out.append((out[-1] + s) % 10)
    return out


# --- Analytic expectations ----------------------------------------------

def analytic(d, models):
    """Exact expected lag-2/3 equality counts under fitted kernels,
    plus the real step-reversal / triple-sum rates. No simulation."""
    n = len(d)
    steps = [(d[i + 1] - d[i]) % 10 for i in range(n - 1)]
    step_probs = models["step_iid"]["row"]
    # Lag-2 return under iid steps: s1 + s2 = 0 (mod 10).
    p_lag2_step = sum(step_probs[k] * step_probs[(-k) % 10]
                      for k in range(10))
    # Lag-3 return: convolution of three iid steps sums to 0.
    conv2 = [sum(step_probs[k] * step_probs[(m - k) % 10]
                 for k in range(10)) for m in range(10)]
    p_lag3_step = sum(conv2[m] * step_probs[(-m) % 10]
                      for m in range(10))
    # Order-1: empirical context distribution x fitted return mass.
    rows = models["order1_digit"]["rows"]
    exp_lag2_o1 = sum(rows[d[i + 1]][d[i]] for i in range(n - 2))
    exp_lag3_o1 = sum(rows[d[i + 2]][d[i]] for i in range(n - 3))
    reversal = sum(1 for i in range(len(steps) - 1)
                   if (steps[i] + steps[i + 1]) % 10 == 0)
    triple0 = sum(1 for i in range(len(steps) - 2)
                  if (steps[i] + steps[i + 1] + steps[i + 2]) % 10 == 0)
    print("analytic (fitted on full stream; step hist is the fit target):")
    print("  real step counts mod10: %s"
          % [steps.count(k) for k in range(10)])
    print("  real step reversals s_t=-s_{t-1}: %d of %d (lag-2 equality)"
          % (reversal, len(steps) - 1))
    print("  real triple step sums =0 mod10: %d of %d (lag-3 equality)"
          % (triple0, len(steps) - 2))
    print("  step_iid expected lag_eq_2 count: %.2f of %d (p=%.4f)"
          % (p_lag2_step * (n - 2), n - 2, p_lag2_step))
    print("  step_iid expected lag_eq_3 count: %.2f of %d (p=%.4f)"
          % (p_lag3_step * (n - 3), n - 3, p_lag3_step))
    print("  order1_digit expected lag_eq_2 count (empirical contexts):"
          " %.2f of %d" % (exp_lag2_o1, n - 2))
    print("  order1_digit expected lag_eq_3 count (empirical contexts):"
          " %.2f of %d" % (exp_lag3_o1, n - 3))
    print()


# --- Blocked cross-validation -------------------------------------------

def cross_validate(d):
    """5 contiguous folds over transition index i (d[i] -> d[i+1]).

    Every model is scored on the same held-out transitions (i>=2, so
    all contexts exist): mean log-likelihood per transition, and mean
    probability mass on the lag-2 digit d[i-1] / lag-3 digit d[i-2],
    neither of which ever occurs as d[i+1] in the real stream. A model
    with the right memory should put near-zero mass there out of
    sample; a memoryless kernel cannot.
    """
    n = len(d)
    trans_idx = list(range(2, n - 1))
    chunk = (len(trans_idx) + 4) // 5
    folds = [trans_idx[k * chunk:(k + 1) * chunk] for k in range(5)]
    names = ("iid_marginal", "step_iid", "order1_digit", "step_pair",
             "order2_backoff")
    totals = {name: [0.0, 0.0, 0.0, 0] for name in names}
    fold_ll = {name: [] for name in names}
    for fold in folds:
        held = set(fold)
        train = [i for i in range(n - 1) if i not in held]
        models = fit_models(d, train_idx=train)
        per_fold = {name: [0.0, 0] for name in names}
        for i in fold:
            hist = d[:i + 1]
            actual = d[i + 1]
            for name in names:
                probs = next_probs(models[name], hist)
                ll = math.log(max(probs[actual], 1e-300))
                totals[name][0] += ll
                totals[name][1] += probs[d[i - 1]]
                totals[name][2] += probs[d[i - 2]]
                totals[name][3] += 1
                per_fold[name][0] += ll
                per_fold[name][1] += 1
        for name in names:
            fold_ll[name].append(per_fold[name][0] / per_fold[name][1])
    print("blocked 5-fold CV (held-out transitions i>=2, same set all"
          " models):")
    print("  %-16s %12s %10s %14s %14s"
          % ("model", "mean_ll", "fold_sd", "mass_lag2", "mass_lag3"))
    for name in names:
        ll_sum, m2, m3, cnt = totals[name]
        print("  %-16s %12.4f %10.4f %14.4f %14.4f"
              % (name, ll_sum / cnt,
                 statistics.pstdev(fold_ll[name]), m2 / cnt, m3 / cnt))
    print("  (mass_lag2/3 = mean held-out P(next = lag-2 / lag-3 digit);"
          " real rate is 0)")
    print()


# --- Simulation scoring ---------------------------------------------------

def score_block(title, real_fp, samples, joint_zero):
    print("== %s ==" % title)
    print("  P(sim lag_eq_2=0 and lag_eq_3=0) = %.4f" % joint_zero)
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
        if metric in CIRCULAR:
            flag = " (circular: fitted)"
        elif pctile <= 0.005 or pctile >= 0.995:
            flag = " ***"
            extreme.append(metric)
        print("  %-28s %10s %10.4f %10.4f %8.3f%s"
              % (metric, real_value, mean, sd, pctile, flag))
    print("  extreme-tail held-out metrics (%d): %s"
          % (len(extreme), ", ".join(extreme) if extreme else "none"))
    print()
    return extreme


def run_sims(label, gen_fn, replicates, real_fp, seed):
    rng = random.Random(seed)
    samples = {metric: [] for metric in METRICS}
    joint_zero = 0
    for _ in range(replicates):
        stream, offset = gen_fn(rng)
        fp = fingerprint(stream, phase_offset=offset)
        for metric in METRICS:
            samples[metric].append(fp[metric])
        if fp["lag_eq_2"] == 0 and fp["lag_eq_3"] == 0:
            joint_zero += 1
    return score_block(label, real_fp, samples, joint_zero / replicates)


def main(argv):
    if len(argv) > 1:
        grid_path = argv[1]
    else:
        grid_path = str(
            Path(__file__).resolve().parents[2] / "data" / "grid.txt")
    letters, d = load_grid(grid_path)
    n = len(d)
    assert n == 525, "expected 525 digits"
    assert len(letters) == 525, "expected 525 letters"
    # Letter layer is the fixed 26-cycle; P sits at phase 17.
    for i, ch in enumerate(letters):
        assert ch == CYCLE[i % 26], "letter cycle break"
    assert CYCLE[P_PHASE] == "P"
    grey = "".join(str(d[i]) for i in range(n) if letters[i] == "O")
    assert grey == "10219675314392290314", "grey digit extraction"
    real_fp = fingerprint(d)
    steps = [(d[i + 1] - d[i]) % 10 for i in range(n - 1)]
    assert [steps.count(k) for k in range(10)] == \
        [0, 6, 46, 92, 75, 66, 76, 85, 50, 28], "step histogram"
    assert real_fp["lag_eq_1"] == 0
    assert real_fp["lag_eq_2"] == 0
    assert real_fp["lag_eq_3"] == 0
    assert real_fp["p_distinct"] == 5

    total_replicates = 8 * FULL_REPLICATES + 3 * 2 * SPLIT_REPLICATES
    assert total_replicates <= CAP, "replicate cap exceeded"
    print("agent-143 step-kernel Markov models vs real fingerprint")
    print("replicates total=%d cap=%d truncated=0 hits=0"
          % (total_replicates, CAP))
    print("alpha=%.2f beta=%.1f base_seed=%d" % (ALPHA, BETA, BASE_SEED))
    print("real fingerprint: %s" % real_fp)
    print()

    models = fit_models(d)
    analytic(d, models)
    cross_validate(d)

    start = d[:2]
    full_names = ("iid_marginal", "step_iid", "order1_digit",
                  "step_pair", "order2_backoff", "step_iid_ban23",
                  "order1_ban23")
    for j, name in enumerate(full_names):
        model = models[name]

        def gen(rng, model=model):
            return simulate(model, rng, n, start), 0

        run_sims("full-fit %s (n=%d)" % (name, FULL_REPLICATES),
                 gen, FULL_REPLICATES, real_fp, BASE_SEED + j)

    def gen_shuffled(rng):
        return simulate_shuffled_steps(rng, steps, d[0]), 0

    run_sims("full-fit shuffled_steps (n=%d)" % FULL_REPLICATES,
             gen_shuffled, FULL_REPLICATES, real_fp, BASE_SEED + 7)

    # Split-half: fit on one half, simulate the other half's length and
    # phase offset, score against that half. Genuinely out of sample.
    half = n // 2
    segments = ((d[:half], 0), (d[half:], half))
    split_names = ("order1_digit", "step_pair", "order2_backoff")
    for s, (fit_seg, fit_off) in enumerate(segments):
        test_seg, test_off = segments[1 - s]
        seg_models = fit_models(fit_seg)
        test_fp = fingerprint(test_seg, phase_offset=test_off)
        for j, name in enumerate(split_names):
            model = seg_models[name]
            seg_start = test_seg[:2]
            seg_len = len(test_seg)

            def gen_split(rng, model=model, seg_start=seg_start,
                          seg_len=seg_len, test_off=test_off):
                return simulate(model, rng, seg_len, seg_start), test_off

            run_sims(
                "split-half fit[%d] %s -> other half (n=%d)"
                % (s, name, SPLIT_REPLICATES),
                gen_split, SPLIT_REPLICATES, test_fp,
                BASE_SEED + 100 + 10 * s + j)

    print("done: statistics only, no oracle candidates, hits=0")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
