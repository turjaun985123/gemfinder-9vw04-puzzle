# Agent 411 — Fixture spec freeze: `data/tx_spend_fixtures.json`

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Spec-freeze seat only:
no fetch, no local run, no candidate/key/scalar printed, no author
contact, no shared file edited, no commit. Sole deliverable is this
file. Inputs: agent-371 leg B (batch-38), batch-41 README
(INTAKE-NOT-LANDED, 410 agents, hits 0, batch 42 READY, no dependency
except pre-emption), and the as-committed parser in
`tools/ci/check_371_nonce.py` (read, not run).

This freeze is binding on seats 412 (fetch) and 413 (integrity
cross-check). Spec-before-fetch ordering (agent-410 §4) is satisfied
by this seat: nothing is fetched against an unfrozen schema.

## 1. What the fixture is for (unchanged from 371)

The S1 affine related-nonce box k2 = a·k1 + b, a ∈ {−2,−1,1,2},
b ∈ [−1024, 1024] (8,196 relations), over the two known spends of the
target. Same-k and k2 = −k1 are already closed by agent-268 (differing
r prefixes) and are not reopened by this fixture. Full (r, s, z) is
not in the repo; the fixture supplies the raw transactions from which
CI recomputes everything. No sighash, r, s, or z value is ever trusted
from the fetcher.

## 2. Frozen schema (v1)

File: `data/tx_spend_fixtures.json`, UTF-8 JSON, one top-level object.

```json
{
  "schema_version": 1,
  "fixtures": [
    {
      "label": "spend1_2021-10-20",
      "txid": "82702e8a59babe3ad12ac5c7246f9ea98ad384860c9bbb119a6aeaf184146cb0",
      "raw_tx_hex": "<full segwit raw transaction hex, witness included>",
      "prevout_amount_sats": 2547616,
      "input_index": 0,
      "provenance": {
        "source": "<explorer name or own-node>",
        "source_url": "<public URL the raw hex was retrieved from, or null for own node>",
        "retrieved_at_utc": "<ISO-8601 UTC timestamp>",
        "fetched_by": "<role, e.g. coordinator>",
        "cross_check_source": "<second independent source name>",
        "cross_check_agreed": true,
        "amount_source": "<where prevout_amount_sats was read>",
        "raw_tx_byte_len": 0,
        "raw_tx_sha256": "<sha256 of the decoded raw_tx bytes, lowercase hex>"
      }
    },
    {
      "label": "spend2_2024-11-28",
      "txid": "67dbb2436ed6d064b96b5854c31f74856e86152a11a4ea8224bbd3ba78984a21",
      "raw_tx_hex": "<full segwit raw transaction hex, witness included>",
      "prevout_amount_sats": 513532,
      "input_index": 0,
      "provenance": { "...": "same nine fields as spend1" }
    }
  ]
}
```

Txids, amounts, and labels above are agent-268's record via agent-371,
copied verbatim; they are public chain identifiers, not key material.

### Field rules (all mandatory unless stated)

Top level — exactly two keys, no others:

| Field | Type | Rule |
|---|---|---|
| `schema_version` | integer | Exactly `1`. |
| `fixtures` | array | Exactly 2 entries, spend1 first, spend2 second. |

Per fixture — exactly the six keys shown, no others:

| Field | Type | Rule |
|---|---|---|
| `label` | string | Exactly `spend1_2021-10-20` / `spend2_2024-11-28`. Load-bearing: the CI script sorts by label, so these values fix which signature is (r1,s1,z1) vs (r2,s2,z2). |
| `txid` | string | 64 lowercase hex chars, exactly the values above. The set of the two must equal agent-268's pair; duplicates forbidden. |
| `raw_tx_hex` | string | Full segwit serialization **including witness**, lowercase hex, even length, no `0x` prefix, no whitespace or line breaks. |
| `prevout_amount_sats` | integer | Exactly 2547616 (spend1) / 513532 (spend2). JSON number, not string. |
| `input_index` | integer | Exactly `0`. (The script defaults it if absent; the freeze makes it explicit and required.) |
| `provenance` | object | Exactly the nine fields below. |

