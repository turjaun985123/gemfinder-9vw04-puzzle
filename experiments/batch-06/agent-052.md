# Agent 052 — Grey digit as offset from its O pair

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
No local oracle checking was done; no output below is WIF-shaped
(20 or 40 chars, never 51/52), so no masking was triggered.

## Hypothesis

Per the 2026-12-11 author hint (`sources/gemfinderofx-2026-12-11.md`),
the grey numbers are a map — selection + order, not shifts. This seat
tests the spatial-offset reading: each grey digit `d` on an `O` pair
selects a target cell at distance `d` from that `O` pair, and the
character(s) there, taken in grey-digit order, are the selected
sequence. Grey digits (Agent 008): `10219675314392290314`, on `O`
pairs at flat pair indices `7 + 26k`, k = 0..19 (21 rows x 25 pairs,
row 19 has no `O`).

## Method

Parsed `data/grid.txt` (21x50 chars = 525 letter+digit pairs) and
verified the `O` indices and grey digit sequence reproduce exactly.
For each of the 20 `O` pairs, with its digit `d`, computed targets
under 18 pair-level variants and 6 char-level variants:

- Flat stream: pair index `±d`; char index `±d` from the `O` letter
  and, as a sensitivity check, from the grey digit.
- Row-wise: same row, pair column `±d` (strict, and wrap mod 25);
  char column `±d` from the `O` letter.
- Column-wise: same pair column, `d` rows down / up (strict, and
  wrap mod 21). Char-level column moves land on the letter of the
  same target pair, so they duplicate the pair-level letters.
- Diagonal: `(±d rows, ±d pair-cols)` in all four directions
  (strict, and toroidal wrap mod 21 / mod 25).

Strict = out-of-bounds targets are dropped and shown as `·`;
wrap variants are included only to test whether a total (20/20) map
needs an invented wraparound. For each variant: letters, digits and
concatenated pairs at the targets; Base58 validity of each stream
(Base58 excludes `0`, `O`, `I`, `l`); duplicate targets / pairs /
characters; and token fragments of `9vw04` (case-insensitive, since
the grid has no lowercase `v`/`w`).

## Evidence

### Pair-level variants

`n` = in-bounds targets of 20. B58 = Base58-valid chars in
letters / digits / concatenated pairs.

