# Agent 246 — Grid size / crop: why 21×25 = 525? (Batch 25, seat 246)

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
CI script: `tools/ci/check_246_retro.py` (counts only, cap 20,000,
enumerates ~3.3k control grids, no oracle candidate). Not run
locally — CI is the judge. Arithmetic below is hand-derived; the
script re-derives every count and prices the actual grid against
control author-choice models. No commit from this seat.

**Verdict up front: the width 25 is plausibly intentional as a
round 50-characters-per-row renderer choice (with the 26−1 diagonal
geometry as a consequence, noticed or not). Everything else — the
525 = 10×52+5, 525 = 20×26+5, 20 grey, 21 = post date bundle — is
one single fact (R = 21, given W = 25) restated five ways, priced
at roughly 1-in-10 to 1-in-30 under any plausible row-count prior,
and it needs a different design story for each restatement. That
is coincidence/derived-artefact territory, not design intent, and
even if intentional it yields no extraction rule. If the bottom
row is a crop (PUZZLE.md: bottom row on a thin line at the image
edge, no margin below, first row has margin above), R and N are
not author choices at all and the whole bundle is artefactual by
construction. Do not build a lane on dimension arithmetic.**

## 1. The facts (PUZZLE.md + grid.txt)

- 21 visible rows × 50 chars = 1,050 chars = 525 letter-digit pairs,
  25 pairs/row. Letters cycle through 26 in fixed order from `T`:
  `TUVWYZROBMJKHLXQNPACDEFGIS` (O at cycle index 7, M 9, N 16, G 23).
- 525 = 20×26 + 5, so the first five cycle letters (T,U,V,W,Y) occur
  21 times and the other 21 letters 20 times each. Grey = O pairs
  = 20; likewise M, N, G = 20 each. Grey count is *forced* by
  (525, O's cycle position), not a separate choice.
- Token/mask: `******9vw04********************9vw04` is 36 chars;
  token starts at 6 and 31, offset 25, with 20 stars between tokens.
- WIF is 51/52 chars; the mask is 36. Neither divides 525 or 1,050.

## 2. The relation bundle, and why it collapses to two integers

Relations that invite a design story:

| Relation | Story it invites |
|---|---|
| 525 = 10×52 + 5 | ten WIFs plus one token |
| 1,050 = 20×52 + 10 | twenty WIFs plus two tokens |
| 525 = 20×26 + 5 | twenty letter cycles plus token length |
| grey O = 20 = stars between mask tokens | grey map size matches mask |
| token offset 25 = pairs/row | mask keyed to grid width |
| W = 25 = 26 − 1 | diagonal letter/colour stripes |
| R = 21 = day of post (2024-12-21) | date stamp |
| 525 mod 36 = 21, 1,050 mod 36 = 6 | mask length / leading stars |
| W − R = 4, 2W + 2 = 52, 2R + 10 = 52 | token digit / WIF halves |

Collapse: fix W = 25 and vary R. Then N = 25R, and

- N mod 26 = (−R) mod 26 = 5 ⟺ R ≡ 21 (mod 26);
- N mod 52 = 5 ⟺ R ≡ 21 (mod 52) (25 is invertible mod 52);
- grey = 20 ⟺ N ∈ [502, 527] ⟺ R = 21 exactly
  (R = 20 gives N = 500, grey 19; R = 22 gives N = 550, grey 21);
- R = 21 is the date relation itself.

So in R ∈ [10, 40] every one of those relations holds at R = 21
and nowhere else (script §collapse_W25). They are not five
independent coincidences multiplying to 52⁻¹·26⁻¹·…; they are the
single event "R = 21" wearing five costumes. Likewise fix R = 21:
W = 25 (offset), W = 26 − 1, and 50 chars/row are the same event,
and N mod 52 = 5 ⟺ W ≡ 25 (mod 52). (Grey = 20 is slightly
looser on this axis: W ∈ {24, 25}.)

The honest evidence is therefore exactly: **W = 25 matches the
mask token offset / cycle−1, and R = 21 matches the post date** —
two integer matches, to be priced against author-choice priors,
not a bundle.

## 3. Author-choice models (simulated in CI as enumerations)

1. **Round-width renderer (most plausible).** Author/script picks
   50 chars/row because 50 is round — W = 25 pairs is then
   automatic, and W = 26−1 diagonal stripes (each row starts one
   cycle-step earlier; same-letter pairs form diagonals; the 20
   grey O pairs land one per row in 20 of 21 rows, missing row 18)
   are a free consequence. Rows then follow from total length or
   image aspect: ~1,000 chars at 50/row ⇒ ~20–21 rows. Under this
   model W needs no puzzle explanation at all, and R = 21 is one
   of a handful of aspect-fitting values.
2. **Round total.** Author picks ~1,050 chars / 525 pairs as a
   round-ish total (multiple of 25, 50 chars × 21) and wraps at 50.
   Same conclusion: R derived.
3. **Uniform grid.** R, W uniform in [10, 40] (script model
   `uniform_R10-40_W10-40`, 961 controls): P(W = 25) = P(R = 21)
   = 1/31 each. Even here the joint match is ~1/961 before
   multiplicity — and multiplicity is large: any (R, W) pair
   generates its own post-hoc relations against the dozen external
   constants in play (4, 5, 6, 10, 20, 21, 25, 26, 31, 36, 50, 52).
   The script's schema score prices this properly: a fixed pool of
   30 relation schemas, credit for hitting *any* allowed constant,
   scored identically on actual and controls. Actual scores 22/30
   by hand count; the CI run reports its percentile under uniform,
   image-plausible (R 15–30, W 20–30), round-width (W ∈ {20,25,30}),
   W-fixed, R-fixed and crop models. Decision rule fixed in
   advance: unless the actual is ≥99th percentile under the
   *round-width* model (the plausible prior), the schema score is
   not evidence of intent — and even then it would show only that
   dimensions were chosen, not what they encode.
4. **Crop.** The stream/grid continues past the image bottom and
   21 is where the screenshot fell. Then R, N, grey count and all
   their relations are artefacts; only W = 25 survives as a choice.
   PUZZLE.md's edge observation keeps this model live; nothing in
   the arithmetic can kill it, because a crop at row 21 produces
   exactly the observed bundle with probability equal to the
   R = 21 pricing above.
5. **Intentional-N encoding.** Author chose 525 *because*
   525 = 10×52+5 (or 20×26+5). Predictions this model should meet
   and doesn't: a hint pointing at counting/dimensions (none of the
   26 posts does — hints point at rainbow table, BSGS, mirror, skip
   cipher, grey map); a clean partition (10 blocks of 52 pairs are
   letter-digit pairs, not Base58 WIF characters; the +5 remainder
   needs its own story); consistency of target (52-story, 26-story,
   36-story and 20-story are four different design targets, each
   invoked only where it fits). A designer aiming at 52 would more
   naturally land on a multiple of 52 or on 52 grey/special pairs;
   a designer aiming at the cycle on a multiple of 26. Remainder-5
   in both is what R = 21, W = 25 happens to give.

