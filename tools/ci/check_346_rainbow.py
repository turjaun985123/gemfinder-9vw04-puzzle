#!/usr/bin/env python3
"""Seat 346: rainbow-table utility arithmetic (CI only, not run locally).

Pure stdlib, counts/arithmetic only. No candidate is constructed,
hashed, or oracle-checked; no lookup/grind is performed. Verifies the
closed-form numbers quoted in experiments/batch-35/agent-346.md:
merge-corrected mt/N multipliers, keyspace bits, grid-as-table
capacity bounds, literal t=3 coverage, storage/online examples, and
single-target dominance / amortisation break-even.
"""
import math

# Merge-corrected single-table coverage (Oechslin, via seat 162):
#   P = 1 - (1 + mt/(2N))^-2   =>   mt/N = 2*((1-P)^-0.5 - 1)
def mt_over_n(p):
    return 2.0 * ((1.0 - p) ** -0.5 - 1.0)

for p, expect in ((0.50, 0.828), (0.90, 4.325), (0.99, 18.0)):
    got = mt_over_n(p)
    assert abs(got - expect) < 0.01, (p, got)
    print(f"P={p:.2f} mt/N={got:.3f} precompute/direct_avg={2*got:.2f}")

# Amortisation break-even: k targets, direct avg k*N/2 vs table mt
# (online t^2/2 per target neglected; including it only raises k).
k99 = 2.0 * mt_over_n(0.99)
print(f"breakeven_targets_P99_gt={k99:.1f}")
assert abs(k99 - 36.0) < 0.1

# Keyspace bits for the spaces priced in the seat file.
spaces = {
    "rule_family_155520": 155520,
    "lower8": 26 ** 8,
    "head6_base58": 58 ** 6,
    "middle20_digits": 10 ** 20,
    "middle20_upper26": 26 ** 20,
    "middle20_alnum36": 36 ** 20,
    "middle20_base58": 58 ** 20,
    "head6_middle20_base58": 58 ** 26,
}
for name, n in spaces.items():
    print(f"{name} bits={math.log2(n):.2f}")

# Grid-as-table capacity: 1050 chars over <=36 symbols (raw upper bound,
# structure ignored, so this flatters the grid-as-table class).
grid_bits = 1050 * math.log2(36)
print(f"grid_raw_bits_upper={grid_bits:.0f}")
for name in ("middle20_digits", "middle20_upper26", "middle20_base58"):
    bits = math.log2(spaces[name])
    chains = int(grid_bits // (2.0 * bits))  # start+endpoint, log2(N) each
    print(f"{name} endpoint_pair_bits={2*bits:.0f} max_chains_in_grid={chains}")

# Literal diagram reading: R1-R3 => t=3 columns; grid pairs => m<=525.
m, t = 525, 3
for name, n in spaces.items():
    x = m * t / n
    p = 1.0 - (1.0 + x / 2.0) ** -2
    print(f"t3_m525 {name} mt/N={x:.3e} P_success={p:.3e}")
assert abs((1.0 - (1.0 + (525 * 3 / 155520) / 2.0) ** -2) - 0.0100) < 0.001

# Storage/online example at P=0.99, t=1000, optimistic 16 B/chain.
t = 1000
for name in ("lower8", "middle20_digits", "middle20_upper26"):
    n = spaces[name]
    chains = mt_over_n(0.99) * n / t
    print(f"P99_t1000 {name} chains={chains:.3e} "
          f"storage_bytes={16*chains:.3e} online_steps~{t*t//2}")

print("candidates_checked=0 hits=0")
print("check_346 OK")
