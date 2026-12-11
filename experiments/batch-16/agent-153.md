# Agent 153 — Dihedral D4 readings of the grid as grey-map pools/orders

Status: NOT SOLVED. Candidates checked: 0 at writing (CI pending —
coordinator wires `tools/ci/check_153_mirror.py` into the batch-16
push; no local run, per workspace law). Hits: 0.
Programme state per coordinator context: 150/200, hits 0.
Sources read: `README.md`, `PUZZLE.md`, `HINTS.md`,
`agents/ROSTER2.md` (batch 16 = seats 151–160; batches 11–12
canonical semantics), `data/grid.txt`, `tools/ci/harness.py`,
`experiments/batch-13/agent-130.md` (traversal-order cell, §2.4/§3.5),
`tools/ci/check_121_scan.py` (E1–E3 / control conventions).

## 1. Hypothesis

The 2026-12-11 hint says the grey numbers are a map — "which
characters to take, and in what order" — and the 2025-01-04 hint
says to look in the mirror. Seat 151 tests the literal mirror
readings (row-reversed, column-reversed, both). This seat tests the
full dihedral group D4: all 8 transforms of the grid as the pool /
traversal order over which the grey map (cursor-advance and
next-matching scan) operates. If the intended reading is "turn the
page" or "read down the columns" rather than left-to-right, one of
the dimension-swapping transforms is where it lives. Prior is
honestly weak for rotations/transposes — no author hint says
"rotate" — but agent-130 ranked traversal-order scans as a real
untested cell, the enumeration is tiny, and closing all 8 transforms
in one pre-registered pass stops later seats re-proposing them one
at a time.

## 2. Geometry, verified from `data/grid.txt`

- Char-grid: **21 rows × 50 chars = 1,050 cells** (alternating
  letter, digit).
- Pair-grid: **21 rows × 25 pairs = 525 pairs** (pair = letter+digit,
  the colour unit). Letters follow the 26-cycle
  `TUVWYZROBMJKHLXQNPACDEFGIS` in reading order (asserted in CI).
  So the coordinator's "525 pairs, 21 rows × 25 pairs" is exact.