Density controls (script, hand-checked): among pair-counts
N ∈ [400, 650], N mod 52 = 5 for 5 values, N mod 26 = 5 for 9,
grey = 20 for 26 values (N ∈ [502, 527] — a wide target), joint
(N mod 52 = 5 and grey = 20) for exactly 1 (N = 525). That joint
rarity is real but it is the R = 21 event again, and N = 525 also
factorises as 15×35 and 35×15 in the control box — the N-relations
don't even pin the dimensions, let alone an extraction.

## 4. Token positions specifically

Offset 25 = W is the single most suggestive match after the round
width itself. But the mask's own construction already contains 25
as 6 + 5 + 20 − 6: given leading 6, token 5, between-stars 20, the
offset is determined. So the mask contributes one number (say the
20 between-stars, or the second start 31) and the grid contributes
W = 25, already explained by 50 chars/row. One match between a
round renderer width and a mask-derived number, with ~a dozen mask/
grid numbers available to match against each other, is well within
coincidence. It also yields no rule: nothing says whether to read
columns, diagonals, every 25th pair, etc., that wasn't already
available without the arithmetic.

## 5. Verdict

- **W = 25: intentional as formatting** (50 chars/row; diagonal
  geometry a consequence — possibly a noticed, even exploited,
  consequence for the grey diagonal, but that is a statement about
  the grey map's geometry, not about 525).
- **R = 21 / N = 525 / grey = 20 relations: coincidence or
  derivation, not demonstrated intent.** One event, priced
  ~1/10–1/30 under plausible priors, with four mutually
  inconsistent design stories and a live crop alternative that
  makes it pure artefact.
- **Actionability: none.** No dimension relation selects 52 (or
  36, or 20) characters by a stated rule; building candidates from
  "10 blocks of 52 + 5" etc. would be inventing the rule the
  arithmetic was supposed to supply. This seat authorises no lane.
- What would change this: author evidence that dimensions/counts
  matter, or a grey/skip extraction (from the hinted mechanisms,
  not from arithmetic) that independently lands on 25/21/525
  structure. The CI schema percentiles are recorded either way;
  per the pre-fixed rule in §3 they cannot upgrade this verdict
  on their own.

## Candidates checked

0. No candidate constructed, checked, or printed. Script enumerates
control grids and counts only, under the 20,000 cap, in CI.

## Hits

0. Puzzle remains NOT SOLVED.

## Next step

Coordinator: run `check_246_retro.py` in CI, record the schema
percentiles and collapse counts in the batch-25 README, and close
the dimension-arithmetic line as coincidence/derived (width =
formatting). Effort stays on the hinted mechanisms (grey map, skip
cipher, rainbow/BSGS) and author questions — one of which is now
sharper: is the grid complete at 21 rows, or cropped?
