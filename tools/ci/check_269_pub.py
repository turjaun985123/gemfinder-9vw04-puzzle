#!/usr/bin/env python3
"""Seat 269, batch 27: public-surface evidence synthesis design.

Arithmetic only: what LR a public finding would need to flip the
pre-registered thresholds (agent-249 via 259/260: LR>=20 K over N,
LR>=30 P over N), dedupe/cluster discounting, and posterior tables.
No search, no contact, no candidate constructed/checked/printed.
Counts/statistics only. Cap: 2 scenarios x 4000 draws = 8000 <= 20000.
Deterministic seed 269001. Stdlib only. CI only; not run locally.

Two bases are carried because batch-26's README close quotes
K6.4/P5.5/N88.1 (agent-259 pre-batch operative weights) while 259 s4
pre-registered a P-STRAINED fold to 5.6/3.4/91.0, and the README
verdict is P-STRAINED. Coordinator must reconcile; this seat asserts
neither and shows both. Thresholds are not moved either way.
"""
import math
import random

CAP = 20000
DRAWS_PER_SCENARIO = 4000
BASES = {
    "A_readme_operative": (6.4, 5.5, 88.1),   # 259 s3, quoted in b26 README
    "B_259_fold_P_strained": (5.6, 3.4, 91.0),  # 259 s4 conditional, applied
}


def posterior(base, mult):
    w = [b * m for b, m in zip(base, mult)]
    s = sum(w)
    return tuple(100.0 * x / s for x in w)


def pct(sorted_vals, q):
    return sorted_vals[min(len(sorted_vals) - 1, int(q * len(sorted_vals)))]


def cluster_lr(log10_lrs, rho=0.25, cap_log10=None):
    """Effective LR of one evidence cluster (agent-269.md s4).

    Strongest item counts in full; each further item in the SAME
    provenance cluster counts rho of its log10 LR. Exact duplicates
    must be removed before this (rho does not rescue duplicates).
    Optional class cap bounds the total log10 LR.
    """
    if not log10_lrs:
        return 1.0
    ordered = sorted(log10_lrs, reverse=True)
    eff = ordered[0] + rho * sum(ordered[1:])
    if cap_log10 is not None:
        eff = min(eff, cap_log10)
    return 10 ** eff


