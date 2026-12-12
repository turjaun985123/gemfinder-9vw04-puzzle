# Agent 371 — Seat-274 pixel leg (CI) + S1 ECDSA related-nonce

**Candidates checked: 0. Hits: 0. NOT SOLVED. CI-pending** (no local
execution; reading/writing only). Two legs, both counts-only, no
candidate/key/fragment printed anywhere, no author contact, no
shared file edited, no commit. Deliverables:
`tools/ci/check_371_pixel.py`, `tools/ci/check_371_nonce.py`, this
file. Batch-37 state taken as given (370 agents, hits 0).

## Leg A — seat-274 pixel measurements in CI

### What 274 pre-registered, and what this script runs

Agent-274 §5 (local census; its CI script's Pillow leg was optional
and, in the stock workflow, unrun): first 30,000 pixels,
RGB-interleaved, bit-planes 0–2, first 8,192 extracted bytes,
printable fraction (random ≈ 0.37, text > 0.9), puzzle vs
table/chains/shanks controls, pre-registered bound **printable <
0.50 for every file/plane**; plus a background-masked LSB column
(max channel > 40). 274's measured table: puzzle planes
0.049/0.054/0.035, masked 0.302; controls all ≤ 0.275.

`check_371_pixel.py` runs exactly that, with two stated precisions:

1. **Masked denominator.** 274's md reports the masked column but
   `check_274_enc.py` never implemented it, and the md does not
   state the masked byte count. This script defines it: masked
   pixels within the same first 30,000, LSB per channel, bytes
   capped at 8,192, `bytes` printed per cell, bound asserted when
   bytes ≥ 256. Consequence: the masked fraction may not reproduce
   274's 0.302 digit-for-digit if 274 used a different denominator;
   the verdict statistic is the < 0.50 bound, not the third decimal.
2. **Supplementary controls ordered for this seat** (same statistic,
   same bound; they do not replace the 274 controls): shuffled
   puzzle pixels (seed 371371, identical marginals, order destroyed)
   and M/G/N/O pair-cell pixel subsets (seat-235 geometry
   tops/xb + `data/grid.txt`, pair = letter+digit cells, reading
   order, capped at 30,000 px/class, pairs asserted = 20/class; O
   included so the grey class is measured on identical footing).
   Note M/G/N/shuffled is the programme's grid-selector control
   idiom; 274 itself pre-registered table/chains/shanks. The class
   subsets are therefore labelled supplementary, not "274-exact".

Positive control: synthetic pixels whose plane-0 LSBs encode a
repeated printable byte must score printable > 0.9 (asserted; bytes
never printed), proving the statistic can fire. Cells measured if
PIL present: (4 files + shuffled + 4 classes) × 4 = 36. Any bound
violation fails CI; per 274, report counts, do not reinterpret or
extract post hoc.

### PIL availability — coordinator action required (exact)

Read `.github/workflows/verify.yml` as it stands: checkout,
setup-python 3.12, unittest discover, census. **No pip install
step, and no `tools/ci/` step at all.** So as-is, CI would print
`PIL_MISSING` + `PIXEL_LEG_UNRUN=1` and exit 0 — an explicit unrun,
not a pass. I did not edit the workflow (shared file). Coordinator
must add, before the seat-371 run step:

```yaml
      - name: Install Pillow (seat 371 pixel leg)
        run: python -m pip install "Pillow==11.3.0"
      - name: Seat 371 pixel + nonce legs
        run: |
          python tools/ci/check_371_pixel.py
          python tools/ci/check_371_nonce.py
```

Pinned `Pillow==11.3.0` (py3.12-compatible); JPEG decode is
libjpeg-family in every Pillow build, and the verdict is a bound
with wide margin (274 max cell 0.302 vs 0.50), so decoder-version
drift cannot plausibly flip it — but pin anyway for reproducibility.

**Leg A verdict: UNRUN in CI until the coordinator adds the pinned
dependency + run step above.** Expected result if run: all 36 cells
printable < 0.50, `bound_violations 0`, `PIXEL_LEG_RUN=1`, closing
274's pixel leg in CI. That expectation is 274's local measurement,
not a result of this seat.

## Leg B — S1 ECDSA nonce reuse / related nonce (agent-328)

### Correction to 328's premise, from the repo

328 S1 says no signature values are archived. Partly stale:
agent-268 (batch-27) archived both spend txids, prevout amounts,
single-input structure, witness pubkey = target, and signature `r`
prefixes — and they **differ**. So same-k (a=1, b=0) and k₂=−k₁
(a=−1, b=0) are already closed; no seat should re-spend them as
open. What remains genuinely untested is 328's affine box
k₂ = a·k₁ + b, a ∈ {−2,−1,1,2}, b ∈ [−1024, 1024] (8,196 relations,
cap 10,000), which needs full (r, s, z) for both spends. Searched
the repo: `data/` holds only `grid.txt` + `puzzle.json`; no full
r/s/z, raw tx, or witness fixture exists in-tree. Per this seat's
law (no network in the CI script; embed only what is already in the
repo), the real leg therefore cannot run yet.

