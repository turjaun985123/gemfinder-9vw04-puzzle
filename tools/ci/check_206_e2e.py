"""Seat 206: synthetic end-to-end planted-fragment MITM recovery.

SYNTHETIC ONLY. Every scalar, WIF-like string, fragment and target
point in this script is planted from a public label in this file.
Recovering one is a pipeline proof, never a real hit: hits=0 in
every printed line, and no planted key, fragment, candidate, WIF
or pubkey is ever printed, logged, or put in an assertion message.
Counts only. Hard cap 20,000 synthetic checks (baby entries +
giant steps + candidate evaluations + geometry assertions).
Not run locally by its author; CI is the judge.

Pipeline under test (agent 190 section 2 step 5, agent 196
section 4 prerequisite 1), at reduced size so CI can run it:

  plant synthetic scalar -> build WIF-like Base58Check string ->
  extract interior fragment -> solver receives ONLY the fragment
  value, its placement, and the synthetic target point ->
  free-checksum interval-union geometry (residue classes R) ->
  rectangle MITM splitting BOTH the interval index and the
  in-interval offset, x-only baby table -> both sign
  reconstructions per x-collision (seat-179 relation branch) ->
  pubkey-exact check (decisive) -> true-checksum fragment filter
  (diagnostic; never gates a pubkey-exact recovery).

Legs: (1) real-size WIF geometry at p=8, L=36 (extraction and
interval geometry only, no search at real size); (2) reduced
80-bit WIF-like recovery at p=3 (R=2) and p=4 (R=4); (3) negative
control: same fragment, unrelated synthetic target, must recover
nothing; (4) relation leg: synthetic target constructed so the
x-collision is the negated branch, must recover via the minus
reconstruction and be counted as a relation recovery.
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

# Reduced WIF-like parameters: 0x80 || k (10 bytes) || 0x01 || chk
# (1 byte, first byte of double-SHA256 of the body). This mirrors
# the real compressed-WIF layout with scalar 256->80 bits and
# checksum 32->8 bits. X = C0 + k*2**16 + chk, 18 Base58 chars.
RED_BITS = 80
RED_BYTES = 10
RED_SHIFT = 16
RED_CHK_RANGE = 256
RED_C0 = 0x80 * 2 ** (RED_BITS + RED_SHIFT) + 2 ** 8
RED_T = 18
RED_L = 10

# Real compressed WIF parameters (agent 190 section 1).
REAL_SHIFT = 40
REAL_CHK_RANGE = 2 ** 32
REAL_C0 = 0x80 * 2 ** 296 + 2 ** 32
REAL_T = 52
REAL_L = 36
REAL_P = 8


def bump(n=1):
    global checks
    checks += n
    assert checks <= CAP, "synthetic check cap exceeded"


def ceil_frac(x):
    return -((-x.numerator) // x.denominator)


def synthetic_scalar(label, bits):
    """Planted scalar from a public label. Planting side only;
    the solver never sees the label or the scalar."""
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


def reduced_wif(k):
    """(string, chk, X) for the reduced WIF-like encoding."""
    assert 1 <= k < 2 ** RED_BITS, "reduced scalar range"
    body = b"\x80" + k.to_bytes(RED_BYTES, "big") + b"\x01"
    chk = hashlib.sha256(hashlib.sha256(body).digest()).digest()[0]
    x = int.from_bytes(body + bytes([chk]), "big")
    assert x == RED_C0 + k * 2 ** RED_SHIFT + chk, "reduced X layout"
    return b58encode_int(x, RED_T), chk, x


def reduced_fragment_matches(k, r, p):
    """True-checksum fragment filter: rebuild the candidate's own
    WIF-like string (its real checksum byte, not a free one) and
    compare the fragment at placement p. This is the substantive
    filter against the free-checksum superset the solver searches;
    the checksum byte itself is consistent by construction."""
    if not 1 <= k < 2 ** RED_BITS:
        return False
    s, _chk, _x = reduced_wif(k)
    return fragment_value(s, p, RED_L) == r


def geometry(r, p, length, total, c0, shift, chk_range, k_min, k_max):
    """Free-checksum interval union for a fragment value r.

    Returns residue classes: for each class c, interval starts are
    a_c + i'*(R*D) (exact AP, R*D integral) and every interval in
    the class holds `width` integers before [k_min, k_max]
    clipping. Edge intervals are searched as part of the same
    rectangle; candidates outside the scalar range or failing the
    true-checksum fragment filter are counted, not silently
    dropped, and a pubkey-exact candidate is never gated by them.
    """
    s = total - p - length
    assert s >= 1, "trailing chars present"
    alpha = Fraction(r * 58 ** s - c0 - chk_range + 1, 2 ** shift)
    step = Fraction(58 ** (length + s), 2 ** shift)
    width_frac = Fraction(58 ** s + chk_range - 1, 2 ** shift)
    residue = step.denominator
    assert residue == 2 ** max(0, shift - (length + s)), "R formula"
    x_min = c0 + k_min * 2 ** shift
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
        "s": s, "alpha": alpha, "step": step, "width_frac": width_frac,
        "R": residue, "step_r": int(residue * step),
        "classes": classes,
        "intervals": sum(cl["count_i"] for cl in classes),
        "width_max": max(cl["width"] for cl in classes),
    }


def split_sizes(geom):
    """u splits the interval index, v splits the in-interval
    offset: i' = i0 + u*i1, j = j0 + v*j1 (agent 190 section 1)."""
    max_i = max(cl["count_i"] for cl in geom["classes"])
    u = max(1, math.isqrt(max_i))
    v = max(1, math.isqrt(geom["width_max"]))
    return u, v


