"""Seat 204 giant-step engine + residue-class factor verifier.

Synthetic / reduced only. No real extraction, fragment, candidate,
scalar or key is generated, checked against the target, or printed.
Counts only; hard cap 20,000 synthetic checks. CI is the judge; this
script was not run locally by its author.

Claims under test (experiments/batch-21/agent-204.md):
  1. For a scalar-zone WIF fragment at placement p, the interval step
     D = 58**(52-p)/2**40 has denominator R = 2**max(0, p-12) exactly,
     interval counts are constant within each residue class mod R and
     vary by at most 1 across classes (agent 190 geometry).
  2. R is not a multiplicative group-op factor: with a shared baby
     table of m = u*v entries (u <= intervals per class, v <= width),
     total giant steps over all R classes are ~M/m, so the optimum is
     ~2*sqrt(M), not agent 190's per-class-balanced ~2*sqrt(M*R).
     Demonstrated on a reduced rectangle union with an incremental
     giant-step engine (one group add per baby/giant entry, x-only
     lookup, both-sign reconstruction) recovering a planted synthetic
     scalar. The planted value is never printed.
"""
import math
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402  (EC machinery for the synthetic engine only)

CAP = 20000
LOG2_58 = math.log2(58)
C0 = 0x80 * 2**296 + 2**32          # X = C0 + k*2**40 + chk
checks = 0


