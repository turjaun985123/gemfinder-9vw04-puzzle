#!/usr/bin/env python3
"""Seat 416: negative controls for seats 414-415 (S1 nonce relations).

Pure stdlib, synthetic data only, counts only. No real fixture, spend,
signature, or puzzle candidate is read or constructed. Synthetic
scalars/nonces are hash-derived in-script and never printed.

Relation surface mirrored from seat 371 / agent-328 (the surface
414-415 run on real fixtures):
  seat 414: same-k / k2 = -k1, both visible as r1 == r2;
  seat 415: affine box k2 = a*k1 + b, a in {-2,-1,1,2},
            b in [-1024, 1024]  (8,196 relations per pair, cap 10,000).

Negative controls (24 pairs = 8 categories x 3 replicates) must ALL
return null on the affine box. Categories:
  same_key_unrelated_nonces   one synthetic key, unrelated k1/k2
  unrelated_keys              two synthetic keys, verify vs first key
  shuffled_pool_pairing       spends from a synthetic pool re-paired
                              across keys (permuted pairing), vs first key
  shuffled_sighash_planted    planted same-k pair, z1/z2 swapped
                              (r1 == r2 by construction; the affine
                              leg, not r-equality, is what must null)
  shuffled_components         r/s components crossed between spends
  shuffled_spend_order        unrelated pair with spend order swapped
  unrelated_sighash           planted same-k pair, z2 replaced by an
                              unrelated z (r1 == r2 by construction)
  cross_key_shuffled_sighash  two keys, sighashes swapped, vs first key

Positive controls (5 pairs) prove the checker is not vacuous: planted
same-k, k2 = -k1, a=2/b=17, a=-2/b=-1024 (box corner), a=1/b=1024
(box edge) must each hit at least once. Positive-control hits are
synthetic algebra checks, not puzzle hits; the final line stays
candidates 0 hits 0.

A negative-control hit fails CI: it indicts the checker or its wiring,
never the puzzle, and must not be reinterpreted as a relation.
"""
import hashlib
import sys

# secp256k1 domain parameters (public constants).
P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
G = (0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
     0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8)

A_VALUES = (-2, -1, 1, 2)
B_MIN, B_MAX = -1024, 1024
RELATIONS_PER_PAIR = len(A_VALUES) * (B_MAX - B_MIN + 1)  # 8196
assert RELATIONS_PER_PAIR <= 10000
REPLICATES = 3


# ---------- EC arithmetic (affine; None = point at infinity) ----------
def ec_add(p1, p2):
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2 and (y1 + y2) % P == 0:
        return None
    if p1 == p2:
        lam = (3 * x1 * x1) * pow(2 * y1, -1, P) % P
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, P) % P
    x3 = (lam * lam - x1 - x2) % P
    return (x3, (lam * (x1 - x3) - y1) % P)


def ec_mul(k, point=G):
    k %= N
    result = None
    addend = point
    while k:
        if k & 1:
            result = ec_add(result, addend)
        addend = ec_add(addend, addend)
        k >>= 1
    return result


# ---------- relation box (same algebra as seat 371) ----------
def relation_hits(r1, s1, z1, r2, s2, z2, q_point):
    """Count (a,b) in the box whose implied scalar verifies vs q.

    s_i = k_i^-1 (z_i + r_i d);  k2 = a*k1 + b  =>
    d * (r2/s2 - a*r1/s1) = a*z1/s1 + b - z2/s2   (mod N)
    d is affine in b, so d(b)*G walks by a fixed step point.
    Returns (hits, degenerate_a_count). Never prints a scalar.
    """
    hits = 0
    degenerate = 0
    inv_s1 = pow(s1, -1, N)
    inv_s2 = pow(s2, -1, N)
    for a in A_VALUES:
        coef = (r2 * inv_s2 - a * r1 * inv_s1) % N
        const0 = (a * z1 * inv_s1 - z2 * inv_s2) % N
        if coef == 0:
            degenerate += 1
            continue
        inv_coef = pow(coef, -1, N)
        d0_point = ec_mul(const0 * inv_coef % N)
        step_point = ec_mul(inv_coef)
        point = ec_add(d0_point, ec_mul(B_MIN % N, step_point))
        for _b in range(B_MIN, B_MAX + 1):
            if point is not None and point == q_point:
                hits += 1
            point = ec_add(point, step_point)
    return hits, degenerate


