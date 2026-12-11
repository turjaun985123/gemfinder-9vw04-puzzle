"""Agent 141 (batch 15): fingerprint metric suite v2 for the 525-digit stream.

Defines exact scalar metrics of the row-major digit stream (letters fixed
in place) and their null distributions under two controls, simulated in
CI only:

  * iid uniform digits 0-9, letters fixed;
  * shuffled real digits (uniform permutation of the real multiset, so
    marginals are preserved exactly), letters fixed.

PRE-REGISTERED CAP: 4,000 replicates per null = 8,000 simulation offers
total, 0 oracle checks (bound: <=20,000 offers). No candidates, keys or
digit streams are generated for checking or printed; output is counts /
statistics only (real metric, null mean/sd, percentile of the real value
in each null). Percentile = (#{sim < real} + 0.5*#{sim == real}) / R.
Extreme flag: percentile <= 0.005 or >= 0.995 (descriptive, uncorrected
across metrics; see experiments/batch-15/agent-141.md).

Deterministic seeds: iid Random(141001), shuffled Random(141002).
Pure stdlib. Not run locally by its author (workspace law: CI is judge).
"""
import math
import os
import random
import sys
import time

REPLICATES_PER_NULL = 4000
TOTAL_OFFERS_CAP = 20000
assert 2 * REPLICATES_PER_NULL <= TOTAL_OFFERS_CAP

CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"          # fixed 26-letter cycle
GREY_O_DIGITS = "10219675314392290314"        # author grey map sequence
P_LETTER = "P"


