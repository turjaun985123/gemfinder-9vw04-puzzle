# Agent 235 — Image-editor / manual-placement fingerprints

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.

## Hypothesis

If the grid in `assets/puzzle.jpg` (1155x1224) was assembled by hand in an
image editor — glyphs or pairs dragged into place, colours picked per
element, maybe individual glyphs pasted/replaced — the pixels should show
it: placement jitter, baseline drift, rotation/scale variance, uneven
spacing, shade variation, brush/edge artefacts. If instead it was rendered
as text by a layout engine or drawn programmatically, spacing/alignment/
colour will be machine-regular and carry no extra per-glyph data. Prior
seats established the colour rule (002: colour is a pure function of the
pair's letter, 525/525), the bottom border line + black strip (009), and
the JPEG fingerprint (010: progressive, 4:2:0, custom DQT identical across
all four assets = downstream X re-encode; Apple Display P3 ICC on this file
only). This seat measures the placement/rendering fingerprints themselves.

## Method

Local reading/measurement only (PIL + NumPy; no tests, no candidates):
`experiments/batch-24/check_235_gen.py` (counts only) reproduces every
number below from `assets/puzzle.jpg` + `data/grid.txt`. Intensity-weighted
glyph centroids for all 1,050 cells, char-corrected (each character's mean
centroid offset subtracted, so glyph shape does not masquerade as jitter);
threshold-60 bounding boxes; per-cell core colour (median of top-decile
luminance pixels); white-edge channel analysis; same-character template
patch comparison split by pair parity.

## Evidence

### Spacing: the pair is the layout unit, snapped to integer pixels

- Letter->digit centre step: mean **22.250 px, sd 0.025**, range
  22.200..22.296 (25 steps). Digit->next-letter step: mean 22.250 but
  **sd 0.492**, alternating **21.75, 22.74, 21.74, 22.77, ...** (24 steps).
- So pair origins sit on an integer-pixel grid with pair pitch alternating
  44/45 px (mean 44.5), while inside the pair the digit sits at a fixed
  fractional offset (+22.25) from the snapped origin. A single continuous
  text run at advance 22.25 would give both steps constant; per-character
  grid cells would snap every character. Neither matches. What matches:
  each **pair is a separate layout element** (HTML table/grid cell, editor
  text element, or programmatic draw-pair-at-`round(x)`) whose x is rounded
  to a device pixel, with monospace text rendered inside it.
- Fit quality: single-pitch model residual sd 0.247 px (the ++-- parity
  pattern); pitch + column-mod-4 model residual **sd 0.022 px, max 0.042**.
  Per-row mean x residual sd **0.006 px**. There is no hand jitter: a human
  dragging 525 pairs would leave residuals orders of magnitude larger.
- Ink gaps agree: letter->digit mean 3.88 px (9/525 zero-gap, all wide
  `W`/`K` ink touching the following digit at threshold 60 — glyphs filling
  their advance, not overlap errors); digit->letter mean 4.55 px, min 1,
  0/504 zero-gap. The extra ~0.67 px between pairs is the pair-element
  boundary, not a typed space (advance arithmetic above leaves no room
  for one).

### Alignment: no drift, no rotation, no scale variance

- Row centre steps: 58.0 px for 19 of 20 steps; one **57.0 px step between
  rows 17 and 18**, then 58 again — cumulative rounding of a ~57.96 px
  pitch (or a slight rescale), not a missing/extra row (cf. 009).
- Baseline slope per row: -0.0011..+0.0006 px/col, i.e. max drift
  **0.057 px across the full 50 columns**. Rows are level; nothing was
  pasted at a slight angle.
- Glyph height equals its per-character mode in **1030/1050** cells
  (exceptions are threshold/neighbour effects: grey `O`, `Q`-tail bleed).
  Letter modes: flat-top letters 26 px, round/overshoot letters
  (`C G J S U`) 27 px, `Q` 29 px (tail below baseline). One font size,
  everywhere; no glyph is scaled differently.

### Colour: flat fills, no gradient, no per-element shade

Core-colour means (JPEG-degraded, cf. 002's medians): white
(250.0, 249.9, 250.0) n=445, pink (225.6, 135.0, 231.9) n=445, blue
(171.8, 200.4, 239.9) n=80, lavender (202.0, 198.9, 241.0) n=40, grey
(126.5, 126.4, 126.6) n=40. Per-cell median sd is 0.8–3.2 per channel
(largest in R/B of chromatic classes = 4:2:0 chroma bleed), and max
|correlation| of any channel with row or column is 0.046 (white), 0.067
(pink), <=0.16 for the small classes — no gradient, vignette, or
position-dependent shade code. Background is flat (5,5,5) (79.3% of pixels
below luminance 20, median exactly (5,5,5)); the y=1211 line averages
(50.3, 48.8, 52.2) and the strip below it is pure (0,0,0) — the element
border + page background composite already identified by 009, i.e. a
screenshot/export of a rendered element, not a painted canvas.

### Font / render artefacts

- Monospace advance 22.25 px against 26 px cap height (advance/cap
  ~0.86, consistent with a ~37 px em monospace face, regular weight,
  ~3 px stroke). Features in enlarged crop: slashed `0` vs plain `O`,
  barred `I`, flagged+footed `1`, open `4`, crossbar-less `7`, `Q` tail
  below baseline, `J` with top bar. Consistent with an Apple-platform
  monospace (Menlo/SF Mono class, matching the Display P3 ICC of 010);
  exact face not proven and not claimed.
- Anti-aliasing is greyscale, not LCD subpixel: 36,792 white-edge pixels
  have channel-spread median **0**, mean 2.37; mean R-B is -0.040 on left
  edges vs +0.050 on right edges (no colour fringe asymmetry). Edge
  transitions span ~2–3 px. Either greyscale AA at render, a rescale, or
  the X re-encode washed out any subpixel fringe — in any case no
  editor-brush edges.
- Template repeatability: same character+colour patches differ by mean
  absolute error **6.32** (same pair parity, n=7,375) vs **25.86**
  (different pair parity, n=7,589) — the parity split is the half-pixel
  phase difference of snapped pair origins, and the 6.32 floor is JPEG
  phase + neighbour chroma bleed. No two glyphs are identical pasted
  bitmaps (MAE never ~0), and no glyph is a replaced outlier:
  template-to-median MAE median 3.74, p99 6.11, max 7.43 (row 18, col 42,
  pink `8`) — a smooth tail, no discontinuity.

## Candidates checked

0. This seat generated and verified no key candidates.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

**Not hand-placed.** Every fingerprint points the same way: the grid was
rendered as 525 pair-elements (or drawn pair-by-pair) by a layout/rendering
engine, snapped to integer device pixels horizontally (44/45 px alternating
pair pitch, fixed +22.25 intra-pair offset) and vertically (58 px rows, one
57 px rounding step), in one monospace face at one size, with five flat
fill colours, greyscale anti-aliasing, on a flat #050505 element with a
1 px bottom border, then lossily re-encoded downstream (010). Residual
jitter is <=0.04 px — two orders of magnitude below manual placement.

Consequences: (1) spacing, alignment, colour shade, and font rendering
carry **no per-glyph information** beyond the already-known pair grouping
and colour rule — the 44/45 alternation and the single 57 px row step are
deterministic layout rounding (parity/position), not a code; do not spend
seats decoding them. (2) The pair being the rendering unit independently
supports the pair as the semantic unit of the puzzle (colour already said
so). (3) Whoever made it had a programmatic/layout pipeline (web page,
table, or script), which fits a generated grid rather than 525 manual
editor operations — but the pixels cannot distinguish HTML-table vs
script-drawn vs editor text-elements, and no exact font or source colour
hex can be recovered through the re-encode.

## Next step

None on image forensics: placement/colour/font channels are closed as data
sources. If provenance ever matters, the only open item is the pre-X source
dimensions (009) — it would not change any grid reading.
