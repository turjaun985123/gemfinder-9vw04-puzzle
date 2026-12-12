# Agent 707 — Rollback/abort design: control run contaminating main, fixture leakage, stop rules (Batch 71, ROSTER8)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Ledger/design only: reading/grep/reasoning, no local build/test/grind
(CI is judge), no control/lookup/oracle run, no shared-file edit, no
commit. This file is the seat's only write. Counts/hits only; no
candidate, fragment, scalar or key material, and no tripping fixture
line reproduced (forms described in words, per seat 512).
HEAD `f93cdb4` (Batch 70 verdict, cumulative 590 agents, CI
48938548042 GREEN per brief). Weights K 6.4 / P 5.5 / N 88.1 verbatim,
LR = 1. Batch 71 is LEDGER/design with no flip path (ROSTER8 header);
this seat designs the failure handling for a future Batch 76 session
and authorises no execution.

## Scope and inputs

Controls in scope are the Batch 52 negative controls as re-asserted
CONTROLS-OPEN-CARRIED at Batch 64 (631): A1/A2 throwaway checker
plants (511, still-open 632, queued behind the B-route ruling per
587 sequencing, closure-bar ambiguity re seat 514's third plant
named), B1/B2 census declaration-form plants (512, still-open 633,
B-route ruling — public scratch vs private mirror — still owed),
C one-token relation-branch break in the harness (513, still-open
634, coordinator-executable with no ruling needed, exact 5-step
scratch protocol). Batch 70 README carries all three open, B-route
ruling owed. Sibling Batch 71 seats own execution design per
control (702-704), semantics (705), CI wiring (706), run-book (708)
and owner options (709); this seat owns only: what stops a session,
what happens if a fixture reaches `main` or leaks, and how the tree
is provably restored. Where a numeric cap is proposed below it is a
design value for 708/710 to freeze, not a ruling.

## 1. Contamination surfaces, per control

A control run can contaminate five surfaces, in rising cost:
(i) the scratch branch itself (normal, expected); (ii) `main`'s
tree (fixture present in a later checkout); (iii) `main`'s history
(fixture in an ancestor commit even after removal); (iv) the public
record (run page, commit reachable by sha after branch deletion,
forks, event feeds, search indexes, screenshots — seat 512 §4:
deletion is hygiene, not erasure); (v) the ledger (a README record
that over-claims closure, or that quotes a fixture verbatim and
thereby trips the census scan on `main` itself — self-contamination
by evidence record). Per control: **B is the leakage-critical one**
— a bare-marker or non-zero-count declaration on a public repo is
quotable out of context as a solve declaration; on `main` it also
holds the census step red until removed. **C is the integrity-
critical one** — the break merged to `main` breaks the relation
classify arm; worse, a follow-up "fix" that weakens the assertion
copies to make CI green would silently disarm the gate, which is
the exact failure controls exist to exclude. **A is the mildest** —
synthetic undefined names in a never-executed throwaway checker —
but merged to `main` it holds the static relation step red and
pollutes the checker census every later seat counts from. Seat
514's extra plants inherit their gate's class (floor-breach plant
= B-class tree damage, deleting a real asset/source file;
specificity near-miss = A-class, benign by construction).

## 2. Prevention invariants (abort-before-push)

No fixture is pushed unless all hold; any failure is an abort of
that run before exposure, recorded UNRUN, state unchanged:

1. Ruling on record for the route being used (B always; A per the
   587 sequencing question 632 left open; C needs none, 634).
2. Base sha recorded, base CI green on that exact tree, remote
   `main` still equal to base at push time, and a session freeze:
   no other coordinator push and no batch commit lands on `main`
   between baseline and cleanup verification. A moved `main`
   invalidates baseline pairing (514 closure bar) — abort, rebase
   the design onto the new base in a later session, never chase it.
3. Diff assertion: scratch branch diff vs base is exactly the one
   frozen fixture file (A/B) or the one-token harness line (C),
   nothing else — checked by file count and line count before push.
   Any extra file, extra line, key-shaped string, or count beyond
   the synthetic declaration aborts the push.
