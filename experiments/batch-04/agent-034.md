# Agent 034 — Reduction functions R1–R3 mapping to the WIF charset

**Candidates checked: 0. Hits: 0. NOT SOLVED.**

## Hypothesis

The rainbow hints (2024-12-22 "I don't really like rainbows", repeated;
2026-12-08 "Rainbow table my friend" + `assets/chains.jpg`, a textbook
H/R1–R3 chain diagram) mean a literal rainbow table whose plaintext space
is WIF-shaped strings — possibly WIFs containing the token twice
(`9vw04`, repaired to Base58-valid `9vwo4` per Batch 02) — and the solver
is meant to look the prize key up in such a table. This seat sizes that
space and asks whether the author could have built the table.

## Method

Read README.md, PUZZLE.md, HINTS.md, viewed `assets/chains.jpg`, and read
the Batch 01–03 READMEs. No candidates generated or checked; arithmetic
only (log2(58) = 5.85798). Batch 02 figures reused: substring-twice
anywhere P = 2.2e-15 (48.7 bits), each-char-exactly-twice P = 9.4e-5
(13.4 bits), token alone leaves ≥197 bits.

What `chains.jpg` actually shows: the standard textbook illustration.
Plaintexts are dictionary words (`wikipedia`, `s secret`, `jimbo`,
`rootroot`, `bernie`, `zurich`, `myname`, `culture`, `crypto`, `linux23`),
hashes are short hex-looking strings, R1/R2/R3 are three column-specific
reduction functions, dashed verticals mark the stored start/endpoints.
No parameters (hash function, charset, length, chain count) are given
anywhere in the hints.

## Evidence

### 1. How a reduction function maps hash → plaintext

A rainbow chain alternates `p --H--> h --R_i--> p'`, where each column i
uses a *different* reduction R_i so chains that collide in different
columns do not merge. R_i must be deterministic and near-uniform over the
plaintext space P. Standard constructions, specialised to Base58/WIF:

- **Template fill:** interpret (a tweak of) the hash as a big integer,
  take it mod 58^L, encode as L Base58 chars, zero-padded with `1`s.
  Column tweak: add i, XOR i, use a different hash slice, or hash
  `h || i`. (Per-char `byte mod 58` is biased: 256 = 4·58 + 24, so the
  first 24 chars get probability 5/256 vs 4/256 — a 25% bias; big-integer
  mod avoids most of it.)
- **Scalar-then-encode (the only way every plaintext is a valid WIF):**
  `R_i(h) = WIF_encode((int(h) + tweak_i) mod n)`. Charset, prefix
  (K/L for compressed) and checksum are then automatically correct.
- **Pattern-template fill:** fill the free positions of a template such
  as `******9vwo4********************9vwo4…` from the hash's Base58
  expansion. Well-defined as a map into pattern strings, but see §3:
  almost none of the outputs are valid WIFs.

### 2. There is no hash to look up

A rainbow table inverts a known hash value. Here no hash of the private
key or of any passphrase is published. The known targets are the
compressed pubkey `039d7ce8…3475b` and the P2WPKH address (i.e.
HASH160 of the pubkey). So the only definable chain function is
`f(key) = pubkey/address bytes`, with R mapping those bytes back to a
next candidate key. That is a generic time–memory tradeoff (TMTO)
against ECDLP/preimage over the whole candidate space — not a password
rainbow table — and it inherits the full space size below. If instead
H = SHA256(passphrase) (brainwallet), the table would need the scalar's
hash as lookup target, which is exactly what is unknown (Batch 03 made
the same point).

### 3. Space sizes (exact)

| Plaintext space | Size | Bits |
|---|---|---|
| All 52-char Base58 strings | 58^52 = 4.99e91 | 304.6 |
| Valid compressed WIFs (scalars) | 2^256 | 256 |
| Density of valid WIF among 58^52 | 1 in 2^48.6 = 4.31e14 | — |
| 52-char, `9vwo4` twice at **fixed** positions (42 free) | 58^42 = 1.16e74 strings | 246.0 |
| …of which valid WIFs (expected) | 2^(246.0−48.6) | **197.4** |
| 52-char, `9vwo4` twice **anywhere** (946 non-overlapping placements) | ≈946·58^42 strings | 255.9 |
| …valid WIFs satisfying it (Batch 02 P) | 2^256 · 2.2e-15 | **207.3** |
| Valid WIFs with each token char exactly twice | 2^256 · 9.4e-5 | 242.6 |
| 36-char mask literal, 26 free Base58 chars | 58^26 = 7.07e45 | 152.3 |
| 36-char mask, 26 free chars over 36-char charset | 36^26 | 134.4 |

Consequences:

- A template-fill reduction into pattern strings produces a *valid* WIF
  only 1 time in 4.31e14 (prefix + 0x01 suffix + 32-bit checksum). A
  chain over pattern strings with H = SHA256(string) therefore walks
  through invalid keys and has no target hash (§2) — doubly dead.
- A scalar-then-encode reduction produces valid WIFs but destroys the
  token pattern; requiring the pattern at every chain step by rejection
  sampling costs an expected 1/(2.2e-15) = 4.5e14 trials **per
  reduction step** (substring-twice) — even a 3-step chain as drawn in
  `chains.jpg` is impossible that way. Each-char-twice rejection is
  cheap (expected 10,638 trials/step) but leaves a 242.6-bit space.
