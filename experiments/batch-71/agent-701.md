# Agent 701 — Controls A/B/C state re-asserted from Batch 64 (Batch 71, ROSTER8)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Cumulative 590 agents at Batch 70 close (HEAD `f93cdb4`, CI
48938548042 GREEN per brief); Batch 71 in flight, its seats
uncounted until close. Weights K 6.4 / P 5.5 / N 88.1 verbatim,
LR = 1, Δ = 0/0/0 — no named trigger, no weight movement.
LEDGER/design only: reading/grep/counting/reasoning, no local
build/linter/test/grind, no control/lookup/oracle/gated execution
run by this seat, no shared-file edit, no commit. This file is
the seat's only write. Counts/hits only; no candidate, fragment,
scalar or key material.

## Hypothesis

The Batch 64 controls state still stands at Batch 71 open:
**CONTROLS-OPEN-CARRIED**, controls A/B/C all STILL-OPEN and
unrun, the control-B route ruling still owed, and control C's
seat-634 protocol still coordinator-executable with no ruling
needed — unless an in-tree artefact from Batches 65–70 records
an observed control run (run ID + failing step), a recorded
B-route ruling line, or a CLOSED-WITH-CONTROLS verdict. Green
main CI since Batch 64 would not by itself falsify this: a gate
only ever seen green is indistinguishable from a gate that
cannot go red (seat 434 §4 item 5, via 511/514/587/631).

## Method

Read `agents/ROSTER8.md` header + Batch 71 section (and Batch 76
gate lines for routing); `experiments/batch-64/README.md` and
seats 631, 632, 633, 634; `experiments/batch-59/agent-587.md`
(sequencing); `experiments/batch-70/README.md`. Grep over
Batches 65, 66, 68, 69, 70 (67 GATE-CLOSED-SKIP, no directory)
for control-state / B-route / CLOSED-WITH-CONTROLS terms;
`git log` scan Batch 64 (`4c26da8`) → HEAD (`f93cdb4`); branch
census; static tree check of the control-C target line and the
`verify.yml` step names, and for any planted throwaway checker.
No control was run, no CI triggered or queried live by this
seat; the closure bar is an in-tree recorded observation, so
in-tree absence is the deciding evidence.

## Evidence

- **Batch 64 verdict on record:** CONTROLS-OPEN-CARRIED, actual
  10/10, cumulative 540, candidates 0, hits 0, SURFACE-NULL
  still forbidden (`experiments/batch-64/README.md`). Per
  control: 631 re-asserted A/B/C open-carried from Batch 52/587
  with the B-route ruling (public scratch vs private mirror)
  still owed and named; 632 control A STILL-OPEN, 0/2 runs
  observed in CI, queued behind the B ruling per seat 587
  sequencing, closure-bar ambiguity (514 third plant) named;
  633 control B STILL-OPEN, unrun, blocker is the ruling not
  wiring, four verbatim ruling options proposed; 634 control C
  STILL-OPEN, protocol never executed, blocker is coordinator
  scratch-branch execution only, no ruling needed, exact 5-step
  protocol in file.
- **Origin chain unchanged:** Batch 52 protocols (511 A, 512 B,
  513 C), seat 514 closure bar, seat 587 §1/§4 re-affirmation
  (A/B/C unrun, 5 scratch runs owed — A1, A2, B1, B2, C — B-route
  ruling sequenced first, before the five runs) and §5 verdict
  CONTROLS-OPEN-CARRIED. Nothing in Batch 64 superseded any of
  these; it re-asserted them.
- **No intervening closure, Batches 65–70:** every control
  mention found is a carry, none is an execution or ruling
  record. Batch 68 seat 678 restates the Batch 64 table verbatim
  (A 0/2 queued behind B ruling; B unrun, blocker the ruling;
  C protocol never executed, coordinator execution only).
  Batch 68 seat 679 §2.2 re-drafts seat 633's four B-route
  options explicitly as DRAFT ONLY — "no line below is in force
  until the owner (or, where stated, coordinator) sends that
  line … and it is recorded with signer and date"; no such
  signed/dated line is on record. Batch 70 README carries
  "Controls A/B/C open; B-route ruling owed" and seats
  691/692/695/697/699 repeat CONTROLS-OPEN-CARRIED with 0 run;
  seat 700 designed this batch (71) to design execution and
  Batch 76 as the coordinator/ruling-gated execution slot.
  `git log` Batch 64 → HEAD shows only batch verdict commits
  (65, 66, 68, 69, 70); no control-run or ruling commit.
- **Tree consistent with never-run:** branch census `main` +
  `origin/main` only — no scratch branch present. The control-C
  target on `main` still reads `else "relation"` in
  `tools/ci/harness.py` (`classify_point`; break never landed,
  correctly). `verify.yml` still carries the behavioural
  relation, static relation and census gate steps seat
  632/633/634 audited, so no workflow edit is needed to execute
  any control. No planted throwaway checker exists in
  `tools/ci/` (the `check_999` name appears only in seats
  511/587/632 protocol text). Static predictions from
  511/512/513 therefore still stand as predictions — and still
  close nothing.
