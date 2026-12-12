# Agent 240 — Generator verdict design + decision rules (Batch 24, seat 240)

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
Design/synthesis only: no script, no simulation, no local run, no
candidate constructed, checked, or printed. Siblings 231–239 are
running in parallel; their results are unknown at writing time and
nothing below asserts, predicts, or pre-counts them. This seat fixes,
in advance, how whatever they produce must be judged — so the batch
close cannot move the goalposts after seeing the numbers.
Sources read for this seat, by assignment: agent-194 (generator
verdict v2, Round 2 seat 194/200) and the batch-23 README only.
Claims about earlier seats are as summarised in agent-194.

**Default verdict entering Batch 24: generator = provenance-only,
CLOSED as a key-recovery lead (agent-194 §4). Batch 23 does not
change this: it was a grey-residual batch (seats 221–230, actual
10/10, cumulative 230), CI 48926512066 GREEN first push, 9 scripts
generated 71777, checked 35239, duplicates 36538, truncated 0,
hits 0, relation_hits 0, all 9 residual cells null as enumerated.
A grey-semantics null is evidence about extraction, not about the
digit-stream generator, and it supplies none of agent-194's reopen
triggers. Within the two sources read here, agent-194 §3's
pre-registered pricing test for the two length-7 repeats has no
recorded result; if a sibling runs it, §3 below is the rule it is
judged by, verbatim. Absent a trigger in §2, Batch 24 closes with
the same verdict it opened with, however interesting its
fingerprints look.**

## 1. What is already settled (not re-litigable by Batch 24 fingerprints)

Per agent-194, summarising batch-15 CI and seats 141–149, 181, 188:

- Every single-mechanism generator class is rejected as sole
  mechanism (rejection sampler, memoryless step kernel, shuffle-bag
  at every block size, letter-arc system, raw human/keyboard, plain
  PRNG extraction, Kronecker/Beatty, ciphertext/fixed-width
  payload). The real stream was extreme on 75/162 metrics vs iid
  and 78/162 vs shuffled controls.
- The residual gap is a conjunction: reflection asymmetry
  (+1:6 vs −1:28), hard lag-1–3 repeat bans, a ~9.5 repeat-gap
  clock, per-digit tilt, phase effects, ±3/±4 steps dominant
  (62.6%). A composite PRNG + asymmetric postprocess fits this by
  construction and is underdetermined by ~35 summary statistics.
  Fitting the conjunction is a description of ignorance, not an
  identification.
- Seat 188 established process *shape* only: script/formula
  generating the pair stream, then a monospace renderer colouring
  by letter class; a distance-based selection rule is a plausible
  author-code shape for the +1 suppression. It names no rule, no
  PRNG, no seed, and itself concludes seed search stays closed.
- Seat 181's lag-28/29 equality peak (105/496 at lag 29) is the
  third harmonic of the ~9.5 clock (peaks at 9/10, 19, 28/29),
  already in the earlier fingerprint. It is corroboration of the
  clock, not evidence for a period-29 mechanism. "Period 29" must
  not be added to the fingerprint on equality counts alone.
- The digits are known exactly (525 pairs, zero uncertain
  characters). Regenerating them adds no key bits:
  I(key; generator ID | digits) = 0 if the seed was chosen
  independently of the key. The blocking unknown remains the
  grey-map extraction function, on which generator ID is silent;
  grey has never beaten its controls, and batch 23's 9 null cells
  extend that record without touching the generator question.
- Counter-evidence already on record: seat 188's arbitrary-literals
  reading (letter permutation, palette, 25×21 size) argues against
  "parameters encode the answer"; its complete-grid reading argues
  against "stream continuation".

Decision consequence: a Batch 24 result that merely re-measures
any item above — new metric, new composite fit, new distance-rule
variant, new harmonic — is **confirmatory bookkeeping**. It cannot
upgrade the verdict, however small its p-value against iid. iid is
a straw null: it was rejected on 75/162 metrics, so "impossible
under iid" discriminates nothing. Every Batch 24 claim must be
priced against the best composite null (clock + bans + asymmetry),
or it is not priced at all.

## 2. Verdict states and the only transitions between them

The generator line has exactly five verdict states. Batch 24 may
move between them only via the named transitions; there is no
"promising", "warm", or "worth another batch" state.

