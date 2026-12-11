# Agent 054 — Grey digit pairs as coordinates

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.

## Hypothesis

The 2026-12-11 author hint says the grey numbers are "a map. They
tell you which characters to take, and in what order"
(`sources/gemfinderofx-2026-12-11.md`). Grey = the 20 `O` pairs,
digits in reading order `10219675314392290314` (agent 008). This seat
tests the most literal map reading: group the grey digits into
two-digit numbers and use each number as a coordinate / index into
the 21x50 grid (`data/grid.txt`, 1,050 chars, 525 letter+digit
pairs), taking the character(s) found there, in grey order.

Primary grouping: `10 21 96 75 31 43 92 29 03 14`.
Other groupings tested: offset-by-one cyclic
(`02 19 67 53 14 39 22 90 31 41`), each pair reversed
(`01 12 69 57 13 34 29 92 30 41`), whole string reversed then paired
(`41 30 92 29 34 13 57 69 12 01`), overlapping pairs (19 values),
triples (`102 196 753 143 922 903`, remainder `14`), quadruples, and
single digits alternating row/column.

## Method

Pure arithmetic over `data/grid.txt` as transcribed (21 rows x 50
chars verified). No oracle check, no candidate WIF constructed, no
builds/tests run in this seat; a CI spec is given below instead.
Coordinates are 0-based unless stated; `.` marks an invalid cell.
For a pair value `v = 10a + b` the readings computed were:

- tens/ones: `(row, charcol) = (a, b)` and swapped `(b, a)`;
  `(a, paircol=b)` taking the pair's letter or its digit; 1-based
  versions of each; mirrored versions (`row -> 20-row`,
  `col -> 49-col`, per the mirror hint).
- whole value as one coordinate: `v` as row (limit 21), char column
  (50), pair column (25); then forced-valid forms `row=v mod 21`
  with `charcol=v mod 50` / `paircol=v mod 25`, `divmod(v,50)`,
  `divmod(v,25)`, `divmod(v,21)`, and 1-based `((v-1) mod 21,
  (v-1) mod 50)`.
- flat index: char index `v` (= `10a+b`), `v-1`, `10v`, `10v+b`,
  `11v`, `100b+a`, mirrored `1049-v`, cumulative sums.
- pair index: pair `v`, `v-1`, `5v`, `10v mod 525`, mirrored
  `524-v`, cumulative sums — taking both chars, letters only, or
  digits only.
- single digits: alternating row/column non-overlapping (identical
  to tens/ones), overlapping `(d_i, d_{i+1})` and swapped (19
  cells), digit-as-row with column = position, digit-as-column /
  pair-column with row = position.

Every output was scanned for token fragments of `9VW04` (uppercase;
the grid has no lowercase, so literal `9vw04` is impossible from grid
chars alone) and for Base58-invalid chars (`0`, `O`, `I`).

## Evidence

### Validity: the whole pair cannot be a row or column

| `v` used as | 0-based valid | 1-based valid | Invalid values |
|---|---|---|---|
| row (<21 / 1..21) | 3/10 (`10,03,14`) | 4/10 (+`21`) | `96,75,43,92,29` (+`31`) |
| char column (<50) | 7/10 | 7/10 | `96,75,92` — all > 50 |
| pair column (<25) | 4/10 | 4/10 | `96,75,31,43,92,29` |
| flat char index (<1050) | 10/10 | 10/10 | — |
| pair index (<525) | 10/10 | 10/10 | — |

So "pair = row" and "pair = column" are dead without a mod/divmod
rescue, and mod readings are valid by construction, so their
validity is no evidence for them. Mod also collides:
`v mod 21 = 10,0,12,12,10,1,8,8,3,14` (three repeats) and
`v mod 25 = 10,21,21,0,6,18,17,4,3,14`.

Tens/ones is the only coordinate reading that is naturally in
range: rows and cols are single digits, so all 10 cells land in the
top-left 10x10 block — but only 0-based. 1-based fails twice
(`10` -> column 0, `03` -> row 0), giving 8/10. If tens/ones is the
map, it is a 0-based map that never leaves rows/cols 0-9 of a
21x50 grid, which wastes most of the grid.

