# Agent 632 — Negative control A: observed failing in CI, or still-open (Batch 64, ROSTER7)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Ledger/audit only: no search, no local build/test run, no workflow
edit, no branch pushed, no commit. This file is the seat's only
write. Counts only; no key material. HEAD at audit: `247c6d2`.
Weights K 6.4 / P 5.5 / N 88.1 verbatim, unmoved (LR = 1: this is
an instrument-proof fact, not evidence about the puzzle).

## Hypothesis

If negative control A (seat 434 §4 item 2, protocol seat 511) had
been observed failing in CI, the tree would contain its closure
record per seat 514 / seat 587 §1: CI run ID + failing step name +
the two expected log lines per sub-run (A1 bare-compare, A2
deprecated-helper), throwaway reverted/deleted, paired green
baseline on the identical base tree. Absent that record, control A
is still-open, and green main-branch CI is not a substitute
(seats 434 §4.5, 514, 587 §1).

## Method

Read: `agents/ROSTER7.md` (Batch 64, seat 632 line),
`experiments/batch-52/README.md`, seats 511/514/520,
`experiments/batch-59/agent-587.md`, and the sole workflow
`.github/workflows/verify.yml`. Then, counts/grep only: tree-wide
search for the control-A artefacts (`check_999`, `control-a1/a2`
branch names, the expected `bare-compare:` / `deprecated-helper:`
log lines naming a planted file); `git log` CI verdicts since the
gates landed (batch 44); `git diff` of `verify.yml` since batch 44
landing (`a878fe4`) and since seat 511's HEAD (`92e2697`); census
counts of the static gate's three patterns over `tools/ci/`.

## Evidence

1. **No closure record exists.** Tree-wide, `check_999` appears
   only in seat 511's protocol (expected, unexecuted) and seat
   587's table ("Expected red (unobserved)"). The expected log
   lines appear only as seat 511's prediction and as the `echo`
   statements inside `verify.yml` itself. Recorded control-A runs:
   **0 of 2** (A1, A2). No run ID, failing step, or observed log
   line for either sub-run is recorded anywhere in-tree.
2. **Every recorded CI verdict since the gates landed is a
   clean-tree GREEN**, none is a control red: batch 44
   `48935520090`, 45 `48935921385`, 50 `48936155522`, 51
   `48936338223`, 52 `48936555994`, 53 `48936831325`, 54
   `48937017476`, 59 `48937156791`, 60 `48937363531`, 62
   `48937579302` — 10/10 GREEN, 0 RED, 0 control runs. Seat 587
   (batch 59) and batch-60 seats 591/592/597/598/599 all re-carry
   "A/B/C unrun, 5 scratch runs owed"; nothing in batches 60–62
   records a control execution.
3. **The workflow cannot self-observe control A.** `verify.yml`
   is the only workflow; it triggers on `push`/`pull_request` and
   runs, in order: unit tests, behavioural relation gate
   (`check_376_oracle.py`), static relation gate (inline shell
   grepping committed `tools/ci/check_*.py` against the frozen
   12-file allowlist and the `check_202`/`check_376` exemptions),
   census gate, inventory gate, MITM synthetic proof. There is no
   plant/self-test step: on a clean tree the static step can only
   pass, so no main-branch run — however green — is evidence the
   gate can go red. Observation requires an out-of-band scratch
   branch/PR push carrying a throwaway checker, exactly as seat
   511 specifies; that push has not happened on record.
4. **Gate wiring is unchanged since the protocol was written.**
   `git diff` of `verify.yml` from batch-44 landing and from seat
   511's HEAD to current HEAD: empty both ways. Current counts
   match seat 511 §2's static verification: 196 `check_*.py`
   files, bare-compare pattern in 11 files, 0 outside the
   allowlist; deprecated-helper name in exactly 1 file (the exempt
   `check_202_relation.py`); bare-check pattern in exactly 1 file
   (the exempt `check_376_oracle.py`); `check_999*` files: 0. So
   the seat-511 prediction still stands as a prediction — and
   still closes nothing.
5. **There is no ruled route for A on record.** The only route
   ruling owed in-tree is control **B**'s (public scratch branch
   vs private mirror, seats 512/587), because B plants a fake hit
   marker on a public repo. Control A plants only synthetic
   undefined names in a never-executed checker (seat 511 §1) and
   needs no such ruling; its route is already fully specified.
   But seat 587 §4 sequences the B-route ruling *before* all five
   scratch runs (A1, A2, B1, B2, C), so as the programme is
   currently ordered, A is queued behind a ruling that is not
   about A. ROSTER7's "under the ruled route" therefore has, as
   yet, no ruled route to be under.
6. **Closure-bar ambiguity (does not block observing A; blocks
   closing the gate).** Seats 434/511/587 define control A as 2
   runs (A1 + A2). Seat 514's closed-with-controls criteria for
   the static gate require a **third** plant (bare-check path
   outside `check_376_oracle.py`), a benign near-miss specificity
   run staying green, and the paired baseline. Even two observed
   A reds would not close the static gate under seat 514 without
   those, or a coordinator ruling on which bar governs.

## Verdict

**Control A: STILL-OPEN — not observed failing in CI.**
Blocker, precisely: (i) execution is coordinator-only (push
rights for two isolated scratch branches; seats cannot push or
run CI, seat 511 §3) and 0 of 2 runs have been executed or
recorded; (ii) as sequenced by seat 587 §4, those runs sit behind
the still-owed B-route ruling, which no record extends to or
exempts A from; (iii) the workflow as defined contains no
self-test step, so no amount of green main CI can substitute.
Candidates 0, hits 0, NOT SOLVED, weights unmoved.

## Next step (coordinator)

Either route closes the observation gap; pick one and record the
ruling in-tree:

- **Route 1 (seat 511 verbatim, no workflow change):** rule
  whether A waits for the B-route ruling or proceeds independently
  (A carries no fake-marker risk), then push the two isolated
  scratch branches exactly as seat 511 §1 specifies, record run
  ID + failing step (`Relation gate (static, no new bare pubkey
  compares)`) + the two log lines per run, delete both branches,
  confirm `main` unchanged, and pair with a green baseline on the
  identical base. An unexpectedly green run is a gate defect:
  record it, keep the item OPEN, do not plant a stronger variant.
- **Route 2 (proposed exact CI step, coordinator integrates):**
  extract the static gate's inline shell into
  `tools/ci/relation_gate.sh`, called unchanged by the existing
  verify step, and add a `workflow_dispatch`-only job
  `negative-control-a` that, in the runner workspace only (never
  committed), plants the seat-511 A1 throwaway, runs the script,
  and asserts exit 1 with the planted filename echoed; then
  removes it, plants A2, and asserts the same. This observes both
  reds in CI with run ID + step name and no public scratch branch,
  at the cost of one refactor whose drift risk the shared script
  removes. It counts as closure only if the coordinator rules
  runner-planted observation equivalent to seat 587's bar.
- **Either way:** rule on seat 514's third plant + specificity
  near-miss, or the static gate stays open-with-controls-partial
  even after A1/A2 are observed red.
