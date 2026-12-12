#!/usr/bin/env python3
"""Seat 371 leg B: S1 ECDSA nonce reuse / related nonce (agent-328).

Pure stdlib, no network. Counts only. A derived scalar is NEVER
printed, logged, or returned; a real relation prints RELATION_HIT
and hits 1, nothing else about the relation.

Already in repo (agent-268): both spend txids, prevout amounts, and
signature r prefixes, which differ -- same-k (a=1,b=0) and k2=-k1
(a=-1,b=0) are therefore already closed. What is NOT in the repo is
any full (r, s, z) triple, so the affine box below cannot run on
the real spends until the coordinator archives fixtures.

Fixture file (coordinator fetches raw txs OUTSIDE CI; CI is offline):
  data/tx_spend_fixtures.json
  {"fixtures": [
    {"label": "spend1_2021-10-20", "txid": "<expected txid>",
     "raw_tx_hex": "<full segwit raw transaction hex>",
     "prevout_amount_sats": 2547616, "input_index": 0},
    {"label": "spend2_2024-11-28", "txid": "<expected txid>",
     "raw_tx_hex": "<full segwit raw transaction hex>",
     "prevout_amount_sats": 513532, "input_index": 0}]}
Expected txids / amounts / r prefixes below are copied from
agent-268 and asserted as fixture-integrity checks (match counts
only in output). The script parses each raw tx, asserts one input,
witness = [DER sig + sighash byte, target pubkey], sighash type 1,
recomputes the BIP143 sighash z, and ECDSA-verifies the signature
against the target pubkey before any relation test. A fixture that
fails any assert fails CI; it is never silently skipped.

Relation box (agent-328 S1, verbatim): k2 = a*k1 + b for
a in {-2,-1,1,2}, b in [-1024,1024]; 8,196 relations per pair,
hard cap 10,000. Plus the r1 == r2 count. For each (a,b) the
candidate scalar is an affine function of b, so verification
against the pubkey is one incremental point addition per b after
two scalar multiplications per a. The candidate itself is never
materialised as a printed value.

Controls (always run, even when fixtures are missing):
  planted reuse      synthetic key, same k, two z: box must hit
  distinct nonces    synthetic key, unrelated k1/k2: box must miss
  shuffled sighash   planted pair with z1/z2 swapped: box must miss
Synthetic scalars/nonces are hash-derived in-script, never printed,
and are not puzzle candidates.

If the fixture file is absent: prints FIXTURES_MISSING +
NONCE_LEG_UNRUN=1, real relations tested 0, hits 0, exits 0.
"""
import hashlib
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_080_hash160 import RIPEMD160  # noqa: E402  (pure fallback)

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
FIXTURE_PATH = os.path.join(ROOT, "data", "tx_spend_fixtures.json")

# secp256k1 domain parameters (public constants).
P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
G = (0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
     0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8)
TARGET_PUBKEY_HEX = ("039d7ce87733444acfde33960964344d8201d2d92cc"
                     "dad0f5045e40fdcf963475b")

# From agent-268 (batch-27): txid -> (prevout sats, r prefix hex).
EXPECTED = {
    "82702e8a59babe3ad12ac5c7246f9ea98ad384860c9bbb119a6aeaf184146cb0":
        (2547616, "d546904c"),
    "67dbb2436ed6d064b96b5854c31f74856e86152a11a4ea8224bbd3ba78984a21":
        (513532, "d410ce84"),
}

A_VALUES = (-2, -1, 1, 2)
B_MIN, B_MAX = -1024, 1024
RELATIONS_PER_PAIR = len(A_VALUES) * (B_MAX - B_MIN + 1)  # 8196
assert RELATIONS_PER_PAIR <= 10000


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


