"""Seat 190 red-team verifier: fragmentation-tax correction.

Synthetic / arithmetic only. No real extraction, fragment, candidate,
scalar or key is generated, checked against the target, or printed.
Counts only; hard cap 20,000 synthetic checks. CI is the judge; this
script was not run locally by its author.

Claim under test (experiments/batch-19/agent-190.md): a known WIF
fragment of length L at scalar-zone placement p is a union of B
intervals of width W, measure M = B*W, whose starts form an exact
arithmetic progression within each of R = 2**max(0, p-12) residue
classes. Splitting both the interval index and the in-interval offset
(meet-in-the-middle) costs ~2*sqrt(M*R) group ops, not ~B as priced
by agents 050/067/096/173 section 1b.
"""
import math
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402  (EC machinery for the synthetic MITM only)

CAP = 20000
LOG2_58 = math.log2(58)
C0 = 0x80 * 2**296 + 2**32          # X = C0 + k*2**40 + chk
checks = 0


def ceil_frac(x):
    return -((-x.numerator) // x.denominator)


def corrected_cost_exp(length, p):
    """log2 of ~2*sqrt(M*R) for a scalar-zone fragment."""
    log2_m = 256.0 - length * LOG2_58
    log2_r = max(0, p - 12)
    return 1.0 + 0.5 * (log2_m + log2_r)


def arithmetic_table():
    global checks
    # (L, p, programme's claimed cost exponent, source seat)
    cases = [
        (36, 8, 38.249),    # centred 36, agents 067/096/173
        (36, 9, 44.107),    # latest scalar-zone 36, agent 067
        (40, 5, 20.675),    # latest scalar-zone 40, agent 067
        (20, 16, 85.113),   # centred 20, agent 067
        (20, 25, 137.835),  # latest scalar-zone 20, agent 067
        (5, 31, 173.0),     # single token at p=31, agent 050
    ]
    for length, p, claimed in cases:
        checks += 1
        got = corrected_cost_exp(length, p)
        assert got < claimed - 5.0, "correction must beat claimed bound"
    # Headline numbers quoted in agent-190.md.
    assert abs(corrected_cost_exp(36, 8) - 23.556) < 0.01, "36@p8 cost"
    assert abs(corrected_cost_exp(36, 9) - 23.556) < 0.01, "36@p9 cost"
    assert abs(corrected_cost_exp(20, 25) - 76.920) < 0.01, "20@p25 cost"
    checks += 3
    # Union over F=210 clean 36-char extracts at one placement, baby
    # table capped at 2**24: giant steps F*M/2**24.
    log2_m36 = 256.0 - 36 * LOG2_58
    giant_exp = math.log2(210) + log2_m36 - 24.0
    assert giant_exp < 29.0, "union giant-step exponent"
    checks += 1
    print("arithmetic_cases=%d union_giant_exp=%.3f" % (len(cases),
                                                       giant_exp))


def interval_geometry(p, length, k_syn, chk_syn):
    """Exact superset intervals for a synthetic fragment.

    Returns (r, i0, starts_and_counts_fn, step_D, residue_classes).
    The fragment value r is derived from the synthetic scalar only
    and is never printed.
    """
    s = 52 - p - length
    assert s >= 7, "scalar-zone placement only (end <= 44)"
    x = C0 + k_syn * 2**40 + chk_syn
    r = (x // 58**s) % 58**length
    i0 = x // 58**(length + s)
    alpha = Fraction(r * 58**s - C0 - 2**32 + 1, 2**40)
    step = Fraction(58**(length + s), 2**40)
    width = Fraction(58**s + 2**32 - 1, 2**40)

    def start_count(i):
        lo = ceil_frac(alpha + i * step)
        hi = ceil_frac(alpha + i * step + width) - 1
        return lo, hi - lo + 1

    return r, i0, start_count, step


def geometry_checks():
    global checks
    k_syn = 0x1234567890ABCDEF1234567890ABCDEF1234567890ABCDEF1234567890ABCD
    chk_syn = 0xDEADBEEF

    # p=8, L=36: step D is an exact integer (p <= 12), so interval
    # starts are one exact AP and every interval has the same count.
    _, i0, sc, step = interval_geometry(8, 36, k_syn, chk_syn)
    assert step.denominator == 1, "p<=12 step must be integral"
    base_lo, base_count = sc(i0)
    assert base_lo <= k_syn < base_lo + base_count, "synthetic k in set"
    checks += 2
    for t in (1, 2, 3):
        lo, count = sc(i0 + t)
        assert lo - base_lo == t * int(step), "starts form exact AP"
        assert count == base_count, "interval count constant"
        checks += 2

    # p=16, L=20: step denominator R=16; within a residue class the
    # starts are an exact AP with step R*D and counts are constant.
    _, i0, sc, step = interval_geometry(16, 20, k_syn, chk_syn)
    assert step.denominator == 16, "p=16 residue classes R=16"
    base_lo, base_count = sc(i0)
    assert base_lo <= k_syn < base_lo + base_count, "synthetic k in set"
    checks += 2
    for t in (1, 2, 3):
        lo, count = sc(i0 + 16 * t)
        assert lo - base_lo == t * int(16 * step), "class starts exact AP"
        assert count == base_count, "class interval count constant"
        checks += 2

    # p=25, L=20: denominator R=2**(25-12)=8192, formula only.
    _, _, _, step = interval_geometry(25, 20, k_syn, chk_syn)
    assert step.denominator == 8192, "p=25 residue classes R=8192"
    checks += 1
    print("geometry_ok=1")


def synthetic_mitm():
    """Recover a synthetic scalar from a synthetic interval union by
    splitting BOTH the interval index and the in-interval offset --
    the split agents 050/067 omitted. Integer algebra plus one EC
    point-equality confirmation via the harness; no target contact.
    """
    global checks
    a0, step_d, b_count, w_count = 12345, 1000, 64, 49
    i_true, j_true = 37, 20
    k_true = a0 + i_true * step_d + j_true
    u = int(math.isqrt(b_count))          # 8: i = i0 + u*i1
    v = int(math.isqrt(w_count))          # 7: j = j0 + v*j1
    side_a = {}
    for i0 in range(u):
        for j0 in range(v):
            side_a[a0 + i0 * step_d + j0] = (i0, j0)
            checks += 1
    found = None
    for i1 in range((b_count + u - 1) // u):
        for j1 in range((w_count + v - 1) // v):
            rest = k_true - (u * i1 * step_d + v * j1)
            checks += 1
            if rest in side_a:
                i0, j0 = side_a[rest]
                found = a0 + (i0 + u * i1) * step_d + (j0 + v * j1)
    assert found == k_true, "MITM must recover the synthetic scalar"
    assert harness.pubkey_fast(found) == harness.pubkey_fast(k_true), \
        "EC confirmation of synthetic recovery"
    checks += 2
    print("synthetic_mitm_ok=1 side_a=%d" % len(side_a))


def main():
    arithmetic_table()
    geometry_checks()
    synthetic_mitm()
    assert checks <= CAP, "synthetic check cap"
    print("total synthetic_checks=%d cap=%d hits=0" % (checks, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
