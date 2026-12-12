"""Seat 216 verifier: placement pricing p=0..16, corrected cost + gates.

Arithmetic only. No extraction, fragment, candidate, scalar or key is
generated, gate-tested, oracle-checked, or printed. Counts only; hard
cap 500 arithmetic checks. CI is the judge; not run locally by author.

Claims under test (experiments/batch-22/agent-216.md):
  * Seat 204 corrected cost: total ~ m + F*M/m + F*R seeds (m <= M/R),
    optimum 2*sqrt(F*M) when R <= sqrt(M/F); no (p-12)/2 surcharge.
  * Seat 205 gates: p=0/1 prefix, p=2..9 ungated, p=10..16 tail gate
    g ~ R*W'; a gate-passing tail fragment searches only the populated
    residue class, measure 2**(log2 B - log2 R), width 1 per interval.
  * Expected capped-baby (m=2**24) giant exponent and plug-in optimum
    exponent for F in {66, 169, 1000} at every placement p=0..16.
"""
import math
import sys
from fractions import Fraction

CAP = 500
LOG2_58 = math.log2(58)
BABY_LOG2 = 24
F_VALUES = (66, 169, 1000)
checks = 0


def placement(p):
    """(R, gate, log2 M_cond, log2 E) for a claimed 36-char extract.

    M_cond = searched measure per gate-passing fragment; E = g*M_cond
    is the expected searched measure per claimed fragment (log2).
    """
    r_classes = 2 ** max(0, p - 12)
    log2_b = 296.0 - (52 - p) * LOG2_58
    scalar_len = min(36, 45 - p)
    log2_ms = 256.0 - scalar_len * LOG2_58
    log2_w = log2_ms - log2_b
    if p <= 1:
        # Prefix gate: one conditional interval of width W (205 table).
        gate = 2.0 ** log2_b
        log2_mcond = log2_w
    elif p <= 9:
        gate = 1.0
        log2_mcond = log2_ms
    else:
        s = 16 - p
        w_prime = Fraction(58 ** s + 2 ** 32 - 1, 2 ** 40)
        assert w_prime < Fraction(39, 1000), "tail width collapses"
        gate = float(r_classes * w_prime)
        # Populated class only: B/R intervals, one scalar each.
        log2_mcond = log2_b - math.log2(r_classes)
    log2_e = math.log2(gate) + log2_mcond
    return r_classes, gate, log2_mcond, log2_e


def main():
    global checks
    # Hard-coded headline rows from agent-216.md:
    # p -> (gate %, log2 M_cond, log2 E, capped giant exp at F=169,
    #       plug-in optimum exp at F=169, single-survivor optimum exp)
    expected = {
        0: (0.255, 53.728, 45.113, 28.514, 27.257, 27.864),
        1: (14.79, 47.870, 45.113, 28.514, 27.257, 24.935),
        2: (100.0, 45.113, 45.113, 28.514, 27.257, 23.556),
        9: (100.0, 45.113, 45.113, 28.514, 27.257, 23.556),
        10: (3.85, 49.965, 45.266, 28.667, 27.334, 25.983),
        11: (0.450, 55.823, 48.030, 31.431, 28.716, 28.912),
        12: (0.392, 61.681, 53.685, 37.086, 31.543, 31.841),
        13: (0.781, 66.539, 59.539, 42.940, 34.470, 34.270),
        16: (6.250, 81.113, 77.113, 60.514, 43.257, 41.557),
    }
    prev_e = None
    for p in range(17):
        r_classes, gate, log2_mcond, log2_e = placement(p)
        assert 0.0 < gate <= 1.0, "gate is a fraction"
        assert r_classes == 2 ** max(0, p - 12), "residue classes"
        # Capped baby is usable: m=2**24 fits the searched rectangle.
        assert BABY_LOG2 <= log2_mcond, "baby cap below rectangle"
        if p >= 10:
            # 205 old cost minus gate-restricted corrected optimum
            # = 0.503 + log2 R (truncation width/2 plus 204 saving).
            scalar_len = 45 - p
            log2_ms = 256.0 - scalar_len * LOG2_58
            old_cost = 1.0 + 0.5 * (log2_ms + math.log2(r_classes))
            new_cost = 1.0 + 0.5 * log2_mcond
            assert abs((old_cost - new_cost)
                       - (0.503 + math.log2(r_classes))) < 0.01, \
                "204 + gate-restriction saving"
            checks += 1
        if prev_e is not None and p >= 11:
            assert log2_e > prev_e, "expected measure rises in tail"
        prev_e = log2_e
        checks += 3
        for f_count in F_VALUES:
            log2_f = math.log2(f_count)
            giant = log2_f + log2_e - BABY_LOG2
            optimum = 1.0 + 0.5 * (log2_f + log2_e)
            # Seeds F*R are negligible beside the giant side.
            assert math.log2(f_count * r_classes) < giant - 10, \
                "seeds negligible"
            # 204 optimum feasibility: R <= sqrt(M_cond / (F*g)).
            assert math.log2(r_classes) <= 0.5 * (
                log2_mcond - math.log2(f_count * gate)) + 1e-9, \
                "optimum feasible, R does not bind"
            # Optimum (memory-unbounded) never worse than capped giant
            # plus baby build, up to the log-sum correction.
            capped_total = math.log2(2.0 ** BABY_LOG2 + 2.0 ** giant)
            assert optimum <= capped_total + 0.01, "optimum bounds cap"
            checks += 3
        if p in expected:
            eg, em, ee, egiant, eopt, esingle = expected[p]
            giant169 = math.log2(169) + log2_e - BABY_LOG2
            opt169 = 1.0 + 0.5 * (math.log2(169) + log2_e)
            assert abs(gate * 100.0 - eg) < 0.01, "table gate %"
            assert abs(log2_mcond - em) < 0.01, "table M_cond"
            assert abs(log2_e - ee) < 0.01, "table E"
            assert abs(giant169 - egiant) < 0.01, "table capped F=169"
            assert abs(opt169 - eopt) < 0.01, "table optimum F=169"
            assert abs(1.0 + 0.5 * log2_mcond - esingle) < 0.01, \
                "table single-survivor optimum"
            checks += 6
    # F scaling: capped giant is linear in F, optimum is sqrt(F).
    assert abs((math.log2(169) - math.log2(66)) - 1.357) < 0.01
    assert abs((math.log2(1000) - math.log2(169)) - 2.565) < 0.01
    checks += 2
    assert checks <= CAP, "arithmetic check cap"
    print("placements=17 f_values=3 arithmetic_checks=%d cap=%d hits=0"
          % (checks, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
