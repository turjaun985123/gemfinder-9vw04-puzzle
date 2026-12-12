# Agent 275 — Grid as QR/barcode-like matrix readings (Batch 28)

Status: **NOT SOLVED. Candidates checked by this seat: 0 (CI pending).
Hits: 0.** Cumulative programme at seat start: 270 seats, hits 0
(batch-27 README). Deliverables: this file +
`tools/ci/check_275_enc.py` (written, syntax-checked, **not run
locally**; CI only, counts/hits only). No shared edits, no commit,
no author contact.

**Verdict up front: a literal QR / Data Matrix / Aztec / stacked-
barcode reading is structurally implausible before any decoding —
wrong aspect, no quiet zone, no finder squares, glyphs instead of
modules, bottom row cropped at the image edge, and byte capacity at
any 21–25-module size far below a 52-char WIF. The only version
worth oracle checks is the nonstandard one: the 21×25 pair matrix
(525 cells) binarized and read as a raw bit matrix / 1D barcode.
That is pre-registered below, capped, with mandatory controls. If
CI returns struct_signals=0 and hits=0, this lane closes; reopen
only on a finder/format signal beating controls or a new author
hint naming scanning/barcodes (none of the 31 hint records does).**

## 1. Hypothesis

H1 (literal symbology): the grid *is* a QR-like code — some
binarization of the cells yields a standard 2D symbology whose
payload is the WIF/key. H2 (raw matrix): no standard symbology, but
the author laid key bits into the matrix (colour/digit/letter
classes as bits) readable by a matrix traversal (row/column/
boustrophedon/spiral/QR-zigzag, optionally QR-masked) or a 1D
barcode collapse (run lengths, column bars). H0: neither; the matrix
shape is just typesetting (25 pairs/row) and any bit reading is
noise. H1 is tested structurally (finder/timing vs controls), H2 by
capped oracle checks, H0 is the default both must beat.

## 2. Method (pre-registered, frozen in the script)

**Binarizations, pair-level 21×25 (12):** special_MGNO, blue_MG,
lavender_N, grey_O (colour classes), digit_odd, digit_ge5,
digit_prime, digit_zero, letter_vowel, letter_le_M, cycle_idx_odd,
pair_sum_odd. Char-level 21×50 (structural leg only): char_is_digit,
char_special, char_digit_ge5.

**Leg A — structural QR audit (no oracle).** Every 21×21 crop of
each binarization in both orientations (pair bins: 10 crops each;
char bins: 60 each) scored against the three 7×7 QR finder patterns
(/147) and the two timing strips (/10), best polarity. Control:
20 density-preserving bit-shuffles per binarization, identical
scoring. **Signal rule, frozen:** real finder ≥ 125/147 **and**
> control max + 0.10. Timing alone is never signal (see §3).
Format-info BCH and Reed–Solomon are deliberately *not* attempted:
they are moot unless finder/timing first beat controls, and a
follow-up seat owns them if that ever happens. Structural evals:
(12×10 + 3×60) × 21 = **6,300 ≤ 10,000 cap**.

**Leg B — raw payload (oracle via programme harness).** Per side:
12 bins × 8 dihedral transforms × [5 traversals (row, column,
boustrophedon-rows, boustrophedon-columns, spiral) + QR zigzag
2-column strips skipping column 6 × (unmasked + QR masks 0–7)]
= 1,344 bitstreams × 4 scalar lanes (first-256-bits BE, first-256
LE, sha256 of packed bytes, sha256 of bitstring) = 5,376 offers;
barcode lanes: row/column run-length strings × sha256/sha256d
(384) + column-collapse any/majority/all bitstrings × sha256 (288).
**Total 6,048 offers/side, 12,096 ≤ 20,000 cap** (asserted in
script before any oracle work; harness dedupes, so checked ≤
offers). **Control (mandatory):** identical pipeline on the 525
pairs shuffled (seed 275001) — same marginals, destroyed geometry.
A control hit means pipeline bug, not signal. Counts/hits only;
hit handling is the harness's sealed protocol (bare HIT /
RELATION_HIT, candidate never printed).

Excluded by design, stated so the null is scoped honestly: mask
applied to all cells (no function modules identified to exempt);
zigzag always skips column 6 (QR-authentic; all-bits readings are
covered by the other traversals); no byte-window sliding over the
bitstream, no RS/error correction, no Code39/128 symbol decoding
(the grid text itself is already the alphanumeric payload there),
no image-pixel module sampling (seat 274 owns stego/pixels).

## 3. Evidence

- **Dimensions.** Pair matrix 21×25, char matrix 21×50. QR is
  square: V1 = 21×21, V2 = 25×25 — the grid is V1's height × V2's
  width, matching neither. Data Matrix rectangular sizes are even-
  dimensioned (8×18 … 16×48); Aztec square sizes step 15/19/23/27
  (compact) — 21 and 25×21 fit none; rMQR heights cap at 17;
  Micro QR caps at 17×17. A 21×21 or 25×25 code could only be a
  *crop* of the grid, and the bottom row sits cropped at the image
  edge with no margin (PUZZLE.md) — a code whose last row is cut
  off by the screenshot is not a code the author expected scanned.
