# Agent 003 — Letter-order sequence from T: period/structure

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.

## Hypothesis

The letter layer is one fixed 26-letter permutation repeated without
interruption across all 525 letter positions (21 rows x 25 letter/digit
pairs), starting at `T` in row 1, pair 1 — i.e. the row breaks are pure
wrapping of a single cyclic sequence, with no per-row restart, deviation,
repeat, or omission. The question was whether that permutation is merely
a rotation of the alphabet.

## Method

- Read `README.md`, `PUZZLE.md`, `HINTS.md`, `data/puzzle.json`.
- Read `assets/puzzle.jpg` (1155x1224) visually in full, then cropped it
  with PIL into three overlapping horizontal strips in `/tmp`
  (rows 1-7, 8-14, 15-21) at 2x and transcribed the letter of every
  letter/digit pair in each row, ignoring digits.
- Coordinates below: row 1-21 top to bottom, pair 1-25 left to right;
  the letter of pair *p* is at character column `2p-1` of the 50-char row.
- `O` vs `0`: the letter `O` is the unslashed glyph in a grey pair
  (per PUZZLE.md, `O` pairs are grey); the digit `0` is slashed. This
  resolves e.g. row 20 pair 1 = `O1`, row 17 pair 24 = `O0`,
  row 18 pair 25 = `O3`. Alternation (letter at every odd column)
  confirms the reading at every such position.
- Checked the transcription against a single cyclic order, and did the
  period/phase arithmetic directly. No builds, tests, or grinding.

## Evidence

### Exact letter order

Reading row 1 (25 letters) plus the first letter of row 2 gives the full
cycle, and every subsequent row is a contiguous window of it:

```
TUVWYZROBMJKHLXQNPACDEFGIS
```

Indices (0-based): T0 U1 V2 W3 Y4 Z5 R6 O7 B8 M9 J10 K11 H12 L13 X14
Q15 N16 P17 A18 C19 D20 E21 F22 G23 I24 S25, then back to T.

- All 26 letters appear exactly once in the cycle: no repeats, no
  missing letters (sorted cycle = `ABCDEFGHIJKLMNOPQRSTUVWXYZ`).
- It is **not** a rotation of the alphabet. The rotation from T would be
  `TUVWXYZABCDEFGHIJKLMNOPQRS`; the actual order matches it only at
  indices 0-3 (`TUVW`), 8 (`B`), and 25 (`S`). First deviation is at
  index 4: `Y` where rotation predicts `X` — `X` is deferred to index 14
  (after `L`). Likewise `B` sits at index 8 (after `O`), so the
  alphabetic run near the end reads `ACDEFG` with `B` missing from it.
- Alphabetical-successor adjacencies in the cycle are only 10 of 26:
  T->U, U->V, V->W, Y->Z, J->K, C->D, D->E, E->F, F->G, and S->T
  (wrap). The other 16 steps are jumps (W->Y, Z->R, R->O, O->B, B->M,
  M->J, K->H, H->L, L->X, X->Q, Q->N, N->P, P->A, A->C, G->I, I->S).
  So the order is a genuine permutation with a few alphabetic runs
  (`TUVW`, `YZ`, `JK`, `CDEFG`), not a shifted alphabet.

### No deviations, no row-boundary effect

All 21 transcribed rows match the cycle exactly, including across every
row boundary: each row ends with the letter immediately preceding the
next row's first letter in the cycle (e.g. row 1 ends `I`, row 2 starts
`S`; row 20 ends `Z`, row 21 starts `R`). There are no deviation
coordinates to report — 525/525 letter positions fit.

Row letter strings (25 each), start index in cycle, end letter:

| Row | Letters | Start (index) | End |
|---|---|---|---|
| 1 | TUVWYZROBMJKHLXQNPACDEFGI | T (0) | I |
| 2 | STUVWYZROBMJKHLXQNPACDEFG | S (25) | G |
| 3 | ISTUVWYZROBMJKHLXQNPACDEF | I (24) | F |
| 4 | GISTUVWYZROBMJKHLXQNPACDE | G (23) | E |
| 5 | FGISTUVWYZROBMJKHLXQNPACD | F (22) | D |
| 6 | EFGISTUVWYZROBMJKHLXQNPAC | E (21) | C |
| 7 | DEFGISTUVWYZROBMJKHLXQNPA | D (20) | A |
| 8 | CDEFGISTUVWYZROBMJKHLXQNP | C (19) | P |
| 9 | ACDEFGISTUVWYZROBMJKHLXQN | A (18) | N |
| 10 | PACDEFGISTUVWYZROBMJKHLXQ | P (17) | Q |
| 11 | NPACDEFGISTUVWYZROBMJKHLX | N (16) | X |
| 12 | QNPACDEFGISTUVWYZROBMJKHL | Q (15) | L |
| 13 | XQNPACDEFGISTUVWYZROBMJKH | X (14) | H |
| 14 | LXQNPACDEFGISTUVWYZROBMJK | L (13) | K |
| 15 | HLXQNPACDEFGISTUVWYZROBMJ | H (12) | J |
| 16 | KHLXQNPACDEFGISTUVWYZROBM | K (11) | M |
| 17 | JKHLXQNPACDEFGISTUVWYZROB | J (10) | B |
| 18 | MJKHLXQNPACDEFGISTUVWYZRO | M (9) | O |
| 19 | BMJKHLXQNPACDEFGISTUVWYZR | B (8) | R |
| 20 | OBMJKHLXQNPACDEFGISTUVWYZ | O (7) | Z |
| 21 | ROBMJKHLXQNPACDEFGISTUVWY | R (6) | Y |

