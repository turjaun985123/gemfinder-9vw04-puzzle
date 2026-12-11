# Agent 021 — Every-word clue: first/last letters of the original post

**Candidates checked: 0. Hits: 0. NOT SOLVED.**

## Hypothesis

The 2025-01-04 hint "Every word is a clue sometimes you just need to
look in the mirror" (HINTS.md) means the original post's words encode
something through their first letters, last letters, or lengths — an
acrostic, a mirror-reversed acrostic, a length sequence, or a string
relating to the grid letter cycle `TUVWYZROBMJKHLXQNPACDEFGIS` or the
token `9vw04` (top repair `9vwo4`, Batch 02).

## Method

- Source: transcript in `sources/gemfinderofx-2024-12-21.md` only.
  Context read: README, PUZZLE, HINTS, `data/grid.txt`,
  `experiments/batch-01/README.md`, `experiments/batch-02/README.md`.
- Primary tokenisation (stated because the count depends on it):
  alphabetic words, `I've` kept as one word (3 letters), punctuation
  stripped, the numerals `0.02`, `≈`, `$2,000.00` excluded, and the
  non-word tokens `9vw04` and the address excluded. That gives the
  paragraph (47 words) plus the `Address showing proof of funds`
  line (5 words) = **52 words**.
- Sensitivity variants also computed: whitespace tokens of the whole
  post = 57; splitting `I've` into `I` + `ve` = 54 alphabetic words;
  paragraph alone = 47. So any "52" pattern is tokenisation-dependent.
- Extracted exact word sequence, first-letter string, last-letter
  string, length sequence; checked forward, mirror-reversed, and
  every-Nth (N=2..10) readings; compared against the letter cycle
  (longest common substring, incl. doubled cycle), the token, Base58
  charset / WIF prefix, and the grid's first 52 letters/digits.
  No candidates were generated or checked against the oracle.

## Evidence

### Exact word sequence (52 words, with first / last / length)

| # | word | first | last | len | # | word | first | last | len |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Today | T | y | 5 | 2 | I | I | I | 1 |
| 3 | wanted | w | d | 6 | 4 | to | t | o | 2 |
| 5 | do | d | o | 2 | 6 | something | s | g | 9 |
| 7 | special | s | l | 7 | 8 | I've | I | e | 3 |
| 9 | been | b | n | 4 | 10 | in | i | n | 2 |
| 11 | Bitcoin | B | n | 7 | 12 | for | f | r | 3 |
| 13 | many | m | y | 4 | 14 | years | y | s | 5 |
| 15 | now | n | w | 3 | 16 | And | A | d | 3 |
| 17 | I've | I | e | 3 | 18 | loved | l | d | 5 |
| 19 | it | i | t | 2 | 20 | I | I | I | 1 |
| 21 | want | w | t | 4 | 22 | to | t | o | 2 |
| 23 | have | h | e | 4 | 24 | you | y | u | 3 |
| 25 | all | a | l | 3 | 26 | the | t | e | 3 |
| 27 | chance | c | e | 6 | 28 | to | t | o | 2 |
| 29 | win | w | n | 3 | 30 | bitcoin | b | n | 7 |
| 31 | best | b | t | 4 | 32 | of | o | f | 2 |
| 33 | luck | l | k | 4 | 34 | to | t | o | 2 |
| 35 | you | y | u | 3 | 36 | all | a | l | 3 |
| 37 | Everything | E | g | 10 | 38 | for | f | r | 3 |
| 39 | the | t | e | 3 | 40 | private | p | e | 7 |
| 41 | key | k | y | 3 | 42 | can | c | n | 3 |
| 43 | be | b | e | 2 | 44 | found | f | d | 5 |
| 45 | within | w | n | 6 | 46 | this | t | s | 4 |
| 47 | message | m | e | 7 | 48 | Address | A | s | 7 |
| 49 | showing | s | g | 7 | 50 | proof | p | f | 5 |
| 51 | of | o | f | 2 | 52 | funds | f | s | 5 |

(Curly apostrophe in `I've` as in the source; length counts letters
only. The numerals sit between words 29 and 30 in the post:
`win 0.02 bitcoin ≈ $2,000.00 best`.)

### Derived strings

- First letters (52):
  `TIwtdssIbiBfmynAIliIwthyatctwbboltyaEftpkcbfwtmAspof`
- Last letters (52):
  `yIdooglennnryswdedtItoeuleeonntfkoulgreeynednsesgffs`
