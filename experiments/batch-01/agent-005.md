# Agent 005 — Pair (letter, digit) frequency table

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.

## Hypothesis

If the 525 letter–digit pairs in `assets/puzzle.jpg` were generated with
digits drawn independently and uniformly, then each of the 260 possible
pairs should occur about 525/260 ≈ 2.02 times, each letter (20–21
occurrences) should pair with most of the 10 digits (expected distinct
digits ≈ 8.8 per letter), and no pair should be strongly enriched or
absent beyond binomial noise. A systematic deviation — a letter restricted
to a digit subset, or a pair occurring far too often/never — would point
to structure in how the grid was generated, and token-relevant pairs
(`V`/`W` with digits `9`, `0`, `4`) might stand out if `9vw04` is encoded
at pair level.

## Method

- Read `README.md`, `PUZZLE.md`, `HINTS.md`, `data/puzzle.json` first.
- Transcribed the grid from `assets/puzzle.jpg` (1155×1224) with PIL only
  (image inspection; no local builds/tests/grind, no candidates generated):
  1. Luminance projection gave exactly 21 row bands × 50 column bands,
     i.e. 25 letter–digit pairs per row, 525 pairs total.
  2. Letters: the letter stream is an exact fixed 26-cycle
     `T U V W Y Z R O B M J K H L X Q N P A C D E F G I S`
     (all 26 letters, starting at `T`, wrapping continuously across rows;
     row length 25 pairs shifts the phase by −1 each row). Verified by
     template-matching every letter cell against per-letter centroids:
     0/525 mismatches vs the cycle prediction. So `T,U,V,W,Y` occur
     21 times and the other 21 letters 20 times (525 = 26·20 + 5).
  3. Digits: seeded templates for `0`–`9` from row 1 (read visually:
     `9382054196270315874936287`, which contains all ten digits),
     assigned each digit cell to the nearest template, iterated centroids
     to convergence. An independent second pass (seed templates only,
     alignment search over ±2 px shifts, no centroid iteration) agreed on
     525/525 digits. Rows 1, 2, 3, 18, 20, 21 were also read visually
     against the image and matched exactly.
- Positions below are (row, pair-column), both 1-indexed, pair-column
  1–25 within a row. "Expected" figures use the null model: letter counts
  fixed as observed, digits i.i.d. uniform on 0–9.

Transcribed digit rows (25 digits per row, in pair order; letters follow
the cycle above):

```
 1 9382054196270315874936287
 2 0459362704813620491578263
 3 1970485362179405283614795
 4 2836270495103682179402538
 5 6407195286394170365281942
 6 7036853047216502973148631
 7 5297406835192746318025974
 8 8631527049631852706394158
 9 2740683152790463185274039
10 6158274963052874130692517
11 4083651279840352641730529
12 6182473950615287403962147
13 3058162479385026147935026
14 4813752960471385260426937
15 0521483659720481357962415
16 0364827036295174802635924
17 1730568194273605148276309
18 5214703682159473602581473
19 2609531487026315947520638
20 1427306519832574603817259
21 6403127406581936257403286
```

## Evidence

### Full 26×10 pair-count table

