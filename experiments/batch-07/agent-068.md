# Agent 068 — Compressed vs uncompressed WIF under the map lengths

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
No candidate keys constructed, no oracle check run, no builds/tests.

## Hypothesis

The puzzle's target may be an **uncompressed** WIF (51 chars, prefix
`5`) even though the funded address is P2WPKH
(`bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`) with an exposed
compressed pubkey (`039d7ce8…3475b`). The author said only "WIF"
(2025-01-05; 2025-01-13 "Yes it is a WIF… 100% possible") — never
compressed/uncompressed, never a length, never a prefix. If so, every
length decomposition used to judge the grey map is off by one:
20 picks need +31 (not +32), 40 picks need +11 (not +12), and the
36-char mask is 15 (not 16) short. This seat assesses whether
cryptography, the author's words, or the length arithmetic can rule
either form in or out.

## Method

Read `PUZZLE.md`, `HINTS.md`, `data/puzzle.json`,
`experiments/batch-06/README.md`, and
`sources/gemfinderofx-2026-12-11.md` (grey map hint). Grepped the
repo text for any author statement of compressed/uncompressed,
length, or prefix. Then pure analysis: WIF encoding structure,
what a P2WPKH address does and does not prove about the WIF flag,
and the length table for {20, 40, 36} against {51, 52}.

## Evidence

### 1. Same scalar, two valid WIFs — the address does not decide

WIF is Base58Check over a payload:

| Form | Payload | Total bytes | Encoded length | Prefix |
|---|---|---|---|---|
| Uncompressed | `0x80` ‖ 32-byte scalar | 37 (incl. 4-byte checksum) | 51 chars | `5` |
| Compressed | `0x80` ‖ 32-byte scalar ‖ `0x01` | 38 | 52 chars | `K` or `L` |

The trailing `0x01` is only a flag telling a wallet which pubkey
form to derive by default. The scalar is identical either way, and
both encodings are valid, checksummed WIFs for the same key.

A P2WPKH address commits to `hash160` of the **compressed** pubkey
only, and SegWit v0 requires the 33-byte compressed pubkey in the
witness. So the address + exposed pubkey prove: *spending* these
UTXOs uses the compressed pubkey form. They prove nothing about
which WIF encoding the author holds or encoded in the puzzle.
Anyone recovering the scalar from a 51-char `5…` WIF can re-encode
it as the 52-char `K/L…` form (or use the scalar directly) and
spend from the `bc1q…` address. The only friction is wallet UX:
importing an uncompressed WIF into a typical wallet derives the
uncompressed pubkey and shows a legacy P2PKH address with zero
balance — a solver who stops there would think they failed. That
is a plausible "not taking things at face value" trap, but it is
speculation; no hint says so.

Conversely, the oracle is flag-blind: candidate verification
(scalar → compressed pubkey `039d7ce8…3475b`) is identical for both
forms. BSGS/rainbow work against the exposed pubkey is likewise
unaffected — the extra character is a deterministic flag+checksum
effect, not extra entropy; both forms encode the same 256-bit
scalar space.

### 2. The author never specified — and the repo quietly assumed 52

Grepping `PUZZLE.md`, `HINTS.md`, `sources/*.md`, and
`data/puzzle.json` finds no author statement of compressed vs
uncompressed, length, or prefix. `data/puzzle.json` records only
`"target_format":"WIF"`. Yet `sources/gemfinderofx-2026-12-11.md`
frames the open question as "20 grey digits vs **52-char** WIF" —
an assumption imported from the P2WPKH address, not from the
author. Batch-06's length judgements inherit it. That assumption
is exactly what this seat removes.