def load_grid():
    """Return (letters, digits) row-major from data/grid.txt, pinned."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "..", "..", "data", "grid.txt")
    with open(path) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21, "row count"
    letters, digits = [], []
    for row in rows:
        assert len(row) == 50, "row width"
        for i in range(0, 50, 2):
            assert row[i].isalpha() and row[i + 1].isdigit(), "pair shape"
            letters.append(row[i])
            digits.append(int(row[i + 1]))
    assert len(digits) == 525, "digit count"
    expected_letters = [CYCLE[i % 26] for i in range(525)]
    assert letters == expected_letters, "letter cycle"
    grey = "".join(str(d) for ch, d in zip(letters, digits) if ch == "O")
    assert grey == GREY_O_DIGITS, "grey O digits"
    return letters, digits


def best_arc(counts, n, width):
    """Max fraction of n in any contiguous mod-10 arc of given width."""
    doubled = counts + counts
    window = sum(doubled[:width])
    best = window
    for start in range(1, 10):
        window += doubled[start + width - 1] - doubled[start - 1]
        if window > best:
            best = window
    return best / n


def metrics(letters, d):
    """Exact fingerprint v2: ordered dict name -> float. Definitions in
    experiments/batch-15/agent-141.md; every null replicate is scored by
    this identical function (incl. maximised arcs: same post-hoc max)."""
    n = len(d)
    m = {}

    # --- marginals ---
    counts = [0] * 10
    for x in d:
        counts[x] += 1
    for v in range(10):
        m["marginal_%d" % v] = counts[v]
    exp = n / 10.0
    m["marginal_chi2_uniform"] = sum((c - exp) ** 2 / exp for c in counts)
    m["marginal_range"] = max(counts) - min(counts)
    m["marginal_sd"] = math.sqrt(
        sum((c - exp) ** 2 for c in counts) / 10.0)
    m["marginal_entropy_bits"] = -sum(
        (c / n) * math.log2(c / n) for c in counts if c)
    mean_d = sum(d) / n
    var_d = sum((x - mean_d) ** 2 for x in d) / n
    m["digit_mean"] = mean_d
    m["digit_var"] = var_d

    # --- lag 1..10 equality ---
    for lag in range(1, 11):
        m["lag_eq_%d" % lag] = sum(
            1 for i in range(n - lag) if d[i] == d[i + lag])

    # --- steps: mod-10, signed, |step| ---
    steps = [d[i + 1] - d[i] for i in range(n - 1)]
    mod_counts = [0] * 10
    signed_counts = [0] * 19                    # index step+9
    abs_counts = [0] * 10
    bigrams = set()
    trans = [[0] * 10 for _ in range(10)]
    for i, s in enumerate(steps):
        mod_counts[s % 10] += 1
        signed_counts[s + 9] += 1
        abs_counts[abs(s)] += 1
        bigrams.add(d[i] * 10 + d[i + 1])
        trans[d[i]][d[i + 1]] += 1
    for v in range(10):
        m["step_mod_%d" % v] = mod_counts[v]
    for s in range(-9, 10):
        m["step_signed_%+d" % s] = signed_counts[s + 9]
    for v in range(10):
        m["step_abs_%d" % v] = abs_counts[v]
    ns = len(steps)
    m["step_mean"] = sum(steps) / ns
    m["step_mean_abs"] = sum(abs(s) for s in steps) / ns
    m["step_var"] = sum(s * s for s in steps) / ns - m["step_mean"] ** 2
    m["step_share_signed_34"] = (
        signed_counts[12] + signed_counts[13]
        + signed_counts[6] + signed_counts[5]) / ns      # +3,+4,-3,-4
    m["step_share_mod_3467"] = (
        mod_counts[3] + mod_counts[4]
        + mod_counts[6] + mod_counts[7]) / ns
    # +1 suppression, both readings and asymmetry
    m["plus1_mod"] = mod_counts[1]
    m["minus1_mod"] = mod_counts[9]
    m["plus1_minus_minus1_mod"] = mod_counts[1] - mod_counts[9]
    m["plus1_signed"] = signed_counts[10]
    m["minus1_signed"] = signed_counts[8]
    m["plus1_minus_minus1_signed"] = signed_counts[10] - signed_counts[8]
    m["distinct_bigrams"] = len(bigrams)
    row_tot = [sum(trans[a]) for a in range(10)]
    col_tot = [sum(trans[a][b] for a in range(10)) for b in range(10)]
    chi2 = 0.0
    for a in range(10):
        for b in range(10):
            e = row_tot[a] * col_tot[b] / ns
            if e > 0:
                chi2 += (trans[a][b] - e) ** 2 / e
    m["transition_chi2_indep"] = chi2

    # --- letter-conditioned arcs (letters fixed; n=21 for cycle[0:5],
    #     n=20 for the other 21 letters) ---
    letter_counts = {ch: [0] * 10 for ch in CYCLE}
    letter_n = {ch: 0 for ch in CYCLE}
    for ch, x in zip(letters, d):
        letter_counts[ch][x] += 1
        letter_n[ch] += 1
    distincts, best5s, best6s, chi2s = [], [], [], []
    for ch in CYCLE:
        c = letter_counts[ch]
        ln = letter_n[ch]
        distincts.append(sum(1 for v in c if v))
        best5s.append(best_arc(c, ln, 5))
        best6s.append(best_arc(c, ln, 6))
        e = ln / 10.0
        chi2s.append(sum((v - e) ** 2 / e for v in c))
    m["letter_min_distinct"] = min(distincts)
    m["letter_mean_distinct"] = sum(distincts) / 26.0
    m["letter_max_best5arc"] = max(best5s)
    m["letter_mean_best5arc"] = sum(best5s) / 26.0
    m["letter_max_best6arc"] = max(best6s)
    m["letter_max_chi2_uniform"] = max(chi2s)
    m["letter_mean_chi2_uniform"] = sum(chi2s) / 26.0
    pc = letter_counts[P_LETTER]
    pn = letter_n[P_LETTER]
    for v in range(10):
        m["P_count_%d" % v] = pc[v]
    m["P_distinct"] = sum(1 for v in pc if v)
    m["P_best3arc"] = best_arc(pc, pn, 3)
    m["P_best4arc"] = best_arc(pc, pn, 4)
    m["P_best5arc"] = best_arc(pc, pn, 5)
    m["P_best6arc"] = best_arc(pc, pn, 6)
    # the specific real arc {6,7,8,9,0,1} and real digit set {0,1,6,7,8}
    m["P_arc_678901_frac"] = (
        pc[6] + pc[7] + pc[8] + pc[9] + pc[0] + pc[1]) / pn
    m["P_set_01678_frac"] = (
        pc[0] + pc[1] + pc[6] + pc[7] + pc[8]) / pn
    m["P_mean_digit"] = sum(v * pc[v] for v in range(10)) / pn
    pe = pn / 10.0
    m["P_chi2_uniform"] = sum((v - pe) ** 2 / pe for v in pc)

    # --- sign runs of signed step (zero steps compressed out) ---
    signs = [1 if s > 0 else -1 for s in steps if s != 0]
    run_lengths = []
    if signs:
        cur = 1
        for i in range(1, len(signs)):
            if signs[i] == signs[i - 1]:
                cur += 1
            else:
                run_lengths.append(cur)
                cur = 1
        run_lengths.append(cur)
    m["sign_runs"] = len(run_lengths)
    m["sign_run_max"] = max(run_lengths) if run_lengths else 0
    m["sign_run_mean"] = (sum(run_lengths) / len(run_lengths)
                          if run_lengths else 0.0)
    for ln in (1, 2, 3, 4):
        m["sign_run_len_%d" % ln] = sum(1 for r in run_lengths if r == ln)
    m["sign_run_len_5plus"] = sum(1 for r in run_lengths if r >= 5)
    m["step_up_count"] = sum(1 for s in steps if s > 0)
    m["step_down_count"] = sum(1 for s in steps if s < 0)

    # --- autocorrelation: digits lag 1..10, signed steps lag 1..5 ---
    # Pearson form: sum((x_i-mean)(x_{i+lag}-mean)) / sum((x-mean)^2)
    denom_d = sum((x - mean_d) ** 2 for x in d)
    for lag in range(1, 11):
        num = sum((d[i] - mean_d) * (d[i + lag] - mean_d)
                  for i in range(n - lag))
        m["digit_acf_%d" % lag] = num / denom_d if denom_d else 0.0
    mean_s = m["step_mean"]
    denom_s = sum((s - mean_s) ** 2 for s in steps)
    for lag in range(1, 6):
        num = sum((steps[i] - mean_s) * (steps[i + lag] - mean_s)
                  for i in range(ns - lag))
        m["step_acf_%d" % lag] = num / denom_s if denom_s else 0.0
    for k in (1, 2, 5, 10, 20):
        diffs = [d[i + k] - d[i] for i in range(n - k)]
        md = sum(diffs) / len(diffs)
        m["var_diff_%d" % k] = (
            sum((x - md) ** 2 for x in diffs) / len(diffs))

    # --- repeat gaps (distance to previous occurrence of same digit) ---
    last = [-1] * 10
    gaps = []
    per_digit_gaps = [[] for _ in range(10)]
    for i, x in enumerate(d):
        if last[x] >= 0:
            g = i - last[x]
            gaps.append(g)
            per_digit_gaps[x].append(g)
        last[x] = i
    gm = sum(gaps) / len(gaps)
    m["gap_mean"] = gm
    m["gap_sd"] = math.sqrt(sum((g - gm) ** 2 for g in gaps) / len(gaps))
    m["gap_min"] = min(gaps)
    m["gap_max"] = max(gaps)
    m["gap_frac_8_11"] = sum(1 for g in gaps if 8 <= g <= 11) / len(gaps)
    m["gap_frac_le3"] = sum(1 for g in gaps if g <= 3) / len(gaps)
    digit_gap_means = [sum(g) / len(g) for g in per_digit_gaps if g]
    m["gap_per_digit_mean_range"] = (
        max(digit_gap_means) - min(digit_gap_means))

    # --- overlapping windows ---
    m["window4_all_distinct_frac"] = sum(
        1 for i in range(n - 3) if len(set(d[i:i + 4])) == 4) / (n - 3)
    m["window5_all_distinct_frac"] = sum(
        1 for i in range(n - 4) if len(set(d[i:i + 5])) == 5) / (n - 4)
    wcounts = [0] * 10
    for x in d[:10]:
        wcounts[x] += 1
    spreads = [max(wcounts) - min(wcounts)]
    for i in range(10, n):
        wcounts[d[i - 10]] -= 1
        wcounts[d[i]] += 1
        spreads.append(max(wcounts) - min(wcounts))
    m["window10_spread_mean"] = sum(spreads) / len(spreads)
    m["window10_spread_max"] = max(spreads)

    # --- non-overlapping block counts (remainder tail ignored) ---
    for block in (10, 25, 26, 50):
        nb = n // block
        b_spreads, b_chi2, b_all, b_bal = [], [], 0, 0
        e = block / 10.0
        for bidx in range(nb):
            bc = [0] * 10
            for x in d[bidx * block:(bidx + 1) * block]:
                bc[x] += 1
            b_spreads.append(max(bc) - min(bc))
            b_chi2.append(sum((v - e) ** 2 / e for v in bc))
            if all(v > 0 for v in bc):
                b_all += 1
            if max(bc) - min(bc) <= 1:
                b_bal += 1
        m["block%d_spread_mean" % block] = sum(b_spreads) / nb
        m["block%d_chi2_mean" % block] = sum(b_chi2) / nb
        m["block%d_all_present_frac" % block] = b_all / nb
        m["block%d_balanced_frac" % block] = b_bal / nb
    # rows are blocks of 25 aligned to the grid: each digit 2-3 times
    balanced_rows = 0
    for r in range(21):
        bc = [0] * 10
        for x in d[r * 25:(r + 1) * 25]:
            bc[x] += 1
        if all(2 <= v <= 3 for v in bc):
            balanced_rows += 1
    m["balanced_rows_of_21"] = balanced_rows
    return m


def sanity_pin(real, letters, digits):
    """Pin extraction to agent-045's published exact counts."""
    assert [real["marginal_%d" % v] for v in range(10)] == \
        [52, 51, 61, 58, 54, 53, 55, 53, 45, 43], "marginals"
    assert [real["step_mod_%d" % v] for v in range(10)] == \
        [0, 6, 46, 92, 75, 66, 76, 85, 50, 28], "mod steps"
    assert real["plus1_signed"] == 5 and real["minus1_signed"] == 26
    assert real["lag_eq_1"] == real["lag_eq_2"] == real["lag_eq_3"] == 0
    assert real["P_distinct"] == 5 and real["P_set_01678_frac"] == 1.0
    assert real["P_arc_678901_frac"] == 1.0
    p_digits = sorted({x for ch, x in zip(letters, digits)
                       if ch == P_LETTER})
    assert p_digits == [0, 1, 6, 7, 8], "P digit set"
    print("sanity_pin=ok")


