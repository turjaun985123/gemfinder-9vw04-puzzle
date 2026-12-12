# Seat 710 — Batch 71 synthesis: execution-ready or blocker per control; Batch 76 gate

Candidates checked 0, hits 0, NOT SOLVED. Design/paper only:
no control, lookup, oracle, or gated execution was run; no local
build/linter/test/grind; no shared file edited; no commit
(coordinator commits, CI is judge). Counts/hits only; no
candidate, fragment, scalar, or key material. Weights
K 6.4 / P 5.5 / N 88.1 verbatim, LR = 1, Δ = 0/0/0 — controls
bookkeeping is instrument-trust, not puzzle evidence. Batch 71
is LEDGER/design with no flip path and no control run
(`agents/ROSTER8.md`, Batch 71 header).

State at writing: HEAD f93cdb4, cumulative 590 agents at
Batch 70 close, CI 48938548042 GREEN (brief-supplied);
Batch 70 verdict SYNTHESIS-V7 — DECISION-PACK-READY, all gates
closed (`experiments/batch-70/README.md`); controls state
carried from Batch 64: CONTROLS-OPEN-CARRIED, no leg closed,
SURFACE-NULL still forbidden
(`experiments/batch-64/README.md`).

**Sibling-file disclosure (explicit):** seats 701–709 run in
parallel with this seat. At read time `experiments/batch-71/`
contained no sibling files (directory absent, then empty on
recheck), so none of 701–709 is folded in here and none of
their contents is invented. This synthesis is built from the
Batch 64 controls state (README + seats 631–634, 640), the
Batch 70 README, and ROSTER8 Batch 71/76 design intent only.
Coordinator must reconcile this file against landed 701–709
before Batch 76 — in particular 702 (C fixtures/steps frozen),
703 (A closure-bar resolution), 704 (B ruling one-lines),
706 (CI wiring), 707 (rollback/abort), 708 (run-book), and
709 (owner one-lines). Any sibling contradiction reopens the
named blocker below; a landed design seat closes no control
item (seat 631, seat-complete ≠ item-closed).

## 1. Per-control verdict: execution-ready or blocker named

| Control | Verdict | Blocker / readiness basis |
|---|---|---|
| C — relation-branch break (seat 513 protocol, seat 634) | **EXECUTION-READY (coordinator-only)** | No ruling needed: no fake-marker public-repo risk. Exact 5-step scratch-branch protocol on record (seat 634): green baseline run ID → scratch branch with the one-token break, never merged → observe behavioural relation step red → record branch/SHA/run ID/failing step, pair baseline + benign near-miss green → delete branch, verify `main` untouched. Sole blocker is execution itself: a seat cannot push a scratch branch or trigger CI, and the CI-only law bars simulating the red locally. 0/1 runs observed. |
| A — A1 bare compare / A2 deprecated helper (seat 511 protocol, seat 632) | **PROTOCOL-READY, SEQUENCING-BLOCKED; gate closure additionally BAR-BLOCKED** | A plants only synthetic names in a never-executed checker and needs no route ruling of its own (seat 632 §5), but seat 587 §4 sequences all five scratch runs behind the still-owed B-route ruling, with no recorded exemption for A. Observing A1/A2 therefore needs one coordinator line: A proceeds independently of B, or the B ruling lands first. Separately, closing the static gate is bar-blocked: seats 434/511/587 define A as 2 runs, while seat 514 additionally requires a third plant (bare-check path), a benign near-miss staying green, and the paired baseline (seat 632 §6). Two observed A reds alone do not close the static gate until the coordinator rules which bar governs — ROSTER8 seat 703 was to resolve this on paper; unlanded at writing, so carried named here. Seat 632 Route 2 (runner-planted `workflow_dispatch` job) is an alternative only if the coordinator rules it equivalent to the seat-587 bar. 0/2 runs observed. |
| B — B1 bare marker / B2 nonzero-count declaration (seat 512 protocol, seat 633) | **NOT EXECUTION-READY — B-ROUTE RULING OWED** | Blocker is the ruling, not wiring: the census step already triggers on push, no workflow edit needed (seat 633). B plants a fake hit marker / nonzero count on a public repo, so execution may not start until the coordinator/owner records one of seat 633's four verbatim options: (i) public scratch branch, shortest lifetime, seat-512 protocol binding; (ii) private mirror with identical workflow, explicitly accepted as closure evidence; (iii) private mirror first, then one public confirmation run per form; (iv) deferred until a named trigger, CONTROLS-OPEN-CARRIED stands. Silence selects no route. ROSTER8 seat 704 was to refresh these as owner one-lines; unlanded at writing, seat 633 wording stands. Even after B1+B2 red, census-gate closure additionally requires seat 514's floor-breach plant + benign near-miss + paired baseline (seat 633 scope note). 0/2 runs observed, 0 ruling lines on record. |

