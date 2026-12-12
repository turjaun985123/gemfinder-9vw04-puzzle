# Agent 529 — Tier-table v6: gross vs unique, deferred rows + reopening triggers (ROSTER6, Batch 53)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Bookkeeping only:
no enumeration, no oracle query, no local run/build/test/grind,
no author contact, no candidate/fragment/scalar string
reproduced, no shared file edited, no commit. Sources read:
batch-45/agent-448.md, batch-37/agent-369.md,
batch-45/agent-449.md — only those three. Sibling batch-53 files
deliberately not read; the UNSET list is carried from 448 as-is
(recovery seats run in parallel, coordinator reconciles).
Programme state as tasked: HEAD 02a3747, cumulative 480, hits 0,
NOT SOLVED. Every count below is quoted from the three sources
or is arithmetic on them, labelled as such; nothing was
re-measured here, and no post-batch-45 tier/trigger evidence is
asserted — trigger states are carried from 449's batch-44-close
audit, not re-audited. CI is the only judge. Weights carry
verbatim **K 6.4 / P 5.5 / N 88.1**; tier accounting moves no
weight. Priceable only — no run authorised, Gate A UNAPPROVED,
Gate B NO-GO, Run A NOT STARTED, solver UNBUILT (448/449).

Companion script `tools/ci/check_529_tiers.py` (pure stdlib,
counts only) parses the published figures in
`experiments/batch-45/agent-448.md` and asserts this table's
arithmetic identities; **not run locally**, so every figure here
is CI-pending/unverified until the coordinator wires it in and
CI is green on the exact commit. Expected output pre-registered
in §5.

## 0. Quoting rules (inherited from 448 §0 / 369, unchanged)

1. **F_unique prices; gross prices nothing.** Gross is never
   summed as unique; lanes are never summed across.
2. **UNSET ≠ 0.** A cell with no published measured count is
   UNSET by name, never interpolated, never zero-filled.
   Measured 0 (R2) is a result; UNSET closes nothing. (369 §3.1:
   `0` / `TBD` / `NA` are three different values; blank is
   forbidden. Here 448's UNSET = 369's not-yet-measured cell.)
3. **Truncated > 0 or unstated = lower bound / no closure.**
   "Truncated=0 everywhere" is quotable only lane-qualified:
   batch-37 census seats 361–368, CI 48933814407 GREEN. It does
   not cover seat-211's capped expansion, batches 24/26 oracle
   lanes (truncated not stated), R6 (not censused by the 361
   script), or hash-lane per-cell counts (unpublished).
4. **Deferred ≠ closed ≠ unranked ≠ empty** (369 §1). Admitted +
   deferred = F_unique wherever a cut exists; rows with no cut
   state deferred = 0 explicitly. `EXCLUDED` (R6, controls) ≠
   deferred; `UNRUN-FROZEN` (R0) ≠ deferred; `UNRANKED` (missing
   field) ≠ deferred.
5. **Controls never searched**; control counts are D4 baselines
   only (`NA` in searched/deferred cells, 369 §4.6).
6. **A trigger alone spends nothing** (369 §5, 449): reopening =
   named trigger evidence **plus** a declared decision recording
   scope, counts, band/hour cap, and solver variant.

## 1. Tier table v6, cell by cell (carried from 448 §1)

Gross = distinct F_clean before cross-row dedupe. Where 448's
sources publish no gross figure, gross is **UNSET** — not
reconstructed here.

