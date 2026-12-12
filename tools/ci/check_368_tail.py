"""Seat 368 verifier: tail gates p=10..16 final pricing (L=36).

Arithmetic only, pure stdlib. No fragment, candidate, scalar or key is
generated, gate-tested, oracle-checked, or printed. Counts only; hard
cap 500 arithmetic checks. CI is the judge; not run locally by author.

Claims under test (experiments/batch-37/agent-368.md), combining
seat 205 (gate g ~ R*W', W'=(58^s+2^32-1)/2^40, s=16-p),
seat 216 (width-1 rectangle log2 M_cond = log2 B - log2 R, capped
baby m=2^24), seat 313 (budget from actual survivors S, class-
returning gate, baby built only if S>=1):
  * survivor expectation E[S]=F*g and P(S>=1)=1-(1-g)^F for
    F in {66, 169} (family scale; F=1000 scaling column in note);
  * capped giant per passer = log2 M_cond - 24, expected capped
    giant = log2 F + log2(g*M_cond) - 24;
  * p>=12 dead at family scale: expected capped giant at F=66
    already exceeds the 8-placement interior grand total 2^31.514
    (F=169, seat 216/210) and rises ~5.86 bits per step.
"""
import math
import sys
from fractions import Fraction

CAP = 500
LOG2_58 = math.log2(58)
BABY_LOG2 = 24
RUN_A_GIANT = 31.514  # 8 interior placements, F=169 capped (216)
checks = 0

# p -> (gate %, log2 M_cond, log2 E, per-passer giant,
#       E[S] F=66, E[S] F=169, P(S>=1)% F=66, P(S>=1)% F=169,
#       expected capped giant F=66, expected capped giant F=169)
EXPECTED = {
    10: (3.853, 49.965, 45.266, 25.965, 2.54, 6.51, 92.5, 99.9,
         27.310, 28.667),
    11: (0.450, 55.823, 48.030, 31.823, 0.30, 0.76, 25.8, 53.4,
         30.074, 31.431),
    12: (0.392, 61.681, 53.685, 37.681, 0.26, 0.66, 22.8, 48.5,
         35.729, 37.086),
    13: (0.781, 66.539, 59.539, 42.539, 0.52, 1.32, 40.4, 73.4,
         41.583, 42.940),
    14: (1.563, 71.397, 65.397, 47.397, 1.03, 2.64, 64.6, 93.0,
         47.441, 48.798),
    15: (3.125, 76.255, 71.255, 52.255, 2.06, 5.28, 87.7, 99.5,
         53.299, 54.656),
    16: (6.250, 81.113, 77.113, 57.113, 4.13, 10.56, 98.6, 100.0,
         59.157, 60.514),
}


def main():
    global checks
    prev_e = None
    for p in range(10, 17):
        s = 16 - p
        r_classes = 2 ** max(0, p - 12)
        w_prime = Fraction(58 ** s + 2 ** 32 - 1, 2 ** 40)
        # Width-1 / at-most-one-class shape (205/313): R*W' < 1.
        assert w_prime < 1 and r_classes * w_prime < 1, "one class"
        gate = float(r_classes * w_prime)
        log2_b = 296.0 - (52 - p) * LOG2_58
        log2_mcond = log2_b - math.log2(r_classes)
        log2_e = math.log2(gate) + log2_mcond
        per_passer = log2_mcond - BABY_LOG2
        checks += 1
        if prev_e is not None:
            # Checksum floor: expected measure climbs every step right.
            assert log2_e > prev_e, "E rises in tail"
            checks += 1
        prev_e = log2_e
        exp = EXPECTED[p]
        assert abs(gate * 100.0 - exp[0]) < 0.01, "gate %"
        assert abs(log2_mcond - exp[1]) < 0.01, "M_cond"
        assert abs(log2_e - exp[2]) < 0.01, "E"
        assert abs(per_passer - exp[3]) < 0.01, "per-passer giant"
        checks += 4
        for i, f_count in enumerate((66, 169)):
            mean_s = f_count * gate
            p_any = 1.0 - (1.0 - gate) ** f_count
            giant = math.log2(f_count) + log2_e - BABY_LOG2
            assert abs(mean_s - exp[4 + i]) < 0.02, "E[S]"
            assert abs(p_any * 100.0 - exp[6 + i]) < 0.2, "P(S>=1)"
            assert abs(giant - exp[8 + i]) < 0.01, "expected giant"
            # Giant is linear in S: expectation form equals
            # log2(E[S]) + per-passer giant exactly.
            assert abs(giant - (math.log2(mean_s) + per_passer)) < 1e-9
            checks += 4
        if p >= 12:
            # Dead at family scale: even F=66 expectation, and a
            # single passer, each exceed the whole Run A giant.
            giant66 = math.log2(66) + log2_e - BABY_LOG2
            assert giant66 > RUN_A_GIANT + 4.0, "p>=12 expected dead"
            assert per_passer > RUN_A_GIANT + 6.0, "p>=12 passer dead"
            checks += 2
        if p == 10:
            # Interior-priced in expectation (216): within 0.16 bit
            # of the ungated per-placement giant at F=169 (28.514).
            giant169 = math.log2(169) + log2_e - BABY_LOG2
            assert abs(giant169 - 28.514) < 0.16, "p=10 interior-like"
            checks += 1
        if p == 11:
            # Last session-range tail placement: one passer costs
            # about the whole Run A giant, no more.
            assert abs(per_passer - RUN_A_GIANT) < 0.32, "p=11 borderline"
            checks += 1
    assert checks <= CAP, "arithmetic check cap"
    print("placements=7 f_values=2 arithmetic_checks=%d cap=%d hits=0"
          % (checks, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
