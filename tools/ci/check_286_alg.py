"""Seat 286, batch 29: scalar structure -- small factors / smooth parts.

Pre-registration (fixed here and in experiments/batch-29/agent-286.md
before any CI run; a miss closes exactly this enumeration):

Theory first. For any small d, d is coprime to the prime group order
n, so t = k * d^-1 mod n always exists: the pubkey P = k*G always has
exactly one d-th root in the group, whether or not d divides the
integer k in [1, n-1]. Divisibility is therefore NOT observable from
P alone. It becomes testable only when the quotient (or the whole
scalar) is confined to an enumerable structured set. The synthetic
self-test below asserts the exact equivalence used: for synthetic k,
t <= (n-1)//d iff d | k, so testing divisibility by d is exactly an
interval discrete log of width ~n/d (BSGS cost ~sqrt(n/d)), not a
group-membership test. Pohlig-Hellman is likewise dead (prime order,
seat 088); factoring public integers was closed by seat 172. This
seat enumerates structured scalars themselves.

Already spent, NOT re-offered as new coverage: small scalars
[1, 200000] (seat 079; every family below filters k > 200000), pure
2^a / 10^e and 2^a +/- 1 / 10^e +/- 1 (seat 073; R1 requires a,b >= 1,
R3 excludes bases 4, 8, 10, 16, 32 whose powers are pure 2^e / 10^e).

Families, in deterministic offer order:
  R1 smooth23_top64: k = 2^a * 3^b, a >= 1, b >= 1,
     2^192 <= k < n. COMPLETE for 3-smooth scalars >= 2^192.
     Bound: b <= 161 (3^162 > 2^256 > n); for fixed b the admissible
     a form a ratio-<2^64 set of powers of two, at most 64 values.
     Offers <= 161 * 64 = 10,304.
  R2 factorial_forms: base * c, c = 1..6, 200000 < k < n, where base
     ranges over m! (m = 2..60), primorials p# (primes p <= 100),
     lcm(1..m) (m = 2..200), double factorials m!! (m = 2..80),
     superfactorials prod_{j<=m} j! (m = 1..20); bases >= n are
     dropped (each sequence is non-decreasing, so generation breaks
     at the first base >= n). Bases <= 59 + 25 + 199 + 79 + 20 = 382.
     Offers <= 382 * 6 = 2,292.
  R3 small_base_powers: k = a^b, a = 3..32 excluding {4, 8, 10, 16,
     32}, b >= 2, 200000 < k < n.
     Bound: a in {3,5,6,7}: b <= 161 (4 * 161 = 644);
     a in {9,11,12,13,14,15}: b <= 80 (6 * 80 = 480);
     a in 17..31: b <= 62 (15 * 62 = 930). Offers <= 2,054.
  R4 round_decimal: k = c * 10^e, c = 2..39, e = 30..76, k < n
     (>= 30 trailing decimal zeros, cofactor < 40).
     Offers <= 38 * 47 = 1,786.
  C1 control_offset_smooth23: every 16th R1 candidate (indices
     0, 16, 32, ...) minus 2^191. Same pipeline and size class,
     smoothness destroyed by construction; counts kept separate.
     Offers <= ceil(10304 / 16) = 644.

Total generated offers <= 10,304 + 2,292 + 2,054 + 1,786 + 644
= 17,080, under the 20,000 hard cap (harness-enforced);
truncated must print 0. Duplicates across families are counted by
the harness, never silently merged into coverage claims.

Controls: C1 above (oracle control, separate family), plus synthetic
controls that check no real candidate: (i) root-vacuity trials on
synthetic scalars, (ii) reduced-size enumeration completeness
(brute-force filter vs generator on [2^20, 2^24)), (iii) small-value
anchors for factorial / primorial / lcm / double factorial.

CI-only (workspace law: no local runs). Output is counts/hits only;
candidate scalars and keys are never printed. Exit code is
harness.run(...): 0 = exhausted, hits 0; 2 = hit or relation hit
(bare token; reproduced privately from the deterministic family
order above, never from CI output).
"""
import json
import math
import os
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..")
N = harness.N
CAP = 20000
BOUND = 17080
SPENT_MAX = 200000            # seat 079 small-scalar range
TOP64_MIN = 1 << 192
CONTROL_OFFSET = 1 << 191
R1_BOUND = 161 * 64           # 10304
R2_BOUND = 382 * 6            # 2292
R3_BOUND = 4 * 161 + 6 * 80 + 15 * 62   # 2054
R4_BOUND = 38 * 47            # 1786
C1_BOUND = 644
assert R1_BOUND + R2_BOUND + R3_BOUND + R4_BOUND + C1_BOUND == BOUND
assert BOUND <= CAP, "bound under cap"