def pubkey_point(compressed_hex):
    raw = bytes.fromhex(compressed_hex)
    assert len(raw) == 33 and raw[0] in (2, 3), "pubkey shape"
    x = int.from_bytes(raw[1:], "big")
    y = pow((pow(x, 3, P) + 7) % P, (P + 1) // 4, P)
    if (y & 1) != (raw[0] & 1):
        y = P - y
    return (x, y)


# ---------- relation box ----------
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
        # Walk b = B_MIN..B_MAX: point(b) = d0*G + b*step.
        point = ec_add(d0_point, ec_mul(B_MIN % N, step_point))
        for _b in range(B_MIN, B_MAX + 1):
            if point is not None and point == q_point:
                hits += 1
            point = ec_add(point, step_point)
    return hits, degenerate


def sign_synthetic(d, k, z):
    r = ec_mul(k)[0] % N
    s = pow(k, -1, N) * (z + r * d) % N
    return r, s


def _synth_scalar(label):
    v = int.from_bytes(hashlib.sha256(label).digest(), "big") % (N - 1)
    return v + 1


def run_controls():
    d = _synth_scalar(b"seat371-synthetic-key")
    q = ec_mul(d)
    z1 = _synth_scalar(b"seat371-synthetic-z1")
    z2 = _synth_scalar(b"seat371-synthetic-z2")
    k = _synth_scalar(b"seat371-synthetic-k")
    k_other = _synth_scalar(b"seat371-synthetic-k-other")

    r1, s1 = sign_synthetic(d, k, z1)
    r2, s2 = sign_synthetic(d, k, z2)          # planted reuse
    planted, deg1 = relation_hits(r1, s1, z1, r2, s2, z2, q)
    print("control_planted_reuse relations", RELATIONS_PER_PAIR,
          "hits", planted, "degenerate_a", deg1)
    assert planted >= 1, "planted-reuse control failed to fire"

    r3, s3 = sign_synthetic(d, k_other, z2)    # distinct nonces
    distinct, deg2 = relation_hits(r1, s1, z1, r3, s3, z2, q)
    print("control_distinct_nonces relations", RELATIONS_PER_PAIR,
          "hits", distinct, "degenerate_a", deg2)
    assert distinct == 0, "distinct-nonce control must be null"

    shuffled, deg3 = relation_hits(r1, s1, z2, r2, s2, z1, q)
    print("control_shuffled_sighash relations", RELATIONS_PER_PAIR,
          "hits", shuffled, "degenerate_a", deg3)
    assert shuffled == 0, "shuffled-sighash control must be null"
    return 3 * RELATIONS_PER_PAIR


# ---------- raw tx parsing + BIP143 ----------
def _varint(raw, i):
    first = raw[i]
    if first < 0xFD:
        return first, i + 1
    if first == 0xFD:
        return int.from_bytes(raw[i + 1:i + 3], "little"), i + 3
    if first == 0xFE:
        return int.from_bytes(raw[i + 1:i + 5], "little"), i + 5
    return int.from_bytes(raw[i + 1:i + 9], "little"), i + 9


def _sha256d(b):
    return hashlib.sha256(hashlib.sha256(b).digest()).digest()


def parse_tx(raw):
    """Return dict with fields + non-witness serialization slices."""
    version = raw[0:4]
    i = 4
    segwit = raw[i:i + 2] == b"\x00\x01"
    if segwit:
        i += 2
    vin_start = i
    n_in, i = _varint(raw, i)
    inputs = []
    for _ in range(n_in):
        prev_txid = raw[i:i + 32]
        prev_vout = raw[i + 32:i + 36]
        i += 36
        script_len, i = _varint(raw, i)
        script_sig = raw[i:i + script_len]
        i += script_len
        sequence = raw[i:i + 4]
        i += 4
        inputs.append((prev_txid, prev_vout, script_sig, sequence))
    n_out, i = _varint(raw, i)
    outputs = []
    for _ in range(n_out):
        value = raw[i:i + 8]
        i += 8
        script_len, i = _varint(raw, i)
        script = raw[i:i + script_len]
        i += script_len
        outputs.append((value, script))
    vin_vout = raw[vin_start:i]
    witnesses = []
    if segwit:
        for _ in range(n_in):
            n_items, i = _varint(raw, i)
            items = []
            for _ in range(n_items):
                item_len, i = _varint(raw, i)
                items.append(raw[i:i + item_len])
                i += item_len
            witnesses.append(items)
    locktime = raw[i:i + 4]
    i += 4
    assert i == len(raw), "trailing bytes in raw tx"
    return {"version": version, "inputs": inputs, "outputs": outputs,
            "witnesses": witnesses, "locktime": locktime,
            "non_witness": version + vin_vout + locktime,
            "segwit": segwit}


def bip143_z(tx, input_index, amount_sats, pubkey_bytes):
    assert tx["segwit"], "spend tx must be segwit"
    prev_txid, prev_vout, _sig, sequence = tx["inputs"][input_index]
    hash_prevouts = _sha256d(b"".join(p + v for p, v, _s, _q
                                      in tx["inputs"]))
    hash_sequence = _sha256d(b"".join(q for _p, _v, _s, q
                                      in tx["inputs"]))
    out_bytes = b""
    for value, script in tx["outputs"]:
        out_bytes += value + bytes([len(script)]) + script \
            if len(script) < 0xFD else value + b"\xfd" + \
            len(script).to_bytes(2, "little") + script
    hash_outputs = _sha256d(out_bytes)
    pubkey_hash = RIPEMD160(hashlib.sha256(pubkey_bytes).digest())
    script_code = b"\x19\x76\xa9\x14" + pubkey_hash + b"\x88\xac"
    preimage = (
        tx["version"] + hash_prevouts + hash_sequence
        + prev_txid + prev_vout + script_code
        + amount_sats.to_bytes(8, "little") + sequence
        + hash_outputs + tx["locktime"] + (1).to_bytes(4, "little"))
    return int.from_bytes(_sha256d(preimage), "big")


def parse_der(sig_with_type):
    assert sig_with_type[-1] == 1, "sighash type must be SIGHASH_ALL"
    der = sig_with_type[:-1]
    assert der[0] == 0x30 and der[1] == len(der) - 2, "DER shape"
    assert der[2] == 0x02, "DER r marker"
    r_len = der[3]
    r = int.from_bytes(der[4:4 + r_len], "big")
    j = 4 + r_len
    assert der[j] == 0x02, "DER s marker"
    s_len = der[j + 1]
    s = int.from_bytes(der[j + 2:j + 2 + s_len], "big")
    assert j + 2 + s_len == len(der), "DER trailing bytes"
    assert 1 <= r < N and 1 <= s < N, "r/s range"
    return r, s


def ecdsa_verify(r, s, z, q_point):
    w = pow(s, -1, N)
    point = ec_add(ec_mul(z * w % N), ec_mul(r * w % N, q_point))
    return point is not None and point[0] % N == r


def load_fixture(entry):
    txid = entry["txid"]
    assert txid in EXPECTED, "unexpected fixture txid"
    amount = entry["prevout_amount_sats"]
    input_index = entry.get("input_index", 0)
    raw = bytes.fromhex(entry["raw_tx_hex"])
    tx = parse_tx(raw)
    actual_txid = _sha256d(tx["non_witness"])[::-1].hex()
    assert actual_txid == txid, "raw tx does not match stated txid"
    assert tx["segwit"], "spend tx must carry a witness"
    assert len(tx["inputs"]) == 1, "agent-268: both spends 1 input"
    assert input_index == 0, "single-input spend: input_index 0"
    exp_amount, exp_r_prefix = EXPECTED[txid]
    assert amount == exp_amount, "prevout amount differs from 268"
    witness = tx["witnesses"][input_index]
    assert len(witness) == 2, "P2WPKH witness must have 2 items"
    assert witness[1].hex() == TARGET_PUBKEY_HEX, \
        "witness pubkey is not the target pubkey"
    r, s = parse_der(witness[0])
    assert ("%064x" % r).startswith(exp_r_prefix), \
        "r prefix differs from agent-268 record"
    z = bip143_z(tx, input_index, amount, witness[1])
    q = pubkey_point(TARGET_PUBKEY_HEX)
    assert ecdsa_verify(r, s, z, q), \
        "signature does not verify: fixture/sighash wrong"
    return r, s, z


def main():
    control_relations = run_controls()
    print("control_relations_tested", control_relations)

    if not os.path.exists(FIXTURE_PATH):
        print("FIXTURES_MISSING")
        print("NONCE_LEG_UNRUN=1")
        print("real_signatures_parsed 0 real_relations_tested 0")
        print("candidates 0 hits 0")
        return 0

    with open(FIXTURE_PATH) as fh:
        doc = json.load(fh)
    entries = doc["fixtures"]
    assert len(entries) == 2, "exactly the two spends"
    assert {e["txid"] for e in entries} == set(EXPECTED), \
        "fixture set must be the two agent-268 spend txids"
    entries = sorted(entries, key=lambda e: e["label"])
    (r1, s1, z1), (r2, s2, z2) = [load_fixture(e) for e in entries]
    q = pubkey_point(TARGET_PUBKEY_HEX)
    r_equal = 1 if r1 == r2 else 0
    hits, degenerate = relation_hits(r1, s1, z1, r2, s2, z2, q)
    print("real_signatures_parsed 2 r_equal", r_equal,
          "real_relations_tested", RELATIONS_PER_PAIR,
          "degenerate_a", degenerate)
    if hits:
        print("RELATION_HIT")
        print("hits 1")
        return 0
    print("NONCE_LEG_RUN=1")
    print("candidates 0 hits 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
