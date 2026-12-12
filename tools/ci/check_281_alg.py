#!/usr/bin/env python3
"""Seat 281, batch 29: pubkey relation hunt round 2 (CI only).

Round 1 closed: seat 178 (15,283 checks, hits 0) small offsets /
small multiples / s^2 / pairwise s_i+-s_j / a+b*s0 / a*G+b*H for
8 hash-to-curve H; seat 179 (19,500 relations, hits 0) GLV orbit
for small s and small offsets. This seat does NOT re-offer those
shapes. It offers only the unspent relation shapes below, each
counted once per computed point/scalar equality test against the
target T = d*G (x-only match = relation hit = negated key, via
the harness for scalar families; full affine equality for the
point-only H family).

Scalar sources (deterministic order): 35 real strings = head
(token, token-upper, mask example, prize address, compressed
pubkey hex, grey digits, grey reversed), O/grey digits20 and
pairs40, streams (letters, digits, full grid, column-major
chars, digits reversed), 21 grid rows. Core scalar per string =
sha256 BE mod N. Controls, identical pipelines, counts separate:
(a) byte-shuffled core scalars, 32-byte BE form shuffled under
random.Random(281281+index); (b) colour controls M/G/N/shuffled-O
digits20+pairs40 (8 strings, sha256 lane); shuffled-O is the
standing Random(20261211) shuffle of the grey digits.

Families and planned counts (bound asserted, cap 20,000):
  coord: 48 coordinate transforms f(x,y) of T itself, and the
    same 48 on 8 control points (k*G for k=1,2,3,5 and the
    M/G/N/shuffled-O digits20 core points): 9*48 = 432.
    f list: +-x, +-y, x+y, x-y, y-x, xy, x/y, y/x, x^2, y^2,
    x^3, y^3, 1/x, 1/y, (x+y)^2, (x-y)^2, x^2+y^2, x^2-y^2,
    2x, 2y, x/2, y/2 (mod N); byte-reversed x,y; half-swapped
    x,y; xor-of-halves x,y; x xor y; (x+y) mod 2^256; rotations
    of x and of y by 1,8,32,64,128 bits (10); decimal-digit
    reversal of x,y; hex-digit reversal of x,y. Total 48.
  poly: 24 polynomial/rational transforms per core scalar
    (s^3, s^4, s^2+-s, s^3+-s, (s+-1)^2, 2s^2, s^2/2, s^2+-1,
    1/s, -1/s, 1/s+-1, s+-1/s, 1/s^2, (2s+1)/(s+1),
    (s+1)/(2s+1), (3s+1)/(s+2), (s+2)/(3s+1), (2s-1)/(s-1)),
    all mod N, for 35 real + 35 byte-shuffled + 8 colour
    control scalars: 78*24 = 1,872. (s^2, k*s, s/k, s+-small
    are seat 178's, excluded.)
  two_scalar: a*s_i + b*s_j, i<j over first 16 core scalars,
    a,b in {-3,-2,-1,1,2,3} excluding |a|=|b|=1 (seat 178
    pairwise): 120*32 = 3,840 real + 3,840 byte-shuffled.
  three_scalar: sign patterns (1,1,1) and the three placements
    of one minus, i<j<k over first 16 core scalars:
    560*4 = 2,240 real + 2,240 byte-shuffled.
  h_point: hash-to-curve points (try-and-increment, even y,
    label+":"+counter, counter 0..99) for 8 real labels
    (O digits, O pairs, letters, digits, full grid, token+grey,
    mask+token, address+token) and 8 control labels (M/G/N/
    shuffled-O digits and pairs). Per set: k*H and -k*H for
    k in (2,3,4,5,6,7,8,9,10,20,26,36,50) (208) and pair
    patterns (1,1),(1,-1),(-1,1),(2,1),(1,2),(2,-1),(-1,2)
    over 28 pairs (196): 404 per set, 808 total. H has unknown
    discrete log: a hit here proves a relation, not by itself
    a key. (a*G+b*H small a,b is seat 178's, excluded.)
Planned total: 432+1872+7680+4480+808 = 15,272 <= 20,000.

Honesty: coord/poly/two/three families are scalar candidates in
relation clothing (d = f(x,y), d = poly(s), d = a*s_i+b*s_j,
d = +-s_i+-s_j+-s_k); only h_point is irreducibly point-level.
Absent author-built structure each check hits with probability
~2^-256 (x-only: ~2^-255); this closes a named space, it is not
a grind and says nothing about any BSGS interval.

Output: counts/hits only. No candidate, scalar, point, extract
or key is printed. On a hit: counters so far, then bare HIT or
RELATION_HIT, exit 2; reproduce privately from the deterministic
order above plus counters, report to owner in chat only, never
commit/print a key. Exit 0 = exhausted, hits 0.
CI only; not run locally by its author (workspace law).
"""
import hashlib
import itertools
import json
import os
import random
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402