# Populated by R1 in offer order; consumed by the control family.
_R1_LIST = []


def anchors():
    with open(os.path.join(REPO, "data", "puzzle.json")) as fh:
        meta = json.load(fh)
    assert meta["compressed_pubkey"] == harness.TARGET_PUB, \
        "target pubkey anchor"
    assert meta["token"] == "9vw04", "token anchor"
    assert meta["hits"] == 0, "hits anchor"
    assert (1 << 255) < N < (1 << 256), "group order size"
    assert 3 ** 162 > (1 << 256), "b bound for R1"
    assert 10 ** 77 < N < 10 ** 78, "decimal scalar size"


def _is_3_smooth(k):
    while k % 2 == 0:
        k //= 2
    while k % 3 == 0:
        k //= 3
    return k == 1


def synthetic_controls():
    """Planted / negative synthetic checks; no real candidate."""
    # (i) Root vacuity: t = k/d mod n always exists; t lies in the
    # quotient interval [1, (n-1)//d] iff d divides the integer k.
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]
    synthetic_ks = [6, 35, 123456789, (1 << 200) + 12345, N - 1]
    trials = 0
    for k in synthetic_ks:
        assert 1 <= k < N, "synthetic scalar range"
        for d in primes:
            t = k * pow(d, -1, N) % N
            assert (d * t) % N == k, "d-th root always exists"
            assert (t <= (N - 1) // d) == (k % d == 0), \
                "divisibility iff quotient in interval"
            trials += 1
    assert trials == len(synthetic_ks) * len(primes), "trial count"
    print("synthetic_root_trials={}".format(trials))

    # (ii) Reduced-size completeness: generator vs brute-force filter
    # for 2^a * 3^b (a, b >= 1) in [2^20, 2^24).
    lo, hi = 1 << 20, 1 << 24
    brute = {k for k in range(lo, hi)
             if k % 2 == 0 and k % 3 == 0 and _is_3_smooth(k)}
    generated = set()
    pow3 = 3
    for _b in range(1, 16):
        value = pow3 << 1
        while value < hi:
            if value >= lo:
                generated.add(value)
            value <<= 1
        pow3 *= 3
    assert generated == brute, "reduced enumeration completeness"
    assert len(brute) > 0, "reduced enumeration nonempty"
    print("synthetic_enum_count={}".format(len(brute)))

    # (iii) Small-value anchors for the R2 base constructions.
    assert math.factorial(6) == 720, "factorial anchor"
    assert 2 * 3 * 5 * 7 * 11 == 2310, "primorial anchor"
    assert math.lcm(1, 2, 3, 4, 5, 6) == 60, "lcm anchor"
    assert 7 * 5 * 3 * 1 == 105, "double factorial anchor"
    print("seat286_self_test=ok")


def smooth23_top64(h):
    offers = 0
    pow3 = 3
    for _b in range(1, 162):          # b = 1..161
        value = pow3 << 1             # a = 1
        for _a in range(1, 256):      # a = 1..255
            if value >= N:
                break
            if value >= TOP64_MIN:
                _R1_LIST.append(value)
                h.check_scalar(value, "smooth23_top64")
                offers += 1
            value <<= 1
        pow3 *= 3
        if pow3 << 1 >= N and pow3 >= TOP64_MIN:
            # Larger b only increases the a=1 value; but a smaller a
            # is impossible (a >= 1), so no later b can offer.
            # (Kept as a guard; the inner break already bounds work.)
            if pow3 >= N:
                break
    assert offers == len(_R1_LIST), "R1 list accounting"
    assert offers <= R1_BOUND, "R1 bound"


def _primes_upto(limit):
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            for j in range(i * i, limit + 1, i):
                sieve[j] = False
    return [i for i, is_p in enumerate(sieve) if is_p]


def _factorial_bases():
    out = []
    value = 1
    for m in range(2, 61):            # m = 2..60
        value *= m
        if value >= N:
            break
        out.append(value)
    return out


def _primorial_bases():
    out = []
    value = 1
    for p in _primes_upto(100):
        value *= p
        if value >= N:
            break
        out.append(value)
    return out


def _lcm_bases():
    out = []
    value = 1
    for m in range(2, 201):           # m = 2..200
        value = value * m // math.gcd(value, m)
        if value >= N:
            break
        out.append(value)
    return out


def _double_factorial_bases():
    out = []
    for m in range(2, 81):            # m = 2..80
        value = 1
        for j in range(m, 1, -2):
            value *= j
            if value >= N:
                break
        if value >= N:
            # m!! is non-decreasing in m for m >= 2.
            if m >= 3:
                break
            continue
        out.append(value)
    return out


def _superfactorial_bases():
    out = []
    value = 1
    fact = 1
    for m in range(1, 21):            # m = 1..20
        fact *= m
        value *= fact
        if value >= N:
            break
        out.append(value)
    return out


def factorial_forms(h):
    bases = (_factorial_bases() + _primorial_bases() + _lcm_bases()
             + _double_factorial_bases() + _superfactorial_bases())
    assert len(bases) <= 382, "R2 base bound"
    offers = 0
    for base in bases:
        for c in range(1, 7):
            k = base * c
            if SPENT_MAX < k < N:
                h.check_scalar(k, "factorial_forms")
                offers += 1
    assert offers <= R2_BOUND, "R2 bound"


def small_base_powers(h):
    offers = 0
    for a in range(3, 33):            # a = 3..32
        if a in (4, 8, 10, 16, 32):
            continue                  # pure 2^e / 10^e, seat 073
        value = a * a                 # b = 2
        while value < N:
            if value > SPENT_MAX:
                h.check_scalar(value, "small_base_powers")
                offers += 1
            if value > (N - 1) // a:
                break
            value *= a
    assert offers <= R3_BOUND, "R3 bound"


def round_decimal(h):
    offers = 0
    pow10 = 10 ** 30
    for _e in range(30, 77):          # e = 30..76
        for c in range(2, 40):        # c = 2..39
            k = c * pow10
            if k < N:
                h.check_scalar(k, "round_decimal")
                offers += 1
        pow10 *= 10
    assert offers <= R4_BOUND, "R4 bound"


def control_offset_smooth23(h):
    assert _R1_LIST, "control needs R1 list"
    offers = 0
    for k in _R1_LIST[::16]:
        control = k - CONTROL_OFFSET
        assert 1 <= control < N, "control range"
        h.check_scalar(control, "control_offset_smooth23")
        offers += 1
    assert offers <= C1_BOUND, "C1 bound"


def main():
    anchors()
    synthetic_controls()
    families = OrderedDict([
        ("smooth23_top64", smooth23_top64),
        ("factorial_forms", factorial_forms),
        ("small_base_powers", small_base_powers),
        ("round_decimal", round_decimal),
        ("control_offset_smooth23", control_offset_smooth23),
    ])
    h = harness.Harness(cap=CAP)
    rc = h.run(families)
    total_generated = sum(st["generated"] for st in h.stats.values())
    total_truncated = sum(st["truncated"] for st in h.stats.values())
    assert total_generated <= BOUND, "generated bound"
    assert total_truncated == 0, "truncated must be zero"
    return rc


if __name__ == "__main__":
    sys.exit(main())
