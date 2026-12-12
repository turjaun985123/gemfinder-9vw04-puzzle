# Agent 412 — Raw spend-tx fixtures for seat-371 nonce leg

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Public chain data only. Counts only in this report; no derived
key/scalar printed, recorded, or computed by this seat. No local
candidate or relation runs. No commit by this seat.

## Task

Agent-371 (batch-38) leg B encoded the S1 ECDSA related-nonce box
(8,196 relations) in `tools/ci/check_371_nonce.py` but left it UNRUN:
the repo held no raw spend transactions (`FIXTURES_MISSING` path).
371's exact fixture spec asked the coordinator to fetch the two raw
transactions outside CI and archive `data/tx_spend_fixtures.json`,
with txids/prevout amounts from agent-268 (batch-27). This seat is
that fetch.

## Fetch (2026-12-12 05:12 UTC)

Public explorer Esplora API text fetch, `/api/tx/<txid>/hex`, on two
independent explorers, for both agent-268 spend txids:

- spend1 (2021-10-20): `82702e8a59babe3ad12ac5c7246f9ea98ad384860c9bbb119a6aeaf184146cb0`,
  prevout 2,547,616 sats, input_index 0
- spend2 (2024-11-28): `67dbb2436ed6d064b96b5854c31f74856e86152a11a4ea8224bbd3ba78984a21`,
  prevout 513,532 sats, input_index 0

Sources per fixture (recorded in the JSON provenance):
`https://mempool.space/api/tx/<txid>/hex` and
`https://blockstream.info/api/tx/<txid>/hex`.

Result counts:

- Explorer fetches attempted: 4; succeeded: 4; failed: 0.
- Fixtures obtained: 2/2.
- Cross-explorer hex agreement: 2/2 (identical hex from both
  explorers for each transaction).
- Visual consistency vs agent-268's record: 2/2 — each fetched hex
  is a single-input segwit transaction whose witness carries the
  recorded target pubkey and a signature whose `r` prefix matches
  268's archived prefix for that spend; spend1's prevout is the
  funding tx output, spend2's prevout is spend1's self-change
  output, as 268 recorded. (Values themselves are in the fixture
  file / 268, not repeated here.)

No fetch failure occurred, so no `FIXTURES_MISSING` record applies;
nothing was invented or reconstructed locally.

## Deliverable

`data/tx_spend_fixtures.json`, in agent-371's exact spec shape
(`fixtures[2]` with `label`, `txid`, `raw_tx_hex`,
`prevout_amount_sats`, `input_index`), plus provenance metadata
(seat, fetch time, method, spec source, per-fixture source URLs).
The extra provenance fields are ignored by
`tools/ci/check_371_nonce.py`, which reads only the spec fields.

## What this does and does not prove

This seat verified provenance and cross-explorer agreement only.
Fixture integrity in the strong sense — raw tx hashes to the stated
txid, witness shape, sighash type, `r` prefix, BIP143 `z`
recomputation, ECDSA verification against the target pubkey — is
asserted by `check_371_nonce.py` in CI, by design (371: "a wrong or
truncated fetch fails CI loudly instead of producing a false
null"). Until that CI run, the nonce leg remains UNRUN on real
signatures: real signatures parsed by this seat 0, real relations
tested 0. Same-k / k2 = -k1 remain pre-closed by agent-268's
differing `r` prefixes.

## Next (coordinator only)

1. Commit `data/tx_spend_fixtures.json` with this report; the
   seat-371 CI step (`python tools/ci/check_371_nonce.py`, per 371's
   workflow note) then executes the real 8,196-relation box with no
   script change. Report counts / `RELATION_HIT` only.
2. Sealed-hit protocol is 371's, unchanged: on `RELATION_HIT`, stop,
   report hit=1 to the owner in chat only, no scalar derivation in
   CI or in-tree.
3. A null (fixtures present, hits 0, controls green) kills
   reuse/related-nonce as stated; do not widen the box post hoc.

## Verdict

**NOT SOLVED. Candidates 0, hits 0.** Fixtures fetched 2/2 from two
agreeing public explorers and archived with provenance; the
decisive test is now one CI run away, and remains unrun until then.
