# Agent 706 — CI wiring design for controls A/B/C (Batch 71, ROSTER8)

**Candidates checked: 0. Hits: 0. Relation hits: 0. NOT SOLVED.**
Design/paper only (LEDGER, no flip path): no control, lookup, oracle
or gated execution was run; no workflow or code was modified; no
shared file edited; no commit. This file is the seat's only write.
Counts/hits only; no candidate, fragment, scalar or key material.
State carried: cumulative 590 agents, HEAD `f93cdb4`, CI
48938548042 GREEN (brief-supplied); controls A/B/C
CONTROLS-OPEN-CARRIED (Batch 64 seats 631-634), B-route ruling owed,
control C coordinator-executable with no ruling needed. Weights
K 6.4 / P 5.5 / N 88.1 verbatim; LR = 1.

## Hypothesis

The existing single-job workflow can host all five owed control
observations (A1, A2, B1, B2, C; seat 587) plus the seat-514
baseline / near-miss / third-plant extras with **zero workflow
change**, provided each plant is isolated on its own scratch branch
(or ruled private mirror for B) and attribution is read from the
first failing step. Any wiring that puts a control plant, or the
text needed to generate one, into the committed tree on `main`
either breaks `main`, is skipped into meaninglessness, or leaks
the fake-marker material the B-route ruling exists to contain.

## Method

Read-only: ROSTER8 header + Batch 71/76 sections;
`.github/workflows/verify.yml` verbatim; `tools/verify.py`
interface; Batch 64 seats 631-634 + README; Batch 70 README;
Batch 52 plant definitions (seats 511-514, grep-level); grep for
artefact/cache/retention wiring in `.github/` (none present);
print-statement census of the inventory and MITM gate scripts.
No local build/lint/test/grind (CI is judge).

## Evidence: current wiring (the substrate)

One workflow, one job (`verify`, ubuntu-latest), trigger
`[push, pull_request]`, steps in order:

| # | Step | Control relevance |
|---|---|---|
| 1-2 | checkout, setup-python 3.12 | — |
| 3 | Oracle + data tests (`unittest discover`) | must stay green under every plant |
| 4 | Relation gate, behavioural (synthetic classify pins) | **C expected red here** |
| 5 | Relation gate, static (inline shell grep over `tools/ci/check_*.py`, frozen 12-file allowlist) | **A1/A2 (+514 third plant) expected red here** |
| 6 | Census gate (floors, then anchored marker scan over `experiments/**/*.md`, prints filenames only) | **B1/B2 (+514 floor plant) expected red here** |
| 7 | Artefact inventory gate (counts by pattern class only) | must stay green on near-miss runs |
| 8 | MITM protocol synthetic proof (counts line only) | must stay green on near-miss runs |

No `upload-artifact`, no cache, no `workflow_dispatch`, no
`if: always()`, no second job. Default GitHub step semantics
apply: first failing step fails the job and later steps are
skipped. That default is a feature for controls (see §1), not a
gap to fix. `tools/verify.py`'s CLI prints a JSON object including
a pubkey field; it is never invoked by any control design below.

## Design

### 1. Job/step placement

**Primary design (recommended): no new job, no new step, no
workflow edit.** Each control is one scratch-branch push (B: only
under its ruling — public scratch or private mirror carrying the
identical `verify.yml`), one plant per run, identical recorded
base SHA, paired green baseline on that base (seat 514). The
existing trigger and step order already place each expected red
at a distinct, named step, and every earlier step is plant-blind
by construction: A plants are never imported or executed (steps
3-4 green), B throwaways are Markdown outside every earlier
step's scan scope (steps 3-5 green), C's one-token harness break
trips step 4 before anything downstream can confuse attribution.

Rules that make placement sound:

- **First-red attribution.** A control counts only if the first
  (and therefore only) failing step is its named step. Red in an
  earlier step = invalid control, proves nothing (seat 633 rule,
  generalised). Cancelled / infra-failed before the named step =
  UNRUN, not a pass and not a defect.