- Mirror (reversed) first: `fopsAmtwfbckptfEaytlobbwtctayhtwIilIAnymfBibIssdtwIT`
- Mirror (reversed) last: `sffgsesndenyeergluokftnnoeelueotItdedwsyrnnnelgoodIy`
- Lengths: `5 1 6 2 2 9 7 3 4 2 7 3 4 5 3 3 3 5 2 1 4 2 4 3 3 3 6 2 3 7
  4 2 4 2 3 3 10 3 3 7 3 3 2 5 6 4 7 7 7 5 2 5` (sum 211 letters;
  paragraph alone 185). As a digit string the `10` (Everything,
  word 37) breaks single-digit encoding.
- Sentence word counts: 7, 8, 4, 17, 11, then 5 for the Address line.
  Sentence-initial letters `TIAIEA`; sentence-final letters `lwtles`.
- Repeated words: `to` x4 (positions 4, 22, 28, 34); `I`, `I've`,
  `bitcoin` (capital B at 11, lowercase at 30 — the only case-variant
  repeat), `for`, `you`, `all`, `the`, `of` x2 each. 41 unique words.
- Capital-initial words: 9 (positions 1, 2, 8, 11, 16, 17, 20, 37, 48).

### Pattern checks — all negative except the count itself

- **No acrostic.** First/last strings, their reversals, first+last and
  last+first interleavings, and every-Nth subsequences for N=2..10
  are all gibberish; no English word or pronounceable fragment beyond
  chance bigrams. Lengths mapped A1Z26 give
  `EAFBBIGCDBGCDECCCEBADBDCCCFBCGDBDBCCJCCGCCBEFDGGGEBE` — gibberish.
- **No cycle relation.** First string starts with `T`, matching the
  grid cycle's start, then diverges immediately (`I` vs `U`).
  Longest common substring with the cycle (or doubled cycle) is only
  2 chars for every reading: first `EF`, last `DE`, reversed first
  `OB`, reversed last `FG` — chance level. First letters cover 18/26
  letters (missing G J Q R U V X Z); last letters cover 16/26
  (missing A B C H J M P Q V X Z). Positional match vs the grid's
  first 52 letters: 2/52; lengths vs grid's first 52 digits: 3/52.
- **No token relation.** `9vw04` / `9vwo4` / even `vw` never appears
  in first, last, reversed, or interleaved strings. No word starts or
  ends with `v` (v occurs 6x word-internally); `w` starts 4 words and
  ends 1 (`now`). Lengths contain `9` once (`something`, word 6) and
  `4` seven times, never `0`; sentence counts contain no 9 or 0.
  The 9 capital-initial words matching the token's leading `9` is
  post hoc and carries no mechanism.
- **Not a WIF directly.** 52 chars is WIF length, but the first-letter
  string contains Base58-invalid `I` x4 and `l` x2, the last-letter
  string `I` x2 and `l` x3, neither contains any digit, and the
  prefixes `T...` / `y...` are impossible WIF prefixes (compressed
  WIF starts `K`/`L`, uncompressed `5`). Case-folding does not fix
  this (lowercase keeps invalid `l`; uppercase creates invalid `O`).
- **The one striking datum is the count: 52 words = 52-char WIF.**
  But it requires including the functional `Address showing proof of
  funds` line, excluding the numerals/token/address, and keeping
  `I've` unsplit; the paragraph alone is 47 and other defensible
  tokenisations give 54 or 57. A one-word-per-WIF-character encoding
  (via first/last/length per word) is conceivable under "every word
  is a clue", but this seat found no per-word mapping that produces
  Base58-valid, correctly-prefixed output, and the count alone is
  weak, post-hoc evidence.

## Verdict

Dead as a direct acrostic / mirror-acrostic / length code: no readable
message, no cycle alignment beyond the shared initial `T`, no token
fragment, not Base58/WIF-shaped. The 52-word count is the only lead
and it is tokenisation-fragile; treat "every word is a clue" as more
likely pointing at word *choice* (e.g. brainwallet passphrase material,
carried forward from Batch 02) or at the mirror reading direction of
the whole post/grid, not at first/last-letter extraction.

## Next

- If a later seat pursues the 52-count, it must first fix a per-word
  encoding rule *a priori* (not fitted) that yields Base58-valid
  characters and a `K`/`L` prefix, and justify the tokenisation
  (Address line in, numerals out, `I've` unsplit) from the author's
  wording — otherwise drop it.
- Word-choice / passphrase seats should use the exact 52-word sequence
  above (and the 47-word paragraph variant) as canonical input.
- Mirror seats: word-order reversal is already covered here and is
  gibberish; mirror must apply to grid/post geometry, per Batch 02.