| State | Meaning | Entered only by |
|---|---|---|
| **CLOSED** (default) | Provenance-only; no generator seats, no seed search, no oracle candidates on this line. | Starting state (agent-194 §4); also the landing state for every null/noise outcome below. |
| **CLOSED+F9** | Still closed, but repeat clustering is a priced, real extra fingerprint feature any future named mechanism or author answer must explain. | The §3 pricing test meeting its pre-registered "real feature" rule in full. |
| **INCONCLUSIVE** | The pricing test landed in its pre-registered grey zone, or was run with deviations that void its decision rule. Recorded as such; authorises nothing. | §3 grey zone, or any material deviation from the §3 spec. |
| **REOPENED** | A named mechanism or author/tool evidence exists that can be tested. Reopening authorises *testing that named thing*, not a general generator programme. | One of the three exhaustive triggers below. |
| **IDENTIFIED** | A named pipeline + seed reproduces all 525 digits exactly in CI. Only then may a capped seed-as-key lane be pre-registered. | Exact reproduction (trigger ii), verified per §5. |

Reopen triggers (agent-194 §4, exhaustive — Batch 24 may not add
a fourth):

1. Author/tool evidence naming the generator or tool (e.g. answers
   to seat 188's P5 questions: code vs spreadsheet vs AI, and if
   AI, code or raw text).
2. A named pipeline + seed reproducing all 525 digits in CI.
   This, and only this, justifies pre-registering the capped
   seed-as-key lane (≤20,000 oracle checks) — as a separate,
   pre-registered design, never as an ad-hoc extension of a
   Batch 24 seat.
3. Independent evidence linking seed/parameters to key material.

