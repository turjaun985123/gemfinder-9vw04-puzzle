# Seat 582 — Gate B1 state audit (Batch 59)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Ledger/audit only: no
build, grind, search, benchmark, run, or author contact; counts/hits
only; no shared-file edit, no commit. This seat authorises nothing.

HEAD `a1192f8`, cumulative 500 agents ran (batches 01–45, 50–54),
weights K 6.4 / P 5.5 / N 88.1 verbatim. Sources read: batch-39,
batch-50, batch-53 and batch-54 READMEs and rosters
(`agents/ROSTER5.md`, `agents/ROSTER6.md`), with gate definitions
traced to seat 388 §2 and their batch-44/45 refresh in seats 496/498.

## Verdict

**GATE-B1-ABSENT / GATE-B-NO-GO.** No solver-build approval is present
on record at HEAD. Solver UNBUILT, Run A NOT STARTED, priceable only.
Nothing in batches 51–54 changed this: batch 53 seats 522–529 and
batch 54 seats 536–537 re-assert solver UNBUILT / Gate B NO-GO /
Run A NOT STARTED unchanged, and batch 54's routing (seat 539) fired
no trigger and recorded no owner line.

## 1. Gate B1 — solver-build approval: ABSENT

- Definition (ROSTER5 header; seat 389; seat 498 §2): Gate B1 is the
  owner decision to commission the solver build — one compiled solver,
  one declared variant (tiled or untiled), recommended scope Option 2
  A+R1 (seat 388), synthetic recovery + negative control +
  checkpoint/sealed-hit legs CI-green on the exact checkout commit.
  It is distinct from Gate B2/G11 (session approval to run on the
  owner PC); B1 approval alone authorises no real run.
- State: **absent**. ROSTER5 records Batch 46 GATE-CLOSED-SKIP
  2026-12-12 for exactly this reason ("no owner build approval on
  record"); seats 496/498/499 repeat "no owner build approval on
  record" / "no B approval on record"; batch-50 README verdict
  GATE-B-NO-GO and root README at HEAD ("Run A NOT STARTED/solver
  UNBUILT/NO-GO; Gate B MITM NO-GO") carry it forward. No later
  artefact in batches 51–54 records an owner B1 line. Silence,
  pricing, and the standing "don't stop" order are not approval
  (ROSTER5/6 headers: gated batches do not launch until the owner
  line naming that gate exists).
- Form of the missing line: no verbatim build-commission form is
  frozen in the sources (seat 496 §1 note); the closure fields are
  build commission + declared variant + Option 2 A+R1 scope +
  synthetic/negative-control/checkpoint/sealed-hit CI legs + exit
  codes 0/2/3/4/5. Coordinator freezes exact wording; a seat must
  not improvise it, and this audit does not put the ask.

## 2. Late-run Batch 46 status: GATE-CLOSED-SKIP, late-run eligible

- Batch 46 "Solver-build commission" (seats 451–460, ROSTER5) is
  DECISION-GATED on Gate B1 and was skipped 2026-12-12 with the gate
  closed. Seats 451–460 are **uncounted** (cumulative stayed 450
  entering batch 50; 500 at batch-54 close) and no
  `experiments/batch-46/` directory exists at HEAD.
- Late-run rule (ROSTER5/6 headers; seat 500): if Gate B1 opens, the
  skipped batch may run late keeping its original seat numbers
  451–460, and late runs of batches 46–49 **pre-empt** the Round 6
  roster in batch order; they are not re-rostered in ROSTER6. A gate
  opening re-licenses its batch by name only (seat 492) — a generic
  Gate B or Run A approval does not silently launch it, and B1
  opening does not open B2 (Batch 47, seat 583's audit).
- Planned content if licensed (for the record, not launched): 451
  spec freeze (Option 2 A+R1, G8/G9/G11 closure criteria), 452–453
  solver implementation (synthetic inputs only), 454 synthetic
  planted-fragment recovery proof in CI, 455 negative-control proof,
  456 owner-PC benchmark per seat-316 protocol, 457
  checkpoint/resume + sealed-hit drill, 458 census assertion wiring
  (F=169 Run A, R1 counts), 459 build audit (no key material, no
  real candidates), 460 synthesis SOLVER-BUILT / BUILD-BLOCKED +
  exact Gate B2 session spec. Counts/hits only throughout.

## 3. G8 / G9 / G11 states (definitions: seat 388 §2 gate table)

| Gate | Definition | State at HEAD | What closes it |
|---|---|---|---|
| G8 | Compiled loop, flag contract, exit codes | **OPEN — spec frozen, solver UNBUILT** | Built solver honouring/rejecting every flag loudly; pure-Python giant loop is FAIL by construction. Exit-code cell updated since seat 388: table settled 0 completed null / 2 HIT or RELATION_HIT / 3 precondition-or-refused / 4 paused-resumable / 5 internal (seat 435, batch 44, CI 48935520090 GREEN) — that closed a spec cell, **not** G8 (seats 491/492/496/498). While open: do not ask the owner to benchmark or approve a non-delivery |
| G9 | Benchmark + RSS gate on owner PC | **OPEN — unpassable today (no solver to `--bench`)** | Built solver + owner-PC `--bench` at declared variant; window `W` declared **before** the benchmark; measured rate projects `T_upper ≤ W`, peak RSS ≤4096 MiB, zero swap, rate ≥100k units/s, threads 6 frozen. FAIL/CONDITIONAL stops for a new declared decision, never a silent scope/window change. No owner line alone opens G9 |
| G11 | Owner approval for the PC session (Decision B / Gate B2) | **OPEN — not granted** | Explicit owner approval of scope option, placements, session window `W`, caps and reading rules in advance (seat 388 §4 exact wording, brackets filled, put only after G7/G8/G10-as-implementation PASS). A green G1–G10 table makes the ask exact; it does not grant it. Silence is not approval; one option's approval is not a wider one's; no Run C, no author contact, no extension |

Adjacent gates for completeness (not this seat's scope): G7 (chosen
variant integrated end-to-end, CI-green) and G10-as-implementation
(sealed-hit protocol embodied) are likewise OPEN until the B1 build
lands (seats 388/496/498). Batch 50 README's "G9/G11 open" line and
batch 39's "gates G8/G9/G11 open" are both still accurate; batches
53/54 moved none of them.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. Gate B1 approval
ABSENT; Batch 46 GATE-CLOSED-SKIP, seats 451–460 uncounted,
late-run eligible and pre-emptive if B1 opens; G8 OPEN (solver
UNBUILT, exit-code spec cell closed at 0/2/3/4/5), G9 OPEN
(unpassable, benchmark UNMEASURED), G11 OPEN (not granted). Weights
K 6.4 / P 5.5 / N 88.1 unchanged.

## Next step (exact)

None from this seat beyond coordinator synthesis (seat 590 gate
table): carry GATE-B1-ABSENT / GATE-B-NO-GO, keep Batch 46
GATE-CLOSED-SKIP until an owner line naming the build commission
exists, and put no build, benchmark, or session ask from this file.