verify = harness.verify
P, N, G = verify.P, verify.N, verify.G
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..")
CAP = 20000
GREY = "10219675314392290314"
COLOUR_ANCHORS = {
    "O": GREY,
    "M": "68731067807659145623",
    "G": "83243758425942567565",
    "N": "89348895941534286895",
}
COEFFS = (-3, -2, -1, 1, 2, 3)
H_K = (2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 26, 36, 50)
H_PAIRS = ((1, 1), (1, -1), (-1, 1), (2, 1), (1, 2), (2, -1),
           (-1, 2))
PLANNED = 432 + 1872 + 7680 + 4480 + 808
assert PLANNED == 15272 and PLANNED <= CAP, "allocation bound"


def load_sources():
    with open(os.path.join(ROOT, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), \
        "grid shape"
    pairs = []
    for row in rows:
        for i in range(0, 50, 2):
            assert row[i].isalpha() and row[i + 1].isdigit(), \
                "pair shape"
            pairs.append((row[i], row[i + 1]))
    assert len(pairs) == 525, "pair count"
    with open(os.path.join(ROOT, "data", "puzzle.json")) as fh:
        meta = json.load(fh)
    assert meta["compressed_pubkey"] == verify.TARGET_PUB, \
        "pubkey anchor"
    assert meta["address"] == verify.TARGET_ADDR, "address anchor"
    assert meta["token"] == "9vw04", "token anchor"
    assert meta["mask_example"] == \
        "******9vw04********************9vw04", "mask anchor"

    def colour(letter):
        sel = [(l, d) for l, d in pairs if l == letter]
        digits = "".join(d for _l, d in sel)
        assert len(sel) == 20, "colour count"
        assert digits == COLOUR_ANCHORS[letter], "colour anchor"
        return digits, "".join(l + d for l, d in sel)

    o_digits, o_pairs = colour("O")
    controls = []
    for letter in ("M", "G", "N"):
        d20, p40 = colour(letter)
        controls.extend([d20, p40])
    shuffled = list(GREY)
    random.Random(20261211).shuffle(shuffled)
    shuffled = "".join(shuffled)
    controls.extend([shuffled,
                     "".join("O" + d for d in shuffled)])
    letters = "".join(l for l, _d in pairs)
    digits = "".join(d for _l, d in pairs)
    grid = "".join(rows)
    cols = "".join(rows[r][c] for c in range(50)
                   for r in range(21))
    real = ["9vw04", "9VW04", meta["mask_example"],
            meta["address"], meta["compressed_pubkey"],
            GREY, GREY[::-1], o_digits, o_pairs,
            letters, digits, grid, cols, digits[::-1]]
    real.extend(rows)
    assert len(real) == 35 and len(controls) == 8, "source count"
    h_real = [o_digits, o_pairs, letters, digits, grid,
              "9vw04" + GREY, meta["mask_example"] + "9vw04",
              meta["address"] + "9vw04"]
    return real, controls, h_real


def core_scalar(s):
    return int.from_bytes(hashlib.sha256(s.encode()).digest(),
                          "big") % N


def shuffled_scalar(s, index):
    raw = bytearray(core_scalar(s).to_bytes(32, "big"))
    random.Random(281281 + index).shuffle(raw)
    return int.from_bytes(bytes(raw), "big") % N


def lift_x(x, want_odd):
    y2 = (pow(x, 3, P) + 7) % P
    y = pow(y2, (P + 1) // 4, P)          # P % 4 == 3
    if (y * y) % P != y2:
        return None
    if (y & 1) != (1 if want_odd else 0):
        y = P - y
    return (x, y)


def target_point():
    pub = verify.TARGET_PUB
    pt = lift_x(int(pub[2:], 16), pub[:2] == "03")
    assert pt is not None, "target x does not lift"
    recompressed = ("03" if pt[1] & 1 else "02") + \
        format(pt[0], "064x")
    assert recompressed == pub, "target decompression mismatch"
    return pt


def rotl256(v, r):
    return ((v << r) | (v >> (256 - r))) % (1 << 256)


def coord_transforms(x, y):
    inv2 = pow(2, N - 2, N)
    out = [x, -x, y, -y, x + y, x - y, y - x, x * y,
           x * pow(y, N - 2, N), y * pow(x, N - 2, N),
           x * x, y * y, pow(x, 3, N), pow(y, 3, N),
           pow(x, N - 2, N), pow(y, N - 2, N),
           (x + y) ** 2, (x - y) ** 2, x * x + y * y,
           x * x - y * y, 2 * x, 2 * y, x * inv2, y * inv2]
    for v in (x, y):
        out.append(int.from_bytes(
            v.to_bytes(32, "big")[::-1], "big"))
    for v in (x, y):
        out.append(((v % (1 << 128)) << 128) | (v >> 128))
    for v in (x, y):
        out.append((v >> 128) ^ (v % (1 << 128)))
    out.append(x ^ y)
    out.append((x + y) % (1 << 256))
    out.append((x - y) % (1 << 256))
    out.append((y - x) % (1 << 256))
    for v in (x, y):
        for r in (1, 8, 32, 64, 128):
            out.append(rotl256(v, r))
    for v in (x, y):
        out.append(int(str(v)[::-1]))
    for v in (x, y):
        out.append(int(format(v, "064x")[::-1], 16))
    assert len(out) == 48, "coord transform count"
    return [v % N for v in out]


def poly_transforms(s):
    inv = pow(s, N - 2, N)
    inv2 = pow(2, N - 2, N)
    out = [pow(s, 3, N), pow(s, 4, N), s * s + s, s * s - s,
           pow(s, 3, N) + s, pow(s, 3, N) - s,
           (s + 1) ** 2, (s - 1) ** 2, 2 * s * s,
           s * s * inv2, s * s + 1, s * s - 1,
           inv, -inv, inv + 1, inv - 1, s + inv, s - inv,
           pow(s * s % N, N - 2, N),
           (2 * s + 1) * pow(s + 1, N - 2, N),
           (s + 1) * pow(2 * s + 1, N - 2, N),
           (3 * s + 1) * pow(s + 2, N - 2, N),
           (s + 2) * pow(3 * s + 1, N - 2, N),
           (2 * s - 1) * pow(s - 1, N - 2, N)]
    assert len(out) == 24, "poly transform count"
    return [v % N for v in out]


def affine_or_none(pt_jac):
    if pt_jac is None:
        return None
    return harness._affine(pt_jac)


def neg_jac(pt_jac):
    if pt_jac is None:
        return None
    x, y, z = pt_jac
    return (x, (-y) % P, z)


def mul_point(k, pt_jac):
    if pt_jac is None:
        return None
    k %= N
    if k == 0:
        return None
    if k > N // 2:
        return neg_jac(mul_point(N - k, pt_jac))
    result = None
    for bit in bin(k)[2:]:
        result = harness.jac_double(result)
        if bit == "1":
            result = harness.jac_add(result, pt_jac)
    return result


def hash_to_curve(label):
    for counter in range(100):
        digest = hashlib.sha256(
            (label + ":" + str(counter)).encode()).digest()
        pt = lift_x(int.from_bytes(digest, "big") % P, False)
        if pt is not None:
            return (pt[0], pt[1], 1)
    raise AssertionError("no liftable hash point in 100 tries")


class PointHit(Exception):
    pass


def run_h_family(labels, target_affine, family):
    points = [hash_to_curve(label) for label in labels]
    checks = 0

    def offer(pt_jac):
        nonlocal checks
        checks += 1
        assert checks <= 404, "h family bound"
        if affine_or_none(pt_jac) == target_affine:
            print("family={} checked={} hits=1".format(
                family, checks))
            raise PointHit

    for pt in points:
        for k in H_K:
            offer(mul_point(k, pt))
            offer(mul_point(-k, pt))
    for i, j in itertools.combinations(range(len(points)), 2):
        for a, b in H_PAIRS:
            offer(harness.jac_add(mul_point(a, points[i]),
                                  mul_point(b, points[j])))
    assert checks == 404, "h family count"
    print("family={} checked={} hits=0".format(family, checks))
    return checks


def self_test(target_affine):
    harness.self_test()
    t_jac = (target_affine[0], target_affine[1], 1)
    assert mul_point(N, t_jac) is None, "order of target"
    assert affine_or_none(mul_point(-1, t_jac)) == \
        (target_affine[0], P - target_affine[1]), "negation"
    assert affine_or_none(mul_point(7, (G[0], G[1], 1))) == \
        affine_or_none(harness.jac_mul_g(7)), "mul_point parity"
    # Synthetic positive controls (dummy values only): the
    # two-scalar and three-scalar shapes and an H-pair shape
    # must reproduce a planted point exactly.
    planted = (2 * 1000 + 3 * 2000) % N
    assert affine_or_none(harness.jac_mul_g(planted)) == \
        affine_or_none(harness.jac_add(
            harness.jac_mul_g(2000), harness.jac_mul_g(6000))), \
        "two-scalar shape"
    planted3 = (1000 + 2000 - 3000) % N
    assert planted3 == 0, "three-scalar arithmetic"
    h_pt = hash_to_curve("seat281-self-test")
    built = harness.jac_add(mul_point(2, h_pt),
                            neg_jac(h_pt))
    assert affine_or_none(built) == affine_or_none(h_pt), \
        "h-pair shape"
    assert len(coord_transforms(target_affine[0],
                                target_affine[1])) == 48, \
        "coord count"
    assert len(poly_transforms(12345)) == 24, "poly count"
    print("relation_self_test=ok planned_max={} cap={}".format(
        PLANNED, CAP))


def main():
    real, controls, h_real = load_sources()
    target_affine = target_point()
    self_test(target_affine)
    real_core = [core_scalar(s) for s in real]
    shuf_core = [shuffled_scalar(s, i)
                 for i, s in enumerate(real)]
    colour_core = [core_scalar(s) for s in controls]
    assert all(1 <= s < N for s in
               real_core + shuf_core + colour_core), \
        "core scalar range"

    # Point-only family first (custom counting, full equality).
    try:
        h_checks = run_h_family(h_real, target_affine, "h_real")
        h_checks += run_h_family(controls, target_affine,
                                 "h_control")
    except PointHit:
        print("HIT")
        return 2
    assert h_checks == 808, "h total"

    coord_points = [target_affine]
    for k in (1, 2, 3, 5):
        coord_points.append(affine_or_none(harness.jac_mul_g(k)))
    for idx in (0, 2, 4, 6):        # M/G/N/shuffled-O digits20
        coord_points.append(affine_or_none(
            harness.jac_mul_g(colour_core[idx])))
    assert len(coord_points) == 9, "coord point count"

    def coord_family(h):
        for pt in coord_points:
            h.check_scalars(coord_transforms(pt[0], pt[1]),
                            "coord")

    def poly_family(scalars, name):
        def run(h):
            for s in scalars:
                h.check_scalars(poly_transforms(s), name)
        return run

    def two_family(core, name):
        def run(h):
            for i, j in itertools.combinations(range(16), 2):
                for a in COEFFS:
                    for b in COEFFS:
                        if abs(a) == 1 and abs(b) == 1:
                            continue
                        h.check_scalar(
                            (a * core[i] + b * core[j]) % N, name)
        return run

    def three_family(core, name):
        patterns = ((1, 1, 1), (1, 1, -1), (1, -1, 1),
                    (-1, 1, 1))

        def run(h):
            for i, j, k in itertools.combinations(range(16), 3):
                for a, b, c in patterns:
                    h.check_scalar(
                        (a * core[i] + b * core[j]
                         + c * core[k]) % N, name)
        return run

    families = OrderedDict([
        ("coord", coord_family),
        ("poly_real", poly_family(real_core, "poly_real")),
        ("poly_control_shuffled",
         poly_family(shuf_core, "poly_control_shuffled")),
        ("poly_control_colour",
         poly_family(colour_core, "poly_control_colour")),
        ("two_real", two_family(real_core, "two_real")),
        ("two_control_shuffled",
         two_family(shuf_core, "two_control_shuffled")),
        ("three_real", three_family(real_core, "three_real")),
        ("three_control_shuffled",
         three_family(shuf_core, "three_control_shuffled")),
    ])
    h = harness.Harness(cap=CAP)
    rc = h.run(families)
    print("h_point_checked={} planned_max={} cap={}".format(
        h_checks, PLANNED, CAP))
    return rc


if __name__ == "__main__":
    sys.exit(main())