| Variant | n | Letters | Digits | Pairs concatenated | B58 L/D/pairs |
|---|---|---|---|---|---|
| flat pair +d | 20 | `BOMBNLXHJBKJNMMNOJBK` | `90708323530239180042` | `B9O0M7B0N8L3X2H3J5B3K0J2N3M9M1N8O0J0B4K2` | 18/15/33 of 20/20/40 |
| flat pair −d | 20 | `ROZRIUTVYRWYIZZIOYRW` | `40350369043730910182` | `R4O0Z3R5I0U3T6V9Y0R4W3Y7I3Z0Z9I1O0Y1R8W2` | 15/15/30 |
| row +d strict | 17 | `BOMBNLXHJBKJ·MM·O·BK` | `907083235302·91·0·42` | `B9O0M7B0N8L3X2H3J5B3K0J2··M9M1··O0··B4K2` | 15/13/28 of 17/17/34 |
| row −d strict | 18 | `ROZRIUTVYRWYIZZIOY··` | `403503690437309101··` | `R4O0Z3R5I0U3T6V9Y0R4W3Y7I3Z0Z9I1O0Y1····` | 13/13/26 of 18/18/36 |
| row +d wrap25 | 20 | `BOMBNLXHJBKJPMMPOKBK` | `90708323530289170142` | `B9O0M7B0N8L3X2H3J5B3K0J2P8M9M1P7O0K1B4K2` | 18/16/34 |
| row −d wrap25 | 20 | `ROZRIUTVYRWYIZZIOYZV` | `40350369043730910192` | `R4O0Z3R5I0U3T6V9Y0R4W3Y7I3Z0Z9I1O0Y1Z9V2` | 15/15/30 |
| col down d strict | 17 | `ROZRIUTVYRWY·ZZ·OYR·` | `706375327657·36·066·` | `R7O0Z6R3I7U5T3V2Y7R6W5Y7··Z3Z6··O0Y6R6··` | 14/15/29 of 17/17/34 |
| col up d strict | 16 | `·OMB···HJBKJNMMNOJBK` | `·061···0211546590527` | `··O0M6B1······H0J2B1K1J5N4M6M5N9O0J5B2K7` | 14/13/27 of 16/16/32 |
| col down d wrap21 | 20 | `ROZRIUTVYRWYCZZCOYRI` | `70637532765793650668` | `R7O0Z6R3I7U5T3V2Y7R6W5Y7C9Z3Z6C5O0Y6R6I8` | 16/18/34 |
| col up d wrap21 | 20 | `LOMBEACHJBKJNMMNOJBK` | `40617190211546590527` | `L4O0M6B1E7A1C9H0J2B1K1J5N4M6M5N9O0J5B2K7` | 18/17/35 |
| diag down-right strict | 16 | `OOOOOOOOOOOO·OO·O·O·` | `009923293422·90·0·4·` | `O0O0O9O9O2O3O2O9O3O4O2O2··O9O0··O0··O4··` | 0/12/12 of 16/16/32 |
| diag down-left strict | 16 | `ZOWZQECGUZSU·WW·OU··` | `202613295241·22·03··` | `Z2O0W2Z6Q1E3C2G9U5Z2S4U1··W2W2··O0U3····` | 14/14/28 of 16/16/32 |
| diag up-right strict | 13 | `·OKM···PLMQL·KK·O·MQ` | `·077···63854·12·0·66` | `··O0K7M7······P6L3M8Q5L4··K1K2··O0··M6Q6` | 11/11/22 of 13/13/26 |
| diag up-left strict | 14 | `·OOO···OOOOOOOOOOO··` | `·012···26373139702··` | `··O0O1O2······O2O6O3O7O3O1O3O9O7O0O2····` | 0/12/12 of 14/14/28 |
| diag down-right toroidal | 20 | `OOOOOOOOOOOOWOOWOBOV` | `00992329342229000047` | `O0O0O9O9O2O3O2O9O3O4O2O2W2O9O0W0O0B0O4V7` | 4/14/18 |
| diag down-left toroidal | 20 | `ZOWZQECGUZSUJWWJOUYC` | `20261329524122260365` | `Z2O0W2Z6Q1E3C2G9U5Z2S4U1J2W2W2J6O0U3Y6C5` | 18/18/36 |
| diag up-right toroidal | 20 | `XOKMYITPLMQLTKKTOXMQ` | `00777706385461260266` | `X0O0K7M7Y7I7T0P6L3M8Q5L4T6K1K2T6O0X2M6Q6` | 17/16/33 |
| diag up-left toroidal | 20 | `HOOOHHHOOOOOOOOOOORR` | `70123772637313970283` | `H7O0O1O2H3H7H7O2O6O3O7O3O1O3O9O7O0O2R8R3` | 6/18/24 |

### Char-level variants

| Variant | n | Output | B58 | Duplicates |
|---|---|---|---|---|
| flat chars +d from `O` letter | 20 | `1OB10J3711M92BB7O21M` | 17/20 | `1`x5, `B`x3, `O`/`7`/`M`/`2` x2 |
| flat chars −d from `O` letter | 20 | `4OR55Y5344Z42RR0O48Z` | 17/20 | `4`x5, `R`x3, `5`x3, `O`/`Z` x2 |
| flat chars +d from grey digit | 20 | `B01BH2KJMB7MH64H0MB3` | 18/20 | `B`x4, `H`x3, `M`x3, `0`x2 |
| flat chars −d from grey digit | 20 | `O06OW7YZRO2RW46W0RO9` | 14/20 | `O`x4, `W`x3, `0`/`R` x2 |
| row chars +d from `O` letter | 18 | `1OB10J3711M92BB·O·1M` | 15/18 | `1`x5, `B`x3, `O`/`M` x2 |
| row chars −d from `O` letter | 18 | `4OR55Y5344Z42RR0O4··` | 15/18 | `4`x5, `R`x3, `5`x3, `O` x2 |

