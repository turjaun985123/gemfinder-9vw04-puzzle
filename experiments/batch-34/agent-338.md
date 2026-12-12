# Agent 338 — Colour-assignment provenance: why M/G blue, N lavender, O grey?

**Oracle candidates checked: 0. Hits: 0. NOT SOLVED.**
No local runs, no candidates, no author contact. Counts and hand
combinatorics only. Sources: PUZZLE.md, HINTS.md (incl. the
2026-12-11 grey-map hint), ROSTER4 batch 34, seats 008 (colour
census), 235 (pair-unit layout/palette), 245 (partition patterns,
CI green batch 25), 230/270 (grey controls/verdict discipline),
batch-23 README (9 residual cells null, CI 48926512066).

## Verdict up front

1. **Null first.** The assignment is a labelled partition of 26
   letters into classes of sizes 22/2/1/1 (default / blue `{G,M}` /
   lavender `{N}` / grey `{O}`): 179,400 such partitions exist
   (seat 245). Any story about *why this one* starts as one
   post-hoc selection from that space and must pay for its family
   size, exactly as 245 charged the `MNO`+`G` / alphabet-mod-3 fit
   (Bayes factor ~26 before family-selection charges). Provenance
   does not get a cheaper standard than extraction did.
2. **Tool-default-decides is strongly disfavoured; author-decides,
   tool-implements is the surviving provenance.** A tool palette or
   conditional-formatting (CF) preset can at most supply *hues*.
   It cannot supply the *letter selection*: every automatic
   mechanism (categorical colour cycle, CF preset, colour scale,
   syntax theme) colours by category/value/feature across the
   whole input, which would colour the other 22 letters too, or
   split/join them by a feature rule — and seat 245 already showed
   no feature (Base58, keyboard, keypad, rainbow, cycle block)
   separates `{G,M}` from `N` and `O` with a rationale. To get
   exactly 4 special letters in 3 classes over a 22-letter default,
   someone had to name those letters/classes. That naming is the
   assignment, and it is the author's, whatever tool rendered it.
   Judgement LR author-decides : tool-default-decides ≈ **10–30**
   (priced in §3; correlated observables, not multiplied naively).
3. **Implementation: script/HTML dict (or CSS classes) over
   spreadsheet CF, LR ≈ 5–15 (judgement).** A dict like
   `{G: blue, M: blue, N: lavender, O: grey}` with a white-letter /
   pink-digit default predicts every mechanical observable at
   once. Author-written CF can be forced to fit only with custom
   formats plus extra machinery (§2), and CF *presets* fit not at
   all: the observed style (pastel text, no fill, on near-black)
   is the opposite of the preset family (light fill + dark text).
4. **Semantic choice is supported for `O` only, and it is already
   spent.** Grey `O` = dimmed zero-lookalike is coherent with the
   token `0` dispute, "not at face value", and the author's
   2026-12-11 statement that the grey numbers are a map. But that
   hint is already in the record and already priced; provenance
   adds no new parameter. For `M`/`G`/`N`, semantic-encoding vs
   decoy/camouflage/arbitrary-highlight is **LR ≈ 1** — no
   observable discriminates, and seat 245's run-3 shape fits
   camouflage of `O` among its alphabet neighbours exactly as well
   as encoding.
5. **Nothing here resurrects grey extraction.** Grey has never
   beaten its controls (batch 23: 9/9 residual cells null against
   M/G/N/shuffled; seat 270: demoted state). "The colours were
   chosen deliberately" is not an extraction parameter. §4 states
   the control-beating design any provenance-derived extraction
   would have to pass before spending one candidate; this seat's
   findings supply no parameter that meets its entry condition,
   so it authorises **0** new candidates.

## 1. Observed assignment (counts only)

From seats 008/235, 525 pairs, colour a pure function of the
pair's letter (525/525), both characters of a special pair the
same colour, default pairs split white letter / pink digit:

| Class | Letters | Pairs | Core RGB (235, JPEG-degraded) |
|---|---|---:|---|
| default | other 22 | 445 | white ~(250,250,250) / pink ~(226,135,232) |
| blue | `G`, `M` | 40 (20+20) | ~(172,200,240) |
| lavender | `N` | 20 | ~(202,199,241) |
| grey | `O` | 20 | ~(127,127,127), saturation ≤2 |

Background flat ~(5,5,5) with a 1px bottom border; pair is the
layout element, snapped to integer pixels, one monospace face,
no jitter, no gradient, no per-element shade (235). Exact source
hex is seat 333's lane; this seat needs only the qualitative
palette facts: blue and lavender are near hues (RGB distance ~30,
both pale, blue-shifted), grey is exactly achromatic at about
half the white brightness, pink is the only saturated colour,
and there is no red/orange/yellow/green anywhere.

Three structural facts do the provenance work:

- **Sharing:** `G` and `M` share a colour exactly. Automatic
  categorical assignment gives distinct colours to distinct
  categories (that is its purpose); sharing requires a grouping
  decision or a hash collision.
