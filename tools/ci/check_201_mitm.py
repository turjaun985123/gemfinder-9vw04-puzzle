"""Seat 201: MITM core solver design -- synthetic proof only.

Proves, at reduced size, the exact solver core the owner-PC union run
needs (seat 190 rectangle split, seat 196 union sizing):

  * fragment -> interval-union geometry (free-checksum superset),
  * baby table over BOTH rectangle dimensions (interval index i0 and
    in-interval offset j0), x-only keys, shared across fragments at
    one placement,
  * giant steps over the complementary blocks (i1, j1) against a
    synthetic target point,
  * collision reconstruction testing BOTH signs (k_plus in the
    rectangle, k_minus the sign-flipped/relation candidate -- neither
    is ever silently discarded, per seats 179/199),
  * full-WIF filter on the recovered synthetic scalar (fragment
    substring + checksum round-trip + pubkey equality).

Legs (all synthetic, deterministic, counts only):
  A full-range exact geometry, L=40 at p=5 (same equations as the
    real 36-char case, longer fragment = smaller measure);
  B windowed 36-char geometry at p=8 (8192-interval window of the
    real placement shape; NOT a full-range closure);
  C union of 4 fragments at L=41, p=4, one planted + three decoys,
    one shared baby table, full range per fragment.

No real fragment, candidate, scalar or key is generated, printed, or
checked. The only real-target contact is a guard: if a synthetic
target somehow equalled the real target pubkey, print bare HIT and
return 2. That must not happen. Hard cap 20,000 synthetic checks
(baby entries + giant lookups + collision verifications + arithmetic
assertions). Pure stdlib. Not run locally by its author -- CI is the
judge (workspace law).
"""
import hashlib
import math
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402  (Jacobian EC machinery only)

verify = harness.verify
P, N = harness.P, harness.N
CAP = 20000
C0 = 0x80 * 2**296 + 2**32          # WIF integer X = C0 + k*2**40 + chk
checks = 0


