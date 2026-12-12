"""Seat 313 verifier: checksum/tail gate integration into the MITM solver spec.

Synthetic + arithmetic only. No real extraction, fragment, candidate,
scalar or key is generated, gate-tested, oracle-checked, or printed.
Counts only; hard cap 20,000 checks. CI is the judge; not run locally
by author.

Claims under test (experiments/batch-32/agent-313.md):
  * Classification: L=36 p=2..9 ungated (Run A no-op), p=10..16 tail;
    general L<45: p<=1 prefix, end<=44 ungated, else tail; L>=45 is
    out of spec, never silently gated/searched/killed.
  * Exact tail gate (205 interval form, k in [1,n), prefix bound)
    agrees with the modular free-checksum form (282) on random
    synthetic fragment values at tail placements.
  * A gate pass populates at most one residue class (R*W' < 1 at the
    tested placements) with exactly one scalar per interval
    (W' < 1): the width-1 rectangle seat 216 prices. The gate must
    therefore return the populated class, not only a boolean.
  * Planted synthetic tail fragments always pass, lie in their
    full-fragment interval, and match the WIF substring; tail mutants
    fail Base58Check (full-WIF filter leg).
  * Random clean controls pass at the 205/216 gate rates.
  * Pipeline accounting: gate before baby build; survivors S (not F)
    are priced; S=0 means no baby build, zero planned work, and a
    completed null for that placement (not a precondition failure);
    ungated placements apply no gate at all.
"""
import hashlib
import math
import random
import sys
from fractions import Fraction

CAP = 20000
LOG2_58 = math.log2(58)
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
N_ORDER = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
C0 = 0x80 * 2 ** 296 + 2 ** 32
checks = 0


