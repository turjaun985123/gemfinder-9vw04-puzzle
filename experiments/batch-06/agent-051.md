# Agent 051 — Grey digit as index into its own row

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.

## Hypothesis

Per the 2026-12-11 author hint ("Those grey numbers aren't shift
instructions — they're a map. They tell you which characters to take,
and in what order", `sources/gemfinderofx-2026-12-11.md`), each grey
`O` pair's digit `d` is a column index into that pair's own row:
take the character (or pair) at column `d` of the same row, in
reading order over the 20 `O` pairs (pair indices `7 + 26k`, digits
`10219675314392290314`, Agent 008). Grey-as-Caesar is dead per the
hint and is not revisited. If this seat's reading is right, one of
the indexing conventions below should yield a readable string, a
`9vw04`/token fragment, or at least a Base58-plausible charset.

## Method

Grid from `data/grid.txt` (21 rows x 50 chars = 25 letter+digit
pairs per row). The 20 `O` pairs are at rows
1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21 (row 19 has
none), pair columns 8,9,...,25,1,2, digits `10219675314392290314`.
Every combination of the following axes was computed (18 outputs of
20 chars each; analysis arithmetic only, no oracle check):

- **Unit**: character column (1-50) vs pair column (1-25). A pair
  selection yields 2 chars, so to keep the 20-char readout the pair
  variants take the pair's letter only (`-L`) or digit only (`-D`);
  the full 40-char pair concatenations were also checked for token
  fragments (below).
- **Base**: 0-based (`col0 = d` from the left, `col0 = 49-d` /
  `pair0 = 24-d` from the right) vs 1-based (column `d`, i.e.
  `col0 = d-1`; `d`-th from the right). Two digits are `0` (rows 2
  and 17), which is invalid under pure 1-based indexing; those
  positions are shown as `?`, and a repaired variant `0=10` (digit
  `0` means the 10th column, the usual human-map convention) is
  computed alongside. Deleting the `?`s instead gives an 18-char
  string, noted where relevant.
- **Direction**: from left vs from right vs mirror. Mirror is not a
  distinct output family here: indexing `d` from the left of the
  character-reversed row is exactly `C-R0`; indexing `d` from the
  left of the pair-order-reversed row (pair internals kept) is
  exactly `P-R0-L` / `P-R0-D`; indexing pairs in the
  character-reversed row swaps the letter/digit slots, giving the
  same two strings exchanged. All three mirror readings were
  computed and coincide with the from-right variants, so they are
  not double-counted. Reversed outputs and mirror-doubled
  (`out + reverse(out)`, 40 chars) were also scanned for token
  fragments.

Each output was checked for: charset, letter/digit composition,
case-insensitive token fragments (`9vw04`, `9vwo4`, `9vw`, `vw0`,
`9v`, `vw`, `w0`, `04`, and single chars `9 v w 0 4`), token as a
subsequence, Base58 legality, and readability (vowels/words).

## Evidence

Selected columns (1-based, in `O` reading order; `-` = invalid
`d=0` under pure 1-based). Pair variants use the same numbers read
as pair columns for the left family, and the pair lists for the
right family:

```
left  0-based : 2,1,3,2,10,7,8,6,4,2,5,4,10,3,3,10,1,4,2,5
left  1-based : 1,-,2,1,9,6,7,5,3,1,4,3,9,2,2,9,-,3,1,4   (0=10: - -> 10)
char right 0  : 49,50,48,49,41,44,43,45,47,49,46,47,41,48,48,41,50,47,49,46
char right 1  : 50,-,49,50,42,45,44,46,48,50,47,48,42,49,49,42,-,48,50,47 (0=10: - -> 41)
pair right 0  : 24,25,23,24,16,19,18,20,22,24,21,22,16,23,23,16,25,22,24,21
pair right 1  : 25,-,24,25,17,20,19,21,23,25,22,23,17,24,24,17,-,23,25,22 (0=10: - -> 16)
```

### Character-column variants (20 chars)

| Variant | Output | Charset | L/D/? | Token chars present |
|---|---|---|---|---|
| C-L0 | `9SS21I7376A11XL8J21B` | `1236789ABIJLSX` (14) | 8/12/0 | `9`x1 |
| C-L1 | `T?1GT3GECP0NA40Q?JO4` | `0134?ACEGJNOPQT` (15) | 12/6/2 | `0`x2 `4`x2 |
| C-L1(0=10) | `T31GT3GECP0NA40Q5JO4` | `01345ACEGJNOPQT` (15) | 12/8/0 | `0`x2 `4`x2 |
| C-R0 (=mirror) | `I39EN8QQQQ5HB31Z9RZ2` | `123589BEHINQRZ` (14) | 12/8/0 | `9`x2 |
| C-R1 | `7?F88P5137L43KJ3?79W` | `1345789?FJKLPW` (14) | 6/12/2 | `W`,`9`,`4` x1 |
| C-R1(0=10) | `7CF88P5137L43KJ3Y79W` | `1345789CFJKLPWY` (15) | 8/12/0 | `W`,`9`,`4` x1 |

### Pair-column variants, letter taken (20 chars, all uppercase)

| Variant | Output | Charset | Vowels | Token chars present |
|---|---|---|---|---|
| P-L0-L | `USTIZUUIEADAGQXDJHBJ` | `ABDEGHIJQSTUXZ` (14) | 8 | none |
| P-L1-L | `T?SGYTTGDPCPFXLC?KOM` | `?CDFGKLMOPSTXY` (14) | 1 | none |
| P-L1(0=10)-L | `TBSGYTTGDPCPFXLCCKOM` | `BCDFGKLMOPSTXY` (14) | 1 | none |
| P-R0-L (=mirror) | `GGDDKLKHLXJJWMBTBYYT` | `BDGHJKLMTWXY` (12) | 0 | `W`x1 |
| P-R1-L | `I?EEHXHLXQKKYJMU?ZZU` | `?EHIJKLMQUXYZ` (13) | 5 | none |
| P-R1(0=10)-L | `IXEEHXHLXQKKYJMUSZZU` | `EHIJKLMQSUXYZ` (13) | 5 | none |

### Pair-column variants, digit taken (20 chars, all digits)

| Variant | Output | Charset | Token chars present |
|---|---|---|---|
| P-L0-D | `30786382016291261441` | `012346789` (9) | `9`x1 `0`x2 `4`x2 |
| P-L1-D | `9?92856546387853?113` | `123456789?` (10) | `9`x2 `4`x1 |
| P-L1(0=10)-D | `94928565463878534113` | `123456789` (9) | `9`x2 `4`x3 |
| P-R0-D (=mirror) | `83730313413269449150` | `0123456789` (10) | `9`x2 `0`x2 `4`x3 |
| P-R1-D | `7?98318907011318?493` | `0134789?` (8) | `9`x3 `0`x2 `4`x1 |
| P-R1(0=10)-D | `70983189070113185493` | `01345789` (8) | `9`x3 `0`x3 `4`x1 |

Full 40-char pair concatenations (letter+digit per selection):
P-L0 `U3S0T7I8Z6U3U8I2E0A1D6A2G9Q1X2D6J1H4B4J1`,
P-L1(0=10) `T9B4S9G2Y8T5T6G5D4P6C3P8F7X8L5C3C4K1O1M3`,
P-R0 `G8G3D7D3K0L3K1H3L4X1J3J2W6M9B4T4B9Y1Y5T0`,
P-R1(0=10) `I7X0E9E8H3X1H8L9X0Q7K0K1Y1J3M1U8S5Z4Z9U3`.

### Findings

- **No token fragment anywhere.** No forward output (18x20 chars,
  plus the four 40-char pair strings) contains even a 2-char token
  bigram case-insensitively: zero occurrences of `9V`, `VW`, `W0`,
  or `04`, let alone `9VW04`/`9VWO4`. `9vw04` is not a subsequence
  of any output or its reverse. The only token bigram in any
  derived string is `04` in the *reverse* of C-L1 / C-L1(0=10)
  (from their forward `40`), and hence in their mirror-doubles —
  a single reversed bigram in 2 of 18 variants is not a signal.
  Structurally, letter-only outputs can never contain `9/0/4` and
  digit-only outputs can never contain `V/W`, so only the 6 char
  variants and 4 pair strings could have shown the token at all;
  none shows even a bigram. No output contains lowercase (the grid
  has none), so literal `9vw04` is impossible in this family.
- **Nothing readable.** Every output is gibberish. The most
  vowel-rich, P-L0-L `USTIZUUIEADAGQXDJHBJ` (8/20 vowels), still
  has clusters `QX DJ HBJ` and no word; P-R0-L has zero vowels;
  C-R0 has a `QQQQ` run (the `Q` column at the right edge). No
  output resembles English, a name, or a pronounceable code.
- **Length/charset vs WIF.** All outputs are 20 chars (18 if `?`
  positions are skipped; 40 mirror-doubled) — none is 51/52-char
  WIF-shaped, so nothing needed masking. Most contain Base58-illegal
  `0`, `O`, or `I`; only C-R1(0=10), P-R0-L, and P-L1(0=10)-D are
  fully Base58-legal, and at 20 chars they are not WIF candidates.
- **`d=0` breaks pure 1-based.** Two of 20 digits are `0`; a human
  "column d" map with 1-based columns has no column 0. The family
  only closes under 0-based indexing or the `0=10` repair, neither
  of which produces anything above.
- **Edge-strip only.** `d` in 0-9 means left variants only ever
  sample char columns 1-10 (pairs 1-5) or pair columns 1-10, and
  right variants only the last 10 chars / last 10 pairs. The middle
  of every row (pairs 11-15 from the left) is unreachable, and the
  selected letter is largely forced by the fixed letter cycle at
  that edge column — the readout mostly re-encodes row phase, not
  payload. Char-variant letter/digit type is also forced by digit
  parity (even `d` -> letter, odd `d` -> digit from the left;
  inverted from the right), giving the observed 8/12 and 12/8
  splits with no freedom.
- **Self-selection coincidences are trivial.** The only selections
  landing on the `O` pair itself are at row 20 (O at pair column 1,
  `d=1`: P-L1 selects itself, C-L0/C-L1 hit its digit/letter) and
  row 21 (C-L1 hits its digit). No fixed-point pattern.

## Exact algorithm spec (for CI pinning)

```python
grid = [line.strip() for line in open("data/grid.txt") if line.strip()]
assert len(grid) == 21 and all(len(r) == 50 for r in grid)
pairs = [[(r[2*i], r[2*i+1]) for i in range(25)] for r in grid]
Os = [(ri, pi, int(grid[ri][2*pi+1]))
      for ri in range(21) for pi in range(25)
      if grid[ri][2*pi] == "O"]          # 20 entries, reading order
assert "".join(str(d) for _, _, d in Os) == "10219675314392290314"

def take(fn):  # fn(ri, pi, d) -> char or None (None -> "?")
    return "".join(fn(ri, pi, d) or "?" for ri, pi, d in Os)

ten = lambda d: 10 if d == 0 else d
variants = {
  "C-L0":        take(lambda ri, pi, d: grid[ri][d]),
  "C-L1":        take(lambda ri, pi, d: None if d == 0 else grid[ri][d-1]),
  "C-L1(0=10)":  take(lambda ri, pi, d: grid[ri][ten(d)-1]),
  "C-R0":        take(lambda ri, pi, d: grid[ri][49-d]),
  "C-R1":        take(lambda ri, pi, d: None if d == 0 else grid[ri][50-d]),
  "C-R1(0=10)":  take(lambda ri, pi, d: grid[ri][50-ten(d)]),
  # pair variants: index s in {0=letter, 1=digit} appended as -L/-D
  #   P-L0-s:      pairs[ri][d][s]
  #   P-L1-s:      None if d == 0 else pairs[ri][d-1][s]
  #   P-L1(0=10)-s: pairs[ri][ten(d)-1][s]
  #   P-R0-s:      pairs[ri][24-d][s]
  #   P-R1-s:      None if d == 0 else pairs[ri][25-d][s]
  #   P-R1(0=10)-s: pairs[ri][25-ten(d)][s]
}
# mirror readings equal C-R0, P-R0-L, P-R0-D (see Method).
# Expected outputs: the 18 strings in the Evidence tables.
# Assert: no output (forward, reversed, mirror-doubled, or the
# 40-char pair concatenations) contains 9V/VW/W0/04 case-insensitively
# in the forward direction; all lengths are 20 (18 with "?" removed).
```

## Candidates checked

0. No candidate was checked against the oracle
(`tools/verify.py`) locally or otherwise; no output is 51/52-char
Base58 WIF-shaped, so no masking was required.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Dead as a direct readout. "Grey digit = absolute column in its own
row" fails under every convention (char/pair, 0/1-based, left/
right/mirror, `0=10` repair): 18 outputs, all 20-char gibberish,
zero token bigrams, no readability, pure 1-based invalidated by the
two `0` digits, and the reachable set is only an edge strip of each
row whose letters are cycle-forced. This does not rule out the grey
digits indexing something else (offset from the `O` pair, global
pair stream, alphabet cycle, another row/colour class) or feeding a
further transform, but as a standalone same-row column map it
produces nothing a puzzle author would plant. If the map is
same-row at all, it is not absolute-column.

## Next step

Coordinator may pin the 18 outputs above in CI as a regression
record for this dead family. Sibling seats should test the
non-absolute readings this seat excludes: `d` as offset from the
`O` pair within the row/pair stream, `d` indexing the next/previous
row, and `d` combined with the `O` pair's own column (e.g.
column +/- d) — those reach the row middle that absolute indexing
cannot.
