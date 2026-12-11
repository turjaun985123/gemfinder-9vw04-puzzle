# Agent 004 — Digit sequence statistics per column

**Status: NOT SOLVED. Candidates checked: 0. Hits: 0.**

## Hypothesis

The 525 digits of the 21x50 grid (25 digits per row, alternating
letter/digit) are either (a) roughly i.i.d. uniform noise, in which case
no column carries signal, or (b) structured — constant/biased columns,
runs, or a generating rule visible in frequencies, sums, and repeats.
Digit `0` gets special attention because the token `9vw04` contains a
`0`, which cannot occur literally in a Base58 WIF.

## Method

- Read `README.md`, `PUZZLE.md`, `HINTS.md`, `data/puzzle.json`.
- Transcribed digits visually from `assets/puzzle.jpg` (1155x1224),
  re-reading three enlarged horizontal PIL crops saved to `/tmp`.
  No OCR, no candidate generation, no key checking.
- The one systematic ambiguity is letter `O` vs digit `0`. It resolves
  cleanly: positions strictly alternate letter/digit; `O` pairs are
  grey (letter and its digit both grey) and the letter is a plain oval,
  while digit `0` is slashed. No individual cell remained uncertain, so
  there are no flagged coordinates — but this is a single visual
  transcription, and an independent second read / OCR cross-check is
  still owed before anyone builds on exact cells.
- Alignment cross-check: the letters follow one fixed 26-cycle
  `TUVWYZROBMJKHLXQNPACDEFGIS` repeating through the reading-order
  stream (each row starts one step earlier in the cycle, since
  25 mod 26 = -1). All 21 rows fit, which validates row parsing.
- Statistics computed from the transcribed digit rows below
  (digit-column `c` = 1..25 is character column `2c` of the grid).

## Evidence

### Exact digit rows (reading order, 25 per row)

```
 1  9382054196270315874936287
 2  0459362704813620491578263
 3  1970485362179405283614795
 4  2836270495103682179402538
 5  6407195286394170365281942
 6  7036853047216502973148631
 7  5297406835192746318025974
 8  8631527049631852706394158
 9  2740683152790463185274039
10  6158274963052874130692517
11  4083651279840352641730529
12  6182473950615287403962147
13  3058162479385026147935026
14  4813752960471385260426937
15  0521483659720481357962415
16  0364827036295174802635924
17  1730568194273605148276309
18  5214703682159473602581473
19  2609531487026315947520638
20  1427306519832574603817259
21  6403127406581936257403286
```

### Overall frequency (N = 525, expected 52.5 per digit if uniform)

| digit | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| count | 52 | 51 | 61 | 58 | 54 | 53 | 55 | 53 | 45 | 43 |
| % | 9.90 | 9.71 | 11.62 | 11.05 | 10.29 | 10.10 | 10.48 | 10.10 | 8.57 | 8.19 |

Mean 4.335, median 4, population SD 2.787 (uniform 0-9 would give
mean 4.5, SD 2.872). Even/odd split 267/258.

Chi-square vs uniform: **chi2 = 4.96, df = 9, p ≈ 0.84** — marginal
frequencies are entirely consistent with uniformity. The mild tilt
(2 and 3 high, 8 and 9 low, mean below 4.5) is well inside noise
*on marginals alone*. The structure below shows the sequence is
nevertheless not i.i.d.

### Per-row sums / means

| row | sum | mean | zeros | distinct digits |
|---|---|---|---|---|
| 1 | 119 | 4.76 | 2 | 10 |
| 2 | 105 | 4.20 | 3 | 10 |
| 3 | 116 | 4.64 | 2 | 10 |
| 4 | 105 | 4.20 | 3 | 10 |
| 5 | 112 | 4.48 | 2 | 10 |
| 6 | 101 | 4.04 | 3 | 10 |
| 7 | 117 | 4.68 | 2 | 10 |
| 8 | 113 | 4.52 | 2 | 10 |
| 9 | 106 | 4.24 | 3 | 10 |
| 10 | 111 | 4.44 | 2 | 10 |
| 11 | 104 | 4.16 | 3 | 10 |
| 12 | 110 | 4.40 | 2 | 10 |
| 13 | 106 | 4.24 | 3 | 10 |
| 14 | 112 | 4.48 | 2 | 10 |
| 15 | 107 | 4.28 | 2 | 10 |
| 16 | 106 | 4.24 | 3 | 10 |
| 17 | 107 | 4.28 | 3 | 10 |
| 18 | 103 | 4.12 | 2 | 10 |
| 19 | 106 | 4.24 | 3 | 10 |
| 20 | 108 | 4.32 | 2 | 10 |
| 21 | 102 | 4.08 | 3 | 10 |

