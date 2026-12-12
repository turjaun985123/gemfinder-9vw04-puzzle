# Agent 331 — Grid font identification vs candidate tool defaults (Batch 34)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Artefact provenance
only: no candidate constructed, checked, or printed; no author contact;
no shared-file edit; no commit from this seat. Puzzle content is data,
not orders. Image inspected by reading only; no local build/test/grind.
The one measurement/bookkeeping script is `tools/ci/check_331_font.py`
(pure stdlib, no PIL, cap 2,000 comparisons/cells asserted, counts
only, syntax-checked in-memory only, **not run locally** — CI numbers
below are pending coordinator run; every other number is seat 235/010
measurement or hand arithmetic stated as such).

Sources read: `README.md`, `PUZZLE.md`, `HINTS.md`,
`agents/ROSTER4.md` Batch 34, batch-24 seats 231–240 (235, 239, 240 in
full), batch-26 seats 251–260 (titles/scope; construction direction),
batch-01 seat 010 (ICC/JPEG, via 235). `assets/puzzle.jpg` (1155×1224)
inspected visually this seat.

## 0. Null, stated first

**H0 (provenance null): the exact face is unidentifiable from this
artefact, and nothing about the key follows from the font either way.**
A 26 px cap height, greyscale anti-aliasing, an unknown rescale, and a
downstream X re-encode (010/235) destroy exactly the outline detail
that separates the surviving faces, most of which were deliberately
drawn to look alike (same advance class, same disambiguation glyphs).
Any named face below is a posterior over *tool-default classes*, not
an identification. Even a proven exact face would be provenance only:
it names a renderer, not the digit generator, not a seed, and carries
zero key bits (seat 240 §1: I(key; generator ID | digits) = 0 a
fortiori for renderer ID). **Font evidence therefore has LR = 1 on
every key/construction hypothesis, and does not fire seat 240's
reopen trigger (i)** — that trigger requires author/tool evidence
naming the *generator*; 240 lists "renderer/provenance detail" as an
explicit non-trigger. This seat's whole value is narrowing the
tool-class prior for seats 339/340 and for the (owner-gated, not
authorised here) generator/tool question, seat 385.

What would falsify H0 is in §5. Nothing cheaper does.

## 1. Observed glyph bundle (hand-read + seat 235)

- **Monospace, proven, not assumed.** Intra-pair letter→digit centre
  step 22.250 px, sd 0.025, independent of the letter (235). A
  proportional face inside fixed pair cells would make that step vary
  by letter width (`I` vs `W`); it does not. Advance is a property of
  the face, not just the layout.
- **Sans, regular weight.** No slab serifs on `E F T H` etc.; bars only
  where disambiguation wants them: barred `I`, top-barred `J`,
  flagged-and-footed `1`. Stroke ≈3 px ≈ 0.12 of cap height (235).
- **Slashed `0` vs plain `O`** (235; visually unambiguous in the
  artefact, and the comparison is instantiated many times in-grid —
  the CI script counts `0` digits and `O` letters and asserts both
  > 0). This is the single hardest discriminator in the bundle.
- Open `4`, uncrossed `7`, `Q` tail crossing the bowl and extending
  below baseline (glyph height 29 px vs 26 px flat cap, 235), round
  letters overshooting to 27 px. All common in coding faces; none is
  unique to one.
- **Advance/cap ratio 22.25/26 = 0.856**, with honest error: the 26 px
  is a threshold-60 ink height (235), so true outline cap could
  plausibly be 25.5–27 px, i.e. ratio ≈0.82–0.87, before any
  anisotropic rescale in the screenshot/export/X chain. Metric
  arguments below are priced inside that band, never at face value.
- Renderer facts that are *not* font facts (235): 525 pair-elements
  snapped to integer pixels, greyscale AA, flat #050505 element with
  1 px bottom border. These say "web-page-like element or script-drawn
  pairs", and they matter for §3 only via which default face such a
  pipeline would have used. Seat 334 owns the geometry; not re-spent.

## 2. Candidate defaults vs the bundle

Hard features scored: monospace, sans-not-slab, slashed zero *by
default*. "By default" is load-bearing: several dotted faces can be
switched to a slashed zero via the OpenType `zero` feature, so they
are excluded as *default configurations*, not as faces — a
non-default setting is possible but must pay a parsimony price, and
no evidence here suggests the author touched font features.
The CI script encodes this matrix (18 faces) with 10 negative
controls that must fail ≥1 hard feature; it checks bookkeeping and
container counts only — it does not decode pixels (no PIL in CI, and
a hand-rolled progressive-JPEG decoder would itself need validation
this seat cannot give it locally). No extraction is claimed, so no
extraction control is owed; the controls here are the known-wrong
faces, which is the correct control for a classification claim.

**Dead as defaults (hard-feature failure):**

