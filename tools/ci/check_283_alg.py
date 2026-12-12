"""Seat 283 verifier: BSGS interval derivation attempt A (arithmetic + toy).

Synthetic/arithmetic only. No real fragment, candidate, scalar or key is
generated or checked against the target; nothing sensitive is printed.
Counts only; hard cap 20,000 checks. Not run locally -- CI is the judge.

Claims under test (experiments/batch-29/agent-283.md):
  * Width thresholds: 30-char WIF prefix is the first prefix length with
    interval width <= 2^90; 29 chars is 4.734 bits short. A 29-char
    fragment measure is already <= 2^90, but its structure is a rectangle
    (MITM, seats 190/205), not a single BSGS interval.
  * Token-only residual: repaired substring-twice (48.7 bits, seat 177)
    leaves 2^207.3, i.e. 117.3 missing bits to the 2^90 run ceiling.
  * Multiplicity tax: F=169 candidate fragments (seat 220 grand union)
    add log2(169) = 7.401 bits to any union width.
  * Containment is load-bearing: toy BSGS over an additive group recovers
    every planted scalar inside its interval and returns null for every
    matched disjoint-interval control (same width, shifted interval).
"""
import math
import random

CAP = 20000
LOG2_58 = math.log2(58)
CEILING = 90.0
checks = 0


def arithmetic_checks():
    global checks
    # Prefix interval width = measure + 8.615 attainability tax (seat 173).
    for length, width in ((20, 147.455), (29, 94.734), (30, 88.876),
                          (36, 53.728)):
        got = 256.0 - length * LOG2_58 + 8.615
        assert abs(got - width) < 0.01, "prefix width table"
        checks += 1
    assert 256.0 - 29 * LOG2_58 + 8.615 > CEILING, "29 prefix too wide"
    assert 256.0 - 30 * LOG2_58 + 8.615 <= CEILING, "30 prefix fits"
    checks += 2
    # Fragment measure (any scalar-zone placement): L=29 already fits the
    # ceiling as a measure, which is exactly why structure, not measure,
    # decides BSGS-vs-MITM.
    for length, measure in ((20, 138.840), (29, 86.119), (36, 45.113)):
        assert abs(256.0 - length * LOG2_58 - measure) < 0.01, "measure"
        checks += 1
    # Token lanes (seat 177 constants): residual and missing bits.
    assert abs((256.0 - 48.7) - 207.3) < 1e-9, "token residual"
    assert abs((207.3 - CEILING) - 117.3) < 1e-9, "token missing bits"
    assert abs((256.0 - 13.4) - 242.6) < 1e-9, "each-char-twice residual"
    checks += 3
    # Grey 20 digits read as a decimal bound would be < 10^20 = 2^66.44:
    # width fits, containment is the missing half (no evidence, seat 173).
    assert abs(20 * math.log2(10) - 66.439) < 0.01, "decimal bound width"
    checks += 1
    # Multiplicity tax for the frozen grand union F=169 (seat 220).
    assert abs(math.log2(169) - 7.401) < 0.01, "log2 F tax"
    checks += 1
    print("arithmetic_rows=%d" % checks)


def toy_bsgs(target, lo, width, modulus):
    """Recover k in [lo, lo+width) with k == target (mod modulus), or None."""
    m = math.isqrt(width) + 1
    baby = {j: j for j in range(m)}
    for i in range(m + 1):
        rest = (target - lo - i * m) % modulus
        if rest in baby and i * m + baby[rest] < width:
            return lo + i * m + baby[rest]
    return None


def containment_checks():
    global checks
    rng = random.Random(283)
    modulus = 2**31 - 1
    width = 10000
    trials = 2000
    recovered = 0
    control_nulls = 0
    for _ in range(trials):
        lo = rng.randrange(1, modulus - 3 * width)
        k = lo + rng.randrange(width)
        if toy_bsgs(k % modulus, lo, width, modulus) == k:
            recovered += 1
        checks += 1
        # Matched control: identical width/algorithm, disjoint interval.
        if toy_bsgs(k % modulus, lo + width, width, modulus) is None:
            control_nulls += 1
        checks += 1
    assert recovered == trials, "planted in-interval recovery"
    assert control_nulls == trials, "disjoint-interval control must null"
    print("toy_trials=%d recovered=%d control_nulls=%d"
          % (trials, recovered, control_nulls))


def main():
    arithmetic_checks()
    containment_checks()
    assert checks <= CAP, "cap exceeded"
    print("checks=%d cap=%d hits=0" % (checks, CAP))


if __name__ == "__main__":
    main()
