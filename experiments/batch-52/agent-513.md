# Agent 513 — Relation-gate negative control C: exact scratch-branch protocol (batch 52, ROSTER6)

Static read/grep only; no local execution, no push, no CI run by this
seat (CI-only law; this seat cannot push). Counts only; no candidate,
scalar, or key material in this file. Coordinator executes §3;
this seat edits no shared file and commits nothing.

**Candidates checked: 0. Hits: 0. Relation hits: 0. NOT SOLVED.**
**Negative control C: STILL-OPEN — not observed failing in CI.**

## 1. State: control C has never run; gate item stays OPEN

- Origin: `experiments/batch-44/agent-434.md` §4 item 4 —
  "Negative control C (scratch branch only, never main): break the
  relation branch of classification; the behavioural step reds."
  §4 closing rule: until acceptance items 1–4 are observed in CI,
  batch READMEs keep the census-gate and relation-gate items OPEN.
- Landing happened (434's YAML is live: `.github/workflows/verify.yml`
  line 14 runs `python tools/ci/check_376_oracle.py` as the permanent
  "Relation gate (behavioural, synthetic classify pins)" step, ahead
  of the static and census gates), so acceptance item 1's mechanism
  exists. That is not control C.
- `experiments/batch-44/README.md` lines 31–38 record the verdict
  verbatim in substance: 434 seat-complete, item OPEN until negative
  controls observed; "Negative controls A/B/C not run; gate items
  stay OPEN per seat 434 §4."
- Repo-wide grep for "negative control C" / "control C" over
  `experiments/` returns exactly one hit: 434 §4 itself. No later
  seat file records a scratch-branch run, a red behavioural step, or
  a CI run id for it. Absence of any record + the batch-44 README's
  explicit "not run" = control C is **STILL-OPEN**, named as such
  here so it is carried, not silently dropped. (Controls A and B are
  outside this seat's roster item; nothing here closes them either.)

## 2. Static reading evidence: what the behavioural step pins

`tools/ci/check_376_oracle.py` (synthetic targets only; counts-only
output; assertion failure exits 1 via traceback = CI red):

1. **Entry**: `main()` first calls `harness.self_test()` (line 67),
   before any of 376's own asserts.
2. **Hit / relation / none, 376's own pins** (lines 253–258, synthetic
   target = generator point/pubkey): `classify_point` on the
   generator scalar `== "hit"` ("classify hit"); on its negation
   `== "relation"` ("classify rel"); on a third scalar `is None`
   ("classify none"); plus `classify_scalar(2) is None` against the
   real target ("classify real none"). All three classification
   outcomes are asserted, not merely exercised.
3. **Hit / relation / none, second copy inside `harness.self_test()`**
   (`tools/ci/harness.py` lines 224–231): same three outcomes against
   the same synthetic target, messages "classify hit" /
   "classify relation" / "classify none". Because 376 invokes
   `self_test()` first, this copy is the first line of defence in
   execution order; 376's own copy is the second.
4. **Bare-path blindness pin** (376 lines 233–242): with
   `verify.TARGET_PUB` temporarily swapped to the synthetic generator
   pubkey (restored in `finally`, restoration asserted), the bare
   compare path `verify.check(...)` reports `hit is True` for the
   matching scalar ("synthetic hit") and `hit is False` with **no
   relation signal** for the negated scalar ("relation blindness
   pin"). This pins *why* the static gate forbids new bare compares:
   that path structurally cannot see a relation hit, so classification
   must go through the harness.
5. **The branch under test** (`harness.py` `classify_point`,
   lines 178–189): x-coordinate mismatch returns `None`; x match
   returns `"hit"` if the compressed pubkey equals the target pubkey
   (parity match), else `"relation"` (line 189, parity mismatch =
   negated key). The relation branch is exactly that one `else`
   arm — a one-token target for the negative control.

Static conclusion: *if* the relation arm were broken, at least two
assertions in the behavioural step's call graph must fail. That is a
reading of the code, not an observation. Per 434 §4, only an
observed red in CI closes control C; this section is the prediction
the protocol in §3 tests, not a substitute for running it.

## 3. Exact scratch-branch protocol (coordinator executes)

Preconditions: clean tree on current `main`; behavioural step green
on `main` at the branch point (record that run id — a control is
only meaningful against a green baseline).

1. **Branch**: create a scratch branch off `main`, e.g.
   `neg-control-c-relation` (name is coordinator's choice; it must
   not be `main` and must never merge). Push it so `verify.yml`
   triggers (`on: [push, pull_request]`); a PR is unnecessary and
   must not be opened for merging — if one is opened to trigger CI,
   close it unmerged in step 5.
2. **Minimal break — one token, one file**: in
   `tools/ci/harness.py`, `classify_point`, line 189, change
   `else "relation"` to `else None`. Nothing else in the commit: no
   test edits, no workflow edits, no other file. This simulates the
   exact failure the gate exists to catch — parity-mismatch
   (relation) results silently discarded as "none", i.e. the harness
   degenerating to bare-compare blindness. Do **not** use
   `else "hit"` as the break: it also reds, but it conflates
   relation with hit and would not prove the gate catches the
   realistic silent-discard regression. Commit message must say it
   is a negative control, scratch only, do not merge.
3. **Expected red (the observation that closes C)**: the
   "Relation gate (behavioural, synthetic classify pins)" step
   fails; job conclusion failure. First failing assertion, by
   execution order: `harness.self_test()` (called at 376 line 67)
   raises `AssertionError: classify relation` (harness.py
   lines 228–230), traceback through `check_376_oracle.py` line 67,
   process exit 1. 376's own "classify rel" assert (line 255) is
   never reached — that is expected and does not weaken the result:
   the step that reds is the permanent behavioural step, which is
   what 434 §4.4 requires. The earlier "Oracle + data tests" step
   and the later static/census steps are not the signal; if the
   behavioural step instead goes **green**, control C has FAILED
   (the gate does not catch a broken relation branch) — record that
   as a gate defect, keep the item OPEN, and do not re-run with a
   bigger break to force a red.
4. **Record**: in the batch README (coordinator's file, not this
   seat's), log branch name, scratch commit SHA, CI run id, the
   failing step name, and the assertion message. Only with that
   record may control C be marked observed/closed; A and B remain
   whatever their own records say.
5. **Cleanup**: delete the scratch branch locally and on the remote
   (`git branch -D` / push-delete) immediately after recording;
   close any PR unmerged. Verify `main` is untouched: the break
   commit is not an ancestor of `main`, `harness.py` line 189 on
   `main` still reads `else "relation"`, and no file from the
   scratch commit was cherry-picked anywhere. The break must never
   land on `main`, not even transiently "to see it red there" —
   `main` carrying a relation-blind harness, however briefly, is
   exactly the state the gate exists to prevent, and any candidate
   checked in that window would be relation-blind.
6. **Aftermath**: no re-run needed on `main` (it never changed);
   the next ordinary `main` CI green re-confirms baseline. If the
   scratch CI is cancelled or infra-fails before the behavioural
   step runs, that is **not** an observation — control C stays
   STILL-OPEN and the protocol is re-run from step 1.

## 4. Verdict

- Control C: **STILL-OPEN** at this seat. Never run; no CI
  observation exists in the repo record.
- Static evidence (§2) predicts the behavioural step must red on
  the §3 break, first at `AssertionError: classify relation` via
  `harness.self_test()`. Prediction ≠ observation; the gate item
  closes only when §3 step 3 is seen in CI and §3 step 4 recorded.
- This seat: candidates 0, hits 0, relation hits 0, no commit, no
  shared edits, NOT SOLVED stands.
