# Agent 337 — Letter-cycle two-block provenance: source-order tool/text fingerprint

**Oracle candidates checked: 0. Hits: 0. NOT SOLVED.**
Analysis/design only. The CI script `tools/ci/check_337_gen.py`
(pure stdlib) prices construction *shapes* of the public letter
cycle only, prints family names and integer counts only, constructs
no candidate, and is capped at 20,000 generated constructions
(planned 18,716; asserted in-script). **Not run locally** (workspace
law); every CI number below is pending the coordinator's run, and no
verdict sentence rests on it. Sources: PUZZLE.md (525 pairs, cycle
from `T`), agent-239 (two-block decomposition), agent-248 (retrofit
dead, manual A-skip survives), agent-240 (generator CLOSED,
provenance-only, three exhaustive reopen triggers), agent-235
(pair-unit machine layout), agent-234 (spreadsheet mechanics),
agent-300 Batch-34 entry gate (compatibility is LR ≤ 2, flips
nothing), ROSTER4 Batch 34.

## Verdict up front

1. **Null first, and the null wins as far as tools go.** H0: the
   cycle is an author-held *literal permutation* — typed, pasted, or
   copied once — looped by whatever rendered the grid. A script
   `cycle[i % 26]`, a spreadsheet `INDEX(lookup, MOD(stream_index,
   26))`, and a repeated text string wrapped at 25 pairs/row are
   **observationally equivalent repeaters**: given only the cycle,
   the LR between those three containers is exactly **1**. The
   two-block shape is a property of how the literal was *authored*,
   not of the tool that looped it. No tool is named by this seat.
2. **What the shape does kill is algorithmic generation of the
   order** (§2): uniform shuffle in any engine (script RNG,
   spreadsheet sort-by-`RAND()`, online shuffler, hash/set
   iteration, first-appearance in random text — all one shape),
   spreadsheet fill-series / `CHAR`+`MOD` formulas (plain rotation,
   deterministic mismatch), and subset-in-place shuffling. This
   restates agent-239/248 in tool language; it is not new evidence
   and is priced as such.
3. **The authoring class that survives is deliberate two-step
   construction or chunk-preserving text**: write/keep 14 letters in
   alphabetical order, append the other 12 shuffled, rotate to `T`
   (agent-248) — or equivalently a human/AI/copied text permutation
   that preserves alphabetical chunks (`TUVW`, `YZ`, `CDEFG`).
   Manual vs AI-text vs copied-from-an-unlisted-source cannot be
   separated from the cycle: LR within 0.5–2, compatibility only
   (agent-300 rule), flips nothing.
4. **This is not a reopen trigger.** Agent-240 trigger (i) requires
   author/tool evidence *naming* the generator or tool. A narrowed
   authoring class that agent-239/248 already implied names
   nothing, reproduces no digits, and links no seed to key
   material. **Generator remains CLOSED, provenance-only.** This
   seat authorises no seed search, no generator seat, and no
   extraction lane. Its only downstream use is the Batch-34
   synthesis (340) construction-prior table and, if the author is
   ever asked (seat 385, owner-gated), a sharper question.

## 1. Observed source-order facts (hand-derived, script-asserted)

Cycle `TUVWYZROBMJKHLXQNPACDEFGIS`, period 26 over 525 pairs
(20 full cycles + 5), starting at `T` (PUZZLE.md, agent-239).
Rotated to `A`: `ACDEFGISTUVWYZ` + `ROBMJKHLXQNP` — a 14-letter
alphabetical block (alphabet minus 12, in order) followed by those
12 scrambled, boundary at the alphabet wrap `Z | block | A`.
9 linear successor adjacencies, LIS 14, 5 positional matches vs the
plain `T`-rotation, scrambled block has 4 steps of exactly −3
(`R→O, M→J, K→H, Q→N`), 1 successor adjacency (`J→K`), 28/66
inversions (agents 239/248; all re-asserted in CI from
`data/grid.txt` before any family runs).

Two layout facts constrain the *source order*, independent of the
permutation's authoring:

- **The stream is 1-D and wraps.** 25 pairs/row against period 26
  shifts the letter phase by −1 each row; no row restarts the cycle
  and no column holds a fixed letter. A spreadsheet filled
  copy-across-then-copy-down predicts repeated rows; filled
  copy-down predicts column structure; both are absent. What
  produces the observed wrap is a stream index — code loop,
  `INDEX`/`MOD` formula over a stream counter, or pre-wrapped
  text. Those three are the equivalent repeaters of verdict 1.
- **The renderer is a pair-unit machine** (agent-235: pair origins
  snapped to integer pixels, colour a pure function of the pair's
  letter, no hand jitter). So the letter order arrived at the
  renderer already as data — a literal, a lookup column, or a
  generated list — not as 525 hand placements. Provenance of the
  *order* and provenance of the *rendering* are separate questions;
  this seat answers only the first, and only to class level.

## 2. Tool/text classes, priced against the null

LRs are judgement LRs unless marked deterministic or shape-tail;
the fitted alternative problem (agent-240 §1) is handled by
discounting, not by quoting raw tails as evidence.

| Class | Predicted shape | Verdict / LR vs H0 |
|---|---|---|
| **H0 literal looped** (script constant, spreadsheet lookup, repeated text) | Exactly the observed cycle, any internal shape | Null. Containers mutually LR = 1 |
| Uniform shuffle: `random.shuffle`/`sample`, sort-by-`RAND()` helper, online shuffler, hash-sort with random keys, set/map iteration, first-appearance in random text | ~1 successor adjacency, LIS ~5–6, no two-block form | Shape tail ~10⁻⁶ for ≥9 adjacencies (agent-239); discounted for post-hoc metric choice, **LR ≥ 100 against** as sole source. One shape, many spellings — killing it once kills all spellings |
| Spreadsheet fill-series (drag `T,U,…`), `CHAR(65+MOD(…))` | Plain `T`-rotation, 25 adjacencies | **Deterministic mismatch, LR = 0** as sole source. Could have supplied the alphabetical block before a manual edit — that edit is then the authoring step, i.e. H0 |
| Spreadsheet sort by rounded/coarse `RAND()` bucket | Several alphabetical runs interleaved, stable within bucket | Wrong block grammar (many alpha runs, not one alpha + one scrambled); CI `spreadsheet_sort_rounded_bucket3` prices `two_block14`/`both`. Prior LR ~10 against, pending CI |
| Script subset-in-place shuffle (shuffle 12 among their slots) | ≥14 positional matches vs rotation | Observed 5. **Dead** (agent-239); CI re-prices as control |
| Script remove-12 + shuffle + append (+ rotate to `T`) | Two-block form by construction | Fits, but fitted: **LR = 1 vs H0** — it is a spelling of the null, not evidence for a script, and says nothing about which 12 or why (agent-248: not the WIF set, by membership proof) |
| Accidental missed-letters, appended by rescanning the alphabet | Two-block form, appended block alphabetical, 0 inversions | Observed appended block 28/66 inversions, not alphabetical: **deterministic mismatch for the rescan version**. Memory-append version survives but must also explain missing 12/26 letters; LR ~2–3 against vs deliberate skip |
| Human pseudo-random typing / AI-generated permutation text / copied unlisted text | Chunk-preserving: alphabetical runs survive, remainder scrambled | Compatible, and the chunk structure (`TUVW`, `YZ`, `CDEFG`) is the expected fingerprint of text-level generation vs RNG. But no measured base rate exists in-repo for any of the three, and they predict the same shape: **LR 0.5–2 among them, compatibility only** (agent-300 cap) |
| Copied published order (keyboard, frequency, keyword-keyed, transposition, affine, hash-sort, charset — agent-239 families) | Exact/rotation match if source listed | No exact match reported at Batch-24 close (CI green, README); listed sources dead. Unlisted source remains formally open at LR ≤ 2 — an exact source-text match, if ever found, would be provenance, still not digit-generator evidence |

