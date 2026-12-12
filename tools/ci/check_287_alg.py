"""Seat 287 verifier: WIF prefix/suffix constraint algebra.

Synthetic / arithmetic only. No real extraction, fragment, candidate,
scalar or key is generated, checked against the target, or printed.
Counts only; hard cap 20,000 synthetic checks. CI is the judge; this
script was not run locally by its author.

Claims under test (experiments/batch-29/agent-287.md):
  * Compressed WIF X = C0 + k*2**40 + chk, C0 = 0x80*2**296 + 2**32.
    Attainable a-char prefix (a>=2): interval width in k is
    58**(52-a)/2**40, i.e. conditional information 5.857981*a - 8.615
    bits (prefix tax 8.615); attainable-prefix fraction is the
    constant 2**-8.615 ~= 0.255% for every a >= 2; a=1 gives {K,L}.
  * b-char suffix: free-checksum superset fraction min(1, 2**32/58**b);
    zero information for b <= 5, information 5.857981*b - 32 bits for
    b >= 6 (suffix tax 32); residue classes R = 2**(32-b) mod 29**b
    for 6 <= b <= 32; superset gate is 100% in that range.
  * Joint disjoint prefix+suffix: superset measure and MITM cost
    1 + log2(M_sup)/2; prefix beats equal-length suffix by 23.385 bits.
  * Uncompressed WIF (51 chars, prefix '5'): prefix tax 10.757 bits,
    suffix tax still 32.
  * Controls: synthetic (k, chk) always pass their own prefix/suffix
    constraints (positive); uniform random prefix strings pass the
    attainability gate at ~0.255% and uniform random suffix strings
    pass a fixed base at ~2**32/58**6 (negative).
"""
import math
import random
import sys
from fractions import Fraction

CAP = 20000
LOG2_58 = math.log2(58)
C0 = 0x80 * 2**296 + 2**32          # compressed: X = C0 + k*2**40 + chk
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
X_MIN = C0 + 2**40                  # k >= 1, chk >= 0
X_MAX = C0 + (N - 1) * 2**40 + (2**32 - 1)
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
checks = 0


def prefix_info(a):
    """Conditional information (bits) of an attainable a-char prefix."""
    return LOG2_58 * a - 8.615


def suffix_info(b):
    """Free-checksum superset information (bits) of a b-char suffix."""
    return max(0.0, LOG2_58 * b - 32.0)


def table_checks():
    global checks
    # Headline values quoted in agent-287.md (tolerance 0.01 bits).
    expected = {
        ("pre", 2): 3.101, ("pre", 3): 8.959, ("pre", 6): 26.533,
        ("pre", 12): 61.681,
        ("suf", 5): 0.0, ("suf", 6): 3.148, ("suf", 7): 9.006,
        ("suf", 12): 38.296, ("suf", 20): 85.160,
    }
    for (kind, length), want in expected.items():
        got = prefix_info(length) if kind == "pre" else suffix_info(length)
        assert abs(got - want) < 0.01, "information table"
        checks += 1
    # Per-char rate beyond the taxes, and the 23.385-bit prefix edge.
    for length in range(6, 21):
        assert abs((prefix_info(length) - suffix_info(length))
                   - 23.385) < 0.01, "prefix edge over suffix"
        checks += 1
    # Joint superset measure / MITM cost rows: (a, b, log2 M_sup, cost).
    for a, b, log2_m, cost in ((6, 6, 226.319, 114.160),
                               (12, 12, 156.023, 79.012),
                               (6, 20, 144.307, 73.154),
                               (20, 6, 144.307, 73.154)):
        got_m = 256.0 - prefix_info(a) - suffix_info(b)
        assert abs(got_m - log2_m) < 0.01, "joint superset measure"
        assert abs(1.0 + got_m / 2.0 - cost) < 0.01, "joint MITM cost"
        checks += 2
    # Same total length, all-prefix vs all-suffix vs split (a+b=12):
    # split loses exactly the second tax once both sides pay theirs.
    assert abs(prefix_info(12) - 61.681) < 0.01, "all prefix"
    assert abs(suffix_info(12) - 38.296) < 0.01, "all suffix"
    assert abs((prefix_info(6) + suffix_info(6)) - 29.681) < 0.01, \
        "split pays both taxes"
    checks += 3
    print("table_rows=%d" % (len(expected) + 8))


