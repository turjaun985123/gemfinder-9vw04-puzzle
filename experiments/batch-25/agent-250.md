# Agent 250 — Batch 25 synthesis design: key-first verdict framework

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Synthesis/design only: no script, no simulation, no local run, no
candidate constructed, checked, or printed. No commit from this seat.

Sources read for this seat, by assignment: `experiments/batch-21/README.md`,
`experiments/batch-22/README.md`, `experiments/batch-23/README.md`,
`experiments/batch-24/README.md`, and `agents/ROSTER3.md` (batch-25
seats 241–250, batch-26 seats 251–260). Earlier-seat detail is cited
only as those READMEs summarise it.

**Sibling status at writing:** seats 241–249 are running in parallel;
their results are unknown here and nothing below asserts, predicts, or
pre-counts them. Per ROSTER3: 241 = embedding A (random WIF → grid),
242 = embedding B (token twice forced), 243 = embedding C (grey-map
retrofit), 244 = fingerprint metrics real vs simulated, 245 = colour
assignment (why M/G/N/O?), 246 = grid size/crop (21 rows), 247 = digit
distribution under retrofit, 248 = letter cycle under retrofit,
249 = retrofit likelihood-ratio synthesis (simulation only).
This file fixes, in advance, how whatever they produce must be judged,
so the batch close cannot move the goalposts after seeing the numbers.
A seat with no landed result stays **undecided**, never interpolated
as a null, a fit, or a miss.

## 0. State entering Batch 25 (not re-litigable by simulation)

- Cumulative programme: **240 seats** (batch 21: 210, batch 22: 220,
  batch 23: 230, batch 24: 240; each 10/10 ran). **Hits 0, NOT SOLVED.**
- Batch 21 (MITM): design READY, real run NO-GO until its gates pass;
  synthetic proofs only, real candidates checked 0; CI 48925898510
  GREEN after red 48925855755. Owner-PC command spec frozen (seat 210).
- Batch 22 (fragment census): oracle-checked 0; census anchors
  F = 169 real vs controls 202/254/267/228 — controls equal or higher,
  no separation; ranked tiers R0 (frozen F = 169) / R1 (L37–40) and
  decision rules D1–D8 (seat 220); CI 48926232343 GREEN after red
  48926181939.
