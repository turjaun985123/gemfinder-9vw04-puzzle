# Agent 703 — Control A design: sequencing behind B ruling + closure-bar ambiguity (Batch 71, ROSTER8)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Design/paper only: no control run, no lookup, no oracle, no gated
execution, no local build/linter/test/grind, no shared-file edit,
no commit. This file is the seat's only write. Counts/hits only;
no candidate/fragment/scalar/key material. HEAD `f93cdb4`
(re-asserted); cumulative 590 agents before Batch 71; weights
K 6.4 / P 5.5 / N 88.1 verbatim, LR = 1 (instrument-proof design,
not puzzle evidence). `check_999*` files in tree: 0 — control A
remains unrun, consistent with Batch 64 / seat 632 (0/2 observed).

Inputs: `agents/ROSTER8.md` header + Batch 71/76 sections;
seat 587 (sequencing record, §1 table + §4 order); seat 514
(closure criteria, third plant); seat 511 (A1/A2 protocol);
Batch 64 README + seat 632 (still-open + ambiguity named);
`experiments/batch-70/README.md` (controls open, B-route ruling
owed); `.github/workflows/verify.yml` static-step lines (grep
only, to name the third loop's expected log line).

## 1. The two open design questions, stated exactly

**Q1 — Sequencing.** Seat 587 §4 orders: B-route ruling first
(public scratch vs private mirror, because control B plants a
fake hit marker on a public repo), *then* all five scratch runs
A1, A2, B1, B2, C. Seat 632 §5 names the consequence: control A
plants only synthetic undefined names in a never-executed
checker (seat 511 §1), carries no fake-marker risk, needs no
route ruling of its own — yet as sequenced it is queued behind a
ruling that is not about A. ROSTER8 Batch 76 seat 753 inherits
this: "Control A executed if ruling landed."

**Q2 — Closure bar.** Seats 434/511/587 define control A as
**2 runs** (A1 bare-compare, A2 deprecated-helper). Seat 514's
closed-with-controls criteria for the static relation gate
require **three** A-plants (one per rule/loop), plus a benign
near-miss specificity run staying green, plus a paired green
baseline on the identical base tree. Seat 632 §6: even two
observed A reds would not close the static gate under seat 514
without those, or a ruling on which bar governs. Ambiguity
blocks *closing*, not *observing* — but observing under the
wrong bar wastes a coordinator session and invites a retroactive
"partial" verdict, so it is resolved here on paper first.

Naming guard (seat 587 §1): controls A/B/C here are the Batch-52
negative controls, not seat 514's generic A-plant/B-baseline/
C-specificity template. Below, seat-514-template legs are named
**baseline** and **specificity**, never "control B/C", to avoid
collision with controls B (census) and C (behavioural).

## 2. Q2 resolved on paper: adopt the seat-514 bar, with two corrections

**Recommendation (coordinator ratifies by one line; this seat
cannot rule): the seat-514 bar governs closure of the static
relation gate.** Rationale: the static step has three distinct
grep loops (bare-compare vs 12-file allowlist; deprecated-helper
vs `check_202` exemption; bare-check-path vs `check_376`
exemption — verify.yml lines 20–45 as read by seats 511/632).
A1+A2 observe two loops firing; nothing observes the third loop
firing on a non-exempt file. Closing on 2/3 loops would repeat,
one level down, the exact error seats 434/514/587 warn against:
a loop only ever seen green is indistinguishable from a loop
that cannot go red. The 434/511/587 two-run definition is not
wrong as a *protocol for A1/A2*; it is incomplete as a *closure
bar for the gate*. Adopting 514 therefore extends, not
contradicts, seat 511: A1/A2 protocols stand verbatim, A3 is
added in identical form (§3).

**Correction 1 — specificity is partly already in the baseline.**
Seat 514's specificity leg (the three patterns placed in their
exempt files, step stays green) is, as written, both confounded
and redundant:

- Confounded: `check_376_oracle.py` is *executed* by the
  behavioural step before the static step (seat 511 §1). Adding
  a live bare-check line to it would fail the earlier step with
  a name error, so the run could not show the static step
  staying green. (A comment/string placement would avoid this,
  since the static gate greps text — but see redundancy.)
- Redundant: the patterns already sit in their exempt files on
  the clean tree — bare-compare matches 11 allowlisted files,
  deprecated-helper sits in `check_202`, bare-check sits in
  `check_376` (seats 511 §2, 632 §4) — and the static step is
  green on every recorded clean run. A paired baseline green on
  the identical base tree therefore *already* observes
  exemption-scoped specificity for all three loops. Re-planting
  them observes nothing new.

What the baseline does **not** observe is new-file specificity:
that a newly added `check_*.py` which merely resembles a
violation does not trip the step (i.e. the step is not
always-red on any new file). That is the one specificity leg
worth a run — designed as S-A in §3. If the coordinator prefers
the minimal bar, S-A is the single waivable leg, waived by
naming the baseline argument above; A3 is not waivable under
this resolution.

**Correction 2 — count the observations honestly.** Under the
adopted bar, static-gate closure = **5 observations** (baseline
green, S-A green, A1/A2/A3 red), or 4 with S-A explicitly
waived. Records must say which. "Control A observed" (A1/A2
red) and "static gate closed-with-controls" (full bar) are
different claims and must never be conflated in Batch 76
reporting (seat 758 verdict line).

If the coordinator instead rules the 434/511/587 two-run bar
governs, that ruling must be recorded as *overriding* seat 514
for the third loop, with the third loop then carried named as
**bare-check loop: sensitivity unobserved, accepted by ruling**
— not silently closed. Either ruling closes Q2; silence does
not. Until a ruling line exists, Q2 is carried named exactly as
seat 632 left it.

## 3. Frozen design for the A-session (coordinator executes; Batch 76 seat 753)

All runs isolated scratch branches off one identical green base
SHA, never merged, deleted after recording; synthetic undefined
names only; throwaway never executed; `main` untouched. A1/A2
verbatim per seat 511 §1 (branch/file names, single lines,
expected step `Relation gate (static, no new bare pubkey
compares)`, expected log-line pairs). New legs, same form:

| Leg | Plant (one file, scratch only) | Expected |
|---|---|---|
| Baseline | none — clean base tree | GREEN, static step ok; run ID + base SHA recorded (existing green run on that SHA may serve if SHA-identical) |
| S-A specificity | `tools/ci/check_999_control_a_nearmiss.py`, lines resembling but not matching any loop: compare against a non-target name; a helper name not containing the deprecated literal; a `verify.`-prefixed call whose name is not the bare-check literal | GREEN, static step ok |
| A1 bare-compare | seat 511 verbatim | RED at static step, `bare-compare:` line naming planted file, then `relation gate: FAIL` |
| A2 deprecated-helper | seat 511 verbatim | RED at static step, `deprecated-helper:` line naming planted file, then FAIL line |
| A3 bare-check-path | `tools/ci/check_999_control_a_barecheck.py`, one line of the form `result = verify.check(candidate)` (synthetic names only; file never executed) | RED at static step, `bare-check-path:` line naming planted file (verify.yml line 37), then FAIL line |

S-A plant caution for the coordinator: the deprecated-helper
loop greps a literal substring, so any near-miss name
*containing* that literal trips it and invalidates S-A as a
specificity run (it becomes an accidental A2). The S-A file must
be checked against all three patterns before push — by reading,
not by a local gate run (CI is judge; a pre-push read is
proofreading the fixture, not executing the control).

**Order within the session:** baseline → S-A → A1 → A2 → A3.
Greens first: if S-A goes red, the gate is over-broad and red
plants after it prove nothing until that is understood — stop.
Each red leg is attributable to exactly one loop; no leg
combines plants.

**Abort / invalid-run rules (fail-closed, per seats 514/587):**

