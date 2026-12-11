# Agent 078 — Letter-position / A1Z26 streams under the grey map (scalar + hash)

Status: NOT SOLVED. Candidates checked in this seat: 0 (checker written,
not run locally, per brief). Hits: 0 (cumulative, unchanged).
Checker: `tools/ci/check_078_positions.py` — counts/hits only, cap 20,000
oracle checks, never prints a scalar/WIF.

## Hypothesis

Batch 07's placement maths left exactly one principled route from a
20-pick grey map to a 52-char WIF: scalar/hash encoding — with, in its
words, 0 evidence. Batch 06/07 killed position readings as *WIF
characters* (agent 057: pair-A1Z26 has 6/10 pairs > 26; alphabet indexing
can only reach A–J, never V/W; `cycle[d]` output is 20 digit-free letters,
Base58-poisoned by its O). None of those objections apply if the position
stream is not meant to be read as characters at all, but as a *number*:
a stream of letter positions (A1Z26 or cycle index), optionally fused
with the paired digit into a pair value, read as bytes / a decimal
string / a hex string / a base-B packing, reduced mod n, or hashed
brainwallet-style. Length then closes for free (any stream length →
32-byte scalar), lowercase/digit absence is irrelevant, and the grey map
supplies selection+order exactly as the 2026-12-11 hint states.

This seat pre-registers and implements that family. It is a finite
enumeration of named constructions, not a search space: a hit is proof,
a miss kills only what is enumerated below.

## Grounding (prior batches)

- Grid 21×50 = 525 letter+digit pairs; letter layer is the fixed cycle
  `TUVWYZROBMJKHLXQNPACDEFGIS` (T = cycle index 0, O = 7), contiguous
  across rows (batch 01). Letters alone carry no information beyond
  phase — so a position stream over the *full* grid is a known constant;
  its only possible role is as a fixed passphrase/scalar the author
  chose, or as the carrier the grey map selects from.
- Grey = O pairs, digits `10219675314392290314` (agent 008; no 8,
  sum 72). Colour is a function of letter; grey adds emphasis, not bits.
- Controls (batch 07): grey is not special under batch-06 mechanisms —
  but that was for scored fragment output. Here the oracle is exact
  (pubkey equality), so no control comparison is needed to validate a
  hit; reversed/mirror/column-major orders are included as constructions
  in their own right, not as nulls.
- Entropy honesty: 20 grey digits carry at most log2(10^20) ≈ 66 bits,
  and the actual stream is one fixed string. Nothing here is grindable
  or BSGS-shaped; these are ~16.5k specific scalars. False-hit
  probability is ~16.5k / 2^256 — negligible, including x-only matches.

## Construction space (as implemented)

### Selectors — 34 pair subsequences

| Family | Variants | Length |
|---|---|---|
| Fixed orders | full, reversed, column-major, per-row mirror, grey O pairs, special {G,M,N,O} | 525/525/525/525/20/80 |
| Grey cumulative walk | advance by d or d+1, then take; start at pair 0 or first O; grey repeated | 20/36/52 (12) |
| Next-matching-digit scan | scan forward (wrap) for pair with digit = next grey digit, take it, continue after it; start at 0 or after first O | 20/36/52 (6) |
| Per-O offset | from each grey pair take ±d, +(d+1), −(d+1) | 20 (4) |
| Direct grey indices | pair index = grey digit; = two-digit grey chunk; = 26·d_k + d_{k+1} | 20/10/20 (3) |
| Digit buckets | stable sort all pairs by digit bucket (grey first-appearance order 1,0,2,9,6,7,5,3,4, then 8; and numeric 0–9), take head | 52/36/52 (3) |

The matching scan and per-O +(d+1) are agent 066's top-ranked untested
hand rules; here they feed position encodings rather than character
extraction (other batch-08 seats own the character reading).

### Value streams — 13 per subsequence

For pair (letter L, digit d), with a1 = A1Z26 position (1–26),
a0 = a1−1, cyc = cycle index (0–25), cyc1 = cyc+1:

`a1, a0, cyc, cyc1, dig, pair_a1 = 10·a1+d, pair_a0, pair_cyc,
pair_cyc1, pack_a = 26·d+a0, pack_c = 26·d+cyc, sum_ad = a1+d,
xor_ad = a1^d`.

Example: first pair `T9` → a1=20, cyc=0, pair_a1=209, pack_c=234.
First grey pair `O1` → a1=15, cyc=7, pair_a1=151, pair_cyc=71.
Pair values exceed 255 for late-alphabet letters (pair_a1 max 269);
byte readings reduce mod 256, all other readings keep the true value —
both are enumerated, neither is privileged.

### Scalar transforms — 25 per stream, all mod n

