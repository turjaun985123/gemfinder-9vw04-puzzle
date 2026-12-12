# Agent 340 — Batch 34 synthesis pre-registration: seat-240 trigger (i) + construction-prior update (Batch 34, seat 340)

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
Pre-registration/synthesis design only: no script, no local run, no
candidate constructed, checked, or printed, no author contact.
Siblings 331–339 had **not landed** at writing time
(`experiments/batch-34/` was empty); nothing below asserts, predicts,
or pre-counts their results. Every sibling cell is `PENDING` until
the coordinator fills it from a landed file. This seat fixes, in
advance, how whatever they produce must be judged — so the batch
close cannot move the goalposts after seeing a fingerprint match.
Sources read for this seat, by assignment: agent-240 (Batch 24,
generator verdict design), the batch-26 construction verdict
(batch-26 README; agents 259–260 for the weights and flip rules it
summarises), and ROSTER4 Batch 34 (seats 331–340).

**Default verdict entering Batch 34: generator = provenance-only,
CLOSED as a key-recovery lead (agent-240 §2); construction =
D-BOTH-STRAINED / NULL LEADS, P-STRAINED as simulated, judgement
weights K 6.4% / P 5.5% / N 88.1% (batch-26 README; ROSTER4
Batches 36/40 carry the same baseline). Batch 34 is an artefact
provenance batch (font, JPEG encoder, palette, layout geometry,
hint-media metadata, post typography, letter-cycle source order,
colour-assignment provenance, tool-class synthesis). Provenance
detail is an explicit non-trigger in agent-240 §2. The expected
close is therefore: trigger (i) NOT FIRED, generator still CLOSED,
construction weights moved at most by a small, dependence-discounted
judgement delta — with the batch's real product being a priced
tool-class fact that schedules better questions later (ROSTER4
seat 385), not a reopened lane.**