### Script behaviour

`check_371_nonce.py`, pure stdlib (RIPEMD160 via check_080's proven
pure fallback, as check_288 does):

- **Controls always run** (328-mandatory): planted same-k synthetic
  pair must hit; distinct-nonce synthetic pair must miss;
  shuffled-sighash (z₁/z₂ swapped) must miss. 3 × 8,196 = 24,588
  control relations. Synthetic scalars are hash-derived in-script,
  never printed, not puzzle candidates. A control failure fails CI.
- **Fixtures absent** (current repo state): prints
  `FIXTURES_MISSING` + `NONCE_LEG_UNRUN=1`,
  `real_signatures_parsed 0 real_relations_tested 0`, hits 0,
  exits 0. Explicit unrun, not a null result.
- **Fixtures present:** parses both raw txs, asserts txid match,
  1 input, witness = [DER sig + sighash byte, target pubkey],
  SIGHASH_ALL, prevout amount and `r` prefix match agent-268's
  record (match counts only), recomputes BIP143 z, ECDSA-verifies
  each signature against the target pubkey, then runs r₁=r₂ count +
  the 8,196-relation affine box. Verification of each implied
  scalar against the pubkey is done by incremental point addition
  (d is affine in b); **no derived scalar is ever printed, logged,
  or returned.** A hit prints `RELATION_HIT` and `hits 1` only —
  not even (a, b).

### Exact fixture spec for the coordinator

Fetch the two raw transactions outside CI (any public explorer or
own node; public chain data), archive as
`data/tx_spend_fixtures.json`:

```json
{"fixtures": [
  {"label": "spend1_2021-10-20",
   "txid": "82702e8a59babe3ad12ac5c7246f9ea98ad384860c9bbb119a6aeaf184146cb0",
   "raw_tx_hex": "<full segwit raw transaction hex>",
   "prevout_amount_sats": 2547616, "input_index": 0},
  {"label": "spend2_2024-11-28",
   "txid": "67dbb2436ed6d064b96b5854c31f74856e86152a11a4ea8224bbd3ba78984a21",
   "raw_tx_hex": "<full segwit raw transaction hex>",
   "prevout_amount_sats": 513532, "input_index": 0}]}
```

Txids/amounts are agent-268's record, re-asserted in-script, so a
wrong or truncated fetch fails CI loudly instead of producing a
false null. No other fields are needed; z is recomputed in CI, so
no sighash value has to be trusted from the fetcher.

### Sealed-hit protocol

If CI ever prints `RELATION_HIT`: (1) stop — no further seats, no
box widening, no log archaeology (the log contains no scalar, by
construction); (2) coordinator reports hit=1 to the owner in chat
only; (3) scalar derivation/recovery happens offline under the
owner's direction, never in CI, never committed (README law 4);
(4) the fixture file and script stay as the public proof of method.
A null (fixtures present, hits 0, controls green) kills
reuse/related-nonce **as stated** — the box is not widened post hoc
(328 kill criterion); biased-nonce HNP remains S3, separately gated
on signature count, untouched by this null.

**Leg B verdict: UNRUN on real signatures (`FIXTURES_MISSING`
path), controls encoded and CI-asserted; same-k/−k already closed
by agent-268.** One coordinator fixture fetch converts this to a
decisive 8,196-relation test with no script change.

## Counts / hits / verdict

- Candidates checked: **0**. Hits: **0**. NOT SOLVED.
- Leg A: 36 cells encoded, 0 run in CI yet (PIL absent from
  workflow); verdict **UNRUN-pending-pinned-Pillow**, expected
  bound-clean per 274's local table.
- Leg B: 24,588 control relations encoded (CI-asserted), 0 real
  relations run (fixtures absent); verdict
  **UNRUN-pending-fixtures**, same-k/−k pre-closed by 268.
- Neither leg, run or unrun, moves K/P/N; a Leg B hit would end the
  programme, a Leg A violation would be reported as counts only.

## Next (coordinator only)

1. Add the pinned Pillow install + seat-371 run step (exact YAML
   above); report CI verdict + the 36 cell counts.
2. Archive `data/tx_spend_fixtures.json` per spec; same CI run then
   executes the real S1 box. Report counts / `RELATION_HIT` only.
3. Do not assign further pixel-stego or same-k seats; reopen Leg A
   only on a bound violation, Leg B only via the sealed-hit path.
