#!/usr/bin/env python3
"""Agent 142 (batch 15): rejection sampler with lag-1..3 equality bans.

Question: can iid-uniform-with-rejection (ban a digit equal to any of
the previous 1/2/3 digits), in its variants, reproduce the real digit
fingerprint -- +1 step suppression (mod-10 step +1 count 6 vs -1
count 28), +-3/+-4 step dominance (share 328/524), no equal digits at
lags 1-3, near-uniform marginals, and the P-arc (letter P pairs only
with digits {0,1,6,7,8}, 20 occurrences)?

Variants (all length-525 streams, letters = fixed 26-cycle, P phase
17, rows of 25 pairs):

  seq_k1 / seq_k2 / seq_k3
      Per-position resample-until-pass: draw iid uniform, reject if
      equal to any of the previous k digits. Equivalent to uniform
      choice among the allowed digits. seq_k3 is also the exact
      distribution of whole-stream rejection (draw all 525 iid,
      accept only if no lag-1..3 equality anywhere): acceptance
      depends only on the equality pattern, so by digit-label
      permutation symmetry every valid stream is equiprobable under
      both schemes. Literal whole-stream rejection is infeasible
      (acceptance 0.72 * 0.7**522, log10 ~ -81), hence the theorem
      plus a small exact-enumeration check below instead of literal
      resampling.
  row_block_k3_no_context
      Each 25-digit row rejection-sampled as a block with the lag-3
      ban inside the row only; context does NOT carry across rows.
      Simulated via the within-row sequential equivalent (same
      label-symmetry argument inside a block).
  seq_k3_lag26_ban
      Letter-history conditioning: also ban the digit used at the
      previous occurrence of the same letter (lag 26).
  seq_k3_p_arc
      Letter conditioning fitted to the anomaly: at P positions the
      allowed set is intersected with {0,1,6,7,8} (P-arc then holds
      by construction -- circular for P metrics; the test is
      transfer to +1 / +-3/+-4 / marginals).
  letter_shift_u_k3
      Letter conditioning via offset: u stream is rejection-sampled
      with lag-3 ban, digit = (u + cycle phase) mod 10. Rejection
      acts pre-shift, so digit-level lag bans are not guaranteed.

Pre-registered cap: 7 variants x 2000 replicates = 14,000 simulated
streams + 4,096 exact-enumeration sequences (alphabet 4, lag-2 ban,
length 6) = 18,096 offers <= 20,000 cap. Truncated must be 0; the
script asserts completion of every planned replicate.

Statistics only: no oracle candidates, nothing key-shaped, simulated
streams are never printed. Decision rule (pre-registered): a variant
is a plausible sole mechanism only if the real value lies in the
central 99% (percentile 0.005..0.995) of its replicate distribution
on every core metric not fixed by construction for that variant.
"""

import itertools
import math
import random
import statistics
import sys
from pathlib import Path

N_DIGITS = 525
ROW_LEN = 25
P_PHASE = 17
P_ARC = (0, 1, 6, 7, 8)
REPLICATES = 2000
CAP = 20000
BASE_SEED = 142000

CORE_METRICS = (
    "plus1_mod",
    "minus1_mod",
    "share34_mod",
    "mean_abs_step",
    "lag_eq_1",
    "lag_eq_2",
    "lag_eq_3",
    "count_range",
    "marginal_chi2",
    "p_distinct",
    "p_fixed_arc_frac",
    "min_phase_distinct",
    "max_phase_best5arc_frac",
    "step_l1_vs_real",
)


def load_pairs(path):
    text = Path(path).read_text(encoding="utf-8")
    letters = [ch for ch in text if ch.isalpha()]
    digits = [int(ch) for ch in text if ch.isdigit()]
    return letters, digits


def best_arc_frac(counts, total, arc=5):
    best = 0
    for start in range(10):
        s = 0
        for k in range(arc):
            s += counts[(start + k) % 10]
        if s > best:
            best = s
    return best / total


