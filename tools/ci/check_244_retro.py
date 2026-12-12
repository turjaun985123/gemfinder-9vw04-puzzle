#!/usr/bin/env python3
"""Seat 244, batch 25: construction-direction fingerprint, LR scoring.

Question: can any location-blind metric suite distinguish
  H_forward  grid-first: all 525 digits from one homogeneous
             constrained filler, from
  H_retro    payload-first ("retrofit"): a payload subset of
             positions was fixed first (uniform digits, conditioned
             only on the observed lag-1..3 no-equal rule), then the
             remaining cells were filled around it by the SAME
             generic constrained filler?
If the two simulated classes are not separable, construction
direction is non-identifiable from the digit stream alone and no
real-grid score may be read as evidence either way. If they are
separable, score the real grid likelihood-ratio style.

Filler (both hypotheses, identical): sequential, uniform among
digits not in previous 3, with linear |d - prev| >= 2 (agent-188 /
238 rejection_dist2 shape; the closest generic constrained filler,
chosen because plain rejection_k3 is already label-symmetric-dead
on +1/-1, agent-142/238). In H_retro the filler additionally may
not equal a fixed payload digit within the next 3 positions
(lookahead), so global lag-1..3 = 0 in every stream by
construction; it does NOT enforce the dist>=2 rule into a payload
cell (that asymmetry is exactly the seam a retrofit leaves).
Banned set size <= 3 (prev) + 3 (lookahead) + 2 (prev+-1) = 8 < 10,
so the filler can never dead-end; no restarts, no truncation.

Retrofit variants (payload size/location unknown, so generic):
  retro_contig36     contiguous block of 36, uniform random offset
                     (the author's 36-char mask scale, PUZZLE.md)
  retro_contig52     contiguous block of 52, uniform random offset
                     (WIF length scale)
  retro_scattered52  52 uniformly random positions
Payload digits iid uniform, rejection-conditioned on no equal
digits at lag 1..3 among payload cells (an author who published a
lag-clean grid either conditioned or got lucky; unconditioned
contiguous payload would violate lag-1..3 almost surely and is
already excluded by the real anchor, so it is not simulated).

Metric suite (location-blind; scan statistics are the candidate
seam detectors for a contiguous payload, global step counts for a
scattered one): plus1, minus1, share34, step_chi2, lag4, lag9,
lag19, lag29, marginal_range, gap_max, win10_distinct,
min_phase_distinct, len7_pairs, lag29_run, scan36_plus1_max,
scan52_plus1_max, scan52_share34_min, scan52_distinct_min.
Lag-1..3 equality is sanity only (0 by construction everywhere).

Pre-registered scoring (agent-244.md):
  - 4 models x 2500 replicates = 10,000 streams <= 20,000 cap.
    First 1250 per model = train, last 1250 = test (hold-out).
  - Per metric: AUC of retro-pooled vs forward on TEST.
    Discriminating iff AUC >= 0.65 or AUC <= 0.35.
  - Per-metric Gaussian log-likelihood-ratio (train mean/var,
    variance floored at 1e-6, per-metric logLR capped at +-4 so no
    single Gaussian tail can dominate); total logLR = sum over
    discriminating metrics only. Computed for pooled retro and,
    secondarily, per retrofit variant vs forward.
  - Identifiability gate: AUC of total logLR on test (retro vs
    forward). If < 0.70 the suite is declared weak and the real
    score is reported but NOT read as direction evidence.
  - Verdict (only if gate passes): logLR_real >= +3 and real above
    95th pct of forward test logLRs -> retrofit-favoured;
    logLR_real <= -3 and real below 5th pct of retro test logLRs
    -> forward-favoured; otherwise inconclusive.
  - Naive-Bayes independence is false (metrics correlate); that is
    why calibration is by the empirical test logLR distributions
    and percentiles, not by the raw logLR magnitude alone.

Counts/statistics only; simulated streams never printed;
candidates_checked=0, hits=0 by construction. Deterministic seeds
244001..244004. Stdlib only. Not run locally (CI is the judge).
"""
import math
import os
import random
import sys
from collections import Counter
from operator import eq

