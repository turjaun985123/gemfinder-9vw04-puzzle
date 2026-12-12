# Agent 702 — Control C execution design: frozen scratch-branch/CI steps (Batch 71, ROSTER8)

**Candidates checked: 0. Hits: 0. Relation hits: 0. NOT SOLVED.**
Design/paper only: no control run, no branch created, no lookup, no
oracle, no local build/test/grind (CI is judge), no shared-file edit,
no commit. This file is the seat's only write. Counts/hits only; no
candidate, fragment, scalar or key material. HEAD `f93cdb4`
(Batch 70, CI 48938548042 GREEN), cumulative 590 agents before
Batch 71. Weights K 6.4 / P 5.5 / N 88.1 verbatim; LR = 1 — this is
instrument-trust bookkeeping, not puzzle evidence. No flip path.

## 0. What is being frozen, and the naming trap

Control C (seat 434 §4 item 4; protocol seat 513 §3; re-asserted
STILL-OPEN seat 634) is the one-token break of the relation arm of
`classify_point` on a scratch branch, observed red at the
"Relation gate (behavioural, synthetic classify pins)" step of
`.github/workflows/verify.yml`. It needs no B-route ruling (no
fake-marker public-repo risk; seat 634 blocker = coordinator
execution only) and is executed, if at all, at Batch 76 seat 752
behind the seat-751 coordinator line. This seat authorises nothing.

Naming freeze (seat 587 §1 caution, binding on all records below):
control **C** is not seat 514's generic template leg "C
(specificity)". To keep the Batch 76 record unambiguous, the three
legs of the seat-514 closure bar as applied to control C are named:

- **C-baseline** — green verify run on the identical base tree.
- **C-plant** — the planted relation-arm break; must be observed
  **failing** in CI. This red is the control's pass.
- **C-near-miss** — benign correct synthetic pin; must stay green
  (specificity: gate is not always-red / over-broad).

Closure rule frozen: control C closes only when all three legs are
observed in CI and recorded in-repo (run ID + step name each),
scratch branches deleted, `main` verified untouched. C-plant red
alone = "plant leg observed, closure pending", not closed. A green
`main`, a green scratch run, static prediction (seat 513 §2), and
seat-complete are each, separately and together, **never** a pass.

## 1. Drift check at design time (static, this seat)

At `f93cdb4`: `tools/ci/harness.py` line 189 still reads
`else "relation"` inside `classify_point` (lines 178–189);
behavioural step present in `verify.yml` (`on: [push,
pull_request]`, step runs `python tools/ci/check_376_oracle.py`),
ordered after "Oracle + data tests" and before the static, census,
inventory and MITM steps; both assertion copies intact
(`harness.self_test()` "classify relation", `check_376_oracle.py`
"classify rel", the former reached first via `check_376_oracle.py`
`main()` calling `harness.self_test()`); `tests/` contains no
reference to `classify`, `self_test` or `harness` (grep count 0),
so the earlier oracle step is not predicted to mask the behavioural
step by reddening first. Prediction is not observation (seat 513).

## 2. Planted-failure fixtures, named and frozen

One fixture per branch, per commit, per run. Fixtures are synthetic
only; none contains candidate/fragment/scalar/key-shaped material
or hit-marker text.

| Fixture | Sole change vs base tree | Expected CI |
|---|---|---|
| F-C0 (C-baseline) | none — existing green run at base SHA | all steps green |
| F-C1 (C-plant) | `tools/ci/harness.py` line 189: `else "relation"` → `else None`. One token, one file, nothing else | behavioural step RED, first failure `AssertionError: classify relation` via `harness.self_test()` |
| F-C2 (C-near-miss) | `tools/ci/check_376_oracle.py` only: one added correct synthetic relation pin (duplicate of the existing relation assert, reusing its synthetic variables, message `classify rel near-miss`). No harness change | all steps green |

Forbidden variants, frozen out: `else "hit"` (reds but conflates
relation with hit; does not prove the gate catches the realistic
silent-discard regression — seat 513 §3.2); editing any assertion
expectation (tests the test, not the gate); any workflow edit
(incl. `continue-on-error`, step reordering, trigger changes);
multi-token or stronger breaks; F-C1+F-C2 combined in one commit;
any plant on `main`, however briefly. If F-C1 goes green, that is a
gate defect: record it, item stays OPEN, and no stronger variant
may be planted to force red (seats 513, 587, 631).

## 3. Frozen execution steps (coordinator only, Batch 76 seat 752)

Preconditions, all required before step 1: seat-751 coordinator
line for control C on record; clean tree on current `main`;
re-verify §1 facts at execution HEAD (line-189 text, step name,
trigger, assertion copies). **If any has drifted, STOP**: this
design is stale, the plant is not silently adapted, and the item
returns to ledger for re-design. Record the base SHA; every leg
below is relative to that identical tree.

