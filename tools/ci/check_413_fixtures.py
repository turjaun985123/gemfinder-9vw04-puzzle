#!/usr/bin/env python3
"""Seat 413: integrity gate for data/tx_spend_fixtures.json (agent-371).

Pure stdlib plus the repo's proven pure-Python RIPEMD160 fallback in
check_080_hash160 (imported lazily, only when fixtures exist; the
missing-fixture path needs no imports beyond stdlib). No network.
Counts only in output: no txid, amount, script, pubkey, signature
value, or derived scalar is ever printed. This seat checks fixture
integrity only -- it derives no candidate and tests no relation
(that is check_371_nonce.py's leg, gated on this file being sound).

Why a separate gate: agent-371 leg B is UNRUN pending the coordinator
archiving the two raw spend transactions as
data/tx_spend_fixtures.json (spec in experiments/batch-38/agent-371.md).
A wrong, truncated, swapped, or mislabelled fetch must fail loudly
here, before any nonce-relation result is read as a null. Expected
values are copied from agent-268's two-explorer record (batch-27):
both spends single-input, version 1, locktime 0, payment-first /
self-change-second, witness pubkey = target, r prefixes differ.

Per fixture, asserted (each is one counted check):
  label known and unique; stated txid = expected; input_index = 0;
  prevout_amount_sats = expected; raw_tx_hex is even-length hex;
  segwit marker present; version = 1; locktime = 0; exactly 1 input
  and 2 outputs; empty scriptSig; prevout txid/vout = expected
  (spend1 spends the funding output, spend2 spends spend1's
  self-change output -- the chain link); sequence = expected;
  output amounts in order = expected; prevout - outputs = expected
  fee (> 0); one witness stack of exactly 2 items; witness pubkey =
  target pubkey (data/puzzle.json, cross-checked against the constant
  below); self-change output script = P2WPKH script
  0x0014 || HASH160(target pubkey); signature item ends in
  SIGHASH_ALL (0x01), is well-formed DER with r/s in [1, N), and its
  r prefix matches agent-268; recomputed txid (double-SHA256 of the
  non-witness serialization, reversed) = stated txid; no trailing
  bytes; every varint canonically encoded.
Globally asserted: exactly 2 fixtures with the expected label set;
puzzle.json pubkey = constant; puzzle.json address is P2WPKH whose
bech32 witness program (check_080 decoder) = HASH160(target pubkey),
tying address, pubkey, and self-change script to one another.

If the fixture file is absent (current repo state): prints
FIXTURES_MISSING + FIXTURES_LEG_UNRUN=1, fixtures_parsed 0,
candidates 0, hits 0, exits 0. An explicit unrun, not a pass. If the
file is present but malformed or mismatched, an assert fails CI --
present-but-wrong is never treated as missing.
"""
import hashlib
import json
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
FIXTURE_PATH = os.path.join(ROOT, "data", "tx_spend_fixtures.json")
PUZZLE_PATH = os.path.join(ROOT, "data", "puzzle.json")

# secp256k1 group order (public constant), for DER r/s range only.
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
TARGET_PUBKEY_HEX = ("039d7ce87733444acfde33960964344d8201d2d92cc"
                     "dad0f5045e40fdcf963475b")

# From agent-268 (batch-27), keyed by the agent-371 fixture labels.
EXPECTED = {
    "spend1_2021-10-20": {
        "txid": "82702e8a59babe3ad12ac5c7246f9ea98ad384860c9bbb119a6ae"
                "af184146cb0",
        "prevout_amount_sats": 2547616,
        "output_amounts_sats": (2032356, 513532),
        "fee_sats": 1728,
        "prev_txid": "6f2b30df09dacd79249bd16e014141bc9747eff9d3909433"
                     "4181942f3294a76b",
        "prev_vout": 0,
        "sequence": 0xFFFFFFFE,
        "r_prefix": "d546904c",
    },
    "spend2_2024-11-28": {
        "txid": "67dbb2436ed6d064b96b5854c31f74856e86152a11a4ea8224bbd"
                "3ba78984a21",
        "prevout_amount_sats": 513532,
        "output_amounts_sats": (420000, 92404),
        "fee_sats": 1128,
        "prev_txid": "82702e8a59babe3ad12ac5c7246f9ea98ad384860c9bbb11"
                     "9a6aeaf184146cb0",
        "prev_vout": 1,
        "sequence": 0xFFFFFFFF,
        "r_prefix": "d410ce84",
    },
}

CHECKS = [0]


def check(condition, label):
    """One counted integrity check; label is a static category only."""
    CHECKS[0] += 1
    assert condition, label


def _sha256d(data):
    return hashlib.sha256(hashlib.sha256(data).digest()).digest()