Prior plausibility still favours compressed: the address was funded
2021-01-05 and spent from in 2021 and 2024 (`PUZZLE.md`), i.e. a
real, modern wallet, whose exported WIF would almost certainly be
the compressed `K/L…` form; uncompressed `5…` WIFs belong to the
pre-2013 legacy era. But the puzzle was constructed in 2024 around
an existing key, and the author's other statements are deliberately
non-literal (`9vw04` "appears as is in the WIF" despite Base58
excluding `0`). A deliberately chosen uncompressed encoding cannot
be excluded on priors alone — it can only be excluded by a
candidate that decodes, or by the author saying so.

### 3. Length arithmetic cannot discriminate — it only shifts by one

| Construction | To 51 (`5…`) | To 52 (`K/L…`) |
|---|---|---|
| 20 grey picks (one face) | +31 | +32 |
| 40 picks (mirror-doubled / pair picks) | +11 | +12 |
| 36-char mask `******9vw04********************9vw04` | +15 | +16 |
| 40 picks + two tokens `9vw04` = 50 | +1 | +2 |
| 20 picks + two tokens = 30 | +21 | +22 |

Every decomposition that "fits" one target fits the other with the
remainder changed by exactly 1, and none of the remainders
(31/32, 11/12, 15/16, 1/2, 21/22) has an independently identified
source in the puzzle. Two near-misses deserve explicit deflation:

- **40 + 11 = 51 vs 40 + 12 = 52**: neither 11 nor 12 is sourced
  (batch-06 agent-056 already flagged +11/+12 as unsourced). The
  uncompressed target does not rescue mirror doubling; it just
  renames the missing piece.
- **40 + two tokens + 1 = 51**: the "+1 = the `5` prefix" reading
  is cute but void — the token contains `0`, which Base58 excludes,
  so those 10 token characters cannot literally be in any WIF,
  compressed or not. Counting them toward either length is
  counting characters that cannot be there.

The one place length *could* discriminate: if some other seat
independently identifies an exact remainder block (e.g. exactly 11
named characters from a colour class), then 40+11=51 would select
uncompressed and 40+12=52 compressed. Until then, both targets
must be carried in parallel, and any scoring gate (cf. agent-060)
must accept **both** shapes — 51 chars starting `5`, or 52 chars
starting `K`/`L` — rather than hard-rejecting 51-char output.
Note both prefixes are grid-representable (`5` is a digit, `K`/`L`
are letters), so the grid's alphabet does not discriminate either.

### 4. What would decide it

- A constructed candidate string: Base58Check decoding is decisive
  (37-byte payload, no flag → uncompressed; 38-byte payload ending
  `0x01` → compressed), and the scalar→pubkey oracle then confirms
  or kills it regardless of form.
- An author statement of length/prefix (none exists in the repo).
- An independently sourced exact remainder (11 vs 12, 31 vs 32,
  15 vs 16) from a future seat.

## Candidates checked

0. No candidate WIF/keys were constructed or tested in this seat,
and no oracle check was run.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Yes — the WIF could be uncompressed for this compressed-pubkey
P2WPKH address: both WIFs encode the same scalar, the flag only
steers wallet defaults, and the author said "WIF" without ever
specifying which. The repo's working assumption of a 52-char
target is unsupported by any author statement. That said,
compressed remains the better prior (2021-funded modern wallet),
and the length arithmetic gives uncompressed no advantage:
20+31, 40+11, and 36+15 are exactly as unsourced as their
+32/+12/+16 compressed counterparts. The correct posture is not to
switch targets but to **carry both**: accept 51-char `5…` and
52-char `K/L…` shapes in every gate, strip the flag before the
oracle check, and never reject a candidate merely because a wallet
import of its uncompressed form shows a different (legacy) address.

## Next step

Coordinator: amend the shared target spec wherever "52-char WIF"
is assumed (starting with the grey-map framing) to "51-char `5…`
or 52-char `K/L…`", and ensure agent-060's scoring gates and any
future oracle harness decode both payload lengths and compare the
scalar against the compressed pubkey. Revisit only if a seat
produces an exact sourced remainder (11 vs 12 etc.) or the author
states a length/prefix.