def ceil_frac(x):
    return -((-x.numerator) // x.denominator)


def ceil_div(a, b):
    return -((-a) // b)


def classify(length, p):
    """Solver-spec placement class. Tail gate applies only to 'tail'."""
    assert 0 <= p and p + length <= 52
    if length >= 45:
        return "out_of_spec"
    if p <= 1:
        return "prefix"
    if p + length - 1 <= 44:
        return "ungated"
    return "tail"


def exact_tail_gate(length, p, r):
    """Exact free-checksum gate, 205 interval form.

    Returns (populated_classes, counts_per_interval). Interval for
    prefix block i is [ceil(alpha+i*step), ceil(alpha+i*step+width)-1]
    in scalar space; count is constant within each residue class
    modulo R = denominator(step) = 2**max(0, p-12). A class is
    populated iff some block in it has a nonempty interval meeting
    k in [1, n) with prefix i < 58**p. Gate fail is therefore a
    certain kill of this (fragment, placement); gate pass means the
    free-checksum superset is nonempty (necessary, not sufficient:
    chk must still equal chk(k), checked only by the full-WIF filter
    on collisions).
    """
    assert classify(length, p) == "tail"
    s = 52 - p - length
    alpha = Fraction(r * 58 ** s - C0 - 2 ** 32 + 1, 2 ** 40)
    step = Fraction(58 ** (52 - p), 2 ** 40)
    width = Fraction(58 ** s + 2 ** 32 - 1, 2 ** 40)
    r_classes = step.denominator
    assert r_classes == 2 ** max(0, p - 12)
    assert width < 1, "tail width below one scalar (s <= 6)"
    d_int = int(r_classes * step)
    populated = []
    counts = []
    for c in range(r_classes):
        y = alpha + c * step
        lo = ceil_frac(y)
        hi = ceil_frac(y + width) - 1
        count = hi - lo + 1
        if count <= 0:
            continue
        t_low = max(0, ceil_div(1 - hi, d_int))
        t_high = min((N_ORDER - 1 - lo) // d_int,
                     (58 ** p - 1 - c) // r_classes)
        if t_low <= t_high:
            populated.append(c)
            counts.append(count)
    return tuple(populated), tuple(counts)


def modular_gate(length, p, r):
    """282 modular free-checksum form, for cross-formulation proof."""
    s = 52 - p - length
    q = 58 ** (52 - p)
    mod = 2 ** 40
    classes = mod // math.gcd(q, mod)
    span = 58 ** s
    t0, t1 = 2 ** 32, 2 ** 33
    for a in range(classes):
        u = (a * q + r * span) % mod
        for shift in (-mod, 0, mod):
            if u < t1 + shift and t0 + shift < u + span:
                return True
    return False


def process_placement(length, p, fragment_values):
    """Spec pipeline accounting for one placement (counts only).

    Order: classify -> tail gate (tail only) -> baby build iff
    survivors >= 1 -> search survivors. Prefix / out-of-spec
    placements are flagged, never searched and never killed here.
    planned_units is one abstract unit per survivor in this synthetic
    proof; the production solver replaces it with its exact rectangle
    giant-step count per survivor (216: M_cond / m at capped m).
    """
    global checks
    cls = classify(length, p)
    total = len(fragment_values)
    if cls in ("prefix", "out_of_spec"):
        checks += total
        return {"class": cls, "in": total, "gate_tested": 0,
                "survivors": 0, "gate_fail": 0, "baby_built": False,
                "planned_units": 0, "status": cls.upper() + "_REQUIRED"}
    if cls == "ungated":
        checks += total
        return {"class": cls, "in": total, "gate_tested": 0,
                "survivors": total, "gate_fail": 0,
                "baby_built": total > 0, "planned_units": total,
                "status": "SEARCH"}
    survivors = 0
    for r in fragment_values:
        populated, _counts = exact_tail_gate(length, p, r)
        survivors += 1 if populated else 0
        checks += 1
    return {"class": cls, "in": total, "gate_tested": total,
            "survivors": survivors, "gate_fail": total - survivors,
            "baby_built": survivors > 0, "planned_units": survivors,
            "status": "SEARCH" if survivors else "COMPLETED_NULL"}


def synthetic_wif(i):
    """Deterministic synthetic (k, X, wif_string). Never printed."""
    digest = hashlib.sha256(b"seat313-synthetic-%d" % i).digest()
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
    return k, x, "".join(reversed(digits))


def checksum_valid(wif):
    v = 0
    for c in wif:
        v = v * 58 + B58.index(c)
    if v >= 256 ** 38:
        return False
    raw = v.to_bytes(38, "big")
    body, chk = raw[:-4], raw[-4:]
    return hashlib.sha256(hashlib.sha256(body).digest()).digest()[:4] == chk


def fragment_value(x, length, p):
    s = 52 - p - length
    return (x // 58 ** s) % 58 ** length


def encode_fragment(r, length):
    chars = []
    v = r
    for _ in range(length):
        chars.append(B58[v % 58])
        v //= 58
    assert v == 0
    return "".join(reversed(chars))


def main():
    global checks

    # 1. Classification table (39 checks).
    expected_counts = {36: (2, 8, 7), 40: (2, 4, 7), 44: (2, 0, 7)}
    for length, (n_prefix, n_ungated, n_tail) in expected_counts.items():
        seen = {"prefix": 0, "ungated": 0, "tail": 0}
        for p in range(52 - length + 1):
            seen[classify(length, p)] += 1
            checks += 1
        assert (seen["prefix"], seen["ungated"], seen["tail"]) == \
            (n_prefix, n_ungated, n_tail), "classification counts"
    assert classify(46, 6) == "out_of_spec"
    assert classify(36, 9) == "ungated" and classify(36, 10) == "tail"
    checks += 2

    # 2. Pricing identities, L=36 tail (21 checks): log2 M_cond =
    #    296 - (52-p)*log2(58) - log2(R) (216 width-1 rectangle),
    #    E = g * M_cond, inflation E/lambda ~ 2**clamp(32-5.858s).
    seat216 = {10: (0.0385, 49.965, 45.266), 11: (0.00450, 55.823, 48.030),
               12: (0.00392, 61.681, 53.685), 13: (0.00781, 66.539, 59.539),
               14: (0.01563, 71.397, 65.397), 15: (0.03125, 76.255, 71.255),
               16: (0.06250, 81.113, 77.113)}
    log2_lambda = 256.0 - 36 * LOG2_58
    for p, (g, log2_m_cond, log2_e) in sorted(seat216.items()):
        r_classes = 2 ** max(0, p - 12)
        formula_m = 296.0 - (52 - p) * LOG2_58 - math.log2(r_classes)
        assert abs(formula_m - log2_m_cond) < 0.01, "M_cond rectangle"
        assert abs(math.log2(g) + log2_m_cond - log2_e) < 0.01, "E=g*M_cond"
        s = 16 - p
        inflation = max(0.0, 32.0 - s * LOG2_58)
        assert abs((log2_e - log2_lambda) - inflation) < 0.25, "282 floor"
        checks += 3

    # 3. Cross-formulation gate proof + one-class/width-1 shape on
    #    random synthetic values (11 specs x 600 = 6,600 checks).
    rng = random.Random(313313)
    cross_specs = [(36, 10), (36, 11), (36, 12), (36, 13), (36, 14),
                   (36, 15), (36, 16), (40, 8), (40, 10), (40, 12),
                   (44, 8)]
    cross_pass = 0
    for length, p in cross_specs:
        for _ in range(600):
            r = rng.randrange(58 ** length)
            populated, counts = exact_tail_gate(length, p, r)
            assert bool(populated) == modular_gate(length, p, r), \
                "exact gate agrees with modular gate"
            assert len(populated) <= 1, "at most one populated class"
            assert all(c == 1 for c in counts), "width-1 intervals"
            cross_pass += 1 if populated else 0
            checks += 1

    # 4. Planted synthetic tail fragments (300 x 4 specs = 1,200
    #    checks) + full-WIF filter leg (600 checks).
    planted_specs = [(36, 10), (36, 16), (40, 12), (44, 8)]
    planted_pass = 0
    valid = mutant_valid = 0
    for i in range(300):
        k, x, wif = synthetic_wif(i)
        assert len(wif) == 52
        for length, p in planted_specs:
            r = fragment_value(x, length, p)
            populated, counts = exact_tail_gate(length, p, r)
            assert len(populated) == 1 and counts == (1,), \
                "planted fragment passes in exactly one class"
            block = x // 58 ** (52 - p)
            assert block % (2 ** max(0, p - 12)) == populated[0], \
                "populated class is the planted block class"
            s = 52 - p - length
            alpha = Fraction(r * 58 ** s - C0 - 2 ** 32 + 1, 2 ** 40)
            step = Fraction(58 ** (52 - p), 2 ** 40)
            width = Fraction(58 ** s + 2 ** 32 - 1, 2 ** 40)
            lo = ceil_frac(alpha + block * step)
            hi = ceil_frac(alpha + block * step + width) - 1
            assert lo <= k <= hi, "planted scalar in full superset"
            assert wif[p:p + length] == encode_fragment(r, length), \
                "fragment is the WIF substring"
            planted_pass += 1
            checks += 1
        valid += 1 if checksum_valid(wif) else 0
        last = B58[(B58.index(wif[-1]) + 1) % 58]
        mutant_valid += 1 if checksum_valid(wif[:-1] + last) else 0
        checks += 2
    assert planted_pass == 1200 and valid == 300 and mutant_valid == 0

    # 5. Random clean controls vs 205/216 gate rates (4 x 1,200).
    control_specs = [(36, 10, 15, 85), (36, 12, 0, 25),
                     (36, 16, 35, 125), (44, 8, 0, 25)]
    control_counts = []
    for length, p, lo_b, hi_b in control_specs:
        passed = 0
        for _ in range(1200):
            r = rng.randrange(58 ** length)
            populated, _counts = exact_tail_gate(length, p, r)
            assert len(populated) <= 1
            passed += 1 if populated else 0
            checks += 1
        assert lo_b <= passed <= hi_b, "control gate rate out of bounds"
        control_counts.append(passed)

    # 6. Pipeline accounting (<= 310 checks).
    mixed = [fragment_value(synthetic_wif(1000 + i)[1], 36, 16)
             for i in range(50)]
    mixed += [rng.randrange(58 ** 36) for _ in range(150)]
    out = process_placement(36, 16, mixed)
    assert out["gate_tested"] == 200 and 50 <= out["survivors"] <= 90
    assert out["baby_built"] and out["planned_units"] == out["survivors"]
    assert out["gate_fail"] == 200 - out["survivors"]
    assert out["status"] == "SEARCH"

    failing = None
    tries = 0
    while failing is None and tries < 100:
        cand = rng.randrange(58 ** 36)
        tries += 1
        if not exact_tail_gate(36, 12, cand)[0]:
            failing = cand
        checks += 1
    assert failing is not None, "gate-failing control found"
    out = process_placement(36, 12, [failing])
    assert out["survivors"] == 0 and not out["baby_built"]
    assert out["planned_units"] == 0 and out["status"] == "COMPLETED_NULL"

    out = process_placement(36, 8, [rng.randrange(58 ** 36)
                                    for _ in range(50)])
    assert out["class"] == "ungated" and out["gate_tested"] == 0
    assert out["survivors"] == 50 and out["status"] == "SEARCH"

    out = process_placement(36, 1, [rng.randrange(58 ** 36)
                                    for _ in range(10)])
    assert out["status"] == "PREFIX_REQUIRED" and not out["baby_built"]
    assert out["planned_units"] == 0 and out["gate_fail"] == 0

    out = process_placement(46, 6, [rng.randrange(58 ** 46)
                                    for _ in range(5)])
    assert out["status"] == "OUT_OF_SPEC_REQUIRED"
    assert not out["baby_built"] and out["gate_fail"] == 0

    assert checks <= CAP, "check cap"
    print("cross_pass=%d planted_pass=%d valid=%d mutant_valid=%d "
          "controls=%s checks=%d cap=%d hits=0"
          % (cross_pass, planted_pass, valid, mutant_valid,
             ",".join(str(c) for c in control_counts), checks, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
