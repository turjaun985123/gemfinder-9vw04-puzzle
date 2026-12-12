# Agent 448 — Tier-table gross-vs-unique re-assertion (ROSTER5, Batch 45)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Bookkeeping only:
no enumeration, no oracle query, no local run, no author contact,
no candidate/fragment/scalar string reproduced, no shared file
edited, no commit. Sources read: batch-37 README, agent-361,
agent-370, agent-437, agent-438, batch-44 README. Every count
below is quoted from those records or is arithmetic on them,
labelled as such; nothing was re-measured here. CI is the only
judge. Weights carry verbatim **K 6.4 / P 5.5 / N 88.1**; tier
accounting moves no weight. Priceable only — no run authorised,
Gate A UNAPPROVED, Gate B NO-GO, Run A NOT STARTED, solver
UNBUILT.

Companion script `tools/ci/check_448_tiers.py` (pure stdlib,
counts only) parses the published README/seat figures named
below and asserts this table; **not run locally**, so every
figure here is CI-pending/unverified until the coordinator wires
it in and CI is green on the exact commit. Expected output lines
pre-registered in §5.

## 0. Quoting rules (inherited, unchanged)

1. **F_unique prices; gross prices nothing** (agent-220 §1 via
   361/370). Gross is never summed as unique; lanes are never
   summed across (437 rule 3).
2. **UNSET ≠ 0.** A cell with no published measured count is
   UNSET by name, never interpolated, never zero-filled (361 §2,
   370 §1). Measured 0 (R2) is a result; UNSET closes nothing.
3. **Truncated > 0 or unstated = lower bound / no closure**
   (437 rules 2, §4). "Truncated=0 everywhere" is quotable only
   lane-qualified: batch-37 census seats 361–368, CI
   48933814407 GREEN. It does not cover seat-211's capped
   expansion, batches 24/26 oracle lanes (truncated not stated),
   R6 (not censused by the 361 script), or hash-lane per-cell
   counts (unpublished).
4. **Deferred ≠ closed ≠ unranked ≠ empty** (369 via 370 §2.1,
   437 §6). Admitted + deferred = F_unique wherever a cut
   exists; rows with no cut state deferred = 0 explicitly.
5. **Controls never searched**; control counts are D4 baselines
   only.

## 1. Tier table re-asserted, cell by cell

Gross = distinct F_clean before cross-row dedupe (370 §2.1
definition). Where the six source files publish no gross figure
for a cell, gross is **UNSET** — the batch-37 census measured
F_unique and truncated=0, but per-(family, length) gross,
removal-class splits (cross-row dedupe / subsumption), and
distinct-generated/censused columns were not transcribed into
the batch-37 README or seats 361/370, and 437/438 do not
republish them. This seat does not reconstruct them.

| Tier / L | Gross F_clean | F_unique (real) | Controls F | Truncated | Admitted | Deferred | Status |
|---|---|---|---|---|---:|---:|---|
| R0 L36 frozen Run A | 330 derived* | **169** (tier12 66, distinct 1586) | 202/254/267/228 | **0 measured** | 169, 0 searched | 0 | unrun |
| R1 L40 | UNSET | **336** (total 2^18.0) | UNSET | **0 measured** | 336 | 0 | unrun, priceable |
| R1 L39 | UNSET | **338** (2^21.3) | UNSET | **0 measured** | 338 | 0 | unrun, priceable |
| R1 L38 | UNSET | **346** (2^24.5) | UNSET | **0 measured** | 346 | 0 | unrun, priceable |
| R1 L37 | UNSET | **348** (2^27.7) | UNSET | **0 measured** | 348 | 0 | unrun, priceable |
| R1b L36 novel | union 471† | **311** novel (2^30.9) | UNSET | **0 measured** | 311 | 0 | unrun, priceable |
| R2 L41 | 0 by supply | **0** | UNSET | **0 measured** | 0 | 0 | closed-null (supply) |
| R2 L42 | 0 by supply | **0** | UNSET | **0 measured** | 0 | 0 | closed-null (supply) |
| R2 L43 | 0 by supply | **0** | UNSET | **0 measured** | 0 | 0 | closed-null (supply) |
| R2 L44 | 0 by supply | **0** | UNSET | **0 measured** | 0 | 0 | closed-null (supply) |
| R3 L35 | UNSET | **479** | 388/393/477/476 | **0 measured** | 14 frozen / 218 tiled | **465 / 261** | deferred |
| R4 L34 | UNSET | **490** | UNSET | **0 measured** | 143 qualifiers‡ | **347** derived§ | deferred |
| R5 L33–29 | UNSET per length | **499..558** by length | UNSET | **0 measured**¶ | 0 | = F_unique per length | deferred |
| R6 L24–28 | UNSET | UNSET (recorded in census rows, not quoted in sources) | UNSET | **UNSET** — not censused by 361 script | 0 | = F_unique (UNSET) | deferred/excluded |

