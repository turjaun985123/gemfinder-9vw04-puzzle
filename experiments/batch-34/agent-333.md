# Agent 333 — Exact palette values vs tool-default palettes

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
Seat 333, Batch 34 (artefact provenance / tool fingerprint),
ROSTER4: "Exact palette values vs tool-default palettes
(M/G/N/O + pink/white)". No author contact. No shared edits, no commit.

Script: `tools/ci/check_333_palette.py`, written, **not run locally**
(workspace law). CI verdict pending coordinator. The script's
archived-centre leg is pure stdlib and always runs; its pixel leg
needs Pillow and prints `PIL_MISSING` in stock CI (no pip step,
seats 159/169/176/274), making no pixel verdict there. That leg is
therefore **unrun as of writing** and nothing below depends on it:
all numbers are hand-computed from archived centres (seats
002/188/235) and are re-derived exactly by the script in CI. A
pure-stdlib JPEG decoder for this 10-scan progressive 4:2:0 file
(seats 010/274) was not attempted — writing one unrun risks a
silently wrong measurement, which is worse than an honest unrun leg.

**Verdict up front: provenance null stands, mildly strengthened.
No tested tool-default family (HTML named, Google picker, Office
theme/standard, matplotlib, PIL defaults) coherently matches the
palette. At most one chromatic class matches any one family
(blue ≈ matplotlib tab20 light blue; pink ≈ HTML violet under a
strong-bleed forward model), and the matching family differs by
class — the signature of coincidence under multiplicity, not of a
palette. White/grey/background are consistent with the trivial
defaults every family shares (#FFFFFF / #808080-ish / black-or-
#050505), which discriminates nothing. Hand-picked pastel literals
in code/CSS (seat 188's reading) remain the favoured explanation.
LR for "colours taken from one tool-default palette" vs
"hand-picked literals": ≈ 0.2–0.5 (mild-to-moderate against),
sensitivity to ≈ 1 only if the CI Pillow+P3 leg rescues a family
to ≥3 chromatic fits, which the archived centres do not suggest.
This is provenance evidence only; it moves no key-recovery verdict
and supplies no seat-240 reopen trigger.**

## 1. Null first

Null (seat 188): the author (or AI-written code) chose pastel hex
literals — e.g. a colour dict `{"M": "#…", "G": "#…", "N": "#…",
"O": "#…", "digit": "#…", "letter": "#FFFFFF"}` on a `#050505`
element — picked by eye or colour picker. Under the null:

- Observed centres are JPEG-degraded versions of arbitrary pastels,
  so nearest-default distances of 10–40 RGB units per chromatic
  class are ordinary.
- With ~40–70 candidate entries per family, 4 families, and 3
  chromatic classes, *some* class landing within ~5 units of *some*
  entry is expected by chance (the script prices this with
  channel-permuted decoy palettes scored identically).
- Neutrals match trivial defaults under both hypotheses
  (white/grey/black are what a hand-picker also types).

Alternative (tool-default): all colours came from one palette
family, ideally one row/generation rule (one tint row, one named
set, one qualitative map). Its signature is *coherence*: ≥3
chromatic classes + grey fitting the same family within forward-
modelled JPEG error (residual ≤ ~6), with similar attenuation
parameters across classes. One class matching one family while
another class matches a different family is not partial credit;
it is the null's prediction.

## 2. Archived measurements (the only pixel data used)

Colour rule (seat 002, 525/525): default pairs white letter /
pink digit (445 pairs); M/G pairs blue in both characters (40),
N lavender both (20), O grey both (20). Three archived centre
estimators exist; they disagree systematically, which is itself
the measurement uncertainty:

| Class | Cells | 002 core median | 235 top-decile mean | 188 approx |
|---|---:|---|---|---|
| White | 445 | (247,247,247) | (250.0,249.9,250.0) | core ≈(254,254,254) |
| Pink | 445 | (219,135,224) | (225.6,135.0,231.9) | core ≈(232,133,240) |
| Blue (M/G) | 80 | (171,198,233) | (171.8,200.4,239.9) | cell-mean ≈(162,187,221) |
| Lavender (N) | 40 | (200,197,234) | (202.0,198.9,241.0) | cell-mean ≈(191,189,225) |
| Grey (O) | 40 | (121,121,121) | (126.5,126.4,126.6) | ≈(120,120,120) |
| Background | — | mode (5,5,5), 38.3% of px | median (5,5,5) | #050505 |

Estimator spread is 3–13 units per channel (235's top-decile
selection is bright-biased by construction; 188's cell-means are
dark-biased by edge pixels). Any "exact palette" claim must
survive that spread, not cherry-pick the estimator nearest its
candidate. Per-cell median SD is only 0.8–3.2 (seat 235), so the
*classes* are flat fills; the uncertainty is estimator bias and
the source→JPEG transform, not per-glyph shade variation
(seat 002: none beyond ~1–2 units).

## 3. Confounds, addressed before any comparison

1. **JPEG smearing is structural, not noise.** Strokes are ~3 px
   (seat 235) inside 8×8 DCT blocks on a near-black field, with
   4:2:0 chroma subsampling and a custom capped DQT (seat 010).
   There is no large flat interior to read the source value from:
   every core pixel is attenuated toward background and, for pink
   digits beside white letters, chroma-bleeded toward white.
   Raw nearest-distance ranking is therefore biased toward darker
   defaults. The script instead forward-fits
   `obs ≈ a·source + b·white + (1−a−b)·(5,5,5)`, `a ∈ [0.80,1]`,
   `b ∈ [0,0.12]` for pink only, and reports the fitted `a, b`
   so implausible parameters are visible. Anchors: white fits
   #FFFFFF at `a ≈ 0.97–0.98`; grey fits #808080 at
   `a ≈ 0.95–0.99`. A candidate needing `a = 0.80` while its
   sibling classes need `a ≈ 0.97` is not a clean match — though
   chroma attenuation genuinely exceeds luma attenuation under
   4:2:0, so pink gets more slack than blue/lavender.
2. **Display P3 encoding.** puzzle.jpg alone carries a stock
   Apple Display P3 ICC (seats 010/274). Encoded triplets may be
   P3 coordinates of sRGB-picked colours (screenshot/export on an
   Apple device, seat 188), in which case comparing them directly
   to sRGB palette hexes is a category error of a few-to-~15 units
   for saturated colours, ~0 for neutrals. The script converts
   every candidate sRGB→P3-encoded and re-scores; the verdict
   below is stated for sRGB space and is conditional on the P3
   leg not rescuing a family (see §6 trigger). P3 shifts cannot
   plausibly repair the 20–45-unit G/B gaps that kill most
   families below, but that bound is asserted from the archived
   centres, not measured — CI prints the actual shifts.
3. **Background is probably a literal.** Element background mode
   is (5,5,5) while the strip below the bottom border is pure
   (0,0,0) (seats 188/235). Attenuation/lift of a black element
   would not spare the strip; `#050505` element on black page is
   the simpler reading — a CSS/code literal, not any family's
   default background (all default to white or black). Weak
   evidence for the null, counted as such.
4. **"Office/Google palette" is not one palette.** Office theme
   accents changed across versions (2007: 4F81BD/8064A2/…;
   2013+: 4472C4/5B9BD5/A5A5A5/…), picker tints are HSL-luminance
   mods (script approximates with RGB mixes, good to a few units),
   and Google's picker grid has been revised. The script encodes
   representative sets (Google grey row + cornflower/blue/purple/
   magenta columns; Office standard row + both theme accent sets
   with generated tints/shades). Exclusion claims below are
   therefore "no match in the representative set, gaps ≫ version
   wobble", never "no Office/Google version ever".
5. **PIL has no chromatic default palette.** `ImageColor` names
   are the CSS/X11 names; `ImageDraw`/`Image.new` defaults are
   white/black. A PIL renderer (seat 188's ~55% script process)
   either used names — tested as the HTML family — or hex
   literals, which *is* the null. PIL cannot be distinguished
   from HTML/CSS by palette, and needs no separate table.

## 4. Family-by-family comparison (archived centres)

Raw distances are Euclidean RGB to the nearest entry, seat-002
median / seat-235 mean; forward-fit remarks use §3.1. Exact
values for every class × family × space are printed by the script.

### HTML named colours (148; script encodes the 44 hue-relevant)

- Pink: nearest violet #EE82EE (238,130,238), raw dist ≈24 / ≈15.
  Forward-fits only with strong parameters (`a ≈ 0.80–0.85`,
  `b ≈ 0.08–0.12` white bleed) vs the `a ≈ 0.97` neutral anchors.
  Orchid #DA70D6 is raw-similar (≈25 / ≈30) but its R/B sit
  *below* observed, which attenuation cannot raise — excluded by
  the forward model, a good example of why raw distance misleads.
  Plum/thistle fail on G (too high); pink/hotpink/fuchsia fail
  outright. **Violet: possible, parameter-strained.**
- Blue: nearest lightsteelblue #B0C4DE raw ≈12 / ≈19, lightblue
  #ADD8E6 ≈18 / —. Both fail on channel ratios: observed
  B/R ≈ 1.36–1.40 with G/R ≈ 1.16; lightsteelblue B is ~11–18
  too low at any `a`, lightblue G ~16 too high. **No HTML blue.**
- Lavender: nearest thistle #D8BFD8 raw ≈25 / ≈30; lavender
  #E6E6FA ≈47. Observed B−R ≈ 34–39; thistle/plum B−R = 0,
  lavender B−R = 20 with R/G far too high. **No HTML lavender.**
- Grey #808080, white #FFFFFF: fit at anchor `a`. Trivial.
- **Coherence: 1/3 chromatic at best (pink, strained).**

### Google Docs/Sheets picker

- Pink: nearest light magenta 2 (213,166,189) raw ≈47. Google's
  magenta column has B<R and G far too high; purple column G≈0
  at base. Observed pink (B>R≫G) is simply not in this grid's
  hue geometry. **No.**
- Blue: light blue 2 (159,197,232) raw ≈12 / ≈15, light
  cornflower 2 (164,194,244) ≈14 / ≈11 — but R sits *below*
  observed R in both, and blue neighbours are same-colour/
  background, so attenuation cannot raise R to 171. Light-3 row
  (201–207 R) attenuates to the right R only at `a ≈ 0.85`,
  where G/B fall ~10–20 short. **No clean fit.**
- Lavender: light purple 3 (217,210,233) raw ≈21 / ≈20; at
  `a ≈ 0.92` R/G fit and B falls ~19 short; at `a = 1` B fits
  and R/G are 13–17 high. Ratio mismatch. **No.**
- Grey: picker greys jump 102 → 153 → 204; observed 121–127 is
  25+ from every step. **Google grey excluded** — fatal to
  coherence even before the chromatic failures.
- **Coherence: 0/3 chromatic, grey excluded.**

### Office (standard row + 2007/2013 theme accents + tints, approx)

- Pink: no pink/magenta accent exists; nearest constructions
  (purple #7030A0 tints, red-accent tints) are raw ≈43+. **No.**
- Blue: 2013 accent1 #4472C4 tint-60 ≈ (180,199,231), raw
  ≈9 / ≈12; accent5 #5B9BD5 tint-40 ≈ (157,195,230), raw ≈15.
  The observed blue sits *between* picker tints, and B is high
  relative to both at the `a` that fits R. Closest Office
  approach of any class, still not a fit. **Near, no.**
- Lavender: 2007 accent4 #8064A2 tint-60 ≈ (204,193,218), raw
  ≈17, B ~16–23 short at any `a`. **No.**
- Grey: #808080 standard / grey-accent shades fit trivially.
- **Coherence: 0/3 chromatic (blue near).** Caveat §3.4: tint
  approximation is a few units, gaps here are larger.

### matplotlib (tab10/tab20/Pastel1/Paired/Set3/Accent)

- Blue: tab20 light blue #AEC7E8 (174,199,232), raw ≈3.3 / ≈8.3
  — the single best chromatic match in the whole comparison,
  fitting at `a ≈ 0.98–1.00`, consistent with the neutral
  anchors. **Genuine candidate exact value.**
- Pink: nearest tab10 pink #E377C2 (227,119,194) raw ≈35, B
  ~30–38 short; tab20 light pink #F7B6D2 raw ≈57. **No.**
- Lavender: nearest Set3 #BEBADA raw ≈22 / ≈29, all channels
  below observed (attenuation only worsens); tab20 light purple
  #C5B0D5 G/B ~21 short. **No.**
- Grey: tab10 grey #7F7F7F (127) fits like #808080. Trivial —
  and note tab20's own grey partner is #C7C7C7, which does not
  fit, so even within matplotlib the grey that fits is not
  tab20's.
- Background: matplotlib defaults to white figure/black text;
  a black `#050505` canvas is a deliberate override. **Against.**
- **Coherence: 1/3 chromatic (blue, clean) + trivial grey.**

### PIL defaults

Collapses to HTML names + white/black (§3.5): pink violet
strained, blue/lavender no name fits, neutrals trivial.
**Coherence: ≤1/3, identical to HTML.**

## 5. Pricing: multiplicity and LR

The two surviving single-class matches belong to *different*
families (blue→matplotlib, pink→HTML) and neither family matches
lavender — the class with the most distinctive ratio signature
(B−R ≈ 34–39 at R≈G≈200) — at all. That is exactly the null's
prediction: scan ~200 candidate entries across families against
3 chromatic targets with estimator spread ~±7 and forward-fit
slack, and one or two near-misses at raw dist 3–15 are ordinary.
The script's channel-permuted decoy palettes measure this rate
directly in CI; if decoys also produce ~1 chromatic fit ≤6 per
family-set, the blue/tab20 match carries no weight at all, and
if they produce 0, it carries a little — for matplotlib-as-
renderer only, still capped by pink/lavender/background failures.

LR, tool-default-palette vs hand-picked literals:

- P(observed pattern | one palette family used): low. It requires
  the family to match blue *or* pink, miss lavender by 17–25+
  in every family, miss or strain the other chromatic class,
  and (Google) miss grey by 25+, (matplotlib) override the
  background — i.e. the author used a palette for one colour and
  literals for the rest, which is the null with extra steps.
  Generous allowance for version/P3/attenuation rescue: ~0.1–0.25.
- P(observed pattern | hand-picked literals): high, ~0.5. Arbitrary
  pastels land near *some* default entry sometimes; neutrals are
  typed as white/grey; background is a typed `#050505`.
- **LR ≈ 0.2–0.5.** Sensitivity: if the CI P3 leg or Pillow
  eroded-core centres move lavender/pink into one family's
  forward-fit ≤6 alongside blue, LR flips above 1 and that family
  becomes a named-tool lead for seat 339/385. Nothing in the
  archived centres predicts that; lavender's ratio signature is
  the obstacle in every family and both spaces.

Plausible source intervals under the null (not exact recovery):
white #FFFFFF, background #050505, grey ≈ #7A7A7A–#808080,
blue ≈ #AEC7E8–#ACC8F0, lavender ≈ #C8C8F0-ish (R/G ≈ 200,
B ≈ 234–245), pink ≈ violet-family (R ≈ 219–238, G ≈ 120–140,
B ≈ 224–238). The roundness of lavender/blue around
200/240 channel values is consistent with picker-chosen literals;
it is not evidence of a palette.

## 6. Verdict and routing

**Exact-palette provenance: null.** No tool-default family
coherently explains M/G blue, N lavender, O grey, pink and white;
the palette reads as hand-picked pastel literals on a `#050505`
element, consistent with seat 188's script/CSS process and with
seat 235's flat-fill/no-shade-code census. Colour values carry no
per-glyph information (seat 002) and now no tool fingerprint
either. For seat 339 (tool-class synthesis): palette contributes
LR ≈ 0.2–0.5 against named-default-palette renderers
(spreadsheet-picker and matplotlib-figure readings specifically
weakened; script+CSS/PIL-with-literals untouched). For seat 338
(why M/G/N/O): palette gives no reason — colours are arbitrary
category markers, as seat 188 already priced.

Reopen triggers (only these): (i) CI run of
`check_333_palette.py` with Pillow present *and* P3-space scoring
showing ≥3 chromatic classes fitting one family at residual ≤6
with consistent `a`; (ii) a pre-X original image (seat 010's
standing condition), where exact source hexes could be read
directly; (iii) an author statement naming the tool (seat 385
question pack). Absent a trigger, do not re-spend seats on palette
matching against further palette families — the multiplicity
argument (§5) means a wider search manufactures matches.

## Candidates / hits

0 generated, 0 checked, **hits 0. NOT SOLVED.** No candidate
material exists in this seat; the script prints measurements and
counts only.

## Next step

Coordinator: add `tools/ci/check_333_palette.py` to the Batch-34
CI step. Stdlib leg runs anywhere; install Pillow only if the
eroded-core pixel leg's CI reproduction is wanted (overlaps seat
371's PIL-leg closure — one install can serve both). Read CI
output through §5–§6: green = measurement stands; a ≥3-chromatic
single-family fit in either colour space is the only outcome
that changes the verdict, and it routes to seat 339, not to a
key lane.
