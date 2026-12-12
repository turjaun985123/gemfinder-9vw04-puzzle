#!/usr/bin/env python3
"""Seat 254, batch 26: fingerprint comparison, three families.

Puzzle-first (P) vs key-first (K) vs operational null (N) on seat
244's FROZEN 18-metric vector (250 rule P1: same metrics, same
definitions, none dropped, none added), symmetric accounting (P2),
identifiability gate per pair, materiality bar from 250 S3(d)
(log10 LR >= 1 material, >= 2 strong). This seat is a fingerprint
input to seat 259/260; it issues no construction-direction verdict
(250 P3).

Families (one shared generic filler, so construction is the only
difference; filler = 244/238 rejection_dist2: sequential, uniform
among digits not in previous 3, linear |d - prev| >= 2):
  P puzzle-first: homogeneous filler over all 525 cells, nothing
    pre-fixed (grid/puzzle made first, key derived/fitted after;
    digit stream carries no seam).
  K key-first: 244 retrofit pooled over its three variants in equal
    thirds (contig36 / contig52 / scattered52 payload pre-fixed,
    uniform digits conditioned on lag-1..3 no-equal among payload
    cells, filler lookahead so lag-1..3 = 0, no dist>=2 enforced
    into payload cells -- that asymmetry is the seam).
  N operational null (249: flawed-fixed / no-fixed, no recoverable
    extraction): NOT a third digit generator. A flawed or absent
    extraction can sit on either construction, so N is generated
    as an explicit 50/50 mixture: each N stream is P-generated or
    K-generated (variant uniform) by coin flip. Consequence, stated
    before any run: true L_N = 0.5 L_P + 0.5 L_K, hence
    LR(P/N) <= 2 and LR(K/N) <= 2 for ANY digit fingerprint
    (log10 <= 0.301 < S3 materiality 1). No digit metric can
    materially favour P or K over N; a Gaussian-NB score claiming
    otherwise is model-misspecification artefact and is downgraded
    by pre-registered rule below. Conversely N can score over the
    worse-fitting of P/K, but only via its other component; that
    is relabelled, never read as independent null evidence.

Symmetric accounting (250 P2): identical filler (a choice fitted
to the real step distribution in 188/238 -- it cancels in every
pairwise contrast because all three families share it, so all 18
metrics are transfer metrics FOR THE CONTRASTS; absolute goodness
of fit is reported separately and credited to nobody), identical
payload size/location priors for K and the K-half of N, identical
replicate counts, train/test split, per-metric logLR cap, gate and
bands for every pair. Colour/grid-size/token choices (245/246) are
outside the digit vector, charged to no family and credited to
none here. No parsimony bonus beyond the LR itself.

Scoring (pre-registered in agent-254.md):
  - 3 families x 4,500 = 13,500 streams <= 20,000 cap.
    First 2,250 per family train, last 2,250 hold-out test.
    Seeds 254001..254003. K variants exactly 1,500 each.
  - Per family per metric: Gaussian (train mean/var, var floored
    1e-6). Pairwise logLR = sum over ALL 18 frozen metrics of
    per-metric Gaussian logLR capped at +-4 (244 cap; no metric
    selection on test -- P1 forbids dropping, and selecting on the
    test half would leak).
  - Identifiability gate per pair: AUC of pairwise logLR on test
    (A test vs B test). Below 0.70 that pair is declared
    non-identifiable on this vector and its real score is reported
    but not read as evidence.
  - Bands (gate passed): A favoured over B iff logLR_real(A/B)
    >= ln(10) (log10 LR >= 1, 250 S3 materiality) AND real above
    95th percentile of B test scores; symmetric for B over A;
    otherwise inconclusive for that pair. Strong flag at
    logLR >= 2 ln(10). Mixture downgrade: if the favoured side is
    P or K and the other side is N, verdict is capped at
    compatible_at_most_mixture_bound regardless of NB magnitude.
  - Absolute-fit descriptive: per family, count of metrics with
    |real - train mean| > 3 train sd (54 family x metric pairs;
    multiplicity noted, no verdict from this alone, 250 S2).
  - Per-metric test AUCs for the three pairs printed (descriptive;
    discriminating flag at AUC >= 0.65 or <= 0.35 as in 244).

Counts/statistics only; simulated streams never printed;
candidates_checked=0, hits=0 by construction. Stdlib only.
Not run locally (CI is the judge).
"""
import math
import os
import random
import sys
from collections import Counter
from operator import eq

