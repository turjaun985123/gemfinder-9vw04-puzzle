# Batch 71 — Controls execution design (seats 701-710)

Verdict: **CONTROLS-DESIGN-READY / CONTROLS-OPEN-CARRIED stands — NOT
SOLVED.** Actual 10/10 ran; cumulative **600 agents**; candidates
checked 0; hits 0. Design/paper only: no control run, no branch, no
lookup, no oracle. Weights K 6.4 / P 5.5 / N 88.1 verbatim, LR = 1.
Execution sits in Batch 76, coordinator/ruling-gated; nothing here
authorises it. Seat 710's synthesis was sibling-conditional (written
before 701-709 landed); this README is the coordinator reconciliation
against all ten landed files — no material conflict found.

## Per-control state

- **Control C: EXECUTION-READY, coordinator-only.** Seat 702 froze the
  design: legs renamed C-baseline / C-plant / C-near-miss (naming trap
  vs seat-514 generic legs resolved); fixtures F-C0/F-C1/F-C2 named;
  drift check at f93cdb4 clean; branch `neg-control-c-plant`, push
  only, no PR; pass = observed failing in CI with correct attribution;
  green plant = gate defect, never re-plant stronger. No ruling
  needed; sole blocker is a coordinator line + execution. 0 observed.
- **Control A: DESIGN-FROZEN, execution gated.** Seat 703 resolved both
  ambiguities on paper: adopt seat-514 closure bar (A3 third plant
  designed; S-A near-miss replaces 514's redundant/confounded
  specificity leg; closure = 5 observations, or 4 with S-A waived) and
  recommends decoupling A from the B-route ruling (A's synthetic plants
  are C's risk class, not B's). Recommendation only — coordinator line
  still required. 0 observed.
- **Control B: NOT EXECUTION-READY — blocker is the ruling, not
  wiring.** Seat 704 refreshed seat-633's four verbatim options as
  owner one-lines (public scratch / private mirror accepted / mirror-
  then-public / defer-named-trigger); 0 ruling lines landed since 633;
  silence selects none. Public = full-strength evidence, deletion ≠
  retraction; private = zero exposure, permanently weaker evidence.
  B1+B2 red alone still ≠ census gate closed (514 floor plant +
  near-miss owed). 0 observed.

## Design artefacts

- 701: state re-asserted unchanged from Batch 64; tree consistent with
  never-run (main-only branches, gate steps intact); 0/5 runs observed.
- 705: negative-control semantics defined — pass = observed failing,
  correctly attributed; failure-of-control (invalid, gate unjudged) vs
  failure-of-pipeline (gate defect) distinguished fail-closed; proof is
  existential/local per form/step/base; no transitivity across gates.
- 706: CI wiring — zero workflow change required; one plant per
  scratch-branch push, first-red attribution; do NOT add
  `if: always()` or a control step/job; dispatch alternative
  disqualified for B (plant text would sit on public main); upload
  nothing; counts-only logging whitelist; no key-shaped fixtures.
- 707: rollback/abort design — contamination taxonomy (B leakage-
  critical, C integrity-critical, A mildest); prevention invariants;
  stop-rules table (30-min public-B exposure cap proposed, for Batch
  76 to freeze); forward-repair only, never force-push; abort ≠
  failure ≠ closure.
- 708: coordinator run-book READY — prerequisites per control; order
  baseline → C → A1 → A2 → B1 → B2, strictly sequential; Tier 1 (5
  scratch runs + baseline) vs Tier 2 seat-514 closure-complete (10 +
  baseline), tier named before first push, no mid-session upgrade;
  Batch 76 = fixed 10 seats if launched, 0 if gate-closed.
- 709: one-line options DRAFT-READY — rule B-route (ruling ≠
  execution) / run-C-only (leaves A/B still-open named) / defer with
  named trigger+expiry; one line moves exactly one decision; silence
  selects nothing.
- 710: synthesis (sibling-conditional, reconciled above); Batch 76
  gate named COORDINATOR/RULING-GATED, readiness flip only.

## Carried

- CONTROLS-OPEN-CARRIED; B-route ruling owed; A decoupling/bar ruling
  owed; coordinator execution owed. Green main CI is not evidence;
  SURFACE-NULL still forbidden; no weight movement.
- All other gates/state unchanged from Batch 70 (all closed, 11 gated
  batches / 110 seats skipped late-run eligible, prize recheck owed
  via parent, breakdown INTAKE-NOT-LANDED).

Next: Batch 72 (breakdown-post preparation, LEDGER/draft only) per
ROSTER8, launched automatically under standing order.
