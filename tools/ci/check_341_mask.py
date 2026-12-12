"""Seat 341 (batch 35): 36-char mask arithmetic formal classes.

Counts only. Constructs no key/fragment candidate, checks no oracle,
prints no candidate string. It enumerates only integer arithmetic
objects (placements, gap triples, token-window pairs, rounding
variants) implied by each formal reading of the mask
******9vw04********************9vw04 (36 chars) against WIF lengths
51/52, so the classes in experiments/batch-35/agent-341.md carry
exact counts instead of hand-waved ones.

Controls (mandatory; no extraction is performed by this seat):
  * permuted star runs (20,6) in place of (6,20): placement counts
    must be identical, showing placement counting alone is no
    evidence for the observed run order;
  * literal token vs repaired token Base58 membership counts
    (literal subcase is proof-dead, seat 140/242; repair itself is
    seat 342's scope, taken here only as a stated condition).

Hard cap: at most 20,000 enumerated arithmetic objects in total,
asserted (planned < 5,000). Pure stdlib. Not run locally
(workspace law: CI is the judge); numbers pending coordinator CI.
"""
from fractions import Fraction
from math import comb, floor, ceil

MASK = "******9vw04********************9vw04"
TOKEN = "9vw04"
REPAIRED = "9vwo4"
BASE58 = set("123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz")
CAP = 20000
enumerated = 0


def count(n=1):
    global enumerated
    enumerated += n
    assert enumerated <= CAP, "cap exceeded"


def star_runs(mask):
    runs, cur = [], 0
    for ch in mask:
        if ch == "*":
            cur += 1
        elif cur:
            runs.append(cur)
            cur = 0
    if cur:
        runs.append(cur)
    return runs


def placements(length, frag_len):
    """Start offsets p of a contiguous frag_len block in length."""
    out = []
    for p in range(length - frag_len + 1):
        count()
        out.append(p)
    return out


def gap_triples(length, min_a=0, min_b=0, min_c=0):
    """(a,b,c) >= minima with a+b+c = length-10 (two 5-char tokens)."""
    total = length - 10
    n = 0
    for a in range(min_a, total + 1):
        for b in range(min_b, total - a + 1):
            c = total - a - b
            if c >= min_c:
                count()
                n += 1
    return n


def window_pairs(length, spacing=None):
    """Non-overlapping 5-char token window start pairs (s,t), t>=s+5.

    spacing=None: any spacing. spacing=d: t-s == d exactly.
    """
    n = 0
    starts = range(length - 5 + 1)
    for s in starts:
        for t in starts:
            if t < s + 5:
                continue
            if spacing is not None and t - s != spacing:
                continue
            count()
            n += 1
    return n


def main():
    assert len(MASK) == 36, len(MASK)
    runs = star_runs(MASK)
    assert runs == [6, 20], runs
    token_starts = [i for i in range(len(MASK) - 4)
                    if MASK[i:i + 5] == TOKEN]
    assert token_starts == [6, 31], token_starts
    print("mask_len=36 star_runs=6,20 stars_total=26 token_starts=6,31 "
          "token_spacing=25 known_token_chars=10 max_known_run=5")

    # Control 1: literal vs repaired token Base58 membership.
    lit = sum(1 for ch in TOKEN if ch in BASE58)
    rep = sum(1 for ch in REPAIRED if ch in BASE58)
    assert (lit, rep) == (4, 5), (lit, rep)
    print(f"control_base58_membership literal={lit}/5 repaired={rep}/5")

    for length in (51, 52):
        omitted = length - 36
        ps = placements(length, 36)
        interior = [p for p in ps if p > 0 and length - (p + 36) > 0]
        centred = [p for p in ps if abs(p - (length - (p + 36))) <= 1]
        print(f"L={length} omitted={omitted} placements={len(ps)} "
              f"p_range={ps[0]}..{ps[-1]} interior={len(interior)} "
              f"centred={len(centred)} centred_p={centred} "
              f"token1_starts={ps[0] + 6}..{ps[-1] + 6} "
              f"token2_starts={ps[0] + 31}..{ps[-1] + 31}")
        assert len(ps) == omitted + 1
        assert len(interior) == omitted - 1

        # Control 2: permuted runs (20,6) give identical placement count.
        perm = placements(length, 20 + 5 + 6 + 5)
        assert len(perm) == len(ps)
        print(f"L={length} control_permuted_runs_placements={len(perm)}")

        # Full-WIF gap triples: unconstrained, and mask-as-minima.
        free = gap_triples(length)
        minima = gap_triples(length, min_a=6, min_b=20, min_c=0)
        assert free == comb(length - 8, 2), (length, free)
        assert minima == comb(omitted + 2, 2), (length, minima)
        print(f"L={length} gap_triples_free={free} "
              f"gap_triples_mask_minima={minima} "
              f"extra_chars_to_distribute={omitted}")

        # Token-window pairs: any spacing, exact mask spacing,
        # exact spacing with head>=6 (the fragment placements again).
        any_pair = window_pairs(length)
        exact = window_pairs(length, spacing=25)
        exact_head = sum(1 for s in range(6, length - 5 + 1)
                         if s + 25 <= length - 5)
        count(exact_head)
        assert any_pair == free, (length, any_pair, free)
        assert exact == length - 29, (length, exact)
        assert exact_head == len(ps), (length, exact_head)
        print(f"L={length} token_window_pairs_any={any_pair} "
              f"exact_spacing25={exact} exact_spacing_head_ge6={exact_head}")

        # Deletion/truncation: extra concentrated in exactly one gap.
        deletion = 3  # (a+omitted,20,0), (6,20+omitted,0), (6,20,omitted)
        count(deletion)
        print(f"L={length} deletion_gap_triples={deletion} "
              f"prefix_fragment_gap=6,20,{omitted} "
              f"suffix_fragment_gap={6 + omitted},20,0")

        # Scaled readings (variants counted, none endorsed).
        # S3: star runs scaled to fill length-10, floor/ceil rounding
        # preserving the sum.
        factor = Fraction(length - 10, 26)
        head_exact, mid_exact = 6 * factor, 20 * factor
        s3 = [(a, length - 10 - a)
              for a in {floor(head_exact), ceil(head_exact)}
              if length - 10 - a in {floor(mid_exact), ceil(mid_exact)}]
        count(len(s3))
        # S4: token starts scaled by length/36, floor/ceil rounding.
        s1, s2 = Fraction(6 * length, 36), Fraction(31 * length, 36)
        s4 = [(a, b) for a in {floor(s1), ceil(s1)}
              for b in {floor(s2), ceil(s2)} if b >= a + 5 and b + 5 <= length]
        count(len(s4))
        # S2 shortfall: runs scaled by length/36, tokens fixed at 5.
        shortfall = length - (26 * Fraction(length, 36) + 10)
        print(f"L={length} scaled_S3_variants={len(s3)} {sorted(s3)} "
              f"scaled_S4_variants={len(s4)} {sorted(s4)} "
              f"scaled_S2_shortfall={shortfall} "
              f"scaled_token_len={Fraction(5 * length, 36)}")

    print(f"enumerated_objects={enumerated} cap={CAP} "
          f"candidates_checked=0 hits=0")
    assert enumerated <= CAP


if __name__ == "__main__":
    main()