The −3 step cluster in the scrambled block (4/11, expectation
≈0.58 under shuffle of that set, agent-248) is the one internal
feature no surviving class predicts. It was noticed post hoc, so
the CI control prices it two ways: `minus3_ge4` (face value) and
`max_step_ge4` (any directed step value reaching 4 — the
multiplicity correction). Pre-registered reading: even if
`minus3_ge4` is rare, if `max_step_ge4` is ordinary the cluster is
selection noise and closes; if both are rare it is a structured-
ordering hint needing its own pre-registration (deterministic
checks in CI already cover column transpositions of the sorted
scrambled set and constant-step generation, exact-match only). It
does not discriminate manual vs AI vs script — all predict a
uniform append order — and it does not reopen anything by itself.

## 3. CI design (counts only, controls mandatory)

`tools/ci/check_337_gen.py`, cap 20,000, planned 18,716:
7 shape families × 2,000 (uniform-shuffle control,
spreadsheet rounded-bucket sort, remove-12-shuffle-append,
missed-scan-append-sorted, subset-in-place-12, chunk-text proxy,
first-appearance-in-random-text control) printing
`succ_ge9, lis_ge14, both, two_block14, pos_le5,
suffix_minus3_ge4, exact`; scrambled-order shuffle control × 4,000
(`minus3_ge4, max_step_ge4, inversions_le28, succ_ge1, exact`);
deterministic exact-match families: fill-series rotations (26),
scrambled-set column transpositions (40), constant-step
progressions (650). No oracle candidates; `oracle_checked=0
hits=0` printed. Overlap with agent-239/248 simulations is
deliberate and limited: the new metrics are `two_block14` (exact
block grammar, the spreadsheet-vs-text discriminator) and
`max_step_ge4` (multiplicity control); gross counts must not be
summed with 239/248 as independent coverage.

Decision rules for the coordinator:

- `exact ≥ 1` anywhere deterministic = source shape found;
  report family + count only, route to 340. (Expected: 0;
  fill-series and progression exacts are hand-known 0, included as
  script sanity checks — a nonzero there means the script is
  wrong, not the proof.)
- Bucket-sort `two_block14` near 0 confirms the spreadsheet-sort
  grammar mismatch; a surprisingly high rate would soften §2's
  LR ~10 to compatibility and must be reported as such.
- Chunk-proxy `both` rate is a *shape calibration only*. It must
  not be quoted as evidence for AI/human text: the proxy was built
  to preserve chunks, so chunk metrics are circular for it. Its
  sole use is showing the observed metrics are ordinary under
  text-level generation while extraordinary under RNG — the same
  consistency-not-evidence status agent-239 gave remove-block.
- `max_step_ge4` ordinary ⇒ −3 cluster closed as selection noise.
  Both rare ⇒ record as unpriced structured-order observation for
  340; no follow-up seat without a new pre-registration naming a
  mechanism.

## 4. Trigger verdict and what would change it

**Not trigger (i), not (ii), not (iii)** (agent-240 §2): no author
or tool evidence naming a generator/tool was obtained (no author
contact, per laws); no named pipeline + seed reproduces any digits
(this seat touches no digits); no seed/parameter-to-key link is
claimed — the cycle is a fixed public permutation carrying no key
bits either way (agents 239/248). Generator verdict unchanged:
**CLOSED, provenance-only.** Batch-34 close state for this seat:
*tool-class narrowed to literal-authoring (manual/AI/copied text,
mutually indistinguishable), algorithmic order-generation dead as
enumerated; provenance null at named-tool level.*

What would change it, exhaustively: author/tool evidence naming
the tool (breakdown post or owner-approved ask, seats 309/385);
an exact match to a named published/source text order (provenance
upgrade, still not a digit lead without a named digit mechanism);
or agent-240 trigger (ii)/(iii) from the digit side, which this
seat cannot supply. A sharper author question falls out for 385
if ever approved: not "what tool made the grid" but "did you type
the letter order yourself, get it from AI/text, or generate it in
code — and why does it start at T?" Silence or theme answers are
LR = 1 (agent-309 map).

## Candidates / hits

Oracle candidates checked: 0. Constructions generated in CI:
18,716 planned under the 20,000 cap (actual printed by CI).
Hits: 0. Puzzle NOT SOLVED. CI verdict pending coordinator.
No shared edits, no commit or push from this seat.