# ---------- raw tx parsing (bounds-checked, canonical varints) ----------
def _need(raw, i, count):
    if i < 0 or count < 0 or i + count > len(raw):
        raise ValueError("truncated raw tx")


def _varint(raw, i):
    """Return (value, next_index, canonical)."""
    _need(raw, i, 1)
    first = raw[i]
    if first < 0xFD:
        return first, i + 1, True
    if first == 0xFD:
        _need(raw, i, 3)
        value = int.from_bytes(raw[i + 1:i + 3], "little")
        return value, i + 3, value >= 0xFD
    if first == 0xFE:
        _need(raw, i, 5)
        value = int.from_bytes(raw[i + 1:i + 5], "little")
        return value, i + 5, value > 0xFFFF
    _need(raw, i, 9)
    value = int.from_bytes(raw[i + 1:i + 9], "little")
    return value, i + 9, value > 0xFFFFFFFF


def parse_tx(raw):
    """Parse a raw tx; raise ValueError on truncation. Counts only out."""
    _need(raw, 0, 4)
    version = int.from_bytes(raw[0:4], "little")
    i = 4
    segwit = raw[i:i + 2] == b"\x00\x01"
    if segwit:
        i += 2
    vin_start = i
    canonical = True
    n_in, i, canon = _varint(raw, i)
    canonical = canonical and canon
    inputs = []
    for _ in range(n_in):
        _need(raw, i, 36)
        prev_txid = raw[i:i + 32][::-1].hex()
        prev_vout = int.from_bytes(raw[i + 32:i + 36], "little")
        i += 36
        script_len, i, canon = _varint(raw, i)
        canonical = canonical and canon
        _need(raw, i, script_len + 4)
        script_sig = raw[i:i + script_len]
        i += script_len
        sequence = int.from_bytes(raw[i:i + 4], "little")
        i += 4
        inputs.append((prev_txid, prev_vout, script_sig, sequence))
    n_out, i, canon = _varint(raw, i)
    canonical = canonical and canon
    outputs = []
    for _ in range(n_out):
        _need(raw, i, 8)
        value = int.from_bytes(raw[i:i + 8], "little")
        i += 8
        script_len, i, canon = _varint(raw, i)
        canonical = canonical and canon
        _need(raw, i, script_len)
        script = raw[i:i + script_len]
        i += script_len
        outputs.append((value, script))
    vin_vout = raw[vin_start:i]
    witnesses = []
    if segwit:
        for _ in range(n_in):
            n_items, i, canon = _varint(raw, i)
            canonical = canonical and canon
            items = []
            for _ in range(n_items):
                item_len, i, canon = _varint(raw, i)
                canonical = canonical and canon
                _need(raw, i, item_len)
                items.append(raw[i:i + item_len])
                i += item_len
            witnesses.append(items)
    _need(raw, i, 4)
    locktime = int.from_bytes(raw[i:i + 4], "little")
    i += 4
    return {
        "version": version, "segwit": segwit, "inputs": inputs,
        "outputs": outputs, "witnesses": witnesses,
        "locktime": locktime, "canonical_varints": canonical,
        "non_witness": raw[0:4] + vin_vout + raw[i - 4:i],
        "trailing_bytes": len(raw) - i,
    }


def parse_der_r(sig_with_type):
    """Return r if sig is DER + SIGHASH_ALL with r/s in range, else None."""
    if len(sig_with_type) < 9 or sig_with_type[-1] != 1:
        return None
    der = sig_with_type[:-1]
    if der[0] != 0x30 or der[1] != len(der) - 2 or der[2] != 0x02:
        return None
    r_len = der[3]
    if r_len == 0 or 4 + r_len + 2 > len(der):
        return None
    r = int.from_bytes(der[4:4 + r_len], "big")
    j = 4 + r_len
    if der[j] != 0x02:
        return None
    s_len = der[j + 1]
    if s_len == 0 or j + 2 + s_len != len(der):
        return None
    s = int.from_bytes(der[j + 2:j + 2 + s_len], "big")
    if not (1 <= r < N and 1 <= s < N):
        return None
    return r