Bookkeeping note for the coordinator: agent-259's K 6.4 / P 5.5 /
N 88.1 was computed *entering* Batch 26 (from Batch 25's close),
and its §4 conditional row for P-STRAINED would have moved the
weights further; the batch-26 README close and ROSTER4 nevertheless
carry 6.4 / 5.5 / 88.1 as the operative baseline. This seat uses
the ROSTER4 baseline as given and does **not** re-apply 259 §4
retroactively. If the coordinator intended the conditional delta to
be applied, that correction belongs in the batch-34 README (or
Batch 36, seat 360) stated explicitly — not silently inside a
Batch 34 delta.

## 1. What Batch 34 can and cannot decide

ROSTER4 Batch 34 assignments: 331 grid font vs candidate tool
defaults (null stated first); 332 JPEG quantisation/encoder
fingerprint of `puzzle.jpg`; 333 exact palette values vs
tool-default palettes (M/G/N/O + pink/white); 334 pair-unit layout
geometry vs the seat-235 machine (crop/continuation evidence);
335 hint-media provenance (GIF/MP4/JPG metadata + encoder
fingerprints); 336 post-text typography + token placement
provenance; 337 letter-cycle two-block provenance (source-order
tool/text fingerprint, seat-239 follow-up); 338 colour-assignment
provenance (why M/G/N/O, tool palette vs author choice);
339 tool-class prior synthesis (named tool / narrowed class /
provenance null, LR priced); 340 this synthesis.

Three separations govern everything below:

1. **Renderer ≠ generator.** Font, palette, layout, and JPEG
   encoder identify (at most) how the artefact was *drawn and
   saved*. Seat 240's trigger (i) is author/tool evidence *naming
   the generator or tool* in a way that makes a named pipeline
   testable (its example: answers to seat 188's P5 questions —
   code vs spreadsheet vs AI, and if AI, code or raw text). A
   spreadsheet-default font does not show a spreadsheet generated
   the digits; a code-editor palette does not show code generated
   them. Agent-240 §2 lists "renderer/provenance detail" as an
   explicit non-trigger, whatever its statistical dress.
2. **Tool class ≠ construction direction.** K = key-first retrofit
   with a recoverable fixed extraction; P = puzzle-first ditto;
   N = operational null, no recoverable fixed extraction as
   intended (agent-259 §1). In all three worlds the author used
   *some* tool to render and post the artefact, so a tool match is
   expected under K, P, and N alike and carries LR ≈ 1 for
   direction unless the specific finding bears on the *order of
   operations* (see §5). Compatibility is capped at LR ≤ 2 in
   advance and flips nothing at the top (agents 259 §5, 260 §4).
3. **Identification ≠ key relevance.** Even a named tool, and even
   (outside this batch's scope) exact reproduction of all 525
   digits, is provenance until independent evidence ties
   seed/parameters to key material (agent-240 §§2, 5). No Batch 34
   wording may blur "we know what drew it" into "we are closer to
   the key". The digits are already known exactly; regenerating
   them adds no key bits absent a seed–key link.

## 2. Seat-240 trigger (i): verdict states for Batch 34

Trigger (i) verbatim in substance (agent-240 §2, trigger 1):
author/tool evidence naming the generator or tool. It is one of
exactly three exhaustive reopen triggers; Batch 34 may not add a
fourth, and triggers (ii) exact reproduction and (iii) seed–key
linkage are not in this batch's scope — no seat 331–339 is assigned
to construct a pipeline, search a seed, or check candidates, and
none may be credited with trigger (ii)/(iii) by implication.
The batch close must land in exactly one of these states:

| State | Meaning | Entered only by |
|---|---|---|
| **T1-NOT-FIRED / CLOSED** (default) | Provenance null, generic match, or author-choice explanation at least as plausible as tool-default. Generator remains provenance-only and closed; no generator seats, no seed search. | Any outcome not meeting the rows below; also the landing state for null/noise results. |
| **T1-NARROWED-ONLY / CLOSED** | Tool class genuinely narrowed with a priced LR (seat 339), but nothing names a digit-generation pipeline. Still closed. The product is a schedule fact: it sharpens the Batch 39 generator/tool question (seat 385) and Batch 36's discriminator list. | Seat 339 naming a narrowed class with null-first, counts, and dependence stated (§3), short of the T1-FIRED bar. |
| **T1-INCONCLUSIVE / CLOSED** | A claimed match that cannot be priced: no null stated first, candidate tool set chosen after seeing the artefact, dependence between seats unresolved, metadata absent/stripped in a way that is ambiguous, or siblings missing at close. Recorded as such; authorises nothing. | Any material deviation from §3; missing bookkeeping never upgrades a verdict. |
| **T1-FIRED / REOPENED (scoped)** | Evidence names the generator/tool specifically enough that a *named, testable* digit-generation pipeline exists. Reopening authorises testing that named thing in one bounded pre-registered batch (ROSTER4 pre-emption rule), not a general generator programme. | All of §3's fired-bar conditions, jointly. |
| **IDENTIFIED** | Named pipeline + seed reproduces all 525 digits exactly in CI (trigger ii). | **Not reachable by Batch 34 as rostered.** Any exact-reproduction claim arising anyway is judged by agent-240 §5 in CI before the word is used; 524/525 is a miss. |

Explicit non-triggers for Batch 34, however clean the match: a font
or palette equal to some tool's default when other tools (or an
author picking common values) predict the same; a JPEG quantisation
table shared by a family of encoders; metadata that dates or
versions a file without naming a generation process; hint-media
encoder fingerprints (they provenance the hints, not the grid
digits); token placement that is merely tidy; M/G/N/O having a
plausible author-chosen reading; seat 339's synthesis restating
331–338 (a synthesis is not independent evidence); any sibling's
intuition that a tool "feels author-plausible" without a named,
testable pipeline. CLOSED+F9 (agent-240 §3 repeat-clustering
pricing) is not a Batch 34 state: no seat here runs that test, and
provenance results neither earn nor remove F9.

## 3. The T1-FIRED bar (all conditions, jointly)

Artefact evidence alone will rarely clear this bar, and that is by
design: trigger (i) was written for author/tool evidence naming the
generator, and agent-240 §4 already prices renderer detail at zero.
To fire, the close must show **all** of:

1. **Named thing**: a specific tool/generator (not a class, not a
   family resemblance) stated with the specific generation process
   it implies for the digit stream — what would be tested, with
   what parameters, in the bounded follow-up batch.
2. **Null stated first, candidate set fixed in advance**: the
   seat's null (author choice / generic defaults / multiple tools)
   and its candidate tool set were declared before matching, per
   ROSTER4's "(null stated first)" for 331, applied batch-wide.
   A candidate set assembled around the observed artefact voids
   the LR and caps the state at T1-INCONCLUSIVE.
3. **Priced, counts-only**: match counts against the candidate set
   and against the null, with an LR whose denominator is the null
   — not "matches tool X" alone. A match every candidate predicts
   has LR 1 however exact it looks.
4. **Independent corroboration across dependence groups** (§4):
   at least two groups (renderer / encoder / text-source) pointing
   at the same named tool, with dependence inside each group
   counted once. One group's bundle, however many seats report it,
   is one observation.
5. **Generation, not just rendering**: the evidence must bear on
   how the *digits/letters were produced*, not only how they were
   drawn, coloured, compressed, or posted. If the named tool is a
   renderer, the close must state the extra premise linking
   renderer to generator and price it; an unpriced premise caps
   the state at T1-NARROWED-ONLY.
6. **No cheaper author-choice account left standing**: deliberate
   choice, copying a common default by hand, or post-processing
   (re-save, screenshot, platform recompression) must be priced
   and beaten, not ignored. Platform recompression in particular
   must be excluded before a JPEG fingerprint is credited to the
   author's tool (seat 332/335).

Failure of any one condition ⇒ at most T1-NARROWED-ONLY (if priced)
or T1-INCONCLUSIVE (if unpriceable). There is no "mostly fired".

## 4. Per-seat evidence table (template — coordinator fills from landed files)

Dependence groups, fixed in advance: **R** renderer bundle
(331 font, 333 palette, 334 layout, 338 colour assignment — plausibly
one tool choice, counted once); **E** encoder bundle (332 JPEG,
335 hint-media metadata/encoders); **T** text/source bundle
(336 post typography/token placement, 337 letter-cycle source
order). Seat 339 aggregates 331–338 and adds **no** independent LR.
Seats 334 and 337 are the only assignments whose findings could
bear on construction order (§5); the rest are provenance unless
they clear §3.

| Seat | Question (ROSTER4) | Group | Null stated first? | Result (counts only) | LR vs null (direction, size) | Trigger-(i) relevance | Construction relevance | Verdict contribution |
|---|---|---|---|---|---|---|---|---|
| 331 | Grid font vs candidate tool defaults | R | PENDING | PENDING | PENDING | renderer only unless §3.5 met | none expected | PENDING |
| 332 | JPEG quantisation/encoder fingerprint | E | PENDING | PENDING | PENDING | encoder only; exclude platform recompression (§3.6) | none expected | PENDING |
| 333 | Exact palette vs tool-default palettes | R | PENDING | PENDING | PENDING | renderer only unless §3.5 met | none expected (colour post-hoc already priced, batch-25/259 B3 — do not re-charge or re-credit) | PENDING |
| 334 | Pair-unit layout vs seat-235 machine; crop/continuation | R | PENDING | PENDING | PENDING | layout only unless §3.5 met | **possible**: crop/continuation bears on composed-to-size vs cropped-from-larger (§5) | PENDING |
| 335 | Hint-media metadata + encoder fingerprints | E | PENDING | PENDING | PENDING | provenances hints, not grid digits | none expected | PENDING |
| 336 | Post typography + token placement | T | PENDING | PENDING | PENDING | post surface, not generator | weak at most: token handling already priced (259 B2 — no double count) | PENDING |
| 337 | Letter-cycle two-block source order (239 follow-up) | T | PENDING | PENDING | PENDING | source-order fingerprint; nearest to generation in this batch | **possible**: text-first vs grid-first order (§5) | PENDING |
| 338 | Colour assignment M/G/N/O: tool palette vs author choice | R | PENDING | PENDING | PENDING | renderer/author-choice discrimination | none expected (see 333 note) | PENDING |
| 339 | Tool-class prior synthesis, LR priced | — (aggregate) | PENDING | PENDING | PENDING (must not double-count R/E/T) | names tool / narrowed class / provenance null | only via 334/337 inputs, stated as such | PENDING |
| 340 | This pre-registration | — | — | 0 candidates, 0 hits | LR 1 (a design is not evidence) | fixes §§2–3, 5–6 | fixes §5 template | — |

Rules for filling it: a seat that has not landed stays `PENDING` /
undecided at close, never interpolated as a null or a match; a
result without counts and a stated null is recorded as unpriced
(T1-INCONCLUSIVE input); if 339's LR contradicts a sibling's own
counts, the sibling counts stand and 339 must show which input
diverged, else the tool-class claim is INCONCLUSIVE.

## 5. Construction-prior update table (template)

Baseline (operative, judgement): **K 6.4% / P 5.5% / N 88.1%**;
odds N:K ≈ 13.7, N:P ≈ 16.1, K:P ≈ 1.18 (agent-259 §3). Flip
criteria unmoved (agents 249/259/260): K on top needs LR ≥ 20
(K over N), P on top needs LR ≥ 30 (P over N); declaration grade
(≥ 2/3) needs LR ≈ 29 (K) / ≈ 35 (P); K/P order flips on
LR ≥ 1.18 for P over K — a coin-flip margin, so an order flip
alone is reported as nominal, never as a direction verdict.
"Interesting/close" is LR ≤ 2 in advance. Deltas are judgement
log₁₀, correlation-discounted (259 used d = 0.5); the coordinator
states the discount used and labels every delta judgement, per
ROSTER4 Batch 36's "judgement LRs labelled".

Conditional pricing, fixed in advance (not evidence):

| Batch-34 outcome class | Δlog₁₀ K | Δlog₁₀ P | Δlog₁₀ N | Posterior K / P / N | Reading |
|---|---:|---:|---:|---|---|
| Provenance null / generic match (T1-NOT-FIRED) | 0 | 0 | 0 | 6.4 / 5.5 / 88.1 (unchanged) | Expected close. A null here is not evidence for N: some tool was used in every world, and failing to name it discriminates nothing. No confirm-and-park credit. |
| Tool class narrowed, renderer/encoder only (T1-NARROWED-ONLY, groups R/E) | ___ | ___ | ___ | ___ / ___ / ___ | Each \|Δ\| capped small (compatibility LR ≤ 2 total, before discount); direction LR ≈ 1 unless §3.5's generation premise is priced. Product is a schedule fact for seat 385. |
| Order-bearing finding via 334 and/or 337, priced vs stated null | ___ | ___ | ___ | ___ / ___ / ___ | The only rows that may move K vs P materially. Must state which order it evidences (below), its LR, and dependence between 334/337 if both fire. Still capped by the flip LRs: no provenance finding in this roster plausibly reaches LR 20/30, so N stays on top; say so plainly if so. |
| T1-FIRED (named generator/tool, §3 cleared) | ___ | ___ | ___ | ___ / ___ / ___ | Reopens a *scoped generator test*, not construction direction by itself. Direction moves only if the named pipeline is itself K-shaped or P-shaped, stated and priced separately. |
| Unpriceable / missing siblings (T1-INCONCLUSIVE) | 0 | 0 | 0 | unchanged | Missing evidence never moves weights in either direction. |

What an order-bearing finding would have to look like (examples of
the *shape*, not predictions): 334 showing the grid is a crop of a
larger generated stream (continuation evidence at the boundary)
would strain composed-to-size accounts and must be priced against
the dimensions-coincidence/crop cost already charged in 259 B3 —
new evidence may retire that cost, but may not also claim fresh
credit for the same observation; 334 showing exact composed-to-size
layout with no continuation would do the reverse, symmetrically.
337 showing the letter cycle's two blocks derive from a source text
ordered before the grid existed would be P-shaped (design/text
first); showing the blocks are a by-product of grid traversal would
be K/N-shaped. Either way the seat must name the rival order, price
both, and report counts — a one-sided "consistent with P" is
compatibility, LR ≤ 2.

Double-count guards: colour/palette findings (333/338) may not
re-spend or refund 259 B3 (colour post-hoc) without new
discriminating evidence stated as such; token placement (336) may
not re-spend 259 B2; layout dimensions (334) may not re-spend
259 B3's dimensions half except via the crop/continuation
discrimination above; 339 contributes no delta beyond its inputs;
R-group seats jointly contribute at most one tool-choice delta.

## 6. Reopen vs schedule fact — the line, stated plainly

**Reopens the generator lane** (scoped, one bounded pre-registered
batch, ROSTER4 pre-emption): only T1-FIRED per §3 — a named
generator/tool with a testable digit-generation pipeline, null-first
priced, corroborated across dependence groups, bearing on
generation rather than rendering. Triggers (ii)/(iii) would also
reopen, but Batch 34 as rostered cannot produce them; if a sibling
claims one anyway, agent-240 §5 governs and the claim is verified
in CI before any verdict word changes.

**Reopens / materially moves the construction lane**: only an
order-bearing, priced finding (§5, seats 334/337 shape) — and even
then "moves" means a labelled judgement delta against
K 6.4 / P 5.5 / N 88.1, with N remaining on top unless the LR
reaches the pre-registered 20/30 flip class, which no seat in this
roster is designed to reach. A K/P order flip at LR ≈ 1.18 is
nominal and must be worded as such.

**Schedule fact only** (valuable, but moves no lane): a narrowed
tool class, an encoder family, a font/palette match, dated
metadata, a tidy token placement, an author-choice colour reading.
These schedule future work — they sharpen seat 385's generator/tool
question, Batch 36's discriminator list (seats 351–360), and the
Batch 39 decision pack — and the roster then proceeds to Batch 35
as written. Recording a schedule fact as a reopened lane, or
spending Batch 35 seats on generator variants because a font
matched, is exactly the goalpost move this pre-registration exists
to prevent. Dead lanes (generator families as enumerated) are not
re-spent without their named trigger (ROSTER4 header).

## 7. Batch-34 close protocol (coordinator checklist)

The batch README must record, before any verdict sentence:

- Actual seats ran (x/10) and cumulative count; planned seats are
  not ran seats. Siblings missing at close are named missing.
- CI run id and verdict (green/red, first push or after fixes),
  verified at job level; "still running" stated plainly instead of
  a verdict resting on unverified CI.
- Per-seat counts in the established form (generated / checked /
  duplicates / truncated / hits / relation_hits) where a script
  ran, and 0 candidates stated explicitly where the design forbids
  them — provenance seats are expected to check 0 oracle
  candidates; any candidate checking is named as a deviation.
- The §4 table filled from landed files, dependence groups R/E/T
  applied, 339's aggregation shown without double-counting.
- The trigger-(i) state in §2's vocabulary only, with §3's six
  conditions itemised if T1-FIRED is claimed.
- The §5 delta row used, discount stated, judgement LRs labelled,
  posterior weights vs K 6.4 / P 5.5 / N 88.1 — or "unchanged"
  stated explicitly. The §0 bookkeeping note (259 conditional row
  vs operative baseline) resolved or carried forward by name.
- Hits stated as a number; if hits = 0, "NOT SOLVED" stated
  plainly. A hitting candidate, if one ever occurs, is never
  printed or committed; it is reported as a hit count and handled
  outside the repo. No author contact from any seat.

If the close cannot fill an item, the README says so and the
verdict defaults to T1-NOT-FIRED / CLOSED with weights unchanged
(or T1-INCONCLUSIVE for an unpriceable claimed match). Missing
bookkeeping never upgrades a verdict.

## 8. What would change my mind

Exactly §3, and nothing cheaper: evidence naming the generator/tool
with a testable generation pipeline, priced null-first and
corroborated across dependence groups — or, on the construction
axis, a priced order-bearing finding from the 334/337 shape of
evidence. Short of those, Batch 34's honest product is a priced
provenance fact that makes the eventual author question (seat 385,
owner-approval-gated, no contact from any seat) sharper. That is
worth the batch. It is not a reopened lane, and the close must not
call it one.

## Candidates checked

0. No candidate was constructed, checked, or printed in this seat;
no simulation or local run was performed. Sibling results were not
read (none had landed), predicted, or counted.

## Hits

0. Puzzle remains NOT SOLVED.

## Next step

Coordinator: fill §4 from seats 331–339 as they land, close Batch 34
by the §7 checklist, and carry the resulting state — expected
T1-NOT-FIRED or T1-NARROWED-ONLY, generator CLOSED, construction
weights unchanged or moved only by a labelled §5 delta — into the
batch README verbatim. Roster proceeds to Batch 35 unless §3 fires,
in which case one bounded pre-registered batch tests the named
pipeline first. No commit or push from this seat.