Flat-char targets alternate parity with `d`: odd `d` lands on the
opposite char type (8 letter-position / 12 digit-position hits from
the `O` anchor, reversed from the digit anchor), so the output mixes
letters and digits with no clean type separation.

### Structural findings (why most variants collapse)

1. **The two `d = 0` grey digits select their own pair in every
   variant** (positions 2 and 17 of 20): both targets are literally
   `O0`. So every pair-level output contains `O` twice in its letters
   and `0` twice in its digits — a hard ceiling of 18/20 Base58-valid
   letters and 18/20 digits, 36/40 concatenated, before anything
   else goes wrong. Only diag down-left toroidal reaches that ceiling
   (36/40); it needs an invented toroidal wrap to do so.
2. **Row-wise = flat where in bounds.** Same-row pair moves are a
   segment of the flat stream; they differ from flat only by losing
   3 (+d) / 2 (−d) targets off the row edge, or by wrap inventions.
   Flat pair and flat char moves are the only variants that are total
   (20/20) with no wraparound rule added.
3. **Column letters duplicate flat letters.** Down `d` rows is
   `+25d` pairs ≡ `−d` in the 26-letter cycle, so column-down letters
   equal flat `−d` letters (where in bounds) and column-up letters
   equal flat `+d` letters. Only the digits differ.
4. **Down-right / up-left diagonals ride the `O` diagonal itself**
   (`+26d` / `−26d` pairs): every in-bounds target is another grey
   `O` pair, letters are all `O` (0% Base58-valid), and the digits
   are just other grey digits re-selected. This is a permutation of
   the map onto itself, not new selection. Down-left is `+24d`
   (letter cycle `−2d`), up-right `−24d` (letter cycle `+2d`).
5. **Letters are a function of `d` alone** in flat and in
   non-wrapped row/column variants (cycle `TUVWYZROBMJKHLXQNPACDEFGIS`, `O` at index 7):
   flat `+d` maps `0,1,2,3,4,5,6,7,9 → O,B,M,J,K,H,L,X,N`; flat `−d`
   maps them to `O,R,Z,Y,W,V,U,T,I`. With grey digit counts
   (`1`x4, `2`/`3`/`9`x3, `0`/`4`x2, `5`/`6`/`7`x1, `8`x0), letter
   duplicates are forced: e.g. flat `+d` letters have `B`x4,
   `M`/`N`/`J`x3, `O`/`K`x2, only 9 distinct letters. The offset
   letter stream therefore carries no information beyond the grey
   digits themselves; only the selected digits are new data.
6. **Duplicates / collisions:** flat, row and column variants have
   zero duplicate targets. Diagonal down-right strict collides on 6
   targets (each hit twice; pairs `O0`/`O9`/`O2` x4), up-left strict
   on 3, toroidal versions similar. Repeated pairs elsewhere are
   incidental (`O0`x2 everywhere from finding 1; `R4`x2, `N8`x2,
   `W2`x3 in down-left, etc.).

### Token fragments and Base58

- No variant — letters, digits, concatenated pairs, or char-level,
  strict or wrapped — contains `9VW04`, `9VW`, `VW0`, `W04` or even
  `VW` (case-insensitive). The longest token fragments anywhere are
  length 2 and isolated: `04` in several digit streams, `9V` once
  (row −d wrap25, across a pair boundary `Z9|V2`), `W0` once each in
  diag down-right toroidal (`W0` pair) and flat chars −d from the
  grey digit. Single token chars are common but at background rates
  (e.g. flat +d digits: `9`x2, `0`x5, `4`x1; letters: no `V`/`W`).
