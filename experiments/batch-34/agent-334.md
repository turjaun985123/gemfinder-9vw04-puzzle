# Agent 334 — Pair-unit layout geometry vs seat-235 machine: crop/continuation

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
Programme: Batch 34 (ROSTER4), artefact provenance. No author contact.
Inputs: PUZZLE.md (21×50, bottom row at edge, may be cropped), seat 235
(pair-unit machine), seat 009 (crop measurements), `data/grid.txt`,
`assets/puzzle.jpg` dimensions. Script: `tools/ci/check_334_geo.py`
(pure stdlib, no PIL, counts/derived geometry only; JPEG SOF dimension
parse + transcription census + archived 009/235 constants). Per laws it
was **not run locally**; coordinator adds it to the batch-34 CI step.
All pixel numbers below are archived 009/235 measurements, not new ones.

## Null first

**H0 (null): no continuation.** The image shows a complete 21-row ×
25-pair element rendered by a layout engine (235: pair origins snapped
to integer px, pitch alternating 44/45, intra-pair step fixed 22.25 px,
residual sd 0.022 px; row pitch ~58 px). The thin line under row 21 is
that element's bottom border, the 12 px black strip below it is page
background in a screenshot/composite, and every spacing irregularity
(44/45 alternation, one 57 px row step) is deterministic layout
rounding. Geometry carries no rows beyond the 21 shown.

Rivals, kept mutually exclusive for pricing:

- **A — screenshot/composite of a complete element** (on a possibly
  larger page, but the element itself is whole): H0, mechanism named.
- **B — exact-fit canvas export**: author exported a canvas designed at
  exactly 1155×1224 for these 21 rows; border + strip are design or
  platform padding. Also H0.
- **C — cropped/clipped longer sequence**: more pairs of the same
  sequence existed beyond row 21 (and/or before row 1). Sub-cases:
  C1 simple crop of a uniform sheet; C2 fixed-height element with
  overflow clipped at its border; C3 continuation in a separate element
  below the bordered one. C1/C2/C3 have very different geometry
  predictions and must not be averaged silently.

## Geometry (archived measurements, arithmetic in CI script)

Image 1155×1224. Element rectangle (5,5,5) background: y 0..1211
(1155×1212), 1 px border at y=1211 spanning full width including
margins, then 12 px pure-black strip y 1212..1223 (009).

Horizontal, pair unit = 44.5 px advance (235):
25 pairs × 44.5 = **1112.5 px advance width**; canvas 1155 leaves
42.5 px total side padding in advance terms (~21.25/side). Ink margins
21 px left, 24 px right (ink x 21..1130). Pair pitches between the 25
pair origins: 12×44 + 12×45 = 1068 px. A 51st column's ink would start
at x≈1133.5 and **fit inside the canvas, yet is absent**; a column
before column 1 would start at x≈−1.25 and be partly visible, yet is
absent (009). Width is exactly designed at 25 pairs — not cropped
mid-sequence horizontally, under any hypothesis.

Vertical, row unit = 57.95 px mean pitch (tops span 1159 px over 20
steps: 19×58 + 1×57, the 57 between rows 17–18; 009/235 agree):
ink height 26 px, top margin 25 px, row-21 ink ends y=1209 (AA 1210),
border y=1211. Predicted row 22 ink top y=1242 — 18 px below the
canvas, 31 px below the border; predicted row 0 ink bottom y=−8.
No partial glyph at any edge. The blank inter-row gap is 32 px
(y 1210..1241); the border sits in its 2nd pixel. A symmetric-padding
canvas (25 px top and bottom) would be 25+1159+26+25 = **1235 px**;
the element is 1212, shortfall 23 px ≈ exactly one padding — i.e.
bottom padding is ~0 while top/left/right padding is ~21–25 px.

Pair-unit dimensions: 44.5 × 57.95 px cell, char advance 22.25 px,
intra-pair ink gap 3.88 px vs inter-pair 4.55 px (235) — the extra
0.67 px is the pair-element boundary. Advance/cap-height ≈ 22.25/26,
consistent with a ~37 px em monospace at 0.6 em advance and ~1.57
line-height. Nothing in the unit dimensions is anomalous or
crop-specific; they identify a layout engine, not a sheet size.

Phase identifiability (new, and it cuts both ways): the 44/45
alternation starts 44,45,… and the single 57 px row step falls between
rows 17–18. If whole pairs/rows had been removed from a larger sheet,
removing an even number preserves the relative phase and removing an
odd number flips it — but the sheet origin (padding fractional part,
absolute row index) is unknown, so **either observed phase is equally
compatible with any removal count. Phase LR = 1 exactly** (control in
CI script). Do not let 339/340 spend phase as crop evidence in either
direction without a tool-default origin from seats 331–338.

Content boundary (auxiliary, not geometry): row 1 starts at `T`, the
first letter of the fixed 26-letter cycle; 525 pairs = 20 cycles + 5,
ending `Y6`, next would be `Z?` (009). Transcription census in CI
script: 21×50, 525 pairs, cycle mismatches 0.

## LR pricing (judgement LRs, labelled; dependence stated)