Flat/pair index readings are range-clean but confined: char index
`v` stays in the first 100 chars (rows 1-2), pair index `v` in the
first 100 pairs (rows 1-4). Only scaled forms (`10v`, `5v`) spread
over the whole grid, and the scale factor is invented, not hinted.

### Outputs (primary grouping)

Tens/ones and single-digit alternating:

| Reading | Output |
|---|---|
| `(a,b)` row/col 0-based | `S1D324A43U` |
| `(b,a)` swapped | `9T464S4AG6` |
| `(a, paircol=b)` letter | `SSGIISCOWW` |
| `(a, paircol=b)` digit | `0942875223` |
| `(b, paircol=a)` letter | `UUWVVUOCGG` |
| `(a,b)` 1-based | `.S4FII2W.3` (8/10 valid) |
| mirror `(20-a, 49-b)` | `9R2MOO4VW2` |
| mirror `(20-b, 49-a)` | `Y5RRY4V43B` |
| row-mirror only / col-mirror only | `O2A157N54M` / `3F2QEC1AG2` |
| overlapping `(d_i,d_{i+1})` (19) | `SU13D7302U42AS4P32U` |
| overlapping swapped (19) | `9IT64F6346S14SA0G46` |
| digit=row, col=position (20) | `S9S4C9F6U3U7G5Z9B9B6` |
| digit=col, row=position (20) | `9SS21I7376A11XL8J22M` |
| digit=paircol letter, row=position (20) | `USTIZUUIEADAGQXDJHMK` |

Mod / divmod:

| Reading | Output |
|---|---|
| `row=v%21, charcol=v%50` | `E2K528L68C` |
| `row=v%21, paircol=v%25` letter / digit | `TEMXFPMFTT` / `8653118668` |
| `row=v%21, charcol=v%25` | `E23XCB5D8C` |
| `divmod(v,50)` (= flat `v`, see below) | `Z2F356D13O` |
| `divmod(v,25)` paircol letter | `JEAGZPXWWX` |
| `divmod(v,21)` | `ZSVWY1TW3O` |
| 1-based mod `((v-1)%21,(v-1)%50)` | `2N1URE9OS2` |
| mirror of mod reading | `7D7YSJ8IR1` |

Flat index / pair index:

| Reading | Output |
|---|---|
| flat char `v` | `Z2F356D13O` (ends in `O`) |
| flat char `v-1` | `0J2KQE7XU4` |
| flat char `10v` (letters only, even idx) | `IUHKSOAQQA` (has `I`,`O`) |
| flat char `10v+b` | `I9Q601C18D` |
| flat char `11v` | `W0.325H58S` (9/10; `11*96=1056` out of range) |
| flat char `100b+a` | `9S139F1MD2` |
| flat mirrored `1049-v` | `4D4CQM7NW5` |
| flat cumulative sum of `v` | `Z54G3BV5AS` |
| pair `v`, both chars (20) | `J2E6A2G2Z2P1X7W3W2X1` |
| pair `v`, letters / digits | `JEAGZPXWWX` / `2622217321` |
| pair `v-1`, both chars (20) | `M6D3P0F5Y6N9L1V9V8L3` |
| pair `5v`, both chars (20) | `I1U9H0K0S0O3A0Q4Q5A1` (6 Base58-invalid) |
| pair `10v mod 525` (20) | `F6V7C1P6I3X0Z3Y7Y6J2` |
| pair mirrored `524-v` (20) | `D3M3H4O3S3L6N6U1U3N5` |
| pair cumulative sum (20) | `J2Z2G3D4S6N1Y7O9J1I0` |

Other groupings (headline readings):

