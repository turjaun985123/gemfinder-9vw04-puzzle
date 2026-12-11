# Agent 048 — "Overlook the obvious": trivial-scalar candidate list

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Desk work only;
nothing was checked locally (per seat orders). This file
pre-registers a bounded list for a later CI seat.

## Hypothesis

Two readings of the author's "overlook" hints:

- **H1 (literal):** the scalar itself is something trivial or
  famous — 1, a repeated digit, the prize amount in sats, a date,
  a number built from `9vw04`, digits of pi/e — and solvers
  "overlook the obvious" by assuming a random 256-bit key.
- **H2 (pointer):** "the obvious" is a small overlooked *clue* in
  the post (the `0`/lowercase in `9vw04`, the exposed pubkey, a
  spelling), and the scalar is derived by whatever that clue
  unlocks. The Shanks meme caption is then about method
  (baby-step giant-step), not about a trivial key.

H1 is cheap to close formally and is what the list below is for.
H2 is assessed in §"Obvious non-key readings".

## Method

Read `PUZZLE.md`, `HINTS.md`, batch-01..04 READMEs (plus
`data/puzzle.json` for exact sat amounts / status ID, and one
batch-04 agent file for format). No candidate was computed,
hashed, or compared against the target pubkey
`039d7ce8…3475b` / address
`bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v` here. Counts below
are rule-size bounds only, not check results.

## Evidence

- 2025-01-06: Daniel Shanks meme, "THE FACE YOU MAKE WHEN PPL
  OVERLOOK THE OBVIOUS"; 2025-01-13: BSGS is "very important
  here". The meme is attached to Shanks/BSGS specifically, which
  favours H2/method over H1/trivial-key.
- 2025-01-05: "the small thing everybody has overlooked so far";
  2025-01-01: "you just aren't looking hard enough", "All the
  clues are in the post". A *small thing in the post* reads more
  like a clue than like a small scalar.
- 2025-01-09: no software needed, "just your Brian and everything
  in the post" [sic] — against H1-as-computation, but also
  against BSGS/rainbow-table grinding (PUZZLE.md contradiction 3,
  unresolved). A memorised trivial number would fit "just your
  brain"; so would a passphrase (batch-03/04 brainwallet seats).
- **Survival argument (batch-04, strongest against H1):** the
  address was funded 2021-01-05 (0.02547616 BTC), spent
  2021-10-20 and 2024-11-28, and still holds 0.0202076 BTC
  (1,928,356 + 92,404 sats) unmoved. A scalar like 1, a repeated
  digit, a date, or a common brainwallet would have been swept
  years before the 2024-12-21 post; P2WPKH shares HASH160 with
  legacy forms, so address type is no protection. Ordinary wallet
  use since 2021 also suggests an ordinarily generated key later
  turned into a puzzle, not a key generated *from* the puzzle.
- Batch-02: token-as-number already dead (base36 `9vw04` =
  16604356, no clean relations); token alone leaves ≥197 bits.
  Batch-04: no reduced key range published; privatekeys.pw
  endorsement is orientation, not a range. If the scalar were in
  a small/obvious set, BSGS/directory enumeration seats would be
  the natural finder — this list is the explicit, auditable
  version of that check.
- Advertised prize (0.02 BTC ≈ $2,000) ≠ actual balance
  (0.0202076 BTC): both amounts, and both UTXOs, go on the list;
  the discrepancy itself is a candidate "small overlooked thing".

## Pre-registered candidate list (for CI; not checked here)

Rules are frozen as written. CI generates, deduplicates,
rejects `k = 0` and `k ≥ n` (secp256k1 order; record rejections,
e.g. `0x00…00`, `0xff…ff`, `p`, `n` itself), logs the exact
deduplicated count and a hash of the canonical candidate-
definition list *before* checking, then compares each candidate
against the exact compressed-pubkey oracle. Cap: if the
deduplicated count exceeds 5,000, stop and re-register — do not
trim ad hoc. On a hit: bare `HIT` marker, stop, never log or
commit the hitting scalar/WIF (repo law). Expected size from the
bounds below: roughly 2,000–2,500 before deduplication.

### Tier 1 — author/post-specific (highest priority)