4. Explicit refspec to a named scratch branch, never a bare push
   from a checkout whose upstream is `main`; branch name and commit
   message carry the synthetic-control disclaimer and contain no
   tripping line themselves (512 §3.1). No PR, or draft-only.
5. Coordinator present and watching, cleanup commands prepared
   before pushing (512 §4), isolated clone/worktree for the session
   — never the checkout seats are writing batch files into, so a
   leftover uncommitted fixture cannot be swept into a batch commit
   by a blanket add.
6. One control at a time, strictly sequential: the next fixture is
   not pushed until the previous branch is deleted and `main`
   verified untouched (§5 checklist). Stacked fixtures destroy
   attribution, which is the entire evidentiary value of the run.

## 3. Stop rules during a run

| Observation | Action |
|---|---|
| Expected step red, naming only the fixture (A/B) or the expected assertion (C) | Record run ID/step/filename-or-assertion, then cleanup (§5). Only this closes that sub-run. |
| Planted run green | Gate defect. Stop the whole session, delete branch, item stays OPEN, no stronger plant, no pattern tweak in-session (511/512/634 agree). Later controls in the session do not run: their reading depends on gates behaving as modelled. Redesign is a new seat, not improvisation. |
| Red in an earlier step than the named gate | Invalid control, proves nothing (512 §3.4, 633). Cleanup, diagnose off-scratch; one re-run of the identical fixture permitted in a later session once cause is named. |
| Red naming any file besides the fixture | Treat `main`/base as suspect: stop session, cleanup, census/grep sweep of `main` (counts/filenames only) before any further control. The observation closes nothing. |
| Cancelled / infra-failed / timed out before the named step | UNRUN, not an observation (634). Cancel-then-delete order below; at most one identical re-push per control per session for infra causes, else defer. |
| Exposure cap reached with no observation (proposed: B public scratch deleted within 30 minutes of push, red observed or not; A/C same session, same day) | Abort: cancel the workflow run first, then delete the branch — branch deletion alone does not stop a queued/running job, which checks out by sha. Record UNRUN. 512's "minutes, not hours" is the binding principle; the number is 708's to freeze. |
| External attention quoting the fixture (issue, comment, fork activity, watcher) | Immediate cleanup regardless of observation state; stop session; §4 leakage response. A B run that attracted attention is not repeated publicly without a fresh B-route ruling. |
| `main` moves, freeze broken, or coordinator must leave | Abort as above; partial-session accounting (§6). |
| Owner/coordinator stop order at any point | Halt everything, cleanup, verify zero scratch branches and no run in flight, report that verification before anything else. |

Attempt cap, frozen: one planned push per sub-run plus at most one
infra retry. No variant fixtures, no "try it slightly differently"
— deviation from the frozen fixture is an abort-and-redesign event.

## 4. Fixture leakage beyond git

Assume anything pushed publicly persists somewhere (512 §4). The
design therefore minimises quotability before the fact — disclaimer
lines inside the fixture above the tripping line, disclaimer in
branch name and commit message, shortest lifetime, no PR, no
linking anywhere except the batch README evidence entry, counts/
filenames/step-names only in every record — and treats the private-
mirror route (633 options ii/iii) as the only zero-public-exposure
variant, at the price of weaker evidence that must be accepted by
explicit ruling, never silently. CI-side leakage is bounded by
design of the gates themselves: the census step prints filenames
only, never line content (512 §3.4); A prints filename + pattern
class; C prints an assertion label. Artefact retention is seat
706's design; this seat adds only that no artefact may contain the
fixture file itself, and run-page/log links are recorded in-repo
by run ID, not pasted as screenshots carrying fixture text.
If leakage is quoted externally as a result: one correction,
pointing at the in-fixture disclaimer and the README incident/
evidence entry, containing no new declaration-form line; no
argument thread; remaining B sub-runs pause pending B-route
re-ruling. Local leakage is covered by invariant 5 plus a
post-session clean-status check in every coordinator checkout that
touched the session.

## 5. Rollback if a fixture reaches `main`