| Grouping | Flat char | Pair both chars | `(a,b)` | mod21/50 |
|---|---|---|---|---|
| offset-by-one cyclic | `U604O9KC53` | `V8C9Q8U0X1L2F2H2Z2Q4` | `U370U2SP26` | `S981C5JX20` |
| each pair reversed | `9R494P1DQ3` | `U3H0P6Z3L3B4W3X7Y6Q4` | `9T464S4AG6` | `0D542Y6LR0` |
| string reversed, paired | `3QD1P494R9` | `Q4Y6X7W3B4L3Z3P6H0U3` | `6GA4S464T9` | `0RL6Y245D0` |
| overlapping (19) | `ZU26F0345O69DK1C35O` | `J2V8E6C9A2Q8G2U0Z2X1P1L2X7F2W3H2W2Z2X1` | `SU13D7302U42AS4P32U` | `ES29K8512C85LJ6X82C` |
| triples (6) | `SD34C6` | 3/6 valid (`753,922,903` > 525); mod525: `I0X4D8L3O9X4` | — | `MN61A3` |
| quadruples mod1050 (5) | `5430U` | mod525: `V7P6I7A1V2` | — | — |

### Token fragments and shape

- No output contains `9VW`, `VW0`, `W04`, or `9VW04`. Isolated
  2-char fragments only: `VW` in mirror tens/ones (`9R2MOO4VW2`)
  and in `divmod(v,21)` (`ZSVWY1TW3O`); `9V` in pair `v-1`
  (`...L1V9V8L3` — note `V9V`, not `9VW`); `04` in offset flat
  (`U604O9KC53`). The grid itself contains no adjacent `VW` and no
  adjacent `04` anywhere in the flat 1,050 chars, so these fragments
  are artefacts of non-adjacent picks; with ~38 outputs scanned, a
  few 2-char hits are expected by chance and none extends to 3
  chars. The mirror `VW` is the only fragment produced by a
  hint-motivated transform (mirror), but it sits inside
  `9R2MOO4VW2` with two Base58-invalid `O`s and no `04` after it.
- Lengths are wrong for a WIF: 10 chars per pair reading, 20 when
  both pair chars are taken, 19-20 for single-digit readings —
  never 36 (author mask) or 51/52 (real WIF). Any coordinate map
  needs repetition/mirroring/doubling (e.g. tens/ones + its mirror
  = 20 chars; pair-index + reversed = 40) to reach WIF length, and
  no doubling rule is hinted.
- Base58 shape is poor: most outputs contain `0`/`O`/`I`
  (e.g. flat `v` ends `...13O`, `10v` has `I` and `O`, pair `5v`
  has six invalid chars). The cleanest, pair `v` both chars
  (`J2E6A2G2Z2P1X7W3W2X1`), is Base58-valid but is a strict
  letter/digit alternation with no `9`, no `V`, no `04` — nothing
  token-like. No output is WIF-shaped, so nothing here needed
  masking; had any 51/52-char Base58-shaped string appeared it
  would be reported masked only.

## Candidates checked

0. No candidate WIF/keys were constructed and no oracle check was
run in this seat (per tasking).

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Grey pairs as literal coordinates do not produce anything
token-like. Whole-pair row/column readings are invalid on their
face (`96, 75, 92 > 50`; 6-7 of 10 values exceed the row count).
The surviving readings are all either confined (tens/ones to the
top-left 10x10, flat `v` to rows 1-2, pair `v` to rows 1-4),
rescued by an unhinted mod/scale, or both — and every output is
10-20 chars with at most an isolated 2-char token fragment. If the
grey digits are a map, this seat's evidence says the map is
probably not "pair = grid coordinate/index" in any of these direct
forms; the digits more plausibly index something else (a cycle,
another colour class, a skip interval sequence, positions in a
derived string) or act per-digit rather than per-pair.

## Next step

CI spec (for the integrator; not run here): add a deterministic
test that (1) asserts `data/grid.txt` is 21x50 and the grey digit
string equals `10219675314392290314`; (2) recomputes every reading
in the tables above from first principles and asserts equality with
the golden outputs recorded here, including validity counts
(row 3/10 0-based, charcol 7/10, paircol 4/10, flat/pair 10/10,
tens/ones 1-based 8/10); (3) asserts no reading contains `9VW`,
`VW0`, `W04`, or `9VW04`, and that flat grid text contains no `VW`
or `04`; (4) if any future variant yields a 51/52-char
Base58-shaped string, prints it masked (first/last 4 chars only)
and routes it to the oracle seat — never commits it in clear.
Follow-up seats should test grey digits indexing non-grid targets
(alphabet cycle positions, other colour classes' digits, skip
intervals) rather than more grid-coordinate variants.