def run_null(name, letters, digits, real, rng, make_stream):
    """Accumulate mean/sd/percentile of real per metric; print nothing
    per replicate. Returns {metric: (mean, sd, pct)}."""
    names = list(real.keys())
    total = dict.fromkeys(names, 0.0)
    total_sq = dict.fromkeys(names, 0.0)
    less = dict.fromkeys(names, 0)
    equal = dict.fromkeys(names, 0)
    for _rep in range(REPLICATES_PER_NULL):
        sim = metrics(letters, make_stream(rng, digits))
        for key in names:
            v = sim[key]
            total[key] += v
            total_sq[key] += v * v
            if v < real[key]:
                less[key] += 1
            elif v == real[key]:
                equal[key] += 1
    out = {}
    r = REPLICATES_PER_NULL
    for key in names:
        mean = total[key] / r
        var = total_sq[key] / r - mean * mean
        sd = math.sqrt(var) if var > 0 else 0.0
        pct = (less[key] + 0.5 * equal[key]) / r
        out[key] = (mean, sd, pct)
    print("null=%s replicates=%d done" % (name, r))
    return out


def main():
    started = time.monotonic()
    letters, digits = load_grid()
    real = metrics(letters, digits)
    sanity_pin(real, letters, digits)
    print("metrics_count=%d replicates_per_null=%d total_offers=%d "
          "oracle_checks=0 cap=%d"
          % (len(real), REPLICATES_PER_NULL,
             2 * REPLICATES_PER_NULL, TOTAL_OFFERS_CAP))

    iid = run_null(
        "iid_uniform", letters, digits, real, random.Random(141001),
        lambda rng, _d: [rng.randrange(10) for _ in range(525)])

    def shuffled(rng, d):
        out = list(d)
        rng.shuffle(out)
        return out

    shuf = run_null(
        "shuffled_real", letters, digits, real, random.Random(141002),
        shuffled)

    extreme_iid = extreme_shuf = 0
    for key in real:
        im, isd, ip = iid[key]
        sm, ssd, sp = shuf[key]
        flag_i = ip <= 0.005 or ip >= 0.995
        flag_s = sp <= 0.005 or sp >= 0.995
        extreme_iid += 1 if flag_i else 0
        extreme_shuf += 1 if flag_s else 0
        print("metric=%s real=%.6g iid_mean=%.6g iid_sd=%.6g "
              "iid_pct=%.4f%s shuf_mean=%.6g shuf_sd=%.6g "
              "shuf_pct=%.4f%s"
              % (key, real[key], im, isd, ip, " ***" if flag_i else "",
                 sm, ssd, sp, " ***" if flag_s else ""))
    print("extreme_flags iid=%d shuffled=%d of metrics=%d "
          "(descriptive, uncorrected; shuffled marginals identical "
          "by construction)"
          % (extreme_iid, extreme_shuf, len(real)))
    print("total generated=%d checked=0 hits=0 elapsed_s=%.3f"
          % (2 * REPLICATES_PER_NULL, time.monotonic() - started))
    return 0


if __name__ == "__main__":
    sys.exit(main())