Overall: **CONTROLS-OPEN-CARRIED stands.** 0 of 5 scratch runs
(A1, A2, B1, B2, C) observed in CI; 0 gates
closed-with-controls. Green main-branch CI is not a substitute:
a gate only ever seen green is indistinguishable from a gate
that cannot go red (seats 434/511/514/587 via 631). Reading
rules frozen for any future run: planted run observed red at
the named step = form proven; planted run green = gate defect,
item stays OPEN, never re-plant stronger to force red; red in
an earlier step = invalid control; deleted branch without a
recorded run ID = unobserved, still-open; scratch runs are
never read as passes (ROSTER8 seats 702/754; seats 632–634).

What closure would and would not prove (design intent, seat
705 unlanded): a closed control proves only that the named CI
gate can go red on the planted form, with specificity from the
near-miss. It proves nothing about the puzzle, moves no
weight, authorises no solver build, MITM run, H2, tail, Run C,
T/S adoption, author contact, or post publication, and does
not lift the SURFACE-NULL prohibition while seat-537 /
provenance legs remain unrun (Batch 64 README; ROSTER8
seats 758–759).

## 2. Batch 76 gate, named

Batch 76 (seats 751–760) is **COORDINATOR/RULING-GATED —
readiness flip only, no puzzle flip** (ROSTER8 Batch 76
header). It can flip the controls state (open →
closed-with-controls); it cannot flip the puzzle state.

Gate, exactly as rostered (seat 751): Batch 76 launches only
with, on record before the session, **a coordinator line for
control C and/or a B-route ruling for A/B, with the Batch 71
run-book unchanged**. Consequences, fail-closed:

- **Neither line on record:** Batch 76 does not launch;
  recorded GATE-CLOSED-SKIP, seats 751–760 uncounted (count
  only agents that actually ran), late-run eligible when the
  gate opens, queueing at the next batch boundary without
  interrupting an in-flight batch (ROSTER8 header rules).
- **C line only:** a C-only session is valid under the
  rostered "and/or" — seat 752 executes C per the frozen
  protocol; seats 753/754 record A/B still-open with the
  blockers in §1 named, not silently dropped.
- **B-route ruling landed:** A/B become executable per
  seats 753/754, subject to the §1 closure-bar ruling for A
  (seat 514 third plant) and the seat-514 floor plant +
  near-miss for census closure; C still needs its own
  coordinator line if not already given.
- **Run-book changed since Batch 71:** seat 751 re-assertion
  fails; the change must be re-frozen on paper before any
  execution, not improvised in-session.

Batch 76 verdict vocabulary (seats 758/760):
CLOSED-WITH-CONTROLS or CONTROLS-OPEN-CARRIED **per control**,
counts first, fixture/artefact accounting with none key-shaped
(seat 755), control-failure vs pipeline-failure distinguished
with abort/rollback named (seat 756), provenance legs
(mirror/promise/row12/Shanks) closed by named trigger or
carried, none silently dropped (seat 757). Closure alone
authorises no run (seat 759); SURFACE-NULL stays forbidden
while seat-537 legs are unrun (seat 758).

## 3. Synthesis verdict

**BATCH71-DESIGN-SYNTHESISED (sibling-conditional):
C execution-ready coordinator-only; A protocol-ready but
sequencing-blocked behind the B ruling (or an independence
line) and gate-closure bar-blocked on seat 514's third plant;
B not execution-ready, B-route ruling owed (four seat-633
options). CONTROLS-OPEN-CARRIED stands; Batch 76 gate is the
coordinator C line and/or B-route ruling with the Batch 71
run-book unchanged, else GATE-CLOSED-SKIP.** This file
authorises no execution, no ruling, and no Batch 76 launch;
the owner/coordinator one-lines (ROSTER8 seat 709, unlanded)
remain drafts for the owner to issue or decline.

Candidates checked: **0**. Hits: **0**. NOT SOLVED.
