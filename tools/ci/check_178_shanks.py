#!/usr/bin/env python3
"""Seat 178, batch 18, Round 2: pubkey arithmetic relation hunt.

Pre-registration: agents/ROSTER2.md batch 18 agent 178 (point
additions of grid-derived scalars vs target, cap 20,000). Oracle is
FULL point equality (affine x and y, infinity included), never
x-only. Target T is the decompressed published compressed pubkey
(public). Grey digits 10219675314392290314.

Scalar sources (exact, generation order = priority order):
  Head strings: token, token-upper, mask example, prize address,
    compressed pubkey hex, grey digits, grey digits reversed.
  Extracts (20): grey-map cursor walks over pools letters(525),
    digits(525), pairs(525), full-grid-chars(1050), base 0/1,
    digit order as-listed / stably sorted (16); next-matching-digit
    scans forward/backward taking letter / taking pair (4).
    Cursor rule: start 0, cursor = (cursor + v + base) mod pool_len,
    take pool[cursor], for each grey digit v in order.
  Special-class strings for L in O,M,G,N: digit sequence, pair
    concatenation, pair indices comma-joined, pair indices
    zero-padded-3 concatenated; plus O rows and O cols comma-joined.
  Streams: letters, digits, full grid, columns, and the first three
    reversed. Then the 21 grid rows.
  Direct numeric scalars: grey integer, grey-reversed integer, the
    ten two-digit grey chunks, M/G/N digit-sequence integers,
    all-digits integer mod N, special-class pair-index sums and
    digit sums.
  String-to-scalar lanes per string, in order: sha256 BE,
    sha256d BE, sha1 BE, md5 BE, sha256(reversed string),
    sha256(lowercase string), utf8 BE mod N, utf8 LE mod N, plus
    decimal mod N iff all-digit, hex mod N iff all-hex len>=8.
  Scalars are deduped in generation order; at most MAX_SCALARS=720
  are used (truncation, if any, drops lowest-priority tail and is
  counted). Core scalars = sha256-lane scalar of each source string
  in order (diverse subset), first 48 for pairwise, first 8 as
  named base scalars.

Relations (each bullet item = one counted point-equality check;
a set-membership test counts once per computed point, however many
named points the set holds -- declared counting rule):
  Per scalar s, P = s*G (13 checks):
    T-P in SmallSet;  T+P in SmallSet;
    k*P == T for k in (2,3,5,9,10,20,26,50)   [8 checks];
    P in {k*T : k in same set}                 [1 check];
    s*T in SmallSet;  (s^2 mod N)*G == T.
  SmallSet = {infinity} U {m*G, -m*G : m in (1,2,3,4,5,6,7,8,9,10,
    12,20,21,25,26,36,50,51,52,100,525,1050)} (45 named points).
  Pairwise core (48 scalars, i<j): P_i+P_j == T; P_i-P_j == T;
    P_j-P_i == T (3*1128 = 3384 checks).
  a*G + b*H == T: H over 8 named hash-to-curve points (try-and-
    increment: x = sha256(label + ":" + counter) for counter 0..9,
    first liftable x, even y; labels are the head strings token,
    grey, mask, address, pubkey, full grid, letters, digits);
    a over A = (0,1,2,3,5,9,10,20,21,26,36,50,52) plus grey chunks
    (96,75,31,43,92,29,14) [20 values]; b over (-2,-1,1,2,3,5,9,20)
    [8 values]. 8*20*8 = 1280 checks. H has unknown discrete log,
    so a hit here is a relation, not by itself a private key.
  a*G + b*(s0*G) == T: s0 over first 8 core scalars, a over A,
    b over (-2,2,3,5,9,20) (b=+-1 excluded: already covered by the
    per-scalar T-/+P relations). 8*20*6 = 960 checks.
  Controls: byte-shuffled core scalars -- for each of the first 160
    used scalars, shuffle its 32-byte big-endian form with
    random.Random(20261211 + index), interpret BE mod N, run the
    identical 13 per-scalar relations. 160*13 = 2080 checks,
    counted separately, never merged into the real total.

Upper bound: 720*13 + 3384 + 1280 + 960 + 2080 = 17064 <= 20000.
Any truncated-by-cap check is a bug, asserted, never a result.

Honesty note: most relations above are algebraically equivalent to
scalar candidates (d = s+m, m-s, k*s, s/k, s_i+-s_j, a+b*s0, m/s,
s^2). The genuinely point-only parts are a*G+b*H with unknown-DL H
and s*T in SmallSet read as a point relation. Absent author-built
structure every check hits with probability ~2^-256; this seat
closes the named-relation space, it is not a grind.

Output discipline: counts only. Scalars, extracts, points and
relation identities are never printed. On any hit: print the total
check count so far, then a bare "HIT", exit 2; reproduce privately
from the deterministic order above plus that count, report to the
owner in chat only, never commit/print a key. Exit 0 = exhausted.
CI only; not run locally by its author.
"""
import hashlib
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402

