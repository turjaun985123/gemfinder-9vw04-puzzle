# Seat 691 — Ranking v7 (batch verdicts + named triggers only)

Batch 70, Gem Finder 9vw04. HEAD a8c018f, cumulative 580
agents (Batch 69 README), hits 0, NOT SOLVED. This seat:
candidates checked 0, hits 0. No grind, no run authorised,
nothing committed by this seat. Weights K 6.4 / P 5.5 /
N 88.1 verbatim, LR = 1 — no verdict read here moves them.

Scope: ranking v7 derived ONLY from the batch-60 synthesis
ranking (seat 591, ranking v6) and the batch 62, 64, 65, 66,
68 and 69 README verdicts and the triggers named in them
(batches 61, 63, 67 enter only as the GATE-CLOSED-SKIP
records inside those READMEs). No other source, no new
evidence, no re-estimation. Where a verdict gives no value
delta, the v6 order is held — absence of a trigger is not a
reason to churn a ranking.

## Verdict intake (what each batch changed)

| Batch | Verdict | Ranking effect |
|---|---|---|
| 60 | SYNTHESIS-V6 / GATE-A-UNAPPROVED / GATE-B-NO-GO; ranking v6 (591): breakdown intake > author ask > MITM A+R1 > H2/tail/RunC > T1/T2/T3 (provisional) > mirror > skip-N; Batch 61 GATE-CLOSED-SKIP (no landed breakdown/author material, no detector fired) | Baseline order inherited |
| 62 | T2-PAPER-KILLED: step-0 in-tree only, RBF-signalling inputs 0/2, prior below the 1-3% band; T1/T3 drafts frozen unadopted, prior <1% each, pack ready for T1/T3 only, no lookup run; Batch 63 GATE-CLOSED-SKIP (no adoption line naming T1/T3) | Sole evidence-driven removal since v6: T2 exits the ranking as stated. T-lane narrows to T1/T3; frozen drafts lower acting friction, not rank |
| 64 | CONTROLS-OPEN-CARRIED: controls A/B/C still open, B-route ruling owed, mirror PNG still missing/open, 14 provenance legs open, none closed, none dropped | Mirror residual unchanged; no leg closure promotes or demotes any lane |
| 65 | PRICEABLE-WITH-UNSET-CELLS, carry-unchanged: 0 new artefacts since 588, R1b 311-vs-484 unreconciled, R3 composition still Run C scope blocker, R6 all UNSET, deferred R3/R4 searched 0, no run authorised | MITM / H2 / Run C pricing and gate state exactly as v6; readiness neither gained nor lost |
| 66 | REFRESH-COMPLETE: S2/S5/S4 adoptable as drafted (adoptable != adopted, no run authorised), internal ranking S2 > S5 > S4 > S6 > S3(gated) > S7 > S8 verbatim, S3 gated at n=2, S8 trigger named not fired; Batch 67 GATE-CLOSED-SKIP (no adoption line naming any S-row) | S-pack enters as a provisional paper-only lane (below); no S-row executed, so no value delta against any incumbent |
| 68 | DECISION-PACK-READY: every gate closed by absence of owner/adoption lines (Gate A UNAPPROVED, B1 ABSENT/solver UNBUILT, B2 ABSENT, H2/tail/Run C CLOSED, T1/T3 and S2/S5/S4 unadopted); triggers 58/61 NOT FIRED; 0 detector firings and 0 detector runs since 59, silence unmonitored, not evidence | Gate-opening friction refreshed (one owner line per gate); no gate opened, so no lane promoted |
| 69 | SURFACE-INCONCLUSIVE, delta 0: 0/7 seat-537 legs unblocked, X/video/Reddit legs unrun or carried, breakdown detector 0 firings / 0 runs since 54, INTAKE-NOT-LANDED carried, prize UNMOVED-as-last-measured Batch 51 with recheck still owed, SURFACE-NULL forbidden | Breakdown intake stays rank 1 unlanded; surface absence remains inconclusive, never null, and moves nothing |

## Ranking v7

Order identical to v6 for all incumbents. Two changes only,
both inside the provisional rank 5: T2 exits paper-killed
(Batch 62), and the refreshed S-pack joins that rank as a
second adoption-gated paper lane (Batch 66). No verdict
compares T-lane value against S-lane value, so they share
rank 5 with no T-vs-S order claimed; listing T first follows
the Batch 68 gate-table order only. Mirror and skip-N keep
their v6 numeric ranks — the S insertion is absorbed into
rank 5, not taken from the residuals.

