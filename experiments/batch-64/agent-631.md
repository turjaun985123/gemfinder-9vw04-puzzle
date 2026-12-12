# Agent 631 — Controls A/B/C state re-asserted (Batch 64, ROSTER7)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Cumulative 530 agents before Batch 64 (Batch 63 GATE-CLOSED-SKIP,
seats 621–630 uncounted). Weights K 6.4 / P 5.5 / N 88.1 verbatim;
no weight movement. Ledger only: reading/grep, no local
build/test/grind, no shared-file edit, no commit. This file is the
seat's only write. Counts only; no candidate or key material.

## Hypothesis

The Batch 52 controls state, re-asserted unchanged at Batch 59
(seat 587), still stands at Batch 64: controls A/B/C are unrun,
no gate is closed-with-controls, and the control-B route ruling
is still owed — unless a Batch 60/62 record or a later commit
shows an observed control run or a recorded ruling. Green CI
since then would not by itself falsify this (seat 434 §4 item 5,
via 511 §3 / 514 headline: a gate only ever seen green is
indistinguishable from a gate that cannot go red).

## Method

Read `agents/ROSTER7.md` Batch 64 section;
`experiments/batch-52/README.md` and seats 511, 514, 520
(512/513 heads and state lines for the B/C citations);
`experiments/batch-59/agent-587.md`;
`experiments/batch-62/README.md`. Grep over batches 53/54/59/60/62
for control-state and B-route terms; `git log` scan for any
post-Batch-52 control commit. No control was run by this seat;
static verification on record (511 §2, 512, 513) is not re-claimed
as an observed CI failure.

## Evidence

- **Batch 52 verdict on record:** CONTROLS-OPEN-CARRIED, CI
  48936555994 GREEN, cumulative 480
  (`experiments/batch-52/README.md`). Per control: 511 control A
  STILL-OPEN, exact A1/A2 scratch-branch protocol written, not
  executed (511 §1, §3); 512 control B STILL-OPEN, B1/B2 separate
  scratch runs, fake-marker public-repo risk flagged with
  private-mirror alternative for coordinator ruling, not executed
  (512 §1; README 512 line); 513 control C STILL-OPEN, one-token
  relation-branch break protocol, not executed (513 head; README
  513 line).
- **Gate verdict:** GATES-LANDED / CONTROLS-OPEN (514 headline).
  Census, relation-behavioural and relation-static gates landed
  Batch 44, controls OPEN unrun; inventory item-CLOSED per seat
  439 with its controls likewise OPEN; no gate closed-with-controls
  (514 gate-by-gate table). Closure bar fixed there: each control
  observed in CI with run ID + step name recorded in-repo,
  throwaway reverted, baseline green on the identical base tree,
  benign near-miss staying green (514 closure criteria).
- **Seat-complete ≠ item-closed:** the 520 template's distinction
  is why Batch 52 could close as a synthesis with every control
  item open-carried; a landed protocol seat closes no control
  item (520 §2). Nothing since converts a protocol into a run.
- **Batch 59 re-assertion:** seat 587 §1 re-affirms 514 verbatim —
  A/B/C all unrun, 5 scratch runs owed (A1, A2, B1, B2, C), gates
  stay OPEN, no gate closed-with-controls; §5 verdict
  CONTROLS-OPEN-CARRIED unchanged since Batch 52. B1/B2 owner is
  "Coordinator, after ruling public-branch vs private-mirror
  route" (587 §1 table); §4 item 1 puts that ruling first, before
  the five runs.
- **No intervening closure:** Batch 60 records re-carry the same
  state (e.g. `experiments/batch-60/agent-592.md` controls row:
  0 run, CONTROLS-OPEN-CARRIED, B-route ruling owed;
  `agent-597.md` / `agent-598.md` same). Batch 62
  (`experiments/batch-62/README.md`, cumulative 530, CI
  48937579302 GREEN) is the T1/T2/T3 pack; it contains no control
  run, no B-route ruling, and routes next to this batch's
  gate-controls ledger. `git log` from Batch 52 (`02a3747`) to
  HEAD (`247c6d2`, Batch 62 verdict) shows no control-run or
  ruling commit; only `main` exists locally/remotely, i.e. no
  scratch branch is present to inspect — the in-repo records
  above, not branch absence, are the authority for "unrun".

## State per control

| Control | State | Owed |
|---|---|---|
| A1 bare compare / A2 deprecated helper (511) | STILL-OPEN, unrun | 2 isolated scratch runs, observed red at static relation step, run ID + step recorded, branches deleted |
| B1 bare marker / B2 nonzero-count declaration (512) | STILL-OPEN, unrun | **B-route ruling first (still owed, named below)**, then 2 separate scratch runs, observed red at census step |
| C relation-branch break (513) | STILL-OPEN, unrun | 1 scratch-branch run, observed red at behavioural relation step, never on main |

**B-route ruling still owed, named:** coordinator must rule
public scratch branch with shortest lifetime (coordinator
watching) vs private fork/mirror carrying the identical workflow
for B1/B2, and — if the private route is chosen — whether
private-mirror evidence is accepted as closure or a public run is
still required, with that ruling recorded explicitly in-repo
(512 §3 area; 587 §1 table, §4 item 1). No such ruling is on
record through Batch 62. Until it lands, B cannot be run as
specified, and A/C runs alone would not close the census gate.

Naming caution carried from 587 §1: controls A/B/C here are the
Batch 52 negative controls, not seat 514's generic
plant/baseline/specificity template and not any T-row control in
the Batch 62 pack. An unexpectedly green control run, if one
occurs, is a gate defect to record with the item staying OPEN —
not a pass, and not grounds to plant a stronger variant.

## Verdict

**CONTROLS-OPEN-CARRIED** — re-asserted unchanged from Batch
52/587. Not closed-with-controls: 0 of 5 scratch runs observed,
0 gates closed-with-controls, B-route ruling owed. Candidates
checked 0, hits 0, NOT SOLVED, weights K 6.4 / P 5.5 / N 88.1
verbatim, LR = 1 (instrument-trust bookkeeping, not evidence
about the puzzle).

## Next step

Seats 632–634 disposition controls A, B, C individually
(observed failing in CI under the ruled route, or still-open
named with blocker — for B, the ruling above). Coordinator:
record the B-route ruling, then execute A1, A2, B1, B2, C as five
isolated scratch runs with paired green baseline and near-miss
specificity per 514, recording run IDs and failing step names
in-repo and deleting every scratch branch. Gates stay OPEN
until all five are observed red; Batch 64 synthesis (seat 640)
may not claim closed-with-controls on any lesser record.
