#!/usr/bin/env python3
"""Seat 167: TMTO / distinguished-point cost arithmetic ONLY.

No candidate is constructed, hashed, or oracle-checked. This prints
space sizes, precomputation / memory / online costs, false-alarm
constants, and feasibility boundaries for the mask-frame middle-20
(and head+middle / head-only) spaces. Counts/hits: checked 0, hits 0.
"""
import math

YEAR = 365.25 * 24 * 3600
EC_RATE = 1e8      # optimistic GPU EC mults/s (agent 034 assumption)
HASH_RATE = 1e10   # multi-GPU simple hashes/s (agent 034 assumption)
ENTRY_BYTES = 32   # start index + endpoint, padded


def yrs(evals, rate):
    return evals / rate / YEAR


print("== spaces: bits = k*log2(C) ==")
for C in (10, 26, 36, 52, 58, 62):
    print(f"C={C:2d} middle20={20*math.log2(C):7.2f} "
          f"head+middle26={26*math.log2(C):7.2f} head6={6*math.log2(C):6.2f} "
          f"sqrt(middle20)={10*math.log2(C):6.2f}")

print("\n== middle-20: brute expected N/2, TMTO precomp c*N (EC rate) ==")
for C in (10, 26, 36, 52, 58, 62):
    N = C ** 20
    for label, c in (("p=.50", math.log(2)), ("p=.95", -math.log(0.05))):
        print(f"C={C:2d} {label} c={c:.3f} precomp_years_EC={yrs(c*N, EC_RATE):.3e} "
              f"precomp_years_hash={yrs(c*N, HASH_RATE):.3e}")
    print(f"C={C:2d} brute_expected_years_EC={yrs(N/2, EC_RATE):.3e} "
          f"balanced_M_entries=2^{0.5*math.log2(math.log(2)*N):.2f} "
          f"balanced_storage_PB={math.sqrt(math.log(2)*N)*ENTRY_BYTES/1e15:.3e} "
          f"balanced_online_days_EC={2*math.sqrt(math.log(2)*N)/EC_RATE/86400:.3e}")

print("\n== DP params, middle-20, p=.50 (c=ln2): L=cN/M, d=log2(L) ==")
for C in (26, 36, 62):
    bits = 20 * math.log2(C)
    for logM in (30, 35, 40):
        logL = bits + math.log2(math.log(2)) - logM
        print(f"C={C} M=2^{logM} ({2**logM*ENTRY_BYTES/1e12:.1f} TB) "
              f"L=2^{logL:.2f} d={logL:.2f} online~2.39L=2^{logL+math.log2(2.39):.2f} evals")

print("\n== false alarms: endpoint occupancy mean c, replay chains per match ==")
for p in (0.5, 0.63, 0.95, 0.99):
    c = -math.log(1 - p)
    print(f"p={p} c={c:.3f} E[chains|match]={c/(1-math.exp(-c)):.3f} "
          f"online_factor~{1 + c/(1-math.exp(-c)):.3f} x L")
for k in (5, 10, 20):
    print(f"chain/trail cap {k}L: discard/fail prob e^-{k}={math.exp(-k):.3e}")

print("\n== feasibility boundary: N_max = W/c, W = rate*time ==")
for label, rate, secs in (
    ("EC 1e8/s, 1 day", EC_RATE, 86400),
    ("EC 1e8/s, 1 yr", EC_RATE, YEAR),
    ("EC 1e8/s, 10 yr", EC_RATE, 10 * YEAR),
    ("hash 1e10/s, 1 yr (counterfactual: target hash known)", HASH_RATE, YEAR),
    ("EC 1e12/s, 10 yr (absurd)", 1e12, 10 * YEAR),
):
    W = rate * secs
    print(f"{label}: W=2^{math.log2(W):.2f} Nmax(p=.50)=2^{math.log2(W/math.log(2)):.2f} "
          f"Nmax(p=.95)=2^{math.log2(W/-math.log(0.05)):.2f}")

print("\n== residual unknown chars fitting EC 1yr p=.50 boundary ==")
bound = math.log2(EC_RATE * YEAR / math.log(2))
for C in (10, 26, 36, 52, 58, 62):
    print(f"C={C:2d} max_chars={bound/math.log2(C):.2f} "
          f"(full middle20 excess bits={20*math.log2(C)-bound:.1f})")

print("\nchecked=0 hits=0 (arithmetic only)")
