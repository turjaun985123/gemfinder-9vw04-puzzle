# Agent 033 — Hash candidates: address / pubkey / token

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.

## Hypothesis

The private key scalar `k` is the output of a hash whose input is
material published in the post — the token `9vw04` (or its Base58
repair `9vwo4`), the 21x50 grid, a combination of the two, or
(closing the loophole) the prize address / exposed pubkey itself.
This is the brainwallet family (Batch 03, agent-025) restricted to
this seat's inputs; post-text passphrases belong to seat 032 and
rainbow-chain reduction functions to seat 034.

The seat's job is to pre-register a bounded, exact candidate list
for a later CI run. Nothing was hashed or checked locally.

## Method

Read `README.md`, `PUZZLE.md`, `HINTS.md`, `data/puzzle.json`,
`data/grid.txt`, and the Batch 01–03 coordinator READMEs. Each
conceivable construction was scored on two independent axes:

1. **Cryptographically sensible** — is it a construction that could
   have produced this key at all, with a well-defined 32-byte
   scalar output?
2. **Author-plausible** — would this author, given the hint
   vocabulary (brainwallet-adjacent "Brian" / rainbow table /
   "Grind", Bitcoin-native double-SHA256, mirror, deliberate
   misspelling), plausibly have used exactly this byte string and
   this hash?

Constructions failing both axes, or requiring an arbitrary
parameter choice with no hint support (iteration counts, salts,
KDF parameters, exotic encodings), are excluded by name below so
the list stays bounded and cannot grow post hoc.

## Evidence

### 1. The circularity split (the main finding)

Inputs divide sharply by whether they existed **before** the key:

- **Token and grid** are author-chosen material. The author could
  have generated either first, hashed it to get `k`, and derived
  the address `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v` from
  that. These are constructible brainwallet-style generations,
  consistent with the address being funded 2021-01-05 and the
  puzzle posted 2024-12-21 revealing the preimage material.
- **Address and pubkey**
  (`039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b`)
  are **outputs** of `k`. A construction `k = H(address)`,
  `k = H(pubkey)`, or any input containing either (e.g.
  `k = H(token || address)`) is a fixed-point / preimage condition:
  the author would have had to search ~2^256 keys, tokens, or grids
  to satisfy it. That is not a generation method anyone can have
  used, however natural "hash the address" sounds to a solver.
  These candidates are therefore **dead by construction**, not
  merely unlikely. They are still listed (Tier B, 30 checks)
  because they are cheap and closing them by exact test ends
  recurring speculation — but a hit there would imply something
  is wrong with our understanding, not a normal solve path.

### 2. Which hashes are author-plausible

- **Single SHA256 of the ASCII/UTF-8 input** is the canonical
  brainwallet construction (bitaddress-style). Most plausible.
- **Double SHA256** (SHA256 of the raw digest, Bitcoin's
  `hash256`) is the Bitcoin-native variant an author steeped in
  WIF/Base58Check checksums might use. Plausible.
- **SHA512 truncated, SHA3-256, BLAKE2s-256**: well-defined
  32-byte outputs (cryptographically sensible) but no hint points
  at them; the author's vocabulary is Bitcoin/SHA256. Extended
  tier only, on the few most plausible inputs.
- **HASH160** (RIPEMD160∘SHA256) yields 20 bytes, not a scalar.
  Left-padding it to 32 bytes is a truncation an author would
  have had to invent; it also caps entropy at 160 bits. Weak;
  extended tier only. Note HASH160(pubkey) *is* the P2WPKH witness
  program, so as an input it is already Tier B item B3/B4.
- **Hex-digest rehash** — SHA256 of the ASCII hex of SHA256(x) —
  is what happens if the author pasted a hex digest into a
  brainwallet tool a second time. Distinct from double-SHA256
  (raw digest bytes). Slightly plausible; small extended set.
