#!/usr/bin/env python3
"""Seat 414: S1 same-k / k2=-k1 re-assert on the real spend fixtures.

Extends check_371_nonce (agent-371 leg B, agent-328 S1). Pure stdlib,
no network. Counts only. A derived scalar is NEVER printed, logged, or
returned; a real relation prints RELATION_HIT and the hit count only.

Why re-assert a subset of 371's box (a in {-2,-1,1,2}, b in
[-1024,1024])? Two reasons, neither is new search space:

1. Degenerate blind spot in the box walk. relation_hits() skips an
   `a` entirely when coef = r2/s2 - a*r1/s1 == 0 (counted as
   degenerate_a). If coef == 0 and const0 + b == 0 for b = 0, the
   relation equation is satisfied by the true scalar but the walk
   never tests it. The direct closed forms below have no such skip:
   each relation is solved and point-checked unconditionally (a zero
   denominator is counted as degenerate, never silently dropped).
2. Prefix independence. agent-268's r prefixes (d546904c vs d410ce84)
   already imply r1 != r2, and k2 = +/-k1 forces x(k2*G) = x(k1*G),
   hence r1 == r2. So both relations are already closed on the
   recorded prefixes. This script re-derives that verdict from the
   archived raw transactions themselves -- fixture integrity (txid,
   amount, r prefix, witness pubkey, BIP143 sighash, ECDSA verify)
   is inherited from 371's load_fixture() -- instead of trusting the
   prefix record alone.

Closed forms (s_i = k_i^-1 (z_i + r_i d), solve the 2x2 system):
  same-k  (k2 =  k1): d =  (s2*z1 - s1*z2) / (s1*r2 - s2*r1)
  neg-k   (k2 = -k1): d = -(s2*z1 + s1*z2) / (s1*r2 + s2*r1)   (mod N)
Each implied scalar is checked only as a point against the target
pubkey. The formulas are applied whether or not r1 == r2, so the
test does not assume the prefix verdict it is re-asserting.

Fixture file (coordinator fetches raw txs OUTSIDE CI; CI is offline):
  data/tx_spend_fixtures.json   (schema in check_371_nonce docstring)
As of seat 414 that file is absent from data/ (only grid.txt and
puzzle.json are present), so the expected CI path today is
FIXTURES_MISSING: controls run, real relations tested 0, exit 0.

Controls (always run, even when fixtures are missing):
  planted same-k   synthetic key, k2 = k1:  exactly 1 of 2 hits
  planted neg-k    synthetic key, k2 = -k1: exactly 1 of 2 hits
  distinct nonces  synthetic key, unrelated k1/k2: 0 hits
  shuffled sighash planted same-k pair, z1/z2 swapped: 0 hits
Synthetic scalars/nonces are 371's hash-derived in-script values,
never printed, and are not puzzle candidates.
"""
import importlib.util
import json
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
_spec = importlib.util.spec_from_file_location(
    "check_371_nonce", os.path.join(_HERE, "check_371_nonce.py"))
_m371 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m371)

N = _m371.N
FIXTURE_PATH = _m371.FIXTURE_PATH


def s1_relation_hits(r1, s1, z1, r2, s2, z2, q_point):
    """Count hits among {same-k, neg-k}; return (hits, degenerate).

    The implied scalar for each relation exists only inside this
    function and is compared solely as d*G == q_point.
    """
    forms = (
        # (numerator, denominator) for same-k, then neg-k.
        ((s2 * z1 - s1 * z2) % N, (s1 * r2 - s2 * r1) % N),
        ((-(s2 * z1 + s1 * z2)) % N, (s1 * r2 + s2 * r1) % N),
    )
    hits = 0
    degenerate = 0
    for num, den in forms:
        if den == 0:
            degenerate += 1
            continue
        point = _m371.ec_mul(num * pow(den, -1, N) % N)
        if point is not None and point == q_point:
            hits += 1
    return hits, degenerate


def run_controls():
    d = _m371._synth_scalar(b"seat414-synthetic-key")
    q = _m371.ec_mul(d)
    z1 = _m371._synth_scalar(b"seat414-synthetic-z1")
    z2 = _m371._synth_scalar(b"seat414-synthetic-z2")
    k = _m371._synth_scalar(b"seat414-synthetic-k")
    k_other = _m371._synth_scalar(b"seat414-synthetic-k-other")
    sign = _m371.sign_synthetic

    r1, s1 = sign(d, k, z1)
    r2, s2 = sign(d, k, z2)                    # planted same-k
    same, deg1 = s1_relation_hits(r1, s1, z1, r2, s2, z2, q)
    print("control_planted_same_k relations 2 hits", same,
          "degenerate", deg1)
    assert same == 1, "planted same-k must hit exactly once"

    r3, s3 = sign(d, N - k, z2)                # planted k2 = -k1
    neg, deg2 = s1_relation_hits(r1, s1, z1, r3, s3, z2, q)
    print("control_planted_neg_k relations 2 hits", neg,
          "degenerate", deg2)
    assert neg == 1, "planted neg-k must hit exactly once"

    r4, s4 = sign(d, k_other, z2)              # distinct nonces
    distinct, deg3 = s1_relation_hits(r1, s1, z1, r4, s4, z2, q)
    print("control_distinct_nonces relations 2 hits", distinct,
          "degenerate", deg3)
    assert distinct == 0, "distinct-nonce control must be null"

    shuffled, deg4 = s1_relation_hits(r1, s1, z2, r2, s2, z1, q)
    print("control_shuffled_sighash relations 2 hits", shuffled,
          "degenerate", deg4)
    assert shuffled == 0, "shuffled-sighash control must be null"
    return 8


def main():
    control_relations = run_controls()
    print("control_relations_tested", control_relations)

    if not os.path.exists(FIXTURE_PATH):
        print("FIXTURES_MISSING")
        print("S1_REASSERT_UNRUN=1")
        print("real_signatures_parsed 0 real_relations_tested 0")
        print("candidates 0 hits 0")
        return 0

    with open(FIXTURE_PATH) as fh:
        doc = json.load(fh)
    entries = doc["fixtures"]
    assert len(entries) == 2, "exactly the two spends"
    assert {e["txid"] for e in entries} == set(_m371.EXPECTED), \
        "fixture set must be the two agent-268 spend txids"
    entries = sorted(entries, key=lambda e: e["label"])
    (r1, s1, z1), (r2, s2, z2) = [_m371.load_fixture(e) for e in entries]
    q = _m371.pubkey_point(_m371.TARGET_PUBKEY_HEX)
    r_equal = 1 if r1 == r2 else 0
    hits, degenerate = s1_relation_hits(r1, s1, z1, r2, s2, z2, q)
    print("real_signatures_parsed 2 r_equal", r_equal,
          "real_relations_tested 2 degenerate", degenerate)
    if hits:
        print("RELATION_HIT")
        print("hits", hits)
        return 0
    print("S1_REASSERT_RUN=1")
    print("candidates 0 hits 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
