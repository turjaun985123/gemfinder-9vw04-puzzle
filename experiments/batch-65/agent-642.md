# Agent 642 — R1b 311-vs-484 tension: carried named (ROSTER7, Batch 65)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** In-tree artefact
trace only: no enumeration, no oracle query, no local build/test,
no CI-log fetch, no author contact, no shared-file edit, no commit.
This file is the seat's only write. Counts/labels only; no key
material.

Assignment: settle the seat-588 R1b tension from artefacts, or
carry it named with the exact reason — never averaged, never
zero-filled. Sources read: `experiments/batch-59/agent-588.md` §2/§6,
batch-37 README + seats 361/363, `tools/ci/check_361_tiers.py`,
`tools/ci/check_363_r1b.py`, batch-53 seats 523/524 + README,
agent-220 (R1b definition), batch-23 README; batches 54–64 grepped
for a superseding ruling (none found — 588's carry is only
re-quoted, e.g. batch-60 seats 591/595/596/598).

**Verdict: CARRIED NAMED — `R1b-311-vs-484-UNRECONCILED`.**
The artefacts settle *that* the gap is definitional, and name the
differing inputs, but they do not settle *which* definition
governs R1b, nor the per-family split of the 173 gap. Both numbers
stay quotable only with their definition label (588 §2 rule
unchanged). No average (≈397.5), no zero-fill, no silent pick.

## 1. Both numbers traced to source

Both come from the same census run, batch-37 CI **48933814407**
GREEN, transcribed in batch 53 (seats 523/524); neither seat file
361 nor 363 contains the counts (both were written CI-pending).

| | 311 (adopted) | 484 (sibling) |
|---|---|---|
| Construction | seat 361, 4 partitions | seat 363, 11 families |
| Gross F_clean | 518 | 662 |
| Cross-row dedupe | 47 | 18 |
| Union F_clean | 471 | 644 |
| R0-overlap removed | 160 | 160 |
| Novel F_unique | **311** = 518−47−160 | **484** = 662−18−160 |
| Truncated | 0 (361 lane) | 0 (`truncated_union=0`, 524) |
| R0 anchors | 169 real, 202/254/267/228 | same, asserted in both scripts |

Settled by this trace: the gap is **not** an arithmetic error
(both identities exact), **not** truncation (both lanes
truncated=0; the truncated-366 lane is a different seat), and
**not** R0 drift (identical anchors and identical overlap 160 —
hence union gap = novel gap = 644−471 = 484−311 = **173**).
The batch-37 README adopted 311 for the tier table while its own
363 seat line calls 363's union novel "R1b F_unique"; that internal
inconsistency was flagged by 523 §4 and never ruled on.

## 2. The definitional delta, from the scripts

Family sets (script text, not prose):

- **361** (`check_361_tiers.py` FAMILIES/GROUPS): `grey_exact` +
  `grey_prefix` over cross seats 101–120, scan seats 121–129, mask
  seats 131–136/139 (prefix bases: distinct captured strings
  length 36–64); `post_token` (seat-215 windows + repaired frames);
  `mirror_dihedral` (seat-214 streams). Scan is inside grey; the
  scan sub-row is non-additive attribution only.
- **363** (`check_363_r1b.py` FAMILIES): cross/mask exact +
  prefix-only, **`grey23_exact`** (seats 221–227/229, batch-23
  residual cells), post-text identity/lower_0o + token_frame,
  scan_exact + scan_prefix_only (prefixes of seat-213 *maximal
  bases*, no 64-char base cap), mirror214. The scan pools also
  enter through different capture paths (361: harness offers from
  seats 121–129; 363: seat-213 `capture_seat` extracts), so pool
  identity is asserted nowhere in-tree.

Identical parts: post/token construction, mirror (both iterate
seat-214's 7 non-identity transforms × 4 shapings), cross/mask
exact and prefix bounds. Differing inputs, exactly two:

1. **`grey23_exact` exists only in 363.** 361's GROUPS contain no
   batch-23 seat. This is a genuinely wider family set, and it
   postdates the governing definition: agent-220 defines R1b as
   L36 rows "from batch-22 families" not in R0 (new families
   213–215); grey23 is batch 23. Under 220's text, 361's set is
   the conforming one and 363's inclusion is an unruled extension;
   under 363's own roster assignment ("11 families deduped vs
   R0"), 484 is the measured novel count. The tree contains both
   texts and no ruling between them.
2. **Scan-prefix derivation differs** (361: prefixes of all
   captured scan strings, bases capped at 64; 363: prefixes of
   maximal bases, uncapped, minus scan_exact). Whether this
   widens, narrows, or equals 361's scan-prefix set depends on
   the unasserted pool identity above; its clean/novel
   contribution is not printed in-tree either way.

## 3. Exact reason it cannot settle from artefacts in-tree

- The 173 gap cannot be attributed between grey23_exact and the
  scan-prefix derivation from anything in the tree: seat-363's
  per-family `novel_contribution` rows and seat-361's L36 `cell`
  rows exist only in the CI 48933814407 log; seats 523/524
  transcribed totals only. Attributing 173 to grey23 alone would
  be an invented count.
- Even with that split, picking 311 or 484 as *the* R1b count is
  a definition ruling (does batch-23 grey23 belong in R1b?), not
  a measurement. Seat 523 §5 and seat 588 §6.1 both name exactly
  this coordinator ruling as the missing artefact; batches 54–64
  contain no such ruling, only re-quotation of the carry.
- Knock-on cells stay UNSET with it: R1b novel-controls under the
  361 construction (overlap term unprinted, 524) and the R1b
  novel-subset gate-passers (588 §1). The 363-construction
  controls (novel M 357 / G 270 / N 349 / shuffled 434 /
  word_shuffled 103) remain quotable only inside 363, never
  against 311.

Propagation warning, found in-tree: batch-39 seat 382 already
conflates the definitions ("grey23 … inside R1b (novel 311
ceiling)") — grey23 is inside 484's set, not 311's. Unlabelled
R1b quoting stays blocked precisely because this error is live.

## 4. What would settle it (none done by this seat)

1. A coordinator/owner ruling: R1b = 220/361 family set (311
   governs; 484 retired to a labelled wider-set sibling), or
   R1b includes grey23 (484 governs; tier table, pricing
   2^30.9, and every downstream 311 quotation re-issued). Either
   ruling settles it; arithmetic cannot.
2. For attribution only (not required for the ruling):
   transcription of seat-363 `novel_contribution` rows from CI
   48933814407, splitting the 173 between grey23_exact and
   scan-prefix derivation.

Until (1) lands: **311 = seat-361-definition novel, 484 =
seat-363-definition novel, gap 173 definitional, label-or-don't-
quote.** Nothing here authorises a run; Run A unchanged
(NOT STARTED, solver UNBUILT, NO-GO).

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