def main():
    total_draws = 0

    # --- Flip arithmetic on both bases ---
    scenarios = {
        "dup_or_theme_LR1_K": (1, 1, 1),
        "vague_operational_LR2_K": (2, 1, 1),
        "token_fork_LR4_K": (4, 1, 1),
        "token_fork_LR4_P": (1, 4, 1),
        "partial_param_LR10_K": (10, 1, 1),
        "partial_param_LR10_P": (1, 10, 1),
        "FLIP_LR20_K": (20, 1, 1),
        "FLIP_LR30_P": (1, 30, 1),
        "undirected_fixed_L10": (10, 10, 1),
        "undirected_fixed_L20": (20, 20, 1),
        "undirected_fixed_L30": (30, 30, 1),
    }
    expected = {  # (base, scenario) -> (K, P, N) approx, agent-269.md s2
        ("A_readme_operative", "FLIP_LR20_K"): (57.8, 2.5, 39.8),
        ("A_readme_operative", "FLIP_LR30_P"): (2.5, 63.6, 34.0),
        ("B_259_fold_P_strained", "FLIP_LR20_K"): (54.3, 1.7, 44.1),
        ("B_259_fold_P_strained", "FLIP_LR30_P"): (2.8, 51.4, 45.8),
        ("A_readme_operative", "undirected_fixed_L20"): (39.3, 33.7, 27.0),
        ("B_259_fold_P_strained", "undirected_fixed_L20"): (41.3, 25.1, 33.6),
    }
    for bname, base in BASES.items():
        print("base %s K=%.2f P=%.2f N=%.2f tie_LR_K=%.2f tie_LR_P=%.2f "
              "declaration_LR_K=%.2f declaration_LR_P=%.2f"
              % (bname, *base, base[2] / base[0], base[2] / base[1],
                 2.0 * (100.0 - base[0]) / base[0],
                 2.0 * (100.0 - base[1]) / base[1]))
        for sname, mult in scenarios.items():
            p = posterior(base, mult)
            print("  %s K=%.2f P=%.2f N=%.2f" % (sname, *p))
            key = (bname, sname)
            if key in expected:
                for got, want in zip(p, expected[key]):
                    assert abs(got - want) < 0.3, (key, p, want)
        # LR1 (duplicate/theme/closeness/silence) moves nothing, exactly.
        assert posterior(base, (1, 1, 1)) == tuple(
            100.0 * b / sum(base) for b in base)
        # Undirected fixed-mechanism evidence must NOT be booked as a
        # directional flip: at L=20 neither K nor P reaches 50%.
        p = posterior(base, (20, 20, 1))
        assert p[0] < 50.0 and p[1] < 50.0, (bname, p)
        # Capped null batch (249/259/260: dlog10 N <= +0.05, once).
        p = posterior(base, (10 ** -0.025, 10 ** -0.025, 10 ** 0.05))
        print("  null_batch_capped K=%.2f P=%.2f N=%.2f" % p)

    # --- Dedupe arithmetic: naive summing vs cluster rule ---
    # Ten reposts of one vague item, each naively scored LR2.
    naive = 2.0 ** 10
    deduped = cluster_lr([math.log10(2.0)])  # duplicates removed first
    print("ten_reposts naive_LR=%.1f deduped_LR=%.2f" % (naive, deduped))
    assert naive > 1000.0 and abs(deduped - 2.0) < 1e-9
    # Three genuinely distinct but same-cluster items LR 4/2/2.
    cl = cluster_lr([math.log10(4), math.log10(2), math.log10(2)])
    print("same_cluster_4_2_2 effective_LR=%.2f naive_LR=16.00" % cl)
    assert 4.0 < cl < 8.0, cl
    # Independent clusters multiply; class cap binds a single cluster.
    capped = cluster_lr([1.5, 1.5, 1.5], cap_log10=math.log10(30))
    print("capped_cluster_LR=%.2f" % capped)
    assert abs(capped - 30.0) < 1e-9

    # --- Scorer-disagreement propagation around the flip LRs ---
    # Judgement sd 0.15 log10 on the assigned LR (one scorer's error
    # scale, agent-269.md s5); base A. Reports how often a nominal
    # flip is actually top / declaration-grade under that error.
    rng = random.Random(269001)
    base = BASES["A_readme_operative"]
    for name, idx, nominal in (("K_LR20", 0, 20.0), ("P_LR30", 1, 30.0)):
        tops = decl = 0
        shares = []
        for _ in range(DRAWS_PER_SCENARIO):
            total_draws += 1
            lr = 10 ** (math.log10(nominal) + rng.gauss(0.0, 0.15))
            mult = [1.0, 1.0, 1.0]
            mult[idx] = lr
            p = posterior(base, mult)
            shares.append(p[idx])
            tops += p[idx] == max(p)
            decl += p[idx] >= 200.0 / 3.0
        shares.sort()
        print("mc %s median_share=%.2f p10=%.2f p90=%.2f P_top=%.3f "
              "P_declaration=%.3f"
              % (name, pct(shares, 0.5), pct(shares, 0.1),
                 pct(shares, 0.9), tops / DRAWS_PER_SCENARIO,
                 decl / DRAWS_PER_SCENARIO))
        assert tops / DRAWS_PER_SCENARIO > 0.8, name  # CI 48930400844: 0.868, flip top not robust

    assert total_draws <= CAP, total_draws
    print("draws=%d cap=%d candidates_checked=0 hits=0" % (total_draws, CAP))


if __name__ == "__main__":
    main()
