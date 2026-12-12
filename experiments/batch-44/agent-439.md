# Agent 439 — Artefact inventory repeat (incl. new fixtures file)

Candidates 0, hits 0. Counts only: no value of any key, fragment,
scalar, signature, address, or hash is printed in this report.

## Snapshot and drift warning

- Scanner: `tools/ci/check_378_inventory.py` — EXISTS (6,085 bytes,
  tracked), pure stdlib, counts by pattern class only, never prints a
  matched value. Run twice this seat: 2026-12-12T05:16:23Z
  (746 files) and 05:16:53Z (751 files); pattern counts identical
  across both runs, gate PASS (exit 0) both times.
- The tree is being written by parallel batch-44 seats during the
  scan (744 tracked files; 6 untracked batch-44 seat files and
  1 untracked source note at second run). Counts below are the
  05:16:53Z snapshot, not a permanent truth. This report itself
  adds 1 file after the snapshot. Rerun the scanner for the
  current tree.

## Counts by pattern class, with delta vs seat 378 baseline

| class | 378 | 439 | delta | class | 378 | 439 | delta |
|---|---:|---:|---:|---|---:|---:|---:|
| wif_strict | 3 | 3 | 0 | hex64 | 58 | 73 | +15 |
| wif_valid_scalar1 | 2 | 3 | +1 | hex66_pubkey | 27 | 28 | +1 |
| wif_valid_other | 0 | 0 | 0 | hex32_63_with_af | 17 | 22 | +5 |
| wif_shaped_invalid | 1 | 0 | −1 | decimal_30plus | 12 | 12 | 0 |
| base58_51_52_any | 3 | 3 | 0 | bech32_addr | 91 | 93 | +2 |
| base58_46_50 | 0 | 0 | 0 | btc_legacy_addr | 4 | 4 | 0 |
| base58_30_45 | 7 | 7 | 0 | quoted_token_list_lines_ge4 | 47 | 48 | +1 |
| xprv_like | 0 | 0 | 0 | suspicious_filenames | 0 | 0 | 0 |
| xpub_like | 0 | 0 | 0 | env_or_key_files | 0 | 0 | 0 |
| pem_private | 0 | 0 | 0 | gitignore_files | 0 | 1 | +1 |
| token_prefix | 0 | 0 | 0 | files_scanned | 681 | 751 | +70 |
| secret_assign | 0 | 0 | 0 | binary_files_scanned | 32 | 32 | 0 |
| url_credentials | 0 | 0 | 0 | | | | |

Delta reading: +70 files is batches 39–43 seat files, 3 new
`tools/ci/check_41x_*.py` scripts, roster/data additions, and
in-flight batch-44 files. Every hard-fail class stayed 0.
Two seat-378 findings are now closed in-tree:

- Defective WIF-shaped test vector: FIXED. `wif_shaped_invalid`
  1 → 0 and `wif_valid_scalar1` 2 → 3, `wif_strict` unchanged at 3:
  all 3 WIF-shaped strings are now the valid scalar-1 test vector.
  No valid WIF with any other scalar exists (`wif_valid_other` 0).
- Missing `.gitignore`: LANDED. `gitignore_files` 0 → 1; root
  `.gitignore` is 6 lines covering wif/key/pem/env/pycache classes.

## New fixtures file classification: public chain data

`data/tx_spend_fixtures.json` (2,343 bytes, tracked, landed batch 42)
is the one new data artefact since seat 378. Structure, counts only:

- Top level: 2 keys (`fixtures`, `provenance`).
- `fixtures`: list of 2 records, each 6 keys (`input_index`,
  `label`, `prevout_amount_sats`, `raw_tx_hex`, `source_urls`,
  `txid`). No key-material field name present.
- Per record: `txid` is 64 hex chars; `raw_tx_hex` is 452 / 446 hex
  chars (226 / 223 bytes); `source_urls` is 2 URLs (97 and 100
  chars); `label` 17 chars; 2 integer fields.
- `provenance`: 6 keys (`batch`, `fetched_utc`, `method`, `note`,
  `seat`, `spec_source`); 2 integers, 4 strings (17–232 chars).
- Pattern counts inside the file alone: hex64 6 (= 2 txid fields +
  4 txids embedded in the 4 source URLs), hex66 0, hex32_63 0,
  bech32 0, WIF-shaped 0, decimal_30plus 0, URLs 4. It accounts for
  6 of the +15 hex64 delta; the rest is batch 39–43 reports/scripts.
- Chain-data verification (internal, values not printed): both
  records parse as version-1 SegWit transactions, 1 input and
  2 outputs each, empty input scripts, output script lengths
  25/22 and 22/22 bytes, witness stacks of 2 items each
  (72-byte signature item + 33-byte pubkey item, the standard
  public P2WPKH witness shape). For both records the
  witness-stripped serialization double-SHA256 equals the stored
  `txid` field: 2/2 match. The file is exactly what it claims to
  be — two already-broadcast public spend transactions with
  provenance — not key material. The signatures and pubkeys inside
  the raw transactions are public chain data by construction.
- Classification: PUBLIC CHAIN DATA, cleared. Not a violation,
  not a candidate source; candidates checked 0, hits 0.

## Scanner wiring gap (unchanged from seat 378)

The scanner exists and passes, but it is still not run by CI:
`.github/workflows/verify.yml` (1 workflow) contains 0 references
to `check_378_inventory` and 0 `check_*` invocations at all — it
runs the unit tests and a census grep only. A repo-wide search for
the scanner filename finds 1 mention, in seat 378's own report.
So the inventory gate is manual-only; a future seat could commit
key material and CI would not catch it. `.gitignore` (now landed)
is the only automatic first line. Recommendation unchanged:
integrator to add one CI step running the scanner. This seat did
not edit the workflow (parallel seats writing; integrator lands
shared-file changes once).

## Violations: 0

No xprv, no PEM key, no API token, no secret assignment, no
credential URL, no env/key file, no suspicious file name, and no
valid WIF other than the scalar-1 test vector exists in the working
tree at snapshot. Binary files unchanged at 32. All other pattern
classes are the public/derived artefacts classified by seat 378,
plus the fixtures file classified above and small count growth
(hex64 +15, hex32_63 +5, bech32 +2, hex66 +1, quoted lists +1)
from batches 39–43, with no new pattern class appearing.

## Limits of this inventory

- Working tree only: `.git` history was not scanned, so a secret
  committed and later deleted would not appear here.
- Classification of the +15/+5/+2/+1 growth outside the fixtures
  file is by pattern class and delta, not per-hit re-derivation;
  seat 378's per-hit classification stands for the baseline, and
  no hard-fail class moved.
- Counts drift while parallel seats write; the scanner is the
  reproducible artefact, this report is its snapshot.

## Verdict

Violations 0. Candidates 0, hits 0, NOT SOLVED. Scanner exists and
passes (manual-only, not CI-wired — the one open gap). New fixtures
file is verified public chain data, 2/2 txid match. Seat 378's
defective-vector and missing-.gitignore findings are both closed.
No commit made by this seat.
