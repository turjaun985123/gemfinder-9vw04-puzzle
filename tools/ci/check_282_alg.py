"""Seat 282 verifier: fragment algebra / checksum constraints.

Synthetic + arithmetic only. No real extraction, fragment, candidate,
scalar or key is generated, gate-tested, oracle-checked, or printed.
Counts only; hard cap 20,000 checks. CI is the judge; not run locally
by author.

Claims under test (experiments/batch-29/agent-282.md):
  * Digit sensitivity: full checksum range moves digit i by
    2**32 / 58**(51-i) digit steps (<1 through i=45, >1 from i=46).
  * Free-checksum superset inflation for L=36, p=9..16 is
    ~2**max(0, 32 - 5.858*s), s = trailing chars (seat 216 E values).
  * Planted synthetic fragments always pass the free-checksum gate;
    random clean controls pass at the seat-205/216 gate rates.
  * Suffix CRT: for L<=32, suffix fragment value mod 2**L equals the
    low L bits of the checksum integer.
  * One-char tail mutants of synthetic valid WIFs fail Base58Check.
"""
import hashlib
import math
import random
import sys

CAP = 20000
LOG2_58 = math.log2(58)
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
N_ORDER = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
C0 = 0x80 * 2 ** 296 + 2 ** 32
checks = 0


def synthetic_wif(i):
    """Deterministic synthetic (k, X, chk_int, wif_string). Never printed."""
    digest = hashlib.sha256(b"seat282-synthetic-%d" % i).digest()
    k = int.from_bytes(digest, "big") % (N_ORDER - 1) + 1
    payload = b"\x80" + k.to_bytes(32, "big") + b"\x01"
    chk = hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4]
    x = int.from_bytes(payload + chk, "big")
    assert x == C0 + k * 2 ** 40 + int.from_bytes(chk, "big")
    digits = []
    v = x
    for _ in range(52):
        digits.append(B58[v % 58])
        v //= 58
    assert v == 0
    return k, x, int.from_bytes(chk, "big"), "".join(reversed(digits))


def checksum_valid(wif):
    v = 0
    for c in wif:
        v = v * 58 + B58.index(c)
    if v >= 256 ** 38:
        return False
    raw = v.to_bytes(38, "big")
    body, chk = raw[:-4], raw[-4:]
    return hashlib.sha256(hashlib.sha256(body).digest()).digest()[:4] == chk


def gate_pass(length, p, r):
    """Free-checksum attainability gate for fragment value r at placement p.

    Exists prefix a and scalar k with X in the fragment interval union
    and (X - C0) mod 2**40 in [0, 2**32). Residue classes of the
    interval starts modulo 2**40 number 2**40 / gcd(58**(52-p), 2**40)
    (= 1 for p<=12, 2**(p-12) after; seats 205/216). Exact for the
    placements tested here (p>=8, attainable range >> class step).
    """
    s = 52 - p - length
    assert s >= 0
    q = 58 ** (52 - p)
    mod = 2 ** 40
    classes = mod // math.gcd(q, mod)
    assert classes == 2 ** max(0, p - 12)
    span = 58 ** s
    t0, t1 = 2 ** 32, 2 ** 33  # C0 mod 2**40 = 2**32; chk range above it
    for a in range(classes):
        u = (a * q + r * span) % mod
        for shift in (-mod, 0, mod):
            if u < t1 + shift and t0 + shift < u + span:
                return True
    return False


def main():
    global checks

    # 1. Digit sensitivity table (52 arithmetic checks).
    expected_log2_span = {44: -9.006, 45: -3.148, 46: 2.710}
    for i in range(52):
        log2_span = 32.0 - (51 - i) * LOG2_58
        if i in expected_log2_span:
            assert abs(log2_span - expected_log2_span[i]) < 0.01
        if i <= 45:
            assert log2_span < 0, "checksum moves digit <1 step"
        else:
            assert log2_span > 0, "checksum moves digit >1 step"
        checks += 1

    # 2. Inflation identity vs seat-216 expected superset measure E
    #    (L=36): log2(E / lambda), lambda = 2**(256 - 36*log2(58)).
    log2_lambda = 256.0 - 36 * LOG2_58
    seat216_log2_e = {9: 45.113, 10: 45.266, 11: 48.030, 12: 53.685,
                      13: 59.539, 14: 65.397, 15: 71.255, 16: 77.113}
    for p, log2_e in sorted(seat216_log2_e.items()):
        s = 16 - p
        log2_inflation = log2_e - log2_lambda
        formula = max(0.0, 32.0 - s * LOG2_58)
        assert abs(log2_inflation - formula) < 0.25, "inflation identity"
        checks += 1

    # 3. Planted synthetic fragments + CRT + checksum mutants.
    planted = 400
    planted_gate10 = planted_gate16 = planted_crt = 0
    planted_valid = mutant_valid = 0
    for i in range(planted):
        _k, x, chk_int, wif = synthetic_wif(i)
        assert len(wif) == 52
        # Gate: planted fragments at p=10 (s=6) and p=16 (s=0), L=36.
        r10 = (x // 58 ** 6) % 58 ** 36
        r16 = x % 58 ** 36
        planted_gate10 += 1 if gate_pass(36, 10, r10) else 0
        planted_gate16 += 1 if gate_pass(36, 16, r16) else 0
        checks += 2
        # CRT: suffix L=20 value mod 2**20 == low 20 checksum bits.
        if (x % 58 ** 20) % 2 ** 20 == chk_int % 2 ** 20:
            planted_crt += 1
        checks += 1
        # Checksum: valid as built; one-char tail mutant invalid.
        planted_valid += 1 if checksum_valid(wif) else 0
        last = B58[(B58.index(wif[-1]) + 1) % 58]
        mutant_valid += 1 if checksum_valid(wif[:-1] + last) else 0
        checks += 2
    assert planted_gate10 == planted and planted_gate16 == planted
    assert planted_crt == planted and planted_valid == planted
    assert mutant_valid == 0, "tail mutant must fail Base58Check"

    # 4. Random clean controls: gate rates vs seats 205/216.
    #    (length, p, expected passes per 1500, low bound, high bound)
    rng = random.Random(282282)
    control_specs = [
        (36, 9, 1500, 1500, 1500),    # s=7: ungated, exact
        (36, 10, 58, 25, 100),        # g = 3.85%
        (36, 11, 7, 0, 25),           # g = 0.450%
        (36, 12, 6, 0, 25),           # g = 0.392%
        (36, 13, 12, 0, 35),          # g = 0.781%
        (36, 16, 94, 50, 150),        # g = 6.250%
        (44, 8, 6, 0, 25),            # suffix L=44, g = 2**-8
    ]
    control_counts = []
    for length, p, _exp, lo, hi in control_specs:
        passed = 0
        for _ in range(1500):
            r = rng.randrange(58 ** length)
            passed += 1 if gate_pass(length, p, r) else 0
            checks += 1
        assert lo <= passed <= hi, "control gate rate out of bounds"
        control_counts.append(passed)

    assert checks <= CAP, "check cap"
    print("planted=%d gate10=%d gate16=%d crt=%d valid=%d mutant_valid=%d "
          "controls=%s checks=%d cap=%d hits=0"
          % (planted, planted_gate10, planted_gate16, planted_crt,
             planted_valid, mutant_valid,
             ",".join(str(c) for c in control_counts), checks, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