- Base-B packing, B ∈ {26, 27, 36, 100, 256}, big- and little-endian
  (Horner mod n): 10. (Values ≥ B are still well-defined packings.)
- Byte readings: full stream BE/LE, head-32 BE, tail-32 BE, head-32
  LE: 5. Short streams (< 32 values) duplicate the full reading and
  dedupe away.
- Decimal-string readings: unpadded / zero-pad-2 / zero-pad-3
  concatenation, each parsed as a decimal integer and as hex: 6, plus
  reversed-stream pad-2 as decimal: 1.
- Hex-string readings: pad-2 and unpadded hex concatenation parsed as
  hex, plus reversed pad-2: 3.

Negation needs no extra checks: the checker also counts x-coordinate-
only matches, since the negated scalar has the same x and flipped
parity (target parity is odd, `03…`). An x-only hit is a solve.

### Hash stages — 9 representations × 10 constructions per subsequence

Representations: letters, lowercase letters, pair string (`T9U3…`),
digit string, a1 pad-2 decimal, cyc pad-2 decimal, a1 raw bytes, cyc
raw bytes, pair_a1 mod-256 bytes.
Constructions: SHA-256, double SHA-256, SHA-256 of hex digest,
SHA-512 head/tail 32, SHA3-256, BLAKE2s, SHA-256 of reversed
representation, MD5 (as integer), MD5(rep)‖MD5(reversed rep).
This is the brainwallet lane (batches 03–04) applied to position
streams instead of prose: passphrase = the stream, in whichever
spelling the author might have typed it.

### Extras

- 8 grey-only streams through the same 25 transforms: grey digits,
  two-digit chunks, chunk mod 26, (chunk−1) mod 26, A1Z26 of
  `cycle[d]`, of `cycle[d−1]`, of `alpha[d]`, grey cumulative sum mod 26.
  (Agent 057's mod-26 rescues, now as scalars instead of letters.)
- A1Z26 decoding of the full 525-digit stream: non-overlapping 2-digit
  groups at offsets 0/1, valid-only (1–26) and mod-26-rescue values,
  each through the 25 transforms plus hash stages over the decoded
  letter string.
- Sliding 32-byte windows (stride 1, BE scalar) over the a1 and cyc
  byte streams of the full, column-major, and special orders — the
  "scalar is a contiguous slice of the position stream" reading.

## Budget (by construction, before dedupe)

| Block | Count |
|---|---|
| 34 selectors × 13 streams × 25 transforms | 11,050 |
| 34 selectors × 9 reps × 10 hashes | 3,060 |
| Extra grey streams 8 × 25 | 200 |
| A1Z26 digit decoding 4 × 25 + 4 × 10 hashes | 140 |
| Windows (494 + 494 + 49) × 2 streams | 2,074 |
| **Raw generated** | **16,524** |

Unique after dedupe ≤ raw, under the 20,000 cap with headroom; the
checker enforces the cap anyway and prints `generated / unique /
checked / zero_skipped / truncated / x_only / hits`. Scalars ≡ 0 mod n
are skipped and counted. Dedupe keeps the first construction label, so
a hit label names one concrete reproducing construction.

## What this does not cover (named gaps)

- Walk convention is advance-then-take from two starts only;
  take-then-advance and other starts are a different enumeration.
- No BSGS/kangaroo interval: exact scalars only. If the author used a
  position stream as a *bound* rather than the key, batch 05's
  feasibility rules apply and nothing here touches it.
- Hash representations are the nine spellings above; separators
  (spaces/commas between positions), JSON, or a salt/token prefix
  (`9vw04` + stream) are not enumerated — a natural follow-up block if
  this returns clean, at ~10 hashes × a few reps per selector.
- Pair values as *two* bytes (BE/LE 16-bit) are covered only via
  base-256 packing of the value stream, not as a byte stream with
  head/tail-32 readings.
- Colour classes other than grey as the map source (M/G/N digit
  streams): batch 07 controls say grey isn't special for fragments;
  if a position-scalar construction were right for grey, the same
  pipeline over M/G/N streams is the obvious control/extension, but it
  is not in this seat's cap.

## Verdict

Pre-registered, implemented, **unverified**: the checker has not been
run (seat brief: no local run; CI is the judge). Prior evidence makes
this family a long shot — position streams over a fixed letter cycle
are constants, and batch 07 found zero evidence for the scalar/hash
route — but it is the one route where the length, charset, and
token-letter objections that killed batches 06–07 simply do not apply,
and it is cheap to close definitively for the enumerated space.

## Next

CI: `python3 tools/ci/check_078_positions.py`. Expected output is the
seven count lines (plus a `HIT <label>` line only in the solved case —
label only, no key material; reproduce privately and report to owner).
If clean: the salted/separator hash block and M/G/N-stream controls
above are the queued extensions; otherwise this family is closed.
