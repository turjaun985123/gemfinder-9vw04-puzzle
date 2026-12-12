# Agent 378 — Artefact inventory: key material / secrets scan

Candidates 0, hits 0. No value of any key, fragment, or scalar is printed
in this report: every hit is file + line + type only, redacted.

## Snapshot and drift warning

- Scanner snapshot: 2026-12-12T05:05:02Z, 681 files scanned (32 binary),
  `.git` excluded. Classification pass at 05:05:09Z gave identical counts.
- The tree was being written by parallel batch-38 seats during the scan:
  the first pass saw 667 files and 1 WIF-shaped hit; by the snapshot,
  new seat files had added 14 files and 2 more WIF-shaped hits. Counts
  below are the snapshot, not a permanent truth. Rerun the scanner for
  the current tree.
- Scanner: `tools/ci/check_378_inventory.py` (pure stdlib, counts by
  pattern class only, never prints a matched value; self-scan clean).
  Gate result at snapshot: PASS (exit 0).

## Counts by pattern class (snapshot)

| class | count | class | count |
|---|---:|---|---:|
| wif_strict | 3 | hex64 | 58 |
| wif_valid_scalar1 | 2 | hex66_pubkey | 27 |
| wif_valid_other | 0 | hex32_63_with_af | 17 |
| wif_shaped_invalid | 1 | decimal_30plus | 12 |
| base58_51_52_any | 3 | bech32_addr | 91 |
| base58_46_50 | 0 | btc_legacy_addr | 4 |
| base58_30_45 | 7 | quoted_token_list_lines_ge4 | 47 |
| xprv_like | 0 | suspicious_filenames | 0 |
| xpub_like | 0 | env_or_key_files | 0 |
| pem_private | 0 | gitignore_files | 0 |
| token_prefix | 0 | files_scanned | 681 |
| secret_assign | 0 | binary_files_scanned | 32 |
| url_credentials | 0 | | |

Extra first-pass checks (667-file tree): bearer-auth headers 0,
any PEM BEGIN header 0, workflow secret references 0, env-var
references 0, hidden files outside `.github` 0, symlinks 0.
Label words are discussion, not material (first pass): WIF 1917
mentions, fragment 1953, scalar 1259, private-key 292, secret 81,
mnemonic/seed-phrase 26.

## Classification of every material hit

### Violations: 0

No valid private key other than the known scalar-1 test vector, no
xprv, no PEM key, no API token, no secret assignment, no credential
URL, no env/key file, and no suspicious file name exists in the
working tree at snapshot. Every scalar-shaped value found (hex64,
hex32-63, decimal-30+, base58-30-45, and the invalid WIF-shaped
string) was checked internally by deriving its public key and
comparing with the target: target-scalar hits 0 in every class.
No solution scalar is present in the tree in any of those encodings.

### WIF-shaped: 3 hits, all test vectors, 1 defective

- `tests/test_verify.py:11` — valid compressed WIF, scalar 1,
  commented as the well-known test vector. Public/test, not a violation.
- `tools/ci/check_376_oracle.py:164` — valid compressed WIF, scalar 1,
  same test vector (arrived during this scan from a parallel seat).
  Public/test, not a violation.
- `tools/ci/check_376_oracle.py:167` — WIF-shaped (51 chars) but
  INVALID: prefix byte is not 0x80, checksum fails, scalar is not 1,
  and it does not derive the target public key. Context (comment at
  line 162, assertion at line 167) shows it was intended as the
  uncompressed scalar-1 round-trip vector. Classification: defective
  test vector, not a secret leak — but it cannot pass a correct
  WIF decoder, so seat 376 / the integrator should fix or remove it.
  This seat did not edit another seat's file.

### Public puzzle data

- bech32 addresses: 91 occurrences, 3 distinct, all length 42
  (PUZZLE.md 2, README.md 1, data 1, sources 1, experiments 57,
  tools 29). Public target/related addresses.
- hex66 compressed pubkeys: 27 occurrences, 2 distinct (PUZZLE.md 1,
  README.md 1, data 1, experiments 20, tools 3, tests 1). Public.
- Canonical data shape, `data/puzzle.json:1`: address (len 42),
  compressed_pubkey (len 66), mask_example (len 36, the public
  fragment mask), grid pattern (len 24), token field (len 5, puzzle
  id, not a credential), prize/UTXO integers, source URL. Public.
- `data/grid.txt`: 21 lines of length 50, half letters half digits.
  The public grid. No contiguous base58 string of length 36 exists
  anywhere (count 0); fragments live only as the public mask/grid.
- Legacy addresses inside base58_30_45: `experiments/batch-27/agent-268.md:55`
  and `:56` (length 34, on-chain transaction history). Public chain data.
- Source hashes: 26 of the hex64 hits are sha256-labelled lines in
  `sources/*.md` (line 6 or 9 of each source note). Public provenance.