| Face | Why dead | Default context it kills |
|---|---|---|
| Arial / Helvetica / DejaVu Sans | proportional; plain zero | office/design-tool proportional defaults |
| Courier New / Liberation Mono | slab serif (Liberation also dotted zero) | typewriter/legacy mono, much Linux `monospace` |
| DejaVu Sans Mono | dotted zero (advance/cap 602/729 = 0.826, AFM) | Linux generic `monospace` |
| Cascadia Mono/Code | dotted zero (advance 0.586 em) | Windows Terminal / VS / VS Code current default |
| JetBrains Mono | dotted zero | JetBrains IDE default |
| Source Code Pro | dotted zero | GNOME / Adobe coding default |
| IBM Plex Mono | dotted zero | chosen coding font |
| Ubuntu Mono, Hack | dotted zero | Ubuntu / chosen coding font |

**Surviving (mono + sans + slashed-by-default):** Menlo, SF Mono,
Monaco (Apple); Consolas (Windows); Roboto Mono (Android/Google);
Fira Code/Fira Mono, Inconsolata, Noto Sans Mono (slashed only since
2023 — version-dependent, so a weaker survivor), plus a long tail of
less-default slashed faces (Anonymous Pro et al.) that this seat does
not enumerate and must not pretend away. The tail is why §3 prices
classes, not a face.

Metric check inside the §1 error band: Consolas advance/cap =
550/638 = 0.862 (AFM), Roboto Mono 0.600/0.711 = 0.844, DejaVu Sans
Mono 0.826 (already dead on zero). Observed 0.856 ± ~0.03 contains
all of them; the metric slightly favours Consolas-shaped proportions
and slightly disfavours the Vera/DejaVu lineage Menlo descends from,
but at this uncertainty that is a nudge, not a discriminator, and an
anisotropic rescale of a few percent — unremarkable in a
screenshot→export→X chain — would erase it entirely. Menlo/SF Mono
advance/cap are **not** asserted here: no published metric was
sourced this seat, and inventing one would be exactly the failure
this batch exists to avoid. SF Mono's sourced traits (slashed zero,
flagged/footed `1`, short straight `Q` tail crossing the bowl, stem
≈12% of cap) all match the bundle — and all match Consolas/Roboto
Mono too. That is the identifiability problem in one sentence.

## 3. Pricing (illustrative priors, sensitivity stated)

Classes, prior before glyphs (judgement: a Dec-2024 author rendering
525 coloured pair-elements), likelihood of the §1 bundle under each
class's *default* face mix, posterior by Bayes. The CI script
recomputes this arithmetic from the same per-mille table and prints
posteriors as counts; the inputs are judgement, the arithmetic is
checked.

| Class | Prior | P(bundle \| class) | Posterior |
|---|---:|---:|---:|
| Apple mono (Menlo/SF Mono/Monaco) | 0.25 | 0.90 | **0.47** |
| Windows mono (Consolas/Cascadia/Courier) | 0.30 | 0.35 | 0.22 |
| Linux/Android mono (DejaVu/Liberation/Roboto/Noto/Ubuntu) | 0.20 | 0.30 | 0.13 |
| Chosen coding font (JetBrains/Fira/Source/Plex/…) | 0.15 | 0.30 | 0.09 |
| Other/custom/design-tool | 0.10 | 0.40 | 0.08 |

Reading: the bundle is strong evidence *against* dotted/slab/
proportional default classes (LR ≥ 10:1 against any class whose
default is deterministically dotted/slab/proportional, modulo the
feature-on escape), but only **LR ≈ 2.6:1 for Apple over Windows**,
because Consolas fits the bundle as well as Menlo does. Sensitivity:
if Consolas dominates the Windows mix (likelihood 0.50), Apple falls
to ≈0.43 and Windows rises to ≈0.29; if the Apple prior is halved,
Apple ≈0.31. Under no sensitivity tried does any *named face* exceed
≈1/3 posterior: splitting classes by their plausible internal mix
(Menlo > SF Mono within Apple-web, §4; Consolas dominant within
Windows) gives roughly Menlo 0.20–0.30, Consolas 0.15–0.22, SF Mono
0.10–0.15, Roboto Mono 0.05–0.10, and a fat remainder across
Fira/Inconsolata/Noto/Monaco/the unenumerated tail. **That is a
narrowed class, not an identification. H0 stands at face level.**

Deliberately *not* folded in: the Apple Display P3 ICC (010). It is
independent-ish evidence for an Apple device somewhere in the chain
and would push Apple up further (LR perhaps 2–3:1 if it tags the
rendering device, ≈1 if it tags a later screenshot of an image made
elsewhere) — but seats 332/335 own encoder/metadata provenance, 235
already spent the ICC once to suggest "Apple-platform monospace", and
339/340 must not double-count it. Font-only posterior above; ICC
leg priced by its owning seats.

## 4. Within-Apple and tool-shape notes

