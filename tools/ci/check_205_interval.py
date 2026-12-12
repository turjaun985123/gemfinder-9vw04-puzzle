"""Seat 205 verifier: fragment->interval audit, 36-char placements p=0..16.

Synthetic / arithmetic only. No real extraction, fragment, candidate,
scalar or key is generated, checked against the target, or printed.
Counts only; hard cap 20,000 synthetic checks. CI is the judge; this
script was not run locally by its author.

Claims under test (experiments/batch-21/agent-205.md):
  * Table consistency: B + W = M_s = 256 - log2(58)*L_s at p=0..16,
    MITM cost 1 + (log2 M_s + log2 R)/2, reproducing 190/067 values.
  * p=2..9 attainability is constructive: base range longer than two
    aligned blocks, checksum-shrunk sub-block width > 2 scalars.
  * p=10..16 checksum tail: superset width W' < 0.039, interval count
    constant within each of R residue classes, gate pass fraction
    approx R*W' (dual of the prefix gate), pre-checkable in O(R).
"""
import math
import sys
from fractions import Fraction

CAP = 20000
LOG2_58 = math.log2(58)
C0 = 0x80 * 2**296 + 2**32          # X = C0 + k*2**40 + chk
L_FRAG = 36
checks = 0


def ceil_frac(x):
    return -((-x.numerator) // x.denominator)


def placement(p):
    """(scalar_len, tail_chars, log2 B, log2 W, log2 M_s, R, cost)."""
    scalar_len = min(L_FRAG, 45 - p)
    tail = max(0, p - 9)
    log2_m = 256.0 - scalar_len * LOG2_58
    # Trailing unclaimed chars: 16-p in scalar zone, fixed 7 once the
    # fragment is truncated to char 44.
    s_trunc = 52 - p - scalar_len
    log2_w = s_trunc * LOG2_58 - 40.0
    log2_b = log2_m - log2_w
    r_classes = 2 ** max(0, p - 12)
    if p <= 1:
        cost = 1.0 + log2_w / 2.0    # single conditional interval (067)
    else:
        cost = 1.0 + 0.5 * (log2_m + math.log2(r_classes))
    return scalar_len, tail, log2_b, log2_w, log2_m, r_classes, cost


def table_checks():
    global checks
    # Headline rows quoted in agent-205.md: p -> (B, W, M_s, cost).
    expected = {
        0: (-8.615, 53.728, 45.113, 27.864),
        1: (-2.757, 47.870, 45.113, 24.935),
        2: (3.101, 42.012, 45.113, 23.556),
        8: (38.249, 6.864, 45.113, 23.556),
        9: (44.107, 1.006, 45.113, 23.556),
        10: (49.965, 1.006, 50.971, 26.485),
        12: (61.681, 1.006, 62.687, 32.343),
        16: (85.113, 1.006, 86.119, 46.059),
    }
    prev_b = None
    for p in range(17):
        scalar_len, tail, log2_b, log2_w, log2_m, r_classes, cost = \
            placement(p)
        assert scalar_len + tail == L_FRAG, "scalar part plus tail"
        assert abs(log2_b + log2_w - log2_m) < 1e-9, "B*W = M_s"
        assert r_classes == 2 ** max(0, p - 12), "residue classes"
        if prev_b is not None and p >= 2:
            assert abs(log2_b - prev_b - LOG2_58) < 1e-9, \
                "step right multiplies B by 58"
        prev_b = log2_b
        if p in expected:
            eb, ew, em, ecost = expected[p]
            assert abs(log2_b - eb) < 0.01, "table B"
            assert abs(log2_w - ew) < 0.01, "table W"
            assert abs(log2_m - em) < 0.01, "table M_s"
            assert abs(cost - ecost) < 0.01, "table cost"
        checks += 4
    # Flat ranking: every placement searchable at <= 2**46.059 ops,
    # scalar-zone interior exactly 2**23.556.
    costs = [placement(p)[6] for p in range(17)]
    assert max(costs) < 46.07, "all placements priced"
    assert all(abs(costs[p] - 23.556) < 0.01 for p in range(2, 10)), \
        "interior cost flat"
    checks += 2
    print("placements=%d table_rows_ok=%d" % (17, len(expected)))


def attainability_checks():
    global checks
    # p=2..9 constructive proof ingredients (exact integers):
    # base range length > 2**295 exceeds two aligned blocks, and the
    # checksum-shrunk sub-block still holds > 2 scalars for s >= 7.
    for p in range(2, 10):
        assert (1 << 295) > 2 * 58 ** (52 - p), "full aligned block"
        s = 16 - p
        shrunk = Fraction(58 ** s - 2**32, 2**40)
        assert shrunk > 2, "shrunk width holds a scalar for any chk"
        checks += 2
    # Checksum range dominates the tail width once s <= 5 (p >= 11):
    # W' floor approx 2**-8, gate reopens only through R.
    assert 58 ** 5 < 2**32 < 58 ** 6, "chk dominance threshold"
    checks += 1
    # Tail gate fractions approx R*W' quoted in agent-205.md.
    expected_gate = {10: 0.0385, 11: 0.00450, 12: 0.00392,
                     13: 0.00781, 14: 0.01563, 15: 0.03125,
                     16: 0.06250}
    for p, gate in expected_gate.items():
        s = 16 - p
        w_prime = Fraction(58 ** s + 2**32 - 1, 2**40)
        assert w_prime < Fraction(39, 1000), "tail width collapses"
        r_classes = 2 ** max(0, p - 12)
        assert abs(float(r_classes * w_prime) - gate) < 0.0005, \
            "gate fraction R*W'"
        checks += 2
    print("attainability_rows=%d tail_gate_rows=%d"
          % (8, len(expected_gate)))


def gate_grid_checks():
    """Lemma: over uniform fractional parts, an interval of width W'
    in each of R residue classes contains an integer for a fraction
    approx R*W' of offsets. Synthetic fractional parts only."""
    global checks
    grid = 1999
    for p in range(10, 17):
        s = 16 - p
        w_prime = float(Fraction(58 ** s + 2**32 - 1, 2**40))
        r_classes = 2 ** max(0, p - 12)
        passes = 0
        for t in range(grid):
            frac = t / grid
            for c in range(r_classes):
                y = frac + c / r_classes
                y_frac = y - math.floor(y)
                if y_frac == 0.0 or y_frac > 1.0 - w_prime:
                    passes += 1
                    break
            checks += 1
        observed = passes / grid
        assert abs(observed - r_classes * w_prime) < 0.012, \
            "gate measure approx R*W'"
        checks += 1
    print("gate_grid_rows=%d" % 7)


def synthetic_geometry():
    """Synthetic scalar/checksum: truncated interval contains the
    synthetic scalar at every placement; interval counts are constant
    within residue classes for both truncated and full fragments.
    Nothing derived here is printed."""
    global checks
    k_syn = 0x1234567890ABCDEF1234567890ABCDEF1234567890ABCDEF1234567890ABCD
    chk_syn = 0xDEADBEEF
    x_syn = C0 + k_syn * 2**40 + chk_syn

    def interval(p, length):
        s = 52 - p - length
        r_val = (x_syn // 58 ** s) % 58 ** length
        i0 = x_syn // 58 ** (length + s)
        alpha = Fraction(r_val * 58 ** s - C0 - 2**32 + 1, 2**40)
        step = Fraction(58 ** (length + s), 2**40)
        width = Fraction(58 ** s + 2**32 - 1, 2**40)

        def lo_count(i):
            lo = ceil_frac(alpha + i * step)
            hi = ceil_frac(alpha + i * step + width) - 1
            return lo, hi - lo + 1

        return i0, lo_count, step

    for p in range(17):
        scalar_len = min(L_FRAG, 45 - p)
        r_classes = 2 ** max(0, p - 12)
        # Truncated scalar part: synthetic scalar inside its interval,
        # count constant across class steps.
        i0, lo_count, step = interval(p, scalar_len)
        assert step.denominator == r_classes, "step denominator R"
        lo, count = lo_count(i0)
        assert lo <= k_syn < lo + count, "synthetic k in truncated set"
        checks += 2
        for t in (1, 2, 3):
            lo_t, count_t = lo_count(i0 + r_classes * t)
            assert lo_t - lo == t * int(r_classes * step), \
                "class starts exact AP"
            assert count_t == count, "class count constant"
            checks += 2
        # Full 36-char fragment (tail included): by construction the
        # synthetic fragment passes its gate; count still constant
        # within the class -- the bimodality mechanism.
        if p >= 10:
            i0f, lo_count_f, step_f = interval(p, L_FRAG)
            assert step_f.denominator == r_classes, "full step denom R"
            lo_f, count_f = lo_count_f(i0f)
            assert count_f >= 1, "synthetic fragment passes gate"
            assert lo_f <= k_syn < lo_f + count_f, \
                "synthetic k in full superset"
            checks += 3
            for t in (1, 2, 3):
                _, count_ft = lo_count_f(i0f + r_classes * t)
                assert count_ft == count_f, "full class count constant"
                checks += 1
    print("synthetic_placements=%d" % 17)


def main():
    table_checks()
    attainability_checks()
    gate_grid_checks()
    synthetic_geometry()
    assert checks <= CAP, "synthetic check cap"
    print("total synthetic_checks=%d cap=%d hits=0" % (checks, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