- **Little-endian scalar interpretation** (reversed digest bytes)
  is how Bitcoin displays txids, and the mirror hint
  (2025-01-04) gives it a fig leaf, but a hex digest pasted as a
  private key is big-endian. Included in the core tier for
  token/grid inputs, labelled separately in reporting; excluded
  for Tier B (already dead) and the extended hashes.
- **Excluded as neither sensible nor plausible**: MD5/SHA1
  (16/20-byte outputs needing invented padding/doubling), HMAC
  (key/message assignment arbitrary), PBKDF2/scrypt/bcrypt
  (unbounded salt/parameter space, no hint), iterated SHA256 to
  an arbitrary count (chain length is seat 034's question, not a
  free parameter here), Base64/ASCII-hex re-encodings of inputs
  (no hint; combinatorics unbounded). A scalar ≥ curve order `n`
  needs no mod-`n` variant: the probability is ~10^-39, so CI
  simply rejects out-of-range scalars.

### 3. Which inputs are author-plausible

- **Token**: `9vw04` as printed, and `9vwo4` — Batch 02's top
  repair (0→o is the only one-glyph Base58-valid fix; deliberate
  misspelling, BINGO reply, grey O grid pairs). Uppercase forms
  (grid has no lowercase), reversals (mirror hint), the token
  doubled (mask example shows it twice), and the 36-char mask
  string itself. A token-only brainwallet makes the elaborate
  structured grid (Batch 01: fixed letter cycle, digit-layer
  anomalies) a pure decoy, makes BSGS ("very important",
  2025-01-13) meaningless (a hash scalar has no interval —
  Batch 03), and makes the each-char-twice WIF property a
  coincidence. Prior: low, but the test is exact and decisive.
