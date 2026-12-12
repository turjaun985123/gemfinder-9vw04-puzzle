"""Seat 314: synthetic planted-fragment recovery re-proof under the
proposed re-frozen MITM spec (seat 210 as amended by seats 289/296).

SYNTHETIC ONLY. Every scalar, WIF-like string, fragment and target
point is planted from a public label in this file. Recovering one is
a pipeline proof, never a real hit: hits=0 in every printed line,
and no planted key, fragment, candidate, WIF or pubkey is ever
printed, logged, or put in an assertion message. Counts only.
Hard cap 20,000 synthetic checks. Not run locally by its author;
CI is the judge.

What changed vs the seat-201/206 untiled proof, and is re-proved
here as one integrated pipeline (seat 296 gate G7, synthetic leg):

  * inclusive-grid baby set {i0*step_r + j0 : 0<=i0<=U, 0<=j0<=V}
    (the boundary row/column is load-bearing, seat 289 section 1);
  * diagonal giant centres pairing a south-west block (minus
    branch) with the north-east block (plus branch), plus top-row
    (minus-only) and bottom-row (plus-only) centres, with exact
    planned-centre accounting: completed must equal planned;
  * classification by rectangle membership, not by sign: verified
    + in-rectangle = HIT-class, verified + out-of-rectangle =
    RELATION-class. A minus-branch in-rectangle recovery is
    therefore HIT-class, which the untiled wording got wrong.

Legs: (1) real-size geometry at p=2,5,8,9 (extraction + interval
geometry only, no search at real size); (2) end-to-end true-fragment
recovery at reduced 80-bit size, p=3 (R=2) and p=4 (R=4), through
fragment value + placement + synthetic target point only;
(3) branch-position recovery on a reduced 72-bit geometry
(minus / plus / top / bottom / boundary / corner, constructed
offsets, fragment filter diagnostic only) plus a scalar-side
block-coverage assertion for every block; (4) negative control
(wrong target, completed == planned centres, recovers nothing);
(5) out-of-rectangle relation leg; (6) re-frozen pricing asserts.
"""
import hashlib
import math
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402
import verify  # noqa: E402  (path inserted by harness)

CAP = 20000
checks = 0

# Reduced WIF-like encodings mirror 0x80 || k || 0x01 || chk with an
# 8-bit checksum (first byte of double-SHA256 of the body), so
# X = C0 + k*2**16 + chk. 80-bit: 18 chars. 72-bit: 17 chars.
RED_SHIFT = 16
RED_CHK_RANGE = 256
PARAMS_80 = {"bits": 80, "bytes": 10, "total": 18, "length": 10}
PARAMS_72 = {"bits": 72, "bytes": 9, "total": 17, "length": 9}

# Real compressed WIF parameters (seat 190 section 1).
REAL_SHIFT = 40
REAL_CHK_RANGE = 2 ** 32
REAL_C0 = 0x80 * 2 ** 296 + 2 ** 32
REAL_T = 52
REAL_L = 36


def bump(n=1):
    global checks
    checks += n
    assert checks <= CAP, "synthetic check cap exceeded"


