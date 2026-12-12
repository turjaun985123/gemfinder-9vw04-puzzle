# Seat 584 — H2 + tail + Run C gate states (Batch 59, ROSTER6)

HEAD `a1192f8`. Cumulative 500 ran, candidates checked 0, hits 0,
NOT SOLVED. Counts/hits only; no grind, no run authorised, no
checker/solver built by this seat. Weights K 6.4 / P 5.5 / N 88.1
verbatim, no movement.

Sources: batch-45 README (seats 445 H2, 446 tail, 447 Run C),
batch-53 README (UNSET carry), batch-54 README (gated batches
55-58 GATE-CLOSED-SKIP), `agents/ROSTER6.md` (Batches 55-57
gate lines, seat 584 line).

## Gate table — owner line present/absent

| Gate | Owner line | State | Batch |
|---|---|---|---|
| H2 hash-lane execution | **ABSENT** — no owner H2 line on record (ROSTER6 Batch 55 header; batch-54 README: "no owner H2/p/Run-C lines") | PRICEABLE-ONLY design (445), execution decision-gated, not run, no checker written | 55 GATE-CLOSED-SKIP, seats 541-550 uncounted, late-run eligible |
| Tail p=10 | **ABSENT** — no owner p line (ROSTER6 Batch 56 header) | ADMISSIBLE priced row, expected 2^28.667 at F=169, not inside frozen Run A; admissible is not approved (446) | 56 GATE-CLOSED-SKIP (shared with p=11), seats 551-560 uncounted, late-run eligible |
| Tail p=11 | **ABSENT** — no owner line explicitly naming p=11 (446: owner's decision, explicitly, naming p=11; no such decision/evidence on record) | DECLARED-DECISION only; one passer ~1.24x Run A; gate-record-only until owner decision + itemised evidence exist | 56 GATE-CLOSED-SKIP as above |
| Tail p>=12 | n/a — not an owner-line gate | DEAD at family scale, not deferred, not re-spent; triggers T1/T2/T3 named (446) route to Batch 58, never Batch 56 | — |
| Run C deferred-tier session | **ABSENT** — no owner scope line (ROSTER6 Batch 57 header; G11 session approval OPEN — not granted, 447) | PRICEABLE-ONLY decision brief (447), NOT authorised today; only band-fitting purchase is an R3 subset; whole R3 ~46x Run A, R4 qualifiers ~889x Run A | 57 GATE-CLOSED-SKIP, seats 561-570 uncounted, late-run eligible |

No gate above is opened by this seat, by Batch 59 launching, by
H1's null, or by an A+R1 approval (447: an A+R1 approval covers
no Run C scope; 445: H2 not authorised by design or H1 null).

## Prerequisites per gate (named, none met)

### H2 (445 design, frozen)
- Explicit owner/coordinator decision naming H2 execution.
- Seat-445 design/caps frozen, not re-spent: MIRROR/POST/PREFIX
  cells, caps 20,000 real + 20,000 control + 100,000 enum,
  controls mandatory.
- Phase-0 census before oracle contact (cell counts asserted,
  cap-fit verdict); completeness needs new_real_total <=20,000
  and truncated=0 in every real cell.
- No A+R1 verdict prerequisite: H2 is sequenced before Run B's
  R1 MITM if the gate opens (445, <=40,000 checks must not wait
  behind a 2^32-class session) — but that sequencing is not an
  approval.
- Batch-53 carry: H2 cells UNSET (unrun, decision-gated) — an
  inventory absence, not a zero.

### Tail p=10 / p=11 (446; ROSTER6 seat 551)
- A+R1 verdict on record first (a hit pre-empts instead).
  Current: Run A PRICEABLE-ONLY, NOT STARTED, solver UNBUILT,
  Gate B NO-GO (batch-45 README) — so no A+R1 verdict exists.
- Owner line naming the one p (p=10 or p=11); the other p not
  run, p>=12 excluded as dead.
- p=11 additionally: declared-decision evidence itemised
  (446 four-part bar incl. scope sentence); admissible (p=10)
  is not approved, and p=10 approval does not carry p=11.
- Measured-rate benchmark for the named row vs Run A before
  session start (ROSTER6 seat 556), session length owner-visible.
- Batch-53 carry: union gate-passers must not budget Run A
  p=10/11 (seat 525); subset/per-family gate cells UNSET.

### Run C (447; ROSTER6 seat 561)
- A+R1 verdict on record — absent as above. Sequencing (447):
  solver build, then A+R1, only after A+R1 completes null
  (hit cancels Run C) is Run C re-priced and put to owner.
- Measured rate: G9 benchmark on owner PC — absent (no solver
  to benchmark, G8/G9 open; all figures are session-cost
  exponents, not hours).
- Owner line naming exact scope, R3-subset and R4 as separate
  decisions, never bundled under one band claim; whole-R3 /
  all-qualifier R4 need a separate band-cap raise decision.
- R3 composition evidence settled or scope excludes the
  unsettled part: batch-53 seat 527 definition settled (365
  partition governs R3 cut) but composition unpublished,
  transcription/counts re-run still owed — carried as Run C
  scope blocker. R4 qualifiers 143 is a floor, never expect.

## Batches 55-57 GATE-CLOSED-SKIP record

Recorded in ROSTER6 headers and batch-54 README: gated batches
55-58 GATE-CLOSED-SKIP (no owner H2/p/Run-C lines, no A+R1
verdict, no named trigger; seats 541-580 uncounted, late-run
eligible). This seat covers 55 (H2), 56 (tail), 57 (Run C);
58 is trigger-gated (seat 539 NO TRIGGER FIRED), outside this
seat's scope. Skipped seats are not counted toward cumulative
500 and may run late, keeping original seat numbers, only if
their gate opens by name.

## Verdict

**ALL THREE GATES CLOSED — owner lines ABSENT for H2, tail
p=10, tail p=11, and Run C; prerequisites A+R1 verdict and
measured rate both absent (solver UNBUILT, Gate B NO-GO).**
Batches 55-57 correctly GATE-CLOSED-SKIP, seats 541-570
uncounted, late-run eligible. Candidates 0, hits 0, NOT SOLVED.
This seat authorises nothing and asks the owner nothing;
owner one-line options are seat 589's draft.