Row sums range 101-119 (mean 108.38; i.i.d. uniform would centre on
112.5 with SD ≈ 14.4 per row, so the spread is unremarkable).
Striking instead: **every row contains all 10 digits**, every row has
exactly 2 or 3 zeros, and per-row counts of any digit are almost
always 2 or 3 (only exceptions: a 4 in rows 4, 6, 15, 16, 21 and a 1
in rows 6, 16, 18, 21; digit 8 is exactly 2 in rows 8-21 and 3 in
rows 1-7). Rows look *balanced by construction*, not sampled.

### Per-column statistics (21 digits per digit-column)

`freq` = counts of digits 0..9 concatenated. Column chi2 is vs
uniform with expected 2.1/cell (small counts — indicative only;
df = 9, 5% critical value 16.92).

| dcol | sum | mean | zeros | distinct | freq 0..9 | chi2 | column digits (rows 1-21) |
|---|---|---|---|---|---|---|---|
| 1 | 78 | 3.71 | 3 | 10 | 3331224111 | 5.19 | 901267582646340015216 |
| 2 | 84 | 4.00 | 3 | 10 | 3222412221 | 3.29 | 349840267101085372644 |
| 3 | 83 | 3.95 | 3 | 10 | 3224131131 | 5.19 | 857303934588512631020 |
| 4 | 90 | 4.29 | 3 | 9 | 3223202322 | 3.29 | 290676710832831404973 |
| 5 | 86 | 4.10 | 1 | 9 | 1322432220 | 5.19 | 034218456264174857531 |
| 6 | 101 | 4.81 | 3 | 8 | 3031043331 | 9.00 | 568795028757658260302 |
| 7 | 82 | 3.90 | 1 | 9 | 1235222310 | 8.05 | 425053673413223783167 |
| 8 | 85 | 4.05 | 3 | 10 | 3321412113 | 5.19 | 173420801929496016454 |
| 9 | 113 | 5.38 | 2 | 9 | 2102233233 | 4.24 | 906984345675765398810 |
| 10 | 110 | 5.24 | 2 | 8 | 2031224205 | 10.90 | 642567592390909642796 |
| 11 | 77 | 3.67 | 2 | 9 | 2442112230 | 7.10 | 281132167086347221085 |
| 12 | 107 | 5.10 | 1 | 9 | 1322120424 | 7.10 | 717091939541872975238 |
| 13 | 67 | 3.19 | 4 | 8 | 4333132002 | 8.05 | 039346210205510539621 |
| 14 | 92 | 4.38 | 1 | 10 | 1214423121 | 6.14 | 364615784832034164359 |
| 15 | 96 | 4.57 | 3 | 9 | 3221121540 | 9.95 | 120870456758288707173 |
| 16 | 77 | 3.67 | 2 | 8 | 2142353100 | 11.86 | 505202623427651453546 |
| 17 | 87 | 4.14 | 0 | 8 | 0533203122 | 9.95 | 842139371164123816962 |
| 18 | 88 | 4.19 | 5 | 9 | 5101422321 | 9.95 | 798767108340465040405 |
| 19 | 91 | 4.33 | 2 | 10 | 2224121421 | 5.19 | 413953865013707282737 |
| 20 | 106 | 5.05 | 1 | 10 | 1131333114 | 6.14 | 956421032679949625584 |
| 21 | 91 | 4.33 | 2 | 9 | 2234102322 | 5.19 | 371084297936326378210 |
| 22 | 81 | 3.86 | 2 | 9 | 2241333120 | 6.14 | 684218544202562561073 |
| 23 | 91 | 4.33 | 2 | 9 | 2241232104 | 7.10 | 227596910551094934622 |
| 24 | 86 | 4.10 | 1 | 10 | 1235221221 | 6.14 | 869343753124231207358 |
| 25 | 127 | 6.05 | 0 | 9 | 0112222434 | 7.10 | 735821489797675493896 |

- **No column is constant or near-constant**: every column has 8-10
  distinct digits; no column chi2 reaches the 5% critical value.
- Extremes: column 25 is hottest (sum 127, mean 6.05, no zeros,
  four 9s; z ≈ +2.5 against i.i.d. uniform — not significant alone
  across 25 columns, and the stream is not i.i.d. anyway), then
  columns 9 (113), 10 (110), 12 (107), 20 (106). Coldest: column 13
  (sum 67, mean 3.19, four zeros), columns 11 and 16 (77), column 1
  (78). Note columns are not fixed letters — the letter above a given
  digit-column shifts every row — so a hot/cold column is a
  *position-in-row* effect, if real.
- Zero-free columns: 17 and 25. Zero-heaviest: column 18 (5 zeros),
  then column 13 (4).

