# Agent 363 — R1b (new L36 families) dedupe vs R0, counts only

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Census/dedupe
design + CI script only: no fragment, candidate, or scalar was
constructed for checking, oracle-checked, or printed; no local
run; no author contact; no shared-file edit; no commit from this
seat. This file contains **counts, lengths, placements, and
family labels only — no fragment strings**. Script:
`tools/ci/check_363_r1b.py`, pure stdlib, cap 100,000 distinct
(source, string) census objects, counts only, coordinator wires
it into batch-37 CI.

Sources read: agent-220 (tiers R0–R6, R1b definition, decision
rules D1–D8, pricing §1), batch-22 README (10/10 ran, CI
`48926232343` GREEN, anchors F = 169 real vs controls
202/254/267/228, seat-211 expansion truncated at cap, dedupe
duplicate excess 161), agent-350 §4 (batch-35 fragment routing:
census first, dedupe before pricing, controls before tier
admission, never direct grind, never join frozen R0),
`agents/ROSTER4.md` Batch 37 (seat 363), plus agents
211/213/214/215/219/318 for the family partitions and the Run B
count contract. Batch 35 yielded no fragments (its README:
HINT-NULL-AS-ENUMERATED, no fragment yield), so no batch-35
family enters R1b; seat 345's mirror-duplication lane
(X+X / 40-pick continuation, ≤360 offers) was specified but not
run or authorised and is **not** smuggled into this dedupe — it
would need its own pre-registration and controls first
(agent-350 §4 step 3).

## Verdict up front

1. **R1b is a subtraction, not a discovery.** R1b =
   (union of the 11 candidate L36 families below, real source,
   Base58-clean) **minus** R0's clean set, deduplicated across
   families. The script measures exactly that
   (`union source=real … novel_clean_vs_R0`, repeated as
   `r1b_pricing F_unique`), with the removed R0-overlap count
   printed beside it (agent-220 D6). Because the overlap is
   subtracted here, a later Run A null removes **0** further
   fragments from this set; R1b never joins or re-freezes R0.
2. **Genuinely new vs renamed is decided by string identity
   against R0 tiers, not by family name.** §2 classifies each
   family before any count exists; the script's
   `tier_overlap` rows (clean overlap vs R0 tier 1 / tier 2 /
   tier 3 / novel) are the measurement that confirms or refutes
   the classification. A family whose novel-clean count is 0
   contributes nothing to R1b and its row is closed as an R1b
   row — that says nothing wider about its hypothesis.
3. **New to R1b ≠ new evidence.** Every family here is a
   re-reading of already-declared extracts (grey, post-text,
   mirror) whose full-string lanes are null as enumerated. The
   fragment lane is a different claim (interior substring at
   p = 2..9), which is why these strings are worth a priced
   union search at all — but their census yield, clean rate, or
   novelty count is sizing information, never signal
   (agent-350 §4). Controls are censused identically, reported
   separately, and never searched.

## 1. What the script measures

**R0 reconstruction (anchors asserted).** Seat 196's own
machinery, not re-derived: tier 1 = batch-13 seats 121–129
declared L36 extracts captured via its capture stub (E2 literal
frames excluded); tier 2 = canonical repaired frames over
seats 131–136/139 middles; tier 3 = seat-132 head-rule and
seat-134 placement extensions. Printed per source (real,
control_M/G/N/shuffled): distinct, `F_clean`, tier-1+2 F, and
per-tier F. Asserted anchors: real distinct 1586, real tier-1+2
F = 66, grand F = 169 real / 202 / 254 / 267 / 228 controls
(batch-22 README). A red anchor means reconstruction drift and
voids every dedupe count below it — diagnose from the printed
`r0` rows, do not re-baseline.

**Candidate families (11), all L36, declaring scripts' own
generation:**

| Family | Generation (reused, not re-derived) | Controls |
|---|---|---|
| `cross_exact` | seats 101–120 exact L36 offers (211 tier A capture) | M/G/N/shuffled |
| `mask_exact` | seats 131–136/139 exact L36 offers (211 tier A) | M/G/N/shuffled |
| `grey23_exact` | seats 221–227/229 exact L36 offers (batch-23 residual cells; 228 is the L37–40 census, excluded) | M/G/N/shuffled |
| `cross_prefix_only` | L36 prefixes of distinct captured strings length 37–64 (211 tier B), minus `cross_exact` | M/G/N/shuffled |
| `mask_prefix_only` | same derivation, mask seats, minus `mask_exact` | M/G/N/shuffled |
| `post_text_identity` | sliding L36 windows over the 267-char post pool (215 family A) | shuffled, word-shuffled |
| `post_text_lower_0o` | same windows, lowercase + `0→o` repair (215 family A) | shuffled, word-shuffled |
| `token_frame` | canonical repaired frames, 54 word-boundary middles (215 family B; literal frames never clean, excluded) | shuffled, word-shuffled |
| `scan_exact` | seats 121–129 exact L36 extracts (213; E2 excluded as in 196) | M/G/N/shuffled |
| `scan_prefix_only` | L36 prefixes of maximal bases (213), minus `scan_exact` | M/G/N/shuffled |
| `mirror214` | L36 prefixes of shaped 40-char dihedral reading streams, identity excluded (214: 7 transforms × 9 streams × 4 shapings = 252 offers/source) | M/G/N/shuffled |