| # | Lane | Type | Gate / state | Named trigger that moves it |
|---|---|---|---|---|
| 1 | Breakdown intake | CONDITIONAL | INTAKE-NOT-LANDED (60, 68, 69); surface INCONCLUSIVE delta 0, not null; breakdown detector 0 firings / 0 runs, silence unmonitored (68, 69) | Breakdown/author material lands verbatim; then capture-before-classification. Detector silence alone never demotes this lane |
| 2 | Author ask bundle-of-3 | CONDITIONAL | Gate A UNAPPROVED, A1-A5 absent (68); decision pack refreshed, late-run Batch 49 eligible | Owner Gate-A line; A1/A2/A3 landing pre-empts via late-run Batch 49 |
| 3 | MITM A+R1 | DIRECT | Gate B closed: B1 ABSENT, solver UNBUILT; B2 ABSENT, G8/G9/G11 OPEN (68); priceable-with-UNSET-cells carry-unchanged, R1b 311-vs-484 unreconciled (65) | Owner B1 line (late-run Batch 46), then B2/G11 + measured benchmark (late-run Batch 47); B1 does not open B2; R1b settlement = coordinator/owner definition ruling (65/642) |
| 4 | H2 hash lane (with tail p=10/p=11, Run C) | DIRECT, decision-gated | Owner lines all ABSENT, H2/tail/Run C CLOSED, p>=12 dead (68); prerequisites A+R1 verdict + measured rate absent; Run C scope still blocked on R3 composition evidence, 365 rows owed (65/643) | Owner H2/p/Run-C line AND both prerequisites; R3 composition evidence landing unblocks Run C scope only |
| 5 | Adoption-gated pre-registration packs (PROVISIONAL): T1/T3, and S-pack S2 > S5 > S4 > S6 > S3(gated) > S7 > S8 | PAPER-ONLY | T1/T3 drafts frozen unadopted, prior <1% each, <=6 lookups each as drafted, T2 paper-killed and exited (62); S2/S5/S4 adoptable as drafted unadopted, S3 gated n=2, S6/S7/S8 carried unrun, S8 trigger not fired (66); adoption is an owner/coordinator decision per row, silence = unadopted (62, 66); Batches 63/67 skipped for want of an adoption line | Owner/coordinator adoption line naming a row (T1/T3 late-run Batch 63; any S-row late-run Batch 67), then execution under the frozen draft; null kills the row as stated, control failure = UNRUN not null (62/617, 66/657). S3 re-enters only on a signature-count event; S8 only on its named trigger. Ranked below gated DIRECT lanes (no value estimate in any verdict) and above residual lanes only on adoptable-draft readiness, the same basis T entered at rank 5 in v6 |
| 6 | Mirror residual | RESIDUAL | Mirror PNG STILL-MISSING/OPEN, not citable as sourced; controls A/B/C CONTROLS-OPEN-CARRIED, B-route ruling owed; 0/7 surface legs unblocked (64, 68, 69); mirror/skip-N precedence to Batch 48 stands (68) | Mirror-parameter trigger fires, mirror PNG lands (parent/owner image bytes or dated unreachable record, 64/635), or control-B route ruling lands; revival bar remains a sourced parameter, not theme |
| 7 | Skip-N | RESIDUAL | Trigger NOT FIRED (68 triggers 58/61 NOT FIRED); no verdict since v6 touches this lane | Sourced-N trigger fires under the frozen definition |

Exited, not re-ranked: S1 (closed in v5, 50/491) and now T2
(paper-killed as pre-registered, 62/613; non-signalling is
not proof no replaced version existed, and revival needs new
material plus a fresh pre-registration, never a post-hoc
re-read — the Batch 62 archive draft stays moot-archived).
Grey and token lanes stay out of the ranking proper exactly
as in v6: no verdict read here fires either revival trigger,
and either re-enters only on its named trigger, at a rank set
then — no placeholder rank is held for them.

## Movement vs v6

- Promotions: none. Demotions: none. Every named trigger in
  batches 62-69 is recorded NOT FIRED, unadopted, carried or
  absent, and Batch 68 records every gate closed by absence
  of an owner line — so no verdict supplies a reason to
  reorder incumbents.
- Sole exit: T2, paper-killed on its own pre-registered
  step-0 rule (62/612-613). This is a lane dying as stated,
  not a demotion of the T-lane: T1/T3 hold rank 5 on frozen
  drafts.
- Sole insertion: the S-pack joins provisional rank 5
  (66 REFRESH-COMPLETE, adoptable as drafted), sharing the
  rank with T1/T3 because no verdict prices one pack against
  the other. Internal S order is verbatim from Batch 66 and
  carries no delta.
- Readiness changes that do NOT move rank: frozen T1/T3
  drafts (62), refreshed S drafts (66), refreshed decision
  pack and owner one-lines (68). All lower the cost of acting
  once a trigger fires; none is itself a trigger.
- Carry-unchanged confirmations that hold rank by explicit
  verdict, not by silence: UNSET/deferred cells (65),
  controls and provenance legs (64), surface legs (69).
  Watch discipline carries unchanged: trigger-only recheck,
  no calendar rounds; prize record is UNMOVED-as-last-
  measured Batch 51 with a parent recheck still owed (69/686)
  — a watch debt, not a ranking input.

## What would re-rank (named triggers only)

1. Breakdown lands verbatim -> rank 1 converts from intake
   to classification; all conditional lanes re-priced.
2. Owner Gate-A line (A1/A2/A3) -> rank 2 activates,
   late-run Batch 49 pre-empts.
3. Owner B1 then B2/G11 lines + measured benchmark -> rank 3
   becomes schedulable with hours; its verdict + measured
   rate are prerequisites that unblock rank 4. R1b definition
   ruling settles pricing scope inside rank 3.
4. Owner H2/p/Run-C line with prerequisites met -> rank 4
   activates; R3 composition evidence alone unblocks Run C
   scope, not its gate.
5. Adoption line naming T1, T3 or an S-row -> that row leaves
   paper-only status and earns (or loses, on a null) a
   value-ranked place; S3 count event or S8 trigger firing
   moves only that row. T2 revival requires new material +
   fresh pre-registration before it can re-enter at any rank.
6. Mirror PNG landing, control-B route ruling, or a grey /
   token / mirror-parameter / generator / skip-N trigger
   firing under its frozen bar -> that lane re-enters or
   rises; theme-only material (LR = 1) moves nothing.

Counts: candidates checked 0, hits 0, NOT SOLVED. Weights
K 6.4 / P 5.5 / N 88.1 verbatim.