N = 525
REPS = 4500
TRAIN = 2250
CAP = 20000
FAMILIES = ("puzzle_first", "key_first", "null_mixture")
KEY_VARIANTS = ("contig36", "contig52", "scattered52")
assert REPS * len(FAMILIES) <= CAP, "pre-registered cap exceeded"
assert REPS % len(KEY_VARIANTS) == 0
# Frozen seat-244 metric vector, verbatim (250 P1).
METRICS = ("plus1", "minus1", "share34", "step_chi2", "lag4", "lag9",
           "lag19", "lag29", "marginal_range", "gap_max",
           "win10_distinct", "min_phase_distinct", "len7_pairs",
           "lag29_run", "scan36_plus1_max", "scan52_plus1_max",
           "scan52_share34_min", "scan52_distinct_min")
AUC_DISCRIM = 0.65
AUC_GATE = 0.70
LOGLR_MATERIAL = math.log(10.0)       # log10 LR >= 1 (250 S3)
LOGLR_STRONG = 2.0 * math.log(10.0)   # log10 LR >= 2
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
    # Identical definitions to check_244_retro.py (frozen, 250 P1).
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
    """fixed: dict pos->digit (payload). Fill the rest left to right.
    Identical to 244: banned set <= 8, never dead-ends, truncated=0."""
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
        allowed = [v for v in range(10) if v not in banned
                   and (i == 0 or abs(v - out[i - 1]) >= 2)]
        assert allowed, "filler dead end (should be impossible)"
        out[i] = rng.choice(allowed)
        filled[i] = True
    return bytes(out)


def gen_puzzle(rng):
    return fill(rng, {})


def gen_key(rng, variant):
    if variant == "contig36":
        start = rng.randrange(N - 36 + 1)
        pos = list(range(start, start + 36))
    elif variant == "contig52":
        start = rng.randrange(N - 52 + 1)
        pos = list(range(start, start + 52))
    else:
        pos = sorted(rng.sample(range(N), 52))
    # Sequential conditioning, as fixed in 244 (whole-vector rejection
    # hung CI 48928215617).
    fixed = {}
    for p in pos:
        banned = {fixed[p - lag] for lag in (1, 2, 3) if p - lag in fixed}
        fixed[p] = rng.choice([v for v in range(10) if v not in banned])
    return fill(rng, fixed)


def auc(pos_vals, neg_vals):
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


