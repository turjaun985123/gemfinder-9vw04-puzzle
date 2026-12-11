# Agent 188 — Grid generation reconstruction: tool / process

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
Programme context: 180/200 seats, hits 0 (batch-18 README).

**Headline: the grid was almost certainly produced in two programmatic
stages — (1) a script or formula system generated the pair stream, and
(2) a monospace text/cell renderer coloured it by letter class, then
the result was cropped/exported, plausibly through an Apple device.
It was not hand-typed, not hand-coloured in an image editor, and not
an AI-generated image. A spreadsheet with conditional formatting is
the main rival to a script+HTML/canvas/terminal renderer; the pixels
cannot separate those two. Raw LLM/human digit invention is unlikely
given the digit fingerprint; AI-*written code* is indistinguishable
from author-written code and remains entirely plausible.**

Sources: `PUZZLE.md`, `HINTS.md`, `data/grid.txt`, batch-15 README +
agent-150 (digit fingerprint: composite generator, letter cycle,
colour = f(letter)), batch-17 README + agent-169 (image-census method),
agent-005 (pair census / cycle), agent-010 (JPEG/ICC/stego census).
Local work: visual inspection of `assets/puzzle.jpg` plus an in-memory
pixel census (geometry/colour counts only; no candidates, no grind).
The census is encoded for CI in `tools/ci/check_188_gridgen.py`
(written, syntax-checked, **not run locally**; 0 candidates, glyph
census rows 1–20 = 1,000 cells).

## 1. Rendering evidence (measured this seat)

- **Canvas**: 1155×1224. Bright-ink bbox x 21–1135, y 25–1211;
  margins L/R/T/B ≈ 21/19/25/12 px. No UI, prompt, gridlines, or
  window chrome: a canvas sized/cropped to the text block, not a raw
  full-screen screenshot.
- **Rows**: exactly 21 ink bands, cap height 29 px (27–29 by row),
  pitch 58 px in 19/20 steps (one 57). Line-height ≈ 2× cap height
  ≈ 1.45× a ~40 px font — a code-editor/HTML `line-height`, or a
  script's chosen y-step, or a spreadsheet row height. Not a word
  processor's default single spacing for this font size.
- **Monospace / cell grid** (the key measurement): rows 1–20 each
  split into exactly 50 glyph components. Fitting glyph centres to
  an arithmetic progression gives advance **22.25 px/char**, residual
  SD **0.50 px**, max 2.18 px; ink-start residual SD 0.85 px. Per-
  character ink-start offset from the fitted grid is a constant
  bearing per glyph (SD ≈ 0.3 px; e.g. W −2.1, E/F/I/L +1.8/+1.9,
  most letters ≈ 0). That is a monospace font (or equal-width cells),
  *not* proportional text: apparent advance variation (20–24 px) is
  bearing variation inside fixed cells. Row ink span is 1106–1109 px
  in every row because 50 cells × 22.25 px is fixed, not because of
  justification.
- **Font character**: coding-style monospace — I with top/bottom bars
  (ink 14 px in a 22.25 px cell), slashed zero (18 px), `1` with flag
  and full base (18 px), Q tail below baseline, G spur, open `4`,
  straight-diagonal `7`, J top bar. Advance/cap-height = 22.25/29 =
  0.77, narrower than SF Mono/Menlo/Consolas at native metrics
  (~0.80–0.86), so either a narrow mono (Iosevka/Ubuntu Mono class),
  a ~0.9 horizontal scale in export, or cap height inflated ~1 px by
  JPEG. Font not identified to a named face; see prediction P4.