def neg_jac(pt):
    if pt is None:
        return None
    return (pt[0], (-pt[1]) % harness.P, pt[2])


def solve(r, p, target_point):
    """MITM recovery from fragment value + placement + target
    point only. Returns counts plus the recovered scalar list
    (internal only; callers assert on it and never print it)."""
    geom = geometry(r, p, RED_L, RED_T, RED_C0, RED_SHIFT,
                    RED_CHK_RANGE, 1, 2 ** RED_BITS - 1)
    u, v = split_sizes(geom)
    step_r = geom["step_r"]
    target_pub = ("03" if target_point[1] & 1 else "02") + \
        format(target_point[0], "064x")
    stats = {"R": geom["R"], "intervals": geom["intervals"],
             "width": geom["width_max"], "u": u, "v": v,
             "baby": 0, "giant": 0, "collisions": 0,
             "candidates": 0, "invalid": 0,
             "fragment_pass_exact": 0, "fragment_fail_exact": 0,
             "relation_recovered": 0}
    recovered = []

    # Baby table: (i0*step_r + j0)*G, x-only key, built
    # incrementally (one mixed add per entry, one general add
    # per row). Shared across residue classes: offsets are
    # relative, the class base a_c enters on the giant side.
    baby_by_x = {}
    step_pt = harness.jac_mul_g(step_r)
    row_pt = None
    for i0 in range(u):
        pt = row_pt
        for j0 in range(v):
            bump()
            stats["baby"] += 1
            baby_scalar = i0 * step_r + j0
            if pt is None:
                key, y = None, None
            else:
                ax, ay = harness._affine(pt)
                key, y = ax, ay
            baby_by_x.setdefault(key, []).append(
                (y, baby_scalar))
            pt = harness.jac_add_g(pt)
        row_pt = harness.jac_add(row_pt, step_pt)

    # Giant side per class: Q = P_target - (a_c + i1*u*step_r
    # + j1*v)*G, incremental in both indices.
    target_jac = (target_point[0], target_point[1], 1)
    step_u_pt = harness.jac_mul_g(u * step_r)
    step_v_pt = harness.jac_mul_g(v)
    for cl in geom["classes"]:
        a_c = cl["a"]
        base_q = harness.jac_add(
            target_jac, neg_jac(harness.jac_mul_g(a_c % harness.N)))
        row_q = base_q
        i1_range = (cl["count_i"] + u - 1) // u
        j1_range = (cl["width"] + v - 1) // v
        for i1 in range(i1_range):
            q = row_q
            for j1 in range(j1_range):
                bump()
                stats["giant"] += 1
                if q is None:
                    q_key, q_y = None, None
                else:
                    q_key, q_y = harness._affine(q)
                offset = i1 * u * step_r + j1 * v
                for baby_y, baby_scalar in baby_by_x.get(q_key, ()):
                    stats["collisions"] += 1
                    if q_key is None:
                        exact_sign = 1
                    elif baby_y == q_y:
                        exact_sign = 1
                    else:
                        assert baby_y == (-q_y) % harness.P, \
                            "same-x points are negations"
                        exact_sign = -1
                    # Both reconstructions are evaluated: the
                    # exact-sign one must match the target pubkey;
                    # the other must not (seat-179 relation
                    # reporting: an x-match is never discarded
                    # for parity, it is reconstructed both ways).
                    signs = (exact_sign,) if baby_scalar == 0 \
                        else (exact_sign, -exact_sign)
                    for sign in signs:
                        bump()
                        stats["candidates"] += 1
                        cand = a_c + offset + sign * baby_scalar
                        if not 1 <= cand < harness.N:
                            stats["invalid"] += 1
                            continue
                        pub = harness.pubkey_fast(cand)
                        if sign == exact_sign:
                            assert pub == target_pub, \
                                "exact collision pubkey mismatch"
                            if reduced_fragment_matches(cand, r, p):
                                stats["fragment_pass_exact"] += 1
                            else:
                                stats["fragment_fail_exact"] += 1
                            if sign < 0:
                                stats["relation_recovered"] += 1
                            if cand not in recovered:
                                recovered.append(cand)
                        else:
                            assert pub != target_pub, \
                                "non-exact sign must not match"
                q = harness.jac_add(q, neg_jac(step_v_pt))
            row_q = harness.jac_add(row_q, neg_jac(step_u_pt))
    stats["recovered"] = recovered
    return stats