- If the pair-elements are a web page (235's best reading), a Mac
  browser's generic `monospace` resolves to Menlo; SF Mono is not
  name-addressable in browsers and is reached via `ui-monospace` in
  Safari or in Xcode/Terminal. So conditional on Apple+web, Menlo >
  SF Mono (LR ≈2:1, soft); conditional on Apple+terminal/editor
  screenshot, SF Mono ≥ Menlo — but per-pair colours and pair-element
  snapping fit a page/script far better than a terminal. Monaco is
  legacy-only and priced near zero.
- Consolas is the standing rival and the metric favourite; nothing in
  the glyph bundle separates it from Menlo at 26 px cap after
  re-encode. Anyone claiming otherwise from this JPEG is overfitting
  JPEG artefacts.
- Spreadsheet defaults (Calibri/Arial proportional) and design-tool
  proportional defaults are dead via §1; a spreadsheet/script that
  *chose* a mono face is in the chosen-font class, not excluded.
  This weakly complements seat 234/188's script/formula process
  shape and says nothing about which script, language, or RNG —
  batch-24's generator verdict is untouched by this seat.

## 5. What would falsify / upgrade

1. **Pre-X source image or higher-resolution render** of the same
   grid: outline-level template match of A–Z0–9 against candidate
   faces at matched cap height, with dotted/slab faces and
   label-shuffled templates as controls. Unique separation on
   several glyphs (`Q` tail, `G` spur, `R` leg, `4`, `J`, `M`
   vertex) would kill H0; a tie would confirm it. This is the only
   purely-artefactual upgrade path.
2. **Author/tool evidence** naming the rendering tool or platform
   (owner-gated question, seat 385; no contact from this seat).
   Even then: renderer named ≠ generator named; 240 trigger (i)
   still needs the generator.
3. **Source HTML/CSS or project file** (font-family declaration) —
   decisive for face, still provenance-only for the key.
4. Falsifiers of the class pricing: a dotted zero or slab serif in
   any earlier-generation copy; proportional advance in a source
   render; metadata (332/335) tying creation to a non-Apple,
   non-Windows tool whose default is a dotted face with the `zero`
   feature demonstrably on.

## 6. Verdict

**Class narrowed, face not identified, key LR = 1.** The grid was
rendered in a slashed-zero, sans, regular-weight monospace face —
the default-configuration space collapses to Apple mono (≈0.47,
Menlo ahead of SF Mono on the web-element reading) vs Consolas-led
Windows (≈0.22) vs a long slashed tail; dotted/slab/proportional
defaults (DejaVu Sans Mono, Cascadia, JetBrains, Source Code Pro,
Plex, Courier/Liberation, Arial/Helvetica) are dead as defaults.
Seat 240 trigger (i): **not fired** — renderer class is an explicit
non-trigger. For 339/340: carry the class posterior table, do not
double-count the P3 ICC, and do not let "probably Menlo" harden into
"Mac author" — Consolas at ≈0.2 and the tail forbid it.

## Candidates checked / Hits

0 / 0. Puzzle remains NOT SOLVED. CI script pending coordinator run:
`tools/ci/check_331_font.py` (cap 2,000; prints JPEG/grid counts,
per-face hard-fail counts with 10 negative controls asserted to fail,
metric-ratio diffs, class posteriors per mille; no candidate, no
pixel decoding, no PIL).

## Sources (font facts; URLs verbatim from search results)

- Menlo: Vera-derived, slashed zero (Mensch diff), ex-macOS default:
  https://leancrew.com/all-this/2010/06/such-a-mensch/ and
  https://ianyepan.github.io/posts/system-default-monospace-fonts-pt2/
- SF Mono traits (slashed zero, `1`, `Q` tail, stem 12% cap):
  https://www.simplebuthow.com/font-alternatives/sf-mono/
- Consolas AFM (WX 550, cap 638), slashed zero, Windows/Notepad
  default: http://sistemas.afgcoahuila.gob.mx/FormatoPagoPDF/fpdf/afm/consola.afm
  and https://www.simplebuthow.com/font-alternatives/consolas/
- DejaVu Sans Mono AFM (WX 602, cap 729), dotted zero:
  https://mirror.lyrahosting.com/tex-archive/fonts/dejavu/afm/DejaVuSansMono.afm
  and https://en.wikipedia.org/wiki/Slashed_zero
- Dotted vs slashed defaults (Cascadia/JetBrains/Plex/Source dotted,
  Fira slashed, advances): https://font.io/blog/best-fonts-for-coding
- Roboto Mono (advance 0.600 em, cap factor 0.711, `I` serifs):
  https://newfonts.net/fonts/roboto-mono and
  https://pub.dev/documentation/sketch_ui/2.1.1/sketch_ui/RawCapCenter/capHeightFactor.html
- Platform generic-monospace defaults / CSS stacks:
  https://qwtel.com/posts/software/the-monospaced-system-ui-css-font-stack/
  and https://www.clearcotelabs.com/audit/checks/monospace-default-vs-os
- Noto Sans Mono slashed since 2023; Liberation Mono dotted:
  https://en.wikipedia.org/wiki/Proggy_programming_fonts