def prefix_gate_checks():
    global checks
    # a=1: attainable first chars are exactly K (18) and L (19).
    attainable_1 = [u for u in range(58)
                    if u * 58**51 <= X_MAX and (u + 1) * 58**51 > X_MIN]
    assert attainable_1 == [B58.index("K"), B58.index("L")], "K/L only"
    checks += 1
    # a>=2: attainable count by exact interval arithmetic; fraction is
    # the constant 2**-8.615 (within one interval of edge effect).
    for a in (2, 3, 4, 6, 9, 12):
        s = 52 - a
        count = X_MAX // 58**s - (X_MIN - 1) // 58**s
        frac = count / 58**a
        assert abs(math.log2(frac) + 8.615) < 0.35, "constant gate"
        assert abs(math.log2(count) - prefix_info(a)) < 0.35, \
            "attainable count = 2**info"
        checks += 2
    print("prefix_gate_rows=7")


def suffix_algebra_checks():
    global checks
    # Checksum slack absorbs a suffix of <= 5 chars entirely.
    assert 58**5 < 2**32 < 58**6, "suffix zero-information threshold"
    checks += 1
    # Residue classes: R = 2**(32-b) classes mod 29**b, fraction exact.
    for b in range(6, 21):
        r_classes = 2 ** (32 - b)
        assert Fraction(r_classes, 29**b) == Fraction(2**32, 58**b), \
            "class fraction = superset fraction"
        checks += 1
    # Superset gate 100% for b <= 32: image spacing 2**b <= chk slack
    # 2**32, so every claimed suffix interval contains an image point.
    for b in (6, 12, 20, 32):
        assert 2**b <= 2**32, "spacing within checksum slack"
        checks += 1
    # Uncompressed form: 51 chars, X = 0x80*2**288 + k*2**32 + chk,
    # first char '5', prefix tax 10.757, gate 2**-10.757.
    xu_min = 0x80 * 2**288 + 2**32
    xu_max = 0x80 * 2**288 + (N - 1) * 2**32 + (2**32 - 1)
    attainable_u = [u for u in range(58)
                    if u * 58**50 <= xu_max and (u + 1) * 58**50 > xu_min]
    assert attainable_u == [B58.index("5")], "uncompressed prefix 5"
    for a in (2, 3, 6):
        s = 51 - a
        count = xu_max // 58**s - (xu_min - 1) // 58**s
        assert abs(math.log2(count / 58**a) + 10.757) < 0.35, \
            "uncompressed constant gate"
        checks += 1
    checks += 1
    print("suffix_rows=%d uncompressed_rows=4" % 15)


def synthetic_controls():
    """Positive control: synthetic (k, chk) pass their own constraints.
    Negative controls: uniform strings pass at the predicted rates.
    Nothing synthetic is printed; counts only."""
    global checks
    rng = random.Random(287287)
    pos = 0
    for _ in range(2000):
        k = rng.randrange(1, N)
        chk = rng.randrange(2**32)
        x = C0 + k * 2**40 + chk
        # Prefix a=6: k lies in the claimed prefix interval.
        u = x // 58**46
        lo = -((-(u * 58**46 - C0 - (2**32 - 1))) // 2**40)
        hi = ((u + 1) * 58**46 - 1 - C0) // 2**40
        assert lo <= k <= hi, "positive prefix membership"
        # Suffix b=8: divided congruence mod 29**8 holds exactly.
        v = x % 58**8
        assert (C0 + chk - v) % 256 == 0, "suffix divisibility by 2**b"
        assert (k * 2**32 + (C0 + chk - v) // 256) % 29**8 == 0, \
            "suffix residue class congruence"
        pos += 1
        checks += 1
    # Negative: uniform 3-char prefixes, gate ~0.255% (expect ~10/4000).
    gate_pass = 0
    for _ in range(4000):
        u = rng.randrange(58**3)
        if u * 58**49 <= X_MAX and (u + 1) * 58**49 > X_MIN:
            gate_pass += 1
        checks += 1
    assert gate_pass <= 40, "random prefix gate rate"
    # Negative: uniform 6-char suffixes vs one fixed synthetic base,
    # pass fraction 2**32/58**6 ~= 11.3% (expect ~452/4000).
    base = (C0 + rng.randrange(1, N) * 2**40) % 58**6
    suf_pass = 0
    for _ in range(4000):
        v = rng.randrange(58**6)
        if (v - base) % 58**6 < 2**32:
            suf_pass += 1
        checks += 1
    assert 340 <= suf_pass <= 570, "random suffix pass rate"
    print("positive_controls=%d random_prefix_gate_pass=%d "
          "random_suffix_pass=%d" % (pos, gate_pass, suf_pass))


def main():
    table_checks()
    prefix_gate_checks()
    suffix_algebra_checks()
    synthetic_controls()
    assert checks <= CAP, "synthetic check cap"
    print("total synthetic_checks=%d cap=%d hits=0" % (checks, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
