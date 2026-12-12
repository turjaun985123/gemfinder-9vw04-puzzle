#!/usr/bin/env python3
"""Seat 288, batch 29: Hash160 preimage structure lanes.

Pre-registered in experiments/batch-29/agent-288.md before any CI run.

Dead by proof, NOT offered: HASH160(privkey bytes / WIF string / any
grid string) == witness as a second preimage (seat 080), and rainbow
inversion of the witness (it returns the already-known pubkey, never
d). Witness == HASH160(known pubkey), so the hash adds zero bits
about d beyond the pubkey oracle.

Offered (all counts/hits only, hard cap 20,000 oracle checks):
  A hash160_expansion_{real,control}: for x in colour digit strings
    (O real; M/G/N/shuffled-O controls), token variants, grid streams
    and the 21 rows: h = HASH160(x); scalars pad-left, pad-right
    (h<<96), tile-to-32B, h||h[:12], h[:12]||h, SHA256(h),
    HASH160(h) pad-left, HASH160(h) pad-right. (<=38 inputs x 8)
  B witness_expansion_{real,control}: rotations of the 20-byte
    witness (control: HASH160 of the k=1 pubkey) x {pad-left,
    pad-right, tile, rot||rot[:12]}, plus HASH160(witness) pads.
    SHA256(witness) is spent (seat 072 Tier B) and excluded.
  C derived_hash_scalar_{real,control}: expansions of hashes derived
    from the known point that seat 072 did not offer: HASH160 of
    uncompressed / negated (02||x) / x-only pubkey, RIPEMD160 of the
    compressed pubkey, SHA256 of the uncompressed pubkey; pads/tile.
    Controls: same pipeline on synthetic keys k=1,2,3.
  D relation stats (no EC): derived digests in C (real point) vs
    grey-digit nibbles and token-ASCII hex prefix matches, and
    6-hex-char substring presence in the flat grid; identical stats
    over synthetic keys k=1..200 as the null distribution. Counts
    and maxima only; no digest is printed.

RIPEMD160/HASH160 and bech32 decode are reused from seat 080's
checker (import has no side effects beyond picking the RIPEMD160
implementation); its sanity identity HASH160(pubkey)==witness is
re-asserted here before any candidate.
"""
import hashlib
import json
import os
import pathlib
import random
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402
import verify  # noqa: E402  (harness puts tools/ on sys.path)
from check_080_hash160 import RIPEMD160, hash160, witness_program  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
CAP = 20000
BOUND = 2000  # generated-offer bound, asserted below


def expansions(h):
    """8 deterministic 160-bit -> scalar embeddings of digest h."""
    assert len(h) == 20
    tile = (h * 2)[:32]
    hh = hash160(h)
    return [
        int.from_bytes(h, "big"),                    # pad-left
        int.from_bytes(h, "big") << 96,              # pad-right
        int.from_bytes(tile, "big"),                 # tile
        int.from_bytes(h + h[:12], "big"),
        int.from_bytes(h[:12] + h, "big"),
        int.from_bytes(hashlib.sha256(h).digest(), "big"),
        int.from_bytes(hh, "big"),
        int.from_bytes(hh, "big") << 96,
    ]