By depth reached; default is always forward repair, never history
rewrite on this public repo (rewrite buys nothing for B — the sha
is already public — and destroys the audit trail; it also needs an
owner ruling under standing law, which no control session carries).
No fixture contains real key material by construction, so no
secret-rotation case exists; if anything key-shaped ever appears,
that is outside this design: stop, escalate to owner, do not
improvise.

- **Scratch only (normal):** cancel run if still live, delete
  remote + local branch, close any draft PR unmerged.
- **PR opened, unmerged:** close unmerged, delete branch; record
  that the PR diff remains publicly readable — leakage, §4, not
  rollback-able.
- **Merged/pushed to `main`, no descendants yet:** revert commit
  removing the fixture (A/B) or restoring the harness line (C),
  message naming it synthetic-control contamination and the
  session; push; next `main` CI must be green. The contaminated
  commit stays in history, labelled by the revert — honest record
  over cosmetic history.
- **Descendants already on top:** revert the fixture commit alone;
  on conflict, a single-file removal/restoration commit touching
  only the fixture path (or harness line). Never reset `main`,
  never revert descendant batch work to reach the fixture.
- **Fixture copied/cherry-picked elsewhere, or renamed:** sweep by
  fixture filename and by the census anchored scan (counts/
  filenames only), remove every copy by the same forward-repair
  rule, one commit naming all paths removed.
- **C-specific aggravation:** if any commit in the contamination
  window weakened the assertion copies, the static allowlist, or
  `verify.yml` to get green, those commits are reverted too, and
  the C observation from that session is void — a gate that was
  disarmed mid-session proves nothing. Post-rollback diff of
  `tools/ci/` + `verify.yml` vs the pre-session base must be empty
  except the incident record.
- **B-specific aggravation:** census red on `main` until removal is
  expected and is itself recorded (run ID) as contamination
  evidence, not as the control observation; the README incident
  entry doubles as the public correction (§4) and must not quote
  the tripping line.

Post-rollback verification, all required before the session is
reported closed, each recorded counts-only: throwaway path absent
on `main`; anchored census scan matches 0 files; throwaway checker
count 0 (A); harness relation line intact and both assertion
copies intact (C); branch census `main` only, no scratch branch
local or remote; no open PR from the session; next `main` CI green
with run ID recorded; `main` diff vs pre-session base limited to
revert/incident-record commits. Any item failing keeps the session
open as an incident, and no further control runs until it passes.

## 6. Abort accounting and resume

Abort is not failure and not closure: unobserved sub-runs stay
UNRUN, controls stay CONTROLS-OPEN-CARRIED (or partial per sub-run
where a red was observed, recorded and cleanup-verified before the
abort — observed evidence stands, unobserved remainder stays open,
no partial "closed-with-controls" claim for any gate, per 514/632/
633 scope notes). Incident record fields, counts/filenames/IDs
only: session date, coordinator, base sha + baseline run ID, per
sub-run branch name / scratch sha / run ID / failing step /
disposition (observed-red, green-defect, invalid, UNRUN-aborted,
contaminated-main), cleanup verification checklist result, leakage
noted Y/N. Resume is a new session on a fresh base with a fresh
green baseline; never resume mid-fixture, never reuse a scratch
branch. Batch 76 seat 756 (failure analysis) is the consumer of
this design; seat 755 fixture accounting and 758 verdict read the
incident record, not memory.

## Verdict

**ROLLBACK/ABORT DESIGN READY on paper; nothing executed, nothing
authorised.** Stop rules, contamination rollback by depth, leakage
response and abort accounting are specified for all of A1/A2, B1/B2
and C (plus 514 extra plants by class) with prevention invariants
that keep the expected case at scratch-only. Open items handed to
708/710, none blocking the design: freeze the B exposure-cap number
(30 min proposed), confirm the one-infra-retry cap, and the
pre-existing blockers this seat does not move — B-route ruling
still owed (633), A sequencing/closure-bar ruling (632), coordinator
execution itself (634). Branch-protection state on `main` is not on
record in-tree; if it exists it only strengthens invariant 4, and
708 should state it either way rather than assume it.
Candidates checked: **0**. Hits: **0**. NOT SOLVED. Weights
K 6.4 / P 5.5 / N 88.1 verbatim; no weight movement, no flip path.
