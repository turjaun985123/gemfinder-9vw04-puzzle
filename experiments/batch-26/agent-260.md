# Agent 260 — Batch 26 synthesis design: puzzle-first + direction verdict, Batch 27–30 gates, owner decisions

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Synthesis/design only:
no script, no simulation, no local run, no candidate constructed,
checked, or printed. No commit from this seat. **No author contact
from this seat, and none authorised by this file** — §6 frames that
decision for the parent/owner only.

Sources read for this seat, by assignment:
`experiments/batch-23/README.md`, `experiments/batch-24/README.md`,
`experiments/batch-25/README.md`, `agents/ROSTER3.md`; plus, for the
decision framing only, batch-21/22 READMEs, agent-198 (decision pack
v2), agent-249 (retrofit weights), agent-250 (key-first verdict
framework, incl. its P1–P6 handoff to this batch).

**Sibling status at writing:** seats 251–259 have not landed in
`experiments/batch-26/` (directory empty at writing); their results
are unknown here and nothing below asserts, predicts, or pre-counts
them. Per ROSTER3: 251 passphrase→grid A, 252 passphrase→grid B
(skip-cipher native), 253 brainwallet-native, 254 fingerprint
compare, 255 author by-eye manual map, 256 hint-generation,
257 token-first, 258 address-first (vanity/proof-of-funds),
259 construction-direction likelihood synthesis. This file fixes, in
advance, how whatever they produce must be judged. A seat with no
landed result stays **undecided**, never interpolated as a null, a
fit, or a miss.

## 0. State entering Batch 26 (not re-litigable by simulation)

- Cumulative programme: **250 seats** (batches 21–25 each 10/10 ran).
  **Hits 0, NOT SOLVED.**
