# Agent 349 — Batch-wide multiplicity + author-plausibility prior audit for seats 341–348 (Batch 35, seat 349)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Pre-registration /
audit-design only: no script, no local run, no candidate constructed
or checked, no search, no author contact, no shared file edited, no
commit from this seat. Counts, rules, and arithmetic illustrations
only — no key material, fragment strings, or scalars.

Assignment: `agents/ROSTER4.md` Batch 35, seat 349, designed in
`experiments/batch-30/agent-300.md` Batch 35 entry ("multiplicity
priced batch-wide, design-only default"; entry gate = new formal
class, parameter source in hint text, declared cap, matched controls,
separation metric, author-plausibility prior — a seat without all
five is design-only and checks 0). Rules inherited, not chosen here:
agent-280 §2.2 (separation bar), §2.4 (author plausibility), §4
(fragment-yield routing), §5 (prior independence; lower prior wins),
§6 (verdict vocabulary, capped Δ); agent-290 §2.2 (chance-rate /
multiplicity discipline); agent-303 §§1–5 (LR thresholds, theme
LR = 1, one-evidence-event aggregation, capped Δ, routing);
agent-300 §5 (round-wide bookkeeping). Contradictions and hint
themes: `PUZZLE.md`, `HINTS.md`.

**Sibling status at writing:** when drafting began,
`experiments/batch-35/` contained only `agent-347.md` and
`agent-350.md` (341–346, 348 not yet landed; further siblings
landed while this file was being written). This seat read **no**
sibling file for content: an audit
whose priors or multiplicity price were fitted to a sibling's result
would be a posterior label, not a pre-registration (280 §5). Nothing
below asserts, predicts, or pre-counts any sibling result. Every
sibling cell is `PENDING` until the coordinator fills it from a
landed file; a seat with no landed result stays undecided, never
interpolated as a null. If a landed sibling contradicts a rule here,
the contradiction is recorded as a deviation with its downgrade
(§7) — it does not license picking the more favourable rule after
the fact (303, sibling-status rule).

## 0. State entering Batch 35 (not re-litigable by formalisation)

- 340 programme seats ran (batches 31–34 each 10/10), hits 0,
  NOT SOLVED; prize unmoved 2026-12-12 (batch-33 README, seat 329).
- Direction D-BOTH-STRAINED / NULL LEADS, judgement weights
  **K ≈ 6.4%, P ≈ 5.5%, N ≈ 88.1%** (seat 259, carried verbatim
  through batches 31–34; the 259 conditional-row discrepancy flagged
  in batch-34 README is unresolved and is not settled here).
  Flip bars: LR ≥ 20 (K over N), LR ≥ 30 (P over N), reachable only
  by a pre-registered control-beating separation, a
  parameter-bearing author answer, or a hit (303 §1). Compatibility
  LR ≤ 2 flips nothing; theme LR = 1, Δ = 0.
- Batch 31: `INTAKE-NOT-LANDED` — breakdown not landed, LR = 1
  schedule fact; 303's ceilings therefore still govern any future
  statement, and no Batch 35 seat may borrow authority from a post
  that does not exist in the record. Batch 32: MITM Run A design
  ready, solver unbuilt, real run NO-GO, frozen R0 / F = 169 /
  p = 2..9. Batch 33: `SURFACE-INCONCLUSIVE`, no new operational
  item. Batch 34: provenance null at named-tool level, generator
  CLOSED provenance-only, weights unchanged.
- Dead lanes stay dead without their named trigger (300 §1): grey
  residual, generator families, encoding zoo as enumerated
  (batch 28), algebra as enumerated (batch 29). Batch 35's specific
  hazard is re-running those lanes under hint vocabulary — mask,
  mirror, rainbow, BSGS, skip. A renamed dead lane is a duplicate:
  zero coverage (300 Batch 35; 280 E6).

**The question Batch 35 can answer is narrow:** does any *new formal
class* — exact operation, parameter sourced from hint text, cap,
matched controls, metric, prior, all frozen before any check —
separate from each control family at the batch-wide multiplicity
price, or yield a tier-length fragment source that survives dedupe
and seat-220 pricing? Formalising a contradiction is not resolving
it. A batch in which every seat formalises cleanly and nothing
separates is a clean, expected-possible result, stated plainly.

## 1. The unit of account: what a "formal class" must declare

