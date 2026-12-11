# Agent 072 — CI implementation: hash constructions (agent 033 tiers)

Status: NOT SOLVED. Candidates checked locally: 0. Hits: 0.
CI run: pending (script implemented, not run locally per seat rules).

## Task

Implement exactly the 232 hash-construction checks pre-registered by
agent 033 (`experiments/batch-04/agent-033.md`), as a CI script.
No additions, no substitutions, no local execution.

## Deliverable

`tools/ci/check_072_hashes.py` — pure stdlib, imports
`tools/verify.py` in-process (no candidate scalar ever passes through
argv), reads `data/grid.txt` relative to the repo root derived from
the script's own path.

## Implementation mapping (agent 033 → code)

| Tier | Construction | Count |
|---|---|---:|
| A core | 43 inputs (9 token + 10 grid G1–G10 + 24 token/grid combinations) × {SHA256, double-SHA256 raw} × {BE, LE} | 172 |
| A extended | {SHA512[:32], SHA3-256, BLAKE2s-256, HASH160 left-padded 12 zero bytes} × {`9vw04`, `9vwo4`, G1, G3, G5}, BE | 20 |
| A extended | hex-rehash SHA256(hex(SHA256(x))), lower + upper, x ∈ {`9vw04`, `9vwo4`, G3}, BE | 6 |
| A extended | trailing-newline token `9vw04\n`, `9vwo4\n` × {H1, H2}, BE | 4 |
| B circular | 15 address/pubkey/witness inputs × {H1, H2}, BE only | 30 |
| **Total registered** | | **232** |

Details held exactly as pre-registered:

- Token inputs: `9vw04`, `9vwo4`, both uppercase forms, both
  reversals, both doubled forms, and the 36-char mask string
  (length asserted in code).
- Grid serialisations G1–G10 built from `data/grid.txt` reading
  order (21 rows × 50 asserted; G3 = 1,050 chars, letters/digits
  525/525 asserted): newline-joined ± trailing newline,
  concatenated, letters only, digits only, whole reversal,
  per-row reversal, column-major, lowercase, per-pair
  digit-letter swap.
- Combinations: token ∈ {`9vw04`, `9vwo4`} × grid ∈ {G1, G3, G5}
  × both orders × separator ∈ {none, `\n`} = 24.
- Tier B inputs in agent 033's order: address as printed,
  address uppercased, witness-program raw bytes, witness hex
  lowercase, pubkey hex lower/upper, pubkey raw 33 bytes,
  x-only raw 32 bytes, x-only hex lowercase, reversed pubkey raw,
  reversed address, and the four token‖address / token‖pubkey-hex
  concatenations. Address and pubkey are taken from
  `verify.TARGET_ADDR` / `verify.TARGET_PUB`, not re-typed.
- Witness program is bech32-decoded inside the script (BIP173:
  polymod checksum verified, witness v0 and 20-byte length
  asserted, 5→8 bit conversion with strict padding).
- HASH160 uses `hashlib` RIPEMD-160 when available, with a
  pure-Python RIPEMD-160 fallback (standard constants/tables)
  because OpenSSL 3 builds may not expose it. Either path yields
  the same 20 bytes; the fallback exists only so CI cannot fail
  on a missing legacy provider.
- Identical scalars are deduplicated before checking, per
  agent 033. Out-of-range scalars (0 or ≥ curve order `n`) are
  rejected, not reduced mod `n`.
- A hit is `verify.pubkey_compressed(k) == verify.TARGET_PUB`.

## Output discipline

The script prints **only counts and hits** — eight lines:
per-tier registered counts, total registered, distinct,
out-of-range, checked, hits. It never prints a candidate scalar,
digest, WIF, or input-derived value, and assertion messages carry
no values. On a hit (`hits: 1` or more) the coordinator must stop
and report to the owner in chat only (README law 4); the script
itself reveals nothing about which candidate hit.

## Verification

Not run locally (seat instruction + README law 1: CI is the only
judge). Syntax and counts were checked by construction: tier
counts are asserted in code (172 / 30 / 30, total 232), as are
grid shape, mask length, digest lengths, pubkey length, and
witness-program length, so a miscount fails the CI job loudly
instead of silently checking the wrong set.

Expected CI output shape (distinct/checked ≤ 232 after dedup):

```
tier_a_core_registered: 172
tier_a_extended_registered: 30
tier_b_registered: 30
registered: 232
distinct: <n>
out_of_range: <n>
checked: <n>
hits: 0
```

## Candidates checked

0 locally. 232 registered for CI; checked count is whatever CI
reports after deduplication.

## Hits

0 (so far; CI pending).

## Verdict

Implementation complete and faithful to the pre-registration;
no verdict on the hash family until CI runs. Expected result is
232 registered / 0 hits, which would close the
token/grid/address/pubkey hashing family exactly as agent 033
framed it. Tier B remains dead by construction (fixed-point
condition) and is included only to close it by exact test.

## Next

1. Coordinator wires `python tools/ci/check_072_hashes.py` into
   CI (this seat made no workflow edit) and reports the
   counts/hits lines verbatim.
2. If hits = 0, record the hash-of-published-material family as
   dead; weight grid-extraction / bounded-interval constructions.
3. If hits ≥ 1, stop, do not commit or print anything further,
   and report to the owner in chat only.