verify = harness.verify
P, N, G = verify.P, verify.N, verify.G
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
CAP = 20000
MAX_SCALARS = 720
CORE_PAIRWISE = 48
CORE_BASE = 8
CONTROL_SCALARS = 160
GREY = "10219675314392290314"
SMALL_M = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 20, 21, 25, 26, 36,
           50, 51, 52, 100, 525, 1050)
K_SET = (2, 3, 5, 9, 10, 20, 26, 50)
A_SET = (0, 1, 2, 3, 5, 9, 10, 20, 21, 26, 36, 50, 52,
         96, 75, 31, 43, 92, 29, 14)
B_SET_H = (-2, -1, 1, 2, 3, 5, 9, 20)
B_SET_S = (-2, 2, 3, 5, 9, 20)
PER_SCALAR = 13
PLANNED_MAX = (MAX_SCALARS * PER_SCALAR
               + 3 * (CORE_PAIRWISE * (CORE_PAIRWISE - 1) // 2)
               + 8 * len(A_SET) * len(B_SET_H)
               + CORE_BASE * len(A_SET) * len(B_SET_S)
               + CONTROL_SCALARS * PER_SCALAR)
assert PLANNED_MAX == 17064 and PLANNED_MAX <= CAP, "allocation bound"


class HitFound(Exception):
    """Internal control flow: stop at the first relation hit."""


class Checker:
    """Counts point-equality checks; raises HitFound on a hit."""

    def __init__(self):
        self.checks = 0
        self.family_checks = {}

    def _tick(self, family):
        self.checks += 1
        self.family_checks[family] = self.family_checks.get(family, 0) + 1
        assert self.checks <= CAP, "cap exceeded: allocation bug"

    def eq_target(self, pt_jac, target_affine, family):
        self._tick(family)
        if affine_or_none(pt_jac) == target_affine:
            raise HitFound

    def in_set(self, pt_jac, point_set, family):
        self._tick(family)
        if affine_or_none(pt_jac) in point_set:
            raise HitFound

    def affine_in_set(self, pt_affine, point_set, family):
        self._tick(family)
        if pt_affine in point_set:
            raise HitFound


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
    """k * pt_jac (Jacobian), k any integer; None is infinity."""
    if pt_jac is None:
        return None
    k %= N
    if k == 0:
        return None
    result = None
    for bit in bin(k)[2:]:
        result = harness.jac_double(result)
        if bit == "1":
            result = harness.jac_add(result, pt_jac)
    return result


def lift_x(x, want_odd):
    """Point with this x and chosen y parity, or None if not on curve."""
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
    recompressed = ("03" if pt[1] & 1 else "02") + format(pt[0], "064x")
    assert recompressed == pub, "target decompression mismatch"
    return pt


def hash_to_curve(label):
    """Try-and-increment, counter 0..9, even y. Named point H."""
    for counter in range(10):
        digest = hashlib.sha256(
            (label + ":" + str(counter)).encode()).digest()
        pt = lift_x(int.from_bytes(digest, "big") % P, False)
        if pt is not None:
            return (pt[0], pt[1], 1)
    raise AssertionError("no liftable hash point in 10 tries")


def self_test(target_affine):
    harness.self_test()
    t_jac = (target_affine[0], target_affine[1], 1)
    # Generic point multiplication agrees with generator multiplication.
    assert affine_or_none(mul_point(7, (G[0], G[1], 1))) == \
        affine_or_none(harness.jac_mul_g(7)), "mul_point parity"
    assert mul_point(N, t_jac) is None, "order of target"
    assert affine_or_none(mul_point(-1, t_jac)) == \
        (target_affine[0], P - target_affine[1]), "negation"
    # Synthetic positive control: T_syn = (1000+3)*G must be found by
    # the T-P in SmallSet relation shape, and a*G+b*H construction
    # must reproduce itself. Dummy values only, not candidates.
    small = small_point_set()
    t_syn = harness.jac_mul_g(1003)
    diff = harness.jac_add(t_syn, neg_jac(harness.jac_mul_g(1000)))
    assert affine_or_none(diff) in small, "synthetic T-P relation"
    h_pt = hash_to_curve("seat178-self-test")
    built = harness.jac_add(harness.jac_mul_g(5), mul_point(3, h_pt))
    rebuilt = harness.jac_add(mul_point(3, h_pt), harness.jac_mul_g(5))
    assert affine_or_none(built) == affine_or_none(rebuilt), "aG+bH shape"
    assert len(small) == 1 + 2 * len(SMALL_M), "small set size"
    print("relation_self_test=ok planned_max={} cap={}".format(
        PLANNED_MAX, CAP))


def small_point_set():
    points = {None}
    for m in SMALL_M:
        pt = affine_or_none(harness.jac_mul_g(m))
        points.add(pt)
        points.add((pt[0], P - pt[1]))
    return points


def source_data():
    rows = [ln.rstrip("\n") for ln in
            open(os.path.join(ROOT, "data", "grid.txt"))]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), "grid shape"
    pairs = [(rows[r][2 * c], rows[r][2 * c + 1], r, c)
             for r in range(21) for c in range(25)]
    assert len(pairs) == 525, "pair count"
    letters = "".join(p[0] for p in pairs)
    digits = "".join(p[1] for p in pairs)
    full = "".join(rows)
    cols = "".join(rows[r][c] for c in range(50) for r in range(21))
    special = {}
    for letter in "OMGN":
        mine = [(i, p) for i, p in enumerate(pairs) if p[0] == letter]
        special[letter] = mine
    grey_seq = "".join(p[1] for _i, p in special["O"])
    assert grey_seq == GREY, "grey digit sequence mismatch"
    return rows, pairs, letters, digits, full, cols, special