\* R0 gross 330 is arithmetic only: F_unique 169 + published
dedupe duplicate excess 161 (361 §1; 437 §6 notes the denominator
is not in the README and no rate is derivable). Quote as derived,
never as a measured gross cell.
† R1b union 471 is the deduplicated L36 union before R0-overlap
removal (471 − 160 = 311); it is not a gross sum of family cells.
Overlap removals shrink R1b, never R0.
‡ R4 qualifiers 143 via the D4-flagged post_text_token family
only; multiplicity≥2 route 0; R4_VERDICT=
QUALIFIERS_LOWER_BOUND — the lower-bound caveat travels with any
quotation (batch-37 README, 437 §6).
§ R4 deferred 347 = 490 − 143, arithmetic on published counts;
437 §6 states the non-qualifying remainder stays deferred.
¶ R5 truncated=0 rests on the batch-37 README's blanket
"seats 361–368 census all pass, truncated=0 everywhere" plus
437 §6 "Batch-37 tiers … truncated=0"; per-length R5 truncated
values are not individually published in the sources. Quoted as
measured-blanket, not per-cell.

Arithmetic checks (published counts only): 471−160=311;
14+465=479; 218+261=479; 490−143=347; 169+161=330. R1 F_unique
sum 336+338+346+348=1,368 is a within-tier unique-side sum for
reconciliation only — it is not a candidate total and prices
nothing by itself (per-(L,p) grouping prices; 370 §2.2).

Run A unchanged assertion (370 §3, re-asserted): **Run A NOT
STARTED, solver UNBUILT, NO-GO, L=36, F=169, tier12=66,
distinct=1586, truncated=0, p=2..9 ungated, controls never
searched, candidates 0, hits 0.** Batch-37 finalisation
(TIER-TABLE-FINALISED, CI 48933814407 GREEN) made Run B/C
priceable only; batches 40–43 publish no tier change (437 §6);
batch 44 carries tiers unchanged (MAINTENANCE-CARRIED).

## 2. UNSET cells, named (complete list for this table)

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
- Gate-passer counts per placement: not in the source files
  (361 table left them UNSET pre-CI; batch-37 README does not
  transcribe them). Tail gate p=10 admissible-unrun, p=11
  declared-decision only, p≥12 dead at family scale (437 §5).
- Hash lanes: H1 already run sunk inside batch-23's 35,239,
  hits 0, per-cell counts unpublished — conditional, no
  estimates; H2 gaps unrun (437 §5).
- R6 F_unique and truncated: UNSET (excluded outright, seat 217
  via 361; memory-bound infeasible at any F≥1, 437 §6).
- Seat-211 expansion row counts: lower bounds (20,000 cap),
  superseded in part by batch-37 tiers; closure scope void
  wherever still quoted (361 §1, 437 §4).

No UNSET cell above is zero, closed, or searched. Filling any
of them requires the CI census rows (361 script output) or a
new CI census — not arithmetic on this table.

## 3. Deferred ledger (re-asserted)

| Row | F_unique | Admitted | Deferred | Reason |
|---|---:|---:|---:|---|
| R3 L35 frozen ≤32 | 479 | 14 | **465** | band cut |
| R3 L35 tiled ≤35 | 479 | 218 | **261** | band cut |
| R4 L34 | 490 | 143 qualifiers (lower bound) | **347** | non-admission |
| R5 L33–29 | 499..558/length | 0 | = F_unique | exclusion; single-fragment exception only (multiplicity ≥3, own decision) |
| R6 L24–28 | UNSET | 0 | = F_unique (UNSET) | exclusion |
| R0/R1/R1b | 169 / 336–348 / 311 | all | 0 | no cut; unrun, not deferred |
| R2 L41–44 | 0 | 0 | 0 | empty-by-supply measured zero |

Any future R3 subset null must state its deferred count in its
first sentence (437 §6). Deferred rows are not closed by any
batch verdict to date.

## 4. Discrepancy states inherited verbatim (437/438, batch-44 README)