| Tier / L | Gross F_clean | F_unique (real) | Controls F | Truncated | Admitted | Deferred | Status |
|---|---|---|---|---|---:|---:|---|
| R0 L36 frozen Run A | 330 derived* | **169** (tier12 66, distinct 1586) | 202/254/267/228 | **0 measured** | 169, 0 searched | 0 | unrun (`UNRUN-FROZEN`) |
| R1 L40 | UNSET | **336** (total 2^18.0) | UNSET | **0 measured** | 336 | 0 | unrun, priceable |
| R1 L39 | UNSET | **338** (2^21.3) | UNSET | **0 measured** | 338 | 0 | unrun, priceable |
| R1 L38 | UNSET | **346** (2^24.5) | UNSET | **0 measured** | 346 | 0 | unrun, priceable |
| R1 L37 | UNSET | **348** (2^27.7) | UNSET | **0 measured** | 348 | 0 | unrun, priceable |
| R1b L36 novel | union 471† | **311** novel (2^30.9) | UNSET | **0 measured** | 311 | 0 | unrun, priceable |
| R2 L41 | 0 by supply | **0** | UNSET | **0 measured** | 0 | 0 | closed-null (supply) |
| R2 L42 | 0 by supply | **0** | UNSET | **0 measured** | 0 | 0 | closed-null (supply) |
| R2 L43 | 0 by supply | **0** | UNSET | **0 measured** | 0 | 0 | closed-null (supply) |
| R2 L44 | 0 by supply | **0** | UNSET | **0 measured** | 0 | 0 | closed-null (supply) |
| R3 L35 | UNSET | **479** | 388/393/477/476 | **0 measured** | 14 frozen / 218 tiled | **465 / 261** | deferred (`DEFERRED-BUDGET`) |
| R4 L34 | UNSET | **490** | UNSET | **0 measured** | 143 qualifiers‡ | **347** derived§ | deferred (`DEFERRED-INADMISSIBLE`) |
| R5 L33–29 | UNSET per length | **499..558** by length | UNSET | **0 measured**¶ | 0 | = F_unique per length | deferred (`DEFERRED-DEFAULT`) |
| R6 L24–28 | UNSET | UNSET (recorded in census rows, not quoted in sources) | UNSET | **UNSET** — not censused by 361 script | 0 | = F_unique (UNSET) | deferred/excluded (`EXCLUDED`, 369 §1) |

\* R0 gross 330 is arithmetic only: F_unique 169 + published
dedupe duplicate excess 161. Quote as derived, never as a
measured gross cell.
† R1b union 471 is the deduplicated L36 union before R0-overlap
removal (471 − 160 = 311); not a gross sum of family cells.
Overlap removals shrink R1b, never R0.
‡ R4 qualifiers 143 via the D4-flagged post_text_token family
only; multiplicity≥2 route 0; R4_VERDICT=
QUALIFIERS_LOWER_BOUND — the lower-bound caveat travels with any
quotation. Per 449, the deferred remainder is therefore at most
347 (upper bound), exact count not asserted here.
§ R4 deferred 347 = 490 − 143, arithmetic on published counts.
¶ R5 truncated=0 rests on the batch-37 blanket statement plus
437 §6 (via 448); per-length R5 truncated values are not
individually published. Quoted as measured-blanket, not per-cell.

Arithmetic checks (published counts only): 471−160=311;
14+465=479; 218+261=479; 490−143=347; 169+161=330. R1 F_unique
sum 336+338+346+348=1,368 is a within-tier unique-side sum for
reconciliation only — not a candidate total, prices nothing by
itself. Gross→unique bridge (369 §4.3) cannot be completed
cell-wise from the published record: removal-class splits are
UNSET (§2), so no row-sum total is quoted.

Run A unchanged assertion (448 §1, re-asserted): **Run A NOT
STARTED, solver UNBUILT, NO-GO, L=36, F=169, tier12=66,
distinct=1586, truncated=0, p=2..9 ungated, controls never
searched, candidates 0, hits 0.** Run A/B/C counts are separate
ledgers, never summed (369 §4.5). No unique-candidate programme
total exists (448 §4, D7 frozen); 448's gross oracle-lane figure
660,133 (seats 1–440) is carried as of 448 only and is **not**
re-asserted or extended to cumulative 480 by this seat — that
extension is not in the three sources read.

## 2. UNSET cells, named (carried from 448 §2 as-is)

Recovery seats run in parallel; this list is not updated from
them. Coordinator reconciles.

- Gross F_clean: R1 L40/L39/L38/L37, R3 L35, R4 L34, R5 per
  length L33–29, R6 L24–28. (R0 gross derived-only, R1b union
  published, R2 zero-by-supply.)
- Removal-class splits (cross-row dedupe, subsumption) and
  distinct generated/censused: every tier row — not transcribed
  in the source files. Duplicates-removed = gross − F_unique
  therefore cannot be reconciled cell-wise from the published
  record except R0 (161) and R1b R0-overlap (160).