### Derived / test artefacts, cleared

- hex64, remaining 32: curve constants in `tools/verify.py:8-11`
  (field prime, order, generator), order constants at
  `tools/ci/check_287_alg.py:35`, `check_282_alg.py:27`,
  `check_313_mitm.py:37`, `check_364_r2.py:42`, `check_371_nonce.py:61-64`,
  test-vector dict entries at `check_371_nonce.py:70,72`,
  `check_079_dates.py:118,169`, `check_242_retro.py:46`,
  `check_257_puz.py:45`, sha256-labelled
  `experiments/batch-04/agent-036.md:47` and `agent-035.md:23`,
  transaction ids `experiments/batch-27/agent-268.md:40,41,54,55,56,57`,
  and singletons `experiments/batch-02/agent-018.md:46`,
  `batch-09/agent-088.md:95`, `batch-17/agent-169.md:27`,
  `batch-18/agent-176.md:24`, `batch-38/agent-371.md:131,135`.
  40 distinct values total; 9 equal the curve order/prime class of
  constants; none derives the target. Cleared.
- hex32_63_with_af: 17 occurrences, 11 distinct. Hash160 test vectors
  for empty/short inputs at `tools/ci/check_080_hash160.py:96-98` and
  `check_131_mask.py:264-266`; synthetic scalars labelled k_syn at
  `check_190_adv.py:97`, `check_204_giant.py:87`,
  `check_205_interval.py:155`, `check_228_grey.py:188`; integer
  constant `check_172_shanks.py:298`; target-pubkey pieces
  `check_371_nonce.py:65`, `check_376_oracle.py:99,101,103`;
  URL-embedded hashes `experiments/batch-04/agent-035.md:120`,
  `batch-21/agent-207.md:102`. None derives the target. Cleared.
- decimal_30plus: 12 occurrences, all in experiments, lengths 36-78:
  grid-derived digit strings (batch-01 agent-006:146, batch-02
  agent-012:34-35, batch-03 agent-023:179, batch-06 agent-055:97-100,
  agent-056:82,84, batch-07 agent-061:112) and the curve order in
  decimal (batch-05 agent-047:93). None derives the target. Cleared.
- base58_30_45, remaining 5: length-40 derived digit strings at
  `experiments/batch-06/agent-055.md:158,162,164`, and base58
  alphabet constants (length 33 pieces) at
  `tools/ci/check_248_retro.py:41` and `check_245_retro.py:229`.
  Cleared.
- Quoted-token list lines (4+ quoted tokens of length 4-12): 47 lines,
  mostly in tools (word/colour/date/test lists; largest contributors
  check_335_provenance 6, check_274_enc 5, check_276_enc 4,
  check_333_palette 4), plus `data/puzzle.json:1` (canonical public
  data) and 2 experiment lines. Token lengths 4-12 only: these are
  not fragment lists. Single-character quoted lists of 10+ : 0 lines.
- Binary files: 32 (26 png, 4 jpg, 2 mp4). Strict WIF/xprv/PEM/token
  patterns inside binary bytes: 0. PNG text chunks: 57, strict
  patterns inside them: 0. EXIF headers: 0.

## .gitignore: MISSING — the one real gap

`gitignore_files` count is 0: there is no `.gitignore` at the root or
anywhere else in the tree. Nothing currently prevents an accidental
commit of an env file, a key file, a candidate dump, or a local
scratch artefact — in a repo whose whole point is a private key.
This seat did not create one (parallel seats are writing; integrator
should land it once). Recommended minimum:

```gitignore
.env
.env.*
*.pem
*.key
*.p12
*.pfx
*secret*
*private*
*candidate*
__pycache__/
*.pyc
```

Note the scanner gate already hard-fails on env/key files, suspicious
file names, xprv/PEM/token/secret-assignment hits, and any valid WIF
whose scalar is not 1 — but a gate only helps if CI runs it, and
.gitignore is the cheaper first line.

## Limits of this inventory

- Working tree only: `.git` history was not scanned, so a secret
  committed and later deleted would not appear here. If that matters,
  run the scanner over exported snapshots of each commit.
- JPG/MP4 metadata was not deep-parsed (only ASCII pattern scan of
  raw bytes, plus PNG text chunks and EXIF-header check).
- Mnemonic phrases were checked by label and by quoted-list shape,
  not against a BIP39 wordlist; no seed-phrase-shaped list was found.
- Counts drift while parallel seats write; the scanner is the
  reproducible artefact, this report is its snapshot.

## Verdict

Violations 0. Candidates 0, hits 0. The tree contains public puzzle
data, derived digit/hash artefacts, and test vectors only — plus one
defective WIF-shaped test vector at `tools/ci/check_376_oracle.py:167`
for seat 376 to fix, and a missing `.gitignore` for the integrator
to land. No commit made by this seat.