Multiplicity and priors cannot be audited over prose. Each seat
341–348 must decompose its work into declared rows, one per formal
class, each row stating before any check:

1. **Class identity:** exact operation; input stream/artefact;
   every parameter with its source quoted from hint text (a
   parameter supplied by seat ingenuity demotes the row to
   design-only, checking 0 — 303 §2, operational row).
2. **Variant axes:** every axis the seat will vary (offset,
   direction, alphabet/case rule, indexing base, length, placement,
   N candidate, reading order, …) with the frozen value list per
   axis. The variant count is the product of axis sizes actually
   examined, not the number the seat chooses to report.
3. **Output class** (280 §2.1): direct / fragment / hash-input /
   structural / readable — exactly one primary class per row.
   Drifting between classes after seeing output makes the row
   inconclusive for every class touched.
4. **Metric + direction + threshold**, frozen; **controls**
   (M/G/N/shuffled or matched null preserving everything the class
   does not claim to read, 280 §2.2(2)) with replicate counts
   sufficient to resolve p < 0.001, or an analytic null stated in
   advance (280 §2.2(5)).
5. **Cap** (oracle checks / candidates generated), **prior** in one
   of the three types of §4 with source and sensitivity range, and
   **dedupe statement** against prior lanes (§3).
6. **Readings considered and discarded** (§2.3): semantic
   alternatives examined en route to the frozen class, counted.

A row missing any of 1–5 is design-only: it checks 0, contributes
0 triples, and its formalisation is exposition (LR = 1). That is a
legitimate Batch 35 outcome — the batch is design-default — but it
must be labelled, not dressed as coverage.

## 2. One multiplicity budget for the whole batch

### 2.1 The budget and how seats share it

There is **one** family-wise budget for Batch 35, not eight seat
budgets. The separation threshold is corrected p < 0.001
**batch-wide** (280 §2.2(3); 290 §2.2(3)): the coordinator sums
declared triples over seats 341–348 *before* any p-value is quoted,
and the per-triple threshold is 0.001 / M_batch. A seat quoting an
uncorrected or per-seat-corrected p has quoted nothing.

- **Triple definition:** (formal class × variant × metric), where
  metric includes direction and threshold choice. Scanning a
  threshold, an N, an offset, or a length until something appears
  pays the full scan (290 §2.2(3)). Variants discovered mid-run are
  counted in the price or the row is inconclusive — no third
  option (280 §2.2(1)).
- **Illustration only** (not sibling counts): M_batch = 8 ⇒
  per-triple p < 1.25×10⁻⁴; M = 80 ⇒ 1.25×10⁻⁵; M = 800 ⇒
  1.25×10⁻⁶. Eight seats each running "one quick test" at ten
  variants × two metrics is M = 160, however small each seat's
  share felt locally. This is the entire point of sharing: no seat
  may spend the batch's 0.001 as if it were its own.
- **No alpha reallocation after results.** Weighted Bonferroni
  (giving a high-prior class a larger share) is permitted only if
  weights summing to 1 were frozen before any sibling result was
  read. Default is equal per triple. The prior already enters the
  LR arithmetic (§4.4); also loosening the p-threshold for
  high-prior classes spends the same prior twice.
- **Parent-class claims pay for all leaves.** "Some mask arithmetic
  works" examined over 40 leaf variants is 40 triples. Conversely a
  single pre-specified leaf pays 1 triple but carries the leaf's
  prior, not the parent class's (§4.3). A claim may not take the
  parent's prior and the leaf's multiplicity price.
- **Controls do not multiply triples, but they gate resolvability.**
  Beating *each* control family is required (intersection, not
  selection); choosing post hoc which control family to report is
  selection and is counted/discarded per §2.3. Four control streams
  cannot resolve p < 0.001 empirically (280 §2.2(5)) — "beat all
  controls" without replicates or an analytic null is a
  description, not a separation.
- **Dependence does not reduce the price.** Classes sharing an
  input stream, a hint, or a token locus are correlated; Bonferroni
  is valid (conservative) under dependence, and that conservatism
  is the price of not modelling the dependence in advance.
  Multiplying p-values or LRs across seats (Fisher or otherwise)
  is forbidden without a pre-registered dependence model: the same
  artefact, the same author, and overlapping classes are not
  independent evidence (303 §3.1 generalised).