- Controls F: R1 (all lengths), R1b, R2, R4, R5, R6. Published
  only R0 (202/254/267/228) and R3 (388/393/477/476; real not
  control-beating).
- Gate-passer counts per placement: not in the source files.
  Tail gate p=10 admissible-unrun, p=11 declared-decision only,
  p≥12 dead at family scale.
- Hash lanes: H1 already run sunk inside batch-23's 35,239,
  hits 0, per-cell counts unpublished — conditional, no
  estimates; H2 gaps unrun.
- R6 F_unique and truncated: UNSET (excluded outright;
  memory-bound infeasible at any F≥1).
- Seat-211 expansion row counts: lower bounds (20,000 cap),
  superseded in part by batch-37 tiers; closure scope void
  wherever still quoted.

No UNSET cell above is zero, closed, or searched. Filling any
of them requires the CI census rows or a new CI census — not
arithmetic on this table.

## 3. Deferred rows + reopening triggers (369 format; states carried from 449)

Each row: measured count, reason code (369 §2), named reopening
trigger (369 §5). Trigger state = 449's audit at batch-44 close,
carried unchanged; this seat read no later evidence, so "NOT
FIRED" means not fired on the sources read, not a fresh audit.
General non-triggers (369 §5 + 449, every row): hint/theme
restatement or K/P/N movement; elapsed time/batch count/silence;
close-claim without mechanism; null in another tier/run; gate
pass (D3); control excess alone outside R4 admission (D4);
single-family multiplicity (D5); scenario/pricing tables;
synthesis sentences or omission from a table. General route:
new fragment source (parameter-bearing author answer, breakdown
yield, bar-passing separation) creates *new rows* on their own
counts; it does not retroactively admit old deferred fragments
unless the evidence names them. At 449's audit that route had
not fired (breakdown INTAKE-NOT-LANDED, Gate A unapproved).

| Row | F_unique | Admitted | Deferred | 369 state / reason | Reopening trigger (any one, + declared decision) | Trigger state (449, batch-44 close) |
|---|---:|---:|---:|---|---|---|
| R3 L35 frozen ≤32 | 479 | 14 | **465** | `DEFERRED-BUDGET` / `BAND-CUT` | owner raises band/hour cap; negation tiling re-frozen **and** re-proven repricing cap; measured cheaper solver/rate at bench gate; declared placement restriction (deferred pairs recorded); new source naming these fragments | NOT FIRED |
| R3 L35 tiled ≤35 | 479 | 218 | **261** | `DEFERRED-BUDGET` / `BAND-CUT` | same as above (465/261 are alternative band outcomes, never summed) | NOT FIRED |
| R4 L34 non-qualifiers | 490 | 143 qualifiers (lower bound, unsearched) | **≤347** derived | `DEFERRED-INADMISSIBLE` / `NO-ADMISSION` | new independent-family multiplicity ≥2 (D5) or D4 flag with denominators, on measured artefacts, for named fragments; owner per-fragment admission waiver at priced cost. Tiling alone does **not** reopen | NOT FIRED |
| R5 L33–29 | 499..558/length | 0 | = F_unique per length | `DEFERRED-DEFAULT` / `NO-LANE` | single fragment at single declared motivated placement with multiplicity ≥3, own declared decision; or owner approves 2^45-class budget, re-pricing from L33 first | NOT FIRED |
| R6 L24–28 | UNSET | 0 | = F_unique (UNSET) | `EXCLUDED` (not deferred, 369 §1) | none inside census programme; no trigger manufactured | EXCLUDED, not deferred |
| Hash H1 | per-cell UNSET | — | none | closed-searched-null (sunk, batch-23, hits 0), counts `FIELD-MISSING` | none — counts recovery is bookkeeping, not reopening; a new hash lane is a new row | NO TRIGGER / NONE FIRED |
| Hash H2 gaps | UNSET | 0 | unrun | `DEFERRED-DECISION` / `OWNER-DEFER` | declared owner decision naming H2 cells, measured counts/caps, controls, budget, after pre-registered design/pricing; or new source defining H2 cells | NOT FIRED |
| Tail p=11 | gate-passers UNSET | 0 | gate-passers | `DEFERRED-GATE-EXCLUDED` / `SCOPE-EXCLUDED` | pre-run declaration including p=11 passers at own priced counts (post-hoc inclusion = new run) | NOT FIRED |
| Tail p≥12 | — | 0 | none | dead at family scale, not deferred | none named; not re-spent (single-fragment new-source declaration would be a new row) | DEAD, NOT DEFERRED |
| R0/R1/R1b | 169 / 336–348 / 311 | all | 0 | `UNRUN-FROZEN` (R0) / admitted-unsearched, no cut | n/a — unrun, not deferred; execution needs its own gate/decision, not a reopening | unrun |
| R2 L41–44 | 0 | 0 | 0 | closed-null (supply), measured zero | n/a — `EMPTY`/zero-by-supply is a result, closes that length only | closed-null |