- Unexpectedly GREEN red-leg = gate defect: record run ID +
  step, keep gate OPEN, delete branch, do **not** plant a
  stronger variant to force red, do not proceed to claim
  closure from remaining legs.
- RED at the wrong step, or red without the planted filename in
  the expected log line = invalid observation, not a pass:
  record, investigate wiring, leg remains unobserved.
- S-A RED = over-breadth finding: record which loop fired,
  stop the session; closure bar unmet regardless of A-legs.
- Any leg that cannot be run (push/CI unavailable) is recorded
  UNRUN named, never read as a pass; scratch runs never read as
  passes (ROSTER8 Batch 71/76 wording).
- Closure record per leg: run ID, failing/passing step name,
  expected log lines as observed, base SHA, branch deleted,
  `main` HEAD unchanged. Counts only in the record.

Scope limit carried from seat 511: A1–A3 prove the gate catches
the canonical shapes only — not reversed/multi-line/renamed/
indirect variants, which the landed patterns would not match.
Closure-with-controls must not be quoted as coverage beyond the
canonical shapes (seat 705 semantics).

## 4. Q1 resolved on paper: decouple A from the B ruling (recommendation)

**Recommendation: coordinator rules A decoupled — the A-session
(§3) may run on a coordinator line naming A alone, without
waiting for the B-route ruling.** Rationale, all on record:
A's plants are synthetic undefined names in never-executed
files, deleted after recording (511); the public-repo risk that
motivates the B ruling is specific to B's fake hit marker
(512/587/632 §5); control C is already recognised as needing no
ruling (ROSTER8 seat 701; seat 634), and A is in the same
risk class as C, not B. Seat 587 §4's ordering was a session
plan (one ruling, then five runs), not a dependency: no A leg
consumes any B output, and no B leg consumes any A output.

Consequences stated both ways, so the ruling is informed:

- **Decoupled:** static gate can close-with-controls (or fail
  informatively) at Batch 76 even if B-route is still owed;
  Batch 76 seat 753's "if ruling landed" is satisfied by the
  decoupling ruling itself — the run-book (seat 708) should say
  so explicitly to avoid a literalist skip. B and census gate
  remain OPEN-carried, named, unaffected.
- **Kept behind B (587 verbatim):** design in §3 is unchanged,
  only delayed; Batch 76 then executes C only (if coordinator
  line for C lands) and A/B carry open. No design work is
  wasted either way — which is why decoupling is a scheduling
  ruling, not a design fork.
- **Not an option:** running A with no coordinator line at all.
  Decoupling removes the *B* prerequisite, not the coordinator
  prerequisite (push rights, recording, deletion — seat 511 §3).
  This seat authorises nothing.

One-line forms for the coordinator/owner (draft only; seat 709
collects the batch's options): "Control A decoupled from
B-route; A-session per seat 703 §3 authorised for Batch 76,
514 bar adopted" / "…514 bar adopted, S-A waived per baseline
argument" / "A stays behind B-route per seat 587; 514 bar
adopted when run" / "Two-run bar governs; third loop carried
named unobserved". Any one line closes Q1+Q2; absence of a line
leaves both carried named and Batch 76 seat 753 GATE-CLOSED-SKIP
for A.

## 5. Verdict

**CONTROL-A-DESIGN-FROZEN; EXECUTION STILL GATED.** Q2 resolved
on paper: adopt seat-514 closure bar (A1+A2+A3 red, paired
baseline green, S-A near-miss green as the sole waivable leg;
514's exemption-specificity leg shown redundant with baseline
and confounded as written for the executed exempt file). Q1
resolved on paper as a recommendation: decouple A from the
B-route ruling (same risk class as C; 587 ordering is a session
plan, not a dependency), coordinator line still required.
Both resolutions need one coordinator ratifying line; until it
exists, control A is STILL-OPEN (0 runs observed), the static
gate is not closed-with-controls, and CONTROLS-OPEN-CARRIED
stands. No flip path; no weight movement.

Candidates checked: **0**. Hits: **0**. NOT SOLVED.