Explicit non-triggers, whatever their statistical dress: a smaller
p-value against iid or shuffled controls; a composite that fits
more metrics; a distance-based rule that fits the asymmetry; lag
harmonics at any multiple of ~9.5; repeat clustering by itself
(it earns at most CLOSED+F9); renderer/provenance detail; grey
results in either direction (batch 23's nulls included); a
sibling's intuition that a mechanism "feels author-plausible"
without a named, testable pipeline.

Key-relevance is a separate axis from identification and needs its
own evidence under one of agent-194 §5's four extra hypotheses
(seed = key material; generator = payload decoder with a named
encoding; stream continuation; parameters encode the answer).
IDENTIFIED without such evidence is provenance, still not a key
lead. No Batch 24 wording may blur "we can regenerate the digits"
into "we are closer to the key".

## 3. The one pre-priced test: length-7 repeat clustering

The sole unpriced statistic on this line is seat 181's two
length-7 repeats at distance 29 (`4863152`, `6318527`), found
post hoc by scanning lengths and distances. Agent-194 §3 fixed
its pricing test in advance. If any Batch 24 sibling runs it, the
spec and decision rule are agent-194 §3 verbatim; this seat
restates them as the judging standard and adds only compliance
checks. If nobody runs it, the "unpriced" verdict stands and
nothing else changes — that is a legitimate batch outcome, not a
gap to be filled by narrative.

Spec compliance checklist (all required; any miss ⇒ INCONCLUSIVE
at best, with the deviation named in the batch README):

- Nulls: (a) distance-based selection (next digit uniform among
  digits with |d − prev| ≥ 2, d not in previous 3); (b) rejection
  sampler with lag-1–3 ban + fitted step-asymmetric weights;
  (c) gap-clock balancing sampler (hazard rising with gap age,
  lag-1–3 ban); (d) shuffle-bag block 10 with lag-1–3 constrained
  shuffle, as control. A substituted or omitted null voids the
  rule, because the rule quantifies over *every* core-passing null.
- Each null must first pass the pre-existing core metrics at the
  pre-existing flag definition on transfer metrics. A null that
  fails core metrics is reported but can neither acquit nor
  convict; silently dropping it, or silently keeping it, both
  void the rule.
- Parameters fitted on core metrics only, never on repeat
  statistics. Fitting to T1/T2/T3 and then "testing" T1/T2/T3 is
  circular and voids the rule.
- 20,000 replicate streams of 525 digits per null. Fewer
  replicates cannot resolve p ≈ 0.001 and downgrade any
  "real feature" claim to INCONCLUSIVE.
- Statistics computed identically on real and simulated streams:
  T1 = number of exact repeated substrings of length ≥7 (maximal,
  non-overlapping occurrences counted once per pair; real T1 = 2);
  T2 = max over lags L = 4..60 of the longest run of consecutive
  lag-L equalities (real T2 ≥ 7, exact value computed in CI from
  the grid data, not asserted); T3 = lag-29 equality count
  (calibration; real T3 = 105). T2 is a maximum over ~57 lags by
  design — that is the multiplicity correction for the post-hoc
  discovery, and reporting a single-lag p-value instead voids
  the rule.
- Statistics only: 0 oracle candidates generated or checked by
  this test, counts/percentiles only in output.

Decision rule (pre-registered in agent-194 §3, unchanged):

- **Real feature ⇒ CLOSED+F9** iff P(T1 ≥ 2) < 0.001 **and**
  P(T2 ≥ real T2) < 0.001 under *every* core-passing null.
  Both statistics, every null, strict inequality. One statistic
  or one null short is not "mostly real"; it is not F9.
- **Noise ⇒ CLOSED, matter closed** if any core-passing null
  gives P ≥ 0.01 on either statistic. The repeats are then priced
  as clock-correlation/selection noise, seat 181's observation is
  closed entirely, and it may not be revived by re-slicing
  (different length, different lag, different substring pair)
  without a new pre-registration that prices the re-slicing.
- **Grey zone ⇒ INCONCLUSIVE** if all core-passing nulls give
  P in [0.001, 0.01) on the deciding statistic(s). Recorded as
  inconclusive; authorises no follow-up batch by itself. Running
  more replicates to push a grey-zone p across a threshold is
  allowed only if pre-registered before the extra replicates are
  seen, with the final threshold rule stated in advance;
  otherwise the grey-zone verdict is final for this statistic.

Consequences either way (agent-194 §3): F9 is a feature to
explain, not an identification, not a period-29 lane, not a seed
space, and not a key lead. A "real feature" outcome must be
reported with the sentence "generator remains provenance-only and
closed" attached, because that is what the rule says.

## 4. Decision rules for other sibling result types

Whatever seats 231–239 were assigned, their outputs land in one
of these rows. The coordinator applies the row; the sibling's own
framing does not override it.

| Sibling result | Verdict effect | Authorised next step | Forbidden inference |
|---|---|---|---|
| Fingerprint re-measurement / new metric extreme vs iid or shuffled | None. CLOSED stands. | Record in batch README with counts. | "New anomaly ⇒ generator is live." |
| New composite / distance-rule / kernel fit to the conjunction | None, unless it also clears §5's identification bar. | Record which conjunction items it fits and which it misses. | "Fits everything ⇒ identified." A composite that fits by construction is underdetermined. |
| Named single mechanism claimed to fit | Testable claim; verdict moves only per §5. | Pre-register its core/transfer metric test before running it. | Accepting fit on the metrics it was designed against. |
| Period-29 (or other period) claim from equality peaks | None. Harmonics of the ~9.5 clock are predicted. | Require broader structure: step-sequence recurrence at the period, elevated length-5/6 repeats at that lag specifically, priced vs composite null. | Naming a period from equality counts. |
| Repeat-clustering statistics other than §3's T1/T2 | None. Post-hoc slices are unpriced. | Fold into §3 if it runs; else record as unpriced. | Quoting iid or single-lag p-values as evidence. |
| Seed search proposed or run without trigger (ii)/(iii) | None; out of scope for this line. | Stop; record that it was not authorised by the verdict design. | Treating a searched seed space as progress. |
| Author/tool evidence obtained | REOPENED, scoped to testing the named thing. | Pre-register the test of the named pipeline/tool. | Expanding reopening into a general generator programme. |
| Exact-reproduction claim (named pipeline + seed, all 525 digits) | IDENTIFIED only after §5 verification in CI. | Verify; then, separately, pre-register capped seed-as-key lane (≤20,000 checks) if pursued. | Any key claim before verification; any uncapped lane. |
| Grey/extraction result (either direction) | None on the generator axis. | Judge under the grey line's own verdict design. | Cross-crediting grey progress to generator ID, or vice versa. |
| Null / negative result | CLOSED stands, strengthened. | Record counts; close. | "Null here ⇒ try the neighbouring variant next batch" without a named mechanism. |

## 5. Identification bar (for any "we found the generator" claim)

All of the following, in CI, on the exact commit reported:

1. **Named pipeline**: specific algorithm/rule, specific PRNG (or
   specific entropy source), specific seed/parameters — stated
   before the verification run, not reverse-fitted from its
   output. "A distance-based rule with some PRNG" is a shape,
   not a pipeline.
2. **Exact reproduction**: all 525 digits, in order, byte-for-byte
   against the grid data. 524/525 is a miss, reported as a miss
   with the first divergence position; near-misses earn no partial
   identification.
3. **No silent degrees of freedom**: every parameter, constant,
   and ordering choice in the pipeline is either named in advance
   or counted. A pipeline with enough free parameters to encode
   the stream has reproduced nothing.
4. **Separation**: if identification is claimed statistically
   rather than by exact reproduction, it must meet the
   pre-existing bar summarised in agent-194 (0 core flags,
   separation ≥3 flags from the next-best class, specific named
   pipeline) on transfer metrics the mechanism was not fitted
   against. Nothing in batches through 23 has met this bar.
5. **Key-relevance stated separately**: which of the four extra
   hypotheses (seed = key; payload decoder with named encoding;
   continuation; parameters encode answer) is claimed, and what
   independent evidence supports it. No evidence ⇒ provenance
   only, even if IDENTIFIED.

## 6. Batch-24 close protocol (coordinator checklist)

The batch README must record, before any verdict sentence:

- Actual seats ran (x/10) and cumulative count, in the batch-23
  README style; planned seats are not ran seats.
- CI run id and verdict (green/red, first push or after fixes),
  verified at job level. No verdict sentence may rest on a
  still-running or unverified CI state; say "still running"
  plainly instead.
- Per-script counts in the established form: generated, checked,
  duplicates, truncated, hits, relation_hits — with generator
  statistics seats reporting replicates and percentiles instead of
  candidates, and 0 candidates stated explicitly where the design
  forbids them (§3 test included).
- Whether agent-194 §3's pricing test was run; if yes, the §3
  compliance checklist item by item, real T1/T2/T3, per-null
  P(T1 ≥ 2) and P(T2 ≥ real T2), which nulls passed core
  metrics, and the resulting state (CLOSED / CLOSED+F9 /
  INCONCLUSIVE) by the pre-registered rule — not by narrative
  summary of the p-values.
- Any deviation from a pre-registered spec, named as a deviation
  with its downgrade consequence, in the same README that reports
  the result.
- The verdict state after the batch, using §2's vocabulary only,
  and — if REOPENED or IDENTIFIED — which trigger fired and what
  single scoped test it authorises next.
- Hits stated as a number. If hits = 0, "NOT SOLVED" stated
  plainly. A hitting candidate, if one ever occurs, is never
  printed or committed; it is reported as a hit count and handled
  outside the repo.

If the close cannot fill an item, the README says so and the
verdict defaults to CLOSED (or INCONCLUSIVE for a partially-run
§3 test). Missing bookkeeping never upgrades a verdict.

## 7. What would change my mind

Exactly the §2 triggers, and nothing cheaper: author/tool evidence
naming the generator; a named pipeline + seed reproducing all 525
digits in CI; independent evidence tying seed/parameters to key
material. Short of those, the §3 test can add F9 to the residual
gap or close seat 181's observation — both worthwhile, neither a
revival. The generator question's remaining value is provenance,
a prior on extraction semantics (stream-primary, columns are wrap
artefact, extraction probably simple code), and questions for the
author, which remain worth more than any further simulation.

## Candidates checked

0. No candidate was constructed, checked, or printed in this seat;
no simulation was run locally. Sibling results were not read,
predicted, or counted.

## Hits

0. Puzzle remains NOT SOLVED.

## Next step

Coordinator: judge seats 231–239 by §§2–5, close Batch 24 by the
§6 checklist, and carry the resulting verdict state — expected
CLOSED, at most CLOSED+F9 via the §3 rule — into the batch README
verbatim. Key-recovery effort stays on the grey-map extraction
function and the author-question pack; generator ID is not a
substitute for either. No commit or push from this seat.