| Rule | Candidates (definition) | Bound |
|---|---|---|
| T1.1 Prize/balance amounts | Values {2000000 (0.02 BTC in sats), 2020760 (balance), 1928356, 92404 (UTXOs), 2547616 (2021 funding), 2000 ($), 200000 (cents), 20 (mBTC), 20000 (bits), 100000000 (sats/BTC), 21000000, 210000, 50} × multipliers {1, 10, 100, 1000} | 52 |
| T1.2 Dates | Dates {2021-01-05, 2021-10-20, 2024-11-28, 2024-12-21, 2024-12-22, 2025-01-01, 2025-01-02, 2025-01-04, 2025-01-05, 2025-01-06, 2025-01-09, 2025-01-13, 2026-02-13, 2026-03-01, 2026-11-16, 2026-11-21, 2026-11-24, 2026-11-27, 2026-12-08, 2026-12-09} in formats {YYYYMMDD, DDMMYYYY, MMDDYYYY, YYMMDD, YYYYMMDD repeated twice, reverse(YYYYMMDD)} as integers | 120 |
| T1.3 Post moment | {YYYYMMDDHHMM for 2024-12-21 04:05 UTC, 0405, 405, 12210405, 21120405, Unix epoch seconds and milliseconds of 2024-12-21T04:05:00Z (CI computes), status ID 1870319691295764655 and its digit-reverse} | 9 |
| T1.4 Token numbers | {9, 4, 0→rejected, 94, 49, 904, 409, 940, 490, 9+4=13, 9×4=36, 9^4, 4^9, 16604356 (base36, batch-02, for closure), 9222304 (9, v=22, w=23, 0, 4 concatenated), 4232299 (reverse), 92234, 43229, 2523 (v,w positions), 2322} | 20 |
| T1.5 Grid/post numbers | {21, 50, 1050, 525, 26, 5, 36 (mask length), 51, 52, 25 (mask token-start distance), 6, 11, 31 (mask offsets), 2150, 5021, 105052, 52526, 21215050} and each value repeated twice as a digit string | 36 |
| T1.6 Token/handle strings as bytes | Strings {"9vw04", "9vwo4", "9VW04", "9VWO4", "9vw049vw04", "******9vw04********************9vw04", "GemfinderOfX", "IrrationalLibs"} × encodings {ASCII left-padded to 32 bytes, ASCII repeated/truncated to 32 bytes, SHA256(ASCII), SHA256(SHA256(ASCII))} | 32 |
| T1.7 Self-reference | {witness program of the address left-padded, witness program right-padded, pubkey x-coordinate as scalar, SHA256(address string), SHA256(compressed pubkey bytes), HASH160(compressed pubkey) left-padded} — "the address itself is the key" family | 6 |
| T1.8 Amount strings as bytes | Strings {"0.02", "2000000", "2020760", "0.0202076", "2000", "$2000"} × encodings as in T1.6 | 24 |

Note: T1.6/T1.8 hash legs overlap the batch-04 pre-registered
passphrase/hash lists (agents 032/033); deduplicate against
those if run in the same job. They are included here only so
this seat closes standalone.

### Tier 2 — generic trivial scalars

| Rule | Candidates (definition) | Bound |
|---|---|---|
| T2.1 Small / edge | k = 1..100, and n−k for k = 1..100 (negated small keys) | 200 |
| T2.2 Powers | 2^i, 2^i−1, 2^i+1 for i = 1..255; 10^i, 10^i−1, 10^i+1 for i = 1..76 | 993 |
| T2.3 Repeated byte | Byte b repeated 32 times, b = 1..255 (reject ≥ n; includes 0x11…, 0xaa…, 0x55…) | 255 |
| T2.4 Named byte patterns | Hex patterns {deadbeef, cafebabe, feedface, 01234567, 89abcdef, 0123456789abcdef, fedcba9876543210, 00000001, ffffffff, 12345678, 87654321, aaaaaaaa, 55555555, 11111111, 99999999, 00000000} repeated/truncated to 32 bytes, plus byte-reversed form | 32 |
| T2.5 Repdigits / sequences | Digit d = 1..9 repeated to lengths {2,3,4,5,6,8,10,16,21,32,36,50,52,64}; strings {"1234567890", "0123456789", "9876543210", "0987654321"} repeated/truncated to the same lengths, as decimal integers | 182 |
| T2.6 Famous small numbers | {42, 69, 420, 666, 777, 888, 1000, 1337, 31337, 65537, 80085, 123456, 654321, 123456789, 987654321, 111111111, 1000000, 1000000000} (many dedup into T2.1/T2.5) | 18 |
| T2.7 Fibonacci / primes | Fibonacci F_1..F_100 as scalars; first 100 primes as scalars; concatenated prime digits "23571113…" truncated to lengths in T2.5 | 214 |

