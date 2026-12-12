# Seat 440 — Batch 44 synthesis: maintenance ledger template (pre-registered)

**Candidates checked 0, hits 0, NOT SOLVED. Counts only. No commit by this seat.**

- Sources read: `experiments/batch-43/README.md`; `agents/ROSTER5.md` Batch 44–45
  (plus roster header for gate/weight rules). Sibling Batch-44 files
  (seats 431–439) were **not** read, by pre-registration.
- This file is therefore a **fail-closed template**, not a verdict on
  seats 431–439. Every per-item state below is `UNFILLED` until the
  integrator fills it from the sibling reports. Default overall state
  until then: **MAINTENANCE-INCOMPLETE**.
- Batch 44 class (ROSTER5): LEDGER, no flip path. Batch 45 class:
  LEDGER, priceable only, no run authorised.
- Inherited state (Batch-43 README): 10/10 seats ran, cumulative 430
  agents, candidates 0, hits 0, NOT SOLVED, CI 48935256475 GREEN;
  verdict SURFACE-INCONCLUSIVE (SURFACE-NULL forbidden per seat 430
  precedence); prize UNMOVED 2026-12-12 05:10 UTC (2,020,760 sats,
  2 UTXOs, 4 txs, mempool 0); unrun legs named there remain unrun
  unless a later seat ran them — Batch 44 maintenance does not close
  them by implication.

## 1. Weights — no movement

Weights **K 6.4 / P 5.5 / N 88.1 verbatim, unmoved by Batch 44.**

- ROSTER5: no batch moves weights without a named trigger; Batch 44
  is LEDGER with no flip path and names no trigger.
- A provenance recovery, gate fix, count correction, ledger refresh,
  or artefact inventory is maintenance, not evidence for/against
  K/P/N: LR = 1 for weight purposes, however it resolves.
- If any sibling seat claims a hit, a parameter-bearing statement, or
  a bar-passing separation, that is not booked here as a weight edit:
  ROSTER5 pre-emption applies (one bounded pre-registered batch sized
  to the mechanism first, then resume), and the integrator must flag
  it above this template rather than filling it in as maintenance.

## 2. Closed vs open — two distinct questions per item

For every seat 431–439 the integrator records **both**:

1. **Seat-complete?** Did the seat run and produce its rostered
   deliverable (recovery *or* still-missing record, fix *or* waiver,
   correction *or* carried discrepancy, etc.)? Counts only agents
   that actually ran.
2. **Item-closed?** Is the underlying maintenance item itself closed,
   or does it remain open/carried? Several roster lines are
   deliberately satisfiable by an honest open record: that completes
   the seat while leaving the item **OPEN**. Conflating the two is
   the failure this ledger exists to prevent.

An item with no sibling report, an unrun leg presented as a null, or
evidence the integrator cannot point to is **OPEN / UNFILLED**, never
closed by absence.

## 3. Maintenance ledger — seats 431–439 (integrator fills)

| Seat | Item (ROSTER5) | CLOSED iff | OPEN / CARRIED iff | Integrator fill |
|---|---|---|---|---|
| 431 | Mirror PNG source recovery (seat-377 open item) | Source recovered with provenance recorded (origin, retrieval date, dedupe vs repo) | Still-missing record filed: searched sources/windows named, item carried open | Seat-complete: [ ] · Item: [CLOSED/OPEN] · Evidence: [ ] |
| 432 | Promise-copy source recovery (seat-377) | Source copy recovered with provenance recorded | Still-missing record filed as above, item carried open | Seat-complete: [ ] · Item: [CLOSED/OPEN] · Evidence: [ ] |
| 433 | HINTS row12 (2025-01-13) source recovery (seat-377) | Row-12 source recovered and tied to the HINTS entry | Still-missing record filed; HINTS row12 remains unsourced, carried open | Seat-complete: [ ] · Item: [CLOSED/OPEN] · Evidence: [ ] |
| 434 | Census-gate fix (seat-375) | Grep decoration replaced by a gate demonstrated able to fail (failing case shown, counts only) | Waived with stated reason, or gate still cannot fail: item carried open with reason | Seat-complete: [ ] · Item: [CLOSED/OPEN] · Evidence: [ ] |
| 435 | Exit-code 209-vs-210 ruling (seat-376) | Ruling implemented and the implemented code is the one observed | Owner-ruling-owed record filed: item open pending owner line, neither code asserted as ruled | Seat-complete: [ ] · Item: [CLOSED/OPEN] · Evidence: [ ] |
| 436 | Batch-29 count correction, 1,000 gap (seat-374 D-list) | Correction applied and the corrected count is the one carried forward everywhere it is cited | Discrepancy carried explicitly: both counts named, gap = 1,000, no silent choice between them | Seat-complete: [ ] · Item: [CLOSED/OPEN] · Evidence: [ ] |
| 437 | Negative ledger v5 | Per-lane closed/deferred/unrun/conditional states recorded, gross workload only, **never summed** into a single total | Any lane missing, states merged, or a summed total presented: ledger incomplete, item open | Seat-complete: [ ] · Item: [CLOSED/OPEN] · Evidence: [ ] |
| 438 | Counts reconciliation, seats 1–430 | Gross vs unique reconciled, dedupe artefacts accounted, every discrepancy named with its size | Any discrepancy unnamed or gross presented as unique (or vice versa): item open, discrepancy carried into §5 | Seat-complete: [ ] · Item: [CLOSED/OPEN] · Evidence: [ ] |
| 439 | Artefact inventory re-run (seat-378 repeat) | Inventory run over the repo and result recorded: no key material, fragments, or scalars found (counts only) | Inventory not run, scope unstated, or anything found: item open; **anything found = stop-and-report, §5 gate** | Seat-complete: [ ] · Item: [CLOSED/OPEN] · Evidence: [ ] |