1. **C-baseline.** Identify the green `verify` run whose head SHA
   equals the base SHA; record its run ID. (At design HEAD that
   pairing would be `f93cdb4` / 48938548042; at Batch 76 the
   then-current pair is used.) If no green run exists at the base
   SHA, the baseline leg is UNRUN and closure is blocked — do not
   manufacture one with an empty commit or a zero-diff branch.
2. **C-plant branch.** Create scratch branch
   `neg-control-c-plant` off the base SHA, apply F-C1 as the sole
   change, commit with a message marking it a negative control,
   scratch only, do not merge. Push the branch; open **no PR**
   (push alone triggers `verify.yml` once; a PR would double-run
   and invite merge). Coordinator stays watching: the public
   branch carries a relation-blind harness while it lives, so
   lifetime is shortest-possible and nothing is ever checked
   against the scratch tree.
3. **Observe to completion.** Record run ID, head SHA, and every
   step's conclusion. Expected shape: checkout / setup / oracle
   green; behavioural step **red**; static, census, inventory and
   MITM steps skipped (GitHub stops at first failure). Skipped
   steps are neither passes nor failures and evidence nothing
   about controls A/B or those gates.
4. **Attribution check.** The behavioural log must show
   `AssertionError: classify relation` with traceback through
   `check_376_oracle.py` into `harness.self_test()`. A red with
   any other first failure is not an observation of control C.
5. **Verdict matrix (frozen).**
   - Red exactly as step 3–4: C-plant leg **PASS** — pass means
     observed failing in CI, nothing else.
   - Behavioural step green: gate defect; control C stays OPEN;
     record and stop; no re-plant (see §2).
   - Oracle step red first (behavioural skipped/masked), or red
     attributed elsewhere: inconclusive, not a pass and not a
     gate defect; stop-and-report, design assumption broken.
   - Cancelled / infra failure / timeout before the behavioural
     step completes: UNRUN; the identical fixture at the identical
     SHA may be re-run; fixture content may not change between
     attempts, and attempts are counted in the record.
6. **Record, then delete.** Log branch name, scratch SHA, run ID,
   failing step name, assertion message, attempt count and the
   step-1 baseline pairing in the Batch 76 record; then delete
   `neg-control-c-plant` locally and on the remote immediately.
   Deletion removes the branch, never the evidence: the run ID
   stays citable. Verify `main` untouched: plant SHA not an
   ancestor of `main`, line 189 on `main` still `else "relation"`,
   nothing cherry-picked.
7. **C-near-miss.** Only after step 6, repeat the same shape with
   branch `neg-control-c-nearmiss` off the same base SHA carrying
   F-C2 alone, push, no PR, observe to completion. Expected: all
   steps green. A red here is a specificity failure: record it,
   control C stays OPEN, do not edit F-C2 to chase green. Record
   (run ID, head SHA, step conclusions), delete branch, re-verify
   `main` as in step 6.
8. **Closure entry.** Only with C-baseline + C-plant red +
   C-near-miss green all recorded and both branches deleted may
   Batch 76 seat 758 mark control C closed. Any leg missing or
   UNRUN is named as such; CONTROLS-OPEN-CARRIED stands for C.

Cost frozen: two scratch pushes (F-C1, F-C2) plus one baseline
lookup; no seat can execute any of it (seats cannot push or trigger
CI, and the CI-only law bars simulating the red locally).

## 4. Semantics: scratch runs are never passes

- The C-plant scratch run **passing** (green) is the control
  **failing**. The control passes only by the scratch run failing
  at the named step with the named assertion.
- Green scratch runs (C-near-miss; any zero-diff or baseline run)
  are closure legs, never "the control passed", and never evidence
  the gate can go red.
- Green `main` CI — before, during or after — is baseline context
  only; a gate only ever seen green is indistinguishable from a
  gate that cannot go red (seat 514).
- An incidental red (another step, another cause, infra) never
  counts, however convenient; attribution (§3.4) is part of the
  observation.
- What a closed C proves: at the base SHA, the behavioural step
  reds when the relation arm silently discards parity-mismatch
  results, and stays green on the clean tree and on a correct
  added pin. What it does not prove: controls A/B, the static or
  census gates, real-target relation detection (pins are
  synthetic; the real negated key is unknown), or any future
  tree — drift after closure reopens by the §3 precondition rule
  if the gate's shape changes.

## 5. Verdict

**CONTROL-C-DESIGN-FROZEN — execution-ready on paper, still
STILL-OPEN in fact.** Fixtures F-C0/F-C1/F-C2 named, steps,
attribution, verdict matrix, cleanup and closure rule frozen
above; nothing run, no branch created, no ruling needed, blocker
remains coordinator execution at Batch 76 seat 752 behind the
seat-751 line. Candidates checked: **0**. Hits: **0**. NOT SOLVED.
This seat closes nothing, moves no weight, authorises no run.