def ceil_frac(x):
    return -((-x.numerator) // x.denominator)


def ceil_div(a, b):
    return -((-a) // b)


def c0_of(params):
    return 0x80 * 2 ** (params["bits"] + RED_SHIFT) + 2 ** 8


def synthetic_scalar(label, bits):
    """Planted scalar from a public label. Planting side only."""
    digest = hashlib.sha256(label.encode()).digest()
    k = int.from_bytes(digest, "big") >> (256 - bits)
    return k if k >= 2 else k + 2


def b58encode_int(x, length):
    chars = []
    while x:
        x, rem = divmod(x, 58)
        chars.append(verify.B58[rem])
    s = "".join(reversed(chars)) or verify.B58[0]
    assert len(s) <= length, "encoded length bound"
    return verify.B58[0] * (length - len(s)) + s


def fragment_value(s, p, length):
    r = 0
    for c in s[p:p + length]:
        assert c in verify.B58, "fragment charset"
        r = r * 58 + verify.B58.index(c)
    return r


def reduced_wif(k, params):
    assert 1 <= k < 2 ** params["bits"], "reduced scalar range"
    body = b"\x80" + k.to_bytes(params["bytes"], "big") + b"\x01"
    chk = hashlib.sha256(hashlib.sha256(body).digest()).digest()[0]
    x = int.from_bytes(body + bytes([chk]), "big")
    assert x == c0_of(params) + k * 2 ** RED_SHIFT + chk, "X layout"
    return b58encode_int(x, params["total"])


def fragment_matches(k, r, p, params):
    """True-checksum fragment filter (diagnostic; never gates a
    pubkey-exact recovery, seats 179/206)."""
    if not 1 <= k < 2 ** params["bits"]:
        return False
    s = reduced_wif(k, params)
    return fragment_value(s, p, params["length"]) == r


def geometry(r, p, length, total, c0, shift, chk_range, k_max):
    """Free-checksum interval union for fragment value r (seat 190
    section 1, generalised as in seat 206). Per residue class c,
    interval starts are a_c + i'*(R*D) and every interval holds
    `width` integers before scalar-range clipping."""
    s = total - p - length
    assert s >= 1, "trailing chars present"
    alpha = Fraction(r * 58 ** s - c0 - chk_range + 1, 2 ** shift)
    step = Fraction(58 ** (length + s), 2 ** shift)
    width_frac = Fraction(58 ** s + chk_range - 1, 2 ** shift)
    residue = step.denominator
    assert residue == 2 ** max(0, shift - (length + s)), "R formula"
    x_min = c0 + 2 ** shift
    x_max = c0 + k_max * 2 ** shift + chk_range - 1
    i_min = x_min // 58 ** (length + s)
    i_max = x_max // 58 ** (length + s)
    classes = []
    for c in range(residue):
        i_first = i_min + ((c - i_min) % residue)
        if i_first > i_max:
            continue
        count_i = (i_max - i_first) // residue + 1
        a_c = ceil_frac(alpha + i_first * step)
        width = ceil_frac(alpha + i_first * step + width_frac) - a_c
        assert width > 0, "interval width positive"
        classes.append({"a": a_c, "count_i": count_i, "width": width})
    assert classes, "at least one residue class"
    return {
        "s": s, "alpha": alpha, "step": step,
        "width_frac": width_frac, "R": residue,
        "step_r": int(residue * step), "classes": classes,
        "intervals": sum(cl["count_i"] for cl in classes),
        "width_max": max(cl["width"] for cl in classes),
    }


def neg_jac(pt):
    if pt is None:
        return None
    return (pt[0], (-pt[1]) % harness.P, pt[2])


class TiledSolver:
    """Negation-tiling MITM over one fragment geometry.

    Baby table is built once (inclusive grid, x-only keys, duplicate
    x retained as a list) and shared across residue classes and
    across solve() calls; the class base a_c and the centre offset
    enter on the giant side. Planned centres are exact integer
    accounting per class: ceil(A/2)*(C+1), A = ceil(count_i/U),
    C = ceil(width/V)."""

    def __init__(self, geom):
        self.geom = geom
        self.step_r = geom["step_r"]
        max_i = max(cl["count_i"] for cl in geom["classes"])
        self.u = max(1, math.isqrt(max_i))
        self.v = max(1, math.isqrt(geom["width_max"]))
        self.planned = 0
        for cl in geom["classes"]:
            a_blk = ceil_div(cl["count_i"], self.u)
            c_blk = ceil_div(cl["width"], self.v)
            cl["A"] = a_blk
            cl["C"] = c_blk
            self.planned += ceil_div(a_blk, 2) * (c_blk + 1)
        self.baby_by_x = {}
        self.baby_count = 0
        step_pt = harness.jac_mul_g(self.step_r)
        row_pt = None
        for _i0 in range(self.u + 1):
            pt = row_pt
            for _j0 in range(self.v + 1):
                bump()
                self.baby_count += 1
                baby_scalar = _i0 * self.step_r + _j0
                if pt is None:
                    key, y = None, None
                else:
                    key, y = harness._affine(pt)
                self.baby_by_x.setdefault(key, []).append(
                    (y, baby_scalar))
                pt = harness.jac_add_g(pt)
            row_pt = harness.jac_add(row_pt, step_pt)
        assert self.baby_count == (self.u + 1) * (self.v + 1), \
            "inclusive baby size"

    def solve(self, target_point, matcher=None):
        """matcher(cand) -> bool is the diagnostic fragment filter.
        Returns counts plus the recovered scalar list (internal
        only; callers assert on it and never print it)."""
        target_pub = ("03" if target_point[1] & 1 else "02") + \
            format(target_point[0], "064x")
        if target_pub == harness.TARGET_PUB:
            print("HIT")
            sys.exit(2)
        stats = {"planned": self.planned, "completed": 0,
                 "collisions": 0, "candidates": 0, "invalid": 0,
                 "hit_class": 0, "relation_class": 0,
                 "minus_recovered": 0, "plus_recovered": 0,
                 "kind_main": 0, "kind_top": 0, "kind_bottom": 0,
                 "fragment_pass_exact": 0, "fragment_fail_exact": 0}
        recovered = []
        target_jac = (target_point[0], target_point[1], 1)
        step_v_pt = harness.jac_mul_g(self.v)
        step_2u_pt = harness.jac_mul_g(2 * self.u * self.step_r)
        for cl in self.geom["classes"]:
            a_c = cl["a"]
            # First centre of s=0 is (U, V); centres then step +V in
            # j (main..., top), bottom is (ci, 0), next s steps
            # +2U in i. Q moves by the negated centre step.
            base_offset = self.u * self.step_r + self.v
            base_q = harness.jac_add(
                target_jac,
                neg_jac(harness.jac_mul_g((a_c + base_offset)
                                          % harness.N)))
            for s_idx in range(ceil_div(cl["A"], 2)):
                ci = (2 * s_idx + 1) * self.u
                q = base_q
                for t in range(1, cl["C"] + 1):
                    kind = "main" if t < cl["C"] else "top"
                    self._centre(q, a_c, ci * self.step_r + t * self.v,
                                 kind, cl, target_pub, matcher,
                                 stats, recovered)
                    q = harness.jac_add(q, neg_jac(step_v_pt))
                self._centre(harness.jac_add(base_q, step_v_pt),
                             a_c, ci * self.step_r, "bottom", cl,
                             target_pub, matcher, stats, recovered)
                base_q = harness.jac_add(base_q, neg_jac(step_2u_pt))
        assert stats["completed"] == stats["planned"], \
            "completed centres must equal planned"
        stats["recovered"] = recovered
        return stats

    def _centre(self, q, a_c, centre_offset, kind, cl, target_pub,
                matcher, stats, recovered):
        bump()
        stats["completed"] += 1
        if q is None:
            q_key, q_y = None, None
        else:
            q_key, q_y = harness._affine(q)
        for baby_y, baby_scalar in self.baby_by_x.get(q_key, ()):
            stats["collisions"] += 1
            if q_key is None or baby_scalar == 0:
                exact_sign = 1
            elif baby_y == q_y:
                exact_sign = 1
            else:
                assert baby_y == (-q_y) % harness.P, \
                    "same-x points are negations"
                exact_sign = -1
            signs = (exact_sign,) if baby_scalar == 0 \
                else (exact_sign, -exact_sign)
            for sign in signs:
                bump()
                stats["candidates"] += 1
                cand = a_c + centre_offset + sign * baby_scalar
                if not 1 <= cand < harness.N:
                    stats["invalid"] += 1
                    continue
                pub = harness.pubkey_fast(cand)
                if sign != exact_sign:
                    assert pub != target_pub, \
                        "non-exact sign must not match"
                    continue
                assert pub == target_pub, \
                    "exact collision pubkey mismatch"
                # Re-frozen classification: rectangle membership,
                # not sign (seats 289/296).
                offset = cand - a_c
                in_rect = False
                if offset >= 0:
                    i_idx, j_idx = divmod(offset, self.step_r)
                    in_rect = i_idx < cl["count_i"] \
                        and j_idx < cl["width"]
                if in_rect:
                    stats["hit_class"] += 1
                else:
                    stats["relation_class"] += 1
                if sign < 0:
                    stats["minus_recovered"] += 1
                else:
                    stats["plus_recovered"] += 1
                stats["kind_" + kind] += 1
                if matcher is not None:
                    if matcher(cand):
                        stats["fragment_pass_exact"] += 1
                    else:
                        stats["fragment_fail_exact"] += 1
                if cand not in recovered:
                    recovered.append(cand)


def report(case, solver, stats):
    print("case={} R={} intervals={} width={} U={} V={} baby={} "
          "planned_centres={} completed_centres={} collisions={} "
          "candidates={} invalid={} hit_class={} relation_class={} "
          "minus_recovered={} plus_recovered={} "
          "fragment_pass_exact={} recovered_synthetic={} hits=0"
          .format(case, solver.geom["R"], solver.geom["intervals"],
                  solver.geom["width_max"], solver.u, solver.v,
                  solver.baby_count, stats["planned"],
                  stats["completed"], stats["collisions"],
                  stats["candidates"], stats["invalid"],
                  stats["hit_class"], stats["relation_class"],
                  stats["minus_recovered"], stats["plus_recovered"],
                  stats["fragment_pass_exact"],
                  len(stats["recovered"])))


def target_of(k):
    return harness._affine(harness.jac_mul_g(k))


def real_geometry_leg():
    """Real-size extraction + geometry at the seat-210 self-test
    placements p=2,5,8,9; no search at real size."""
    k = synthetic_scalar("agent314 real geometry plant", 256) \
        % (harness.N - 1) + 1
    body = b"\x80" + k.to_bytes(32, "big") + b"\x01"
    chk = hashlib.sha256(hashlib.sha256(body).digest()).digest()[:4]
    x = int.from_bytes(body + chk, "big")
    assert x == REAL_C0 + k * 2 ** REAL_SHIFT + \
        int.from_bytes(chk, "big"), "real X layout"
    wif = b58encode_int(x, REAL_T)
    assert len(wif) == REAL_T, "real WIF length"
    assert verify.wif_to_priv(wif) == k, "real WIF round trip"
    assert harness.pubkey_fast(k) == verify.pubkey_compressed(k), \
        "real pubkey parity"
    bump(4)
    for p in (2, 5, 8, 9):
        r = fragment_value(wif, p, REAL_L)
        geom = geometry(r, p, REAL_L, REAL_T, REAL_C0, REAL_SHIFT,
                        REAL_CHK_RANGE, harness.N - 1)
        assert geom["R"] == 1, "real residue classes p<=9"
        assert geom["step"].denominator == 1, "real step integral"
        s = geom["s"]
        i_planted = x // 58 ** (REAL_L + s)
        for di in (-1, 0, 1):
            lo = ceil_frac(geom["alpha"]
                           + (i_planted + di) * geom["step"])
            hi = ceil_frac(geom["alpha"]
                           + (i_planted + di) * geom["step"]
                           + geom["width_frac"]) - 1
            assert hi - lo + 1 == geom["width_max"], \
                "real width constant"
            if di == 0:
                assert lo <= k <= hi, "planted in superset interval"
            bump()
        print("case=real_geometry p={} L={} R={} "
              "intervals_log2={:.3f} width_log2={:.3f} "
              "recovered_synthetic=0 hits=0"
              .format(p, REAL_L, geom["R"],
                      math.log2(geom["intervals"]),
                      math.log2(geom["width_max"])))


def e2e_leg(p):
    """True planted fragment, solver sees fragment + placement +
    synthetic target point only. Returns (solver, planted, r)."""
    params = PARAMS_80
    k = synthetic_scalar("agent314 reduced plant p{}".format(p),
                         params["bits"])
    s = reduced_wif(k, params)
    assert len(s) == params["total"], "reduced WIF-like length"
    r = fragment_value(s, p, params["length"])
    bump()
    geom = geometry(r, p, params["length"], params["total"],
                    c0_of(params), RED_SHIFT, RED_CHK_RANGE,
                    2 ** params["bits"] - 1)
    solver = TiledSolver(geom)
    stats = solver.solve(
        target_of(k),
        matcher=lambda cand: fragment_matches(cand, r, p, params))
    report("e2e_p{}".format(p), solver, stats)
    assert stats["recovered"] == [k], \
        "synthetic recovery must equal planted scalar"
    assert stats["hit_class"] >= 1, "in-rectangle HIT-class"
    assert stats["fragment_pass_exact"] >= 1, \
        "true-checksum fragment filter passes planted"
    bump(3)
    return solver, k, r


def coverage_leg(solver):
    """Scalar-side: every block's clipped corners are centre +/-
    inclusive baby under the designated centre (seat 289 section
    1). This is the assertion a half-open baby set would fail on
    reflected-block edges."""
    u, v = solver.u, solver.v
    blocks = 0
    for cl in solver.geom["classes"]:
        for ba in range(cl["A"]):
            for bb in range(cl["C"]):
                bump()
                blocks += 1
                i_lo, i_hi = ba * u, min((ba + 1) * u,
                                         cl["count_i"]) - 1
                j_lo, j_hi = bb * v, min((bb + 1) * v,
                                         cl["width"]) - 1
                ci = (2 * (ba // 2) + 1) * u
                if ba % 2 == 0:
                    cj = (bb + 1) * v if bb < cl["C"] - 1 \
                        else cl["C"] * v
                    sign = -1
                else:
                    cj = bb * v
                    sign = 1
                for i_idx in (i_lo, i_hi):
                    for j_idx in (j_lo, j_hi):
                        di = sign * (i_idx - ci)
                        dj = sign * (j_idx - cj)
                        assert 0 <= di <= u, "baby i0 in inclusive grid"
                        assert 0 <= dj <= v, "baby j0 in inclusive grid"
    print("case=block_coverage blocks={} inclusive_baby=1 hits=0"
          .format(blocks))


def branch_leg():
    """Constructed-offset recovery in every branch/row/boundary
    position on the 72-bit geometry (seat 296 self-test list, at
    reduced size). Fragment filter is diagnostic here: these
    scalars are placed by offset, not by true fragment."""
    params = PARAMS_72
    p = 3
    k0 = synthetic_scalar("agent314 branch geometry plant",
                          params["bits"])
    s = reduced_wif(k0, params)
    assert len(s) == params["total"], "72-bit WIF-like length"
    r = fragment_value(s, p, params["length"])
    bump()
    geom = geometry(r, p, params["length"], params["total"],
                    c0_of(params), RED_SHIFT, RED_CHK_RANGE,
                    2 ** params["bits"] - 1)
    solver = TiledSolver(geom)
    coverage_leg(solver)
    cl = geom["classes"][0]
    u, v = solver.u, solver.v
    assert cl["A"] >= 2 and cl["C"] >= 3, "branch blocks exist"
    bump()
    width, count_i = cl["width"], cl["count_i"]
    cases = [
        # (name, candidate (i, j) list, required kind, sign key)
        ("minus", [(1, v + 1), (0, v), (u - 1, 2 * v - 1)],
         "main", "minus_recovered"),
        ("plus", [(u + 1, 2 * v + 1), (2 * u - 1, 3 * v - 1)],
         "main", "plus_recovered"),
        ("top", [(1, min(width - 1, (cl["C"] - 1) * v + 1)),
                 (0, width - 1)], "top", "minus_recovered"),
        ("bottom", [(u + 1, 1), (2 * u - 1, v - 1)],
         "bottom", "plus_recovered"),
        ("boundary", [(u, v), (2 * u, 2 * v)], "main", None),
        ("corner", [(0, 0), (0, width - 1), (count_i - 1, 0),
                    (count_i - 1, width - 1)], None, None),
    ]
    used = set()
    for name, ij_list, kind, sign_key in cases:
        k = None
        for i_idx, j_idx in ij_list:
            if not (0 <= i_idx < count_i and 0 <= j_idx < width):
                continue
            cand = cl["a"] + i_idx * solver.step_r + j_idx
            if 2 <= cand < 2 ** params["bits"] and cand not in used:
                k = cand
                break
        assert k is not None, "branch case construction"
        used.add(k)
        bump()
        stats = solver.solve(
            target_of(k),
            matcher=lambda cand: fragment_matches(cand, r, p,
                                                  params))
        report("branch_" + name, solver, stats)
        assert stats["recovered"] == [k], \
            "branch recovery must equal constructed scalar"
        assert stats["hit_class"] >= 1, \
            "in-rectangle branch recovery is HIT-class"
        if kind is not None:
            assert stats["kind_" + kind] >= 1, "branch centre kind"
        if sign_key is not None:
            assert stats[sign_key] >= 1, "branch sign"
        bump(2)


def negative_and_relation_legs(solver, k_planted, r):
    params = PARAMS_80
    p = 3
    k_neg = synthetic_scalar("agent314 negative target",
                             params["bits"])
    assert k_neg != k_planted, "negative target distinct"
    assert not fragment_matches(k_neg, r, p, params), \
        "negative target fragment mismatch precondition"
    bump(2)
    stats = solver.solve(
        target_of(k_neg),
        matcher=lambda cand: fragment_matches(cand, r, p, params))
    report("negative_p3", solver, stats)
    assert stats["recovered"] == [], "negative control recovers none"
    assert stats["completed"] == stats["planned"], \
        "negative null enumerates all planned centres"
    bump(2)

    # Relation: a verified scalar outside every searched rectangle
    # of class 0, constructed as centre +/- inclusive baby so the
    # x-collision is guaranteed. Classification must come out
    # RELATION-class by membership, whatever the sign.
    cl = solver.geom["classes"][0]
    u, v = solver.u, solver.v
    k_rel = None
    centres = []
    for s_idx in range(ceil_div(cl["A"], 2)):
        ci = (2 * s_idx + 1) * u
        for t in range(1, cl["C"] + 1):
            centres.append(ci * solver.step_r + t * v)
        centres.append(ci * solver.step_r)
    for centre in centres:
        for baby in (u * solver.step_r + v, u * solver.step_r,
                     v, 1):
            for sign in (1, -1):
                cand = cl["a"] + centre + sign * baby
                if not 2 <= cand < 2 ** params["bits"]:
                    continue
                offset = cand - cl["a"]
                if offset >= 0:
                    i_idx, j_idx = divmod(offset, solver.step_r)
                    if i_idx < cl["count_i"] and j_idx < cl["width"]:
                        continue
                if cand != k_planted:
                    k_rel = cand
                    break
            if k_rel is not None:
                break
        if k_rel is not None:
            break
    assert k_rel is not None, "relation target construction"
    bump()
    stats = solver.solve(
        target_of(k_rel),
        matcher=lambda cand: fragment_matches(cand, r, p, params))
    report("relation_p3", solver, stats)
    assert stats["recovered"] == [k_rel], \
        "relation recovery must equal constructed scalar"
    assert stats["relation_class"] >= 1, \
        "out-of-rectangle verified is RELATION-class"
    bump(2)


def pricing_leg():
    """Re-frozen sizing asserts (seats 210/289/296): grand union
    F=169, 8 placements, baby m=2^24. Counts of exponents only."""
    log2_m = 256.0 - 36.0 * math.log2(58.0)
    assert abs(log2_m - 45.113) < 0.01, "measure exponent"
    giant_old = 3.0 + math.log2(169.0) + log2_m - 24.0
    assert abs(giant_old - 31.514) < 0.01, "untiled giant exponent"
    # Blended tiled ratio ~0.53 (seat 296: p=8 ratio 0.517, p=9
    # 0.75, p=2 U-capped) gives the re-frozen centre exponent.
    giant_tiled = giant_old + math.log2(0.53)
    assert abs(giant_tiled - 30.60) < 0.01, "tiled centre exponent"
    # Inclusive baby at p=8 (V=4) inflates builds by ~(1+1/V).
    baby_builds = 3.0 + 24.0 + math.log2(1.25)
    assert abs(baby_builds - 27.32) < 0.01, "baby build exponent"
    bump(4)
    print("case=pricing F=169 placements=8 baby_log2=24 "
          "giant_old_log2={:.3f} centres_tiled_log2={:.3f} "
          "baby_builds_log2={:.3f} hits=0"
          .format(giant_old, giant_tiled, baby_builds))


def main():
    harness.self_test()
    real_geometry_leg()
    solver3, k3, r3 = e2e_leg(3)
    e2e_leg(4)
    branch_leg()
    negative_and_relation_legs(solver3, k3, r3)
    pricing_leg()
    assert checks <= CAP, "synthetic check cap"
    print("total synthetic_checks={} cap={} hits=0 "
          "synthetic_recovery_is_not_real_hit=1".format(checks, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