def fingerprint(d, real_step_mod=None):
    n = len(d)
    counts = [0] * 10
    for x in d:
        counts[x] += 1
    step_mod = [0] * 10
    abs_step_sum = 0
    for i in range(n - 1):
        step_mod[(d[i + 1] - d[i]) % 10] += 1
        abs_step_sum += abs(d[i + 1] - d[i])
    expected = n / 10.0
    chi2 = sum((c - expected) ** 2 / expected for c in counts)

    phase_counts = [[0] * 10 for _ in range(26)]
    phase_totals = [0] * 26
    for i, x in enumerate(d):
        phase_counts[i % 26][x] += 1
        phase_totals[i % 26] += 1
    phase_distinct = [
        sum(1 for c in phase_counts[p] if c > 0) for p in range(26)
    ]
    phase_best5 = [
        best_arc_frac(phase_counts[p], phase_totals[p]) for p in range(26)
    ]
    p_counts = phase_counts[P_PHASE]
    p_total = phase_totals[P_PHASE]

    fp = {}
    fp["plus1_mod"] = step_mod[1]
    fp["minus1_mod"] = step_mod[9]
    fp["share34_mod"] = (
        step_mod[3] + step_mod[4] + step_mod[6] + step_mod[7]
    ) / (n - 1)
    fp["mean_abs_step"] = abs_step_sum / (n - 1)
    for lag in (1, 2, 3):
        fp["lag_eq_%d" % lag] = sum(
            1 for i in range(n - lag) if d[i] == d[i + lag]
        )
    fp["count_range"] = max(counts) - min(counts)
    fp["marginal_chi2"] = chi2
    fp["p_distinct"] = phase_distinct[P_PHASE]
    fp["p_fixed_arc_frac"] = (
        sum(p_counts[v] for v in P_ARC) / p_total
    )
    fp["min_phase_distinct"] = min(phase_distinct)
    fp["max_phase_best5arc_frac"] = max(phase_best5)
    if real_step_mod is None:
        fp["step_l1_vs_real"] = 0.0
    else:
        fp["step_l1_vs_real"] = sum(
            abs(step_mod[k] - real_step_mod[k]) for k in range(10)
        ) / (n - 1)
    fp["_step_mod"] = step_mod
    fp["_counts"] = counts
    return fp


# --- Generators: (rng) -> list of 525 digits -------------------------

def make_seq(k):
    def gen(rng):
        out = []
        while len(out) < N_DIGITS:
            banned = set(out[-k:]) if out else set()
            allowed = [x for x in range(10) if x not in banned]
            out.append(rng.choice(allowed))
        return out
    return gen


def gen_row_block(rng):
    out = []
    while len(out) < N_DIGITS:
        row_start = len(out)
        while len(out) - row_start < ROW_LEN and len(out) < N_DIGITS:
            context = out[max(row_start, len(out) - 3):]
            banned = set(context)
            allowed = [x for x in range(10) if x not in banned]
            out.append(rng.choice(allowed))
    return out


def gen_lag26_ban(rng):
    out = []
    while len(out) < N_DIGITS:
        banned = set(out[-3:]) if out else set()
        if len(out) >= 26:
            banned.add(out[-26])
        allowed = [x for x in range(10) if x not in banned]
        out.append(rng.choice(allowed))
    return out


def gen_p_arc(rng):
    out = []
    while len(out) < N_DIGITS:
        banned = set(out[-3:]) if out else set()
        if len(out) % 26 == P_PHASE:
            allowed = [x for x in P_ARC if x not in banned]
        else:
            allowed = [x for x in range(10) if x not in banned]
        out.append(rng.choice(allowed))
    return out


def gen_letter_shift(rng):
    u = make_seq(3)(rng)
    return [(u[i] + (i % 26)) % 10 for i in range(N_DIGITS)]


VARIANTS = (
    ("seq_k1", make_seq(1)),
    ("seq_k2", make_seq(2)),
    ("seq_k3_whole_equiv", make_seq(3)),
    ("row_block_k3_no_context", gen_row_block),
    ("seq_k3_lag26_ban", gen_lag26_ban),
    ("seq_k3_p_arc", gen_p_arc),
    ("letter_shift_u_k3", gen_letter_shift),
)

# Metrics fixed by construction per variant (excluded from its
# extreme-tail count; reported but not judged).
BY_CONSTRUCTION = {
    "seq_k1": ("lag_eq_1",),
    "seq_k2": ("lag_eq_1", "lag_eq_2"),
    "seq_k3_whole_equiv": ("lag_eq_1", "lag_eq_2", "lag_eq_3"),
    "row_block_k3_no_context": (),
    "seq_k3_lag26_ban": ("lag_eq_1", "lag_eq_2", "lag_eq_3"),
    "seq_k3_p_arc": (
        "lag_eq_1", "lag_eq_2", "lag_eq_3",
        "p_distinct", "p_fixed_arc_frac",
    ),
    "letter_shift_u_k3": (),
}