N = 525
REPS = 2500
TRAIN = 1250
CAP = 20000
MODELS = ("forward", "retro_contig36", "retro_contig52",
          "retro_scattered52")
RETRO = MODELS[1:]
assert REPS * len(MODELS) <= CAP, "pre-registered cap exceeded"
METRICS = ("plus1", "minus1", "share34", "step_chi2", "lag4", "lag9",
           "lag19", "lag29", "marginal_range", "gap_max",
           "win10_distinct", "min_phase_distinct", "len7_pairs",
           "lag29_run", "scan36_plus1_max", "scan52_plus1_max",
           "scan52_share34_min", "scan52_distinct_min")
AUC_DISCRIM = 0.65
AUC_GATE = 0.70
LOGLR_BAND = 3.0
LOGLR_CAP = 4.0


def load_digits():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "..", "..", "data", "grid.txt")
    digits = []
    with open(path) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), "grid shape"
    for row in rows:
        digits.extend(int(row[i]) for i in range(1, 50, 2))
    assert len(digits) == N, "digit count"
    return bytes(digits)


def scan_max(ind, width):
    cur = sum(ind[:width])
    best = cur
    for i in range(width, len(ind)):
        cur += ind[i] - ind[i - width]
        if cur > best:
            best = cur
    return best


def metrics(d):
    out = {}
    for lag in (1, 2, 3, 4, 9, 19, 29):
        out["lag%d" % lag] = sum(map(eq, d[lag:], d[:-lag]))
    steps = [(d[i] - d[i - 1]) % 10 for i in range(1, N)]
    sc = Counter(steps)
    out["plus1"] = sc[1]
    out["minus1"] = sc[9]
    out["share34"] = sc[3] + sc[4] + sc[6] + sc[7]
    exp = len(steps) / 10.0
    out["step_chi2"] = sum((sc[s] - exp) ** 2 / exp for s in range(10))
    counts = Counter(d)
    out["marginal_range"] = max(counts.values()) - min(
        counts.get(k, 0) for k in range(10))
    last = [-1] * 10
    gaps = []
    for i, v in enumerate(d):
        if last[v] >= 0:
            gaps.append(i - last[v])
        last[v] = i
    out["gap_max"] = max(gaps)
    win = Counter(d[:10])
    distinct_sum = len(win)
    for i in range(10, N):
        win[d[i]] += 1
        win[d[i - 10]] -= 1
        if win[d[i - 10]] == 0:
            del win[d[i - 10]]
        distinct_sum += len(win)
    out["win10_distinct"] = distinct_sum / (N - 9)
    phases = [set() for _ in range(26)]
    for i, v in enumerate(d):
        phases[i % 26].add(v)
    out["min_phase_distinct"] = min(len(s) for s in phases)
    seen = Counter()
    pairs = 0
    for i in range(N - 6):
        key = d[i:i + 7]
        pairs += seen[key]
        seen[key] += 1
    out["len7_pairs"] = pairs
    run = best = 0
    for i in range(29, N):
        run = run + 1 if d[i] == d[i - 29] else 0
        if run > best:
            best = run
    out["lag29_run"] = best
    plus1_ind = [1 if s == 1 else 0 for s in steps]
    share_ind = [1 if s in (3, 4, 6, 7) else 0 for s in steps]
    out["scan36_plus1_max"] = scan_max(plus1_ind, 35)
    out["scan52_plus1_max"] = scan_max(plus1_ind, 51)
    out["scan52_share34_min"] = 51 - scan_max(
        [1 - x for x in share_ind], 51)
    win52 = Counter(d[:52])
    dmin = len(win52)
    for i in range(52, N):
        win52[d[i]] += 1
        win52[d[i - 52]] -= 1
        if win52[d[i - 52]] == 0:
            del win52[d[i - 52]]
        if len(win52) < dmin:
            dmin = len(win52)
    out["scan52_distinct_min"] = dmin
    return out


