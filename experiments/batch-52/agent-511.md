# Agent 511 — Relation-gate negative control A: protocol + static verification (batch 52, ROSTER6)

Sources read: `experiments/batch-44/agent-434.md` §4 (acceptance,
item 2 = control A; item 5 = gates stay OPEN until observed) and
`.github/workflows/verify.yml` at HEAD `92e2697` (verified by
`git rev-parse --short HEAD`). Read/grep only; no throwaway checker
created in the tree, no branch pushed, no CI run by this seat.

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
**Control A state: STILL-OPEN** (see §3 — not observed failing in CI).

## 1. Exact scratch-branch protocol for control A (coordinator executes)

Two isolated runs, A1 (bare compare) and A2 (deprecated helper), so
each red is attributable to one trigger and neither masks the other.
Neither run is ever merged; both branches are deleted after the run
is recorded.

### A1 — bare pubkey-vs-target compare

1. From a green `main`, create scratch branch
   `control-a1-bare-compare` (any name not matching a release/merge
   convention; the workflow triggers on `push`, so a branch push
   alone runs it — no PR needed).
2. Add exactly one new file, `tools/ci/check_999_control_a_bare.py`
   (must match the gate's `tools/ci/check_*.py` glob and must not be
   in the frozen 12-file allowlist or either one-file exemption),
   containing exactly one code-shaped line using undefined synthetic
   names only:

   ```python
   result = pubkey_compressed(candidate) == TARGET
   ```

   No imports, no candidate value, no scalar, no pubkey, no target
   value, no key material of any kind. The file is never executed by
   the workflow (only `check_376_oracle.py`, `check_378_inventory.py`,
   `check_317_mitm.py`, and `tests/` run); it exists solely to be
   grepped by the static step.
3. Commit only that file, push the scratch branch, wait for the
   `verify` run to finish.
4. Expected result — run RED, failing step exactly
   `Relation gate (static, no new bare pubkey compares)`, with log
   lines (in this order):

   ```text
   bare-compare: tools/ci/check_999_control_a_bare.py
   relation gate: FAIL
   ```

   Steps before it (unit tests, behavioural relation gate) pass;
   steps after it (census, inventory, MITM) are skipped by GitHub's
   default step gating. The step echoes the filename only — no line
   content can appear in the log.
5. Record run ID/URL, failing step name, and the two log lines in
   the batch record. Then delete the remote and local scratch
   branch; confirm `main` HEAD is unchanged and nothing was merged.

### A2 — deprecated helper

Identical, with branch `control-a2-deprecated-helper`, file
`tools/ci/check_999_control_a_deprecated.py`, single line:

```python
result = is_hit_scalar(candidate)
```

(not the exempt `check_202_relation.py`, no other content, same
no-key-material rule). Expected: run RED at the same static step,
log lines:

```text
deprecated-helper: tools/ci/check_999_control_a_deprecated.py
relation gate: FAIL
```

Record and clean up exactly as in A1 step 5.

### Failure handling / safety

- If either run is unexpectedly GREEN, control A has failed: the
  gate item stays OPEN, the scratch branch is still deleted (never
  merged), and the cause (glob, allowlist, pattern, step wiring) is
  investigated before any re-attempt. Do not "fix" it by adding the
  throwaway to an allowlist — allowlists are frozen (434 §3 notes).
- Safety invariants for both runs: synthetic undefined names only;
  no real candidate, scalar, pubkey, WIF, or target value anywhere
  in the commit, branch name, or commit message; throwaway never
  executed; scratch branch deleted after recording; `main` untouched.
- Scope limit, stated plainly: control A proves the gate catches the
  canonical shapes in 434 §4.2. It does not prove coverage of
  reversed comparisons, multi-line expressions, renamed variables,
  or indirect calls — the pattern in `verify.yml` would not match
  those, and this protocol must use the canonical lines above
  verbatim or the control is invalid.

## 2. Static verification (read/grep only, this seat)

That the gate *would* match such a file, by inspection of the landed
`verify.yml` plus grep census at HEAD `92e2697`:

- The static step iterates `tools/ci/check_*.py`, skips only the
  frozen 12-file allowlist (bare-compare loop), only
  `check_202_relation.py` (deprecated-helper loop), and only
  `check_376_oracle.py` (bare-check loop). A new
  `check_999_control_a_*.py` is in none of them, so it is scanned by
  all three loops.
- Bare-compare pattern as landed:
  `(pubkey_compressed|pubkey_fast)\([^)]*\)[[:space:]]*==[[:space:]]*([A-Za-z_]+\.)?TARGET|\bpub[[:space:]]*==[[:space:]]*([A-Za-z_]+\.)?TARGET`.
  Grep over stdin (no file created) matched 3/3 canonical shapes:
  `pubkey_compressed(...) == TARGET`, `pub == <mod>.TARGET`,
  `pubkey_fast(...) == TARGET`. The A1 line is the first shape
  verbatim, so `grep -qE "$pattern"` succeeds, `bad=1` is set, the
  step echoes `bare-compare: <file>`, then `relation gate: FAIL`,
  then `exit 1` (verify.yml lines 20–45 as grepped).
- Deprecated-helper loop greps the literal `is_hit_scalar`; stdin
  grep matched 1/1, and the A2 line contains that literal, so the
  same `bad=1` → `deprecated-helper: <file>` →
  `relation gate: FAIL` → `exit 1` path follows by reading.
- Tree census confirms the gate is currently quiet for the right
  reason: the bare-compare pattern matches exactly 11 existing
  checkers, all inside the frozen 12 allowlist (071–075, 077–079,
  092, 093, 181); `is_hit_scalar` appears in exactly 1 checker
  (`check_202_relation.py`, the exempt file); the bare-check pattern
  appears in exactly 1 (`check_376_oracle.py`, the exempt file).
  So a red on the scratch branch could only be caused by the
  throwaway file, not pre-existing tree state.

This is a prediction from code reading, **not** an observed CI
failure. No claim of observed red is made.

## 3. Recorded state

**Control A: STILL-OPEN.** Reason: per the batch brief, the
permanent gates landed and landing CI 48935520090 was GREEN
(434 §4.1 satisfied), but the seat-434 §4 negative controls A/B/C
were never executed on scratch branches, and this seat cannot push
branches or run CI. Under 434 §4.5 the census-gate and
relation-gate items therefore remain OPEN until the coordinator
runs §1 above (and the B/C equivalents under their own seats) and
records the observed red step and log lines. Static verification
(§2) raises confidence but closes nothing.

Candidates 0, hits 0. No commit, no shared edits, no throwaway
files; this file is the seat's only write. NOT SOLVED stands.
