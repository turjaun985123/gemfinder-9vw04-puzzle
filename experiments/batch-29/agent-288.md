# Agent 288 — Hash160 preimage structure lanes

**Status: NOT SOLVED. Candidates checked locally: 0. Hits: 0
(cumulative 280 prior, unchanged). Checker written, NOT run locally
(workspace law); counts below are the pre-registered CI-pending
bound.** Checker: `tools/ci/check_288_alg.py` — stdlib +
`tools/ci/harness.py`, reusing seat 080's RIPEMD160/bech32 code,
deterministic, counts/hits only, hard cap 20,000 oracle checks
(real + controls), generated-offer bound 500 asserted in-script.

Programme state at seat start: 280 agents ran, hits 0, NOT SOLVED
(batches 21–28: MITM design-ready but real run NO-GO, fragment
census frozen, grey residual null, generator closed
provenance-only, key-first and puzzle-first both strained, public
surface null, encoding zoo null-as-enumerated). This seat is
algebraic closure, not a new lead.

## The theorem that bounds this seat

The witness program is `HASH160(compressed pubkey)` and the pubkey
is published (pre-puzzle spends). So the address hash is a
deterministic function of data already in hand: **it carries zero
additional bits about `d`** beyond the pubkey oracle in
`tools/verify.py`. Every "preimage" lane is therefore one of:

1. **Dead by proof (not offered).** `HASH160(x) == witness` for
   `x` = privkey bytes, WIF string, or any grid/post string is a
   160-bit second-preimage event (~N/2^160), and even a hit would
   not spend unless `x` were a pubkey — for which HASH160 equality
   is a strictly weaker oracle than exact pubkey comparison
   (seat 080, whose enumeration and prefix statistics stand).
   Rainbow-table inversion of the witness (the repeated 🌈 hint)
   returns a pubkey preimage — already known — and never `d`;
   reduction-function chains over a 160-bit codomain cannot cross
   to the scalar. Length extension is equally inert: extending
   SHA256/RIPEMD160 past the known pubkey produces hashes of
   strings that are not the address. Partial-preimage grinding
   (vanity prefix of the witness) was seat 080's live test and
   needs no repeat on the witness itself.
