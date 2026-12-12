# Agent 673 — Gate B1/B2 states (Batch 68, ROSTER7)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Ledger only: no build,
grind, benchmark, run, or author contact; counts/hits only; no
shared-file edit, no commit. This seat authorises nothing.

HEAD `d6801e5` (Batch 66 close, cumulative 560 agents ran, hits 0;
Batch 67 GATE-CLOSED-SKIP, seats 661–670 uncounted), weights
K 6.4 / P 5.5 / N 88.1 verbatim. Sources: batch-59 seats 582/583
(last full B1/B2 audit), batch-60 seat 596, batch-65 seat 648,
`agents/ROSTER7.md` header + Batch 68 line, batch-62/64/65/66
READMEs, in-tree file listing at HEAD.

## Verdict

**GATE-B1-ABSENT / GATE-B2-ABSENT / GATE-B-NO-GO — unchanged since
Batch 59.** Solver **UNBUILT**, Run A NOT STARTED, benchmark
UNMEASURED, session approval NONE. Nothing in batches 60–66 changed
any of this: Batch 60 seat 596 restates solver UNBUILT / benchmark
UNMEASURED / priceable-only; Batch 62 (T2-PAPER-KILLED), Batch 64
(CONTROLS-OPEN-CARRIED) and Batch 66 (S-row refresh) record no owner
B1/B2 line and no solver artefact; Batch 65 seat 648 re-audited and
found no measured rate in-tree. No `experiments/batch-46/` or
`experiments/batch-47/` directory exists at HEAD, and no solver or
bench artefact exists in-tree (seat 648 file-listing, still true:
`tools/` holds only `verify.py` + CI assertion scripts).

## 1. Gate B1 — solver-build commission: ABSENT, solver UNBUILT

- Definition (seat 582 §1): the owner decision to commission the
  solver build — one compiled solver, one declared variant (tiled
  or untiled), recommended scope Option 2 A+R1 (seat 388),
  synthetic recovery + negative control + checkpoint/sealed-hit
  legs CI-green on the exact checkout commit. Distinct from Gate
  B2/G11; B1 approval alone would authorise no real run.
- State: **absent**. No owner line naming the build commission is
  on record at HEAD. Silence, pricing, the standing "don't stop"
  order, and this restatement are none of them approval (ROSTER7
  header: Gate B1/B2 are owner/coordinator decisions, not seats;
  gated batches do not launch until the line naming that gate
  exists).
- Consequence: solver UNBUILT. There is nothing to benchmark and
  nothing to approve a session for; do not ask the owner to
  benchmark or approve a non-delivery (seat 582 G8 row).

## 2. Gate B2 — owner-PC session approval (G11): ABSENT

- State: **absent / not granted** (seat 583). Prerequisites are
  also absent, so the ask is not even puttable today: solver
  UNBUILT (B1 closed) and benchmark UNMEASURED (G9 open). The
  seat-388 §4 exact G11 wording is put only after the built
  solver's legs pass CI-green on the exact commit, brackets filled
  (solver commit, variant, Option 1/2/3, window `W` declared
  before the benchmark, caps/abort rules, sealed-hit protocol,
  counts-only reporting, session-and-scope-only coverage — no
  Run C, no author contact, no extension).
- Sequencing carried (seat 389 S1 via 583): B2 session after Gate
  A's response window closes or a parameter lands; Gate A remains
  UNAPPROVED, so no window is running and no overlap exists today.

## 3. G8 / G9 / G11 states (definitions: seat 388 §2, via seat 582 §3)

| Gate | Definition | State at HEAD | What closes it |
|---|---|---|---|
| G8 | Compiled loop, flag contract, exit codes | **OPEN — spec frozen, solver UNBUILT** | Built solver honouring/rejecting every flag loudly; pure-Python giant loop is FAIL by construction. Exit-code spec cell settled 0 completed null / 2 HIT or RELATION_HIT / 3 precondition-or-refused / 4 paused-resumable / 5 internal (seat 435, CI 48935520090 GREEN) — that closed a spec cell, **not** G8. Unchanged since Batch 59 |
| G9 | Benchmark + RSS gate on owner PC | **OPEN — unpassable today (no solver to `--bench`); benchmark UNMEASURED** | Built solver + owner-PC `--bench` at declared variant; window `W` declared **before** the benchmark; measured rate projects `T_upper ≤ W`, peak RSS ≤4096 MiB, zero swap, rate ≥100k units/s, threads 6 frozen. FAIL/CONDITIONAL stops for a new declared decision, never a silent scope/window change. No owner line alone opens G9 |
| G11 | Owner approval for the PC session (Decision B / Gate B2) | **OPEN — not granted** | Explicit owner approval of scope option, placements, session window `W`, caps and reading rules in advance (seat 388 §4 wording, put only after G7/G8/G10-as-implementation PASS). Silence is not approval; one option's approval is not a wider one's |