- **No symbology furniture.** Black background, coloured glyphs,
  no quiet zone, no finder squares, no alignment pattern. Every
  standard symbology needs the solver to first invent a
  binarization of *characters* — no hint suggests this. Of 31 hint
  records (HINTS.md): rainbow table, BSGS/Shanks, mirror, skip
  cipher, grey-as-map, spelling, BINGO — nothing about scanning,
  QR, or barcodes. Batch-27 surface check found no new operational
  item either.
- **Capacity.** QR V1 byte capacity is 17 bytes (L) / 14 (M); V2
  32/26 — all far below a 51/52-char WIF or 32-byte key as text.
  H1 cannot carry the stated target format even if the geometry
  fit. Only H2's raw 525 bits (≥ 256-bit scalar, ≥ 416-bit WIF
  text) has room, which is why H2 gets the oracle budget.
- **Letter/colour bins are periodic, not data.** Letter at pair
  index *i* is CYCLE[*i* mod 26] with 0/525 mismatches (batch-01);
  colour is a pure function of letter. So special/blue/lavender/
  grey/vowel/alpha/cycle-parity matrices are fixed tilings of
  position — they cannot encode a key beyond phase, and any
  finder-like score they produce is a tiling artefact. Densities
  confirm the mismatch with QR's ~50% modules: special 80/525
  (15%), blue 40/525, N and O 20/525 each. Only digit bins
  (odd/ge5/prime/zero, pair_sum_odd) can carry payload entropy;
  they are also the bins whose density is QR-plausible. The
  control comparison in Leg A is what separates tiling artefacts
  from structure — hence mandatory, hence the +0.10 margin.
- **Timing trap.** Char-level alternation (letter,digit,letter,…)
  makes char_is_digit a perfect alternating-column pattern: it
  will score timing strips near-perfectly by construction. That is
  typesetting, not a timing pattern — pre-registered as non-signal
  so CI output cannot be misread as a QR find.
- **Programme context.** Batches 21–27 all closed hits 0: MITM
  solver ready but ungated (21), fragment census (22), grey
  residual 9 cells null (23), generator models rejected (24),
  key-first and puzzle-first both strained, null leads (25–26),
  public surface null (27). Nothing there points at a matrix
  symbology; this seat is encoding-zoo completeness (batch 28),
  priced accordingly — one capped script, no grind.

## 4. Candidates

Pre-registered offers (CI will report generated/duplicates/
truncated/checked per family; checked ≤ offers after dedupe):

| Family | Offers |
|---|---:|
| real_matrix (1,344 bitstreams × 4 lanes) | 5,376 |
| real_barcode (run-lengths + collapse) | 672 |
| control_matrix (shuffled pairs) | 5,376 |
| control_barcode (shuffled pairs) | 672 |
| **Total** | **12,096 ≤ 20,000 cap** |

Plus Leg A: 6,300 structural crop evals ≤ 10,000 cap, 0 oracle
candidates. No candidate string/scalar is printed anywhere.

## 5. Hits

**0 claimed.** This seat ran nothing locally; hits are whatever CI
reports for `check_275_enc.py`. Expected under H0: struct_signals=0,
hits=0, relation_hits=0, control families null at the same rates.
Any HIT/RELATION_HIT follows the sealed protocol — stop, report to
owner in chat only, never commit key material.

## 6. Verdict

Pending CI, the analytic verdict is already: **H1 (literal QR /
Data Matrix / Aztec / stacked barcode) — dead on geometry,
furniture, crop, and capacity; Leg A exists to make that a measured
null against controls rather than an assertion. H2 (raw bit-matrix
/ barcode-collapse reading) — implausible a priori (no hint, letter
bins provably periodic, colour bins at 4–15% density) but cheaply
and completely testable in the frozen enumeration; a CI null closes
it as enumerated.** Neither outcome moves the K/P/N weights
materially: this lane was never load-bearing for any construction
story (batches 25–26), so seat 280 should book it as a capped null,
not as evidence against key-first or puzzle-first.

## 7. Next

1. Coordinator: wire `tools/ci/check_275_enc.py` into CI, report
   struct_signals + per-family counts/hits verbatim; remove the
   step after green per programme convention.
2. If struct_signals ≥ 1 (not expected): do **not** decode ad hoc —
   next seat pre-registers format-info BCH check + RS decode for
   that binarization/crop only, with the same controls.
3. If null (expected): batch-28 synthesis (280) folds this as
   "matrix symbology closed as enumerated"; reopen triggers are
   only a new author hint naming scanning/barcodes or a structural
   signal from another seat's binarization outside the 15 frozen
   here. Byte-window sliding / RS variants stay unopened — no
   mechanism, no budget.