Adjacent conditional lanes audited by 449, outside/at the edge
of 369's row format, carried for completeness: mirror residual
(trigger: sourced mirror parameter; NOT FIRED at batch-44 close,
else `GATE-CLOSED-SKIP`) and skip-N (outside 369 format; trigger:
sourced hint-derived N frozen with priors, no N sweep; NOT
FIRED). Neither is a deferred tier row; neither is closed or
searched.

Null boundaries (369 §6, binding on any future quote): a subset
null must state its deferred count in its first sentence; a null
closes exactly the searched fragments at exactly the searched
placements and nothing deferred, partially searched, or in
another tier/length; longer-fragment nulls close nothing at
shorter lengths (subsumption flows short→long only, by recorded
pair); `EMPTY-AS-RESULT` never means a length is closed.

## 4. Discrepancy states (carried from 448 §4, not re-audited)

As of 448: D1 corrected (batch-29 headline 38,930; cumulative
660,133 gross oracle-lane, seats 1–440, unchanged); D2–D8 and
D10 carried; D9 fixed, not carried; D7 frozen (cross-seat
overlap unquantified — permanent unique-total blocker, retirable
only by a counts-only hash-set union in CI, never done). This
seat extends none of these states past 448's sources; seats
441–480 reconciliation belongs to the coordinator/other seats.

## 5. Script and pre-registered expected output

`tools/ci/check_529_tiers.py` written (pure stdlib, counts
only): parses `experiments/batch-45/agent-448.md` for the
published figures above and asserts the arithmetic identities.
Not run locally. On CI green it must print exactly:

```
check_529_tiers: R0 F_unique=169 tier12=66 distinct=1586 truncated=0 controls=202/254/267/228 gross_derived=330
check_529_tiers: R1 F_unique L40=336 L39=338 L38=346 L37=348 truncated=0 gross=UNSET
check_529_tiers: R1b union=471 overlap=160 novel=311 truncated=0
check_529_tiers: R2 L41-44 F_unique=0 empty-by-supply truncated=0
check_529_tiers: R3 F_unique=479 frozen_admitted=14 deferred=465 tiled_admitted=218 deferred=261 truncated=0
check_529_tiers: R4 F_unique=490 qualifiers=143 deferred_le=347 truncated=0 lower_bound=1
check_529_tiers: R5 F_unique_range=499..558 deferred=all truncated=blanket0 gross=UNSET
check_529_tiers: R6 F_unique=UNSET truncated=UNSET state=EXCLUDED
check_529_tiers: triggers_carried_from_449=NOT_FIRED p_ge_12=DEAD_NOT_DEFERRED H1=NO_TRIGGER
check_529_tiers: PASS candidates=0 hits=0
```

Any line differing, or a missing published figure in 448, must
fail the step (exit 1) rather than print PASS — transcription
drift is a reconciliation item, not a silent edit to this table.

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. This seat searched
nothing, ran nothing locally, contacted nobody, edited no
shared file, and committed nothing.

## Next step

Coordinator: reconcile this v6 table against the parallel
batch-53 recovery seats (UNSET list carried as-is here), wire
`tools/ci/check_529_tiers.py` as a temporary batch-53 CI step;
on green, the table stands as the quotable tier state
(F_unique measured, truncated=0 lane-qualified, gross/controls/
gate cells UNSET as named, deferred counts + triggers as
ledgered, no unique total). No run is authorised by this
re-assertion.