Adjacent G7 (variant integrated end-to-end, CI-green) and
G10-as-implementation (sealed-hit protocol embodied) likewise remain
OPEN until a B1 build lands (seats 388/496/498 via 582).

## 4. Late-run Batch 46 / 47 status

- **Batch 46** "Solver-build commission" (seats 451–460, ROSTER5):
  DECISION-GATED on Gate B1, GATE-CLOSED-SKIP 2026-12-12, seats
  **uncounted**, late-run eligible. Planned content if licensed
  (record only, not launched): 451 spec freeze (Option 2 A+R1,
  G8/G9/G11 closure criteria), 452–453 solver implementation
  (synthetic inputs only), 454 synthetic planted-fragment recovery
  in CI, 455 negative-control proof, 456 owner-PC benchmark per
  seat-316 protocol, 457 checkpoint/resume + sealed-hit drill,
  458 census assertion wiring, 459 build audit, 460 synthesis
  SOLVER-BUILT / BUILD-BLOCKED + exact Gate B2 session spec.
- **Batch 47** (seats 461–470): DECISION-GATED on Gate B2,
  GATE-CLOSED-SKIP, seats **uncounted**, late-run eligible only on
  the full chain in order: (1) B1 commission → Batch 46 late-runs
  first, solver built, legs CI-green on the exact commit; (2) G9
  benchmark passed as tabled above; (3) G11 exact session approval
  naming the option. A skipped Batch 46 supplies none of these.
- Precedence (ROSTER7 header, closing the seat-585 §4 gap): late
  runs of batches 46–49 and 55–58 pre-empt this roster, keep
  original seat numbers, are not re-rostered, and queue at the next
  batch boundary — a gate opening mid-batch never interrupts an
  in-flight batch. Dependency order overrides arrival order:
  **46 (B1) → 47 (B2)** is a hard chain; B1 opening does not open
  B2, and a generic Gate B / Run A approval does not silently
  launch either batch — each gate re-licenses its batch by name
  only. Neither gate is open, so the queue is empty for B1/B2 and
  nothing pre-empts Batch 68 from this leg.

## 5. Run A+R1 price (one line)

Run A frozen L36 F=169 (tier12=66, distinct=1586, p=2..9 ungated,
~2^31.514 untiled, NOT STARTED); Option 2 A+R1 (R1 L37–40 F_unique
348/346/338/336, whole tier ~2^27.9, R1 only after a completed
Run A null) ≈ 2^31.63, ~+8% over Run A alone — PRICEABLE-ONLY,
solver UNBUILT (seats 443/583, carried verbatim by seat 648).

**No hours until measured rate.** No hours figure exists or is
stated here: converting the exponents above to hours requires the
G9 measured rate, which does not exist (no solver to bench).
Planning-model rates on record (seat 210 §5 / seat 296) are
labelled models, never measurements (seat 316 via 648), and are
not used to derive hours. Only a rate landed via the
B1 → Batch 46 → G9 chain converts price to time, and only for the
scope/variant/thread count it was measured at.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. Gate B1 ABSENT
(solver UNBUILT), Gate B2 ABSENT (G11 OPEN, not granted), G8 OPEN
(spec frozen, exit-code cell 0/2/3/4/5 closed, gate not), G9 OPEN
(unpassable, benchmark UNMEASURED); Batches 46/47 GATE-CLOSED-SKIP,
seats 451–470 uncounted, late-run eligible in hard order 46 → 47,
queue empty today; Run A+R1 priceable-only at ~+8% over Run A, no
hours until a G9 measured rate exists. Weights K 6.4 / P 5.5 /
N 88.1 unchanged, LR = 1.

## Next step (exact)

None from this seat beyond coordinator synthesis (seat 680 gate
table): carry GATE-B1-ABSENT / GATE-B2-ABSENT / GATE-B-NO-GO, keep
Batches 46/47 GATE-CLOSED-SKIP until an owner line naming Gate B1
exists (B1 first; it does not open B2), and put no build, benchmark,
or session ask from this file.