Provenance — exactly nine keys, no others:

| Field | Type | Rule |
|---|---|---|
| `source` | string | Non-empty. Explorer name or `own-node`. |
| `source_url` | string or null | Public retrieval URL; null only for own-node. Must not contain credentials, tokens, or API keys — use a keyless public endpoint or record null + explorer name. |
| `retrieved_at_utc` | string | ISO-8601 with `Z`, e.g. `2026-12-12T05:30:00Z`. |
| `fetched_by` | string | Role only (e.g. `coordinator`), not a personal identifier. |
| `cross_check_source` | string | Non-empty, different from `source`. |
| `cross_check_agreed` | boolean | Must be `true` to archive (see §3). |
| `amount_source` | string | Non-empty; where the prevout amount was read (the amount is not inside the raw tx, so its provenance is recorded separately). |
| `raw_tx_byte_len` | integer | Byte length of decoded `raw_tx_hex`; must equal `len(raw_tx_hex)/2`. |
| `raw_tx_sha256` | string | 64 lowercase hex; sha256 of the **decoded bytes** of the full raw tx. |

Why `raw_tx_sha256`/`raw_tx_byte_len` exist: a txid commits only to
the non-witness serialization, so the txid match alone does not bind
the witness bytes the leg actually reads. The full-raw hash binds
them for seat 413's counts-only cross-check. (CI additionally
constrains the witness via target-pubkey match, r-prefix match
against agent-268, and ECDSA verification, so a substituted witness
fails CI rather than yielding a false null.)

### Forbidden content

- No private key, scalar, WIF, seed, nonce, or derived (a, b) value
  anywhere in the file, in any field, at any nesting level.
- No `r`, `s`, or `z`/sighash fields: CI recomputes them; a fetcher-
  supplied value would be an untrusted input and a needless copy of
  signature material beyond the raw tx itself.
- No unknown/extra fields beyond the frozen sets above. Unknown
  fields are how key material gets smuggled into a "provenance" file;
  seat 413 rejects the file on any extra key, counts-only.
- No comments (JSON has none), no trailing data after the object.

### Compatibility with the committed CI script (verified by reading)

`check_371_nonce.py` reads `doc["fixtures"]`, asserts exactly 2
entries, txid set equals agent-268's pair, sorts by `label`, and per
entry reads `txid`, `prevout_amount_sats`, `input_index` (default 0),
`raw_tx_hex`; it then asserts txid match against the raw bytes,
segwit, 1 input, `input_index == 0`, amount and r-prefix match
against agent-268, witness = [DER sig + SIGHASH_ALL byte, target
pubkey], and ECDSA verification against the target pubkey before any
relation test. It ignores `schema_version` and `provenance`, so this
freeze needs **no script change**. Conversely the script does not
enforce provenance: provenance completeness is seat 413's check, and
nobody may claim CI verified it.

## 3. Fetch rules (seat 412, outside CI)

1. **Outside CI only.** CI is offline and stays offline; the fetch is
   a coordinator/parent act against public chain data. No network
   call is added to any CI script for this leg.
2. **Public chain data only.** Any public explorer or own node. No
   author contact, no private data source, nothing beyond the two
   already-known spend txids.
3. **Two independent sources, byte-for-byte.** Retrieve each raw tx
   from `source` and `cross_check_source`; archive only if the two
   hex strings agree exactly after lowercasing/trimming (the only
   permitted normalization). On disagreement: archive nothing, report
   counts only (sources tried, agreements 0/2), S1 stays open.
   `cross_check_agreed` is therefore always `true` in an archived
   file; a `false` value means the file must not exist.
4. **Amount read, not assumed.** `prevout_amount_sats` is read from
   the prevout (previous tx output / explorer input record) at fetch
   time and recorded with `amount_source`, even though CI re-asserts
   it against agent-268. Copying the expected number from this spec
   without reading it defeats the check.
5. **Hash at fetch time.** `raw_tx_byte_len` and `raw_tx_sha256` are
   computed from the exact archived hex, so seat 413 can detect any
   post-fetch edit by recomputation.