- Batch 23 (grey residual, seat 195's nine cells): all nine null as
  enumerated; 9 scripts generated 71,777, checked 35,239, duplicates
  36,538, truncated 0, hits 0, relation_hits 0; CI 48926512066 GREEN
  first push. Grey has never beaten its controls (batch-22 anchors
  F = 169 real vs 202/254/267/228 controls).
- Batch 24 (digit generator round 2): all simple Python/JS/numpy/
  spreadsheet/constrained models rejected as sole mechanism;
  generator **CLOSED, provenance-only** (seat 240); oracle checked
  19,022 (seat 236 date seeds), hits 0; letter cycle is a two-block
  decomposition, not shuffle-shaped (239); image layout is a
  pair-unit machine, no spacing code (235); CI 48927716865 GREEN
  after five reds.
- Batch 25 (key-first retrofit simulation): oracle 0, hits 0,
  ~140k sims; CI 48929721987 GREEN (after a cancelled run and one
  red). Verdict: **key-first K-STRAINED as simulated** — embedding A
  fingerprint comes from filler not key (241), token-twice grind
  infeasible / mask schematic (242), grey embedding integrated only
  (243), colour MNO+G post-hoc (245), dimensions coincidence/crop
  (246), tweak families fail (247), WIF-cycle retrofit dead by I/O
  membership with manual A-skip surviving (248). Seat 249 weights
  (judgement, correlation-discounted): **K ≈ 10.2%, P ≈ 6.5%,
  N (operational null) ≈ 83.4%**; K > P rests on wallet biography
  alone and is fragile; N-over-both rests on three blocks
  (endpoint impossibilities, grey nulls, hint behaviour) and is not.
- MITM/fragment lane: design READY, real run NO-GO until seat 210's
  gates are evidenced; Run A frozen at R0, L = 36, grand-union
  F = 169, placements p = 2..9 (seat 220). Independent of direction.

**The question Batch 26 can answer is narrow:** *if* an author had
constructed puzzle-first (passphrase / brainwallet / token / address
/ by-eye, seats 251–258 as simulated), would the artefact look like
the real one on the frozen fingerprint vector — and, with Batch 25
in hand, do transfer fingerprints discriminate direction at all
(seat 259)? Compatibility is not identification, direction is not
an extraction function, and no outcome of this batch constructs or
checks a real candidate, reopens grey or the generator, or moves
the MITM gate. Puzzle-first supported ≠ closer to the key.

## 1. Definitions (inherited, symmetric — agent-250 §1, P1–P6)

- **Puzzle-first:** secret/design existed first (passphrase,
  brainwallet frame, token, address target, manual map); key was
  derived from or fitted to the puzzle. Seats 251–253, 255, 257, 258
  are simulated *instances* of this family, not the family.
  Rejecting them rejects them as simulated.
- **Frozen metric vector (P1):** seat 244's fingerprint set and
  definitions, unchanged. A new metric is admissible only if
  declared before Batch-26 simulations are compared to real *and*
  computed for Batch 25's embeddings too; otherwise observation-only.
  Dropping a metric that strained key-first, or adding one chosen
  because it strains puzzle-first, voids the comparison.
- **Fit vs transfer:** a fingerprint an instance was designed or
  parameter-fitted to match earns it no credit; only transfer
  fingerprints move the verdict. Coordinator records the split per
  instance; if it cannot be recorded, that instance is INCONCLUSIVE.
- **Symmetric accounting (P2):** same parameter-count / author-prior
  pricing (colour, grid size/crop, token handling, retry/rejection
  rules), same replicate-count honesty (smallest resolvable tail
  ~1/(R+1)), same multiplicity correction over (instance × metric)
  pairs, same materiality bar for 259 as 249 was held to. A cost
  charged to key-first and waived for puzzle-first (or vice versa)
  voids the comparison. Batch-25 pricings that bind here: colour
  post-hoc (245) and dimensions coincidence/crop (246) are costs any
  puzzle-first instance needing the same choices must also pay;
  conversely a puzzle-first instance may not claim the token/mask as
  free literal structure while charging 242 for forcing it — 257
  (token-first) must price how the token, mask, and 20-char middle
  arise, not assume them.
- **Hint-generation (256) is compatibility only:** simulated hints
  resembling real hints show a puzzle-first author *could* write
  such hints; they are not author evidence and carry no LR unless
  259 pre-declares a discriminating hint statistic computable
  identically on both families' simulated hint sets (250 P4).
- **No re-simulation creep (P5):** an unwelcome result is not cured
  by re-running either family with tweaked choices until it fits; a
  revised instance is new, starts with fitted choices counted, and
  needs its own pre-registration.

## 2. Puzzle-first verdict states (exactly one at batch close)

There is no "promising", "warm", or "worth another batch" state.
Vocabulary mirrors agent-250 §2 mutatis mutandis.

| State | Meaning | Entered only by |
|---|---|---|
| **P-SOLVED** | A sibling reports an oracle hit. | Hit under the sealed-hit protocol (§6). Simulation seats are not expected to check real candidates; any hit claim stops everything and is verified outside this framework. |
| **P-SUPPORTED** | Puzzle-first, as a family, is materially more likely than the stated alternatives *on transfer fingerprints*, at the §3 bar. Still no extraction, no candidate lane. | Seat 259 LR clearing §3 in full, frozen metric vector, fit/transfer split recorded, no instance carried by fit metrics alone. |
| **P-COMPATIBLE** | At least one instance reproduces the real fingerprints within simulation variation, but §3 is not cleared. Direction undecided by this batch alone. | Clean simulations, no decisive mismatch, §3 bar not met. Expected ceiling for "it looks like the real thing". |
| **P-STRAINED** | Every simulated instance misses ≥1 transfer fingerprint beyond simulation variation, or needs implausible/many fitted choices — misses of instances, not a proof about the family. | Decisive mismatch(es) under §3, honestly scoped to 251–253/255/257/258 as simulated. |
| **P-REJECTED-AS-SIMULATED** | All instances fail decisively on transfer fingerprints *and* 259 shows the failure is structural (shared by the family's stated author procedure, not a parameter choice a plausible variant would flip). Qualifier is mandatory; "puzzle-first is dead" is forbidden. | §3 mismatch rule for all instances plus 259's structural argument, variant space stated. |
| **P-INCONCLUSIVE** (default) | Non-comparable, under-replicated, fit/transfer unrecordable, metric set changed mid-batch, caps/truncation unreported, or siblings missing. Authorises nothing. | Any material deviation from §3, or missing bookkeeping in §7. Missing evidence never upgrades a verdict. |

Default entering the batch is **P-INCONCLUSIVE**. Per-instance
sub-verdicts (251, 252, 253, 255, 257, 258 each: compatible /
strained / rejected-as-simulated / inconclusive) are recorded
separately before the family state; the family state is not a vote.
One compatible instance with the rest rejected is P-COMPATIBLE at
most, and the rejected instances stay rejected. 254 is the metric
authority (cf. 250 S7): if an instance seat claims a match that
254's identical computation denies, 254 governs and the discrepancy
is named in the README. If 259's ratio contradicts the sub-verdicts,
the sub-verdicts stand and 259 must show which input diverged;
unexplained divergence ⇒ P-INCONCLUSIVE.

## 3. Decision rules for seats 251–259

**S1 — Comparability gate (before any number is read).** Same code
path/definitions for real and simulated fingerprints (254, on 244's
vector); same stated dimensions or the difference itself counted as
a fingerprint; replicate counts stated per instance; caps/truncation
⇒ counts are lower bounds and that metric supports at most
P-INCONCLUSIVE.

**S2 — Mismatch rule.** A mismatch counts only if (a) metric and
direction were in the frozen vector before comparison (post-hoc
metrics are observations, not evidence); (b) the real value lies
outside the simulated distribution at a tail surviving correction
for all (instance × metric) pairs examined; (c) it is a transfer
metric for that instance; (d) it is not an artefact of a choice
priced as freely variable, unless the needed value is itself
implausible under the stated author prior. One qualifying mismatch
⇒ that instance at most *strained*; family P-STRAINED /
P-REJECTED-AS-SIMULATED additionally need §2's all-instances
condition.

**S3 — Support rule.** Seat 259's LR must (a) name its alternatives
— key-first family as simulated in Batch 25 *and/or* the operational
null; a ratio against iid/shuffled controls alone discriminates
nothing (the straw-null error seat 240 barred); (b) use transfer
metrics only, fit metrics listed and excluded; (c) integrate or
penalise fitted choices (245/246 pricing carried over, token/mask
pricing per §1) rather than conditioning on the real artefact's
values for free; (d) clear a materiality bar stated *before* the
number is quoted — if 259 stated none, the ceiling is P-COMPATIBLE
however large the ratio looks. Inherited suggested bar (250 S3(d)):
log₁₀ LR ≥ 1 material, ≥ 2 strong, reported as a ratio with
alternatives named, never converted to a posterior without stated
priors (P6: one prior set for both families; seat 249's weights may
be used if named as judgement weights).

**S4 — Digit/letter fingerprints inherit Batch 24.** Generator
CLOSED, provenance-only; the digit conjunction and two-block letter
cycle (239) are facts a puzzle-first instance must reproduce as
transfer metrics or miss honestly. An instance that *inputs* a
generator fitted to the real stream and then "matches" digit
distribution has fit, not transfer, credit. A digit/letter mismatch
strains that instance's author procedure; it does not reopen the
generator (seat 240's three triggers only: author/tool evidence
naming the generator; a named pipeline + seed reproducing all 525
digits exactly in CI; independent seed↔key-material link).

**S5 — Grey cross-crediting forbidden, both directions.** A
puzzle-first instance in which grey extraction works by construction
(e.g. a brainwallet frame read off grey cells) supplies no evidence
the real grey cells extract anything: grey is batch-23 all-null and
never beat controls. Conversely an instance failing on grey strains
that instance; it is not a further grey kill. Grey reopens only by
(a) sourced extraction semantics (author/new public evidence —
contact itself gated, §6), (b) a pre-registered control-beating
separation under seat 230's multiplicity bar, or (c) an oracle hit.
A clean-fragment-count excess is never signal (seat 220 D4).

**S6 — No candidate lane from simulation.** No Batch-26 outcome
authorises constructing/checking real candidates, a passphrase or
brainwallet dictionary sweep, or a token-frame enumeration. Those
need their own pre-registration with declared cap, controls, and
author-plausibility prior — and, per 249 §5, undirected enumeration
has no path to the flip LRs in §4; its modal outcome is a capped
null update. Simulation-derived strings never enter any MITM tier.

## 4. Direction verdict states (259/260, mechanical)

Apply agent-250 P4's outcome matrix with Batch 25's actual family
state (**K-STRAINED**) as the row; the column is §2's state. Exactly
one direction state at close:

| Direction state | Entered when | Wording limit |
|---|---|---|
| **D-PUZZLE-FAVOURED** | P-SUPPORTED (259 clears §3 vs key-first) | "Favoured among the simulated instances on transfer fingerprints" — never "the author designed it puzzle-first", never a candidate lane. |
| **D-WEAK-PUZZLE** | P-COMPATIBLE against K-STRAINED | Compatibility vs strain is not an LR; no direction claim beyond that wording. |
| **D-BOTH-STRAINED / NULL LEADS** | P-STRAINED or P-REJECTED-AS-SIMULATED against K-STRAINED | Both simulated families strained; operational null (249: ~83%) gains relative weight; neither family is rescued by the other's failure. |
| **D-INCONCLUSIVE** | P-INCONCLUSIVE, or P1/P2/P6 violated | Direction open; record exactly what comparability is missing. No direction claim until made comparable. |
| **D-KEY-FAVOURED** | *Not reachable from Batch 26 alone* — would need a comparable key-first re-run clearing §3, which P5 bars as creep | Recorded here so the asymmetry is explicit: Batch 26 can favour puzzle-first or leave direction open/null-led; it cannot retroactively upgrade K-STRAINED. |

**Weight-update discipline (249 §5, pre-registered):** simulation
compatibility is assigned LR ≤ 2 in advance and flips nothing at
the top. Flipping N off the top needs LR ≥ 20 for K over N or
LR ≥ 30 for P over N, reachable only by (i) a pre-registered
extraction outside the dead families separating from *each* of
M/G/N/shuffled controls (declared metric, Bonferroni p < 0.001,
excess ≥ 5, rate ratio ≥ 3×) with WIF-like case-resolved output,
(ii) a parameter-bearing author answer (§6), or (iii) a hit (a
solve, not a flip). Token-predates alone (LR ≈ 3–5) flips K/P order
only. Explicit non-flips: exact generator reproduction without a
seed=key link, Base58-clean census passers (controls pass at the
same rate), near-misses in hash lanes (avalanche), theme hints /
closeness claims / GIFs (LR = 1), another fingerprint vs iid.
A null Batch 26 (caps and controls declared) moves Δlog₁₀ N by at
most +0.05, pre-capped so repeated nulls cannot grind N to 100% by
re-spending narrowed space. Coordinator applies 249 §6's fold-in
for batches 21–22 before quoting operative weights as current.

## 5. Batch 27–30 gates (ROSTER3; quality gates, not stop orders)

The standing order ("don't stop until solved", ROSTER3) is the
owner's; these gates do not override it. They fix what each batch
must show to claim anything, and what it may not claim — so batches
cannot re-spend closed space or manufacture signal. A batch that
cannot meet its entry gate still runs only in design/census mode
and must say so in its README.

### Batch 27 — Community/author surface (261–270), PUBLIC ONLY

- **Hard boundary:** public record only, **NO contacting the
  author** (ROSTER3). No messages, replies, DMs, or sockpuppet
  engagement from any seat; the author ask is §6's owner decision,
  separately approved or not at all.
- **Entry gate:** each seat states its source list and date window
  (new material since 2026-12-11) before searching; material
  already in the repo (hints ledger, prior surface seats) is
  deduplicated by quote/URL/date, not re-reported as new.
- **Signal definition:** only a *new operational* item counts —
  names an operation, parameter, endpoint, or pool/order, or kills
  a rival (grey-map class). Theme hints, closeness claims, GIFs,
  and solver theories without a stated method are recorded at
  LR = 1. A public close-call claim counts only with a
  reconstructible method (267); "I was close" without method is
  closeness, not evidence.
- **Prize re-verify (269):** on-chain state read from a public
  source, counts/amounts only; if the prize has moved, that is a
  programme-level stop-and-report event, not a batch footnote.
- **Close gate:** 270 records new-operational items found (expected
  possibly zero — zero is a clean result, stated plainly), dedupe
  counts, and whether any item meets a §4/§5 reopen trigger. No
  trigger ⇒ grey/generator/direction states carry forward verbatim.

### Batch 28 — Encoding zoo round 2 (271–280)

- **Entry gate (per seat, before any check):** named encoding,
  author-plausibility prior (279's ranking applied *before* results,
  not fitted after), declared cap, declared controls (M/G/N/shuffled
  or matched null streams), declared separation metric. A seat
  without all five is design-only and checks 0 candidates.
- **Separation bar:** same as §4(i) — separates from *each* control,
  Bonferroni-corrected for every (encoding × variant) pair the batch
  examines, excess and rate-ratio floors as in 249 §5. Base58-clean
  passers, near-misses, and "clean-looking" outputs are non-signal
  by pre-registration.
- **Closed-line discipline:** colour-as-data (273) and stego (274)
  retests do not reopen grey or the generator unless they meet
  those lines' own triggers (§3 S4/S5); a QR/barcode or coordinate
  reading (275/277) that merely *parses* is compatibility, not
  extraction. Musical/keyboard encodings (278) need an
  author-plausibility source, not ingenuity.
- **Close gate:** 280 records per-seat generated/checked/duplicates/
  truncated/hits with gross-vs-unique honesty; null batch applies
  the capped Δlog₁₀ N ≤ +0.05 update once for the batch, not per
  seat. No seat's null is summed with another's as unique coverage
  without a dedupe artefact.

### Batch 29 — Algebraic lanes (281–290)

- **Entry gate:** each lane states the exact algebraic object it
  would produce (interval, relation, constraint) and what would
  make it *actionable* before computing. Pubkey-relation and
  hash160-structure hunts (281/288) declare their relation space
  and multiplicity correction in advance; small-factor/smooth-part
  tests (286) state the null distribution — a smooth part at
  chance rate is a null, not a lead.
- **Interval gate (283–285, hard):** no BSGS/Kangaroo run, plan
  execution, or owner-PC ask without a derived interval *and* a
  containment argument (why the key is inside it), with width
  priced against the standing rule (198 §4): ≤ 2^90 run-eligible,
  > 2^110 refuse, between = owner decision with measured benchmark.
  A distinguished-point plan (285) without an interval is a design
  document and must be labelled conditional.
- **Fragment algebra (282/287/289):** checksum/prefix/suffix
  constraints and split-scalar MITM variants must state whether
  they change Run A's frozen spec (R0, F = 169, p = 2..9) — they
  do not, unless seat 296's gate re-freezes it with reasons.
  Algebraic "fragments" derived from simulation never enter a tier.
- **Close gate:** 290 records which lanes produced an actionable
  object (expected possibly none), interval widths if any with
  containment status, and counts. No actionable object ⇒ algebra
  verdict is null-as-enumerated; it does not strain or support
  either construction family.

### Batch 30 — Synthesis v3 + Round 4 design (291–300)

- **Entry gate:** batches 26–29 READMEs landed with §7-style
  bookkeeping; synthesis seats cite batch verdicts, not sibling
  prose, and re-derive nothing already closed without naming the
  reopen trigger that fired.
- **Ledger honesty (292):** unique vs gross stated per lane;
  simulation counts, census counts, oracle counts, and MITM counts
  are separate ledgers and are never summed into one coverage
  number. Cumulative seats = agents that actually ran.
- **Verdict consolidation (293–295):** hint cross-check, generator/
  construction verdict, and grey/fragment verdict each carry
  forward the last gated state verbatim unless a named trigger
  fired; 249's weights are updated only by pre-registered Δs
  (§4), with the update table shown.
- **MITM final gate (296):** §6's gate checklist re-evidenced
  against artefacts, Run A status (not started / running / verdict)
  stated in one line. Synthesis does not substitute for the run.
- **Round 4 roster (300):** designed from ranked gaps (297), each
  proposed batch naming its entry gate and its flip path (what
  result, at what LR/separation, would change a verdict). A Round 4
  batch with no flip path is labelled maintenance/census, honestly,
  so the owner can price it. Whether Round 4 runs is the owner's
  standing-order call; 298's decision pack presents §6's two
  decisions alongside it, not buried under it.

## 6. Owner decisions for the parent (approval needed; do not contact, do not run)

Two independent, parallel decisions. Neither is gated on Batch 26's
outcome, and neither should wait for batches 27–30. This seat
recommends the parent put both to the owner explicitly; doing
neither by default is also a decision and should be recorded as one.

### Decision A — Author ask (agent-198 §3, unchanged)

- **What:** one message, three questions, zero key material asked:
  (1) worked dummy example of the grey map on a fake grid (pool/
  base/order in one act; refusal cannot hide behind "wouldn't be
  much of a puzzle"); (2) output type/length/alphabet and whether
  it is the WIF, part of it, or something hashed/searched to reach
  it (collapses the fragment-vs-preimage fork); (3) did `9vw04`
  exist before the grid or was it taken from the key (token fork:
  puzzle-first vs key-first). Fallback if only one question is
  sent: question 2. At most one follow-up, then stop; silence is
  this author's default (396- and 260-day gaps) and is **no update**.
- **Why it is the highest-information instrument available:** it is
  the only named action that can reach §4's flip LRs. A dummy
  example separates fixed-mechanism from no-fixed; output shape
  decides whether fragment search, hashing, or interval search is
  even eligible; the token answer flips K/P order at minimum.
  Even deflection reprices the author models (249: Δlog₁₀ =
  (−0.10, −0.10, +0.15) once, then park that line).
- **Odds, stated plainly (198, judgement):** ~70% locus-confirmation
  / theme / refusal-with-closeness, ~20% usable partial answer,
  ~10% a parameter. Plan for the 70%; the ask is cheap and the
  30% tail is worth more than any further simulation batch.
- **Costs/risks:** owner sends it (or explicitly delegates sending);
  one-shot — a badly worded ask cannot be unsent, so wording is
  198 §3 verbatim unless the owner edits it. Reserve questions
  (mirror, rainbow, Shanks, grid process) are *not* included;
  one per reply only if he engages.
- **Reading rules:** 198 §4's table applies mechanically (dummy
  example ⇒ pre-register its exact instantiation, one bounded
  batch; output = WIF/fragment ≥ 36 ⇒ fragment lane priced and
  MITM per Decision B; output = ~36-char frame hashed ⇒ mask-middle
  revives in stated form only; theme/GIF/closeness ⇒ LR = 1, no new
  seats; contradiction of known facts ⇒ not a spec, do not
  enumerate the impossible literal; refusal/silence ⇒ park the ask,
  no chasing).
- **Approval needed:** owner approves sending, channel, and wording.
  **Until then: no contact, including via Batch 27 seats.**

### Decision B — MITM owner-PC Run A (seats 210/220, unchanged)

- **What:** the programme's #1 actionable lane. Frozen Run A:
  R0, L = 36, grand-union F = 169, placements p = 2..9, per seat
  210 §4's exact command spec, on the owner's PC (compiled batched
  6-core grand union is minutes-class by seat 207's model —
  estimates until measured). Expansion tiers (Run B/C) keep seat
  220's sequencing and D1–D8; controls are never searched.
- **Gate checklist (each evidenced against an artefact, not prose):**
  RELATION_HIT fix + self-test green (202, batch-21 CI green);
  synthetic planted-fragment recovery + negative control (206/208);
  benchmark measured on the owner PC; checkpoint/resume +
  sealed-hit protocol ready before starting (209); owner approval
  of the session. A gate with no artefact is an open gate.
- **Why independent:** a true interior fragment is searchable
  whether the author was key-first, puzzle-first, or neither;
  direction verdicts neither create nor destroy fragments, and
  simulation work must not delay, re-rank, or substitute for it.
- **Reading rules:** HIT / RELATION_HIT = solved, stop immediately,
  token + counts only leave the machine, key/WIF never printed,
  committed, or logged (standing law). Clean null closes exactly
  the searched tier (unique fragments × placements as run) and
  nothing wider — not grey, not direction, not the puzzle.
  Interruption without resume ⇒ counts are lower bounds, no closure.
  Run A/B/C counts never merged; gross never summed as unique.
- **Costs/risks:** owner-PC time and attention for one session;
  a null is the modal outcome (grey never beat controls, so the
  prior that a true fragment is in F = 169 is low) — priced in
  advance so a null is read as tier closure, not failure. The
  upside is asymmetric: it is the only unilateral lane that can
  solve the puzzle outright without the author.
- **Approval needed:** owner approves the session and runs (or
  supervises) it on their PC. **Until then: NO-GO, design READY.**

### Sequencing the parent should present

A and B in parallel; batches 27–30 proceed under §5's gates either
way (standing order), but neither decision waits for them. If the
owner declines both, record that and the programme's marginal
P(solve) rests on gated batches alone — which 249 prices honestly:
undirected work moves the weights least. If either fires a trigger
(parameter-bearing answer, control separation, hit), that trigger
pre-empts the roster: one bounded batch sized to the mechanism,
pre-registered, before resuming 27–30 as planned.

## 7. Batch-26 close protocol (coordinator checklist + placeholders)

The batch README must record, before any verdict sentence:

- Actual seats ran: `__/10` (planned ≠ ran); cumulative:
  `250 + __ = ___` programme seats.
- CI run id(s) and verdict, verified at job level:
  `run __________ GREEN/RED, first push / after fix __________`.
  No verdict may rest on a still-running CI state; steps removed
  from the push workflow after green: `yes/no`.
- Per-seat counts, counts only (no strings, keys, WIFs, scalars):

  | Seat | Simulated replicates | Fingerprints | Generated | Checked (real) | Duplicates | Truncated | Hits | Relation_hits |
  |---|---|---|---|---|---|---|---|---|
  | 251 passphrase A | ___ | ___ | ___ | ___ (exp. 0) | ___ | ___ | ___ | ___ |
  | 252 passphrase B | ___ | ___ | ___ | ___ (exp. 0) | ___ | ___ | ___ | ___ |
  | 253 brainwallet | ___ | ___ | ___ | ___ (exp. 0) | ___ | ___ | ___ | ___ |
  | 254 metrics | ___ | ___ | — | ___ (exp. 0) | — | ___ | ___ | ___ |
  | 255 by-eye | ___ | ___ | ___ | ___ (exp. 0) | ___ | ___ | ___ | ___ |
  | 256 hints | ___ | ___ | ___ | ___ (exp. 0) | ___ | ___ | ___ | ___ |
  | 257 token-first | ___ | ___ | ___ | ___ (exp. 0) | ___ | ___ | ___ | ___ |
  | 258 address-first | ___ | ___ | ___ | ___ (exp. 0) | ___ | ___ | ___ | ___ |
  | 259 LR | — | ___ transfer / ___ fit excl. | — | 0 | — | — | ___ | ___ |
  | 260 this seat | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
  | **Batch total** | ___ | ___ | ___ | ___ | ___ | ___ | **___** | ___ |

- Per-instance fit/transfer lists and fitted-choice counts,
  including 245/246 pricing and token/mask pricing charged:
  `251 ___ / 252 ___ / 253 ___ / 255 ___ / 257 ___ / 258 ___`.
- Seat 259's alternatives, pre-stated bar, log₁₀ LR:
  `alternatives __________; bar ___; log₁₀ LR ___`. No pre-stated
  bar ⇒ P-COMPATIBLE ceiling (§3 S3(d)).
- Per-instance sub-verdicts, then the single family state (§2) and
  single direction state (§4), vocabulary only:
  `instances ___; family ___; direction ___`.
- Any deviation from §§1–3, named with its downgrade consequence,
  in the same README that reports it.
- Grey (batch-23 all-null, demoted) and generator (CLOSED,
  provenance-only) carried forward verbatim unless a named trigger
  fired — name it if so.
- Owner-decision state (§6) in one line each: author ask
  not approved / approved-not-sent / sent / answered; MITM Run A
  gates evidenced/open, not started / started / verdict.
- Hits as a number; if 0, "NOT SOLVED" plainly.

If the close cannot fill an item, the README says so and the family
state defaults to P-INCONCLUSIVE / D-INCONCLUSIVE. Missing
bookkeeping never upgrades a verdict.

## 8. What would change my mind

On direction: seat 259 clearing §3 on transfer fingerprints — in
the puzzle-first direction only, per §4's asymmetry — or a token-
fork author answer. On the null's lead: only §4's flip instruments
(control-beating extraction, parameter-bearing answer, hit); no
simulation outcome, however clean, reaches LR 20–30. On grey: a
sourced parameter or control separation, not a construction that
works by design. On the generator: seat 240's three triggers, not
a fingerprint. On the puzzle itself: MITM Run A's verdict or an
author worked example — both worth more than batches 27–30
combined, both awaiting owner approval, neither gated on this batch.

## Candidates checked

0. No candidate was constructed, checked, or printed in this seat;
no simulation was run locally. Sibling results were not read,
predicted, or counted. The author was not contacted.

## Hits

0. Puzzle remains NOT SOLVED.

## Next step

Coordinator: fill §7's placeholders from seats 251–259 and batch-26
CI, apply §§2–4 mechanically, record per-instance sub-verdicts, the
single family state, and the single direction state in the batch
README, and hand batches 27–30 the §5 gates. Parent: put §6's two
owner decisions (author ask; MITM Run A session) to the owner
explicitly and in parallel — approval needed for both, contact and
run prohibited until then. Carry grey (demoted) and generator
(CLOSED, provenance-only) forward unchanged absent a named trigger.
No commit or push from this seat.
