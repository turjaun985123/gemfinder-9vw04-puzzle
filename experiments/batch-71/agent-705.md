# Agent 705 — Negative-control semantics (Batch 71, ROSTER8)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Cumulative 590 agents before Batch 71; HEAD `f93cdb4`, CI
48938548042 GREEN per brief. Weights K 6.4 / P 5.5 / N 88.1
verbatim, LR = 1. LEDGER/design only: no control, lookup, oracle,
or gated execution was run; no local build/linter/test/grind; no
shared file edited; no commit. Counts/hits only.

## Hypothesis

Controls A/B/C are instrument tests, not puzzle tests. Each, if
executed exactly as pre-registered, can prove one narrow thing:
that a named CI gate step, on a named base tree, goes red for one
planted violation form and attributes the red to that plant.
Nothing wider follows — not gate completeness, not correctness of
any search, not absence of a hit, not SURFACE-NULL. Conversely,
every non-observation (unrun, cancelled, unrecorded, static
prediction, green clean tree) proves nothing about the gate.
This seat freezes that reading so Batch 76 cannot over- or
under-claim whatever it observes.

## Method

Read `agents/ROSTER8.md` header + Batch 71 section (seat 705:
"what each control proves, what it cannot prove,
failure-of-control vs failure-of-pipeline distinguished");
Batch 64 seats 631–640 + README (CONTROLS-OPEN-CARRIED, 0/5
scratch runs observed, B-route ruling owed, C blocked only on
coordinator execution); `experiments/batch-70/README.md`
(SYNTHESIS-V7, controls A/B/C open); seat 692 negative ledger v7
controls rows (gate controls `unrun`, census+relation gates
`conditional`, "gates landed ≠ gates proven", "scratch runs
never read as passes", "controls never searched as signal");
and seat 514's closure criteria as cited by 631–634 (paired
baseline, benign near-miss specificity, third static plant,
census floor plant). Design/reasoning only.

## 0. Naming — two different A/B/C schemes, never merge them

| Scheme | A | B | C |
|---|---|---|---|
| Batch-52 gate controls (this seat) | static relation gate plants A1/A2 (seat 511/632) | census gate plants B1/B2 (512/633) | behavioural relation break (513/634) |
| Seat-514 generic template | sensitivity plant (any gate) | paired green baseline | specificity near-miss |

Seats 631/633 already flag this collision. In Batch 71/76
records, "control A/B/C" means the first row only; baseline and
near-miss are named in words, never as "control B/C". A record
that mixes the schemes is ambiguous and resolves downward to
unproven (seat 640 fail-closed rule).

## 1. Core semantics

1. **Pass = observed failing, correctly attributed.** A negative
   control passes only when CI is seen red at the pre-named step,
   for the pre-named reason, naming the planted file/violation,
   with run ID + step + base recorded in-repo and the plant
   removed afterwards (514 via 631/587). "The control passed"
   must never be written for a green run.
2. **Green plant = gate defect, not a pass.** If a correctly
   delivered plant stays green, the item stays OPEN and the
   finding is about the gate. Never plant a stronger variant to
   force red (631, 632, 633, 634 all freeze this).
3. **No observation = UNRUN, not null and not fail.** Unrun,
   cancelled-before-step, infra-failed, unrecorded, branch
   deleted without run ID, static grep prediction, and green
   clean-tree CI are all non-observations. Seat 692 status stays
   `unrun`; seat 632: the workflow has no self-test step, so no
   main-branch green can substitute. A gate only ever seen green
   is indistinguishable from a gate that cannot go red (434/514).
4. **Proof is existential and local.** One observed red proves:
   this step exists in the executed workflow, is reached on this
   trigger, this plant form is detected by this code path on
   this base tree, the failure propagates to a red step, and the
   log attributes it. It is a point proof, not a universal one.
5. **Single-variable attribution is part of the proof.** Plant
   alone on a recorded base, paired green baseline on the
   identical base, near-miss staying green. Without the pair,
   a red could be pre-existing breakage; without the near-miss,
   red could mean always-red/over-broad. Unpaired red = partial
   evidence, gate not closed-with-controls.
6. **Controls are never signal.** Control counts enter no oracle
   gross, no real count, no weight (692 rule 4). Closing a
   control is readiness bookkeeping, LR = 1 (631, 640 §4).

## 2. Per control: proves / cannot prove

### Control A — static relation gate (A1 bare-compare form, A2 deprecated-helper form; 0/2 observed, 632)

- **Proves (per sub-run, separately):** the static step's pattern
  for that one form matches outside the allowlist/exemptions, the
  step exits red, and the log names the planted checker. A1 and
  A2 are different patterns; A1 red proves nothing about A2.
- **Cannot prove:** the third static rule (bare-check form
  outside its exempt file — seat 514's third plant, the
  closure-bar ambiguity 632 §6 / ROSTER8 seat 703); that
  exemptions are scoped rather than holes (needs the near-miss
  plants inside allowlisted/exempt files staying green); that
  renamed/aliased/indirect forms are caught; that any checker
  is semantically correct; anything about census or behavioural
  gates. A1+A2 red alone = "control A observed", **not**
  "static gate closed-with-controls" until the 514 extras or a
  coordinator ruling on which bar governs.
- **Blocker semantics:** A needs no B-route ruling (no fake
  marker; 632 §5) but is sequenced behind it by seat 587 §4.
  That is a programme-ordering fact, not evidence about A.

### Control B — census gate (B1 bare-marker form, B2 nonzero-count form; unrun, 633)

- **Proves (per sub-run, separately):** the census step's scan
  reaches the planted experiment file, that declaration form
  trips it, the step goes red naming only the throwaway. B1 red
  proves nothing about B2's form, and vice versa.
- **Cannot prove:** the census floor code path (assets/sources/
  experiments minima — 514 floor plant, different path in the
  same step, 633 scope note); specificity (a zero-count
  declaration staying green is the near-miss); scan completeness
  over other paths/extensions/forms; that no real hit was ever
  missed or misdeclared in history — B tests the tripwire, not
  the past; public-scratch vs private-mirror equivalence (that
  is exactly the owed B-route ruling, 633's four options; a
  private-mirror red proves the mirrored workflow, and counts as
  closure for this repo only if the ruling says so explicitly).
- **Blocker semantics:** ruling, not wiring (633). Until ruled,
  B is unrun by governance; that says nothing about whether the
  census step works.

### Control C — behavioural relation gate (one-token relation-branch break; unrun, 634)

- **Proves:** the behavioural step actually executes the
  synthetic classify pins, the relation branch is load-bearing
  in that assertion path, and breaking it turns the named step
  red with the expected assertion. This is the only control
  whose plant is a logic mutation rather than a planted file,
  so it also proves the harness under test is the harness CI
  runs (no stale copy silently substituted on that path).
- **Cannot prove:** the hit/none classify branches (only the
  relation pin is broken; the other pins staying green in the
  same run is baseline behaviour, not a control on them);
  correctness of classification on real inputs; the static gate
  or census gate; oracle correctness. A correct-pin near-miss
  staying green (514) is still owed for specificity.
- **Blocker semantics:** coordinator execution only, no ruling
  needed (634; ROSTER8 seat 701/702). C is therefore the
  cheapest proof available — and the narrowest. C red must not
  be read as "controls done": A/B remain whatever 632/633 say.

### Ancillary plants (514; owed alongside, not A/B/C)

Paired baseline, benign near-miss per gate, third static plant,
census floor plant, and the inventory gate's own plants
(item-CLOSED per 439/692, controls OPEN) each prove only their
own path. Their absence caps every closure claim at
"observed-partial", however red A/B/C go. Conversely their
presence cannot substitute for a missing A/B/C sub-run:
no transitivity across gates, no averaging, no partial-credit
sum. Closure is per gate, all legs, or the gate stays open.

## 3. Failure-of-control vs failure-of-pipeline

The distinction is *where the break is*: in the experiment
(control) or in the thing tested (pipeline/gate). Classify in
this order — delivery first, observation second, attribution
third — and fail closed on ambiguity.

**Failure-of-control (experiment invalid; gate unjudged; status
stays `unrun`/OPEN; correct the delivery, never strengthen the
plant):**

- Plant not delivered as specified: wrong file/path/form, plant
  absent from the pushed tree, multiple changes in one run,
  plant merged to or left on main, wrong base.
- Observation not made: run cancelled/infra-failed before the
  named step, step skipped, run ID/step/log not recorded,
  branch deleted unrecorded, local/scratch/static result offered
  instead of CI (692: scratch runs never read as passes).
- Attribution impossible: red at an earlier step (633 reading
  rule: invalid control, proves nothing), red naming other
  files, baseline on a different base, baseline itself red
  (pre-existing breakage — the plant's marginal effect is
  unmeasurable).
- Governance not satisfied: B run before/without the route
  ruling, or private-mirror evidence offered where the ruling
  required public. The observation may be real; it is not
  closure evidence under the frozen bar.

**Failure-of-pipeline (experiment valid; gate/workflow defective;
item stays OPEN as a defect finding; fix the gate first, then a
fresh control under a recorded protocol — do not re-plant
stronger against the broken gate):**

- Correctly delivered plant, named step ran, step green:
  pattern/scan/assertion does not detect that form, exemption
  is a hole, exit code swallowed, or step wired to a stale
  copy. This is the one outcome that *falsifies* the gate for
  that form.
- Benign near-miss goes red: specificity defect — gate is
  over-broad/always-red for that resemblance class; sensitivity
  reds from the same gate are devalued until fixed, because
  red no longer discriminates.
- Named step never runs on a valid trigger (workflow wiring/
  trigger defect): pipeline failure, but gate *logic* remains
  unjudged — record both halves, claim neither proof nor
  logic defect.
- Red at the named step but for the wrong reason (wrong file
  named, unrelated error): pipeline defect in attribution/
  logging; sensitivity for the plant form is unproven.

**Not failures at all:** expected red correctly attributed
(control pass, §1.1); paired baseline green; near-miss green;
clean-tree main green (baseline-class evidence only, and only
when paired to the identical base). Detector/parent-leg silence
and SURFACE-INCONCLUSIVE are untouched by any control outcome;
SURFACE-NULL stays forbidden while seat-537 legs are unrun
(640 §3, 692), even if all five sub-runs go red.

Worked boundary: "plant pushed, CI green" is pipeline failure
only after delivery is verified (plant present in the run's
tree, step executed). Unverified delivery + green = ambiguous =
failure-of-control by default. The burden of proof sits on
claiming a gate defect, exactly as it sits on claiming a pass.

## 4. Reading rules frozen for Batch 76 (seat 756 input)

1. Record per sub-run (A1, A2, B1, B2, C, plus each ancillary):
   base, run ID, step, outcome class from §3, plant removed.
   Counts/filenames only.
2. Verdict per gate, never programme-wide: closed-with-controls
   only when sensitivity + paired baseline + specificity (+
   514 extras for that gate) are all observed and recorded;
   otherwise CONTROLS-OPEN-CARRIED with the missing leg named.
3. Any green plant, red near-miss, or red baseline stops that
   gate's sequence: record defect, keep OPEN, no stronger plant,
   no retry-as-pass. Other gates' controls are unaffected.
4. No outcome moves weights, closes a puzzle lane, authorises a
   run/lookup/author contact, or lifts SURFACE-NULL. Readiness
   flip only (ROSTER8 Batch 76 header).

## Verdict

**NEGATIVE-CONTROL-SEMANTICS-DEFINED /
CONTROLS-OPEN-CARRIED unchanged.** Each control, if run, proves
only its own plant form on its own gate step on its own base,
correctly attributed, against a paired baseline and near-miss;
it cannot prove other forms, other gates, historical
completeness, or anything about the puzzle. Failure-of-control
(invalid experiment → unjudged, `unrun`) is distinguished from
failure-of-pipeline (valid plant, defective gate → OPEN defect)
by delivery → observation → attribution, fail-closed. State
today is unchanged: A 0/2, B unrun (ruling owed), C unrun
(coordinator execution only), 0/5 observed, gates landed ≠
proven (692). Candidates checked 0, hits 0, NOT SOLVED,
weights K 6.4 / P 5.5 / N 88.1 verbatim, LR = 1.

## Next step

Seats 706–710 design wiring, rollback, run-book, owner options,
and synthesis on these semantics; Batch 76 executes only under
its coordinator/ruling gate. This seat authorises no execution.