- Batch 23 (grey residual, seat 195's nine cells): all nine cells null
  as enumerated; 9 scripts generated 71,777, checked 35,239,
  duplicates 36,538, truncated 0, hits 0, relation_hits 0;
  CI 48926512066 GREEN first push.
- Batch 24 (digit generator round 2): all simple RNG / spreadsheet /
  constrained models rejected as sole mechanism; generator **CLOSED,
  provenance-only** (seat 240 verdict design); oracle checked 19,022
  (seat 236 date seeds), hits 0, relation_hits 0; letter cycle is a
  two-block decomposition, not shuffle-shaped (239); image layout is
  a pair-unit machine with no spacing code (235);
  CI 48927716865 GREEN after five reds.
- Round-2 priors carried in (batch-20 README, seat 191): nulls lead
  by probability (flawed-fixed ~50%, no-fixed ~30%, expert metering
  ~20%, judgement weights). Batch 25 tests one construction
  direction; it does not, by itself, retire those nulls.

**The question Batch 25 can answer is narrow:** *if* an author had
started from a key/WIF and retrofitted a grid around it (embeddings
A/B/C as simulated), would the artefact look like the real one on
pre-registered fingerprints? Compatibility is not identification,
identification of direction is not an extraction function, and no
outcome of this batch constructs or checks a real candidate.
Key-first supported ≠ closer to the key in any operational sense
unless it also passes a reopen trigger in §5 — which simulation
alone cannot do.

## 1. Definitions the verdict is allowed to use

- **Key-first:** key material existed first; grid, digits, letters,
  colours, and hints were built around / derived from it. Embeddings
  A, B, C are three *simulated instances* of this family, not the
  family. Rejecting A/B/C rejects A/B/C as simulated.
- **Puzzle-first (Batch 26's family):** passphrase / brainwallet /
  token / address / manual construction first, key derived from or
  fitted to the puzzle. Judged in Batch 26 under §4's symmetric
  rules; Batch 25 must not pre-judge it.
- **Fingerprint:** a statistic computed identically on the real
  artefact and on simulated artefacts (seat 244's metric set is the
  frozen vector for both batches; see §4 rule P1).
- **Fit vs transfer:** a fingerprint an embedding was designed or
  parameter-fitted to match is a *fit* metric for that embedding and
  earns it no credit; only fingerprints not used in its design/fitting
  are *transfer* metrics and can move the verdict. Coordinator must
  record, per embedding, which metrics were fit and which transfer.
  If that record cannot be made, the embedding is INCONCLUSIVE (§2).
- **Author-plausibility / parameter count:** every free choice in a
  simulation (grid size, colour rule, placement rule, crop, retry /
  rejection rule, token handling) is either (a) forced by the
  embedding's stated author procedure, (b) drawn from a stated prior
  over author choices, or (c) counted as a fitted parameter. A
  simulation that quietly sets each choice to the real artefact's
  value has assumed its conclusion; its fingerprints are fit metrics
  by construction. Seats 245 (colour) and 246 (grid size) exist
  precisely to price choices (b)/(c) for two such choices — their
  results bound, and may not be bypassed by, 241–243.

## 2. Key-first verdict states (exactly one at batch close)

There is no "promising", "warm", or "worth another batch" state.

| State | Meaning | Entered only by |
|---|---|---|
| **K-SOLVED** | A sibling reports an oracle hit. | Hit under the sealed-hit protocol (§6). Simulation seats are not expected to check real candidates; any hit claim stops everything and is verified outside this framework. |
| **K-SUPPORTED** | Key-first, as a family, is materially more likely than the stated alternatives *on transfer fingerprints*, at the §3 bar. Still no extraction, no candidate lane. | Seat 249 likelihood ratio clearing §3 in full, with 244's metric set, fit/transfer split recorded, and no embedding carried by fit metrics alone. |
| **K-COMPATIBLE** | At least one embedding reproduces the real fingerprints within simulation variation, but the evidence does not clear §3 (e.g. alternatives would too, or LR is modest). Direction undecided. | Clean simulations, no decisive mismatch, §3 bar not met. This is the expected ceiling for "it looks like the real thing" results. |
| **K-STRAINED** | Every simulated embedding misses at least one transfer fingerprint beyond simulation variation, or needs implausible / many fitted choices (245/246 pricing) to match — but the misses are of instances, not a proof about the family. | Decisive mismatch(es) under §3's mismatch rule, honestly scoped to A/B/C as simulated. |
| **K-REJECTED-AS-SIMULATED** | A, B, and C each fail decisively on transfer fingerprints *and* 249 shows the failure is structural (shared by the family's stated author procedure, not a parameter choice a plausible variant would flip). Wording must keep the qualifier; unqualified "key-first is dead" is forbidden. | §3 mismatch rule met for all three embeddings plus 249's structural argument, with variant-space stated. |
| **K-INCONCLUSIVE** (default) | Simulations non-comparable, under-replicated, fit/transfer unrecordable, metric set changed mid-batch, truncation/caps unreported, or siblings missing. Authorises nothing. | Any material deviation from §3, or missing bookkeeping in §7. Missing evidence never upgrades a verdict. |

Default entering the batch is **K-INCONCLUSIVE**; the batch earns its
way out of it only through §3. K-COMPATIBLE and K-STRAINED are both
legitimate, informative closes — neither authorises a follow-up batch
by itself, and neither changes any other line's verdict (§5).

Per-embedding sub-verdicts (A / B / C each: compatible / strained /
rejected-as-simulated / inconclusive) must be recorded separately
before the family state is chosen. The family state is not a vote:
one compatible embedding with two rejected siblings is K-COMPATIBLE
at most (the family survives through that embedding), and the
rejected siblings stay rejected — they may not be averaged away.
Conversely, B (token twice forced) failing says nothing about A
unless 249 shows the failing fingerprint is forced by both.

## 3. Decision rules for seats 241–249

**S1 — Comparability gate (applies before any number is read).**
Real and simulated fingerprints must be computed by the same code
path / definition (244), on artefacts of the same stated dimensions
or with the dimension difference itself counted as a fingerprint
(246). Replicate counts must be stated per embedding; a tail claim
("real value never occurs in simulation") is only as strong as the
replicate count behind it — with R replicates, the smallest
resolvable tail is ~1/(R+1), and wording must say so. Caps or
truncation in any simulation ⇒ that seat's counts are lower bounds
and it can support at most K-INCONCLUSIVE for the affected metric.

**S2 — Mismatch rule (what "strained / rejected" requires).**
A fingerprint mismatch counts only if: (a) the metric and direction
were in 244's set before results were compared (post-hoc metrics are
unpriced and recorded as observations, not evidence); (b) the real
value lies outside the simulated distribution at a tail that survives
correction for the number of (embedding × metric) pairs examined in
the batch — with three embeddings and a metric vector, single-metric
extremes are expected by chance; (c) it is a transfer metric for that
embedding (§1); and (d) it is not an artefact of a choice seats
245/246 priced as freely variable, unless the pricing shows the
needed value is itself implausible under the stated author prior.
One qualifying mismatch ⇒ that embedding at most *strained*; the
family states K-STRAINED / K-REJECTED-AS-SIMULATED additionally need
§2's all-embeddings condition.

**S3 — Support rule (what K-SUPPORTED requires).**
Seat 249's likelihood ratio must: (a) state the alternative(s) it is
a ratio against (puzzle-first family as Batch 26 will simulate it,
and/or the round-2 nulls — a ratio against iid / shuffled controls
alone discriminates nothing, the same straw-null error seat 240
barred on the generator line); (b) be computed on transfer metrics
only, with fit metrics listed and excluded; (c) integrate or
penalise fitted choices (245/246 pricing, §1 parameter count) rather
than conditioning on the real artefact's values for free; and
(d) clear a pre-stated materiality bar — coordinator records the bar
249 stated *before* its number is quoted; if 249 stated none, the
ceiling is K-COMPATIBLE however large the ratio looks, because a
threshold chosen after seeing the ratio is not a threshold.
Suggested bar for 249 to adopt or replace *in advance of quoting*:
log₁₀ LR ≥ 1 (10:1) for "material", ≥ 2 for "strong" — reported as
a ratio with its alternatives named, never converted into a
posterior without stated priors (seat 191's weights may be used if
named as judgement weights).

**S4 — Digit and letter fingerprints (247, 248) inherit Batch 24.**
The generator line is CLOSED, provenance-only; the digit stream's
conjunction (bans, clock, asymmetry — as summarised in batch-24
README / seat 240) and the two-block letter cycle (239) are facts a
retrofit simulation must either reproduce as transfer metrics or
miss honestly. A retrofit that *inputs* a digit generator fitted to
the real stream and then "matches" digit distribution has fit, not
transfer, credit. Conversely, a retrofit mismatch on digits/letters
strains that embedding's author procedure; it does not reopen the
generator line (§5) and must not be reported as generator evidence.

**S5 — Colour and grid-size pricing (245, 246) bounds the family.**
If matching M/G/N/O assignment or the 21-row grid requires a choice
that is rare under the stated author prior, that rarity is a cost
charged to every embedding that needs it (in 249's ratio, per S3(c)),
not a curiosity filed separately. If 245/246 instead show the real
choices are the natural/default ones, that removes a strain — it is
not positive evidence for key-first over puzzle-first, since a
puzzle-first author faces the same defaults. Symmetric costs and
symmetric defaults are exactly what Batch 26 must be charged/credited
identically (§4 P2).

**S6 — No candidate lane from simulation.** No Batch 25 outcome —
including K-SUPPORTED — authorises generating, filtering, or
oracle-checking real candidates, seed searches, or fragment
extractions. Simulation artefacts are synthetic; their keys/WIFs are
never printed or committed (counts and fingerprints only), same
discipline as a real hit. Any sibling that checked real candidates
must say so explicitly with counts; the coordinator records it as a
deviation from the simulation-only design, and its hits (expected 0)
enter §7's placeholders, not the verdict logic.

**S7 — Sibling contradiction.** If 241–243 and 244/247/248 disagree
(e.g. an embedding claims a match that 244's identical computation
denies), 244's computation governs the fingerprint and the embedding
seat's claim is recorded as superseded, with the discrepancy named
in the batch README. If 249's ratio contradicts the per-embedding
sub-verdicts, the sub-verdicts stand and 249 must show which input
produced the divergence; an unexplained divergence ⇒ K-INCONCLUSIVE.

## 4. Decision rules handed to Batch 26 (puzzle-first, seats 251–260)

Batch 26 is already rostered (251/252 passphrase→grid A/B, 253
brainwallet-native, 254 fingerprint compare, 255 by-eye manual map,
256 hint-generation, 257 token-first, 258 address-first, 259
construction-direction LR, 260 synthesis). Batch 25's verdict must
not be allowed to rig it. The coordinator applies:

- **P1 — Frozen metric vector.** Batch 26 uses seat 244's fingerprint
  set and definitions unchanged. New metrics may be added only if
  declared before Batch 26 simulations are compared to real, and
  then they are computed for Batch 25's embeddings too (from stored
  simulation output if available; if not available, the new metric
  is observation-only for direction purposes). Dropping a metric
  that strained key-first, or adding one chosen because it strains
  puzzle-first, voids the comparison ⇒ direction INCONCLUSIVE.
- **P2 — Symmetric accounting.** Same fit/transfer rule, same
  parameter-count / author-prior pricing (colour, grid size, token
  handling), same replicate-count honesty, same multiplicity
  correction, same materiality bar (S3(d)) for seat 259 as for 249.
  A cost charged to key-first in Batch 25 and waived for
  puzzle-first in Batch 26 (or vice versa) voids the comparison.
- **P3 — 259 is the direction seat; 249 is not.** Seat 249's ratio,
  whatever it says, is *within-family / vs stated alternatives*
  evidence. The construction-direction verdict is seat 259/260's,
  computed with both families' transfer fingerprints in hand.
  Batch 25's README must not contain a direction verdict ("author
  started from the key") — only a key-first family state from §2.
- **P4 — Outcome matrix (259/260 apply mechanically).**
  Rows = Batch 25 family state, columns = Batch 26 family state
  (same §2 vocabulary, mutatis mutandis):

  | Key-first \ Puzzle-first | Supported | Compatible | Strained/Rejected-as-simulated | Inconclusive |
  |---|---|---|---|---|
  | **Supported** | Both fit: direction undecided; fingerprints do not discriminate; record as such, no tie-break by narrative | Key-first favoured at S3 bar, scoped to simulated instances | Key-first favoured; puzzle-first instances named as rejected-as-simulated only | Direction open; Batch 26 owed a comparable run, not a verdict |
  | **Compatible** | Puzzle-first favoured at S3 bar, same scoping | **Direction undecided** — the honest default; both families can look like this | Weak favour key-first (compatibility vs strain is not an LR); no direction claim beyond that wording | Direction open |
  | **Strained/Rejected-as-sim.** | Puzzle-first favoured | Weak favour puzzle-first, same wording limit | Both strained: round-2 nulls (flawed-fixed / no-fixed / metering) gain relative weight; neither family rescued by the other's failure | Direction open; nulls noted |
  | **Inconclusive** | No direction claim until Batch 25 is made comparable | No direction claim | No direction claim | Direction undecided; record what comparability is missing |

  "Favoured" in every cell means *favoured among the simulated
  instances on transfer fingerprints* — never "the author did X",
  and never a candidate lane (S6 applies to Batch 26 identically;
  seat 256 hint-generation likewise: simulated hints resembling real
  hints are compatibility, not author evidence).
- **P5 — No re-simulation creep.** If Batch 26's result is
  unwelcome, the remedy is not re-running Batch 25 embeddings with
  tweaked choices until they fit; a revised embedding is a new
  instance, starts with its fitted choices counted, and needs its
  own pre-registration. Same in reverse. This is the construction-
  direction analogue of seat 195/230's "demoted, not rescued" rule
  for grey cells.
- **P6 — Priors stated once.** If 259 converts ratios to posteriors,
  it uses one stated prior set (e.g. seat 191's judgement weights,
  updated only by named evidence from batches 21–24) applied to both
  families. Different priors per family void the posterior; the
  ratios may still be reported.

## 5. What would reopen grey or generator (and what would not)

Batch 25 outcomes reopen **nothing** by themselves. The two closed/
demoted lines keep their own triggers, restated so the batch close
cannot blur them:

**Grey map** (batch 23: nine residual cells null as enumerated, on
top of the enumerated core already dead; seat 230's design governs):
reopened only by (a) author / new public evidence naming extraction
semantics (a sourced parameter — worked example, endpoint
declaration, or equivalent; author contact itself remains gated on
user approval, ROSTER3 batch 27 is public-surface only, NO
contacting author); (b) a pre-registered metric separation of grey
from matched M/G/N/shuffled controls surviving seat 230's
multiplicity bar (O3) — promotes that one cell to census/author-ask
priority, not a parameter sweep; or (c) an oracle hit.
Embedding C (243, grey-map retrofit) matching fingerprints is
**none of these**: a simulation in which grey extraction works by
construction shows the author *could* have built it that way; it
supplies no evidence the real grey cells extract anything, and grey
has never beaten its controls (batch 22 anchors F = 169 real vs
202/254/267/228 controls; batch 23 all-null). A clean-fragment-count
excess is never signal (seat 220 D4). Conversely, C failing strains
C, and must not be quoted as a further grey kill — grey's state is
already set by batches 22–23 evidence, not by simulation.

**Digit generator** (batch 24: CLOSED, provenance-only, seat 240):
reopened only by seat 240's three exhaustive triggers — (i)
author/tool evidence naming the generator or tool; (ii) a named
pipeline + seed reproducing all 525 digits exactly in CI (the only
route to a separately pre-registered capped seed-as-key lane);
(iii) independent evidence linking seed/parameters to key material.
Batch 25 digit/letter fingerprints (247/248), however extreme
against iid or shuffled controls, are explicit non-triggers (seat
240 §2); a retrofit that reproduces the digit conjunction by
construction is a composite fit, not an identification. K-SUPPORTED
with a digit mismatch, or K-STRAINED because of one, changes the
key-first family state only.

**Cross-crediting is forbidden in both directions:** key-first
compatibility does not credit grey extraction or generator ID;
grey/generator nulls do not strain key-first except where an
embedding's stated author procedure *requires* that mechanism
(e.g. C requires a working grey map — then batch 23's nulls are a
prior cost on C, recorded as such by 249, not double-counted as a
Batch 25 fingerprint miss).

## 6. MITM owner-PC gate reminder (unchanged by Batch 25)

The fragment/MITM lane is the programme's #1 actionable item and is
**independent of construction direction**: a true interior fragment
is searchable whether the author was key-first or puzzle-first, and
a key-first verdict neither creates nor destroys fragments. Batch 25
must not delay, re-rank, re-price, or substitute for it.

- **Frozen run:** Run A = R0, L = 36, grand-union F = 169, placements
  p = 2..9 (seat 220), executed per seat 210 §4's exact command
  spec. Expansion tiers R1/R1b/R2 (Run B) and R3/R4 (Run C) keep
  seat 220's sequencing and D1–D8 rules; Batch 25 adds no fragments
  and removes none. Simulation-derived "fragments" are synthetic and
  never enter any tier.
- **Gate state:** design READY, real run **NO-GO until seat 210 §3's
  gates are evidenced** — coordinator verifies each gate against CI
  artefacts, not prose: `RELATION_HIT` fix landed + self-test green
  (seat 202, batch-21 CI green), synthetic end-to-end planted-
  fragment recovery + negative control (206/208), benchmark gate
  measured on the owner PC (207 model is estimates until measured),
  checkpoint/resume + sealed-hit protocol ready before starting
  (209), and owner approval of the session. A gate with no artefact
  is an open gate, whatever any README sentence implies.
- **Reading rules:** HIT / RELATION_HIT (exit 2) = solved, stop
  immediately, token + counts only leave the machine, key/WIF never
  printed, committed, or logged. Clean null closes exactly the
  searched tier (unique fragments × placements as run) and nothing
  wider — not grey, not key-first, not the puzzle. Truncation or
  interruption without resume ⇒ counts are lower bounds, no closure.
- **Counts discipline:** Run A/B/C counts are never merged; controls
  are never searched (seat 220 D4); gross counts are never summed
  as unique (batch-20 ledger rule). Batch 25's simulation counts
  (§7) are a separate ledger again and must not be added to oracle,
  census, or MITM totals.

## 7. Batch-25 close protocol (coordinator checklist + placeholders)

The batch README must record, before any verdict sentence:

- Actual seats ran: `__/10` (planned ≠ ran); cumulative:
  `240 + __ = ___` programme seats.
- CI run id(s) and verdict, verified at job level:
  `run __________ GREEN/RED, first push / after fix __________`.
  No verdict sentence may rest on a still-running CI state; say
  "still running" plainly instead. Steps removed from the push
  workflow after green, per batches 21–24 practice: `yes/no`.
- Per-seat counts, counts only (no strings, keys, WIFs, or scalars):

  | Seat | Simulated replicates / artefacts | Fingerprints computed | Generated | Checked (real candidates) | Duplicates | Truncated | Hits | Relation_hits |
  |---|---|---|---|---|---|---|---|---|
  | 241 A | ___ | ___ | ___ | ___ (expected 0) | ___ | ___ | ___ | ___ |
  | 242 B | ___ | ___ | ___ | ___ (expected 0) | ___ | ___ | ___ | ___ |
  | 243 C | ___ | ___ | ___ | ___ (expected 0) | ___ | ___ | ___ | ___ |
  | 244 metrics | ___ | ___ | — | ___ (expected 0) | — | ___ | ___ | ___ |
  | 245 colour | ___ | ___ | ___ | ___ (expected 0) | ___ | ___ | ___ | ___ |
  | 246 grid/crop | ___ | ___ | ___ | ___ (expected 0) | ___ | ___ | ___ | ___ |
  | 247 digits | ___ | ___ | ___ | ___ (expected 0) | ___ | ___ | ___ | ___ |
  | 248 letters | ___ | ___ | ___ | ___ (expected 0) | ___ | ___ | ___ | ___ |
  | 249 LR | — | ___ transfer / ___ fit excluded | — | 0 | — | — | ___ | ___ |
  | 250 this seat | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
  | **Batch total** | ___ | ___ | ___ | ___ | ___ | ___ | **___** | ___ |

- Per-embedding fit/transfer metric lists (§1) and fitted-choice
  count, including 245/246 pricing charged: `A ___ / B ___ / C ___`.
- Seat 249's stated alternatives, pre-stated materiality bar, and
  log₁₀ LR: `alternatives __________; bar ___; log₁₀ LR ___`.
  If no bar was pre-stated, record the K-COMPATIBLE ceiling (S3(d)).
- Per-embedding sub-verdicts, then the single family state from §2
  vocabulary only: `A ___; B ___; C ___; family ___`.
- Any deviation from §§1–3 (post-hoc metric, changed definition,
  real candidates checked, missing controls/replicates), named with
  its downgrade consequence, in the same README that reports it.
- Grey state and generator state carried forward verbatim
  (grey: batch-23 all-null, demoted; generator: CLOSED,
  provenance-only) unless a §5 trigger fired — name it if so.
- MITM gate state (§6) restated in one line: gates evidenced /
  open, Run A not started / started / verdict. Batch 25 does not
  change it; the reminder exists so simulation work never silently
  displaces the actionable lane.
- Hits stated as a number. If hits = 0, "NOT SOLVED" stated plainly.

If the close cannot fill an item, the README says so and the family
state defaults to K-INCONCLUSIVE. Missing bookkeeping never
upgrades a verdict.

## 8. What would change my mind

On direction: Batch 26 run under P1–P6 with seat 259's ratio
clearing the same bar seat 249 was held to — in either direction.
On grey: a sourced extraction parameter or a control-beating
separation (§5), not a retrofit that works by construction. On the
generator: seat 240's three triggers, not a fingerprint. On the
puzzle itself: the owner-PC MITM Run A verdict (§6) or an author
worked example — both worth more than any further simulation, and
neither gated on Batch 25's outcome.

## Candidates checked

0. No candidate was constructed, checked, or printed in this seat;
no simulation was run locally. Sibling results were not read,
predicted, or counted.

## Hits

0. Puzzle remains NOT SOLVED.

## Next step

Coordinator: fill §7's placeholders from seats 241–249 and batch-25
CI, apply §§2–3 mechanically, record per-embedding sub-verdicts and
the single family state in the batch README, and hand Batch 26 the
P1–P6 rules with 244's metric vector frozen. Carry grey (demoted,
batch-23 all-null) and generator (CLOSED, provenance-only) forward
unchanged absent a §5 trigger, and keep the MITM Run A gate (§6)
visible as the actionable lane. No commit or push from this seat.