- **Do not add `if: always()`** to downstream steps for control
  runs. It would let a second gate fire on the same plant (e.g.
  inventory classifying an A/B throwaway), destroying the
  one-plant-one-step attribution the closure bar relies on, and
  on `main` it would weaken fail-fast for no benefit.
- **Do not add a control step or job to the push/PR path.** A
  plant-generating step on `main` either always fails the job,
  is condition-skipped (proving nothing — the exact
  green-is-not-proof trap of seat 434), or commits plant text to
  the public tree.
- **Scratch runs are never read as passes** (ROSTER8 Batch 71/76
  wording): the observation is the recorded red step; a green
  planted run is a gate defect, item stays OPEN, no stronger
  re-plant to force red (seats 632-634).

**Alternative considered and not recommended as primary:**
seat 632 Route 2 — a `workflow_dispatch`-only job planting in the
runner workspace. If the coordinator ever rules runner-planted
observation equivalent to the seat-587 bar, its placement spec is:
separate workflow file (never a job inside `verify.yml`, so the
push/PR job graph is untouched), `workflow_dispatch` trigger only
(no push/PR/schedule), `permissions: contents: read`, a
concurrency group so two control dispatches cannot interleave,
short job timeout, one control per dispatch chosen by input, and
the gate script shared with the real step so the two cannot drift
(seat 632's extraction precondition). Two disqualifiers keep it
secondary: (a) for control B the dispatch workflow committed on
`main` would itself contain, or trivially encode, the fake-marker
plant text in a public repo — precisely the leakage the B-route
ruling exists to decide, smuggled in as wiring; B must stay
scratch/mirror regardless; (b) it proves a copy of the gate in a
runner workspace, and equivalence to proving the committed gate
on a pushed tree is a ruling, not a wiring fact. For A and C it
is viable only under that explicit ruling; uniformity of evidence
(one mechanism, five runs) favours scratch branches for all.

**Private-mirror variant (B only, if ruled):** identical
`verify.yml`, identical step placement, identical reading rules;
only the log/artefact audience differs. Evidence is weaker than
this repo's CI and counts as closure only if the ruling says so
explicitly (seat 512 §4 via 633). Wiring must not diverge:
a mirror whose workflow differs from `main`'s at the base SHA
proves the mirror's gate, not this one — record both workflow
blobs' identity (e.g. same commit SHA) in the run record.

### 2. Artefact retention

Current state: **no artefacts are uploaded by any step**, and the
design keeps it that way.

- **Upload nothing for control runs.** No workspace snapshot, no
  plant file, no diff, no environment dump. An uploaded B
  throwaway would be a downloadable fake-marker artefact on a
  public repo — strictly worse than the scratch branch the
  ruling is weighing. An uploaded A plant is a ready-made
  gate-tripping checker; also never.
- **The durable artefact is the in-repo record**, transcribed
  before branch deletion: control ID, base SHA, scratch SHA,
  branch name, CI run ID, failing step name, the filename the
  step printed (A/B) or assertion name (C), and counts only
  (§3). GitHub run logs are platform-retained for a bounded
  window and scratch-branch deletion does not preserve them;
  therefore nothing closure-bearing may live only in a log.
  Transcribe first, delete second, verify `main` untouched third
  (seat 634 order, generalised to all five runs).
- If a future ruling ever requires an uploaded artefact (none
  does today), its spec is: a single counts-only text summary
  generated by the step itself, artefact name carrying only the
  control ID and run ID, shortest retention the platform allows
  (`retention-days: 1`), never `path: .`, never hidden files.
  Absent that ruling, adding `upload-artifact` is scope creep
  with leakage surface and no evidentiary gain.
- Near-miss (specificity) and baseline runs follow the same
  rule: record run ID + all-steps-green + counts; upload nothing.

### 3. Counts-only logging

Whitelist — the only fields a control record or log line may
carry: control ID (A1/A2/B1/B2/C, floor, near-miss, baseline),
base/scratch SHAs, branch name, run ID, job/step name, step
outcome (red/green/UNRUN), printed filename (A/B), assertion name
(C), and integer counts (floors observed, files scanned/matched
as counts, candidates 0, hits 0). Existing steps already comply:
static gate prints `bare-compare:`/`deprecated-helper:` plus
filename; census prints counts then matching filenames only,
never line content (seat 512); inventory prints class counts,
never matched tokens; MITM proof prints a checks/cap/hits counts
line. No step needs a logging change.

Forbidden in control wiring and records: plant file content or
any line of it, diffs, `cat`/`grep` echoes of the throwaway,
`set -x` around plant creation, environment dumps, and any
invocation of the `tools/verify.py` CLI (its JSON includes a
pubkey field — counts-only law bars it from control logs even
though the value is synthetic-input-derived). Commit messages
and branch names carry control ID + "scratch, do not merge"
only, never plant content (seat 511 rule). The B throwaway's
in-file disclaimer lines (seat 512) are part of the plant, not
of the log; they are never quoted into the record.

### 4. No key-shaped material in fixtures

Every plant and near-miss fixture is synthetic and must contain
none of: a 64-hex scalar shape, a 66-hex compressed-pubkey shape,
a WIF shape (base58, mainnet prefix/length), a bech32 address
shape, or a copy of the target pubkey/address constants from
`tools/verify.py` (referenced by identifier name only where the
static pattern requires it, per seat 511 — a bare name, not a
value). Per control:

- **A1/A2/third plant:** single-line checkers using synthetic
  undefined names only; never executed, so no value is ever
  computed; nothing key-shaped exists to leak.
- **B1/B2:** the plant is marker-shaped, not key-shaped — a
  distinct risk class governed by the B-route ruling, not by
  this section. It must still contain no key-shaped string, so
  that even a leaked throwaway carries no credential-like
  material and trips no other gate.
- **C:** a one-token change (`else` branch value) in existing
  harness code; introduces no literal of any shape.
- **Near-miss fixtures** (seat 514 specificity) are the subtle
  case: they must resemble the violation enough to prove
  specificity yet pass **every** step including inventory
  (step 7), whose pattern classes include pubkey-shaped tokens.
  A near-miss containing a realistic-looking key/pubkey/address
  string would either trip inventory (invalidating the green)
  or normalise key-shaped strings in the tree. Near-misses
  therefore use obviously synthetic, truncated or name-only
  forms that no pattern class matches, and their greenness is
  read across all eight steps, not just the target gate.
- Fixture filenames follow the seat-511/512 conventions
  (`check_999_control_a_*`, a single named throwaway Markdown
  file) so any printed filename is self-identifying as a plant
  and can never be mistaken for a real checker or result file.

### 5. Reading rules frozen with the wiring

Per run, exactly one of: **observed red at named step** (form
proven; gate closure still needs baseline + near-miss + any
514 extras — B1+B2 alone do not close census, A1+A2 alone may
not close static, per seats 632/633); **green planted run**
(gate defect, OPEN, investigate, no stronger re-plant);
**red at earlier step** (invalid, proves nothing); **cancelled/
infra** (UNRUN). No outcome moves weights; closure is readiness
bookkeeping only (Batch 76 label), authorising no run.

## Verdict

**CI-WIRING-DESIGN-READY — zero workflow change required.**
The committed single-job workflow already places each control's
expected red at a distinct named step with plant-blind earlier
steps; scratch-branch isolation (B under its ruling), first-red
attribution, no `if: always()`, no uploaded artefacts, in-repo
counts-only transcription before branch deletion, and
synthetic name-only fixtures satisfy placement, retention,
logging and no-key-shaped-material requirements. The
dispatch-job alternative is specified but secondary, and is
disqualified for control B (plant text would land on `main`).
Blockers unchanged and not wiring: B-route ruling owed (gates
B, and by seat-587 sequencing A/C as ordered), coordinator
execution owed for all five runs, seat-514 closure-bar extras
(third plant, floor plant, near-misses) still to be ruled into
or out of the bar. Candidates checked **0**, hits **0**,
NOT SOLVED.

## Next step

Seat 707 (rollback/abort) and 708 (coordinator run-book) consume
this design; Batch 76 executes only under its gate (coordinator
line for C and/or B-route ruling for A/B). This seat authorises
no execution, no workflow edit and no artefact upload.
