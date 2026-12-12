"""Seat 315 negative-control re-proof: wrong fragment returns null.

Synthetic / arithmetic only. No real extraction, fragment, candidate,
scalar or key is generated, checked against the target, or printed.
Counts only; hard cap 20,000 synthetic checks. CI is the judge; this
script was not run locally by its author.

Re-proof target (experiments/batch-32/agent-315.md): seat 208 proved
the wrong-fragment null for the UNTILED rectangle and seat 289 proved
negation tiling at toy scale with a far decoy, but 289's solve()
silently discarded out-of-rectangle candidates and neither leg ran a
wrong-fragment UNION under the tiled centre enumeration with
completed == planned accounting (agent-296 gate G7, negative-control
component). This script closes that component at the seat-289
geometry (64x36 rectangle, inclusive baby 17x10 = 170, 10 centres):

  A coverage: every rectangle cell is centre +/- baby (positive
    completeness pairing -- a null from a solver that finds nothing
    is evidence of nothing);
  B union controls: for 7 planted synthetic scalars (minus-branch,
    plus-branch, top row, bottom row, boundary column, both
    corners), a 6-fragment union containing the true fragment
    recovers exactly the planted scalar in-rectangle, while the
    5-fragment wrong-only union (far shifts only, seat-208 rule)
    returns raw_x = 0, verified_in = 0, verified_out = 0 with
    completed centres == planned centres -- a completed null, not
    an early exit;
  C wrong target: gap-residue synthetic targets searched against
    true + wrong fragments return the same triple zero;
  D overshoot classification: synthetic scalars in centre +/- baby
    coverage but outside the rectangle surface as verified_out
    (the RELATION_HIT-shaped counter), never silently dropped and
    never counted as in-rectangle hits;
  E arithmetic: real-parameter accidental-membership exponent at
    F = 169 and the adjacent-fragment exclusion bound (seat 208).

Wrong-fragment shifts are far by construction (residue D/2, or
magnitude separation beyond coverage span), so every null below is
deterministic by a residue/magnitude argument, not sampled. Adjacent
fragment values (r +/- 1) are deliberately NOT used as controls:
their free-checksum supersets overlap the true set in a sliver
(leg E), so a raw collision there is correct solver behaviour.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402  (Jacobian EC machinery only)

P, N = harness.P, harness.N
CAP = 20000
checks = 0

# Seat-289 synthetic geometry, reused verbatim for comparability:
# k = A_OFF + i*D + j, i < B_CNT, j < W_CNT, D > W.
A_OFF = 1000000
D_STEP = 1000
B_CNT, W_CNT = 64, 36
U_BLK, V_BLK = 16, 9
A_BLK, C_BLK = B_CNT // U_BLK, W_CNT // V_BLK   # 4 x 4 = 16 blocks

# Far wrong-fragment shifts (seat-208 far-shift rule): residue D/2
# both ways, and same-residue magnitude separation both ways. Every
# shifted coverage set is disjoint from every planted scalar by the
# residue/magnitude argument in agent-315.md section 2.
WRONG_SHIFTS = (500, -500, 250000, -250000, 500000)


def baby_offsets():
    """Inclusive grid: (U+1)(V+1) offsets i0*D + j0 (seat 289)."""
    return [i0 * D_STEP + j0
            for i0 in range(U_BLK + 1) for j0 in range(V_BLK + 1)]


def centres():
    """Diagonal-pair giant centres, scalar offsets (seat 289)."""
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


def affine_x(pt):
    if pt is None:
        return None
    return harness._affine(pt)[0]


def neg(pt):
    if pt is None:
        return None
    return (pt[0], (-pt[1]) % P, pt[2])


def search_fragment(a_off, target_pt, target_pub, baby_table, ctrs):
    """One tiled fragment search with full counter discipline.

    Returns (planned, completed, raw_x, verified_in, verified_out).
    Nothing is discarded: every raw x-match is reconstructed both
    signs, pubkey-verified, and classified in- vs out-of-rectangle
    by the range check, not by sign (seat 289 / agent-296 section 2).
    """
    global checks
    planned = len(ctrs)
    completed = 0
    raw_x = 0
    verified_in = set()
    verified_out = set()
    for c in ctrs:
        q = harness.jac_add(target_pt,
                            neg(harness.jac_mul_g((a_off + c) % N)))
        completed += 1
        checks += 1
        for b in baby_table.get(affine_x(q), []):
            raw_x += 1
            for cand in (a_off + c + b, a_off + c - b):
                checks += 1
                if cand <= 0 or cand >= N:
                    continue
                if harness.pubkey_fast(cand) == target_pub:
                    if in_rectangle(cand - a_off):
                        verified_in.add(cand)
                    else:
                        verified_out.add(cand)
    return planned, completed, raw_x, verified_in, verified_out


def search_union(a_offs, target_pt, target_pub, baby_table, ctrs):
    """Search a fragment union; aggregate counters, keep per-fragment
    raw counts so a wrong fragment cannot hide inside a union total."""
    planned = completed = raw_x = 0
    verified_in = set()
    verified_out = set()
    per_fragment_raw = []
    for a_off in a_offs:
        p, done, raw, v_in, v_out = search_fragment(
            a_off, target_pt, target_pub, baby_table, ctrs)
        planned += p
        completed += done
        raw_x += raw
        per_fragment_raw.append(raw)
        verified_in |= v_in
        verified_out |= v_out
    return (planned, completed, raw_x, per_fragment_raw,
            verified_in, verified_out)


def leg_coverage(baby, ctrs):
    """A: positive completeness at this geometry (seat-289 leg A)."""
    global checks
    assert len(baby) == (U_BLK + 1) * (V_BLK + 1), "baby size"
    assert len(ctrs) == (A_BLK // 2) * (C_BLK + 1), "centre count"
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
    # Coverage span bounds used by the magnitude-separation argument:
    # min centre-baby = -9, max centre+baby = 64045 at this geometry.
    assert min(covered) == -9, "coverage min"
    assert max(covered) == 64045, "coverage max"
    checks += 2
    print("coverage_cells=%d centres=%d baby=%d"
          % (cells, len(ctrs), len(baby)))


def leg_union_controls(baby_table, ctrs):
    """B: positive union recovers; wrong-only union completed-null."""
    global checks
    # (i, j): minus block, plus block, top row, bottom row,
    # boundary column i=32, corner (0,0), far corner (63,35).
    planted_ij = [(3, 2), (20, 15), (5, 33), (21, 4),
                  (32, 10), (0, 0), (63, 35)]
    wrong_offs = [A_OFF + s for s in WRONG_SHIFTS]
    pos_recovered = neg_null = 0
    total_planned = total_completed = 0
    for idx, (i, j) in enumerate(planted_ij):
        k_syn = A_OFF + i * D_STEP + j
        target_pub = harness.pubkey_fast(k_syn)
        if target_pub == harness.TARGET_PUB:
            print("HIT")
            return 2
        target_pt = harness.jac_mul_g(k_syn)

        # Positive union: true fragment inserted at a rotating slot
        # among the wrong ones (routing/order independence).
        union = list(wrong_offs)
        union.insert(idx % (len(wrong_offs) + 1), A_OFF)
        planned, done, raw, per_raw, v_in, v_out = search_union(
            union, target_pt, target_pub, baby_table, ctrs)
        assert done == planned == 6 * len(ctrs), "positive completed"
        assert v_in == {k_syn}, "positive union exact recovery"
        assert v_out == set(), "positive union no overshoot verified"
        # Every wrong fragment inside the positive union is raw-null;
        # only the true fragment's slot may carry raw matches.
        true_slot = union.index(A_OFF)
        for slot, frag_raw in enumerate(per_raw):
            if slot != true_slot:
                assert frag_raw == 0, "wrong fragment raw null in union"
        assert per_raw[true_slot] >= 1, "true fragment raw match"
        pos_recovered += 1
        total_planned += planned
        total_completed += done
        checks += 4

        # Negative union: wrong fragments only, same target. The
        # null must be completed (done == planned) and triple-zero:
        # no raw x-match, no in-rectangle verified, no overshoot
        # verified. Anything else is a solver bug by construction.
        planned, done, raw, per_raw, v_in, v_out = search_union(
            wrong_offs, target_pt, target_pub, baby_table, ctrs)
        assert done == planned == 5 * len(ctrs), "negative completed"
        assert raw == 0 and per_raw == [0] * len(wrong_offs), \
            "wrong-fragment union raw null"
        assert v_in == set(), "wrong-fragment union verified_in null"
        assert v_out == set(), "wrong-fragment union verified_out null"
        neg_null += 1
        total_planned += planned
        total_completed += done
        checks += 4
    print("planted=%d positive_recovered=%d wrong_union_null=%d "
          "planned_centres=%d completed_centres=%d"
          % (len(planted_ij), pos_recovered, neg_null,
             total_planned, total_completed))
    return 0


def leg_wrong_target(baby_table, ctrs):
    """C: gap-residue targets vs true + wrong fragments: triple zero.

    Residue 250 is disjoint from coverage residues [-9, 45] mod D
    and from the D/2-shifted coverage residues [491, 545] mod D;
    far shifts are magnitude-separated. Deterministic null."""
    global checks
    union = [A_OFF] + [A_OFF + s for s in WRONG_SHIFTS]
    nulls = 0
    for i in (0, 21, 63):
        k_gap = A_OFF + i * D_STEP + 250
        target_pub = harness.pubkey_fast(k_gap)
        if target_pub == harness.TARGET_PUB:
            print("HIT")
            return 2
        target_pt = harness.jac_mul_g(k_gap)
        planned, done, raw, per_raw, v_in, v_out = search_union(
            union, target_pt, target_pub, baby_table, ctrs)
        assert done == planned == 6 * len(ctrs), "gap completed"
        assert raw == 0 and v_in == set() and v_out == set(), \
            "wrong target triple-zero null"
        nulls += 1
        checks += 2
    print("wrong_target_null=%d" % nulls)
    return 0


def leg_overshoot(baby_table, ctrs):
    """D: coverage-but-outside-rectangle scalars surface as
    verified_out, never dropped (seat-289 solve() gap) and never
    counted in-rectangle. k = A_OFF - 9 is centre (16,0) minus baby
    (16,9); k = A_OFF + 64045 is centre (48,36) plus baby (16,9)."""
    global checks
    surfaced = 0
    for k_out in (A_OFF - 9, A_OFF + 64045):
        assert not in_rectangle(k_out - A_OFF), "planted outside"
        target_pub = harness.pubkey_fast(k_out)
        if target_pub == harness.TARGET_PUB:
            print("HIT")
            return 2
        target_pt = harness.jac_mul_g(k_out)
        planned, done, raw, v_in, v_out = search_fragment(
            A_OFF, target_pt, target_pub, baby_table, ctrs)
        assert done == planned == len(ctrs), "overshoot completed"
        assert raw >= 1, "overshoot raw match exists"
        assert v_in == set(), "overshoot not in-rectangle"
        assert v_out == {k_out}, "overshoot verified_out exact"
        surfaced += 1
        checks += 4
    print("overshoot_surfaced=%d" % surfaced)
    return 0


def leg_arithmetic():
    """E: real-parameter pricing + adjacent-control exclusion."""
    global checks
    log2_58 = math.log2(58.0)
    # Accidental membership per fragment-placement, L = 36.
    assert abs(-36.0 * log2_58 - (-210.887)) < 0.01, "membership exp"
    # Union bound at the censused F = 169 (agent-296), 8 placements,
    # x-only factor 2: still below 2**-199 (seat 208 used F = 210).
    exp = -36.0 * log2_58 + 1.0 + math.log2(8 * 169)
    assert exp < -199.0, "union chance-hit exponent F=169"
    # Adjacent supersets overlap by (2**32 - 1)/2**40 scalar units:
    # nonzero, hence r +/- 1 is excluded as a negative control;
    # far shifts (early-character change) are provably disjoint.
    assert 0.0 < (2**32 - 1) / 2**40 < 0.004, "adjacent overlap"
    # Free-checksum superset widening worst case s = 7 (p = 9).
    assert 1.0 + 2**32 / 58**7 < 1.002, "superset widening p=9"
    checks += 4
    print("arithmetic_ok=1")


def main():
    global checks
    baby = baby_offsets()
    ctrs = centres()
    leg_coverage(baby, ctrs)
    baby_table = {}
    for b in baby:
        baby_table.setdefault(
            affine_x(harness.jac_mul_g(b % N)), []).append(b)
        checks += 1
    for leg in (leg_union_controls, leg_wrong_target, leg_overshoot):
        rc = leg(baby_table, ctrs)
        if rc != 0:
            return rc
    leg_arithmetic()
    assert checks <= CAP, "synthetic check cap"
    print("total synthetic_checks=%d cap=%d hits=0" % (checks, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
