#!/usr/bin/env python3
"""Seat 249, batch 25: retrofit likelihood synthesis, simulation only.

Question: combining the fingerprint evidence read for this seat
(agent-191 ranking, agent-198 decision pack, batch-23 and batch-24
READMEs), what weights do key-first retrofit (K), puzzle-first
structured brainwallet (P), and the operational null (N: no recoverable
fixed extraction as intended -- agent-186 models B-unverified + C)
carry, how sensitive are they, and what must Batch 26 show to flip?

Method, fixed in agent-249.md before any run:
  * Evidence is grouped into 8 correlated blocks with judgement
    log10 likelihood scores per hypothesis. These are NOT measured
    likelihoods; the simulation propagates judgement uncertainty, it
    does not manufacture measurement.
  * Two syntheses, to avoid double counting:
      (a) de novo: weak/flat prior + all 8 blocks, with a correlation
          discount d applied to the summed log10 scores (naive Bayes
          over correlated blocks is overconfident);
      (b) incremental: agent-191/198 baseline weights (expert ~20%
          split K:P = 60:40, null B+C ~80% mapped to N) updated ONLY
          by post-191 evidence in the assigned sources (batch-23 grey
          residual nulls, batch-24 generator closure).
  * Sensitivity: discount x LR-scale x prior grid (27 scenarios),
    leave-one-block-out, and Monte Carlo judgement error (per-block
    sd 0.15 log10 plus a per-hypothesis latent bias sd 0.10, so block
    errors are correlated within a hypothesis).
  * Flip thresholds are printed from the incremental posterior odds.

No candidate is constructed, checked, or printed. Counts/statistics
only. Cap: 27*500 + 3*500 = 15,000 simulated draws <= 20,000.
Deterministic seed 249001. Stdlib only. Not run locally by its author
(workspace law: CI is the judge).
"""
import math
import random
import sys

CAP = 20000
DRAWS = 500
HYPS = ("K", "P", "N")  # key-first, puzzle-first, operational null

# (name, log10 scores K/P/N, judgement sd). Rationale per block is in
# agent-249.md section 2; scores are relative, only differences matter.
BLOCKS = (
    ("E1_wallet_biography", (0.30, -0.30, 0.10), 0.15),
    ("E2_token_mask_structure", (-0.20, 0.35, 0.00), 0.15),
    ("E3_endpoint_impossibilities", (-0.35, -0.35, 0.40), 0.15),
    ("E4_grey_extraction_nulls", (-0.30, -0.40, 0.30), 0.15),
    ("E5_digit_generator_fingerprint", (0.10, 0.00, 0.10), 0.15),
    ("E6_hint_behaviour", (-0.20, -0.20, 0.35), 0.15),
    ("E7_theme_demotions", (-0.05, -0.10, 0.10), 0.15),
    ("E8_prize_theme_consistency", (0.15, 0.15, -0.10), 0.15),
)

PRIORS = {
    "flat": (1.0 / 3.0, 1.0 / 3.0, 1.0 / 3.0),
    "mapped186": (0.12, 0.08, 0.80),
    "generous_fixed": (0.35, 0.25, 0.40),
}
DISCOUNTS = (0.35, 0.50, 0.65)
SCALES = (0.75, 1.00, 1.25)

# Post-191 incremental deltas (log10), assigned sources only:
# batch-23: 9 grey residual cells null, 35239 checked, hits 0.
# batch-24: simple RNG/spreadsheet/constrained generators rejected,
# generator closed provenance-only (near-zero discrimination).
INCREMENTAL = (
    ("batch23_grey_null", (-0.10, -0.12, 0.08), 0.04),
    ("batch24_generator_closed", (0.02, 0.00, 0.02), 0.04),
)


def softmax_log10(logw):
    m = max(logw)
    w = [10.0 ** (x - m) for x in logw]
    s = sum(w)
    return tuple(x / s for x in w)


def point_posterior(prior, blocks, discount, scale=1.0, drop=None):
    totals = [0.0, 0.0, 0.0]
    for name, scores, _sd in blocks:
        if name == drop:
            continue
        for i in range(3):
            totals[i] += scores[i]
    return softmax_log10(
        [math.log10(prior[i]) + discount * scale * totals[i]
         for i in range(3)])


def quantile(sorted_vals, q):
    idx = min(len(sorted_vals) - 1, max(0, int(q * len(sorted_vals))))
    return sorted_vals[idx]