- **Batch-wide is a floor, not a reset.** Re-examining space
  already enumerated in batches 1–34 does not restart the budget;
  it is duplicate coverage (§3). For any separation that reaches
  LR arithmetic, the coordinator states the programme-wide
  selection context (340 prior seats searched) as a sensitivity
  note. This does not move 280 §2.2's bar; it prevents the bar
  being quoted as if Batch 35 were the first look.

### 2.2 What multiplicity does not price

- **A hit is a hit.** Oracle verification (pubkey AND address) is
  not discounted by M_batch; the sealed-hit protocol applies and
  everything stops. Multiplicity prices *rates* — Base58-clean
  passers, near-misses, clean-looking outputs, yield excesses —
  which are non-signal below the bar by pre-registration.
- **Hash-input rows have no separation metric** (280 §2.1;
  290 §2.2): hit or null-as-enumerated. Their variants still count
  toward caps and dedupe, but no p-value may be manufactured from
  digest shape.
- **Candidate caps are a separate ledger** from triples: cap
  governs how much oracle checking a row may do (standing
  capped-lane precedent ≤ 20,000, 303 §5; larger needs priced
  sizing + parent approval in advance). A row may not evade the
  triple price by calling variants "candidates", nor evade the cap
  by calling candidates "variants". Both numbers are reported.

### 2.3 Selection multiplicity: readings, not just tests

Semantic seats (343 BINGO, 344 spelling, and the reading choices
inside every seat) select among interpretations. Selecting the best
of many readings after seeing which fits is multiplicity even when
0 candidates are checked (303 §3.4). Rules:

- Every reading seriously considered — including discarded ones —
  is counted and listed with the reason for discard stated without
  reference to output cleanliness.
- Readings count enters the LR discount for any semantic claim and
  the inconclusive test (§7) if uncounted; it enters the
  Bonferroni denominator only for readings actually carried into a
  statistical test (then they are variants, §2.1).
- A reading chosen *because* its output looked clean is a new,
  demoted class (280 §1 no-post-hoc-rescue): residue needing its
  own pre-registration and prior, inheriting neither cap nor prior
  from the parent seat.

## 3. Duplicate-coverage detection

### 3.1 Canonical fingerprint

Two rows are compared on the tuple: (input stream/artefact,
operation, parameter values **and their sources**, variant axes and
value lists, output class + length + alphabet/case rule, metric +
direction, control construction). Fingerprints are recorded as
counts/hashes only — never candidate or fragment strings.

| Relation | Test | Consequence |
|---|---|---|
| **Exact duplicate** | Fingerprints identical | Zero new coverage (E6). Counted once in M_batch *only if* the dedupe artefact is shown; the duplicate seat contributes no Δ and no coverage claim. An unshown dedupe claim does not shrink M_batch. |
| **Subsumption** | One row's variant set ⊂ another's (this batch or a prior lane) | The subset is duplicate; only the set difference is new coverage and new triples. |
| **Partial overlap** | Variant sets intersect, neither contains | Intersection counted once in M_batch and once in coverage; each seat reports gross and unique counts against the batch dedupe artefact, never per-seat in isolation (280 §4). |
| **Renamed dead lane** | Same fingerprint as enumerated zoo/grey/algebra/dihedral space under hint vocabulary | E6 duplicate, zero coverage, however the hint is quoted. The burden is on the seat to show a fingerprint difference that changes the tested space, not the narration. |
| **Complementary** | Same input/hint, genuinely different operation or output class | Not a duplicate — but fully counted in M_batch, and priors are dependent (§4.3): complementarity is not independence. |

Near-duplicates differing in one variant value are distinct triples
and pay in full; exact duplicates are the same event repeated and
pay once — but only with the artefact. This asymmetry is
deliberate: it rewards shown dedupe and punishes asserted dedupe.

### 3.2 Known collision surfaces (from the roster, not results)

The coordinator checks at minimum these pairs/lanes; the list is a
floor derived from assignments and prior batches, not a finding
about sibling files:

- **341 (mask) × 342 (`0`/lowercase):** both price the token locus;
  a mask class that already fixes case/`0` handling subsumes the
  corresponding 342 row. Prior space: mask batches 2/14, token
  readings throughout — dedupe against those fingerprints first.