Observables, with the bottom-edge facts (border, background change,
strip, missing bottom padding) counted **once** as O1 — they are one
event, not four independent ones:

| Obs | P(·\|A) | P(·\|B) | P(·\|C) | Reading |
|---|---|---|---|---|
| O1 border + bg change + 12 px strip + ~0 bottom padding | ~0.7 | ~0.1 | C1 ~0.02, C2 ~0.5, C3 ~0.3; mixture ~0.15 | Screenshot of bordered element predicts it; direct exact export must invent a one-sided border + strip; simple crop must land exactly on an element edge, which is then A, not C1. Only contrived C2 (fixed-height overflow clip) predicts it well. |
| O2 full padding top/left/right, no partial glyphs, col 51 absent though it fits | ~0.9 | ~0.9 | ~0.45 | A vertical crop retaining full width is plausible; landing in the 32/58 px inter-row gap has probability ~0.55 under a random cut, so this is weak, LR ≈ 2. |
| O3 nonstandard dimensions 1155×1224 (element 1155×1212) | ~0.8 | ~0.5 | ~0.8 | Screenshot viewport / content-sized element both arbitrary; exact-fit export slightly less so. LR A:B ≈ 1.6, A:C ≈ 1. |
| O4 pair/row phase | — | — | — | LR = 1 (origin unidentifiable, above). |
| O5 end non-closure (525 not a multiple of 26) | ~0.9 | ~0.9 | ~0.96 | Negligible, LR ≈ 0.94 against H0. Arbitrary designed length is normal. |

Geometry-only combination (O1×O2×O3, dependence-adjusted, O5 included):
**LR H0:C ≈ 5 central, range 3–8. LR A:B ≈ 6 central, range 4–10**
(driven almost entirely by O1's strip/border). Illustrative posteriors
(priors labelled illustrative, not programme weights): prior P(C)=0.30
→ posterior ≈ 0.079 at LR 5; prior 0.50 → ≈ 0.167. Geometry alone
does not kill C; it demotes it to a minority requiring C2/C3 structure.

Auxiliary O6 (content, excluded from the headline LR): row 1 = cycle
start `T`. P(·|A/B) ~0.8; P(·|C, crop row uniform mod 26) = 1/26 ≈
0.038, but P(·|C, author deliberately cropped to a cycle start) ~0.8.
Mixture LR for H0:C from O6 alone ≈ 3–10, collapsing to ~1 under the
deliberate-crop sub-case. Including it at face value would push
H0:C to ~15–50; that number is **not** claimed, because the deliberate
sub-case cannot be priced from geometry and 009 already spent the
observation qualitatively. 340 should carry the geometry LR (3–8) and
note O6 separately, not multiply blindly.

What geometry does **not** imply: a standard taller canvas with whole
rows removed (1235/1293/1525 px symmetric heights match nothing; 009),
a mid-row or mid-column crop (no partial glyphs, col-51 test), or a
larger sheet whose continuation sits in the same element below the
border (the border is the element edge; same-element continuation
requires the C2 overflow-clip mechanism specifically).

## Verdict

**Screenshot/composite of a complete bordered element (A) is the best
geometry reading; exact-fit canvas (B) is second; cropped longer
sequence (C) survives only as fixed-height overflow clip (C2) or
separate-element continuation (C3), not as a simple crop (C1 ≈ dead).**
Pair-unit geometry vs the 235 machine adds two things to 009: the
25-pair width is exact-fit with padding accounted in advance terms
(1112.5 + 42.5 = 1155), and phase is provably non-evidence. The
bottom row touching the edge (PUZZLE.md) is explained by
padding-bottom ≈ 0 + border + page strip, not by a cut through a
sequence. Feed to 339/340: geometry LR H0:C = 5 (3–8), A:B = 6 (4–10),
judgement LRs, O6 separate. No construction-weight movement claimed
here; that is 340's table.

## Falsifiers / reopening triggers

- A pre-X original or larger image showing rows beyond 21, the same
  element taller, or a source/DOM/tool file with >21 rows or a
  fixed-height overflow-hidden container → C confirmed, A/B dead.
- A parameter-bearing author statement naming row count, crop, or tool
  (intake per batch 31; no contact from this seat).
- Tool identification (331–338) showing the candidate tool's default
  is an internal rule after every N rows / section separator → border
  becomes C3-compatible, O1 reprices.
- Platform evidence that X adds a 12 px black strip and border-like
  line → moves A→B, does not revive C.
- Tool-default origin/padding exact in CSS px + DPR from 331–338 →
  phase becomes identifiable and O4 must be repriced (parity of removed
  pairs/rows testable).
- Conversely, a tool whose default element is bottom-bordered with
  padding-bottom 0 at these unit dimensions → A strengthened, C2's
  contrivance cost rises.

## Candidates / hits

0 generated, 0 checked. Hits: 0. NOT SOLVED.

## Next

Coordinator: add `tools/ci/check_334_geo.py` to batch-34 CI; green ⇒
dimension/transcription/arithmetic assertions stand, red ⇒ report
counts to seat 340 before reinterpretation. No further geometry seats
on the distributed image; reopen only on a falsifier above.