- One construction nuance: a *deliberately built* valid WIF containing
  `9vwo4` twice away from the last ~7 chars is cheap for the author,
  without 4.5e14 grinding. The WIF integer is `payload·2^32 + checksum`;
  the checksum perturbs only the low ~5.5 Base58 digits, so choosing the
  payload from a template value with the tokens in the upper/middle
  digits (e.g. at the mask's starts 6 and 31, ending at char 36 of 52)
  and a buffer digit to absorb carry preserves the pattern after the
  real checksum is attached. (In-principle arithmetic; no candidate was
  constructed or checked here.) So the pattern, if real, was probably
  *constructed*, not ground — but that does not shrink the solver's
  space: ~2^197 valid keys still match fixed-position pattern, ~2^207
  match anywhere-pattern. A cheap reduction into that space exists
  (hash → free template digits → payload → re-encode), it just doesn't
  help cover it.

### 4. Chain length / table size needed

For m chains of length t over a space of size N, idealised coverage is
≈ 1 − exp(−m·t/N) before merge losses: m·t = N gives only ~63%,
m·t = 3N gives ~95%. Precomputation is therefore ≥ ~3N evaluations of
f regardless of t; storage is m endpoints (≈16 bytes/entry truncated);
lookup costs O(t²/2) f-evaluations (try every column, walk to the end)
plus false-alarm replays, so practical t ≲ 10^4. With t = 10^4 and
m·t = 3N:

| N | m (chains) | Storage @16 B | Precompute (3N f-evals) |
|---|---|---|---|
| 2^40 | 3.3e8 | 5.3 GB | 3.3e12 |
| 2^48 | 8.4e10 | 1.35 TB | 8.4e14 |
| 2^64 | 5.5e15 | 88 PB | 5.5e19 |
| 2^152 (36-char mask) | 1.7e42 | 2.7e43 B | 2.1e46 |
| 2^197 (fixed-position pattern) | 6.0e55 | 9.6e56 B | 6.0e59 |
| 2^256 (all keys) | 3.5e73 | 5.6e74 B | 3.5e77 |

Rate context (assumptions stated, not measured): at 1e10 simple
hashes/sec (multi-GPU), precomputing even the 2^48 row takes ~23 hours;
at 1e8 EC multiplications/sec (optimised GPU, the relevant rate if
f = key → pubkey/address), 2^40 takes ~9 hours and 2^48 takes ~98 days.
Balanced TMTO (t = m = √N, BSGS-like) for N = 2^197 still needs
2^98.5 stored endpoints. If `chains.jpg`'s three reductions were literal
(t = 3), storage is ~N endpoints — no meaningful tradeoff at all.

### 5. Could the author have built such a table?

- **Covering table over WIF/pattern space: no.** N ≥ 2^197 needs
  ≥2^197 precomputation and astronomically more storage than exists;
  and the solver has no target hash to look up anyway (§2). The author
  also never published H, R_i, charset, length, or endpoints — a table
  nobody can query is not a puzzle mechanism.
- **Small-space table: only if the effective space is ≤ ~2^40–2^48**
  (feasible precompute/storage above). Nothing in the token/mask gives
  that; the grid or post would have to shrink the space by ~150 bits
  first, at which point BSGS/direct search (also hinted) dominates a
  rainbow table anyway.
- **Single chain / derivation: plausible but not a rainbow lookup.**
  The author could have run one short chain from a memorable start
  (the diagram's plaintexts are dictionary words; a 1e5–1e6-word start
  space is only 16.6–19.9 bits) through H/R steps to a scalar, then
  constructed/encoded the WIF. That is a brainwallet-style deterministic
  derivation: reproducible only if the solver guesses the exact start
  *and* the exact H/R definitions, neither of which is specified. It
  also fits "no software, just your Brian" no better than plain
  SHA256(passphrase).

## Verdict

**Dead as stated, one live residue.** A literal rainbow table over
WIF-shaped or token-pattern plaintexts is impossible on two independent
grounds: no published hash target, and a ≥2^197 space needing ≥2^197
precomputation. Reduction functions into the WIF charset are definable
(scalar-then-encode, or template-interval construction preserving
`9vwo4` twice), but they do not shrink the space. The only survivable
reading is that "rainbow" hints at (a) a small-start deterministic
derivation (dictionary word → iterated H/R → key), i.e. brainwallet
material, or (b) a loose metaphor for precomputation/lookup, overlapping
the BSGS hint. Author-built covering table: ruled out.

## Next

- Do not build any table until some other seat shrinks the effective
  space below ~2^48 with evidence; above that, table talk is arithmetic
  fiction.
- If the derivation reading is pursued, pre-register exact H/R variants
  (e.g. R_i(h) = WIF_encode((int(SHA256(h||i))) mod n), chain lengths
  1–4) and a bounded start-word list from post/grid vocabulary before
  checking anything — unspecified variants are unfalsifiable.
- A single author answer would collapse this seat: hash function,
  charset/length, and whether a table/endpoint set exists at all.