def main():
    if not os.path.exists(FIXTURE_PATH):
        print("FIXTURES_MISSING")
        print("FIXTURES_LEG_UNRUN=1")
        print("fixtures_parsed 0 checks_run 0")
        print("candidates 0 hits 0")
        return 0

    # Lazy import: proven RIPEMD160 fallback + bech32 decoder (seat 080),
    # needed only on the fixtures-present path.
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from check_080_hash160 import hash160, witness_program

    with open(PUZZLE_PATH) as fh:
        puzzle = json.load(fh)
    check(puzzle.get("compressed_pubkey") == TARGET_PUBKEY_HEX,
          "puzzle pubkey differs from recorded target pubkey")
    check(puzzle.get("address_type") == "p2wpkh",
          "puzzle address type is not p2wpkh")
    target_pubkey = bytes.fromhex(TARGET_PUBKEY_HEX)
    pubkey_hash = hash160(target_pubkey)
    version, program = witness_program(puzzle["address"])
    check(version == 0 and len(program) == 20 and program == pubkey_hash,
          "address witness program is not HASH160 of target pubkey")
    expected_change_script = b"\x00\x14" + pubkey_hash

    with open(FIXTURE_PATH) as fh:
        doc = json.load(fh)
    entries = doc.get("fixtures") if isinstance(doc, dict) else None
    check(isinstance(entries, list) and len(entries) == 2,
          "fixture file must hold exactly two fixtures")
    labels = [e.get("label") if isinstance(e, dict) else None
              for e in entries]
    check(all(isinstance(label, str) for label in labels),
          "every fixture must carry a string label")
    check(sorted(labels) == sorted(EXPECTED),
          "fixture label set differs from the two expected spends")

    counts = {"txid_matches": 0, "prevout_amount_matches": 0,
              "output_amount_matches": 0, "fee_matches": 0,
              "prevout_link_matches": 0, "pubkey_matches": 0,
              "script_matches": 0, "r_prefix_matches": 0}

    for entry in sorted(entries, key=lambda e: e["label"]):
        exp = EXPECTED[entry["label"]]
        check(entry.get("txid") == exp["txid"],
              "stated txid differs from agent-268 record")
        check(type(entry.get("input_index")) is int
              and entry["input_index"] == 0,
              "input_index must be the integer 0")
        check(type(entry.get("prevout_amount_sats")) is int
              and entry["prevout_amount_sats"] == exp["prevout_amount_sats"],
              "prevout amount differs from agent-268 record")
        counts["prevout_amount_matches"] += 1

        raw_hex = entry.get("raw_tx_hex")
        check(isinstance(raw_hex, str) and len(raw_hex) > 0
              and len(raw_hex) % 2 == 0
              and all(c in "0123456789abcdefABCDEF" for c in raw_hex),
              "raw_tx_hex is not even-length hex")
        tx = parse_tx(bytes.fromhex(raw_hex))

        check(tx["segwit"], "spend tx must carry a witness")
        check(tx["version"] == 1, "tx version differs from agent-268")
        check(tx["locktime"] == 0, "tx locktime differs from agent-268")
        check(len(tx["inputs"]) == 1, "spend tx must have one input")
        check(len(tx["outputs"]) == 2, "spend tx must have two outputs")
        check(tx["canonical_varints"], "non-canonical varint in raw tx")
        check(tx["trailing_bytes"] == 0, "trailing bytes in raw tx")

        prev_txid, prev_vout, script_sig, sequence = tx["inputs"][0]
        check(script_sig == b"", "segwit spend scriptSig must be empty")
        check(prev_txid == exp["prev_txid"] and prev_vout == exp["prev_vout"],
              "prevout link differs from agent-268 record")
        counts["prevout_link_matches"] += 1
        check(sequence == exp["sequence"],
              "sequence differs from agent-268 record")

        amounts = tuple(value for value, _script in tx["outputs"])
        check(amounts == exp["output_amounts_sats"],
              "output amounts differ from agent-268 record")
        counts["output_amount_matches"] += 1
        fee = exp["prevout_amount_sats"] - sum(amounts)
        check(fee == exp["fee_sats"] and fee > 0,
              "implied fee differs from agent-268 record")
        counts["fee_matches"] += 1

        check(len(tx["witnesses"]) == 1, "exactly one witness stack")
        witness = tx["witnesses"][0]
        check(len(witness) == 2, "P2WPKH witness must have two items")
        check(witness[1] == target_pubkey,
              "witness pubkey is not the target pubkey")
        counts["pubkey_matches"] += 1
        check(tx["outputs"][1][1] == expected_change_script,
              "self-change script is not the target P2WPKH script")
        counts["script_matches"] += 1

        r = parse_der_r(witness[0])
        check(r is not None,
              "signature item is not DER + SIGHASH_ALL with r/s in range")
        check(("%064x" % r).startswith(exp["r_prefix"]),
              "signature r prefix differs from agent-268 record")
        counts["r_prefix_matches"] += 1

        recomputed_txid = _sha256d(tx["non_witness"])[::-1].hex()
        check(recomputed_txid == entry["txid"],
              "recomputed txid does not match stated txid")
        counts["txid_matches"] += 1

    print("fixtures_parsed 2")
    for name in sorted(counts):
        print(name, counts[name])
    print("checks_run", CHECKS[0], "checks_passed", CHECKS[0])
    print("FIXTURES_OK=1")
    print("candidates 0 hits 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
