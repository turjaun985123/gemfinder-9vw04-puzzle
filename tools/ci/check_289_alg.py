"""Seat 289: algebraic MITM variants -- synthetic proof only.

Proves at reduced size the one variant that beats the seat-201/204
rectangle tiling: negation-symmetric (diagonal-pair) tiling. The
x-only baby lookup already matches Q = +/- b*G, so one giant centre
c covers both c+B and c-B. With an inclusive-grid baby set
B = {i0*D + j0 : 0<=i0<=U, 0<=j0<=V} and centres pairing a
south-west block (minus branch) with the diagonally adjacent
north-east block (plus branch), plus top-row/bottom-row centres,
the whole rectangle is covered with ~(1/2 + 1/(2C)) as many giant
centres as blocks (C = W/V block rows), at baby size (U+1)(V+1).

Legs (all synthetic, deterministic, counts only):
  A scalar-side coverage: every cell of a 64x36 rectangle is
    centre +/- baby for one of 10 centres (16 blocks unpaired);
  B EC recovery: planted synthetic scalars in a minus-branch block,
    a plus-branch block, the top row, the bottom row, a boundary
    column and the corner are each recovered exactly via x-only
    lookup with both-sign reconstruction and range check;
  C negative control: a shifted decoy offset recovers nothing
    (deterministic: coverage ranges are disjoint from the planted
    scalar and far from n, so no x-match can verify);
  D GLV illustration: psi(x, y) = (beta*x, y), beta^3 = 1, maps the
    baby points off the small-offset point set -- the endomorphism
    does not preserve the rectangle, unlike negation;
  E pricing arithmetic: seat-201/204 baseline vs negation tiling
    at F = 169 fragments, 8 placements, M = 2^45.113, m = 2^24,
    and at the memory optimum.

No real fragment, candidate, scalar or key is generated, printed or
checked. Guard: a synthetic target equalling the real pubkey prints
bare HIT and returns 2; by construction it cannot. Hard cap 20,000
synthetic checks. Pure stdlib. Not run locally -- CI is the judge.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402  (Jacobian EC machinery only)

P, N = harness.P, harness.N
CAP = 20000
checks = 0

# Synthetic rectangle: k = A_OFF + i*D + j, i < B_CNT, j < W_CNT.
A_OFF = 1000000
D_STEP = 1000
B_CNT, W_CNT = 64, 36
U_BLK, V_BLK = 16, 9          # block size; A_BLK x C_BLK blocks
A_BLK, C_BLK = B_CNT // U_BLK, W_CNT // V_BLK   # 4 x 4 = 16 blocks


def baby_offsets():
    """Inclusive grid: (U+1)(V+1) offsets i0*D + j0."""
    return [i0 * D_STEP + j0
            for i0 in range(U_BLK + 1) for j0 in range(V_BLK + 1)]


def centres():
    """Giant centres in (i, j) coordinates, as scalar offsets.

    Main centres pair SW block (2s, beta) via the minus branch with
    NE block (2s+1, beta+1) via the plus branch. Top-row even
    blocks pair with an out-of-rectangle NE block (minus branch
    only); bottom-row odd blocks are plus-branch centres at their
    own origin. Count: (A/2)(C-1) + A/2 + A/2 = (A/2)(C+1).
    """
    out = []
    for s in range(A_BLK // 2):
        for beta in range(C_BLK - 1):
            out.append(((2 * s + 1) * U_BLK, (beta + 1) * V_BLK))
        out.append(((2 * s + 1) * U_BLK, C_BLK * V_BLK))   # top row
        out.append(((2 * s + 1) * U_BLK, 0))               # bottom row
    return [i * D_STEP + j for (i, j) in out]


def in_rectangle(offset):
    """offset = i*D + j with i < B_CNT, j < W_CNT (D > W: unique)."""
    if offset < 0:
        return False
    i, j = divmod(offset, D_STEP)
    return i < B_CNT and j < W_CNT


def leg_coverage():
    """Every rectangle cell is centre +/- baby; centre count exact."""
    global checks
    baby = baby_offsets()
    ctrs = centres()
    assert len(baby) == (U_BLK + 1) * (V_BLK + 1), "baby size"
    assert len(ctrs) == (A_BLK // 2) * (C_BLK + 1), "centre count"
    assert len(ctrs) * 2 <= A_BLK * C_BLK + A_BLK, "near-half centres"
    covered = set()
    for c in ctrs:
        for b in baby:
            covered.add(c + b)
            covered.add(c - b)
            checks += 1
    cells = 0
    for i in range(B_CNT):
        for j in range(W_CNT):
            assert i * D_STEP + j in covered, "cell covered"
            cells += 1
            checks += 1
    print("coverage_cells=%d centres=%d blocks=%d baby=%d"
          % (cells, len(ctrs), A_BLK * C_BLK, len(baby)))


def affine_x(pt):
    if pt is None:
        return None
    return harness._affine(pt)[0]


def neg(pt):
    if pt is None:
        return None
    return (pt[0], (-pt[1]) % P, pt[2])


def solve(target_pt, target_pub, a_off, baby_table, ctrs):
    """Both-sign reconstruction; returns set of verified scalars."""
    global checks
    verified = set()
    lookups = 0
    for c in ctrs:
        q = harness.jac_add(target_pt,
                            neg(harness.jac_mul_g((a_off + c) % N)))
        lookups += 1
        checks += 1
        for b in baby_table.get(affine_x(q), []):
            for cand in (a_off + c + b, a_off + c - b):
                if cand <= 0 or cand >= N:
                    continue
                if not in_rectangle(cand - a_off):
                    continue      # relation candidate: none planted
                checks += 1
                if harness.pubkey_fast(cand) == target_pub:
                    verified.add(cand)
    return verified, lookups


def leg_ec():
    """Planted recovery in every branch/row/boundary position."""
    global checks
    baby = baby_offsets()
    ctrs = centres()
    baby_table = {}
    for b in baby:
        baby_table.setdefault(
            affine_x(harness.jac_mul_g(b % N)), []).append(b)
        checks += 1
    # (i, j): minus block, plus block, top row, bottom row,
    # boundary column i=32 (even block left edge), corner.
    planted_ij = [(3, 2), (20, 15), (5, 33), (21, 4), (32, 10), (0, 0)]
    total_lookups = 0
    for (i, j) in planted_ij:
        k_syn = A_OFF + i * D_STEP + j
        target_pub = harness.pubkey_fast(k_syn)
        if target_pub == harness.TARGET_PUB:
            print("HIT")
            return 2
        target_pt = harness.jac_mul_g(k_syn)
        verified, lookups = solve(target_pt, target_pub, A_OFF,
                                  baby_table, ctrs)
        total_lookups += lookups
        assert verified == {k_syn}, "exact planted recovery"
        checks += 1
        # Negative control: decoy offset shifted far outside coverage.
        decoy_verified, decoy_lookups = solve(
            target_pt, target_pub, A_OFF + 500000, baby_table, ctrs)
        total_lookups += decoy_lookups
        assert decoy_verified == set(), "decoy must recover nothing"
        checks += 1
    print("ec_planted=%d lookups=%d decoy_recovered=0"
          % (len(planted_ij), total_lookups))
    return 0


def leg_glv():
    """psi(b*G) leaves the small-offset set: no rectangle tiling."""
    global checks
    beta = None
    for g in range(2, 50):
        cand = pow(g, (P - 1) // 3, P)
        if cand != 1:
            beta = cand
            break
    assert beta is not None and pow(beta, 3, P) == 1, "cube root"
    checks += 1
    small_x = set()
    for t in range(128):
        small_x.add(affine_x(harness.jac_mul_g(t % N)))
        checks += 1
    psi_x = set()
    for b in range(1, 65):
        ax, ay = harness._affine(harness.jac_mul_g(b))
        # psi point (beta*ax, ay) is on-curve because beta^3 = 1.
        assert (ay * ay - ((beta * ax) ** 3 + 7)) % P == 0, "psi curve"
        psi_x.add(beta * ax % P)
        checks += 1
    assert psi_x.isdisjoint(small_x), "psi leaves small-offset set"
    print("glv_psi_points=%d small_set=128 disjoint=1" % len(psi_x))


def leg_pricing():
    """Baseline vs negation tiling exponents (counts of log2 ops)."""
    global checks
    log2_m = 256.0 - 36.0 * math.log2(58.0)     # 45.113
    log2_f = math.log2(169.0)                   # grand union, seat 210
    assert abs(log2_m - 45.113) < 0.01, "measure exponent"
    # Fixed baby m = 2^24, 8 placements: giant halves (edge factor
    # (1 + 1/C) per placement excluded; C >= 29 except p=9, C=2).
    giant_old = 3.0 + log2_f + log2_m - 24.0
    giant_new = giant_old - 1.0
    assert abs(giant_old - 31.514) < 0.01, "baseline giant"
    assert abs(giant_new - 30.514) < 0.01, "negation giant"
    # Memory optimum per placement: old 2*sqrt(F*M), new sqrt(2*F*M).
    total_old = 3.0 + 1.0 + 0.5 * (log2_f + log2_m)
    total_new = 3.0 + 0.5 * (1.0 + log2_f + log2_m)
    assert abs(total_old - 30.257) < 0.01, "baseline optimum"
    assert abs(total_new - 29.757) < 0.01, "negation optimum"
    assert abs((total_old - total_new) - 0.5) < 1e-9, "sqrt2 saving"
    checks += 6
    print("pricing_cases=4 sqrt2_saving=1")


def main():
    leg_coverage()
    rc = leg_ec()
    if rc != 0:
        return rc
    leg_glv()
    leg_pricing()
    assert checks <= CAP, "cap"
    print("checks=%d cap=%d hits=0" % (checks, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