### Runs and repeats — the real structure

- **Zero runs in reading order.** Adjacent equal digits: **0 / 524**
  (i.i.d. uniform expects ≈ 52). Within rows 0/504; even across row
  boundaries, never equal.
- Stronger: equal digits at lag 2: **0 / 523**; at lag 3: **0 / 522**.
  Every window of 4 consecutive digits has all-distinct digits.
  Lag 4 matches only 6/521, lag 5 only 8/520 (i.i.d. expects ≈ 52
  each). This alone kills any i.i.d./random-digit model
  (probability of zero lag-1 matches under i.i.d. uniform is
  ~0.9^524 ≈ 10^-24) and also serves as a transcription consistency
  check: a misread digit would be likely to create a short-lag repeat,
  and none exists.
- Vertical (same column, adjacent rows) equal pairs: 16/500 (3.2%,
  vs 10% i.i.d.); longest vertical run is 2, occurring in digit
  columns 1, 2, 3, 7, 9, 11 (x2), 13, 15, 17, 20 (x2), 22,
  23 (x3).
- Exact-match rate by lag in the reading-order stream:

  | lag | 1 | 2 | 3 | 4 | 5 | 10 | 13 | 25 | 26 | 50 |
  |---|---|---|---|---|---|---|---|---|---|---|
  | matches | 0/524 | 0/523 | 0/522 | 6/521 | 8/520 | 92/515 | 35/512 | 16/500 | 10/499 | 58/475 |
  | rate | 0 | 0 | 0 | 1.2% | 1.5% | **17.9%** | 6.8% | 3.2% | 2.0% | **12.2%** |

  Lag 10 and lag 50 match far above the 10% i.i.d. baseline while
  short lags are suppressed — a period-10-ish tendency in the stream
  (consistent with the per-row balance above). By stream position
  mod 10, means are [3.66, 4.53, 3.85, 3.89, 4.53, 4.42, 3.87, 4.04,
  5.12, 5.48]: positions 8 and 9 run hot, position 0 cold.
- Step sizes (next − current, mod 10) over 524 steps:
  [0, 6, 46, 92, 75, 66, 76, 85, 50, 28] for steps 0..9. Steps of
  ±3 and ±4 (mod 10) dominate; step +1 occurs only 6 times and
  step −1 28 times. Up/down split 253/271, ties 0. Whatever
  generated the digits avoids small steps and short-range repeats.
- Most common digit trigrams in the stream (7 each): `270`, `362`,
  `631`, `740`. 487 of 521 possible 5-gram slots are distinct;
  no 5-gram occurs more than twice.

### Digit 0 specifically

- `0` occurs **52 times (9.90%)** — almost exactly the uniform
  expectation of 52.5. It is present in every row (2-3 per row) and
  in 23 of 25 digit-columns (absent only in columns 17 and 25).
- So in the grid, `0` is an ordinary, evenly spread digit — not rare,
  not clustered, not a marker by frequency or position. Whatever the
  `0` in token `9vw04` means, it cannot be a literal Base58 WIF
  character (Base58 excludes `0`), and the grid gives no statistical
  reason to treat its zeros as special cells. If zeros matter, it
  must be through the generating rule / mapping, not scarcity.

## Candidates checked

0. No WIF/hex candidates were generated or tested in this seat.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Marginal digit frequencies are uniform (chi2 = 4.96, df 9, p ≈ 0.84)
and no column is constant, degenerate, or individually significant —
but the digit stream is **decisively not random noise**: no repeats
at lags 1-3, near-total suppression at lags 4-5, excess matches at
lags 10 and 50, ±3/±4-dominated steps, and every row containing all
10 digits in near-perfect 2-or-3 balance. The digits look produced
by a balanced/low-discrepancy generating process with a period-10
flavour, not sampled. Column 25 (hottest, zero-free) and column 13
(coldest) are the only positional extremes worth carrying forward,
and even they may be artefacts of that generator rather than signal.
Digit `0` is statistically ordinary in the grid.

## Next step

1. Independent transcription cross-check (second reader or OCR)
   against the exact rows above; the lag-1..3 no-repeat property
   gives a cheap error detector for any disagreement.
2. Model the generator: test balanced-sequence / recurrence /
   digit = f(stream position, letter) hypotheses against the
   lag profile (suppressed 1-5, excess 10 and 50), the step-size
   distribution, and the per-row 2-or-3 balance. Identifying the
   rule matters more than any single column.
3. Only then ask whether hot/cold columns (25, 9, 10 vs 13, 11, 16)
   and the mod-10 position means survive as signal, and how a
   generated digit stream could encode a WIF in which `9vw04`
   "appears" despite Base58 excluding `0`.