def fill(rng, fixed):
    """fixed: dict pos->digit (payload). Fill the rest left to right."""
    out = bytearray(N)
    filled = [False] * N
    for pos, v in fixed.items():
        out[pos] = v
        filled[pos] = True
    for i in range(N):
        if filled[i]:
            continue
        banned = set()
        for lag in (1, 2, 3):
            if i - lag >= 0:
                banned.add(out[i - lag])
            if i + lag < N and filled[i + lag]:
                banned.add(out[i + lag])
        # dist>=2 below is linear, not modular: 9->0 and 0->9 are
        # allowed (agent-238 rejection_dist2 exactly).
        allowed = [v for v in range(10) if v not in banned
                   and (i == 0 or abs(v - out[i - 1]) >= 2)]
        assert allowed, "filler dead end (should be impossible)"
        out[i] = rng.choice(allowed)
        filled[i] = True
    return bytes(out)


def payload_positions(rng, model):
    if model == "retro_contig36":
        start = rng.randrange(N - 36 + 1)
        return list(range(start, start + 36))
    if model == "retro_contig52":
        start = rng.randrange(N - 52 + 1)
        return list(range(start, start + 52))
    return sorted(rng.sample(range(N), 52))


def gen(rng, model):
    if model == "forward":
        return fill(rng, {})
    pos = payload_positions(rng, model)
    # Sequential conditioning (coordinator fix: whole-vector rejection
    # acceptance ~0.9^147 for contig52 hung CI 48928215617, cancelled).
    fixed = {}
    for p in pos:
        banned = {fixed[p - lag] for lag in (1, 2, 3) if p - lag in fixed}
        fixed[p] = rng.choice([v for v in range(10) if v not in banned])
    return fill(rng, fixed)


def auc(pos_vals, neg_vals):
    """P(pos > neg) + 0.5 P(equal), rank method with ties."""
    tagged = [(v, 1) for v in pos_vals] + [(v, 0) for v in neg_vals]
    tagged.sort(key=lambda t: t[0])
    rank_sum = 0.0
    i = 0
    while i < len(tagged):
        j = i
        while j < len(tagged) and tagged[j][0] == tagged[i][0]:
            j += 1
        avg_rank = (i + 1 + j) / 2.0
        rank_sum += avg_rank * sum(t[1] for t in tagged[i:j])
        i = j
    npos, nneg = len(pos_vals), len(neg_vals)
    return (rank_sum - npos * (npos + 1) / 2.0) / (npos * nneg)


def mean_var(vals):
    mu = sum(vals) / len(vals)
    var = sum((v - mu) ** 2 for v in vals) / len(vals)
    return mu, max(var, 1e-6)


def gauss_loglr(x, mu_r, var_r, mu_f, var_f):
    lr = (0.5 * math.log(var_f / var_r)
          - (x - mu_r) ** 2 / (2 * var_r)
          + (x - mu_f) ** 2 / (2 * var_f))
    return max(-LOGLR_CAP, min(LOGLR_CAP, lr))


def percentile(sorted_vals, x):
    below = sum(1 for v in sorted_vals if v < x)
    equal = sum(1 for v in sorted_vals if v == x)
    return (below + 0.5 * equal) / len(sorted_vals)