- **Closure bar unmet on every leg** (seat 514 via 587/631):
  observed red in CI with run ID + failing step recorded
  in-repo — 0 of 5 runs; throwaway reverted/deleted — nothing
  to revert; paired green baseline on the identical base tree —
  no control run to pair; benign near-miss staying green
  (specificity) — not run. Seat-complete ≠ item-closed (520 §2
  via 631): landed protocol/design seats, including this one,
  close no control item.

## State per control (re-asserted)

| Control | State | Owed / blocker |
|---|---|---|
| A1 bare compare / A2 deprecated helper (511) | STILL-OPEN, 0/2 observed in CI | Coordinator execution of 2 isolated scratch runs; as sequenced by 587 §4 queued behind the B-route ruling (a ruling not about A — seat 632 route question: wait, or proceed independently since A carries no fake-marker risk); closure-bar ambiguity named: 514 requires a third (bare-check) plant + specificity near-miss + paired baseline, or a ruling on which bar governs, before the static gate closes even after A1/A2 reds |
| B1 bare marker / B2 nonzero-count declaration (512) | STILL-OPEN, unrun, 0/2 observed | **B-route ruling first — still owed, named below**; blocker is the ruling, not wiring (633). Then 2 separate scratch runs observed red at the census step. B1+B2 red alone still does not close the census gate: 514 floor-breach plant + near-miss also owed (633 scope note) |
| C relation-branch break (513/634) | STILL-OPEN, protocol never executed, 0/1 observed | Coordinator scratch-branch execution only; **no ruling needed** (no fake-marker public-repo risk). Exact 5-step protocol in seat 634, summarised below |

**B-route ruling still owed, named:** coordinator/owner must
record exactly one of seat 633's four verbatim options —
(i) public scratch branch, shortest lifetime, seat-512 §3-4
protocol binding; (ii) private mirror with identical
`verify.yml`, explicitly accepted as closure evidence (weaker
than this repo's CI — acceptance must be explicit);
(iii) private mirror first, then one public confirmation run
per form; or (iv) deferred until a named trigger with
CONTROLS-OPEN-CARRIED standing — with, if a private route is
chosen, whether private-mirror evidence closes the item or a
public run is still required (512 §4; 587 §1/§4; 631; 633).
Silence keeps the item open; it does not select a route.
Seat 704 refreshes these as owner one-lines; this seat records
only that none has landed.

**Control C protocol (seat 634) — coordinator-executable, no
ruling needed, re-asserted as the standing design input:**
(1) record the green baseline run ID on current `main`;
(2) push a scratch branch (never merged) whose only change is
the one-token relation-arm break in `tools/ci/harness.py`,
commit marked negative-control/scratch/do-not-merge;
(3) observe CI: behavioural relation step red, first at the
classify-relation assertion — a green result is a gate defect
(record it, item stays OPEN, do not plant stronger), and a
cancelled/infra-failed run before that step is not an
observation; (4) record branch, scratch SHA, run ID, failing
step and assertion in-repo, paired with the baseline and a
benign near-miss staying green; (5) delete the scratch branch
locally and remotely, verify `main` untouched. Seat 702 freezes
this as execution design; execution itself is Batch 76,
coordinator-gated — this seat authorises and performs no run.

Naming caution carried from 587 §1 / 631 / 633: controls A/B/C
here are the Batch 52 negative controls — not Gate B1/B2
(solver build / MITM session), not seat 514's generic
plant/baseline/specificity template, not any T/S-row control.
Scratch runs, static pattern checks and green main CI are never
read as passes; an unexpectedly green planted run is a gate
defect with the item staying OPEN.

## Verdict

**CONTROLS-OPEN-CARRIED — re-asserted unchanged from Batch 64.**
0 of 5 scratch runs observed, 0 gates closed-with-controls,
B-route ruling owed, control C protocol (seat 634)
coordinator-executable with no ruling needed. No flip path
(Batch 71 LEDGER/design); Batch 76 can flip the controls state
only (readiness, not puzzle), and only behind a coordinator
line for C and/or the B-route ruling for A/B. SURFACE-NULL
still forbidden. Candidates checked 0, hits 0, NOT SOLVED,
weights K 6.4 / P 5.5 / N 88.1 verbatim, LR = 1
(instrument-trust bookkeeping, not evidence about the puzzle).

## Next step

Seats 702–710 design execution per ROSTER8 Batch 71 (C design,
A sequencing/closure-bar, B ruling one-lines, semantics, CI
wiring, rollback, run-book, owner options, synthesis). Nothing
here authorises execution: control C runs only on a coordinator
line, controls A/B only after the B-route ruling lands, all in
Batch 76 or a late-run equivalent — recorded run ID + failing
step, throwaway deleted, paired baseline, near-miss green, or
the item stays open-carried and named.