def simulate(rng, prior, blocks, discount, scale, draws):
    """Monte Carlo over judgement error; returns summary dict."""
    samples = [[], [], []]
    n_top = k_over_p = 0
    for _ in range(draws):
        bias = [rng.gauss(0.0, 0.10) for _ in range(3)]
        totals = [0.0, 0.0, 0.0]
        for _name, scores, sd in blocks:
            for i in range(3):
                totals[i] += scores[i] + rng.gauss(0.0, sd) + bias[i] / len(blocks)
        post = softmax_log10(
            [math.log10(prior[i]) + discount * scale * totals[i]
             for i in range(3)])
        assert abs(sum(post) - 1.0) < 1e-9
        for i in range(3):
            samples[i].append(post[i])
        if post[2] >= post[0] and post[2] >= post[1]:
            n_top += 1
        if post[0] > post[1]:
            k_over_p += 1
    out = {"n_top_rate": n_top / draws, "k_over_p_rate": k_over_p / draws}
    for i, h in enumerate(HYPS):
        vals = sorted(samples[i])
        out[h] = (sum(vals) / draws, quantile(vals, 0.10),
                  quantile(vals, 0.50), quantile(vals, 0.90))
    return out


def fmt(tag, post):
    return ("%s K_x1000=%d P_x1000=%d N_x1000=%d"
            % (tag, round(1000 * post[0]), round(1000 * post[1]),
               round(1000 * post[2])))


def main():
    total_draws = 0

    # --- deterministic point estimates (hand-checked in agent-249.md) ---
    central = point_posterior(PRIORS["flat"], BLOCKS, 0.50)
    print(fmt("point_denovo_flat_d050", central))
    assert abs(central[0] - 0.104) < 0.01, central
    assert abs(central[1] - 0.073) < 0.01, central
    assert abs(central[2] - 0.823) < 0.01, central

    incr = point_posterior(PRIORS["mapped186"], INCREMENTAL, 0.50)
    print(fmt("point_incremental_d050", incr))
    assert abs(incr[0] - 0.102) < 0.01, incr
    assert abs(incr[1] - 0.065) < 0.01, incr
    assert abs(incr[2] - 0.834) < 0.01, incr

    # Flip thresholds from incremental posterior odds (LR needed to tie).
    print("flip_lr_tie K_over_N_x10=%d P_over_N_x10=%d P_over_K_x100=%d"
          % (round(10 * incr[2] / incr[0]), round(10 * incr[2] / incr[1]),
             round(100 * incr[0] / incr[1])))

    # --- leave-one-block-out sensitivity (deterministic) ---
    for name, _scores, _sd in BLOCKS:
        post = point_posterior(PRIORS["flat"], BLOCKS, 0.50, drop=name)
        print(fmt("lobo_drop_%s" % name, post))

    # --- Monte Carlo sensitivity grid: de novo ---
    rng = random.Random(249001)
    scenarios = 0
    for prior_name in ("flat", "mapped186", "generous_fixed"):
        for discount in DISCOUNTS:
            for scale in SCALES:
                scenarios += 1
                total_draws += DRAWS
                assert total_draws <= CAP, "pre-registered cap exceeded"
                s = simulate(rng, PRIORS[prior_name], BLOCKS,
                             discount, scale, DRAWS)
                print("sim_denovo prior=%s discount_x100=%d scale_x100=%d "
                      "draws=%d K_mean_x1000=%d K_p10_x1000=%d K_p90_x1000=%d "
                      "P_mean_x1000=%d P_p10_x1000=%d P_p90_x1000=%d "
                      "N_mean_x1000=%d N_p10_x1000=%d N_p90_x1000=%d "
                      "N_top_rate_x1000=%d K_over_P_rate_x1000=%d"
                      % (prior_name, round(100 * discount),
                         round(100 * scale), DRAWS,
                         round(1000 * s["K"][0]), round(1000 * s["K"][1]),
                         round(1000 * s["K"][3]),
                         round(1000 * s["P"][0]), round(1000 * s["P"][1]),
                         round(1000 * s["P"][3]),
                         round(1000 * s["N"][0]), round(1000 * s["N"][1]),
                         round(1000 * s["N"][3]),
                         round(1000 * s["n_top_rate"]),
                         round(1000 * s["k_over_p_rate"])))

    # --- Monte Carlo: incremental update only ---
    for discount in DISCOUNTS:
        scenarios += 1
        total_draws += DRAWS
        assert total_draws <= CAP, "pre-registered cap exceeded"
        s = simulate(rng, PRIORS["mapped186"], INCREMENTAL,
                     discount, 1.0, DRAWS)
        print("sim_incremental discount_x100=%d draws=%d "
              "K_mean_x1000=%d P_mean_x1000=%d N_mean_x1000=%d "
              "N_top_rate_x1000=%d K_over_P_rate_x1000=%d"
              % (round(100 * discount), DRAWS,
                 round(1000 * s["K"][0]), round(1000 * s["P"][0]),
                 round(1000 * s["N"][0]),
                 round(1000 * s["n_top_rate"]),
                 round(1000 * s["k_over_p_rate"])))

    print("candidates_checked=0 hits=0 draws=%d scenarios=%d cap=%d"
          % (total_draws, scenarios, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
