#!/usr/bin/env python3
"""Seat 358: direction-sensitivity arithmetic (CI only, not run locally).

Pure stdlib, arithmetic only. No candidate is constructed, hashed, or
oracle-checked. Verifies the closed-form LR thresholds quoted in
experiments/batch-36/agent-358.md from the operative judgement weights
K 6.4 / P 5.5 / N 88.1 (seat 259) and the flagged alternative base
K 5.6 / P 3.4 / N 91.0 (seat 259 P-STRAINED row, via seats 269/340).

Update model throughout: an observable with multiplier m for one
hypothesis multiplies that weight by m, leaves the other two weights'
relative odds unchanged, then renormalises. Pairwise LRs with other
denominators (e.g. LR_KP) are NOT interchangeable with m vs N; the
script keeps them in separate functions.
"""
import math

BASE = {"K": 6.4, "P": 5.5, "N": 88.1}      # operative (259, via 300/340/350)
BASE_B = {"K": 5.6, "P": 3.4, "N": 91.0}    # flagged alternative (269/340)


def posterior(w, fav, m):
    """Multiply favoured weight by m, renormalise to percent."""
    x = dict(w)
    x[fav] *= m
    t = sum(x.values())
    return {k: 100.0 * v / t for k, v in x.items()}


def thresholds(w):
    k, p, n = w["K"], w["P"], w["N"]
    return {
        "order_P_over_K": k / p,          # LR_P/K to flip K/P order
        "tie_K_N": n / k,                 # m_K to tie N
        "tie_P_N": n / p,                 # m_P to tie N
        "majority_K": (p + n) / k,        # m_K for K > 50%
        "majority_P": (k + n) / p,        # m_P for P > 50%
        "decl_K": 2.0 * (p + n) / k,      # m_K for K >= 2/3
        "decl_P": 2.0 * (k + n) / p,      # m_P for P >= 2/3
        "ninety_K": 9.0 * (p + n) / k,    # m_K for K >= 90%
        "ninety_P": 9.0 * (k + n) / p,    # m_P for P >= 90%
        "N_below50_via_K": (n - p) / k,   # m_K for N share < 50%
        "N_below50_via_P": (n - k) / p,   # m_P for N share < 50%
        "both_boost_tie_N": n / (k + p),  # common m on K and P to tie N
        "N_to_90": 9.0 * (k + p) / n,     # m_N for N >= 90%
        "N_to_95": 19.0 * (k + p) / n,    # m_N for N >= 95%
        "N_to_99": 99.0 * (k + p) / n,    # m_N for N >= 99%
    }


for name, w in (("base", BASE), ("baseB", BASE_B)):
    th = thresholds(w)
    for key, val in th.items():
        print(f"{name} {key}={val:.3f} log10={math.log10(val):.3f}")

th = thresholds(BASE)
# Quoted-weight arithmetic vs programme's rounded quotes (1.18/13.7/16.1
# from unrounded weights, seat 259): agree to rounding, order bar used
# in the seat file is the conservative quoted 1.18.
assert abs(th["order_P_over_K"] - 1.164) < 0.01
assert abs(th["tie_K_N"] - 13.77) < 0.05
assert abs(th["tie_P_N"] - 16.02) < 0.05
assert abs(th["majority_K"] - 14.63) < 0.05
assert abs(th["majority_P"] - 17.18) < 0.05
assert abs(th["decl_K"] - 29.25) < 0.1     # seat 259: ~29
assert abs(th["decl_P"] - 34.36) < 0.1     # seat 259: ~35
assert abs(th["both_boost_tie_N"] - 7.40) < 0.05
assert abs(th["N_to_95"] - 2.57) < 0.05
# Ordering of bars: N<50% < tie < majority < pre-registered flip (20/30)
# is FALSE for the flip bar vs majority -- flip bar sits above majority.
assert th["N_below50_via_K"] < th["tie_K_N"] < th["majority_K"] < 20.0
assert th["N_below50_via_P"] < th["tie_P_N"] < th["majority_P"] < 30.0
assert 20.0 < th["decl_K"] and 30.0 < th["decl_P"]