def report(case, stats):
    print("case={} R={} intervals={} width={} u={} v={} baby={} "
          "giant={} collisions={} candidates={} invalid={} "
          "fragment_pass_exact={} fragment_fail_exact={} "
          "recovered_synthetic={} relation_recovered={} hits=0"
          .format(case, stats["R"], stats["intervals"],
                  stats["width"], stats["u"], stats["v"],
                  stats["baby"], stats["giant"], stats["collisions"],
                  stats["candidates"], stats["invalid"],
                  stats["fragment_pass_exact"],
                  stats["fragment_fail_exact"],
                  len(stats["recovered"]),
                  stats["relation_recovered"]))


def real_geometry_leg():
    """Real-size extraction + interval geometry, no search."""
    k = synthetic_scalar("agent206 real geometry plant", 256) \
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
    r = fragment_value(wif, REAL_P, REAL_L)
    geom = geometry(r, REAL_P, REAL_L, REAL_T, REAL_C0, REAL_SHIFT,
                    REAL_CHK_RANGE, 1, harness.N - 1)
    assert geom["R"] == 1, "real p=8 residue classes"
    assert geom["step"].denominator == 1, "real step integral"
    # Planted scalar lies in its own superset interval, and the
    # interval count is constant across neighbours (exact AP).
    s = geom["s"]
    i_planted = x // 58 ** (REAL_L + s)
    for di in (-1, 0, 1):
        lo = ceil_frac(geom["alpha"] + (i_planted + di) * geom["step"])
        hi = ceil_frac(geom["alpha"] + (i_planted + di) * geom["step"]
                       + geom["width_frac"]) - 1
        assert hi - lo + 1 == geom["width_max"], "real width constant"
        if di == 0:
            assert lo <= k <= hi, "planted in superset interval"
        bump()
    print("case=real_geometry p={} L={} R={} intervals_log2={:.3f} "
          "width={} recovered_synthetic=0 hits=0".format(
              REAL_P, REAL_L, geom["R"],
              math.log2(geom["intervals"]), geom["width_max"]))


def main():
    harness.self_test()
    real_geometry_leg()

    planted = {}
    for p in (3, 4):
        k = synthetic_scalar("agent206 reduced plant p{}".format(p),
                             RED_BITS)
        s, _chk, _x = reduced_wif(k)
        assert len(s) == RED_T, "reduced WIF-like length"
        r = fragment_value(s, p, RED_L)
        planted[p] = (k, r)
        bump()
        target_point = harness._affine(harness.jac_mul_g(k))
        stats = solve(r, p, target_point)
        report("reduced_p{}".format(p), stats)
        assert stats["collisions"] >= 1, "planted collision present"
        assert stats["recovered"] == [k], \
            "synthetic recovery must equal planted scalar"
        assert stats["fragment_pass_exact"] >= 1, \
            "true-checksum fragment filter passes planted"
        bump(3)

    # Negative control: p=3 fragment, unrelated synthetic target.
    k3, r3 = planted[3]
    k_neg = synthetic_scalar("agent206 negative target", RED_BITS)
    assert k_neg != k3, "negative target distinct"
    assert not reduced_fragment_matches(k_neg, r3, 3), \
        "negative target fragment mismatch precondition"
    bump(2)
    stats = solve(r3, 3, harness._affine(harness.jac_mul_g(k_neg)))
    report("negative_p3", stats)
    assert stats["recovered"] == [], "negative control recovers none"
    bump()

    # Relation leg: construct a synthetic target scalar of the
    # form a_c + offset - baby_scalar (baby_scalar=1) for a chosen
    # giant tuple, so the x-collision arrives on the negated
    # branch. The solver must recover it via the minus
    # reconstruction and count it as a relation recovery; the
    # true-checksum fragment filter is diagnostic here and must
    # not gate the pubkey-exact recovery (seat 179).
    geom = geometry(r3, 3, RED_L, RED_T, RED_C0, RED_SHIFT,
                    RED_CHK_RANGE, 1, 2 ** RED_BITS - 1)
    u, v = split_sizes(geom)
    assert v > 1, "relation baby offset available"
    k_rel = None
    cl = geom["classes"][0]
    i1_max = (cl["count_i"] + u - 1) // u - 1
    j1_max = (cl["width"] + v - 1) // v - 1
    for i1 in range(i1_max, -1, -1):
        for j1 in range(j1_max, -1, -1):
            cand = cl["a"] + i1 * u * geom["step_r"] + j1 * v - 1
            if 2 <= cand < 2 ** RED_BITS and cand != k3:
                k_rel = cand
                break
        if k_rel is not None:
            break
    assert k_rel is not None, "relation target construction"
    bump()
    stats = solve(r3, 3, harness._affine(harness.jac_mul_g(k_rel)))
    report("relation_p3", stats)
    assert stats["recovered"] == [k_rel], \
        "relation recovery must equal constructed scalar"
    assert stats["relation_recovered"] >= 1, \
        "relation branch counted"
    bump(2)

    assert checks <= CAP, "synthetic check cap"
    print("total synthetic_checks={} cap={} hits=0 "
          "synthetic_recovery_is_not_real_hit=1".format(checks, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
