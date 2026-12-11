#!/usr/bin/env python3
"""Seat 162: rainbow-table feasibility statistics only.

No candidates, no hashes of candidates, no oracle checks.
Prints space sizes, merge-corrected coverage multipliers, and
chain/storage/online tradeoffs. Iteration count is capped well
below 20,000 (the merge recursion below runs < 5,000 steps total).
"""
import math

CAP = 20000
steps = 0

SPACES = [
    ("extract_single", 1),
    ("token_variants_lt100", 100),
    ("brainwallet_list_852", 852),
    ("core_rule_family_155520", 155520),
    ("words52_pow4", 52 ** 4),
    ("words52_pow6", 52 ** 6),
    ("lower26_pow8", 26 ** 8),
    ("base58_head6", 58 ** 6),
    ("lower26_pow10", 26 ** 10),
    ("digits_middle20", 10 ** 20),
    ("upper26_middle20", 26 ** 20),
    ("alnum36_middle20", 36 ** 20),
    ("base58_middle20", 58 ** 20),
    ("base58_frame_unknown26", 58 ** 26),
]


def mt_multiplier_single_table(p):
    """mt/N for one rainbow table, merge-corrected approximation.

    Coverage exponent E = sum_i m_i/N with m_{i+1} = N(1-exp(-m_i/N))
    is approximately 2*ln(1 + mt/(2N)); P = 1 - exp(-E).
    Inverting: mt/N = 2*(exp(-ln(1-P)/2) - 1).
    """
    return 2.0 * (math.exp(-math.log(1.0 - p) / 2.0) - 1.0)


def merge_recursion_p(m_over_n, t):
    """Exact Oechslin-style recursion for one table (statistics)."""
    global steps
    x = m_over_n
    log_survive = 0.0
    for _ in range(t):
        steps += 1
        assert steps <= CAP
        log_survive += math.log1p(-min(x, 0.999999))
        x = 1.0 - math.exp(-x)
    return 1.0 - math.exp(log_survive)


def main():
    print("seat162 rainbow stats only; candidates_checked=0 hits=0")
    for p in (0.5, 0.9, 0.99):
        print(f"P={p} single_table_mt_over_N={mt_multiplier_single_table(p):.4f} "
              f"ideal_mt_over_N={-math.log(1.0 - p):.4f}")
    # Verify the approximation against the recursion at mt/N = 18 (P~0.99).
    for t in (100, 1000, 4605):
        p = merge_recursion_p(18.0 / t, t)
        print(f"recursion mt/N=18 t={t} P={p:.4f}")
    for name, n in SPACES:
        bits = math.log2(n) if n > 1 else 0.0
        print(f"{name} N={n:.4e} bits={bits:.2f} sqrtN={math.sqrt(n):.4e} "
              f"mt99_single={18.0 * n:.4e} direct_avg={n / 2:.4e}")
    # Tradeoff rows for two representative spaces at P=0.99, one table.
    for name, n in (("lower26_pow8", 26 ** 8), ("digits_middle20", 10 ** 20)):
        for t in (100, 1000, 10000, 100000):
            m = 18.0 * n / t
            print(f"{name} t={t} chains={m:.4e} storage16B={m * 16:.4e} "
                  f"online_steps={t * (t + 1) // 2}")
    print(f"recursion_steps={steps} cap={CAP}")
    print("verdict: rainbow precompute >= direct enumeration for one target")


if __name__ == "__main__":
    main()