- D4 is the symmetry group of a square; this grid is a non-square
  rectangle. Identity, rot180, flipH, flipV keep the rectangle's
  shape; **rot90, rot270, transpose, anti-transpose are not
  symmetries of the rectangle** — they are bijections onto the
  transposed rectangle. No padding, no cropping; every transform
  preserves all 525 pairs / 1,050 chars (asserted, with group
  identities rot90⁴ = transpose² = anti² = flipH² = flipV² = id and
  rot180 = flipH∘flipV, in the script's geometry self-test).

| Transform | Pair-grid dims | Char-grid dims | Reading order = |
|---|---|---|---|
| identity | 21×25 | 21×50 | rows top-down, left-to-right (baseline) |
| rot90 (CW) | 25×21 | 50×21 | original columns bottom-up, left-to-right |
| rot180 | 21×25 | 21×50 | rows bottom-up, right-to-left |
| rot270 (CW) | 25×21 | 50×21 | original columns top-down, right-to-left |
| flipH (mirror L–R) | 21×25 | 21×50 | rows top-down, right-to-left |
| flipV (mirror T–B) | 21×25 | 21×50 | rows bottom-up, left-to-right |
| transpose (main diag) | 25×21 | 50×21 | original columns top-down, left-to-right |
| anti-transpose | 25×21 | 50×21 | original columns bottom-up, right-to-left |

Reading order is row-major over the transformed grid in all cases.
Cell maps `(r,c) →` are stated in the script docstring.

**Pair-grid vs char-grid are different operations.** Pair transforms
move whole pairs: letter–digit adjacency and orientation always
survive. Char transforms move single chars: flipH/rot180 reverse
within-pair order (digit before letter), and the
rotations/transposes break pair adjacency entirely — transformed
rows are original columns, which are all-letter (even columns) or
all-digit (odd columns), so char rows alternate all-letter /
all-digit. Both geometries are run because "mirror the picture"
(the author's image shows the whole grid on both faces) acts on
chars, while "the map names pairs" acts on pairs; neither reading
subsumes the other.

## 3. Overlap with seat 151 — declared, deduped by family split

- `identity` = batches 11–13 baseline reading order.
- `flipV` = row-order reversed — **seat 151 territory**.
- `flipH` = column-order reversed — **seat 151 territory** (exact at
  pair level; char-level flipH additionally reverses within pairs,
  so the char stream differs from pair column-reversal).
- `rot180` = both reversed — **seat 151 territory** (same char-level
  caveat).

These four run in families suffixed `_overlap`, for completeness and
as an internal comparison, and **must not be counted as new
transform coverage**. Cross-seat duplication against seat 151's
script cannot be deduped from inside this script, so the coordinator
must not double-count `_overlap` offers in batch totals. The novel
transforms — rot90, rot270, transpose, anti-transpose — run in
`_novel` families. Exact duplicate scalars *within* this script
(e.g. char-scan identity extract = pair-scan identity extract, since
the letter preceding a matched digit char is that pair's letter) are
deduped by the harness and reported as `duplicates`, never as new
checks; a per-source distinct-extract census (counts only) is
printed before the grind.

## 4. Pre-registered enumeration (fixed before any run)

Sources (identical pipeline, counts separate, never merged):
`real` = grey O digits `10219675314392290314` (asserted against the
grid); controls `control_M`, `control_G`, `control_N` = that
letter's pair digits in original reading order (20 each);
`control_shuffled` = grey digits shuffled with seed `20261211`
(batches 11–12 convention). **Source digit sequences always come
from the original grid; only the pool/order is transformed** — the
grey map is the fixed instruction, the reading geometry is the
variable.

Per source, per transform, 15 extracts:

- Pair-grid pool (transformed pair list, reading order):
  cursor over letters × {digit values, chunk values} × base {0,1}
  (20 / 10 chars); cursor over pairs × {digit, chunk} × base {0,1}
  (40 / 20 chars); next-matching scan (pair digit = sought digit,
  continuous forward, wrap, pointer past match) taking letter
  (20 chars) and taking pair (40 chars).
- Char-grid pool (transformed char stream, reading order):
  cursor over chars × {digit, chunk} × base {0,1} (20 / 10 chars);
  next-matching scan (char = sought digit char, continuous forward,
  wrap) taking the preceding char, wrapping at stream start
  (20 chars).

Cursor semantics are the batches 11–12 canonical ones (start at
pool index 0, advance by `v + base` mod pool length, take element).
Digit values = 20 source digits in order; chunk values = the 10
two-digit chunks. Scan uses the 20 digits once — natural length
only, no cycling to 36/52. Extracts are used as-is: no T2–T4 case
transforms, no extract reversal (seat 152 territory), no sorted
digit order (closed for identity in batches 11–12; not the variable
here). No literal-WIF lane: extracts are 10/20/40 chars, never
51/52.

Encodings E1–E3, canonical: E1 `sha256(extract)`; E2
`sha256(mask-frame)` (first 6 of extract tiled + `9vw04` + extract
tiled/truncated to 20 + `9vw04` = 36 chars); E3
`sha256(sha256(extract))`.

**Counts:** 15 extracts × 8 transforms × 3 encodings = 360 offers
per source (180 `_novel` + 180 `_overlap`); 5 sources = **1,800
offers** (real 360, controls 1,440; novel 900, overlap 900).
Hard cap **20,000** oracle checks, harness-enforced; `truncated`
must be 0 in CI — if it is not, the seat is invalid as
pre-registered, not silently re-capped. Checked ≤ 1,800 after
harness dedupe. Output counts/hits only; no candidate strings,
scalars, or keys ever printed. On a hit the harness stops with a
bare `HIT`; report only that a hit exists, without key material,
and reproduce privately from the deterministic generation order
documented in the script.

## 5. How the result must be read

- A hit in a `_novel` family would be the first evidence that
  reading geometry (turn/columns), not just mirror reversal, is
  load-bearing — and would still need oracle confirmation per
  README law 2 before any claim.
- A hit only in `_overlap` belongs to seat 151's cell as much as
  this one; credit/coverage must be reconciled by the coordinator,
  not double-claimed.
- Null everywhere (the expected outcome) closes D4-as-pool/order for
  cursor (digit+chunk, base 0/1) and next-matching scan (letter/
  pair/preceding-char takes) under E1–E3, at natural lengths, for
  both geometries. It does **not** close: D4 pools under other
  predicates (match-count, bucket, skip-count — agent-130's ranked
  list), longer scan continuations, T2–T4/mirrored extracts over
  D4 pools, or seat 152's mirror-doubling of picks.
- Controls are the separation test: real and control families run
  the identical pipeline, so any future "signal" claim from this
  enumeration must beat M/G/N/shuffled, not merely exist.

## Candidates checked

0 at writing. Pre-registered: 1,800 encoding offers (360 real,
1,440 controls; 900 novel-transform, 900 overlap-transform),
cap 20,000, truncated expected 0. CI verdict pending.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

The D4 cell is now exactly specified instead of hand-waved:
non-square geometry handled explicitly (21×25 pairs / 21×50 chars,
swapping to 25×21 / 50×21 under rot90/rot270/transposes, all cells
preserved), pair-grid and char-grid readings distinguished
(including the all-letter/all-digit row structure char transposes
create), and the four transforms that coincide with seat 151 /
baseline territory declared and split into `_overlap` families so
only rot90, rot270, and the two transposes count as new coverage.
1,800 pre-registered offers under E1–E3 with M/G/N/shuffled
controls, cap 20,000, counts/hits only. Nothing here is evidence of
a solve; it is a bounded, dedupe-honest test of whether reading
geometry is the missing axis, awaiting CI.

## Next

1. Coordinator: wire `check_153_mirror.py` into batch-16 CI (one
   push per batch), report the verdict and per-family counts
   (`_novel` vs `_overlap` separately), and reconcile any
   `_overlap` duplication against seat 151 before adding to batch
   totals.
2. If null: D4-as-pool/order is closed for the semantics in §5;
   seat 160 (mirror synthesis) should cite the `_novel` counts, not
   the 1,800 headline.
3. If a hit: stop, report existence only, no key material anywhere.