def extracts(pairs, letters, digits, full):
    pair_strs = [p[0] + p[1] for p in pairs]
    pools = (letters, digits, pair_strs, full)
    grey_vals = [int(c) for c in GREY]
    out = []
    for pool in pools:
        for base in (0, 1):
            for vals in (grey_vals, sorted(grey_vals)):
                cursor = 0
                taken = []
                for v in vals:
                    cursor = (cursor + v + base) % len(pool)
                    taken.append(pool[cursor])
                out.append("".join(taken))
    # Next-matching-digit scans: forward/backward, take letter/pair.
    for step in (1, -1):
        for take_pair in (False, True):
            cursor = 0 if step == 1 else len(pairs) - 1
            taken = []
            for v in grey_vals:
                while int(pairs[cursor][1]) != v:
                    cursor = (cursor + step) % len(pairs)
                taken.append(pairs[cursor][0] + pairs[cursor][1]
                             if take_pair else pairs[cursor][0])
                cursor = (cursor + step) % len(pairs)
            out.append("".join(taken))
    assert len(out) == 20, "extract count"
    return out


def source_strings(rows, pairs, letters, digits, full, cols, special):
    head = ["9vw04", "9VW04", "******9vw04********************9vw04",
            verify.TARGET_ADDR, verify.TARGET_PUB, GREY, GREY[::-1]]
    strings = list(head)
    strings.extend(extracts(pairs, letters, digits, full))
    for letter in "OMGN":
        mine = special[letter]
        strings.append("".join(p[1] for _i, p in mine))
        strings.append("".join(p[0] + p[1] for _i, p in mine))
        strings.append(",".join(str(i) for i, _p in mine))
        strings.append("".join(format(i, "03d") for i, _p in mine))
    strings.append(",".join(str(p[2]) for _i, p in special["O"]))
    strings.append(",".join(str(p[3]) for _i, p in special["O"]))
    strings.extend([letters, digits, full, cols,
                    letters[::-1], digits[::-1], full[::-1]])
    strings.extend(rows)
    # Dedupe strings, keep first occurrence (priority order).
    return list(dict.fromkeys(strings))


def lanes_for(s):
    raw = s.encode()
    out = [
        int.from_bytes(hashlib.sha256(raw).digest(), "big"),
        int.from_bytes(hashlib.sha256(
            hashlib.sha256(raw).digest()).digest(), "big"),
        int.from_bytes(hashlib.sha1(raw).digest(), "big"),
        int.from_bytes(hashlib.md5(raw).digest(), "big"),
        int.from_bytes(hashlib.sha256(s[::-1].encode()).digest(), "big"),
        int.from_bytes(hashlib.sha256(s.lower().encode()).digest(), "big"),
        int.from_bytes(raw, "big") % N,
        int.from_bytes(raw, "little") % N,
    ]
    if s.isdigit():
        out.append(int(s) % N)
    if len(s) >= 8 and all(c in "0123456789abcdefABCDEF" for c in s):
        out.append(int(s, 16) % N)
    return out


def numeric_scalars(digits, special):
    out = [int(GREY), int(GREY[::-1])]
    out.extend(int(GREY[i:i + 2]) for i in range(0, 20, 2))
    for letter in "MGN":
        out.append(int("".join(p[1] for _i, p in special[letter])))
    out.append(int(digits) % N)
    for letter in "OMGN":
        mine = special[letter]
        out.append(sum(i for i, _p in mine))
        out.append(sum(int(p[1]) for _i, p in mine))
    return out