- **343 (BINGO) × 341/342:** the BINGO reply answered the
  lowercase/WIF question (`PUZZLE.md`); a BINGO reading that merely
  restates a 341/342 class is the same class with a GIF attached —
  one triple set, one prior, LR counted once.
- **344 (spelling) × 342:** "Brian"/"hit"/"imagine" positions vs
  lowercase-vs-Base58 classes share the case/alphabet axis; overlap
  on that axis is partial-overlap accounting, not two independent
  confirmations of a case mechanism.
- **345 (mirror) × dihedral census:** batch 16 (mirror mechanisms,
  demoted imagery-only) and seat 214 (mirror/dihedral) are the
  enumerated space; 345 rows need a sourced parameter that changes
  the fingerprint, per its roster line, or they are E6.
- **346 (rainbow) × 347 (BSGS/Brian):** both are computation
  classes over an unstated input; a rainbow row whose "lookup" is
  an interval search and a BSGS row over the same interval are one
  computation class. Prior space: batches 4/10/17 (rainbow,
  vocabulary-only), 5/18 (BSGS, interval-gated).
- **348 (skip N) × prior skip space:** batches 3/6/19 enumerated
  skip strides; hint-derived N candidates that coincide with
  enumerated strides are duplicates unless the sequence/output
  fingerprint differs. No N sweep: each N is a variant triple, and
  an unpriced sweep voids the row.
- **Any seat × batch 28 zoo / batch 23 grey / batch 29 algebra:**
  encoding, colour-selection, or relation rows under hint names
  dedupe against those batches' fingerprints (300 §1).

## 4. Author-plausibility priors: coherence audit

### 4.1 Three prior types — mixing them is the incoherence

Every prior quoted in 341–348 must declare its type. The types have
different sum rules; a number without a type is recorded as opinion
(280 §5) and the lower of seat-stated vs audit-consistent prior is
used in any LR arithmetic.

| Type | Meaning | Sum rule |
|---|---|---|
| **A — Semantic intent** | P(author meant reading X by this hint) | Over mutually exclusive readings of the *same* hint: sum ≤ 1, residual "other/no intent" explicit. Across different hints: no sum constraint. Carries **LR = 1 alone** (§5): intent without operation+parameter is theme. May legitimately be high (e.g. author probably meant *something* by repeated rainbow hints) — and still moves no weight. |
| **B — Primary mechanism** | P(class X is the recoverable extraction, given all evidence to date) | Partition over *all* mechanisms including residual-other and none-recoverable. Batch-35 B-priors therefore sum to **≤ K + P ≈ 11.9%**, because a recoverable primary mechanism lives inside K∪P and N ≈ 88.1% is already priced. A class compatible with N (author intended it, construction flawed/metered so nothing recoverable follows) must split B into B-recoverable (inside the 11.9%) and intended-but-broken (inside N); quoting the unsplit number against the 11.9% ceiling is incoherent. |
| **C — Component** | P(X is one step in a recoverable chain) | State conditioning. P(X ∧ recoverable) ≤ 11.9% per class; P(X \| recoverable) may sum > 1 across steps (chains have several steps) but each ≤ 1, and a chain claim's prior is the joint, not the product of marginals unless independence is argued — steps chosen by one author in one construction are not independent by default. |

**Coherence checks the coordinator applies mechanically:**

1. Sum of B-priors over 341–348 (unique classes only, §3) ≤ 11.9%,
   with residual-other ≥ 0 stated. Illustration: eight classes at
   "modest 5% each" as primary mechanisms sum to 40% — incoherent
   against N ≈ 88.1% by more than 3×. Equal-split ceiling if the
   eight exhausted K∪P would be ≈1.5% each; they do not exhaust
   it (grey/fragment/MITM and unformalised mechanisms hold some of
   K∪P), so honest B-priors are mostly well under that. A seat
   wanting a larger B-prior must name which existing mass it takes
   from — K, P, or a sibling class — not mint new mass.
2. Within a seat, subclass B/C priors partition the parent:
   sum of leaves + residual = parent. Leaves summing past the
   parent, or a residual silently set to zero, fails the audit.
3. Overlapping classes (§3.2) use union accounting: P(A ∪ B) =
   P(A) + P(B) − P(A ∩ B), with the intersection argued, not
   assumed zero. Summing overlapping B-priors double-counts the
   overlap exactly as summing gross yields double-counts
   duplicates.
