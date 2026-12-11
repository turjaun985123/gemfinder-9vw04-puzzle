# Agent 024 — Numbers in the post: full inventory and parameter candidates

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
No candidate was constructed or tested; this seat is inventory + arithmetic only.

## Hypothesis

One of the numbers the author actually wrote (0.02, $2,000.00, the token
digits, 5, 2, 100%, 0, 1, dates, counts) is a hidden parameter of the
construction — most plausibly the skip interval `N` of the 2026-03-01
"fixed interval skip cipher" hint, an offset/start position, or a seed —
rather than prize description, idiom, or social proof. If so, it should
relate cleanly to the known structural constants: grid 21x50 = 1,050
chars / 525 letter-digit pairs, 26-letter cycle, 36-char mask, 42-char
address, 51/52-char WIF, prize 2,020,760 sats.

## Method

Read README.md, PUZZLE.md, HINTS.md, data/puzzle.json, and the batch-01
and batch-02 READMEs. Then extracted the transcript of every one of the
26 archived author posts in `sources/*.md` and inventoried numbers in
four tiers, kept separate because they have very different evidential
weight:

1. **Tier 1** — numeric literals in the author's own text.
2. **Tier 2** — number words, ordinals, and vague quantifiers in the text.
3. **Tier 3** — dates, times, and X status IDs (metadata; the author
   chose *when* to post, not the ID digits).
4. **Tier 4** — structural/derived counts (grid, mask, address, prize,
   attached media) that no post states as a numeral.

Relations to 1050/525/26/21/50/36/52 and the prize were checked by exact
integer arithmetic. Note on sources: HINTS.md has 27 rows for 26 source
files (2025-01-13 "He's close ngl" has no source file; 2026-11-21 is one
post split into two hint rows). Neither discrepancy adds or removes a
number: "He's close" contains none.

## Evidence

### Tier 1 — every numeric literal in author text (complete)

Only 6 of the 26 posts contain a numeral in their text:

| Post (UTC) | Numerals as written | Context |
|---|---|---|
| 2024-12-21 (original) | `0.02`, `$2,000.00` | "win 0.02 bitcoin ≈ $2,000.00" |
| 2024-12-21 | `9`, `0`, `4` (in `9vw04`) | token after "proof of funds." |
| 2024-12-21 | `1 5 6 9 4 7 8 3 2` (in address) | `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`, digits at 1-indexed positions 3, 6, 11, 19, 23, 31, 34, 35, 41 |
| 2025-01-02 | `5`, `2`, plus `9vw04` twice | "All 5 of these numbers and letters appear 2 times in the private key example" + mask `******9vw04********************9vw04` |
| 2025-01-13 | `100%` | "it is 100% possible" |
| 2026-11-16 | `0` | "Yes it is a 0 ( zero ) not a 'o' and yes it appears as is in the WIF" |
| 2026-11-21 | `1` | "1 person was really close" |
| 2026-12-09 | `9`, `0`, `4` (in linked URL) | `https://privatekeys.pw/puzzles/9vw04` — token repeated, not new |

The other 20 posts (2024-12-22; 2025-01-01, -01-04 x2, -01-05 x2, -01-06,
-01-09, -01-13 spelling; 2026-02-13, -03-01, -11-16 GIF, -11-16 "Yes",
-11-24 x2, -11-27, -12-08 x3, -12-09 "a few people") contain **no numeral
at all** — including, notably, the skip-cipher hint itself: "Every Nth
character…" (2026-03-01) gives `N` as a letter, never a value. The entire
author-text numeral vocabulary is therefore {0, 1, 2, 4, 5, 9, 100, 0.02,
2000} plus the address digits {1,2,3,4,5,6,7,8,9} — nine distinct digits,
each exactly once, sum 45, with **0 the only missing digit** (the same 0
that breaks Base58 in the token; flagged, not claimed — 9 digit slots in
a bech32 string can do this by chance).

