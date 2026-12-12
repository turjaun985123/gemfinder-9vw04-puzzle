#!/usr/bin/env python3
"""Seat 259, batch 26: construction-direction likelihood synthesis.

Updates agent-249's operative weights (K 10.2 / P 6.5 / N 83.4) with
batch-25 evidence only (README close: K-STRAINED as simulated, CI
48929721987 GREEN, hits 0). Batch-26 design (agent-250 P1-P6) is not
evidence -- its likelihood ratio is 1 by construction; it enters only
as conditional scenarios for seats 251-258, whose results are unknown
to this seat and are not asserted.

Judgement log10 deltas, not measured likelihoods. Correlation discount
d applied as in 249. Counts/statistics only; no candidate constructed,
checked, or printed. Cap: 4 scenarios x 2500 draws = 10,000 <= 20,000.
Deterministic seed 259001. Stdlib only. CI only; not run locally.
"""
import math
import random

CAP = 20000
DRAWS_PER_SCENARIO = 2500
HYPS = ("K", "P", "N")
PRIOR = (10.2, 6.5, 83.4)  # agent-249 operative, percent (sums 100.1)

# Batch-25 delta blocks (K, P, N), raw log10, rationale in agent-259.md s2.
# Sum must be (-0.30, -0.05, +0.15).
BLOCKS = (
    ("B1_embedding_strain_ABC", (-0.15, 0.00, 0.06), 0.08),
    ("B2_token_mask_schematic", (-0.06, -0.08, 0.04), 0.08),
    ("B3_colour_dimensions_posthoc", (-0.04, -0.04, 0.05), 0.08),
    ("B4_tweak_wifcycle_manual", (-0.05, 0.07, 0.00), 0.08),
    ("B5_identifiability_gate_244", (0.00, 0.00, 0.00), 0.10),
)


def posterior(prior, delta, discount):
    w = [p * 10 ** (discount * d) for p, d in zip(prior, delta)]
    s = sum(w)
    return tuple(100.0 * x / s for x in w)


def pct(sorted_vals, q):
    return sorted_vals[min(len(sorted_vals) - 1, int(q * len(sorted_vals)))]


def main():
    total_draws = 0
    delta = tuple(sum(b[1][i] for b in BLOCKS) for i in range(3))
    assert all(abs(a - b) < 1e-9 for a, b in zip(delta, (-0.30, -0.05, 0.15))), delta

    base = posterior(PRIOR, delta, 0.5)
    print("base_d0.50 K=%.2f P=%.2f N=%.2f" % base)
    for got, want in zip(base, (6.4, 5.5, 88.1)):
        assert abs(got - want) < 0.3, (base, want)
    print("odds N:K=%.2f N:P=%.2f K:P=%.2f" % (base[2] / base[0], base[2] / base[1], base[0] / base[1]))

    # Sensitivity: discount, delta scale, named variants (deterministic).
    variants = {
        "d0.35": (delta, 0.35),
        "d0.65": (delta, 0.65),
        "d1.00_nodiscount": (delta, 1.0),
        "delta_half": (tuple(0.5 * d for d in delta), 0.5),
        "delta_double": (tuple(2.0 * d for d in delta), 0.5),
        "instance_only_K": ((-0.10, -0.05, 0.05), 0.5),
        "P_credit_manual": ((-0.30, 0.10, 0.10), 0.5),
    }
    for name, (dl, d) in variants.items():
        p = posterior(PRIOR, dl, d)
        print("variant %s K=%.2f P=%.2f N=%.2f" % (name, *p))
        assert p[2] > 80.0, (name, p)  # N top in every variant

    # Pre-registered flip criteria from 249, meaning updated (not moved):
    # LR20 for K over the rest, LR30 for P over the rest.
    for name, idx, lr in (("K_LR20", 0, 20.0), ("K_LR30", 0, 30.0),
                          ("P_LR10_material", 1, 10.0), ("P_LR30", 1, 30.0)):
        w = list(base)
        w[idx] *= lr
        s = sum(w)
        p = tuple(100.0 * x / s for x in w)
        print("flip %s K=%.2f P=%.2f N=%.2f" % (name, *p))
    # Declaration grade (>=2/3) LR needed from base.
    for name, idx in (("K", 0), ("P", 1)):
        rest = sum(base) - base[idx]
        print("declaration_LR_%s=%.2f tie_LR_vs_N=%.2f"
              % (name, 2.0 * rest / base[idx], base[2] / base[idx]))

    # Conditional batch-26 outcomes (design scenarios, not results):
    # P strained symmetrically to K; capped null batch (+0.05 log10 N max).
    cond = {
        "P_strained_symmetric": posterior(base, (0.0, -0.30, 0.15), 0.5),
        "null_batch_capped": posterior(base, (-0.025, -0.025, 0.05), 1.0),
    }
    for name, p in cond.items():
        print("conditional %s K=%.2f P=%.2f N=%.2f" % (name, *p))

    # Monte Carlo judgement uncertainty per discount scenario.
    rng = random.Random(259001)
    for d in (0.35, 0.5, 0.65, 1.0):
        samples = [[], [], []]
        n_top = k_gt_p = 0
        for _ in range(DRAWS_PER_SCENARIO):
            total_draws += 1
            latent = [rng.gauss(0.0, 0.06) for _ in range(3)]
            dl = [latent[i] + sum(rng.gauss(b[1][i], b[2]) for b in BLOCKS)
                  for i in range(3)]
            p = posterior(PRIOR, dl, d)
            for i in range(3):
                samples[i].append(p[i])
            n_top += p[2] == max(p)
            k_gt_p += p[0] > p[1]
        for s in samples:
            s.sort()
        print("mc d=%.2f med K=%.2f P=%.2f N=%.2f N_p10=%.2f N_p90=%.2f "
              "P_N_top=%.3f P_K_gt_P=%.3f"
              % (d, pct(samples[0], 0.5), pct(samples[1], 0.5),
                 pct(samples[2], 0.5), pct(samples[2], 0.1),
                 pct(samples[2], 0.9), n_top / DRAWS_PER_SCENARIO,
                 k_gt_p / DRAWS_PER_SCENARIO))

    assert total_draws <= CAP, total_draws
    print("draws=%d cap=%d candidates_checked=0 hits=0" % (total_draws, CAP))


if __name__ == "__main__":
    main()