4. Conditional vs absolute labelled everywhere. "30% plausible"
   meaning P(X | recoverable) is ≈3.6% absolute at K+P = 11.9%;
   quoting the conditional number in absolute company inflates by
   ~8× and is the single most likely coherence failure in this
   batch. Sensitivity ranges travel with the number.
5. Priors fixed independently of sibling outcomes (280 §5). A prior
   revised after reading a sibling's separation/null is a posterior
   label for Round 5 planning; it cannot upgrade that separation
   or re-price multiplicity. Disagreement between seat prior and
   this audit's ceilings resolves to the **lower** prior until the
   parent rules otherwise — priors are not shopped.

### 4.2 What can carry a prior (280 §2.4, applied to hint classes)

Sources with weight: a hint naming the operation family (rainbow
table, BSGS, skip cipher, mirror — `HINTS.md`); a construction step
the author demonstrably performed (coloured pairs, letter cycle,
token placement, mask example); a tool the author plausibly used
(batch 34 narrowed class only — provenance null at named-tool
level, so tool-based priors start weak). Sources with **no** weight:
ingenuity, elegance, "a puzzle author might…", arithmetic
coincidence without a sourced parameter (36 = 6+5+20+5-style fits
are compatibility, LR ≤ 2, until a class separates), and repetition.

**Repetition is not independent evidence.** The rainbow theme
recurs across many of the 26 posts; the spelling device recurs in
three tokens; mirror in two records. One author, one theme, one
evidence event (303 §3.1): repetition may raise a type-A semantic
prior (the author is pointing at *something*) but may not multiply
LRs, may not raise a type-B prior per mention, and may not convert
theme to operational. Hint-record counts and theme counts are
reported separately wherever either is quoted.

### 4.3 Prior vs multiplicity: no double-spending