def collect_scalars(strings, digits, special):
    seen = set()
    scalars = []
    core = []
    generated = duplicates = invalid = 0

    def offer(value):
        nonlocal generated, duplicates, invalid
        generated += 1
        if not 1 <= value < N:
            invalid += 1
            return None
        if value in seen:
            duplicates += 1
            return None
        seen.add(value)
        scalars.append(value)
        return value

    for s in strings:
        lane_values = lanes_for(s)
        for lane_index, value in enumerate(lane_values):
            kept = offer(value)
            if lane_index == 0 and kept is not None:
                core.append(kept)
    for value in numeric_scalars(digits, special):
        offer(value)
    truncated = max(0, len(scalars) - MAX_SCALARS)
    used = scalars[:MAX_SCALARS]
    print("source_strings={} scalars_generated={} duplicates={} "
          "invalid={} scalars_used={} truncated_by_design={} "
          "core={}".format(len(strings), generated, duplicates, invalid,
                           len(used), truncated, len(core)))
    assert len(core) >= CORE_PAIRWISE, "core too small"
    return used, core


def per_scalar_relations(checker, s, t_jac, t_affine, small, k_target,
                         family):
    p_jac = harness.jac_mul_g(s)
    p_affine = affine_or_none(p_jac)
    checker.in_set(harness.jac_add(t_jac, neg_jac(p_jac)), small, family)
    checker.in_set(harness.jac_add(t_jac, p_jac), small, family)
    for k in K_SET:
        checker.eq_target(mul_point(k, p_jac), t_affine, family)
    checker.affine_in_set(p_affine, k_target, family)
    checker.in_set(mul_point(s, t_jac), small, family)
    checker.eq_target(harness.jac_mul_g((s * s) % N), t_affine, family)


def main():
    rows, pairs, letters, digits, full, cols, special = source_data()
    t_affine = target_point()
    t_jac = (t_affine[0], t_affine[1], 1)
    self_test(t_affine)
    strings = source_strings(rows, pairs, letters, digits, full, cols,
                             special)
    scalars, core = collect_scalars(strings, digits, special)
    small = small_point_set()
    k_target = {affine_or_none(mul_point(k, t_jac)) for k in K_SET}
    checker = Checker()
    try:
        for s in scalars:
            per_scalar_relations(checker, s, t_jac, t_affine, small,
                                 k_target, "real_per_scalar")
        core_pts = [harness.jac_mul_g(s) for s in core[:CORE_PAIRWISE]]
        for i in range(len(core_pts)):
            for j in range(i + 1, len(core_pts)):
                checker.eq_target(
                    harness.jac_add(core_pts[i], core_pts[j]),
                    t_affine, "real_pairwise")
                checker.eq_target(
                    harness.jac_add(core_pts[i], neg_jac(core_pts[j])),
                    t_affine, "real_pairwise")
                checker.eq_target(
                    harness.jac_add(core_pts[j], neg_jac(core_pts[i])),
                    t_affine, "real_pairwise")
        a_pts = {a: (harness.jac_mul_g(a) if a else None) for a in A_SET}
        h_labels = ["9vw04", GREY,
                    "******9vw04********************9vw04",
                    verify.TARGET_ADDR, verify.TARGET_PUB,
                    full, letters, digits]
        for label in h_labels:
            h_pt = hash_to_curve(label)
            for b in B_SET_H:
                b_h = mul_point(b, h_pt)
                for a in A_SET:
                    checker.eq_target(harness.jac_add(a_pts[a], b_h),
                                      t_affine, "real_aG_bH")
        for s0 in core[:CORE_BASE]:
            base_pt = harness.jac_mul_g(s0)
            for b in B_SET_S:
                b_base = mul_point(b, base_pt)
                for a in A_SET:
                    checker.eq_target(harness.jac_add(a_pts[a], b_base),
                                      t_affine, "real_aG_bsG")
        control_used = 0
        for index, s in enumerate(scalars[:CONTROL_SCALARS]):
            raw = bytearray(s.to_bytes(32, "big"))
            random.Random(20261211 + index).shuffle(raw)
            shuffled = int.from_bytes(bytes(raw), "big") % N
            if shuffled == 0:
                shuffled = 1
            control_used += 1
            per_scalar_relations(checker, shuffled, t_jac, t_affine,
                                 small, k_target, "control_shuffled")
    except HitFound:
        print("checks_so_far={}".format(checker.checks))
        print("HIT")
        return 2
    for family in ("real_per_scalar", "real_pairwise", "real_aG_bH",
                   "real_aG_bsG", "control_shuffled"):
        print("family={} checks={} hits=0".format(
            family, checker.family_checks.get(family, 0)))
    real = checker.checks - checker.family_checks.get(
        "control_shuffled", 0)
    print("total checks={} real_checks={} control_checks={} "
          "control_scalars={} hits=0 cap={}".format(
              checker.checks, real,
              checker.family_checks.get("control_shuffled", 0),
              control_used, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