def exact_enumeration_check():
    """Whole-stream rejection == sequential resample-until-pass.

    Alphabet 4, lag-2 ban, length 6: enumerate all 4**6 sequences.
    Under whole-stream rejection each valid sequence has probability
    1 / (#valid). Under sequential rejection a valid sequence has
    probability prod over positions of 1 / (#allowed at that point),
    which depends only on position, not on the values. Assert the
    two agree on every valid sequence. Returns (enumerated, valid).
    """
    alphabet, lag, length = 4, 2, 6
    valid_probs = []
    enumerated = 0
    for seq in itertools.product(range(alphabet), repeat=length):
        enumerated += 1
        ok = True
        for i in range(length):
            for back in range(1, lag + 1):
                if i - back >= 0 and seq[i] == seq[i - back]:
                    ok = False
        if not ok:
            continue
        prob = 1.0
        for i in range(length):
            banned = len(set(seq[max(0, i - lag):i]))
            prob *= 1.0 / (alphabet - banned)
        valid_probs.append(prob)
    assert valid_probs, "no valid sequences enumerated"
    whole_prob = 1.0 / len(valid_probs)
    max_diff = max(abs(p - whole_prob) for p in valid_probs)
    assert max_diff < 1e-12, "whole vs sequential distributions differ"
    total = sum(valid_probs)
    assert abs(total - 1.0) < 1e-9, "sequential probabilities do not sum to 1"
    print("exact_enumeration alphabet=%d lag=%d length=%d enumerated=%d "
          "valid=%d max_prob_diff=%.3g"
          % (alphabet, lag, length, enumerated, len(valid_probs), max_diff))
    return enumerated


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
    letters, real = load_pairs(grid_path)
    assert len(real) == N_DIGITS, "expected 525 digits"
    assert len(letters) == N_DIGITS, "expected 525 letters"
    # P positions are exactly phase 17 of the fixed 26-cycle.
    p_positions = [i for i, ch in enumerate(letters) if ch == "P"]
    assert len(p_positions) == 20, "expected 20 P pairs"
    assert all(i % 26 == P_PHASE for i in p_positions), "P phase drift"

    real_fp = fingerprint(real)
    real_step_mod = real_fp["_step_mod"]
    # Pin extraction to the published fingerprint (agents 005/045/076).
    assert real_fp["plus1_mod"] == 6
    assert real_fp["minus1_mod"] == 28
    assert real_fp["lag_eq_1"] == 0
    assert real_fp["lag_eq_2"] == 0
    assert real_fp["lag_eq_3"] == 0
    assert real_fp["p_distinct"] == 5
    assert real_fp["p_fixed_arc_frac"] == 1.0
    share34_count = (
        real_step_mod[3] + real_step_mod[4]
        + real_step_mod[6] + real_step_mod[7]
    )
    assert share34_count == 328

    planned = len(VARIANTS) * REPLICATES
    enum_offers = 4 ** 6
    total_offers = planned + enum_offers
    assert total_offers <= CAP, "pre-registered cap exceeded by design"
    print("agent-142 rejection-sampler fingerprint simulation")
    print("variants=%d replicates_per_variant=%d enum_offers=%d "
          "total_offers=%d cap=%d truncated=0"
          % (len(VARIANTS), REPLICATES, enum_offers, total_offers, CAP))
    print("whole_stream_acceptance_log10=%.2f (literal resampling "
          "infeasible; seq_k3 is its exact equivalent)"
          % (math.log10(0.72) + 522 * math.log10(0.7)))
    print("real mod-10 step counts: %s" % (real_step_mod,))
    print("real fingerprint:")
    for metric in CORE_METRICS:
        if metric == "step_l1_vs_real":
            continue
        print("  %-28s %s" % (metric, fmt(real_fp[metric])))

    enumerated = exact_enumeration_check()
    assert enumerated == enum_offers

    completed = 0
    for index, (name, gen) in enumerate(VARIANTS):
        rng = random.Random(BASE_SEED + index)
        samples = {metric: [] for metric in CORE_METRICS}
        for _ in range(REPLICATES):
            stream = gen(rng)
            assert len(stream) == N_DIGITS
            fp = fingerprint(stream, real_step_mod)
            for metric in CORE_METRICS:
                samples[metric].append(fp[metric])
            completed += 1
        print()
        print("== %s (seed %d) ==" % (name, BASE_SEED + index))
        print("  %-28s %10s %10s %10s %8s %8s"
              % ("metric", "real", "sim_mean", "sim_sd", "pctile", "z"))
        extreme = []
        for metric in CORE_METRICS:
            values = samples[metric]
            mean = sum(values) / len(values)
            sd = statistics.pstdev(values)
            real_value = real_fp[metric]
            pctile = (
                sum(1 for v in values if v <= real_value) / len(values)
            )
            z = (real_value - mean) / sd if sd > 0 else 0.0
            flag = ""
            if metric != "step_l1_vs_real" and (
                pctile <= 0.005 or pctile >= 0.995
            ):
                if metric in BY_CONSTRUCTION[name]:
                    flag = " (by-construction)"
                else:
                    flag = " ***"
                    extreme.append(metric)
            print("  %-28s %10s %10.4f %10.4f %8.3f %8.2f%s"
                  % (metric, fmt(real_value), mean, sd, pctile, z, flag))
        print("  extreme_tail_nonconstruction (%d): %s"
              % (len(extreme), ", ".join(extreme) if extreme else "none"))

    assert completed == planned, "replicate shortfall (truncation)"
    print()
    print("done completed=%d total_offers=%d cap=%d truncated=0 "
          "hits=0 (statistics only, no oracle candidates)"
          % (completed, total_offers, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