def uncompressed(comp):
    """65-byte uncompressed pubkey from 33-byte compressed form."""
    x = int.from_bytes(comp[1:], "big")
    y = pow((pow(x, 3, verify.P) + 7) % verify.P,
            (verify.P + 1) // 4, verify.P)
    if (y & 1) != (comp[0] & 1):
        y = verify.P - y
    assert (y * y - x * x * x - 7) % verify.P == 0
    return b"\x04" + comp[1:] + y.to_bytes(32, "big")


def derived_digests(comp):
    """The C/D digest set for one compressed pubkey (20 or 32 bytes)."""
    unc = uncompressed(comp)
    neg = bytes([comp[0] ^ 1]) + comp[1:]
    return [
        hash160(unc),
        hash160(neg),
        hash160(comp[1:]),
        RIPEMD160(comp),
        hashlib.sha256(unc).digest(),
        hashlib.sha256(comp).digest(),  # intermediate of HASH160
    ]


def prefix_nibbles(digest_hex, pattern):
    n = 0
    while n < min(len(digest_hex), len(pattern)) \
            and digest_hex[n] == pattern[n]:
        n += 1
    return n


def main():
    puzzle = json.loads((ROOT / "data/puzzle.json").read_text())
    rows = [ln.strip() for ln in
            (ROOT / "data/grid.txt").read_text().splitlines() if ln.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows)
    flat = "".join(rows)
    pairs = [flat[i:i + 2] for i in range(0, len(flat), 2)]
    assert len(pairs) == 525
    colour = {c: "".join(p[1] for p in pairs if p[0] == c)
              for c in "OMGN"}
    assert colour["O"] == "10219675314392290314"  # seat 080 anchor
    shuffled = list(colour["O"])
    random.Random(20261211).shuffle(shuffled)  # seat-229 convention
    colour["S"] = "".join(shuffled)

    version, witness = witness_program(puzzle["address"])
    pub = bytes.fromhex(puzzle["compressed_pubkey"])
    assert version == 0 and len(witness) == 20
    assert hash160(pub) == witness  # sanity: hash adds no new info
    assert puzzle["compressed_pubkey"] == verify.TARGET_PUB

    token = puzzle["token"]
    real_inputs = [colour["O"], token, "9vwo4", token.upper(),
                   token[::-1], token * 2, puzzle["mask_example"],
                   flat, "".join(c for c in flat if c.isalpha()),
                   "".join(c for c in flat if c.isdigit())] + rows
    control_inputs = [colour[c] for c in "MGNS"]

    def fam_a(inputs):
        def run(h):
            for s in inputs:
                h.check_scalars(expansions(hash160(s.encode())),
                                h_family[0])
        return run

    def fam_b(wit):
        def run(h):
            for i in range(20):
                rot = wit[i:] + wit[:i]
                h.check_scalars(expansions(rot)[:4], h_family[0])
            h.check_scalars(expansions(hash160(wit))[:2], h_family[0])
        return run

    def fam_c(comps):
        def run(h):
            for comp in comps:
                for d in derived_digests(comp):
                    if len(d) == 20:
                        h.check_scalars(expansions(d)[:3], h_family[0])
                    else:
                        h.check_scalar(int.from_bytes(d, "big"),
                                       h_family[0])
        return run

    control_witness = hash160(bytes.fromhex(harness.pubkey_fast(1)))
    control_comps = [bytes.fromhex(harness.pubkey_fast(k))
                     for k in (1, 2, 3)]

    families = OrderedDict()
    # h_family is rebound per family so the closures above report
    # under the right name; generation order is insertion order.
    h_family = [None]
    specs = [
        ("hash160_expansion_real", fam_a(real_inputs)),
        ("hash160_expansion_control", fam_a(control_inputs)),
        ("witness_expansion_real", fam_b(witness)),
        ("witness_expansion_control", fam_b(control_witness)),
        ("derived_hash_scalar_real", fam_c([pub])),
        ("derived_hash_scalar_control", fam_c(control_comps)),
    ]
    generated_bound = (len(real_inputs) + len(control_inputs)) * 8 \
        + 2 * (20 * 4 + 2) + (1 + 3) * (4 * 3 + 2)
    assert generated_bound <= BOUND <= CAP, "offer bound"

    def make_runner(name, fn):
        def run(h):
            h_family[0] = name
            fn(h)
        return run

    for name, fn in specs:
        families[name] = make_runner(name, fn)

    rc = harness.Harness(cap=CAP).run(families)
    if rc != 0:
        return rc

    # D: relation stats, real point vs synthetic-key null (counts only).
    patterns = [colour["O"], token.encode().hex()]
    flat_upper = flat.upper()

    def stats(comps):
        best = [0, 0]
        substr = 0
        total = 0
        for comp in comps:
            for d in derived_digests(comp):
                hx = d.hex()
                total += 1
                for i, pat in enumerate(patterns):
                    best[i] = max(best[i], prefix_nibbles(hx, pat))
                if hx[:6].upper() in flat_upper:
                    substr += 1
        return total, best, substr

    real_total, real_best, real_sub = stats([pub])
    ctrl_comps = [bytes.fromhex(harness.pubkey_fast(k))
                  for k in range(1, 201)]
    ctrl_total, ctrl_best, ctrl_sub = stats(ctrl_comps)
    print(json.dumps({
        "agent": 288,
        "generated_bound": generated_bound,
        "relation_real_digests": real_total,
        "relation_real_best_prefix_nibbles": real_best,
        "relation_real_substr6_hits": real_sub,
        "relation_control_digests": ctrl_total,
        "relation_control_best_prefix_nibbles": ctrl_best,
        "relation_control_substr6_hits": ctrl_sub,
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