- No output is Base58-clean. Invalid chars are exactly the expected
  ones: `O` (always ≥2, from `d=0`), `I` (flat/row/column `−d`
  family, 3x, from `d=9`), and digit `0` (2–6x). Best scores:
  diag down-left toroidal 36/40, col up wrap21 35/40, row +d wrap25
  and col down wrap21 34/40 — all wrap-dependent. Best no-wrap
  variant: flat pair +d, 33/40.
- Length: every output is 20 chars (letters, digits, or char-level)
  or 40 (pairs) — neither 51/52 (WIF) nor 36 (author mask), so the
  offset reading alone cannot be the whole construction; it would
  need repetition, mirroring, or combination with other colour
  classes, none of which this seat assumes.

## Algorithm spec for CI

Deterministic reproduction + scoring; no keys, no oracle locally.
A CI job implementing this seat should:

1. Load `data/grid.txt`; assert 21 rows x 50 chars; build
   `pairs[r][c] = (grid[r][2c], grid[r][2c+1])`, flat index
   `i = 25r + c`.
2. Assert `O` pairs are exactly `i = 7 + 26k`, k = 0..19, and their
   digits concatenate to `10219675314392290314`.
3. For each variant in {flat-pair, row, column, diag x4} x {+d, −d
   as applicable} x {strict, wrap} and {flat-char, row-char} x
   {anchor letter, anchor digit} x {+d, −d}: compute targets
   `T(k)` from `O` pair `k` and digit `d_k` exactly as in Method
   (strict: `None` if out of bounds; wrap: mod 25 cols / mod 21
   rows / toroidal both; flat: no wrap needed, assert in bounds).
4. Emit per variant: letters, digits, concatenated pairs (or char
   output), `n` in-bounds, Base58-valid counts per stream,
   duplicate targets/pairs/chars, distinct counts, and counts of
   token fragments `9,V,W,0,4,9V,VW,W0,04,9VW,VW0,W04,9VW04`
   (case-insensitive) per stream.
5. Assert the invariants found here: both `d=0` targets are the
   source `O0` pair; row-strict outputs are subsequences of flat
   outputs with `·` holes; column-down/up letters equal flat
   −d/+d letters where in bounds; down-right/up-left strict letters
   are all `O`; no stream contains `VW` or longer token fragment;
   max Base58 score is 36/40 (diag down-left toroidal).
6. Candidate gate: construct **no** candidate from these outputs
   (length and Base58 both fail). Only if a future, separately
   specified extension (e.g. applying the same offset map to the
   `M`/`G`/`N` colour classes, iterating the map, or mirror-doubling)
   yields a 51/52-char Base58-clean string may CI check it against
   the published pubkey oracle, masking any WIF-shaped string in
   logs. That extension is out of scope for this seat.

## Candidates checked

0. No candidate WIF/keys were constructed or tested.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

The grey-digit-as-spatial-offset reading is weak. Flat pair/char
offsets are the only total maps that need no invented wraparound,
but their letter stream is a pure relabelling of the grey digits,
every variant is poisoned by the two self-selecting `O0` pairs
(Base58 ceiling 36/40, reached only with toroidal wrap), strict
row/column/diagonal variants lose 2–7 of 20 targets, the
down-right/up-left diagonals merely re-select grey pairs, and no
output contains even the `VW` fragment of the token or reaches a
WIF/mask length. Nothing here looks like selection of key material;
if the grey digits are a map, the offset-from-`O` geometry tested
here is probably not its coordinate system.

## Next step

In CI, implement the spec above as a regression record, then test
map readings where `d` indexes something other than spatial distance
from the `O` pair (e.g. position within a row/column/colour class,
or order statistics over the whole grid), and any extension to
51/52 chars only as an explicitly specified construction checked
against the oracle in CI with WIF-shaped output masked.