def main():
    real = load_digits()
    real_m = metrics(real)
    assert real_m["lag1"] == real_m["lag2"] == real_m["lag3"] == 0
    assert real_m["plus1"] == 6 and real_m["minus1"] == 28
    assert real_m["share34"] == 328
    assert (real_m["lag9"], real_m["lag19"], real_m["lag29"]) == (89, 99, 105)
    for name in METRICS:
        print("real metric=%s value_x100=%d"
              % (name, round(100 * real_m[name])))

    # data[model] = list of metric dicts, train then test.
    data = {}
    for idx, model in enumerate(MODELS):
        rng = random.Random(244001 + idx)
        rows = []
        for _ in range(REPS):
            stream = gen(rng, model)
            m = metrics(stream)
            assert m["lag1"] == m["lag2"] == m["lag3"] == 0, model
            rows.append(m)
        data[model] = rows
        print("model=%s streams=%d" % (model, len(rows)))

    fwd_train, fwd_test = data["forward"][:TRAIN], data["forward"][TRAIN:]
    retro_train = [r for m in RETRO for r in data[m][:TRAIN]]
    retro_test = [r for m in RETRO for r in data[m][TRAIN:]]

    # Per-metric discrimination on hold-out test.
    discriminating = []
    for name in METRICS:
        a = auc([r[name] for r in retro_test],
                [r[name] for r in fwd_test])
        disc = a >= AUC_DISCRIM or a <= 1 - AUC_DISCRIM
        if disc:
            discriminating.append(name)
        print("metric=%s test_auc_x1000=%d discriminating=%d "
              "real_x100=%d fwd_test_mean_x100=%d retro_test_mean_x100=%d"
              % (name, round(1000 * a), 1 if disc else 0,
                 round(100 * real_m[name]),
                 round(100 * sum(r[name] for r in fwd_test) / len(fwd_test)),
                 round(100 * sum(r[name] for r in retro_test)
                       / len(retro_test))))
    print("discriminating_count=%d discriminating=%s"
          % (len(discriminating), ",".join(discriminating) or "none"))

    def score(rows_train_retro, x_rows):
        params = {}
        for name in discriminating:
            mu_r, var_r = mean_var([r[name] for r in rows_train_retro])
            mu_f, var_f = mean_var([r[name] for r in fwd_train])
            params[name] = (mu_r, var_r, mu_f, var_f)
        return [sum(gauss_loglr(r[name], *params[name])
                    for name in discriminating) for r in x_rows]

    # Pooled-retro LR: identifiability gate + real score + calibration.
    fwd_scores = score(retro_train, fwd_test)
    retro_scores = score(retro_train, retro_test)
    real_score = score(retro_train, [real_m])[0]
    gate_auc = auc(retro_scores, fwd_scores)
    real_pct_fwd = percentile(sorted(fwd_scores), real_score)
    real_pct_retro = percentile(sorted(retro_scores), real_score)
    print("pooled loglr_real_x100=%d gate_auc_x1000=%d "
          "real_pct_in_forward_x1000=%d real_pct_in_retro_x1000=%d"
          % (round(100 * real_score), round(1000 * gate_auc),
             round(1000 * real_pct_fwd), round(1000 * real_pct_retro)))
    if not discriminating or gate_auc < AUC_GATE:
        verdict = "weak_suite_direction_nonidentifiable"
    elif real_score >= LOGLR_BAND and real_pct_fwd > 0.95:
        verdict = "retrofit_favoured"
    elif real_score <= -LOGLR_BAND and real_pct_retro < 0.05:
        verdict = "forward_favoured"
    else:
        verdict = "inconclusive"
    print("verdict=%s" % verdict)

    # Secondary: per-variant LR (same discriminating set, no verdict).
    for model in RETRO:
        train = data[model][:TRAIN]
        test = data[model][TRAIN:]
        v_scores = score(train, test)
        f_scores = score(train, fwd_test)
        r_score = score(train, [real_m])[0]
        print("variant=%s loglr_real_x100=%d test_auc_x1000=%d "
              "real_pct_in_forward_x1000=%d real_pct_in_variant_x1000=%d"
              % (model, round(100 * r_score),
                 round(1000 * auc(v_scores, f_scores)),
                 round(1000 * percentile(sorted(f_scores), r_score)),
                 round(1000 * percentile(sorted(v_scores), r_score))))

    print("candidates_checked=0 hits=0 streams=%d truncated=0 cap=%d"
          % (REPS * len(MODELS), CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
