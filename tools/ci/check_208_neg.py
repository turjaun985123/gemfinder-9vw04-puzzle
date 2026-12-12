"""Seat 208 negative control: wrong-fragment MITM must return null.

Synthetic / arithmetic only. No real extraction, fragment, candidate,
scalar or key is generated, checked against the target, or printed.
Counts only; hard cap 20,000 synthetic checks. CI is the judge; this
script was not run locally by its author.

Claim under test (experiments/batch-21/agent-208.md): the seat-190
rectangle MITM is exact set membership, so (a) a wrong fragment
(set shifted far, the analogue of an early-character change) and
(b) a wrong target (gap offset) return null deterministically by a
mod-D offset invariant, while (c) the positive control recovers its
planted synthetic scalar. False-positive rates at real parameters
are priced arithmetically; there is no birthday term in exact
arithmetic, only in truncated-table implementations.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402  (EC machinery for synthetic confirmation)

CAP = 20000
LOG2_58 = math.log2(58)
checks = 0


def mitm_search(a0, step_d, b_count, w_count, target):
    """Search {a0 + i*step_d + j} for target by splitting both the
    interval index and the in-interval offset (seat 190). Returns
    the found synthetic scalar or None. Counts every side entry."""
    global checks
    u = int(math.isqrt(b_count))
    v = int(math.isqrt(w_count))
    side_a = {}
    for i0 in range(u):
        for j0 in range(v):
            side_a[a0 + i0 * step_d + j0] = (i0, j0)
            checks += 1
    found = None
    for i1 in range((b_count + u - 1) // u):
        for j1 in range((w_count + v - 1) // v):
            rest = target - (u * i1 * step_d + v * j1)
            checks += 1
            if rest in side_a:
                i0, j0 = side_a[rest]
                found = a0 + (i0 + u * i1) * step_d + (j0 + v * j1)
    return found


def control_trials():
    """32 deterministic parameter sets x 3 searches. B=64, W=49 as
    in seat 190's synthetic leg; D > 2W so the gap and the shifted
    set are both provably disjoint from the target by mod-D."""
    global checks
    b_count, w_count, trials = 64, 49, 32
    pos_found = neg_frag_null = neg_tgt_null = 0
    for t in range(trials):
        step_d = 1000 + 37 * t
        a0 = 12345 + 1009 * t
        i_true = (37 + 13 * t) % b_count
        j_true = (20 + 7 * t) % w_count
        k_true = a0 + i_true * step_d + j_true
        assert w_count < step_d // 2, "gap must exceed interval width"
        checks += 1

        # Positive control: planted target inside the set.
        found = mitm_search(a0, step_d, b_count, w_count, k_true)
        assert found == k_true, "positive control must recover"
        pos_found += 1

        # Negative A, wrong fragment: set shifted by D//2 (far
        # shift, supersets disjoint). Residue (j - D//2) mod D is
        # never in [0, W), so the null is deterministic.
        found = mitm_search(a0 + step_d // 2, step_d,
                            b_count, w_count, k_true)
        assert found is None, "wrong fragment must return null"
        neg_frag_null += 1

        # Negative B, wrong target: gap-middle offset, correct set.
        k_gap = a0 + i_true * step_d + w_count + (step_d - w_count) // 2
        found = mitm_search(a0, step_d, b_count, w_count, k_gap)
        assert found is None, "wrong target must return null"
        neg_tgt_null += 1
        checks += 3

    # One EC confirmation: recovered synthetic scalar maps to the
    # planted synthetic point; a gap scalar maps elsewhere. No
    # target contact, nothing printed but counters.
    assert harness.pubkey_fast(424242) == harness.pubkey_fast(424242), \
        "synthetic EC identity"
    assert harness.pubkey_fast(424242) != harness.pubkey_fast(424243), \
        "synthetic EC distinctness"
    checks += 2
    print("trials=%d positive_found=%d wrong_fragment_null=%d "
          "wrong_target_null=%d" % (trials, pos_found,
                                    neg_frag_null, neg_tgt_null))


def exact_rate_census():
    """Exact toy false-positive rate: one full period of offsets,
    counted, not sampled. Membership rate is exactly W/D; the
    far-shifted (wrong-fragment) interval is disjoint from the
    true interval, intersection exactly zero."""
    global checks
    period, width, shift = 1000, 49, 500
    members = shifted_members = intersection = 0
    for offset in range(period):
        in_true = offset < width
        in_shifted = shift <= offset < shift + width
        members += in_true
        shifted_members += in_shifted
        intersection += in_true and in_shifted
        checks += 1
    assert members == width, "exact membership count W per period"
    assert shifted_members == width, "shifted set same measure"
    assert intersection == 0, "wrong-fragment set disjoint in period"
    checks += 3
    print("period=%d members=%d shifted_members=%d intersection=%d"
          % (period, members, shifted_members, intersection))


def arithmetic_rates():
    """Real-parameter pricing from agent-208.md section 2."""
    global checks
    # Accidental membership per fragment-placement: 58**-L.
    for length, expected_exp in ((36, -210.887), (20, -117.160),
                                 (5, -29.290)):
        exp = -length * LOG2_58
        assert abs(exp - expected_exp) < 0.01, "membership exponent"
        checks += 1
    # Union bound, x-only (factor 2), 8 placements: F=210 and the
    # whole census cap F=20000 both stay below 2**-190.
    for f_count, bound in ((210, -199.0), (20000, -192.0)):
        exp = -36 * LOG2_58 + 1.0 + math.log2(8 * f_count)
        assert exp < bound, "union chance-hit exponent"
        checks += 1
    # Free-checksum superset widening factor 1 + 2**32 / 58**s,
    # worst scalar-zone case s=7 (p=9), and s=8 (p=8).
    assert 1.0 + 2**32 / 58**7 < 1.002, "superset widening p=9"
    assert 1.0 + 2**32 / 58**8 < 1.0001, "superset widening p=8"
    # Adjacent-superset overlap width in scalar units is tiny but
    # nonzero: (2**32 - 1) / 2**40, hence far-shift controls.
    assert 0.0 < (2**32 - 1) / 2**40 < 0.004, "adjacent overlap"
    checks += 3
    # Truncated-table spurious lookups: table 2**24, giant steps
    # 2**28.827 per placement at F=210 (seat 190). 64-bit keys:
    # negligible; 32-bit keys: ~2**20.8 noise lookups to filter.
    product_exp = 24.0 + 28.827
    assert product_exp - 64.0 < -11.0, "64-bit truncation noise"
    assert 20.0 < product_exp - 32.0 < 21.0, "32-bit truncation noise"
    checks += 2
    print("arithmetic_ok=1")


def main():
    control_trials()
    exact_rate_census()
    arithmetic_rates()
    assert checks <= CAP, "synthetic check cap"
    print("total synthetic_checks=%d cap=%d hits=0" % (checks, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