| Letter | n | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 20 | 2 | 4 | 4 | 3 | 2 | 2 | 0 | 0 | 1 | 2 |
| B | 20 | 2 | 3 | 3 | 2 | 5 | 1 | 1 | 0 | 0 | 3 |
| C | 20 | 0 | 2 | 3 | 2 | 4 | 2 | 2 | 2 | 1 | 2 |
| D | 20 | 0 | 0 | 3 | 3 | 1 | 4 | 4 | 2 | 2 | 1 |
| E | 20 | 1 | 0 | 4 | 3 | 1 | 1 | 3 | 3 | 1 | 3 |
| F | 20 | 2 | 3 | 2 | 1 | 2 | 1 | 3 | 3 | 0 | 3 |
| G | 20 | 0 | 0 | 3 | 2 | 3 | 5 | 2 | 2 | 2 | 1 |
| H | 20 | 4 | 0 | 2 | 4 | 2 | 2 | 2 | 3 | 1 | 0 |
| I | 20 | 5 | 2 | 1 | 3 | 1 | 0 | 1 | 4 | 1 | 2 |
| J | 20 | 3 | 3 | 4 | 3 | 0 | 2 | 2 | 2 | 0 | 1 |
| K | 20 | 3 | 3 | 3 | 2 | 1 | 0 | 1 | 3 | 1 | 3 |
| L | 20 | 2 | 1 | 2 | 3 | 3 | 3 | 3 | 2 | 0 | 1 |
| M | 20 | 2 | 2 | 1 | 2 | 1 | 2 | 4 | 3 | 2 | 1 |
| N | 20 | 0 | 1 | 1 | 2 | 3 | 3 | 1 | 0 | 5 | 4 |
| O | 20 | 2 | 4 | 3 | 3 | 2 | 1 | 1 | 1 | 0 | 3 |
| P | 20 | 2 | 3 | 0 | 0 | 0 | 0 | 3 | 5 | 7 | 0 |
| Q | 20 | 1 | 4 | 1 | 2 | 3 | 2 | 3 | 1 | 2 | 1 |
| R | 20 | 1 | 1 | 1 | 2 | 3 | 2 | 5 | 3 | 2 | 0 |
| S | 20 | 2 | 2 | 0 | 2 | 3 | 1 | 3 | 3 | 2 | 2 |
| T | 21 | 3 | 3 | 0 | 2 | 2 | 3 | 2 | 2 | 3 | 1 |
| U | 21 | 3 | 2 | 3 | 3 | 3 | 3 | 0 | 0 | 3 | 1 |
| V | 21 | 3 | 0 | 4 | 2 | 1 | 4 | 0 | 3 | 2 | 2 |
| W | 21 | 2 | 0 | 7 | 2 | 1 | 2 | 2 | 0 | 4 | 1 |
| X | 20 | 4 | 4 | 3 | 1 | 2 | 3 | 0 | 1 | 1 | 1 |
| Y | 21 | 2 | 3 | 0 | 1 | 1 | 3 | 5 | 4 | 2 | 0 |
| Z | 20 | 1 | 1 | 3 | 3 | 4 | 1 | 2 | 1 | 0 | 4 |
| **Total** | **525** | **52** | **51** | **61** | **58** | **54** | **53** | **55** | **53** | **45** | **43** |

### Distinct pairs, duplicates, missing pairs

- Distinct pairs present: **221 of 260**. Missing: **39**
  (null expectation ≈ 31.0 missing / 229.0 present).
- Count distribution (pairs by occurrence count), observed vs null
  expectation (binomial, n = 20 for 210 pairs, n = 21 for 50 pairs):

  | Count | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | ≥8 |
  |---|---|---|---|---|---|---|---|---|---|
  | Observed pairs | 39 | 56 | 70 | 64 | 22 | 7 | 0 | 2 | 0 |
  | Expected pairs | 31.0 | 69.5 | 74.1 | 49.9 | 23.8 | 8.6 | 2.4 | 0.55 | 0.10 |

  So the table is mildly over-dispersed vs the null: more missing pairs
  (39 vs 31.0), more triples (64 vs 49.9), no 6s, and two 7s where only
  ≈0.65 pairs are expected at ≥7. Overall pair-table chi-square is
  235.7 on ≈234 df — unremarkable in aggregate; the deviation is
  concentrated in specific letters (below), not spread evenly.
- Most frequent pairs:
  - Count 7: `W2` at (1,4) (5,8) (10,13) (14,17) (16,19) (17,20) (20,23);
    `P8` at (8,25) (12,3) (13,4) (15,6) (18,9) (20,11) (21,12).
  - Count 5: `B4 G5 I0 N8 P7 R6 Y6`.
  - Count 4: `A1 A2 C4 D5 D6 E2 H0 H3 I7 J2 M6 N9 O1 Q1 V2 V5 W8 X0 X1
    Y7 Z4 Z9` (22 pairs).
  - 64 pairs occur 3 times, 70 twice, 56 once.
- Missing pairs (39), by letter:
  `A6 A7 · B7 B8 · C0 · D0 D1 · E1 · F8 · G0 G1 · H1 H9 · I5 · J4 J8 ·
  K5 · L8 · N0 N7 · O8 · P2 P3 P4 P5 P9 · R9 · S2 · T2 · U6 U7 · V1 V6 ·
  W1 W7 · X6 · Y2 Y9 · Z8`. (`M` and `Q` miss none.)
- Digit totals overall are unremarkable: `2` is most common (61),
  `9` least (43), `8` next-least (45); chi-square vs uniform = 4.96
  on 9 df.

### Per-letter digit sets

No letter is guaranteed all 10 digits at n ≈ 20, and most do not reach
it: distinct-digit counts per letter are 10 for 2 letters (`M`, `Q`),
9 for 12 letters, 8 for 11 letters — and **5 for `P`**, the single
strong anomaly in the table:

- **`P` (n = 20) pairs only with digits {0, 1, 6, 7, 8}**:
  `P0`×2, `P1`×3, `P6`×3, `P7`×5, `P8`×7; `P2 P3 P4 P5 P9` never occur.
  In stream order its digits are `71601678608878718788`.
  Under the null, P(distinct digits ≤ 5 in 20 draws) ≈ 0.00023 per
  letter, i.e. ≈0.006 such letters expected among 26. Its per-letter
  chi-square is 28.0 (9 df). This is not binomial noise: `P`'s digit
  set is restricted (roughly the wrap-around arc 6–8, 0–1, with 9 also
  absent), and `P8`×7 ties for the most frequent pair in the grid.
- Second anomaly: **`W2`×7** of `W`'s 21 occurrences (plus `W8`×4;
  `W1`, `W7` missing). `W` per-letter chi-square 18.5 (9 df). Weaker
  than `P` on its own (a ≥7 pair somewhere among 260 is not rare), but
  it is one of only two 7s and there are no 6s.
- Every other letter is consistent with noise individually: 8–10
  distinct digits, max pair count ≤ 5 (`B4`, `G5`, `I0`, `N8`, `R6`,
  `Y6`), 0–2 missing digits.
- Incidental check that bears on the null model: **no digit ever repeats
  in consecutive pairs** (0 of 524 adjacencies; ≈53 expected if i.i.d.).
  So digits are definitely not i.i.d. draws — there is sequential
  structure, which is presumably also what restricts `P`. (Flagged for
  the sequence-structure seats; not pursued further here.)

### Token-relevant pairs: V, W, and digits 9, 4, 0

- **`V` (n = 21)**: digits in stream order `894750397502253085272`;
  counts `V0`×3, `V2`×4, `V3`×2, `V4`×1, `V5`×4, `V7`×3, `V8`×2,
  `V9`×2; missing `V1`, `V6`. Nothing anomalous.
- **`W` (n = 21)**: digits `238024569238625228028`;
  `W0`×2, `W2`×7, `W3`×2, `W4`×1, `W5`×2, `W6`×2, `W8`×4, `W9`×1;
  missing `W1`, `W7`. The anomaly is `W2`, not a token digit.
- Token pair counts are all ordinary: `V9`×2 at (2,4) (8,10);
  `W9`×1 at (9,12); `V0`×3 at (6,8) (11,13) (16,18); `W0`×2 at
  (4,7) (19,22); `V4`×1 at (3,5); `W4`×1 at (6,9). No enrichment of
  `9vw04`-related pairs at pair level.
- Digit `9` (n = 43): pairs with 22 letters; never with `H`, `P`, `R`,
  `Y`; max `N9`×4, `Z9`×4.
- Digit `4` (n = 54): pairs with 24 letters; never with `J`, `P`;
  max `B4`×5, then `C4`×4, `Z4`×4.
- Digit `0` (n = 52): pairs with 22 letters; never with `C`, `D`, `G`,
  `N`; max `I0`×5, then `H0`×4, `X0`×4.

## Candidates checked / hits

- Candidates checked: **0** (frequency analysis only; no candidate
  generation, no oracle calls).
- Hits: **0**. Puzzle remains NOT SOLVED.

## Verdict

Pair frequencies are broadly uniform — 221/260 pairs present, digit
totals and the aggregate chi-square unremarkable, and no token pair
(`V`/`W` × `9`/`0`/`4`) is enriched — **except** for one strong,
specific deviation: **`P` only ever pairs with {0, 1, 6, 7, 8}**
(`P8`×7, `P7`×5; five missing pairs from `P` alone), with `W2`×7 as a
secondary outlier. Combined with the zero adjacent digit repeats, the
digits were generated by a structured process coupled to letter and/or
position, not i.i.d. uniform draws; `P` is where that coupling is most
visible in the frequency table. Nothing here directly yields key
material.

## Next step

Hand the `P` restriction (and the digit transcription above) to a
sequence-modelling seat: test digit as a deterministic function of
letter index in the 26-cycle, occurrence number, and/or stream position
(e.g. arithmetic progressions mod 10, digit = f(previous digit, letter),
or a generating sequence read at a fixed skip), requiring any candidate
model to reproduce `P`'s restricted set {0,1,6,7,8}, `W2`×7, and the
no-adjacent-repeat rule simultaneously. If a model fits all 525 digits,
its parameters/seed become the thing to interrogate for the WIF.