Declared order for novel-contribution accounting is agent-220's
family prior (grey > post-text/token-frame > scan > mirror,
exact before prefix-derived within grey). Novel contribution in
that order is order-dependent by construction; the multiplicity
histograms are the order-free record.

**Rows printed, counts only:**

- Per family × source: offers-or-bases, distinct generated /
  censused, truncated, `F_clean`, clean rate, overlap vs
  same-source R0 (distinct and clean), novel clean vs R0.
  `control_word_shuffled` has no R0 of its own; its overlap is
  vs real R0 and labelled cross-source attribution only.
- `tier_overlap` per family (real): clean overlap vs R0
  tier 1 / 2 / 3 and novel — the renamed-dead diagnosis.
- `d4` per family: real distinct/F vs pooled same-family
  control distinct/F and clean rate, expected clean count,
  binomial upper-tail p Bonferroni-corrected across the 11
  families, flag iff corrected p < 0.001 (agent-220 D4).
  Reordering signal within the tier only; clean strings inside
  a family are not independent (overlapping windows, nested
  prefixes), so the flag is a ranking heuristic, never signal,
  and no flag or deficit demotes or removes an F > 0 row.
- `union` per source: candidate-union distinct/F, R0-overlap
  clean, novel clean. The real novel-clean union is **R1b
  `F_unique`**; control unions are attribution only, never
  searched, and control novel counts are not subtracted from
  real (different R0-overlap structure; agent-219 reading).
- `novel_contribution` per family (novel clean, and novel in
  declared order; asserted to sum to R1b `F_unique`) and
  `multiplicity`: novel-clean fragments by number of producing
  families (1 / 2 / 3 / 4+) and by coarse independence group
  (grey / post-token / mirror, 1–3). Cross/mask/grey23/scan
  share grey semantics, so multiplicity inside grey is **not**
  agent-220 D5 independence; only coarse-group multiplicity
  ≥2 promotes within the tier.
- Family × family real clean-overlap matrix (counts only).
- `r1b_pricing`: agent-220 §1 at L36, p = 2..9, baby exponent
  26 — giant and total exponent from measured `F_unique`
  (scale: `F_unique` ≈ 947 prices G ≈ 32; Run-A class per
  fragment). Sizing only; no search runs in CI.

**Cap and truncation.** 100,000 distinct (source, string)
objects, admitted R0 first, then real families in declared
order, then controls source by source. The cap is raised from
the 20,000 census precedent because this is the final dedupe:
seat-211's expansion truncated at 20,000 (batch-22 README), and
a truncated row is a lower bound with closure scope void
(agent-220 D2). Truncation is counted per family/source and as
a union total and printed either way; if any real row truncates,
its counts are lower bounds and the census is re-run split or
cap-raised before any closure claim quotes it. Generation is
bounded by the declaring seat scripts, all previously CI-green.

## 2. Genuinely new vs renamed dead (pre-registered, before counts)