6. **One file, one commit by the integrator.** Seats 412/413 do not
   commit; the integrator archives the file and the same CI run that
   includes it executes the real 8,196-relation box with no script
   change.

## 4. Outcome vocabulary (pre-registered, no reinterpretation)

Exactly one of these may be reported, counts only:

- **FIXTURES_MISSING / NONCE_LEG_UNRUN=1** — file absent. S1-STILL-OPEN.
  Not a null result; simulated or synthetic spends never count as
  fixture closure (agent-410 §4).
- **Fixture invalid** — any CI assert fails (txid/amount/r-prefix/
  pubkey/verify/shape) or seat 413 finds a schema/provenance
  violation. CI red, counts only, file fixed or withdrawn; never
  silently skipped, never reported as a null.
- **Controls failed** — planted-reuse/distinct/shuffled control
  asserts fail. The leg's verdict is void regardless of the real-box
  output; report control counts only.
- **Null** — fixtures valid, controls green, `NONCE_LEG_RUN=1`,
  `real_relations_tested 8196`, hits 0. Kills reuse/related-nonce
  **as stated** (the frozen box); the box is not widened post hoc
  (agent-328 kill criterion). Biased-nonce HNP (S3) is untouched by
  this null and remains separately gated on signature count.
- **RELATION_HIT / hits 1** — sealed-hit protocol, §5. The batch's
  only flip path; not a quiet ledger entry.

No weight movement (K/P/N) is claimed from S1 in any outcome except
via the sealed-hit path ending the programme (agent-410 §4, seat-419
ledger rule).

## 5. Sealed-hit rules (frozen)

If CI ever prints `RELATION_HIT`:

1. **Stop.** No further seats run, no box widening, no follow-up
   relation variants, no log archaeology. By construction the log
   contains no scalar and not even the hitting (a, b); nobody tries
   to reconstruct either from timing, ordering, or reruns.
2. **Report hit=1 only**, to the owner, in chat only. Not in a commit
   message, issue, PR, or any public surface. The public record may
   say at most that the leg produced a hit and the programme stopped.
3. **No scalar in CI, ever.** Derivation/recovery of any scalar
   happens offline under the owner's direction only, never in CI,
   never committed, never printed in any seat file (README law 4).
   This freeze authorizes no recovery step by itself.
4. **Fixture and script stay** as the public proof of method,
   unedited after the hit, so the result remains reproducible in
   form without disclosing the scalar.
5. **No spending, moving, or probing** of the prize is authorized by
   this spec or by a hit; that is exclusively the owner's decision,
   outside this programme's seats.

The same sealing applies in miniature to near-misses: there is no
"close relation" reporting category. Output is hits 0 or hits 1.

## 6. Change control

This schema is frozen at v1. Any change — field added/removed/
renamed, label or amount altered, provenance relaxed — requires a
new seat or integrator note stating the change and a `schema_version`
bump, plus a read-check that `check_371_nonce.py` still parses the
file, before any re-fetch. Silent edits to an archived fixture file
are detected by `raw_tx_sha256` recomputation (seat 413) and treated
as fixture-invalid, not as a spec update.

## Counts / verdict

- Candidates checked: **0**. Hits: **0**. NOT SOLVED.
- Schema frozen: 2 top-level keys, 6 keys/fixture, 9 provenance keys,
  2 fixtures, forbidden-content list, fetch rules, outcome
  vocabulary, sealed-hit rules. Compatible with the committed CI
  script with no script change (by reading; unverified by execution,
  per seat law).
- S1 state after this seat: **S1-STILL-OPEN**, pending seat 412 fetch
  outside CI and seat 413 counts-only integrity cross-check.

## Next (coordinator / seats 412–413)

1. Seat 412: fetch per §3; report counts only (sources, agreements
   x/2, byte lengths) — never the hex in a seat file.
2. Seat 413: verify schema/provenance/hash counts-only against §2;
   reject on any extra key or mismatch.
3. Integrator archives the file; CI runs controls + real box;
   report per §4 vocabulary, or §5 if `RELATION_HIT`.