The prior prices how surprising a separation is *for that class*;
M_batch prices how many chances the batch gave chance. Both are
paid, once each: prior in the LR arithmetic, triples in the
Bonferroni denominator. Forbidden: using a high prior to shrink
M_batch ("we only really believed this one"), using a small
M_batch to inflate the prior ("we tested so little, it must be
intended"), or selecting the class with the best (prior × result)
combination after the fact — that selection is itself priced by
§2.3 readings count and the full M_batch.

### 4.4 From separation to LR (only route to weight movement)

A separation passing 280 §2.2 in full is reported to the parent
**before any widening**, with LR arithmetic stating: numerator and
denominator hypotheses (alternatives named, including N — a ratio
against shuffled controls alone discriminates nothing, 303 §1),
prior type and value paid, M_batch paid, effect size (excess ≥ 5
over best control, rate ratio ≥ 3×, corrected p < 0.001 resolvable,
not single-variant-carried, WIF-like case-resolved output for
direct/fragment rows), judgement-vs-measured label, sensitivity
range, and which of K/P the mechanism supports and why. Flip only
at LR ≥ 20 (K/N) or ≥ 30 (P/N). A p-value is not an LR. Anything
below the bar is recorded as noise with numbers shown, not as a
lead; near-misses and Base58-clean passers are non-signal.

## 5. Theme LR = 1 enforcement, per seat

A formalisation earns operational status only by the 303 §2 test:
operation + parameter + endpoint/pool/order + output shape,
specific enough to pre-register a bounded test **without the seat
inventing any element**. Missing element ⇒ theme or
partial-candidate: theme LR = 1, Δ = 0, archive/ledger only;
partial (one sourced element, others open) LR ≤ 2 compatibility,
candidate for future formalisation, **no sweep over the missing
axes** — that sweep is a dead enumeration renamed. Narrative force,
hint repetition, GIF warmth, and contradiction *salience* carry
LR = 1 (303 §3.6). The table fixes, per roster seat, the theme form
(LR = 1 however well formalised) and what would have to be sourced
to leave theme. It describes assignments, not sibling results.

| Seat | Theme form (LR = 1) | Leaves theme only if sourced from hint text |
|---|---|---|
| 341 mask arithmetic | 36 vs 51/52 length arithmetic; mask as illustration/coordinate metaphor; fits chosen from many decompositions (§2.3 count) | Exact mask-to-WIF mapping: which positions the mask fixes, alphabet/case rule for fixed positions, output shape — as a frozen class with controls |
| 342 `0`/lowercase | "Not at face value" as a general licence to transform; case/`0` readings selected by output cleanliness | A specific stated transform (what `0`/lowercase becomes, where, under what rule) differing in fingerprint from zoo/token space already enumerated |
| 343 BINGO semantics | BINGO as affirmation/engagement/closeness; reading chosen among many GIF semantics post hoc | A reading that names an operation+parameter the reply could not equally mean otherwise, with discarded readings counted; otherwise archive, LR = 1 |
| 344 spelling positions | Misspellings as a general "wrongness" flag; position patterns fitted across 3 tokens without a stated rule | A position rule sourced from the hint record (which positions, what they select, output shape) testable against shuffled-position controls |
| 345 mirror classes | Mirror as imagery/reversal metaphor; dihedral re-readings (E6) | A sourced parameter (axis, stream, order rule) producing a fingerprint outside batch-16/214 space |
| 346 rainbow utility | Algorithm name, chain diagram, gradient table as theme; "utility" without a lookup target | What is looked up, in what table, reduction-function source, input stream and output shape (303 §2 rainbow row). Literal lookup with no target hash is already dead (batches 4/17) |
| 347 BSGS vs "Brian" | Reconciling the contradiction narratively; BSGS named without interval/containment | Author-plausible computation class with interval + containment type + width pricing under the hard interval gate (290 §2.3 via 303 §2): width ≤ 2⁹⁰ run-eligible, > 2¹¹⁰ refuse, between = owner decision. No statement in this batch authorises a BSGS/kangaroo/rainbow run |
| 348 skip N sourcing | "Every Nth character" repeated; N chosen by output fit; N sweep | Hint-derived N candidates each with prior (type declared) and sequence+output shape; each N a priced triple; enumerated strides deduped (§3.2) |

Enforcement mechanics: (i) every row in §1's ledger carries a
theme/partial/operational label with the parameter source quoted
or "none"; (ii) ambiguous = theme until the operational reading
quotes its source (303 §2); (iii) one hint, one LR, counted once —
a statement fitting several seats is assigned a primary seat for LR
and routing, secondary tags carry no LR (303 §2 precedence);
(iv) already-priced facts earn nothing twice: restating the
26-post ledger, the grey-map sentence, the old wallet, or batches
16–18 demotions is LR = 1; (v) a theme-only batch outcome carries
weights/grey/generator/direction **verbatim**, Δ = 0 exactly — it
is not a null enumeration and earns no null update (303 §§3.5, 4).

## 6. Fragment-yield routing (any seat)

Yield is sizing information, not signal (280 §4). Rules, unchanged
from 280 §4 / 303 §5, restated as audit checks:

1. **Dedupe before tiering:** yields deduped against R0's F = 169
   and against each other across all of 341–348 (hash-set artefact,
   counts only). Gross, duplicates, and unique reported per seat
   and for the batch; no unique-coverage claim without the
   artefact. Duplicate yields are zero new coverage, exactly as
   duplicate classes are (§3).
2. **Tier by length and dedupe status only** (seat 220): R1
   L37–40, R1b new L36, R2 L41–44 gate-passers, R3 L35 subset,
   R4 L34 admission routes (ROSTER4 Batch 37 lines); length ≤ 33
   deferred with counts, not searched. Yields outside these bands
   route to seat 350/220 pricing as stated counts — this seat
   invents no new tier. The producing class's prior or hint
   pedigree never promotes a yield's tier.
3. **Never join frozen R0, never delay Run A, never re-freeze.**
   A Batch 35 yield is a new source for Run B/C pricing (Batch 37),
   not a retroactive amendment to Run A's spec or verdict.
4. **Controls never yield.** Control extracts are attribution only:
   never searched, never tiered, never counted as coverage. A clean
   control output is the null distribution working.
5. **No weight moves on yield.** Total yield, clean rate, or "many
   classes produce fragments" is not evidence for K, P, or any
   class; the batch README must not present it as such. Yield
   *excess* over controls is evidence only via §4.4's separation
   bar at the full M_batch price — and then it is the separation,
   not the yield, that is reported.
6. **Non-fragment outputs route by their own gates:** interval
   claims (346/347) through the hard interval gate, never converted
   to fragment tiers; semantic rows (343/344) produce no yield
   unless an extraction class was frozen under §1 — a reading is
   not an extract. Hash-input rows: hit or null, no yield pricing.
7. **Counts only in repo:** generated / checked / duplicates /
   truncated / hits / relation_hits per seat, gross vs unique.
   No fragment strings, candidates, or scalars in any file. A hit
   anywhere stops everything under the sealed-hit protocol.

## 7. Audit procedure and failure consequences (for seat 350)

Seat 350 closes Batch 35 in agent-280 §6 vocabulary (adapted names
are 350's to state; this seat does not choose the batch verdict).
Before any verdict sentence, the coordinator fills, from landed
files only:

| Seat | Rows (classes) | Theme/partial/operational per row | Prior type+value+source | Triples declared | Readings discarded | Duplicates (vs §3) | Unique triples | Cap / checked | Controls (families, replicates) | Output class | Yield gross/unique/length | Class |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 341–348 | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ |
| **Batch** | | | B-prior sum ___ ≤ 11.9%? | | | | **M_batch = ___** | | | | | |

Audit gates, applied mechanically:

- **M_batch summed before any p quoted;** per-triple threshold
  0.001/M_batch stated. Uncounted variants/readings, or a
  per-seat-corrected p, ⇒ affected separation claim void, row
  inconclusive.
- **Prior coherence (§4.1 checks 1–5) shown with numbers,**
  including residual-other and the B-prior sum against 11.9%.
  Incoherent priors are replaced by the lower coherent value for
  LR arithmetic and the incoherence recorded — not silently
  renormalised to fit a result.
- **Dedupe artefact cited** for every duplicate/subsumption/
  overlap claim and every yield-unique count; asserted dedupe
  without artefact counts as gross.
- **Theme labels audited against §5:** any row labelled operational
  without a quoted parameter source is relabelled theme, LR = 1,
  and its checks (if any ran) are recorded as design-default
  violations, not coverage.
- **Weight discipline:** no outcome except a hit or a §4.4
  separation clearing LR 20/30 moves K/P/N. A clean-null batch
  applies capped Δlog₁₀ N ≤ +0.05 **once for the batch**, Δ table
  shown against K 6.4 / P 5.5 / N 88.1; theme-only, design-only,
  duplicate (E6), and non-closure (E5) rows contribute Δ = 0 and
  do not share or stack the cap. Smaller Δ or Δ = 0 with reasons
  always permitted; larger never.
- **Missing evidence never upgrades:** siblings missing, caps/
  controls/priors unstated, truncation unaccounted, dedupe absent,
  or priors fitted to outcomes ⇒ inconclusive default for the
  affected claims, with clean rows still listed. Nulls do not
  average away missing gates; one evidenced separation is not
  diluted by other seats' incompleteness, which is still listed
  (280 §6).
- **Boundaries:** no author contact by any seat (clarifications
  route to Batch 39 decision pack, approval-gated); no BSGS/
  kangaroo/rainbow/MITM run authorised by this batch; Decisions A
  (author ask) and B (MITM Run A session) remain owner-gated in
  parallel, neither delayed nor substituted by formalisation.

## 8. What would change my mind

On Batch 35: one frozen formal class separating from each matched
control at the batch-wide M_batch price with its prior paid and LR
arithmetic clearing §4.4 — not a tidy formalisation, a length fit,
a BINGO reading that feels right, or eight classes each "5%
plausible" summing past the mass that exists. On the priors: a
parameter-bearing author answer (303 ceilings) or a Run A verdict
would re-price every B-prior in this file at once, which is
precisely why formalisation alone must not. On theme: a sourced
parameter converts exactly one row from LR = 1 to testable; it does
not warm the neighbouring themes.

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. This seat pre-registered
the batch-wide multiplicity budget, duplicate-detection, prior-
coherence, theme-LR = 1, and fragment-yield routing rules for seats
341–348; it read no sibling file for content, searched nothing, ran
nothing locally, contacted nobody, edited no shared file, and
committed nothing.

## Next step

Coordinator/seat 350: fill §7's ledger from landed 341–348 files,
sum M_batch and the B-prior total before quoting any p or LR, apply
§§2–6 mechanically, and close with exactly one verdict state in
280 §6 vocabulary plus the Δ table or "Δ = 0, carried verbatim".
Any separation goes to the parent with §4.4 arithmetic before any
widening; any yield routes per §6 into Batch 37 pricing; Decisions
A/B stay in front of the owner, unauthorised by anything here.