Seat 440 (this file): seat-complete on filing; it closes no item
above and checks 0 candidates.

### Overall Batch-44 verdict (integrator selects exactly one)

- **MAINTENANCE-CLOSED** — all 9 items CLOSED in the table above.
  (Not attainable by still-missing/waiver/ruling-owed/carried records;
  those are seat-complete, item-open.)
- **MAINTENANCE-CARRIED** — all seats 431–440 that ran are
  seat-complete, ≥1 item OPEN and named in the table, none dropped.
  This is a successful ledger outcome, not a failure.
- **MAINTENANCE-INCOMPLETE** — any seat missing/unrun without record,
  any table cell UNFILLED, or any open item unnamed. **This is the
  state of this template as filed.**

Integrator also records, counts only: seats actually ran [ /10],
cumulative agents [430 + ran], candidates checked [ ], hits [ ],
CI run id + verdict [ ] (verified at job/step level, not watcher
signal). Expected candidates/hits for a pure ledger batch: 0 / 0;
any other number must be explained above the template, not inside it.

## 4. What Batch 44 does not do

- Does not re-run or close Batch-43 unrun legs (e.g. REPLIES-NOT-RUN,
  video-metadata HTTP 429 leg) and does not upgrade
  SURFACE-INCONCLUSIVE; that verdict stands until a surface seat
  re-runs those legs.
- Does not authorise author contact (Gate A), solver build (Gate B1),
  or any MITM run (Gate B2); those remain owner-approval decisions.
- Does not revive dead lanes and does not move K/P/N (§1).

## 5. Batch 45 readiness (seats 441–450)

Batch 45 is LEDGER / priceable only: readiness means its pricing
inputs are honestly stated, not that any run is authorised. It may
launch when **all** of the following hold; otherwise the failing
condition is recorded and Batch 45 pricing carries it explicitly:

1. **Artefact gate (439):** inventory result is clean, or — if
   anything was found — stop-and-report has happened and the owner
   has ruled. Batch 45 does not launch over an unresolved 439 find.
2. **Count inputs (436–438):** any carried discrepancy (incl. the
   Batch-29 1,000 gap if uncorrected) and any gross-vs-unique
   discrepancy from 438 is quoted in the affected Batch-45 seat
   rather than silently using one side of it. In particular seat 448
   (tier-table gross-vs-unique, truncated=0 or cells named UNSET)
   inherits 437/438 states verbatim.
3. **Gate trust (434–435):** if the census gate is waived/still
   decorative or the 209-vs-210 ruling is still owed, Batch-45 seats
   relying on CI artefacts (notably 444, H1 per-cell counts from CI
   log) state that limitation; unpublished counts are carried
   unpublished, never estimated.
4. **Provenance items (431–433)** do not block Batch 45: still-missing
   records carry forward as open provenance, and no Batch-45 seat may
   cite the mirror PNG, promise copy, or HINTS row12 as sourced
   unless 431–433 closed it.
5. **Scope discipline restated at launch:** 441 R3 deferred
   (465 frozen-deferred / 261 tiled-deferred, deferred ≠ closed);
   442 R4 qualifiers (143 D4-flagged lower bound, multiplicity
   route 0); 443 R1/R1b pricing on measured F_unique (R1 L37–40,
   R1b novel L36=311), Run A counts unchanged; 444 H1 counts recovery
   or carried unpublished; 445 H2 design+pricing only, execution
   decision-gated; 446 tail gate p=10 admissible / p=11
   declared-decision, p≥12 dead not re-spent; 447 Run C decision
   pricing; 448 tier-table re-assertion; 449 reopening-trigger audit;
   450 synthesis authorising no run. Numbers above are ROSTER5
   carry-ins to be refreshed or carried, not results of this seat.
6. **Weights at Batch-45 launch:** K 6.4 / P 5.5 / N 88.1, unless a
   named trigger outside Batch 44 has moved them on the record.

Readiness verdict (integrator fills): [READY / READY-WITH-CARRIED-ITEMS
named above / NOT-READY with blocking condition named]. As filed,
pre-sibling-read, readiness is **UNASSESSED** — conditions 1–3 depend
on seats 434–439 outcomes this seat has not seen.

## 6. Attestation

Counts only throughout; no key material, fragments, or scalars in
this file. Candidates checked by seat 440: **0**. Hits: **0**.
NOT SOLVED. No sibling Batch-44 file was read. No commit made.