def ceil_frac(x):
    return -((-x.numerator) // x.denominator)


def arithmetic_table():
    """Corrected optimum 1+log2(M)/2 vs agent 190's 1+log2(M*R)/2."""
    global checks
    # (L, p, optimum exponent, agent-190 exponent)
    cases = [
        (36, 8, 23.556, 23.556),    # R=1: unchanged headline
        (29, 16, 44.059, 46.059),   # latest scalar-zone 29
        (20, 16, 70.420, 72.420),   # centred 20
        (20, 25, 70.420, 76.920),   # latest scalar-zone 20
        (5, 31, 114.355, 123.855),  # single token at p=31
    ]
    for length, p, opt_exp, old_exp in cases:
        log2_m = 256.0 - length * LOG2_58
        log2_r = max(0, p - 12)
        got_opt = 1.0 + 0.5 * log2_m
        got_old = 1.0 + 0.5 * (log2_m + log2_r)
        assert abs(got_opt - opt_exp) < 0.01, "optimum exponent"
        assert abs(got_old - old_exp) < 0.01, "agent-190 exponent"
        # Optimum baby sqrt(M) must fit the per-class cap M/R, i.e.
        # R <= sqrt(M); then giant total M/sqrt(M) = sqrt(M).
        assert log2_r <= 0.5 * log2_m, "R must not bind the optimum"
        checks += 3
    # Same non-binding condition at the latest scalar-zone placement
    # p = 45-L for every fragment length.
    for length in range(1, 44):  # L<=43 so M=2^(256-L*log2 58) > 1
        p_latest = 45 - length
        log2_m = 256.0 - length * LOG2_58
        assert max(0, p_latest - 12) <= 0.5 * log2_m, "latest placement"
        checks += 1
    print("arithmetic_cases=%d" % len(cases))


def residue_geometry():
    """Exact denominator R, class-constant counts, <=1 variation."""
    global checks
    for p in range(0, 41):
        step = Fraction(58 ** (52 - p), 2**40)
        r_classes = 2 ** max(0, p - 12)
        assert step.denominator == r_classes, "denominator must be R"
        assert (r_classes * step).denominator == 1, "R*D integral"
        if p > 12:
            # R*D = 29**(52-p): odd, so fractional parts cycle through
            # all R classes rather than a proper sub-period.
            assert int(r_classes * step) == 29 ** (52 - p), "R*D value"
            assert int(r_classes * step) % 2 == 1, "R*D odd"
        checks += 1

    k_syn = 0x1234567890ABCDEF1234567890ABCDEF1234567890ABCDEF1234567890ABCD
    chk_syn = 0xDEADBEEF

    def geometry(p, length):
        s = 52 - p - length
        assert s >= 7, "scalar-zone placement only (end <= 44)"
        x = C0 + k_syn * 2**40 + chk_syn
        frag = (x // 58**s) % 58**length
        i0 = x // 58 ** (length + s)
        alpha = Fraction(frag * 58**s - C0 - 2**32 + 1, 2**40)
        step = Fraction(58 ** (length + s), 2**40)
        width = Fraction(58**s + 2**32 - 1, 2**40)

        def start_count(i):
            lo = ceil_frac(alpha + i * step)
            hi = ceil_frac(alpha + i * step + width) - 1
            return lo, hi - lo + 1

        return i0, start_count, step

    # Full class census at R=16 and R=256; sampled classes at R=8192.
    for p, length, stride in ((16, 20, 1), (20, 12, 1), (25, 20, 257)):
        r_classes = 2 ** max(0, p - 12)
        i0, start_count, step = geometry(p, length)
        assert step.denominator == r_classes, "geometry denominator"
        lo0, count0 = start_count(i0)
        assert lo0 <= k_syn < lo0 + count0, "synthetic k in its interval"
        checks += 2
        base = (i0 // r_classes) * r_classes
        class_counts = []
        sampled = list(range(0, r_classes, stride))
        if sampled[-1] != r_classes - 1:
            sampled.append(r_classes - 1)
        for c in sampled:
            lo_a, count_a = start_count(base + c)
            lo_b, count_b = start_count(base + c + r_classes)
            lo_c, count_c = start_count(base + c + 2 * r_classes)
            assert count_a == count_b == count_c, "count constant in class"
            assert lo_b - lo_a == int(r_classes * step), "class AP step"
            assert lo_c - lo_b == int(r_classes * step), "class AP step"
            class_counts.append(count_a)
            checks += 3
        if stride == 1:
            assert max(class_counts) - min(class_counts) <= 1, \
                "counts vary by at most 1 across classes"
            checks += 1
        print("geometry_p=%d classes_sampled=%d" % (p, len(sampled)))


def neg_point(pt):
    """Negate a Jacobian point via its affine form; None stays None."""
    if pt is None:
        return None
    ax, ay = harness._affine(pt)
    return (ax, (harness.P - ay) % harness.P, 1)


def point_key(pt):
    """x-only lookup key; infinity (offset 0) is its own key."""
    if pt is None:
        return None
    return harness._affine(pt)[0]


def reduced_giant_engine():
    """Incremental baby/giant engine on a reduced rectangle union.

    Rr classes, each {a_c + i*D_R + j : i < Bc, j < W}. Baby offsets
    i0*D_R + j0 (i = i0 + u*i1, j = j0 + v*j1) are shared across
    classes; giant offsets a_c + u*i1*D_R + v*j1 are streamed per
    class. m = u*v = 128 deliberately exceeds sqrt(M/Rr) = 48, the
    per-class-balanced baby size of agent 190: total giant steps must
    still come out ~M/m, proving R does not multiply the op count.
    """
    global checks
    r_classes, b_count, width, step_r = 8, 64, 36, 4099
    a0, a_stride = 100000, 137
    u, v = 16, 8
    m_baby = u * v
    measure = r_classes * b_count * width
    i1_count = (b_count + u - 1) // u
    j1_count = (width + v - 1) // v
    assert m_baby > math.isqrt(measure // r_classes), "baby past balance"
    assert m_baby <= measure // r_classes, "baby within per-class cap"
    checks += 2

    # Planted synthetic scalar, known only inside this function.
    c_true, i_true, j_true = 5, 37, 29
    k_true = a0 + c_true * a_stride + i_true * step_r + j_true
    target_pt = harness.jac_mul_g(k_true)

    # Baby table, built incrementally: +G within a row of j0, one
    # wrap step +(D_R-(v-1))*G between rows of i0. Each entry is
    # verified against direct multiplication.
    baby = {}
    baby_entries = 0
    pt = None
    g_step = harness.jac_mul_g(1)
    baby_wrap = harness.jac_mul_g(step_r - (v - 1))
    for idx in range(m_baby):
        i0, j0 = idx // v, idx % v
        if idx > 0:
            pt = harness.jac_add(pt, g_step if j0 else baby_wrap)
        offset = i0 * step_r + j0
        if offset == 0:
            assert pt is None, "baby offset 0 is infinity"
        else:
            assert harness._affine(pt) == \
                harness._affine(harness.jac_mul_g(offset)), "baby step"
        baby.setdefault(point_key(pt), []).append((i0, j0, offset))
        baby_entries += 1
        checks += 1
    assert baby_entries == m_baby, "baby entry count"

    # Giant streams, one per class: residual Q = P - giant_offset*G,
    # stepped by -v*G within a row of j1 and one wrap step
    # -(u*D_R - v*(j1_count-1))*G between rows of i1. Each residual
    # is verified against direct multiplication; x-only lookup then
    # reconstructs both signs (exact g+b, relation g-b).
    giant_steps = 0
    x_matches = 0
    recovered = 0
    relation_matches = 0
    neg_v_step = neg_point(harness.jac_mul_g(v))
    giant_wrap = u * step_r - v * (j1_count - 1)
    neg_wrap_step = neg_point(harness.jac_mul_g(giant_wrap))
    for c in range(r_classes):
        a_c = a0 + c * a_stride
        q_pt = harness.jac_add(target_pt,
                               neg_point(harness.jac_mul_g(a_c)))
        for idx in range(i1_count * j1_count):
            i1, j1 = idx // j1_count, idx % j1_count
            if idx > 0:
                q_pt = harness.jac_add(
                    q_pt, neg_v_step if j1 else neg_wrap_step)
            giant_offset = a_c + u * i1 * step_r + v * j1
            diff = k_true - giant_offset
            if diff == 0:
                assert q_pt is None, "giant residual infinity"
            elif diff > 0:
                assert harness._affine(q_pt) == \
                    harness._affine(harness.jac_mul_g(diff)), "giant step"
            else:
                expect = neg_point(harness.jac_mul_g(-diff))
                assert harness._affine(q_pt) == \
                    harness._affine(expect), "giant step"
            giant_steps += 1
            checks += 1
            for i0, j0, baby_offset in baby.get(point_key(q_pt), []):
                x_matches += 1
                checks += 1
                i_full = i0 + u * i1
                j_full = j0 + v * j1
                if giant_offset + baby_offset == k_true and \
                        i_full < b_count and j_full < width:
                    recovered += 1
                if giant_offset - baby_offset == k_true:
                    relation_matches += 1

    assert recovered >= 1, "planted synthetic scalar must be recovered"
    assert giant_steps == r_classes * i1_count * j1_count, "giant count"
    # Giant total tracks M/m (144), not R*sqrt(M/R) (384): the only
    # excess is the j-ceiling (width 36 covered by 5 rows of 8).
    assert abs(giant_steps - measure // m_baby) <= r_classes * i1_count, \
        "giant total ~ M/m independent of R"
    balanced_total = math.isqrt(measure // r_classes) * (1 + r_classes)
    assert baby_entries + giant_steps < balanced_total, \
        "past-balance baby must beat per-class-balanced total"
    checks += 4
    print("baby_entries=%d giant_steps=%d x_matches=%d recovered=%d "
          "relation_matches=%d" % (baby_entries, giant_steps, x_matches,
                                   recovered, relation_matches))


def main():
    arithmetic_table()
    residue_geometry()
    reduced_giant_engine()
    assert checks <= CAP, "synthetic check cap"
    print("total synthetic_checks=%d cap=%d hits=0" % (checks, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