def gauss_loglr(x, mu_a, var_a, mu_b, var_b):
    lr = (0.5 * math.log(var_b / var_a)
          - (x - mu_a) ** 2 / (2 * var_a)
          + (x - mu_b) ** 2 / (2 * var_b))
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

    data = {}
    null_counts = {"puzzle_like": 0, "key_like": 0}
    for idx, family in enumerate(FAMILIES):
        rng = random.Random(254001 + idx)
        rows = []
        for i in range(REPS):
            if family == "puzzle_first":
                stream = gen_puzzle(rng)
            elif family == "key_first":
                stream = gen_key(rng, KEY_VARIANTS[i % len(KEY_VARIANTS)])
            else:  # null_mixture: coin flip, independent streams
                if rng.random() < 0.5:
                    null_counts["puzzle_like"] += 1
                    stream = gen_puzzle(rng)
                else:
                    null_counts["key_like"] += 1
                    stream = gen_key(
                        rng, KEY_VARIANTS[rng.randrange(len(KEY_VARIANTS))])
            m = metrics(stream)
            assert m["lag1"] == m["lag2"] == m["lag3"] == 0, family
            rows.append(m)
        data[family] = rows
        print("family=%s streams=%d" % (family, len(rows)))
    print("null_mixture puzzle_like=%d key_like=%d"
          % (null_counts["puzzle_like"], null_counts["key_like"]))

    train = {f: data[f][:TRAIN] for f in FAMILIES}
    test = {f: data[f][TRAIN:] for f in FAMILIES}
    params = {f: {name: mean_var([r[name] for r in train[f]])
                  for name in METRICS} for f in FAMILIES}

    # Absolute fit descriptive (credited to nobody; 54 pairs).
    for f in FAMILIES:
        extreme = []
        for name in METRICS:
            mu, var = params[f][name]
            if abs(real_m[name] - mu) > 3.0 * math.sqrt(var):
                extreme.append(name)
        print("absolute_fit family=%s metrics_beyond_3sd=%d of=%d list=%s"
              % (f, len(extreme), len(METRICS), ",".join(extreme) or "none"))

    def pair_scores(a, b, rows):
        return [sum(gauss_loglr(r[name], *params[a][name],
                                *params[b][name]) for name in METRICS)
                for r in rows]

    pairs = (("puzzle_first", "key_first"),
             ("puzzle_first", "null_mixture"),
             ("key_first", "null_mixture"))
    # Per-metric descriptive AUCs, all three pairs, frozen vector.
    for name in METRICS:
        line = "metric=%s real_x100=%d" % (name, round(100 * real_m[name]))
        for a, b in pairs:
            av = auc([r[name] for r in test[a]],
                     [r[name] for r in test[b]])
            line += " auc_%s_vs_%s_x1000=%d disc=%d" % (
                a, b, round(1000 * av),
                1 if av >= AUC_DISCRIM or av <= 1 - AUC_DISCRIM else 0)
        for f in FAMILIES:
            line += " %s_test_mean_x100=%d" % (
                f, round(100 * sum(r[name] for r in test[f]) / len(test[f])))
        print(line)

    verdicts = {}
    for a, b in pairs:
        a_scores = pair_scores(a, b, test[a])
        b_scores = pair_scores(a, b, test[b])
        real_score = pair_scores(a, b, [real_m])[0]
        gate_auc = auc(a_scores, b_scores)
        pct_a = percentile(sorted(a_scores), real_score)
        pct_b = percentile(sorted(b_scores), real_score)
        if gate_auc < AUC_GATE:
            verdict = "nonidentifiable_on_frozen_vector"
        elif real_score >= LOGLR_MATERIAL and pct_b > 0.95:
            verdict = "%s_favoured_over_%s" % (a, b)
            if b == "null_mixture":
                # Analytic mixture bound LR <= 2 (log10 <= 0.301):
                # NB magnitude beyond that is misspecification.
                verdict = ("compatible_at_most_mixture_bound_"
                           "%s_over_null" % a)
        elif real_score <= -LOGLR_MATERIAL and pct_a < 0.05:
            verdict = "%s_favoured_over_%s" % (b, a)
            if a == "null_mixture":
                verdict = ("compatible_at_most_mixture_bound_"
                           "%s_over_null" % b)
            elif b == "null_mixture":
                verdict = ("null_mixture_favoured_over_%s_"
                           "via_other_component" % a)
        else:
            verdict = "inconclusive"
        verdicts[(a, b)] = verdict
        print("pair=%s_vs_%s loglr_real_x100=%d log10lr_real_x100=%d "
              "gate_auc_x1000=%d real_pct_in_%s_x1000=%d "
              "real_pct_in_%s_x1000=%d strong=%d verdict=%s"
              % (a, b, round(100 * real_score),
                 round(100 * real_score / math.log(10.0)),
                 round(1000 * gate_auc), a, round(1000 * pct_a),
                 b, round(1000 * pct_b),
                 1 if abs(real_score) >= LOGLR_STRONG else 0, verdict))

    # Fingerprint-level summary only; direction verdict is 259/260.
    pk = verdicts[("puzzle_first", "key_first")]
    print("fingerprint_summary puzzle_vs_key=%s "
          "null_materially_beatable_by_digits=0 "
          "mixture_bound_log10lr_x1000=%d"
          % (pk, round(1000 * math.log10(2.0))))
    print("candidates_checked=0 hits=0 streams=%d truncated=0 cap=%d"
          % (REPS * len(FAMILIES), CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