### Tier 3 — mathematical constants ("nothing up my sleeve")

| Rule | Candidates (definition) | Bound |
|---|---|---|
| T3.1 Decimal digits | Constants {pi, e, phi, sqrt(2), sqrt(3), ln(2), Euler–Mascheroni gamma, Catalan} × first L significant decimal digits as an integer (truncation, not rounding), L ∈ {16, 21, 32, 50, 52, 64, 77} | 56 |
| T3.2 Hex digits | First 64 hex digits after the point of {pi, e, phi, sqrt(2)} as a 32-byte big-endian integer | 4 |
| T3.3 Curve constants | {Gx, Gy, (n−1)/2, p−1, n−1} as scalars; {p, n} recorded as rejected (≥ n) | 7 |
| T3.4 Rational pi | {22/7, 355/113} scaled by 10^i for i ∈ {6, 16, 32, 50, 64}, floored | 10 |

CI implementation notes: generate T3.1/T3.2 from a high-precision
source inside the job and freeze the generated definitions (via
the pre-check hash above) so a library/precision change cannot
silently change the list. No other constants, dates, amounts, or
encodings may be added in the checking job; additions require a
new pre-registered seat, otherwise "obvious" expands post hoc
until it means everything.

## Obvious non-key readings (H2), ranked

1. **`0` is really `o`; lowercase is the tell.** Batch-02's top
   repair `9vwo4`, the BINGO reply to the lowercase question
   (2026-11-27), grey O pairs in the grid (batch-01), and the
   deliberate-misspelling device (Brian/hit/imagine, batch-02/03)
   all point the same way. The "small thing" may be one glyph.
2. **The pubkey is already exposed** (2021/2024 spends), so an
   exact offline oracle exists and BSGS-style methods are even
   discussable. Solvers assuming a fresh, hash-only address
   overlook this; author-endorsed privatekeys.pw fits an
   oracle/range workflow (batch-04), though no range is published.
3. **The address is not fresh and the prize is not exactly
   0.02** — an old wallet (2021) with 0.0202076 BTC. "Everything
   in the post" may be a filter/marker on an existing key
   (batch-02: each token char twice = 13.4 bits), not a
   construction of it.
4. **Mask 36 ≠ WIF 51/52, token flush right** (batch-02):
   illustrative, not coordinates — taking it at face value is
   exactly what the author warns against (2026-11-21).
5. **Small literal marks:** the thin line under the grid's bottom
   row / possible crop (batch-01 judged deliberate 21×50), the
   `#` plate in the rainbow-table image (batch-04: hash pun, no
   parameters), emoji/punctuation (batch-03: inventories dead).
6. **"Brian" = brain** (batch-03): passphrase/brainwallet theme,
   with rainbow tables as the cracking metaphor — but batch-04
   showed there is no hash target for a literal table, and the
   survival argument kills common passphrases. Grid-extracted
   passphrase remains the live hybrid.
7. **Mirror** (2025-01-04): batch-02 killed mirror-token
   readings (0 is mirror-invariant); if live, it applies to
   whole-grid/post reading direction, not to a trivial scalar.
8. **WIF-template fills** (mask with `*` replaced by a repeated
   character, token repaired twice): deliberately *excluded*
   from the list above — arbitrary fill choice makes it a
   token-seat construction with a checksum problem, not a
   trivial scalar.

## Verdict

**H1 unlikely, cheap to close; H2 favoured.** The survival
argument plus ordinary 2021 wallet use make a literally trivial
scalar very improbable — it would almost certainly have been
swept before the puzzle existed. "Overlook the obvious" most
plausibly names an overlooked clue/method (0/o + lowercase,
exposed pubkey, BSGS), consistent with the meme being a Shanks
meme. Still, ~2–2.5k frozen candidates is one small CI job, and
closing H1 with evidence beats closing it with argument.

## Next

1. One CI job implementing Tier 1–3 exactly as frozen above:
   generate → deduplicate → reject 0/≥n → log count + definition
   hash → check against compressed pubkey → report count/hits
   only. Expected: 0 hits.
2. If 0 hits, this seat is closed; do not expand "obvious"
   post hoc. Effort belongs to H2 items 1–3 and the
   grid/brainwallet/BSGS seats, not to a bigger trivial list.