| Family | Classification | What the counts must show |
|---|---|---|
| `scan_exact` | **Renamed R0 tier 1 by construction** (same seats, same E2 exclusion as 196). Included as the control row for the dedupe itself. | Novel clean = 0, tier-1 overlap = its full clean count. Nonzero novel = reconstruction drift or definition difference — investigate, never celebrate. |
| `mask_exact` | **Partially renamed.** Canonical frames are R0 tier 2; head-rule/placement frames are tier 3; exact offers beyond those constructions (other heads as offered, literal frames — never clean) are the only possible novelty. | Tier-2 + tier-3 overlap accounts for most clean; novel clean is the genuinely unsearched remainder, if any. |
| `token_frame` | **Partially renamed, same construction.** Word-boundary middles that coincide with batch-14 admitted middles reproduce tier-2 canonical frames exactly (215 overlap note); the rest are new strings from a declared construction. | Tier-2 overlap > 0 expected; novel clean = middles outside the mask union. |
| `cross_exact`, `grey23_exact` | **Genuinely new generation paths vs R0** (seats 101–120 and 221–229 were never in the 196 census), but hypothesis-wise re-readings of grey extracts already null as full-string oracle candidates. New strings, not new evidence. | Novel clean is their R1b contribution; overlap with R0, if any, is coincidental string collision, measured not assumed. |
| `cross_prefix_only`, `mask_prefix_only`, `scan_prefix_only` | **New strings, declared derivation.** Length-reading of longer declared extracts (211 tier B / 213 maximal bases), partitioned to exclude anything already exact-offered. Not subsumed by R1: an L37–40 null does not close its L36 prefix (agent-220 D6 converse is false); an L36 search at p covers the longer string at the same start. | Novel clean priced as R1b; subsumption accounting vs R1 lengths is seat 362's, not assumed here. |
| `post_text_identity`, `post_text_lower_0o` | **Genuinely new family vs R0** (all-offset sliding windows were never censused as fragments; 215). Overlap with mask/token families is measured in the matrix, not assumed away. | Novel clean vs R0; D4 flag read against shuffled/word-shuffled controls only — the two post controls preserve the pool character multiset, so any excess is order, not charset. |
| `mirror214` | **New strings, demoted family.** Identity reading excluded, so not renamed scan; batch 16 demoted mirror to imagery-only and this census does not revive it (214's own reading). Inclusion is inventory completeness: exclude by recorded count, not by omission. | Novel clean enters R1b at mirror's family-prior position (last); a D4 flag would reorder within tier only and would not un-demote mirror. |
| Seat 345 duplication, 341 mask, 342 `0`/lowercase | **Not R1b rows.** No L36 yield was enumerated (341/342 yields are ≤5-char runs, refused routing per agent-350 §4; 345's lane is unrun and trigger-gated). | Absent from the script by design; adding any of them is a new lane needing pre-registration + controls, not a dedupe edit. |
| Controls (all) | **Never R1b.** Attribution and D4 baseline only. | Control novel-clean counts printed for scale; controls searched = 0 always. |

## 3. Decision rules (fixed before CI counts exist)

- **D1:** family novel-clean = 0 (truncated = 0) → row closed
  as an R1b row, contributes 0 to `F_unique`; nothing wider
  closes.
- **D2:** any real truncated > 0 → all affected counts are
  lower bounds; no closure claim quotes them until re-run
  split/cap-raised with truncated = 0.
- **D4:** flag → promote within R1b only. No flag, or a clean
  deficit vs controls, removes nothing: F > 0 rows are searched
  because the search is decisive, not because the census
  separated.
- **D5:** coarse-group multiplicity ≥2 promotes within R1b;
  within-grey multiplicity promotes nothing.
- **D6:** identical novel fragments searched once (union
  accounting above); R0 overlap already removed with count —
  Run A's verdict, whenever it runs, does not change R1b's
  frozen count.
- **Pricing/band:** `r1b_pricing` total exponent ≤32 =
  same-session Run B class; 32–35 = deliberate long session
  rule; >35 = subset by rank (family prior, coarse
  multiplicity, D4) with deferred count recorded, deferred ≠
  closed (agent-220 D7). Seat 361's ranked table and seat 370's
  synthesis consume these counts verbatim — no estimated cells.
- **Routing:** R1b runs only inside Run B (R1 → R1b → R2),
  after Run A completes, under agent-318's session pack and
  owner approval. Nothing here authorises a run, a grind, or
  author contact.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. No count in
this file beyond the cited R0 anchors is measured; every R1b
count is UNSET until batch-37 CI runs the script — unset is not
zero, and no family row may be quoted as empty before then.

## Next step (exact)

Coordinator: (1) wire `tools/ci/check_363_r1b.py` into
batch-37 CI as a temporary step, counts only; (2) on green,
record verbatim the `r0` anchor rows, per-family novel-clean
and `tier_overlap` rows, `union source=real novel_clean_vs_R0`
(= R1b `F_unique`), multiplicity histograms, D4 flags,
truncation totals, and `r1b_pricing`; on red, the printed rows
are the diagnosis (anchor drift first); (3) hand the counts to
seat 361's ranked tier table and seat 370's synthesis with the
§2 classification attached, so renamed rows (above all
`scan_exact`) are never summed as new coverage; (4) remove the
temporary CI step after the verdict, per programme convention.
Run A remains frozen and unmutated; Run B sequencing is
agent-318's tree, unchanged by this seat.