# ---------- synthetic spends ----------
def _scalar(label):
    v = int.from_bytes(hashlib.sha256(label).digest(), "big") % (N - 1)
    return v + 1


def _spend(tag, rep, slot):
    """One synthetic spend: (d, k, z, r, s), all hash-derived."""
    base = ("seat416-%s-%d-%d" % (tag, rep, slot)).encode()
    d = _scalar(base + b"-key")
    k = _scalar(base + b"-nonce")
    z = _scalar(base + b"-z")
    r, s = _sign(d, k, z)
    return d, k, z, r, s


def _sign(d, k, z):
    assert 1 <= k % N < N, "synthetic nonce range"
    r = ec_mul(k)[0] % N
    assert r != 0, "synthetic r must be nonzero"
    s = pow(k % N, -1, N) * (z + r * d) % N
    assert s != 0, "synthetic s must be nonzero"
    return r, s


def _pair(r1, s1, z1, r2, s2, z2, q, expect_r_equal):
    return (r1, s1, z1, r2, s2, z2, q, expect_r_equal)


def negative_pairs():
    """Yield (category, pair) for every negative control."""
    for rep in range(REPLICATES):
        # One key, unrelated nonces.
        d, _k1, z1, r1, s1 = _spend("samekey", rep, 0)
        _d, _k2, z2, r2, s2 = _spend("samekey", rep, 1)
        r2, s2 = _sign(d, _k2, z2)
        yield ("same_key_unrelated_nonces",
               _pair(r1, s1, z1, r2, s2, z2, ec_mul(d), False))

        # Two unrelated keys, verified against the first key.
        d1, _k1, z1, r1, s1 = _spend("unrel", rep, 0)
        _d2, _k2, z2, r2, s2 = _spend("unrel", rep, 1)
        yield ("unrelated_keys",
               _pair(r1, s1, z1, r2, s2, z2, ec_mul(d1), False))

        # Shuffled pool: spend 0 re-paired with spend 2 of a 4-pool,
        # i.e. a pairing no single key ever produced.
        pool = [_spend("pool", rep, i) for i in range(4)]
        d0, _k0, z0, r0, s0 = pool[0]
        _d2, _k2, z2, r2, s2 = pool[2]
        yield ("shuffled_pool_pairing",
               _pair(r0, s0, z0, r2, s2, z2, ec_mul(d0), False))

        # Planted same-k, sighashes swapped. r1 == r2 by construction;
        # only the affine leg is required to null here.
        d, k, z1, r1, s1 = _spend("shufz", rep, 0)
        _d, _k, z2, _r, _s = _spend("shufz", rep, 1)
        r2, s2 = _sign(d, k, z2)
        assert z1 != z2, "shuffled-sighash control needs distinct z"
        yield ("shuffled_sighash_planted",
               _pair(r1, s1, z2, r2, s2, z1, ec_mul(d), True))

        # r/s components crossed between two same-key spends.
        d, k1, z1, r1, s1 = _spend("shufcomp", rep, 0)
        _d, k2, z2, r2, s2 = _spend("shufcomp", rep, 1)
        r2, s2 = _sign(d, k2, z2)
        yield ("shuffled_components",
               _pair(r1, s2, z1, r2, s1, z2, ec_mul(d), False))

        # Unrelated same-key pair, spend order swapped.
        d, _k1, z1, r1, s1 = _spend("shufford", rep, 0)
        _d, k2, z2, _r, _s = _spend("shufford", rep, 1)
        r2, s2 = _sign(d, k2, z2)
        yield ("shuffled_spend_order",
               _pair(r2, s2, z2, r1, s1, z1, ec_mul(d), False))

        # Planted same-k, second sighash replaced by an unrelated z.
        d, k, z1, r1, s1 = _spend("unrelz", rep, 0)
        _d, _k, z2, _r, _s = _spend("unrelz", rep, 1)
        z3 = _scalar(("seat416-unrelz-%d-z3" % rep).encode())
        r2, s2 = _sign(d, k, z2)
        assert z3 not in (z1, z2), "replacement z must be unrelated"
        yield ("unrelated_sighash",
               _pair(r1, s1, z1, r2, s2, z3, ec_mul(d), True))

        # Two keys, sighashes swapped across keys, vs first key.
        d1, _k1, z1, r1, s1 = _spend("crossz", rep, 0)
        _d2, _k2, z2, r2, s2 = _spend("crossz", rep, 1)
        assert z1 != z2, "cross-key control needs distinct z"
        yield ("cross_key_shuffled_sighash",
               _pair(r1, s1, z2, r2, s2, z1, ec_mul(d1), False))