thb = thresholds(BASE_B)
assert abs(thb["order_P_over_K"] - 1.647) < 0.01
assert abs(thb["tie_K_N"] - 16.25) < 0.05
assert abs(thb["tie_P_N"] - 26.76) < 0.05
assert abs(thb["decl_P"] - 56.8) < 0.2
# Pre-registered flip bars still clear plurality on base B, barely P.
assert posterior(BASE_B, "K", 20.0)["K"] > posterior(BASE_B, "K", 20.0)["N"]
assert posterior(BASE_B, "P", 30.0)["P"] > posterior(BASE_B, "P", 30.0)["N"]

# Reference posteriors quoted in the seat file (favoured share, N share).
refs = [
    ("K", 2.0, 12.0), ("K", 3.0, 17.0), ("K", 5.0, 25.5),
    ("K", 10.0, 40.6), ("K", 15.0, 50.6), ("K", 20.0, 57.8),
    ("P", 2.0, 10.4), ("P", 3.0, 14.9), ("P", 5.0, 22.5),
    ("P", 10.0, 36.8), ("P", 15.0, 46.6), ("P", 30.0, 63.6),
    ("N", 3.0, 95.7), ("N", 5.0, 97.4),
]
for fav, m, expect in refs:
    post = posterior(BASE, fav, m)
    print(f"m_{fav}={m:g} -> K {post['K']:.1f} P {post['P']:.1f} "
          f"N {post['N']:.1f}")
    assert abs(post[fav] - expect) < 0.15, (fav, m, post)
# LR 15 for K: majority/plurality over N but below the flip bar of 20.
assert posterior(BASE, "K", 15.0)["K"] > 50.0
# LR 15 for P: N still plurality (but below 50% share).
post = posterior(BASE, "P", 15.0)
assert post["N"] > post["P"] and post["N"] < 50.0

# Capped null update: dlog10 N = +0.05 (seats 260/303), at most once.
m_cap = 10.0 ** 0.05
post = posterior(BASE, "N", m_cap)
print(f"capped_null m_N={m_cap:.3f} -> K {post['K']:.1f} "
      f"P {post['P']:.1f} N {post['N']:.1f}")
assert abs(post["N"] - 89.3) < 0.15

# Author-ask deflection delta (-0.10, -0.10, +0.15) log10 (249 via 260):
# K/P order unchanged, N strengthened. Applied once, then park.
x = {"K": 6.4 * 10.0 ** -0.10, "P": 5.5 * 10.0 ** -0.10,
     "N": 88.1 * 10.0 ** 0.15}
t = sum(x.values())
post = {k2: 100.0 * v / t for k2, v in x.items()}
print(f"deflection -> K {post['K']:.1f} P {post['P']:.1f} "
      f"N {post['N']:.1f}")
assert post["K"] > post["P"] and abs(post["N"] - 93.0) < 0.2

# MITM-null submodel arithmetic: if the searched tier held fraction x of
# K+P mass (x NOT measured; conditional only), a clean null multiplies
# N vs (K+P) by 1/(1-x). Reaching even m_N=2 needs x=0.5.
for xfrac in (0.10, 0.25, 0.50, 0.90):
    print(f"mitm_null x={xfrac:.2f} m_N_vs_KP={1.0 / (1.0 - xfrac):.3f}")
assert abs(1.0 / (1.0 - 0.5) - 2.0) < 1e-9
# Direction-symmetric null: differential K-vs-P multiplier is 1 by
# construction, below the 1.18 order bar; it cannot flip K/P order.

# Combination arithmetic: independent LRs multiply, correlated do not.
print(f"three_independent_LR3={3.0 ** 3:.0f} "
      f"perfectly_correlated={3.0:.0f}")
assert 3.0 ** 3 > 20.0 and 3.0 < th["tie_K_N"]

print("check_358_dir: all assertions passed (counts/arithmetic only, "
      "candidates checked 0, hits 0)")