- **Colour = f(letter class, role), exact**: default letter white
  (core ≈ 254,254,254), default digit pink (cell-mean RGB ≈
  208,129,214; core ≈ 232,133,240), M/G pair blue (≈ 162,187,221),
  N pair lavender (≈ 191,189,225), O pair grey (≈ 120,120,120),
  background #050505 (agent-010: mode (5,5,5), 38.3%). Per-class SD
  of cell-mean colour is 1–4 RGB units — JPEG noise around five
  flat pastel colours, no gradient, no per-glyph variation, no
  anti-aliasing surprises. Blue and lavender are close (Δ ≈ 30,0,5):
  a hand-picked palette in code/CSS, not a standard ANSI-16 terminal
  palette and not syntax highlighting (no highlighter colours M/G
  pairs blue, N lavender, O grey while splitting every other pair
  white/pink — that rule is the author's, implemented deliberately).
- **Bottom strip**: below y ≈ 1212 the field goes pure black (0,0,0)
  vs #050505 elsewhere (corners: top (5,5,5), bottom (0,0,0)).
  Consistent with a crop that includes ~12 px of black beyond the
  app/canvas background, or a canvas taller than its content.
  PUZZLE.md's "thin line at the image edge" is this boundary, not a
  22nd row: no ink below y 1211. A cropped longer sequence would
  still show the next row's tops within 58 px pitch; the 12 px strip
  cannot hide a row, and 21×50 = 525 with 20 grey picks matching the
  mask-middle length argues the grid is complete as designed.
- **Container**: agent-010 — X-pipeline re-encode (identical DQT/
  scan script across hint images), no EXIF/COM, but a stock **Apple
  Display P3 ICC profile** survived, unique to `puzzle.jpg`. The
  source image passed through an Apple device/app (screenshot, Photos
  export, or Apple-side creation) before upload. It does not prove
  creation on Apple hardware; transfer + screenshot/crop on an iPhone
  is enough.

## 2. Sequence-generation evidence (from batch 15, applied)

- Letter stream is an exact 26-cycle
  `TUVWYZROBMJKHLXQNPACDEFGIS` repeated, wrapping across rows
  (agent-005, 0/525 mismatches). A fixed permutation string in code
  (`letters = "TUVW…"`) or a shuffled alphabet frozen once; nobody
  maintains that cycle by hand over 525 pairs without error, and an
  LLM emitting it raw across 21 rows would be expected to slip.
- Row length 25 pairs (50 chars) against a 26-cycle shifts phase by
  −1 per row. If columns were the design unit, 26 pairs/row would
  align letters vertically. 25/21 instead reads as: generate a
  continuous stream, wrap at 50 chars to fit a ~1155 px canvas,
  stop at 21 rows. **Stream order is primary; columns are a wrap
  artefact** — extraction semantics that need column alignment carry
  this process prior against them.
- Digit fingerprint (agent-150): no equal digits at lags 1–3,
  +1 step 6 vs −1 28, ±3/±4 share 62.6%, gap clock ~9.5, P-arc.
  Every single-mechanism class is dead; a composite
  PRNG + asymmetric postprocess fits but is underdetermined.
  Process reading: *someone's code enforced constraints* — e.g.
  rejection against recent digits plus a step/distance preference —
  or a formula system did. The author-plausible story batch 15
  lacked ("why weight +1 down 5×?") is supplied by a common coding
  pattern: pick the next digit at a *distance* from the previous
  (e.g. `choice([d for d in range(10) if abs(d-prev) >= 2 and
  d not in recent])`, or `prev + choice([2,3,3,4,-2,-3,-3,-4]) mod
  10`-style steps). Distance-based rules suppress small |steps|
  and, with mod-10 wrap at the edges, break +1/−1 symmetry in the
  observed direction. This is a *shape* of code, not an identified
  pipeline; it does not revive a seed search (agent-150 §5 stands:
  digits are already known exactly; generator ID adds no key bits
  absent a seed = key-material link).
- Colour classes M/G (blue), N (lavender), O (grey) are a lookup
  table in whatever generated the rendering. The 2026-12-11 grey-map
  hint confirms O was deliberate from the start. M/G sharing a colour
  and N having its own are therefore also deliberate categories —
  decoys, controls, or secondary maps — not rendering accidents.
  Why those four letters is unanswered by process evidence; nothing
  in the palette/geometry encodes a reason.

## 3. Tool/process ranking (subjective weights, rendering + sequence)

| Process | Weight | For | Against |
|---|---|---|---|
| Script (JS/Python) → HTML/CSS spans, canvas, PIL, or terminal ANSI → screenshot/export (Apple stage) | ~55% | Exact cycle, colour dict, mono grid, pitch, pastel hex palette, #050505 bg, tight crop; digit constraints are natural code | P3 ICC needs an Apple step if script ran on Windows/Linux; font narrower than stock mono metrics |
| Spreadsheet (Excel/Sheets/Numbers) → conditional formatting, mono font, gridlines off, cropped screenshot | ~15% | Equal cells fit geometry exactly; colour = f(letter) is literally a conditional-format rule; digit formulas can enforce lag bans; Numbers on Apple explains P3 | Default letter-white/digit-pink split needs letter/digit in separate cells with a rule referencing the neighbour cell; row height 58 / col 22.25 and #050505 fill are all manual settings; no cell-border/gridline residue |
| Rich-text / image editor (Canva, Photoshop, Docs) with pre-coloured paste or find-replace formatting | ~10% | Palette/crop easy; regex replace can colour classes | Colouring 525 pairs by hand is implausible; editor text is usually proportional (mono must be chosen); sequence still needs a generator upstream |
| AI chat (LLM) generated the sequence as text; author rendered/coloured it, or screenshotted a code block | ~10% | Author hints "ai can do it" (2026-11-24); LLM digit strings avoid repeats qualitatively | Perfect 26-cycle + zero lag-1–3 repeats over 525 + exact colour rule are not raw-LLM-shaped; if LLM wrote *code* that generated it, that is row 1, not this row |
| Manual typing + manual colouring | ~5% | — | Cycle perfection, lag bans, gap clock, 525 exact colour assignments: quantitatively impossible unaided (agent-146/150) |
| AI image generator | <1% | — | 1,050 flawless glyphs, identical repeated glyph shapes/bearings (SD 0.3 px), exact cycle and colour classes: dead for Dec-2024 image models |
| Other (online grid/puzzle generator site, QR-style tool) | ~4% | Mono + palette + crop fit | No known tool colours by letter class M/G/N/O; author would still need custom classes |

Two-stage conclusion is robust even though the exact tool is not:
**algorithmic sequence + rule-based colouring + mono rendering +
crop/export**. Every live candidate shares that shape.

## 4. What the process implies for extraction

1. **Trust the classes, distrust the columns.** Colour and letter
   cycle are designed data structures (dict + permutation string);
   row/column position is wrap geometry. Grey-map semantics built
   on stream order and class membership match how the artefact was
   built; column-arithmetic semantics fight it.
2. **The map is probably simple code.** An author whose generator is
   a short script (or AI-written equivalent) most plausibly also
   implemented extraction as a short loop: iterate pairs, if letter
   in class, take/index something. Batches 11–14 already enumerated
   the simple versions and missed; process evidence does not create
   a new semantics, but it prices baroque semantics (rainbow-table
   machinery, BSGS intervals) as author-implausible *as construction*
   — those hints read as vocabulary/metaphor (batch-17 verdict),
   consistent with a non-expert author naming concepts, not
   implementing them.
3. **Constants are probably arbitrary, not key material.** Letter
   permutation, palette hexes, 25×21 size, M/G/N/O choices look like
   literals in code. Treating them as encoded key fragments needs
   independent evidence; a shuffled alphabet and picked colours are
   the null.
4. **No pixel channel.** Rendering is flat colour + JPEG re-encode
   (agent-010). Process reconstruction adds: even the *original*
   was almost certainly a screenshot/export of flat text, so no
   stego layer was ever available to hide in. Close pixel work.
5. **Seed search stays closed** unless a named pipeline + seed space
   is evidenced (agent-150 §5–6). "It was a script" does not name
   the PRNG, the postprocess, or the seed.

## 5. Testable predictions

- **P1 (CI census, script above):** 21 bands, pitch median 58,
  50 components/row (rows 1–20), mono slope 22.0–22.5, centre
  residual SD < 1.0 px, five colour clusters with the separations
  asserted. Failure on slope/residuals would kill the mono/cell
  reading and reopen proportional rich-text. Pre-registered: green
  = §1 stands; any assertion failure = report counts to batch-20
  synthesis before reinterpreting.
- **P2 (glyph identity):** same-character templates across the grid
  correlate at JPEG-noise level only (bearing SD ≈ 0.3 px already
  implies it). A manual/AI-image process predicts shape drift;
  finding drift would falsify scripted rendering.
- **P3 (palette literals):** de-JPEG core colours sit near round
  hex values (white #FFFFFF, grey ≈ #808080–#828282, pink/blue/
  lavender pastel hexes) after P3→sRGB allowance. A palette matching
  a named editor theme exactly would identify the renderer family.
- **P4 (font ID):** render `I01QGW` in candidate monos (SF Mono,
  Menlo, Consolas, JetBrains Mono, Fira Code, Roboto Mono, DejaVu
  Sans Mono, Iosevka, Ubuntu Mono) at cap height 29 and compare ink
  widths/bearings (I 14, W 22, 0/1 18, advance 22.25). SF Mono/Menlo
  match → Apple-native creation; Consolas → Windows/VS Code +
  Apple transfer; DejaVu → Linux. Any match must also explain
  advance/cap = 0.77 (native narrow face vs horizontal scale).
- **P5 (author questions that collapse the space, for agent-198's
  pack):** (a) Did you write code, use a spreadsheet, or ask AI —
  and if AI, did it write code or give you the grid as text?
  (b) Why M/G blue, N lavender, O grey? (c) Why 25 pairs × 21 rows?
  (d) Did the digit generator have rules (no repeats nearby / steps)?
  (e) What app/device did you screenshot or export from? One answer
  to (a) is worth more than another fingerprint batch (agent-150
  §4.9.5).

## Candidates checked

0. No candidate was constructed, checked, or printed.

## Hits

0. Puzzle remains NOT SOLVED (180/200 seats before this batch,
cumulative hits 0).

## Next step

Coordinator: add `tools/ci/check_188_gridgen.py` to the batch-19 CI
run (needs Pillow, as seat 169/176) and read it only through P1.
Carry into batch-20 synthesis: two-stage programmatic process,
stream-primary/columns-artefact prior, simple-code extraction prior,
pixel channel closed, seed search still closed. Do not commission
further tool-identification seats unless P4 font matching or an
author answer (P5) gives a named tool to test.