### Tier 2 — number words and quantifiers (complete)

No spelled-out cardinal ("two", "five", …) appears anywhere. What exists:

- `zero` x1 (2026-11-16, glossing the token's 0).
- `another` x1, `last` x1 (2025-01-13: "another hit", "the last hint") —
  ordinals of the hint list, not parameters.
- Vague quantifiers: `many` (years, original), `handful` (2026-11-24),
  `a few` x2 (2026-12-08, -12-09), `a little` (2026-11-24, math),
  `small` (2025-01-05, "the small thing"), `repeated` (2026-11-24,
  rainbow hints).
- Universals, heavily repeated: `everything` x6, `all` x6, `every` x2
  across the corpus — emphasis, and the mirror/skip hints hang off
  "every word" / "every Nth character".

None of Tier 2 can be an exact parameter; `handful`/`few` are social
proof in the same register as `1 person was really close`.

### Tier 3 — dates, times, status IDs

Original post: 2024-12-21 04:05 UTC (data/puzzle.json), i.e. 23:05 on
2024-12-20 at UTC-5 as rendered in the archive screenshot. All 26 posts:

| Date | Status ID | Days after original |
|---|---|---|
| 2024-12-21 | 1870319691295764655 | 0 |
| 2024-12-22 | 1870866790752141328 | 1 |
| 2025-01-01 | 1874575103230652759 | 11 |
| 2025-01-02 | 1874632897459871930 | 12 |
| 2025-01-04 | 1875410257754882121 | 14 |
| 2025-01-04 | 1875574373853360303 | 14 |
| 2025-01-05 | 1875737695177339343 | 15 |
| 2025-01-05 | 1875982446598181044 | 15 |
| 2025-01-06 | 1876302447796486163 | 16 |
| 2025-01-09 | 1877378647050338548 | 19 |
| 2025-01-13 | 1878634169410203733 | 23 |
| 2025-01-13 | 1878635172754788512 | 23 |
| 2026-02-13 | 2022387091565613567 | 419 |
| 2026-03-01 | 2027938957112279215 | 435 |
| 2026-11-16 | 2122181658984284485 | 695 |
| 2026-11-16 | 2122360200921550936 | 695 |
| 2026-11-16 | 2122436606015713739 | 695 |
| 2026-11-21 | 2124012727668748461 | 700 |
| 2026-11-24 | 2125092863038124541 | 703 |
| 2026-11-24 | 2125356189613781186 | 703 |
| 2026-11-27 | 2126384850781475133 | 706 |
| 2026-12-08 | 2130391382930112544 | 717 |
| 2026-12-08 | 2130427801325154716 | 717 |
| 2026-12-08 | 2130433759522791891 | 717 |
| 2026-12-09 | 2130463673206616566 | 718 |
| 2026-12-09 | 2130716105316642937 | 718 |

On-chain dates (PUZZLE.md, not author text): funded 2021-01-05 (1,446
days before the post), spends 2021-10-20 and 2024-11-28 (23 days before).
Coincidences to log, not trust: post day-of-month 21 = grid rows; time
04:05 contains token digits 04 and token length 5; mask hint on
2025-01-02 (the "2 times" post, day 2); "1 person" on day 21 of its
month. With 26 dates, some such matches are guaranteed.

### Tier 4 — structural counts (derived, never stated as numerals)

- Grid: 21 rows x 50 cols = 1,050 chars = 525 pairs; 26-letter cycle
  starting at T; 5 colours (batch-01: 445 white/pink pairs, 40 blue M/G,
  20 lavender N, 20 grey O; colour is a pure function of letter).
- Mask: 36 chars = 6 stars + 5 token + 20 stars + 5 token; **26 stars
  total** (= alphabet size); token copies start at 1-indexed positions 7
  and 32 (= private-key byte length), start-to-start distance 25, second
  copy flush right. 52 - 36 = 16 chars short of a compressed WIF,
  51 - 36 = 15 short of uncompressed.
- Address: 42 chars (= 2 x 21); prize 0.0202076 BTC = 2,020,760 sats =
  1,928,356 + 92,404 (two UTXOs).
- Original post text: 57 whitespace-separated tokens; sentence word
  counts 7, 8, 4, **20**, 11, 5 (the prize sentence is the 20), then
  token + address. Logged because 20 recurs below; post hoc.
- Attached media: chains diagram (2026-12-08) shows 3 chains, each
  H/R1/H/R2/H/R3 — reduction functions numbered 1, 2, 3, textbook stock
  example strings containing incidental digits; table image (2026-11-24)
  is 1 rainbow table, 4 legs, 1 plate bearing `#` (the number/hash sign);
  Shanks meme (2025-01-06) chalkboard shows partial `+1` and `4-12`;
  BINGO GIF ~2 s, rainbow GIF ~4 s (archive notes; X re-encodes, so
  durations are not author-chosen). None of these digits is plausibly an
  author-set parameter; R1-R3 matters only as "3 reduction rounds" if a
  rainbow construction is ever specified.

### Relations — prize numbers first

- `0.02 BTC = 2,000,000 sats`; actual balance 2,020,760 sats is
  **20,760 sats (1.038%) more**. `$2,000.00 / 0.02 = $100,000` per BTC
  exactly. Both figures are round marketing numbers, demonstrably not
  the exact balance — so as *seeds* they are weak: the author rounded
  them for the pitch, and "everything … within this message" would be
  false precision if the key depended on the unrounded value he did not
  write. As *small integers* extracted from them (2, 20, 2000, 100000)
  they remain candidates only via 20 (below).
- Residues, for the record: 2000 mod 1050 = 950, mod 525 = 425,
  mod 52 = 24, mod 26 = 24. 2,020,760 mod 1050 = 560, mod 525 = 35,
  mod 52 = 40, mod 26 = 14. 20,760 mod 1050 = 810. Second UTXO 92,404
  is divisible by 52 and 26 (92,404 = 52 x 1777) — on-chain trivia, the
  author never wrote it; not a parameter candidate.
- `100%` is idiom ("100% possible"), `1 person` is social proof. Both
  are dead as exact parameters on wording alone, whatever their residues.

### Relations — which numbers could be skip N / offset / seed

Skip arithmetic on the two natural sequences (full grid 1,050; digit or
pair layer 525). "Yield" = characters extracted taking every Nth:

| N | Source of N | 1050 yield | 525 yield | Exact relations |
|---|---|---|---|---|
| 20 | mask star gap; $2,000/0.02 leading digits; 20-word prize sentence | 52–53 | 26–27 | **every 20th of 1050, positions 20,40,…,1040 = exactly 52 chars = WIF length**; 1050 = 52x20 + 10 |
| 25 | mask token start distance | **42** | **21** | 1050/25 = 42 = address length; 525/25 = 21 = rows, exact at every offset |
| 21 | grid rows; post day-of-month | **50** | **25** | 1050/21 = 50 = cols; 525/21 = 25, exact at every offset |
| 26 | mask stars; alphabet | 40–41 | 20–21 | 525 = 20x26 + 5 (each letter 20–21 times, batch-01); 1050 mod 26 = 10 |
| 5 | token length; "all 5" | 210 | 105 | divides both; 5 colours; 525/5 = 105 |
| 2 | "appear 2 times" | 525 | 262–263 | parity split = letter layer vs digit layer itself |
| 9, 4, 0 | token digits | 116–117, 262–263, — | 58–59, 131–132, — | 1050 mod 9 = 6; 1050 mod 4 = 2; 0 only works as offset |
| 6 | mask leading stars | 175 | 87–88 | 1050/6 = 175 exact; 6+20 = 26 stars |
| 36 | mask length | 29–30 | 14–15 | 1050 mod 36 = 6; gcd(1050,36) = 6 |
| 50 / 52 | grid cols / WIF length | 21 / 20–21 | 10–11 / 10–11 | 1050/50 = 21 = rows; 1050 mod 52 = 10 |
| 100 | 100% | 10–11 | 5–6 | 1050 mod 100 = 50; idiom, see above |
| 1 | "1 person" | 1050 | 525 | trivial; only meaningful as offset |

Derived, not written: N=10 on the 525 digit layer yields 52–53 (the
digit-layer analogue of N=20 on 1050); N=7 (first token start in mask)
yields 150 of 1050; N=32 (second token start) yields 32–33.

Offsets (start positions) the corpus actually suggests: 0, 1, 4, 5, 6, 7,
9, 11 (first token end in mask), 20, 21, 25, 32, 36. Seeds, if a
brainwallet/hash reading (batch-02) ever needs one: `20241221`, `0405`,
`2000`, `002`/`02` from 0.02, token-as-number 904 (batch-02 already
found base-36 16,604,356 relation-free), address digit string
`156947832`, prize sats 2020760, original status ID. All are low-prior:
nothing in any hint mentions a date, seed, or the prize amount as an
input, and the author rounded the only two amounts he wrote.

**Multiple-comparisons warning:** with ~15 candidate small integers and
6 structural constants, several exact divisions above are expected by
chance. Only three relations tie a written/structural number to a
*target* length rather than to another grid dimension: **20 → 52**
(WIF length from the full grid), **25 → 42/21**, and **26 stars** in the
mask. Even those are unproven; batch-02 already judged the mask
illustrative rather than coordinate-true, which undercuts 20/25/26
equally — they inherit the mask's credibility, no more.

## Candidates checked

0. This seat produced a parameter shortlist only; no extraction,
candidate string, or oracle check was performed.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

The author's numeric vocabulary is tiny and mostly non-parametric:
0.02/$2,000.00 are rounded prize marketing (implied $100k/BTC, 1.038%
under the real balance), 100% is idiom, 1/handful/few are social proof,
dates and status IDs are metadata. The only numbers with structural
teeth are those bound to the mask and grid geometry — **20** (mask gap;
every-20th of 1,050 = exactly 52), **25** (token spacing; 1050/25 = 42,
525/25 = 21), **21** (rows; 1050/21 = 50), **26** (mask stars = alphabet;
525 = 20x26+5), then 5, 2, 9, 4, 6, 36, 50, 52 as weaker skip/offset
values, with 0/1/4/5/6/7/9/11/20/25/32 as offsets. No number is proven
to be a parameter; if the skip cipher has an author-supplied N at all,
it is most likely 20 or 25, and both stand or fall with the mask being
literal — which batch-02 doubted.

## Next

- Skip-cipher seat: pre-register the grid of (sequence ∈ {1050 chars,
  525 digits, 525 letters, 525 pairs} x N ∈ {20, 25, 21, 26, 5, 2, 9, 4,
  6, 36, 50, 52, 10} x offset 0..N-1 x direction {forward, mirror} x
  convention {step N, skip N = step N+1} — note skip-19 = step-20 and
  skip-25 = step-26, so both conventions must be run) and report only
  extractions of length 36/42/51/52, checked against the batch-02 token
  filter (`9vwo4` twice / each-char-twice) before any oracle use in CI.
  Pre-registration matters: the shortlist above is exactly the size
  where post-hoc "exact relations" manufacture false leads.
- Do not spend seed-grind budget on dates, status IDs, 2000, or prize
  sats unless a brainwallet construction from another seat specifies
  where a seed would plug in; the rounded prize figures argue against
  amount-as-input.
- If a construction ever needs "3" (rainbow rounds), its only source is
  the stock R1–R3 diagram — treat as textbook illustration, not author
  parameter, until corroborated.
