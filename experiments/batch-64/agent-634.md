# Agent 634 — Negative control C: observed failing in CI, or still-open named (Batch 64, ROSTER7)

**Candidates checked: 0. Hits: 0. Relation hits: 0. NOT SOLVED.**
Ledger/audit only: static read/grep in-tree, no local build/test
(CI-only law), no workflow edit, no shared-file edit, no commit.
This file is the seat's only write. Counts/hits only; no key
material. HEAD re-asserted `247c6d2` (Batch 62 verdict; Batch 61
and 63 GATE-CLOSED-SKIP, seats uncounted). Weights
K 6.4 / P 5.5 / N 88.1 verbatim; LR = 1 — this is a proof-state
fact about a CI gate, never a null, never a lead.

## Hypothesis

Control C (seat 434 §4 item 4, protocol seat 513 §3) is either
(a) observed failing in CI since Batch 52/59, with a recorded run
ID + failing step, closing the relation-gate item; or (b) still
open, in which case the blocker is named exactly. Green CI on
`main` is not evidence for (a): the gates have only ever been
seen green, and green is not proof a gate can go red (seats
434 §4, 514, 587 §1).

## Method

In-tree determination only: ROSTER7 Batch 64 item 634;
batch-52 README + seat 513 (protocol) + seat 514 (closure bar,
via 587); batch-59 agent-587 (last carry audit); exact-phrase
grep for control-C records across batches 53-64 and ROSTER7;
commit-history scan for control/scratch runs; branch census;
static re-read of `.github/workflows/verify.yml` and the pinned
assertions in `tools/ci/harness.py` / `tools/ci/check_376_oracle.py`.
No CI run was triggered by this seat and none is claimed.

## Evidence

1. **Origin and protocol unchanged.** Seat 513: control C =
   one-token break of the relation arm (`tools/ci/harness.py`
   `classify_point`, line 189, `else "relation"` → `else None`)
   on a scratch branch only, never `main`; expected observation
   is the "Relation gate (behavioural, synthetic classify pins)"
   step red, first at `AssertionError: classify relation` via
   `harness.self_test()`. Batch-52 README: "513 Control C
   STILL-OPEN … not executed." Seat 587 (Batch 59) re-affirmed:
   controls A/B/C all unrun, 5 scratch runs owed,
   CONTROLS-OPEN-CARRIED.
2. **No observation recorded since.** Exact-phrase grep over
   batches 53-64 finds no control-C run, no scratch-branch
   record, no red behavioural step, and no CI run ID for it.
   Every later mention carries it open: batch-54 seat 536
   (negative controls still OPEN), batch-59 README + 587
   (CONTROLS-OPEN-CARRIED unchanged, A/B/C unrun), batch-60
   seats 591/592/597/598/599 (A/B/C unrun, 5 scratch runs owed).
   Batch-62 "negative control" mentions are the unrelated T-row
   pre-registration controls (seats 612/614/615), not gate
   control C. Commit history contains no control/scratch run
   commit; the only control commits are the Batch 52
   open-carried records themselves.
3. **Tree state consistent with never-run.** Branch census:
   `main` and `origin/main` only — no scratch branch exists.
   `harness.py` line 189 on `main` still reads
   `else "relation"` (break never landed, correctly). The
   behavioural step is present in `verify.yml`
   (`python tools/ci/check_376_oracle.py`, triggered on
   `[push, pull_request]`), and both assertion copies are
   intact: `harness.self_test()` lines 225-231
   (hit / "classify relation" / none) and
   `check_376_oracle.py` lines 252-258
   ("classify hit" / "classify rel" / "classify none").
   Static prediction from seat 513 §2 therefore still holds —
   but prediction is not observation.
4. **Closure bar not met on any leg** (seat 514 via 587):
   observed red in CI with run ID + failing step recorded
   in-repo — absent; throwaway reverted/deleted — nothing to
   revert; baseline green on the identical base tree paired to
   a control run — no control run to pair; benign near-miss
   staying green (specificity) — not run. An incidental red CI
   for another reason would not count either: the record must
   attribute the red to the planted relation-branch break.

## Verdict

**Control C: STILL-OPEN — not observed failing in CI.**
Unchanged since Batch 52, re-carried at Batch 59 (587) and
Batch 60, still open at Batch 64. The relation gate is landed
but unproven; CONTROLS-OPEN-CARRIED stands for this item.
Candidates checked: **0**. Hits: **0**. NOT SOLVED.

**Blocker, named:** execution, not design and not a ruling.
Unlike control B, control C needs no route ruling (no
fake-marker public-repo risk; the break is a one-token harness
change on a scratch branch). What is missing is the coordinator
run itself: a seat cannot push a scratch branch or trigger CI,
and the CI-only law bars simulating the red locally. Until a
coordinator with push rights executes the protocol and records
the observation, the item stays open by construction.

## Next step (exact, coordinator-executed; no workflow edit needed)

`verify.yml` already triggers on push and already contains the
behavioural step, so no workflow change is proposed. The exact
step owed, per seat 513 §3 + seat 514 closure bar:

1. Record the green baseline run ID on current `main`
   (`247c6d2` or its successor at execution time).
2. Push a scratch branch (e.g. `neg-control-c-relation`, never
   merged) whose only change is `tools/ci/harness.py` line 189:
   `else "relation"` → `else None`; commit message marks it a
   negative control, scratch only, do not merge.
3. Observe CI: "Relation gate (behavioural, synthetic classify
   pins)" step red, first failure
   `AssertionError: classify relation`. If it instead goes
   green, that is a gate defect — record it, item stays OPEN,
   do not plant a stronger break to force red. A cancelled or
   infra-failed run before that step is not an observation.
4. Record branch name, scratch SHA, CI run ID, failing step
   name and assertion message in the batch README; pair with
   the step-1 baseline and a benign near-miss staying green.
5. Delete the scratch branch locally and on the remote
   immediately after recording; verify `main` untouched
   (break not an ancestor, line 189 still `else "relation"`).

Only that recorded observation closes control C; controls A/B
remain whatever seats 632/633 record. This seat closes nothing,
moves no weight, and authorises no run.
