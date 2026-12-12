# Agent 413 — Fixture-integrity gate for agent-371 leg B (CI)

**Candidates checked: 0. Hits: 0. NOT SOLVED. CI-pending** (no local
execution; reading/writing only). No commit, no shared file edited,
no author contact, no candidate/key/fragment printed anywhere.
Deliverables: `tools/ci/check_413_fixtures.py`, this file.
Input read: batch-38 agent-371 (both legs), its
`tools/ci/check_371_nonce.py`, batch-27 agent-268 (the two-explorer
record 371's fixture spec rests on), `data/puzzle.json`, and
`.github/workflows/verify.yml` as it stands.

## Why this seat exists

Agent-371 leg B (S1 related-nonce affine box, 8,196 relations) is
UNRUN pending one coordinator fetch: the two raw spend transactions
archived as `data/tx_spend_fixtures.json`. That file is still absent
(`data/` holds only `grid.txt` + `puzzle.json`, read this seat), so
371's script would still print `FIXTURES_MISSING`. Check-371 already
asserts txid/amount/pubkey/r-prefix internally, but only as a
precondition inside the nonce leg — a bad fetch and a genuine null
would both surface from the same script. This seat splits the
concern: a standalone integrity gate that must go green on the
archived fixtures before any 371 relation result (hit or null) is
read as evidence. It derives no candidate and tests no relation.

## What the script checks

`check_413_fixtures.py`: pure stdlib, no network; the only non-stdlib
import is the repo's own proven RIPEMD160 fallback + bech32 decoder
from `check_080_hash160.py` (the same import 371 uses), loaded lazily
so the missing-fixture path needs stdlib only. Output is match
counts only — no txid, amount, script, pubkey, or signature value is
printed; assert messages are static category strings.

52 counted checks on the fixtures-present path (6 global + 23 per
fixture), every expected value copied from agent-268:

- **Global:** `puzzle.json` pubkey = recorded target pubkey; address
  type P2WPKH; bech32 witness program = HASH160(target pubkey)
  (ties address ↔ pubkey ↔ script together); exactly 2 fixtures;
  string labels; label set = the two 371 spends.
- **Per fixture:** stated txid = 268 record; `input_index` is the
  integer 0; `prevout_amount_sats` is an int equal to 268
  (2,547,616 / 513,532); `raw_tx_hex` even-length hex; segwit
  marker; version 1; locktime 0; exactly 1 input, 2 outputs;
  canonical varints throughout; no trailing bytes; empty scriptSig;
  prevout link = 268 (spend1 spends the funding output; spend2
  spends spend1's self-change output — the chain link, so a swapped
  or unrelated pair cannot pass); sequence = 268
  (`0xfffffffe` / `0xffffffff`); output amounts in order = 268
  (payment-first, self-change-second); implied fee = 268
  (1,728 / 1,128 sats) and positive; one witness stack, 2 items;
  witness pubkey = target pubkey; self-change output script =
  `0x0014 || HASH160(target pubkey)`; signature item is DER +
  SIGHASH_ALL with r/s in [1, N) and r prefix = 268
  (`d546904c…` / `d410ce84…`, which also re-closes same-k / −k);
  **recomputed txid** (double-SHA256 of the non-witness
  serialization, reversed) = stated txid.

Success output (counts only): `fixtures_parsed 2`, eight match
counters each 2 (`txid_matches`, `prevout_amount_matches`,
`output_amount_matches`, `fee_matches`, `prevout_link_matches`,
`pubkey_matches`, `script_matches`, `r_prefix_matches`),
`checks_run 52 checks_passed 52`, `FIXTURES_OK=1`,
`candidates 0 hits 0`.

## Absent / malformed behaviour (the current state)

- **Absent** (repo state today): prints `FIXTURES_MISSING`,
  `FIXTURES_LEG_UNRUN=1`, `fixtures_parsed 0 checks_run 0`,
  `candidates 0 hits 0`, exits 0. Explicit unrun, not a pass —
  same marker convention as 371, so a coordinator scanning CI logs
  sees one consistent signal from both scripts.
- **Present but wrong** (truncated hex, swapped labels, wrong
  amount, non-target pubkey/script, txid mismatch, extra fixture,
  non-canonical varint, trailing bytes): an assert fails CI.
  Present-but-wrong is never downgraded to the missing marker.

## Coordinator actions (exact)

1. Archive `data/tx_spend_fixtures.json` per agent-371's spec
   (fetch outside CI; public chain data). No script change needed.
2. `verify.yml` still has **no `tools/ci/` step at all** (read this
   seat: checkout, setup-python 3.12, unittest discover, census) —
   so neither 371 nor this gate runs in CI until a step is added.
   Add, alongside 371's pinned-Pillow step for its pixel leg:

   ```yaml
      - name: Seat 413 fixture gate + seat 371 nonce leg
        run: |
          python tools/ci/check_413_fixtures.py
          python tools/ci/check_371_nonce.py
   ```

   Order matters: 413 first. If 413 is red, the fixture fetch is
   wrong — re-fetch, do not read 371's output. If 413 prints
   `FIXTURES_OK=1`, 371's same-run verdict (null or `RELATION_HIT`)
   is decisive for the box as stated, under 371's sealed-hit
   protocol, which this seat does not alter.
3. Report counts/markers only, per 371.

## Verdict

Candidates **0**, hits **0**, NOT SOLVED. Fixture integrity is now
gated independently of the nonce leg: 52 checks encoded, 0 run
(fixtures absent, no CI step yet — both coordinator actions above).
Nothing here moves K/P/N; it only ensures that when leg B finally
runs, its result is about the real spends and not about a bad fetch.