- **Grid serialisations**: the grid is the only long sequence in
  the post and the skip-cipher hint (2026-03-01) names "the
  sequence", but hashing the whole grid contradicts "just your
  Brian" / no software (2025-01-09) — nobody hashes 1,050 chars
  by brain, and the solver would have to guess the exact
  serialisation. Plausible serialisations are still enumerable:
  rows newline-joined (with/without trailing newline, i.e. the
  file as-is), rows concatenated, letters only (the fixed cycle
  — near-zero information, included for completeness), digits
  only (Batch 01's payload candidate), whole-string reversal and
  per-row reversal (mirror), column-major reading, lowercase
  (token is lowercase; grid is not), and digit-letter pair swap.
- **Token+grid combinations**: both orders, with no separator or
  a newline, for the two token spellings × three grid forms
  (newline-joined, concatenated, digits-only). Space/colon/other
  separators excluded as arbitrary.
- **Hex vs raw bytes** matters only where the input is itself
  hex: the pubkey (hex ASCII lower/upper vs 33 raw bytes vs
  32-byte x-only, each form) and the witness program (raw 20
  bytes vs hex ASCII). For token/grid the input is text; its
  ASCII bytes are the only sensible form. The address is text
  (as printed, uppercased, reversed) plus token combinations.

### 4. What a result would mean

Every candidate is an exact test against the published pubkey:
false-positive probability per candidate is ~2^-256, so no
multiple-comparisons correction is needed and a hit is a solve
(subject to README law 4: never commit/print the key). Conversely
232 misses kill this entire family — token/grid/address/pubkey
hashing in all listed forms — and push weight onto grid-extraction
/ interval constructions where BSGS and the skip cipher have a
mechanism (Batches 01/03 synthesis).

## Candidate list (pre-registered for CI; 232 checks)

Notation: `H1 = SHA256`, `H2 = SHA256∘SHA256` (raw digest),
scalar = digest interpreted big-endian (BE) or little-endian (LE)
as stated. CI deduplicates identical scalars before checking and
reports the distinct count.

### Tier A — constructible (token / grid), core: 172 checks

Inputs (43):

- Token (9): `9vw04`, `9vwo4`, `9VW04`, `9VWO4`, `40wv9`
  (reverse), `4owv9` (reverse of repair), `9vw049vw04`,
  `9vwo49vwo4`, mask `******9vw04********************9vw04`.
- Grid (10), from `data/grid.txt` reading order:
  G1 rows joined by `\n`, no trailing newline;
  G2 = G1 + trailing `\n`;
  G3 rows concatenated (1,050 chars);
  G4 letters only (525); G5 digits only (525);
  G6 reverse(G3); G7 each row reversed, rows joined by `\n`;
  G8 column-major concatenation (column 0 top-to-bottom, then
  column 1, …); G9 lowercase(G3);
  G10 per-pair digit-letter swap, concatenated.
- Combinations (24): token ∈ {`9vw04`, `9vwo4`} × grid ∈
  {G1, G3, G5} × order ∈ {token‖grid, grid‖token} × separator
  ∈ {none, `\n`}.

Hashes/endian: {H1, H2} × {BE, LE} → 43 × 4 = **172**.

### Tier A — extended hashes/encodings: 30 checks

- {SHA512 first 32 bytes, SHA3-256, BLAKE2s-256,
  HASH160 left-padded with 12 zero bytes} × inputs
  {`9vw04`, `9vwo4`, G1, G3, G5} × BE only = **20**.
- Hex-rehash: SHA256 of lowercase-hex, and of uppercase-hex, of
  SHA256(x), for x ∈ {`9vw04`, `9vwo4`, G3}, BE = **6**.
- Trailing-newline token: `9vw04\n`, `9vwo4\n` × {H1, H2} × BE
  = **4** (echo/file artefact; trailing space excluded as
  arbitrary).

### Tier B — circular (address / pubkey), dead by construction: 30 checks

Inputs (15): address ASCII as printed; address uppercased;
witness-program raw bytes (20, bech32-decoded in CI);
witness-program hex ASCII lowercase; pubkey hex ASCII lowercase;
pubkey hex ASCII uppercase; pubkey raw bytes (33); x-only raw
bytes (32); x-only hex ASCII lowercase; reverse(pubkey raw);
reverse(address ASCII); `9vw04`‖address; address‖`9vw04`;
`9vw04`‖pubkey-hex-lowercase; pubkey-hex-lowercase‖`9vw04`.
Hashes/endian: {H1, H2} × BE only → 15 × 2 = **30**.

### Total

172 + 30 + 30 = **232 candidate scalar checks**, one CI job.
Implementation constraints for the CI seat: import
`tools/verify.py` in-process (never pass a candidate scalar via
argv, where it could land in logs); log only candidate IDs
(tier/input/hash/endian) and hit booleans, never digests or WIFs;
on a hit, stop and report to the owner in chat only (README
law 4). No additions to this list in the same run — new ideas
get a new pre-registered list.

Direct (unhashed) scalar interpretations — x-coordinate as `k`,
witness program padded as `k`, token bytes padded as `k` — are
out of this seat's scope; the first two are circular like Tier B,
the third belongs with ASCII-bytes-in-scalar readings carried
forward from Batch 02.

## Candidates checked

0. Nothing was hashed or checked locally, per seat instructions
and README law 1 (CI is the only judge).

## Hits

0.

## Verdict

Promising as a cheap, decisive elimination; unpromising as a
solve path. Token/grid hashing is cryptographically sensible and
mildly author-plausible (brainwallet vocabulary), but it leaves
the structured grid, BSGS, and the skip cipher unexplained.
Address/pubkey hashing is cryptographically incoherent as a
generation method — a fixed-point condition nobody could have
constructed — and is listed only to close it by exact test. The
232-candidate list above is bounded, fully specified, and ready
for one CI run with no implementer choices left open.

## Next

1. A later batch seat implements Tier A + Tier B exactly as
   pre-registered, in CI, reporting distinct candidates checked
   and hits (expected 232 / 0), with candidate-ID-only logging.
2. If all miss (expected), record the hash-of-published-material
   family as dead and weight grid-extraction / bounded-interval
   constructions, where BSGS, the skip cipher, and the digit
   layer each have a mechanism.
3. Seat 032 (post-text passphrases) and seat 034 (reduction
   functions) should adopt the same discipline: pre-registered
   bounded lists, circular inputs flagged, no local checking.