### Period and phase

- Letter positions: 525 = 20 x 26 + 5. So the visible grid is 20 full
  cycles plus the first 5 letters (`TUVWY`) of the 21st. Counts:
  `T,U,V,W,Y` occur 21 times each; the other 21 letters 20 times each
  (5x21 + 21x20 = 525).
- Minimal period of the letter layer: 26 letter positions = 26 pairs =
  52 characters. Because a row holds 25 pairs, each row starts one step
  *earlier* in the cycle than the row above (25 = -1 mod 26); row *r*
  start index = `-(r-1) mod 26`. No two visible rows share a phase.
- Full realignment needs lcm(25,26) = 650 letter positions = 26 rows:
  a hypothetical row 27 would start at `T` again, identical in letters
  to row 1.
- Consequences of the geometry: reading straight down any pair column,
  letters step *backwards* through the cycle (T,S,I,G,F,... in pair
  column 1); reading down-right diagonally (next row, next pair) the
  letter is constant, since 25+1 = 26 = one full period.

### Continuation before row 1 and after row 21

If the sequence extends past the picture (PUZZLE.md notes the bottom row
sits at the image edge, so a cropped longer sequence is possible):

- Immediately before row 1 pair 1 (`T`): `S`, preceded by
  `...C D E F G I S | T...`. A full hypothetical row 0 of 25 pairs
  directly above row 1 would read `UVWYZROBMJKHLXQNPACDEFGIS`
  (indices 1-25), ending in `S`.
- Immediately after row 21 pair 25 (`Y`, index 4): `Z R O B M ...`.
  A hypothetical row 22 would read `ZROBMJKHLXQNPACDEFGISTUVW`
  (indices 5-25 then 0-3), and row starts would continue
  Z, Y, W, V, U, T for rows 22-27.
- Note the asymmetry: row 1 starts exactly at cycle index 0 (`T`), so
  the visible grid begins at a cycle boundary, but ends mid-cycle
  (index 4, `Y`). Whether `T` is the true start of the underlying
  sequence or a crop that happens to land on a boundary cannot be
  decided from the letter layer alone.

### V and W (token `9vw04`)

- `V` is index 2 and `W` is index 3 of the order: adjacent, `V->W`,
  preceded by `U` and followed by `Y` (not `X`). The token's lowercase
  `v` immediately followed by `w` preserves exactly this adjacency and
  direction; the grid itself is uppercase only, so case is not
  explained by the letter layer.
- Each occurs 21 times (both are in the extra partial cycle).
  First occurrence: row 1, pair 3 (`V`, char column 5) and pair 4
  (`W`, char column 7). Last occurrence: row 21, pair 23 (`V`) and
  pair 24 (`W`), followed by the final `Y` at pair 25.
- In global 0-based letter numbering, `V` sits at positions
  n = 2 mod 26 and `W` at n = 3 mod 26.

## Candidates checked

0. This seat produced no key candidates; no oracle calls.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

The letter layer is fully determined and carries no per-position
information beyond its phase: one fixed permutation
`TUVWYZROBMJKHLXQNPACDEFGIS`, period 26 pairs, wrapped at 25 pairs per
row with zero deviations in 525 positions, starting exactly at a cycle
boundary (`T`) and ending mid-cycle (`Y`). It is not an alphabet
rotation. Whatever encodes the key must therefore live in the digit
layer, the colours, the choice of this permutation itself, the phase/
crop offset, or some combination — the letters alone are a fixed
scaffold. The `vw` adjacency in the token matches the `V->W` adjacency
at indices 2-3 of the order.

## Next step

For other seats: treat the order string above as ground truth for any
skip-cipher, column/diagonal, or phase arithmetic (down-right diagonals
are letter-constant; columns run the cycle backwards). Open questions
this seat hands over: (1) what generates this permutation — keyword,
keyboard geometry, or something else (note the alphabetic runs `TUVW`,
`CDEFG` and displaced `X` and `B`); (2) whether the digit layer has its
own period/phase relative to this 26-cycle; (3) whether the `T` start
is a true origin or a crop point, which matters if the sequence is
meant to be extended before row 1 or after row 21.
