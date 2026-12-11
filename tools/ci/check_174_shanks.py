#!/usr/bin/env python3
"""Seat 174 arithmetic only. No EC ops, no candidates, no oracle checks.

Model: kangaroo expected ops = c*sqrt(W), c in [1.15, 2.0] (agent-046);
rates r in {1e9, 3e9} point-adds/s/GPU (agent-046: ~1 Gsteps/s RTX 3080 Ti
class, ~3.3 GKeys/s RTX 5070 reported; 3e9 used as conservative round rate).
DP count = ops / 2**d. BSGS table = sqrt(W) entries.
"""
import math

WIDTHS = [80, 90, 100, 110]
C_LO, C_HI = 1.15, 2.0
RATES = [1e9, 3e9]
DP_BITS = {80: 20, 90: 24, 100: 28, 110: 32}
PRIZE_BTC = 0.0202076

for w in WIDTHS:
    sq = 2.0 ** (w / 2)
    ops_lo, ops_hi = C_LO * sq, C_HI * sq
    print(f"W=2^{w} sqrt=2^{w//2}={sq:.4e} ops=[{ops_lo:.4e},{ops_hi:.4e}] "
          f"log2ops=[{math.log2(ops_lo):.2f},{math.log2(ops_hi):.2f}] "
          f"constraint_bits_needed={256-w}")
    for r in RATES:
        t_lo, t_hi = ops_lo / r, ops_hi / r  # seconds, 1 GPU
        print(f"  r={r:.0e}/s 1GPU: {t_lo:.4e}-{t_hi:.4e} s = "
              f"{t_lo/3600:.3g}-{t_hi/3600:.3g} h = {t_lo/86400:.3g}-{t_hi/86400:.3g} d; "
              f"GPU-hours {t_lo/3600:.4g}-{t_hi/3600:.4g}")
    d = DP_BITS[w]
    dp_lo, dp_hi = ops_lo / 2**d, ops_hi / 2**d
    print(f"  DP d={d}: count {dp_lo:.3e}-{dp_hi:.3e}, "
          f"16B {dp_lo*16/2**20:.3g}-{dp_hi*16/2**20:.3g} MiB, "
          f"32B {dp_lo*32/2**20:.3g}-{dp_hi*32/2**20:.3g} MiB, "
          f"DP/s@3e9={3e9/2**d:.3g}, overshoot_ratio={2**d/ops_lo:.2e}")
    print(f"  BSGS table {sq:.3e} entries: 16B={sq*16/2**40:.4g} TiB "
          f"({sq*16/2**50:.4g} PiB), 32B={sq*32/2**40:.4g} TiB ({sq*32/2**50:.4g} PiB); "
          f"BSGS ops avg1.5sqrt={1.5*sq:.3e} worst2sqrt={2*sq:.3e}")
    for cap_bits in (32, 36):
        print(f"    BSGS cap table 2^{cap_bits}: giant steps 2^{w-cap_bits}")

print("\nFleet calendar @3e9/GPU (expected, c range), days:")
for w in WIDTHS:
    sq = 2.0 ** (w / 2)
    row = []
    for n in (1, 10, 100, 1000):
        row.append(f"N={n}: {C_LO*sq/3e9/n/86400:.3g}-{C_HI*sq/3e9/n/86400:.3g}d")
    print(f"  2^{w}: " + "  ".join(row))

print("\nPrize value scenarios (illustrative BTC prices, not a quote):")
for p in (60_000, 100_000, 150_000):
    print(f"  BTC=${p}: prize=${PRIZE_BTC*p:.0f}")

print("\nRental cost @3e9, $0.50/GPU-h (assumption), and breakeven interval-"
      "correct probability at prize=$2000:")
for w in WIDTHS:
    sq = 2.0 ** (w / 2)
    gh_lo, gh_hi = C_LO*sq/3e9/3600, C_HI*sq/3e9/3600
    print(f"  2^{w}: GPU-h {gh_lo:.4g}-{gh_hi:.4g}, cost ${0.5*gh_lo:.3g}-${0.5*gh_hi:.3g}, "
          f"p_be {0.5*gh_lo/2000*100:.3g}%-{0.5*gh_hi/2000*100:.3g}% ; "
          f"@1e9 cost x3 ${1.5*gh_lo:.3g}-${1.5*gh_hi:.3g}")
    print(f"       own-GPU electricity 300W $0.15/kWh @3e9: "
          f"{0.3*gh_lo:.4g}-{0.3*gh_hi:.4g} kWh = ${0.045*gh_lo:.3g}-${0.045*gh_hi:.3g}")

print("\nBoundary width bits: Wbits_max = 2*log2(r*3600*B/(q*c*f))")
for label, r, budget, q, f in [
    ("full prize $2000, $0.50/h, 3e9, mean f=1", 3e9, 2000, 0.5, 1.0),
    ("full prize $2000, $0.50/h, 3e9, f=2.303 (~90% exp-heuristic)", 3e9, 2000, 0.5, 2.303),
    ("10% prize $200, $0.50/h, 3e9, f=1", 3e9, 200, 0.5, 1.0),
    ("10% prize $200, $0.50/h, 3e9, f=2.303", 3e9, 200, 0.5, 2.303),
    ("1% prize $20, $0.50/h, 3e9, f=1", 3e9, 20, 0.5, 1.0),
    ("full prize, $1.00/h, 1e9, f=1", 1e9, 2000, 1.0, 1.0),
]:
    bits = [2*math.log2(r*3600*budget/(q*c*f)) for c in (C_LO, C_HI)]
    print(f"  {label}: 2^{bits[1]:.2f} (c=2) .. 2^{bits[0]:.2f} (c=1.15)")

print("\nCalendar boundary, 1 GPU @3e9, mean:")
for days in (1, 7, 30, 365):
    bits = [2*math.log2(3e9*days*86400/c) for c in (C_LO, C_HI)]
    print(f"  {days}d: 2^{bits[1]:.2f} .. 2^{bits[0]:.2f}  (subtract "
          f"{2*math.log2(3):.2f} bits @1e9; subtract {2*math.log2(2.303):.2f} for f=2.303)")

print(f"\nsqrt(6) endomorphism sensitivity: boundary +{2*math.log2(math.sqrt(6)):.2f} bits, "
      f"time /{math.sqrt(6):.3f} (not counted in base case)")
print(f"DP false-match, 64-bit truncation, 1.7e7 DPs: pairs/2^65 = "
      f"{(1.7e7**2/2)/2**65:.2e}")
