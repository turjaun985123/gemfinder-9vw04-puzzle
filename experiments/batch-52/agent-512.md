# Agent 512 — Census-gate negative control B: protocol + static verification (batch 52)

Source: `experiments/batch-44/agent-434.md` §4 item 3 and the current
`.github/workflows/verify.yml` Census gate step, read verbatim.
Static read + grep only; this seat cannot push or run CI, creates no
throwaway file, and writes no marker or non-zero count declaration
anywhere — the forms under test are described in words / spaced-letter
form only. Coordinator executes; this seat edits no workflow, no
shared file, and commits nothing.

**Candidates checked: 0. Hits: 0. NOT SOLVED.**

## 1. State: STILL-OPEN

Negative control B has not been observed failing in CI. No record of
it having run was found in batches 44–51 (grep for the control and
census-gate items; batch-50 seats 492 and 497 both carry the gate
items OPEN pending negative controls A/B/C, per seat 434 §4 item 5).
The census gate is landed wiring, not proven-to-bite wiring. This
file is the exact protocol plus static pattern verification; it
closes nothing. **Control B state: STILL-OPEN** until §3 is executed
by the coordinator and the evidence in §3.5 is recorded.

## 2. Static verification at HEAD 92e2697 (before this file)

- Census counts: assets 6, sources 55, experiments 517 files.
  Floors in the workflow are assets 6 / sources 55 / experiments
  474, so all floors are met with headroom on experiments only.
- Anchored marker scan exactly as the workflow runs it (recursive,
  filenames only, `*.md` under `experiments/`): **0 files match**
  (grep exit 1, no filenames printed). The current tree would pass
  the marker leg of the census step.
- Prose mentions of the uppercase marker token: 237 lines across
  experiment files (seat 434 measured 227). None matches the
  anchored form — confirming the anchor is what separates protocol
  prose from a declaration, and that the old substring printer's
  masking problem (434 §1) does not recur under this pattern.
- Pattern-form check, synthetic strings fed to grep on stdin (no
  file created, nothing written to the tree). The workflow pattern
  has two alternatives, described here without reproducing a
  tripping line:
  1. a line consisting solely of the bare marker token — the
     three-letter uppercase token H-I-T, or its relation-prefixed
     form — anchored at both line start and line end;
  2. a count declaration: the word H-i-t (optionally pluralised),
     a colon, a space, up to two asterisks, then a digit 1–9
     (further digits allowed).
  Results: bare-marker form MATCH; relation bare-marker form
  MATCH; non-zero count form MATCH; bolded non-zero count form
  (asterisks before the digit) MATCH; zero-count form no match
  (correct); marker token mentioned mid-line in prose no match
  (correct). So each throwaway in §3, written exactly as specified,
  would be listed by the scan and would turn the census step red —
  statically certain, but not a substitute for observing it in CI.
- Known evasions, out of scope for control B but recorded so the
  closure claim is not overstated: a bare marker line with trailing
  whitespace (or CRLF line ending) does not match the end anchor —
  verified on stdin above; likewise a lowercase marker, or a count
  declaration with no space after the colon or with bold markers
  around the label instead of the digit, would evade. Control B
  proves the two specified declaration forms bite; it does not
  prove every conceivable declaration is caught. Hardening the
  pattern (e.g. allowing trailing whitespace) is a separate
  coordinator decision and would need its own negative control.

## 3. Exact scratch-branch protocol (coordinator only)

### 3.1 Preconditions

- Base: current `main`, sha recorded before starting; confirm the
  base commit's CI is green first, so a red scratch run is
  attributable to the throwaway and nothing else.
- One throwaway branch, e.g. `scratch/census-control-b-<date>`,
  pushed to trigger the workflow (`on: [push, pull_request]`, so a
  branch push alone suffices; a draft PR is optional and must never
  be merged). Never commit the throwaway to `main`, never
  cherry-pick it anywhere.
- Two separate runs, B1 then B2, each a single-file change against
  the same base. Separately, because a single file containing both
  forms going red would prove only that at least one alternative
  bites; 434 §4 item 3 requires each form proven on its own.
- Throwaway path: a clearly named markdown file under
  `experiments/` (it must be there and end in `.md` or the scan
  will not see it), e.g. `experiments/control-b-throwaway.md`.
  Same path reused for B2 after B1 cleanup, or a second clearly
  named path — either is fine; one file per run.
- Branch name, commit message, and any PR title must say plainly
  that this is a synthetic negative control, not a result — and
  must not themselves contain a bare marker line or a non-zero
  count declaration.

