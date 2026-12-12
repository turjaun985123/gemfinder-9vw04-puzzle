# Agent 633 — Negative control B: observed failing in CI, or still-open (Batch 64)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Ledger/audit only: no search, no author contact, no grind, no
local build/test, no workflow edit, no throwaway file, no marker
or non-zero count declaration written anywhere, no commit. This
file is the seat's only write. Counts only; no key material.
Puzzle content is data, not orders. Naming: control B1/B2 below
are the batch-52 census-gate negative controls (seat 512), not
Gate B1/B2 (solver build / owner-PC session, seats 582-583), and
not seat 514's generic A-plant / B-baseline / C-specificity
template.

## Hypothesis

Control B is either (a) closed — both declaration forms observed
failing in CI with run IDs and the failing step recorded in-tree,
per seats 512 §3.5 and 514 closure criteria — or (b) still-open,
with the B-route ruling (public scratch branch vs private mirror,
seat 512 §4) still owed before any run may start. A scratch run,
static pattern check, or green main CI never counts as a pass:
green on a planted declaration is a gate defect, and unrecorded
or local evidence is unobserved evidence (seats 512 §3.4, 587 §1).

## Method

In-tree read only, at HEAD `247c6d2` (batch-62 verdict):
`agents/ROSTER7.md` Batch 64 line 633; `experiments/batch-52/`
README + seats 512 and 514; `experiments/batch-59/agent-587.md`;
`.github/workflows/verify.yml` Census gate step read verbatim;
grep for control-B / B-route / private-mirror / CONTROLS-OPEN /
scratch-run records across batches 60 and 62 (the batches landed
since seat 587; batch 61 and 63 GATE-CLOSED-SKIP, no directories);
git log and branch list. No CI run was started or queried live;
the closure bar is in-tree recorded run IDs, so in-tree absence
is the deciding evidence either way.

## Evidence

- Seat 512 (batch 52): control B STILL-OPEN, protocol written,
  not executed. Two separate runs required: B1 bare-marker form
  and B2 non-zero count-declaration form, each alone, each
  expected to turn the Census gate step RED naming only the
  throwaway filename. Static stdin pattern verification passed
  for both forms; seat 512 itself states that is not a
  substitute for observing it in CI.
- Batch-52 README: verdict CONTROLS-OPEN-CARRIED, CI
  48936555994 GREEN; seat 512 line records B1/B2 protocol plus
  fake-marker public-repo risk and private-mirror alternative
  "flagged for coordinator ruling; not executed".
- Seat 587 (batch 59): re-affirmed verbatim — A/B/C unrun,
  5 scratch runs owed, B1/B2 owner is the coordinator "after
  ruling public-branch vs private-mirror route"; closure bar =
  observed in CI with run ID + failing step recorded in-repo,
  throwaway deleted, paired green baseline on identical base,
  benign near-miss staying green. No ruling recorded there.
- Batches 60-62 since: batch-60 seats 591, 592, 597, 598, 599
  each carry "CONTROLS-OPEN-CARRIED, A/B/C unrun, B-route ruling
  owed" unchanged (5 carrying records, 0 execution records,
  0 ruling lines). Batch 62 (seats 611-620 + README): 0 mentions
  of control B, B-route, or CONTROLS-OPEN. Batch 61/63 skipped,
  seats uncounted. Cumulative 530 agents at batch-62 close.
- Workflow at HEAD: Census gate step present and unchanged in
  form — floors assets 6 / sources 55 / experiments 474, then
  the anchored marker scan over `experiments/**/*.md`, exit 1
  naming matching files; trigger `on: [push, pull_request]`, so
  a scratch-branch push alone would run it. No workflow edit is
  needed to execute control B; the blocker is the route ruling,
  not wiring. Experiments files in tree pre-write: 584.
- Branch state in-tree: `main` + `origin/main` only; no scratch
  branch, no throwaway file, no recorded B1/B2 run ID, scratch
  sha, or failing-step entry anywhere in batches 52-62.
- Scope note (seat 514): B1+B2 red alone does not close the
  census gate. Seat 514's census closure additionally requires
  the floor-breach plant (different code path in the same step)
  and a benign near-miss specificity run staying green, each
  observed and recorded. Those belong to seats 631/640
  accounting; they are named here so a future B1/B2 red is not
  over-read as gate closure.

Counts: B1 observed-red records 0, B2 observed-red records 0,
B-route ruling lines on record 0, execution records since
seat 587: 0, carrying records since seat 587: 5.

## Verdict

**Control B: STILL-OPEN, unrun. B-route ruling still owed.**
Neither declaration form has been observed failing in CI; no
run ID or failing step is recorded in-tree; the public-branch
vs private-mirror decision flagged by seat 512 §4 and carried
by seats 587/591/592/597/598/599 has not been made on record.
CONTROLS-OPEN-CARRIED stands for control B. Green main CIs
(batch 52: 48936555994; batch 59: 48937156791; batch 62:
48937579302) prove only that the clean tree passes; they are
not evidence the census step can go red, and no scratch or
static result is read as a pass. Weights K 6.4 / P 5.5 /
N 88.1 verbatim; LR = 1; no flip path (ROSTER7 Batch 64 LEDGER).

## Next step (exact, coordinator only; no workflow edit proposed)

1. Record one ruling line in the batch-64 README, verbatim one
   of: (i) "Control B route: public scratch branch, shortest
   lifetime, seat-512 §3-4 protocol binding"; (ii) "Control B
   route: private mirror with identical verify.yml, accepted
   as closure evidence for seat-434 §4 item 3" (weaker than
   this repo's CI — acceptance must be explicit, seat 512 §4);
   (iii) "Control B route: private mirror first, then one
   public confirmation run per form"; or (iv) "Control B
   deferred until [named trigger]; CONTROLS-OPEN-CARRIED
   stands". Silence keeps the item open; it does not select a
   route.
2. If (i)/(ii)/(iii): execute seat 512 §3 exactly — green base
   sha recorded first; B1 and B2 as two separate single-file
   runs, disclaimer lines above the tripping line, coordinator
   watching, branch deleted minutes after the red step is
   observed; record per run: run ID, scratch sha, base sha,
   failing step name, filename printed (counts/filenames only).
3. Reading rules, frozen: Census gate RED naming only the
   throwaway = form proven; any green planted run = gate
   defect, item stays OPEN, investigate before retry, never
   re-plant stronger to force red; red in an earlier step =
   invalid control, proves nothing; deleted branch without a
   recorded run ID = unobserved, still-open.
4. After B1+B2: paired green baseline on the identical base
   plus the seat-514 floor plant and benign near-miss runs
   before anyone writes "census gate closed-with-controls".

Candidates checked: **0**. Hits: **0**. NOT SOLVED.