2. **Live only as author-lay-model structure.** If the author
   derived the key *through* a 160-bit hash (e.g. "private key =
   HASH160(something), padded"), or ground the key for structure
   in a *derived* digest (legacy/uncompressed hash, negated or
   x-only hash, the SHA256 intermediate), those are finite,
   checkable enumerations. That is all this seat offers.

## Method (pre-registered; caps fixed before any CI run)

Already spent, **not re-offered**: seat 080's full HASH160
preimage enumeration over grid/token/post/colour/grey strings
with lay variants and witness prefix/suffix statistics; seat 072
Tier B circular scalars (SHA256/SHA256d of address, witness,
pubkey hex/raw, x-only) and its HASH160-pad-left lane on five
inputs (`9vw04`, `9vwo4`, G1/G3/G5); seat 033's hash-construction
tiers generally.

| Family | Construction | Offers |
|---|---|---:|
| `hash160_expansion_real` | x ∈ {grey-O digit string, token variants (`9vw04`, `9vwo4`, upper, reversed, doubled), 36-char mask, flat/letters/digits grid streams, 21 rows}; h=HASH160(x); scalars: pad-left, pad-right (h≪96), tile-to-32B, h‖h[:12], h[:12]‖h, SHA256(h), HASH160(h) pad-left/right | 31×8 = 248 |
| `hash160_expansion_control` | identical pipeline on M/G/N digit strings + shuffled-O (`random.Random(20261211)`, seat-229 convention) | 4×8 = 32 |
| `witness_expansion_real` | 20 rotations of the witness × {pad-left, pad-right, tile, rot‖rot[:12]} + HASH160(witness) pads (SHA256(witness) spent, excluded) | 82 |
| `witness_expansion_control` | identical pipeline on HASH160(k=1 pubkey) | 82 |
| `derived_hash_scalar_real` | digests of the known point seat 072 did not offer — HASH160(uncompressed), HASH160(negated 02‖x), HASH160(x-only), RIPEMD160(compressed), SHA256(uncompressed), SHA256(compressed) intermediate — 20-byte ones via pad-left/right/tile, 32-byte ones direct | 14 |
| `derived_hash_scalar_control` | identical pipeline on synthetic keys k=1,2,3 | 42 |
| Relation stats (no EC) | the 6 derived digests (real point) vs grey-digit nibbles and token-ASCII hex: best common prefix (nibbles); 6-hex-char head substring presence in flat grid. Null: identical stats over synthetic keys k=1..200 (1,200 digests) | counts only |
| **Total** | | **500 generated, cap 20,000** |

Anchors asserted in-script before any candidate: grid 21×50 /
525 pairs, grey-O string `10219675314392290314` (seat 080),
bech32 witness v0/20 bytes, `HASH160(pubkey) == witness` sanity
identity, puzzle pubkey == harness target, uncompressed-point
curve equation. Output is harness family counters + one JSON line
of relation counts/maxima; no candidate, scalar, digest or WIF is
ever printed. A hit/relation hit prints the bare harness token
and is reproducible privately from the deterministic family order.

## Evidence / interpretation

- **Prior is very low, stated plainly.** No hint mentions HASH160,
  RIPEMD160, padding or derived addresses; the rainbow hints point
  at inversion, which the theorem above shows cannot yield `d`
  here. The wallet predates the puzzle (funded 2021-01-05), so
  key-through-HASH160 derivation and derived-digest vanity
  grinding both require the author to have constructed the key
  years before posting — strained, consistent with batches 25–26
  (key-first and puzzle-first both strained, null leads).
- **False-hit probability** over 500 offers is ~500/2^256
  (x-only relation matches included): a CI hit is decisive with
  no control comparison; a miss closes exactly this enumeration.
- **Relation stats are the only graded signal.** Over 6 real
  digests, best prefix vs a fixed nibble pattern is expected
  ≤2 nibbles by chance; the 200-key control (1,200 digests) gives
  the null maximum directly. Real best-prefix ≥4 nibbles, or a
  substring hit pattern the controls never produce, would exceed
  chance and merit a follow-up seat; anything at/below the
  control maximum is null and closes derived-digest vanity
  structure as enumerated. (Seat 080's witness-itself statistics
  are the precedent; this extends them to derived digests only.)
- **Exclusions named, not hidden:** second-preimage grinding in
  any form (proof above); HASH160 of fragment-census extracts
  (seat 282/289 territory if anywhere — a 160-bit hash of a
  fragment is a hash lane, not fragment algebra, and would need
  its own pre-registration); salts/second rules; BIP32-style
  HASH160 fingerprint derivations (no chain-code hint exists).

## Candidates checked

0 locally (checker not run, per law). CI-pending: 500 generated
offers under the 20,000 hard cap, real + controls,
dedupe/invalid/truncated counted by the harness; `truncated`
must print 0. Relation hits counted separately by the harness
and are a solve if they fire.

## Hits

**0.** NOT SOLVED. Cumulative programme hits remain 0.

## Verdict

Prepared, unverified. The Hash160 lane's ceiling is proven, not
assumed: with the pubkey published, the witness hash adds no
information about `d`, rainbow inversion returns only the known
pubkey, and second-preimage forms are ~2^160. If CI prints
hits 0 / relation_hits 0 with truncated 0 and relation maxima at
or below control, the remaining lay-model structure lanes
(hash160-derived scalars, witness expansions, derived-digest
scalars/vanity) are closed as enumerated, and Hash160 should not
be reopened without a hint that actually names a hash
construction. If CI fires, the bare token plus deterministic
order reproduces the candidate privately; nothing is printed or
committed.

## Next step

Parent: run `tools/ci/check_288_alg.py` in CI and record the
printed counters + relation JSON here / in the batch-29 README.
Seat 290's algebra verdict should record Hash160 as
information-theoretically inert given the published pubkey, with
this enumeration as the closure of its lay-model residue. No
author contact, no shared-file edits, no commit from this seat.
