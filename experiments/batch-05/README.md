# Batch 05 — Shanks / BSGS

**Actual agents ran: 10/10 (cumulative 50/100). Candidates checked: 0. Hits: 0. NOT SOLVED.**

New author hint landed during this batch (2026-12-11, commit 00d8d7f,
CI 48819683764 GREEN): grey numbers are a MAP (selection+order), not
shift instructions. Batches 06-10 re-aimed at grey-map reading;
roster updated, total seats stay 100. Grey-as-Caesar lines killed.

## Coordinator synthesis

- BSGS feasible only as last step: residual <=2^64 classic (RAM),
  <=2^80 kangaroo. Needs ~176-192 bits of scalar constraint;
  token gives 48.7. No interval published or derived. Kangaroo >
  BSGS if unblocked; pre-registered rule W<=2^90 run, >2^110 don't.
- Alternative Shanks (Tonelli/SQUFOF/class group): dead; author
  disambiguated BSGS himself.
- Digit stream generator: no deterministic step/LCG/recurrence fits
  (best 15-18% = overfit chance). Anti-persistent, locally balanced,
  shuffle-bag/rejection/low-discrepancy flavour. Sharpest anomalies:
  step 0 absent, +1 nearly absent (6 vs -1:28), P-arc {0,1,6,7,8},
  mod-10 phase 2 zero-heavy.
- Grid digits as BSGS endpoints: dead (intervals tiny-anchored or
  infeasibly wide).
- Pre-registered CI lists added: agent-048 trivial scalars
  (~2-2.5k), agent-049 brainwallet v2 (751 rows; v1+v2=1343).
- WIF bookkeeping exact: K=bottom 44.07% scalars; chars 46-51
  checksum-owned; union-BSGS over token intervals infeasible
  (~2^99.7 best case).
