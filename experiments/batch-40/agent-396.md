# Seat 396 — MITM readiness final gate v4

Sources: `experiments/batch-32/README.md`, `experiments/batch-37/README.md`,
`experiments/batch-39/README.md` (gate definitions cross-checked in
`experiments/batch-39/agent-388.md`, cited by the batch-39 README).
Counts only. **No run authorised by this seat. Candidates checked 0, hits 0,
NOT SOLVED.**

## Verdict

**GATE-B-NO-GO** — design READY / priceable only, solver UNBUILT, owner
approval ungranted (batch-32: MITM-NOT-READY-SOLVER-UNBUILT; batch-37:
TIER-TABLE-FINALISED, no run authorised; batch-39: DECISION-PACK-READY,
Gate B = GATE-B-NO-GO). Nothing since batch-32 has started a real search:
batch-37 finalised pricing (measured, truncated=0), batch-39 refreshed the
decision pack; neither built the solver nor granted approval.

## Run A/B/C status (one line each)

- **Run A:** NOT STARTED, NO-GO — L=36, F=169, p=2..9 ungated (checksum/tail
  gate is a no-op inside Run A; applying one would void the null), design
  READY, compiled `mitm36` solver UNBUILT, owner approval ungranted.
- **Run B:** NOT STARTED, priceable only — tier table finalised in batch-37
  (R1 L40=336 / L39=338 / L38=346 / L37=348, whole R1 tier cheaper than
  Run A; R1b novel L36=311; R2 L41–44=0 empty-by-supply), but sequenced
  after Run A (A hit cancels B; incomplete/mismatch blocks B; completed
  null allows B finalisation only with separate approval) and not
  launchable while the solver is unbuilt.
- **Run C:** NOT STARTED, do not approve today — R3 L35=479 and R4 L34=490
  now measured (batch-37; R3 admission frozen ≤32: 14 admitted / 465
  deferred, tiled ≤35: 218/261; R4 qualifiers=143, lower bound), so Run C
  is priceable, but batch-32's bar stands: at most a conditional decision
  rule, no solver, no measured rate; a modal null would close only the
  searched fragments × declared placements.

## Gates G8 / G9 / G11

| Gate | State | What closes it |
|---|---|---|
| G8 — compiled loop, flag contract, exit codes 0/2/3/4 | **OPEN** — spec frozen, solver UNBUILT; a pure-Python giant loop is FAIL by construction | Build commission delivering the compiled solver honouring/rejecting every flag loudly; until then do not ask the owner to benchmark or approve a non-delivery |
| G9 — benchmark + RSS gate on owner PC | **OPEN** — unpassable today (no solver); batch-32: frozen 2^20 bench too small for a projection-grade rate, bench unit must match planned-total unit, owner must declare session window first | `--bench` measured rate (giant steps untiled / centres tiled) projecting T_upper ≤ W under 4096 MiB, no swap, rate ≥ 100k units/s; projection over window = stop and re-plan as a new declared decision |
| G11 — owner approval for the PC session (Decision B) | **OPEN** — not granted | Explicit owner approval, stated in advance, of scope option, placements, session window W, caps, and reading rules; a green gate table makes the ask exact, it does not grant it |

All three gates open ⇒ the session ask is not yet puttable: build first
(G8), then benchmark (G9), then owner approval (G11) — in that order.

## Option 2 (A + R1) recommendation state

**Recommended, not approved, not started.** Batch-39 seat 388 recommends
Option 2 — Run A + R1 — as the scope when the ask is put: R1 is cheap
(≈+8% over Run A alone, per the batch-37 measured R1 counts), so one
session closes Run A plus the whole R1 tier. The recommendation is
conditional on the gate order above: build commission first, benchmark
second, and the owner's declared window W plus the G9 result decide
whether the session starts. Approving Option 2 would still say nothing
about R1b/R3/R4, tail placements p≥10, or undeclared configurations.
No approval has been given; this seat authorises no run.

## Counts

- Candidates checked: 0
- Hits: 0
- Runs started: 0 (A/B/C all NOT STARTED)
- Gates open of G8/G9/G11: 3/3