Programme counts state: **660,133 gross oracle-lane checks
performed, seats 1–440, hits 0** (275,629 + 207,557 + 176,947 +
0 for batches 30–44; split 337,826 known-split real incl.
batch-16 approximation and seat-074 caveat / 90,930 known-split
control / 231,377 unsplit). **No unique-candidate total exists**
(D7). Batches 38–44 each added zero oracle candidates; tier
F_unique counts above are census-lane fragment-distinct counts,
never added to the oracle gross.

- **D1 — corrected.** Batch-29 headline corrected to 38,930
  (seat sum) by seat 436; 808 point checks separate lane,
  synthetic 31,164; cumulative 660,133 unchanged (batch-44
  README; CI 48935520090 GREEN, D1 state=corrected). 438's
  carried-open state is superseded.
- **D2 carried:** seat 074 checked 486 > generated 460, controls
  disputed inside Round-1 "real"; immaterial to hits, material
  to quoting 275,629 / 337,826 as pure real.
- **D3 carried:** batch-26 offers ≤328 vs checked 324, ≤4 gap
  unexplained; truncated not stated for batch-26 oracle lane.
- **D4 carried:** batch-16 split approximate; known-split
  totals inherit it.
- **D5 carried:** lane-definition shifts across rounds (plus
  batches 38–43 zero-oracle-with-relation-lane presentation);
  660,133 is a workload sum under shifting definitions.
- **D6 carried:** truncation refrain lane-false — seat-211 cap,
  batches 24/26 truncated not stated; batch-37 truncated=0 is
  census-lane seats 361–368 only.
- **D7 carried, frozen:** cross-seat overlap unquantified; the
  permanent unique-total blocker, retirable only by a
  counts-only hash-set union across seats in CI, never done.
- **D8 carried:** relation-lane evidence tiers differ (371/416
  CI-asserted; 414/415 design counts); 311,444 gross control
  relations is pair×cell workload, never unique relations
  (8,196 cells/pair) and never candidates.
- **D10 carried:** cumulative phrase missing in batch 08/09/10
  READMEs; seat census unaffected (430 exact at 438; 440
  cumulative at batch-44 close). D9 (root README stale) was
  fixed in the batch-44 verdict commit and is not carried.

## 5. Script and pre-registered expected output

`tools/ci/check_448_tiers.py` written (pure stdlib, counts
only): parses `experiments/batch-37/README.md`,
`experiments/batch-44/README.md`, `experiments/batch-44/
agent-437.md`, `experiments/batch-44/agent-438.md` for the
published figures above and asserts the arithmetic identities
and discrepancy states. Not run locally. On CI green it must
print exactly:

```
check_448_tiers: R0 F_unique=169 tier12=66 distinct=1586 truncated=0 controls=202/254/267/228
check_448_tiers: R1 F_unique L40=336 L39=338 L38=346 L37=348 truncated=0 gross=UNSET
check_448_tiers: R1b union=471 overlap=160 novel=311 truncated=0
check_448_tiers: R2 L41-44 F_unique=0 empty-by-supply truncated=0
check_448_tiers: R3 F_unique=479 frozen_admitted=14 deferred=465 tiled_admitted=218 deferred=261 truncated=0
check_448_tiers: R4 F_unique=490 qualifiers=143 deferred=347 truncated=0 lower_bound=1
check_448_tiers: R5 F_unique_range=499..558 deferred=all truncated=blanket0 gross=UNSET
check_448_tiers: R6 F_unique=UNSET truncated=UNSET
check_448_tiers: gross_oracle=660133 unique_total=none D1=corrected D2-D8=carried D10=carried
check_448_tiers: PASS candidates=0 hits=0
```

Any line differing, or a missing published figure, must fail
the step (exit 1) rather than print PASS — a transcription drift
in a source README is a reconciliation item, not a silent edit
to this table.

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. This seat searched
nothing, ran nothing locally, contacted nobody, edited no
shared file, and committed nothing.

## Next step

Coordinator: wire `tools/ci/check_448_tiers.py` as a temporary
batch-45 CI step; on green, the table above stands as the
quotable tier state (F_unique measured, truncated=0
lane-qualified, gross/controls/gate cells UNSET as named,
deferred counts as ledgered, D1 corrected, D2–D8/D10 carried,
no unique total). Filling UNSET gross/control/gate cells, if
ever wanted, is a census-transcription task from CI artefacts,
not arithmetic. No run is authorised by this re-assertion.