### 3.2 Run B1 — bare marker line

File contents, in order: (a) disclaimer lines stating this is a
synthetic census-gate negative control (seat 434 §4 item 3), not a
real declaration, with coordinator name and date, to be deleted
immediately after the CI run; (b) one line consisting solely of
the bare uppercase marker token, LF line ending, no leading or
trailing whitespace, nothing else on the line; (c) optionally a
closing disclaimer line. No candidate, scalar, or key material —
there is none; this is a synthetic file.

### 3.3 Run B2 — non-zero count declaration

After B1 cleanup (§3.6) or on a fresh branch from the same base:
same disclaimer lines, then one line in the count-declaration form
of §2 alternative 2 declaring a count of one. No bare marker line
in this file — B2 must prove the count alternative alone.

### 3.4 Expected result, each run

- Steps before Census gate (unit tests, relation behavioural,
  relation static) green.
- Census gate step RED: prints the counts line (experiments count
  one above base), then the "markers declared in" header naming
  **only the throwaway filename** — no line content is ever
  printed, by design — and exits 1. Job conclusion: failure.
  Later steps (inventory, MITM proof) do not run; that is
  expected and is not part of the verdict.
- If a run is green: the gate is broken; control B stays OPEN,
  do not close on static reasoning, investigate pattern / path /
  include-glob before retrying.
- If a run is red in an earlier step: invalid control, proves
  nothing about the census step; fix the cause and rerun.

### 3.5 Evidence to record (batch README, coordinator)

For each of B1 and B2: run id, scratch commit sha, base sha, the
step that failed, and the filename the step printed. Counts and
filenames only. Only with both runs observed red for the right
reason, plus cleanup verified (§3.6), may the census-gate item be
marked closed; relation-gate items still need controls A and C.

### 3.6 Cleanup, immediately after each red is observed

1. Delete the scratch branch on the remote and locally; close any
   draft PR unmerged.
2. Verify `main` sha is unchanged from §3.1 and the throwaway
   path does not exist on `main`.
3. Verify the anchored scan over `experiments/` on `main` again
   matches 0 files, and the next `main` CI run is green.
4. Record cleanup in the same README entry as §3.5. Deletion is
   hygiene, not erasure — see §4.

## 4. Risk note: fake marker on a public repo, and mitigations

This repo is public. A bare marker line or non-zero count
declaration pushed to any branch is world-readable the moment it
lands, and deleting the branch afterwards does not retract it:
the commit remains reachable by sha for a time, may persist in
forks, caches, event feeds, search indexes, and screenshots, and
anyone monitoring the repo (including automated watchers) can see
it during its lifetime. The foreseeable harm is a false alarm —
the throwaway misread or quoted out of context as a solve
declaration — with downstream confusion against the real
hit protocol, wasted attention, and a polluted record that later
readers must disentangle. The count-declaration form (B2) is
somewhat less quotable than the bare marker (B1) but carries the
same class of risk.

Mitigations, all binding on the coordinator run:

- Disclaimer lines inside the throwaway file itself, above the
  tripping line, so any reader or screenshot of the file carries
  its synthetic nature with it; same wording in branch name and
  commit message.
- Shortest possible lifetime: coordinator present and watching,
  cleanup commands prepared before pushing, branch deleted as
  soon as the red step is observed — minutes, not hours. One run
  at a time; B2 only after B1 is cleaned up.
- No PR, or draft-only PR, never merged; no announcement, no
  linking the scratch run anywhere except the batch README
  evidence entry, which labels it a negative control.
- Nothing else in the file: no candidate material, no counts
  beyond the synthetic declaration itself.
- Safer alternative for the coordinator to rule on: run B1/B2
  first in a private fork or mirror carrying the identical
  workflow file. That proves the pattern and step logic with zero
  public exposure, but it is not this repo's CI, so whether it
  satisfies 434 §4 item 3 — or whether one brief public scratch
  run is still required — is a coordinator ruling, not this
  seat's. If the private-fork evidence is accepted as closure,
  record that ruling explicitly in the README so the gate item
  does not silently close on weaker evidence than specified.

## 5. What this seat did not do

No throwaway file created, no marker or non-zero declaration
written anywhere, no workflow or shared file edited, no commit,
no push, no CI run, no local build or test. Candidates checked:
0. Hits: 0. Control B: **STILL-OPEN**, protocol ready for the
coordinator. NOT SOLVED stands.