def ceil_frac(x):
    return -((-x.numerator) // x.denominator)


def floor_frac(x):
    return x.numerator // x.denominator


def synthetic_scalar(label):
    """Deterministic synthetic scalar; never printed."""
    digest = hashlib.sha256(label).digest()
    return int.from_bytes(digest, "big") % (N - 1) + 1


def wif_encode(k):
    """Compressed mainnet WIF for a synthetic scalar; never printed."""
    body = b"\x80" + k.to_bytes(32, "big") + b"\x01"
    chk = hashlib.sha256(hashlib.sha256(body).digest()).digest()[:4]
    x = int.from_bytes(body + chk, "big")
    assert x == C0 + k * 2**40 + int.from_bytes(chk, "big"), "WIF layout"
    chars = []
    while x:
        x, rem = divmod(x, 58)
        chars.append(verify.B58[rem])
    return "".join(reversed(chars)).rjust(52, "1")


def fragment_geometry(p, length, k_syn, window=None):
    """Interval-union rectangle for a synthetic planted fragment.

    Returns (a, step_d, b_count, w_count): the searched superset is
    {a + i*step_d + j : 0 <= i < b_count, 0 <= j < w_count}, the
    free-checksum superset of seat 190 section 1. Full range covers
    every interval meeting [1, N); first/last partial intervals are
    included whole and filtered later. window=half_width instead
    restricts to 2*half_width intervals around the planted one.
    Placements here have p <= 12, so step_d is an exact integer and
    w_count is constant across intervals (residue classes R > 1 only
    arise at p > 12; production placements p=2..9 all have R = 1).
    """
    global checks
    s = 52 - p - length
    assert s >= 7, "scalar-zone placement only (end <= 44)"
    wif = wif_encode(k_syn)
    assert len(wif) == 52, "synthetic WIF length"
    assert verify.wif_to_priv(wif) == k_syn, "synthetic WIF round-trip"
    fragment = wif[p:p + length]
    r = 0
    for c in fragment:
        r = r * 58 + verify.B58.index(c)
    # Cross-check r against the integer layout of X.
    body = b"\x80" + k_syn.to_bytes(32, "big") + b"\x01"
    chk = int.from_bytes(
        hashlib.sha256(hashlib.sha256(body).digest()).digest()[:4], "big")
    x = C0 + k_syn * 2**40 + chk
    assert r == (x // 58**s) % 58**length, "fragment value layout"
    checks += 3

    alpha = Fraction(r * 58**s - C0 - 2**32 + 1, 2**40)
    step = Fraction(58**(length + s), 2**40)
    width = Fraction(58**s + 2**32 - 1, 2**40)
    assert step.denominator == 1, "p<=12 step must be integral"
    step_d = int(step)

    def start(i):
        return ceil_frac(alpha + i * step)

    def count(i):
        return ceil_frac(alpha + i * step + width) - start(i)

    i_true = x // 58**(length + s)
    if window is None:
        # Smallest i whose interval reaches >= 1; largest whose
        # interval starts <= N-1 (seat 190 superset, clipped later).
        i_lo = floor_frac((1 - width - alpha) / step) + 1
        i_hi = floor_frac((N - 1 - alpha) / step)
    else:
        i_lo = i_true - window
        i_hi = i_true + window - 1
    b_count = i_hi - i_lo + 1
    w_count = count(i_lo)
    assert b_count > 0 and w_count > 0, "nonempty rectangle"
    assert count(i_true) == w_count, "constant interval count"
    assert count(i_hi) == w_count, "constant interval count at edge"
    # Planted scalar must lie inside the searched superset.
    assert i_lo <= i_true <= i_hi, "planted interval in range"
    j_true = k_syn - start(i_true)
    assert 0 <= j_true < w_count, "planted offset in interval"
    checks += 6
    return start(i_lo), step_d, b_count, w_count


def affine_x(pt):
    """Affine x of a Jacobian point, or None for infinity."""
    if pt is None:
        return None
    x, _y, z = pt
    zi = pow(z, P - 2, P)
    return x * zi % P * zi % P


def neg(pt):
    if pt is None:
        return None
    return (pt[0], (-pt[1]) % P, pt[2])


def solve_union(target_pub, target_pt, fragments, u, v):
    """Rectangle MITM over a union of fragments sharing one placement.

    fragments: list of (a, step_d, b_count, w_count), same step_d.
    Baby table: {(i0*step_d + j0)*G x-only : i0 < u, j0 < v}, built
    once and shared. Giant side per fragment: target - (a + u*i1*
    step_d + v*j1)*G. An x-collision reconstructs k_plus (inside the
    rectangle) and k_minus (sign-flipped); both are verified against
    target_pub, neither is discarded. Returns (verified, stats).
    Verified scalars are returned to the caller only, never printed.
    """
    global checks
    assert fragments, "empty union"
    step_d = fragments[0][1]
    assert all(f[1] == step_d for f in fragments), "one placement"
    assert u > 0 and v > 0, "positive split"

    # --- baby table (shared) ---
    baby = {}
    d_pt = harness.jac_mul_g(step_d % N)
    row = None                       # i0*step_d*G, i0 = 0
    baby_entries = 0
    for i0 in range(u):
        pt = row
        for j0 in range(v):
            baby.setdefault(affine_x(pt), []).append((i0, j0))
            baby_entries += 1
            checks += 1
            pt = harness.jac_add_g(pt)
        row = harness.jac_add(row, d_pt)

    # --- giant steps (per fragment) ---
    neg_ud = neg(harness.jac_mul_g((u * step_d) % N))
    neg_v = neg(harness.jac_mul_g(v % N))
    verified = set()
    giant_lookups = 0
    collisions = 0
    verifications = 0
    for a, _d, b_count, w_count in fragments:
        q_row = harness.jac_add(target_pt,
                                neg(harness.jac_mul_g(a % N)))
        for i1 in range((b_count + u - 1) // u):
            q = q_row
            for j1 in range((w_count + v - 1) // v):
                giant_lookups += 1
                checks += 1
                hits = baby.get(affine_x(q))
                if hits:
                    base = a + u * i1 * step_d + v * j1
                    for i0, j0 in hits:
                        collisions += 1
                        k_plus = base + i0 * step_d + j0
                        k_minus = base - (i0 * step_d + j0)
                        in_rect = (i0 + u * i1 < b_count
                                   and j0 + v * j1 < w_count
                                   and 1 <= k_plus < N)
                        for cand, ok in ((k_plus, in_rect),
                                         (k_minus, True)):
                            if not ok:
                                continue
                            cand_mod = cand % N
                            if cand_mod == 0:
                                continue
                            verifications += 1
                            checks += 1
                            if harness.pubkey_fast(cand_mod) == target_pub:
                                verified.add(cand_mod)
                q = harness.jac_add(q, neg_v)
            q_row = harness.jac_add(q_row, neg_ud)
    stats = {"baby": baby_entries, "giant": giant_lookups,
             "collisions": collisions, "verifications": verifications,
             "verified": len(verified)}
    return verified, stats


def run_leg(name, p, length, k_syn, u, v, window=None, decoy_labels=()):
    """One synthetic leg; assert exact recovery + full-WIF filter."""
    global checks
    target_pub = harness.pubkey_fast(k_syn)
    if target_pub == verify.TARGET_PUB:
        print("HIT")                 # must not happen; synthetic only
        return 2
    fragments = []
    for label in decoy_labels:
        fragments.append(fragment_geometry(
            p, length, synthetic_scalar(label), window=window))
    planted_at = len(fragments) // 2
    fragments.insert(planted_at,
                     fragment_geometry(p, length, k_syn, window=window))
    verified, stats = solve_union(target_pub, harness.jac_mul_g(k_syn),
                                  fragments, u, v)
    assert verified == {k_syn}, "exact synthetic recovery"
    # Full-WIF filter on the recovered scalar: checksum round-trip
    # and fragment substring equal to the planted fragment (both
    # compared in memory only, never printed).
    recovered_wif = wif_encode(next(iter(verified)))
    assert verify.wif_to_priv(recovered_wif) == k_syn, "WIF checksum"
    assert recovered_wif[p:p + length] == \
        wif_encode(k_syn)[p:p + length], "WIF fragment filter"
    checks += 3
    print("leg=%s fragments=%d baby=%d giant=%d collisions=%d "
          "verifications=%d verified=%d checks_so_far=%d"
          % (name, len(fragments), stats["baby"], stats["giant"],
             stats["collisions"], stats["verifications"],
             stats["verified"], checks))
    return 0


def pricing_asserts():
    """Real 36-char placements p=2..9: R=1, measure and split sanity.

    Arithmetic only; exponents are asserted, not printed (counts-only
    output discipline). Baby budget m=2**24 as in seat 196: choose
    v=min(W, m), u=floor(m/v) so u*v <= m at every placement, and
    giant-per-fragment ~= M/m = 2**21.113.
    """
    global checks
    log2_58 = math.log2(58)
    m_exp = 24.0
    for p in range(2, 10):
        s = 52 - p - 36
        log2_w = s * log2_58 - 40.0
        log2_b = 296.0 - (52 - p) * log2_58
        log2_m = log2_b + log2_w
        assert abs(log2_m - (256.0 - 36 * log2_58)) < 1e-9, "measure"
        assert max(0, p - 12) == 0, "R=1 at production placements"
        v_exp = min(log2_w, m_exp)
        u_exp = m_exp - v_exp
        assert u_exp <= log2_b + 1.0, "baby i-split fits interval count"
        giant_exp = (log2_b - u_exp) + max(0.0, log2_w - v_exp)
        assert abs(giant_exp - (log2_m - m_exp)) < 1.0, "giant ~= M/m"
        checks += 4
    print("pricing_placements=8")


def main():
    pricing_asserts()
    # Leg A: full range, L=40 p=5, W_count in {2,3} so v=3 covers it;
    # u=2048 -> baby 6144, giant ~2**20.675/2048 ~ 819.
    rc = run_leg("full_L40_p5", 5, 40,
                 synthetic_scalar(b"seat201 synthetic A"), 2048, 3)
    if rc:
        return rc
    # Leg B: windowed 36-char at p=8, 8192 intervals, W_count ~116;
    # u=64, v=29 splits both dimensions -> baby 1856, giant <= 640.
    rc = run_leg("window_L36_p8", 8, 36,
                 synthetic_scalar(b"seat201 synthetic B"), 64, 29,
                 window=4096)
    if rc:
        return rc
    # Leg C: union, L=41 p=4 full range, 1 planted + 3 decoys, one
    # shared baby table (u=256, v=3 -> baby 768, giant ~113/fragment).
    rc = run_leg("union_L41_p4", 4, 41,
                 synthetic_scalar(b"seat201 synthetic C"), 256, 3,
                 decoy_labels=(b"seat201 decoy 1", b"seat201 decoy 2",
                               b"seat201 decoy 3"))
    if rc:
        return rc
    assert checks <= CAP, "synthetic check cap"
    print("total synthetic_checks=%d cap=%d hits=0 synthetic_ok=1"
          % (checks, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