def positive_pairs():
    """Yield (category, pair); each must hit at least once."""
    d, k, z1, r1, s1 = _spend("planted", 0, 0)
    _d, _k, z2, _r, _s = _spend("planted", 0, 1)
    q = ec_mul(d)

    r2, s2 = _sign(d, k, z2)                       # same-k (414)
    yield ("planted_same_k",
           _pair(r1, s1, z1, r2, s2, z2, q, True))

    r2, s2 = _sign(d, N - k, z2)                   # k2 = -k1 (414)
    yield ("planted_negated_k",
           _pair(r1, s1, z1, r2, s2, z2, q, True))

    r2, s2 = _sign(d, (2 * k + 17) % N, z2)        # a=2, b=17 (415)
    yield ("planted_affine_a2_b17",
           _pair(r1, s1, z1, r2, s2, z2, q, False))

    r2, s2 = _sign(d, (-2 * k - 1024) % N, z2)     # box corner (415)
    yield ("planted_affine_a-2_b-1024",
           _pair(r1, s1, z1, r2, s2, z2, q, False))

    r2, s2 = _sign(d, (k + 1024) % N, z2)          # box edge (415)
    yield ("planted_affine_a1_b1024",
           _pair(r1, s1, z1, r2, s2, z2, q, False))


def run(pairs, expect_hit):
    """Run one control set; return aggregate counts. Asserts per pair."""
    stats = {}
    for category, (r1, s1, z1, r2, s2, z2, q, expect_r_equal) in pairs:
        r_equal = 1 if r1 == r2 else 0
        assert r_equal == (1 if expect_r_equal else 0), \
            category + ": r-equality expectation failed"
        hits, degenerate = relation_hits(r1, s1, z1, r2, s2, z2, q)
        if expect_hit:
            assert hits >= 1, category + ": planted control failed to fire"
        else:
            assert hits == 0, category + ": negative control must be null"
        row = stats.setdefault(category, [0, 0, 0, 0])
        row[0] += 1                    # pairs
        row[1] += hits                 # relation hits
        row[2] += r_equal              # r1 == r2 count
        row[3] += degenerate           # degenerate a count
    for category in sorted(stats):
        pairs_n, hits, r_equal, degenerate = stats[category]
        print(category, "pairs", pairs_n,
              "relations", pairs_n * RELATIONS_PER_PAIR,
              "relation_hits", hits,
              "r_equal", r_equal,
              "degenerate_a", degenerate)
    total_pairs = sum(row[0] for row in stats.values())
    total_hits = sum(row[1] for row in stats.values())
    total_r_equal = sum(row[2] for row in stats.values())
    return total_pairs, total_hits, total_r_equal


def main():
    neg_pairs, neg_hits, neg_r_equal = run(negative_pairs(), False)
    assert neg_pairs == 8 * REPLICATES, "negative category census"
    assert neg_hits == 0, "negative controls must return null"
    # Only the two planted-same-k categories carry r1 == r2, and only
    # because their r values are genuinely shared; the affine leg
    # still nulled on the shuffled/replaced sighash.
    assert neg_r_equal == 2 * REPLICATES, "negative r-equality census"
    print("negative_pairs", neg_pairs,
          "negative_relations", neg_pairs * RELATIONS_PER_PAIR,
          "negative_relation_hits", neg_hits,
          "negative_r_equal", neg_r_equal)

    pos_pairs, pos_hits, pos_r_equal = run(positive_pairs(), True)
    assert pos_pairs == 5, "positive category census"
    assert pos_hits >= pos_pairs, "every planted control must fire"
    assert pos_r_equal == 2, "same-k and negated-k share r"
    print("positive_pairs", pos_pairs,
          "positive_relations", pos_pairs * RELATIONS_PER_PAIR,
          "positive_relation_hits", pos_hits,
          "positive_r_equal", pos_r_equal)

    print("control_pairs_total", neg_pairs + pos_pairs,
          "control_relations_total",
          (neg_pairs + pos_pairs) * RELATIONS_PER_PAIR)
    print("CONTROLS_416_PASS=1")
    print("candidates 0 hits 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