- **Exemption:** 22 letters share the default. Automatic
  assignment has no "exempt" class unless the author pre-selects
  the non-exempt set — which is the decision under investigation.
- **Split default, unified specials:** the default distinguishes
  letter from digit (white/pink); specials override the whole
  pair. That is the signature of a base style plus a per-letter
  override table, not of a per-cell or per-category auto-colour.

## 2. Hypothesis tests

### H1 — Spreadsheet conditional formatting, preset/default styles

Excel's CF highlight presets are fill-plus-dark-text styles
(default "Light Red Fill with Dark Red Text"; also yellow/green
variants), colour scales are gradient fills, and Google Sheets'
single-colour CF defaults to a light green fill
(https://www.ablebits.com/office-addins-blog/excel-conditional-formatting/,
https://coefficient.io/conditional-formatting-google-sheets).
Observed: no fills at all, pastel *text* on near-black, blue /
lavender / grey — no preset in either family produces this, and
accepting presets rule-by-rule would give red/yellow/green, not
two near-identical blue-violets plus achromatic grey. **Dead as
stated.** A colour-scale rule is likewise dead: scales colour by
numeric rank across the range (all 525 pairs, gradient), not
4 letters in flat classes with 445 exempt.

### H2 — Spreadsheet CF, author-written rules + custom formats

Mechanically possible, at a price that concedes the verdict:
the author must write the conditions (text-contains/equal rules
naming `G`/`M`, `N`, `O`, or formula equivalents) and pick custom
font colours — i.e. author-decides, spreadsheet-implements.
Even then the layout fights it. Pair-per-cell (25×21) matches
235's pair element, but CF formats a whole cell: the default
white-letter/pink-digit split inside one cell cannot come from
CF and would need rich-text formatting pre-applied to 445 cells
(by hand or macro — a script again). Char-per-cell (50×21) lets
CF split letter/digit, but then special digits need
adjacent-cell formula rules (3 more rules, 8 total), and 235's
geometry contradicts it: digit centres sit at a fixed fractional
offset inside snapped pair origins, where char-cells would snap
every character. Add the non-default monospace face, near-black
background, absent gridlines, and Apple-platform rendering
signs (235; Display P3 ICC per seat 010) and the spreadsheet
route needs customisation at every layer. Not excluded;
unparsimonious. This is the denominator of the §3 LR 5–15.

### H3 — Script dict / CSS classes (author literals)

`colour = {G: blue, M: blue, N: lavender, O: grey}.get(letter,
default)` with default rendering letter white, digit pink,
predicts: pure function of letter, pair-unit override, split
default, flat fills, exact sharing of blue, exemption of 22,
machine-regular layout. Every observable, no auxiliary
machinery. But note what it does *not* do: the dict keys are
author literals, so H3 is an implementation answer, not a
provenance answer — it relocates "why M/G/N/O?" to "why did the
author write those entries?", where §2 H5/H6 and seat 245 apply.
Dict *insertion order* (e.g. `M` before `G` or alphabetical) is
not observable in the image and cannot be recruited as an
extraction order.

### H4 — Tool categorical palette / auto-assignment (chart cycle, hash)

The canonical default cycle (matplotlib/Tableau tab10:
blue, orange, green, red, purple, brown, pink, grey, olive,
cyan — https://matplotlib.org/3.6.1/users/prev_whats_new/dflt_style_changes.html)
is saturated and maximally distinct. Assigned in any order
(alphabetical `G,M,N,O` or first-appearance `O,M,N,G`) it gives
four distinct saturated colours; observed is two sharing, two
near hues, one achromatic, all pastel. Hash-of-letter colouring
could produce the `G`=`M` collision, but colours all 26 letters
unless a special set is pre-selected. Either way H4 fails on
sharing + exemption + palette character jointly. Residual: a
palette could still be the *hue source* for author-chosen
classes (seat 333 tests exact hex). Pre-commitment for
339/340: even a perfect 5-colour palette match moves only
hue-source, not letter selection; a single-colour match (grey
~(127,127,127) vs tab:gray `#7f7f7f` / generic `#808080`) is
near-worthless alone because achromatic mid-grey has almost no
degrees of freedom to match by chance.

### H5 — Semantic author choice

- **`O` grey = zero-like: supported.** `O` is the Base58-excluded
  zero-lookalike, rendered dimmest and achromatic — visually a
  faded `0` (008) — in a puzzle whose author insists the token
  contains a real `0`, says "not taking things at face value",
  and on 2026-12-11 called the grey numbers a map. The `I`
  counterexample (equally Base58-excluded, default-coloured,
  245) kills "grey = Base58-excluded class" but not
  "`O`-specific zero pointer", since `I` has no digit twin in
  the token. Caveat: the 2026-12-11 hint proves grey is
  functional in the author's current framing; original-intent
  vs retrofitted narration is only weakly separated (LR ~2–4,
  judgement), and either way the hint was already priced before
  this seat.
- **`M`/`G` blue, `N` lavender: no semantic reading survives
  multiplicity.** Colour-name initials fail (`G` is not grey,
  `N` is not lavender, neither blue letter initials blue).
  Initials-of-concepts (`G`=Gemfinder, `M`=map/mirror,
  `N`=Nth/null) are unfalsifiable post-hoc labels — with 4
  letters and an open concept vocabulary, a fit is guaranteed
  and therefore evidence-free. Alphabet-mod-3 pastel cycling
  (245) and `MNO`-run camouflage remain live *aesthetic*
  explanations; both are author-choice, neither encodes a
  parameter. LR semantic-encoding : decoy/camouflage/arbitrary
  for `M`/`G`/`N` ≈ **1** (range 0.5–2).

### H6 — Arbitrary/manual highlight (the null's mechanism)

Author marks four letters in three pastel colours for emphasis,
decoration, or private reasons, implemented via H3. This is not
a failure state: it predicts the observed partition class
exactly (some 22/2/1/1 partition, pastel-on-black coherence,
near-hue blue/lavender as a hand-picked gradient, grey as
dimming) and is only embarrassed by the `MNO` run + mod-3 phase,
which 245 priced at ~3.4% / 1-in-12 under random partition —
unusual, not damning, and already charged. H6 + H5-for-`O`
(decoys around a functional grey) is the most parsimonious
composite, agreeing with 245 §6 from the mechanism side.

## 3. LR pricing (judgement, sensitivity stated)

Observables are correlated (palette character, sharing,
exemption all flow from one authoring act), so LRs below are
combined judgements over the joint observable set, not products
of per-observable factors. Priors are illustrative; the LR is
the deliverable.

| Comparison | LR | Main drivers |
|---|---:|---|
| Author-decides (H2/H3/H5/H6) : tool-default-decides (H1/H4) | **10–30** | sharing + 22-exemption impossible for auto-assignment without pre-selection; preset style family opposite of observed; near-hue blue/lavender vs distinctness-designed palettes |
| Script/CSS dict (H3) : author CF (H2) | **5–15** | split default + pair override in one mechanism; char-cell CF contradicted by 235 geometry; pair-cell CF needs rich-text/macro for default split |
| `O` grey functional-by-design : arbitrary (given author-decides) | **3–10** at construction; **~1 incremental** now | zero-lookalike + dimming + token dispute; but 2026-12-11 map hint already counted this evidence |
| `M`/`G`/`N` semantic encoding : decoy/camouflage/arbitrary | **~1** (0.5–2) | no discriminating observable; fits are post-hoc (245) |

Sensitivity: even granting tool-default-decides a 50% prior
(generous, given H1/H4 must explain sharing+exemption), LR 10–30
leaves it at ~3–9% posterior; at a 20% prior, ~1–2%. The
conclusion "author named the letters/classes; tool supplied at
most hues and rendering" is robust across that range. What is
*not* robust, and not claimed: any specific tool, any dict
order, any meaning for blue/lavender. Those need seat 331/333
exact-match evidence or an author statement (seat 240 trigger
discipline), and per H4's pre-commitment a palette match alone
cannot promote letter-selection provenance.

## 4. Control-beating gate for any provenance-derived extraction

Grey never beat controls; deliberateness of colour is already
known and spent. A provenance claim may reopen extraction only
if it names, *before any run*, a parameter not already in the
spent families (e.g. a palette-order or rule-priority order
sourced from a named tool identified by 331/333 — not "colours
are meaningful, try more grey variants"). The test must then be
pre-registered as one bounded family with:

1. **Identical-pipeline controls:** real grey vs `control_M`,
   `control_G`, `control_N`, `control_shuffled` (fixed seed),
   as in batch 23 — plus, for any metric claim, the 22 default
   letters as pseudo-special controls and ≥999 digit-multiset
   shuffles for the null distribution. Rank among real+4 controls
   has minimum p = 1/5 = 0.2 and is **not** separation (230 G2).
2. **Success defined in advance:** oracle hit in real only, or
   the single pre-registered metric at p ≤ 0.001 against the
   shuffle null *and* outside the M/G/N control range.
   Multiplicity charged for every variant in the family;
   declared candidate cap; dedupe against spent families;
   counts/hits only in reporting.
3. **Failure closes the parameter** as enumerated — no
   variant-rescue, no re-spend under a new provenance story
   without a new sourced parameter.

This seat's findings (author-decides, dict implementation,
`O`-semantic, `M`/`G`/`N` LR≈1) name no such parameter: dict
order is unobservable, palette order blue/lavender/grey is
already implicit in the tested colour classes, and CF rule
priority is moot under H3. **Authorised new candidates: 0.**

## Candidates / hits

Oracle candidates checked: 0. Hits: 0. Puzzle NOT SOLVED.
No shared edits, no commit from this seat. Hand-off to 339/340:
carry author-decides LR 10–30 and the H4 pre-commitment
(palette match = hue-source only); do not let a 333 hex match
or a 331 font match be read as letter-selection provenance.
