# Seat 591 — Ranking v6 (batch verdicts + named triggers only)

Batch 60, Gem Finder 9vw04. HEAD ae6186f, cumulative 510
agents, hits 0, NOT SOLVED. This seat: candidates checked 0,
hits 0. No grind, no run authorised, nothing committed by
this seat. Weights K 6.4 / P 5.5 / N 88.1 verbatim, LR=1 —
no verdict read here moves them.

Scope: ranking v6 derived ONLY from the batch-50, -51, -53,
-54 and -59 README verdicts and the triggers named in them.
No other source, no new evidence, no re-estimation. Where a
verdict gives no value delta, the v5 order is held — absence
of a trigger is not a reason to churn a ranking.

## Verdict intake (what each batch changed)

| Batch | Verdict | Ranking effect |
|---|---|---|
| 50 | SYNTHESIS-V5 / GATE-A-UNAPPROVED / GATE-B-NO-GO; ranking v5 (491): breakdown intake > author ask bundle-of-3 > MITM A+R1 > H2 > mirror residual > skip-N; S1 exited closed | Baseline order inherited |
| 51 | INTAKE-NOT-LANDED, LR=1; prize UNMOVED (2,020,760 sats, 2 UTXOs, mempool 0); grey / token / skip-N / mirror-parameter / generator triggers all NOT FIRED | No lane promoted; absence expected ("sometime next week" window may not have opened, index lag >=~1.5d) |
| 53 | PRICEABLE-WITH-UNSET-CELLS; most 448 UNSET cells recovered by transcription; named UNSET remain (R6 all, subset/per-family gates, R1b 311-vs-484, R3 composition, D7, seat-211, H2); no run authorised | MITM/deferred pricing readiness up, gate state unchanged; subset tail pricing and Run C scope still blocked |
| 54 | SURFACE-INCONCLUSIVE (delta 0 on reachable surfaces, SURFACE-NULL forbidden, X replies / video / Reddit-native legs unrun); NO TRIGGER FIRED; batches 55-58 GATE-CLOSED-SKIP; new pre-registration candidates T1/T2/T3, none run or authorised | No incumbent moved; T1-T3 enter as unranked-by-value provisionals (below) |
| 59 | DECISION-PACK-READY / ALL GATES CLOSED by absence of owner lines, not by evidence; 80 seats uncounted (46-49, 55-58), every flip path sits in a skipped batch; watch = trigger-only single-seat detectors, no calendar rounds | Friction to open a gate is now one owner line per gate (589 drafts); no gate opened, so no lane promoted |

## Ranking v6

Order identical to v5 for all incumbents; one provisional
insertion (rank 5, T-lane) from batch 54 seat 536.

| # | Lane | Type | Gate / state | Named trigger that moves it |
|---|---|---|---|---|
| 1 | Breakdown intake | CONDITIONAL | INTAKE-NOT-LANDED (51, 54, 59); surface INCONCLUSIVE, not null | Breakdown/author material lands verbatim (incl. parent live-browser @GemfinderOfX leg since status 2131453014422716899); then capture-before-classification, seat-302 taxonomy |
| 2 | Author ask bundle-of-3 | CONDITIONAL | Gate A UNAPPROVED, A1-A5 all absent (59/581); decision pack + copy-paste lines ready (589) | Owner Gate-A line; A1/A2/A3 landing pre-empts via late-run Batch 49 |
| 3 | MITM A+R1 | DIRECT | Gate B closed: B1 ABSENT/NO-GO, solver UNBUILT, G8/G9/G11 OPEN; B2 ABSENT, G11 not granted, benchmark unmeasured (59/582-583); priceable only, Option 2 ~+8% over A, no hours until G9; union counts must not budget Run A p=10/11 (53/525) | Owner B1 line (late-run Batch 46), then B2/G11 + measured benchmark (late-run Batch 47); B1 does not open B2 |
| 4 | H2 hash lane (with tail p=10/p=11, Run C) | DIRECT, decision-gated | Owner lines all ABSENT, batches 55-57 GATE-CLOSED-SKIP, p>=12 dead; prerequisites A+R1 verdict + measured rate both absent (59/584); H2 cells UNSET-unrun (53); Run C scope blocked on R3 composition evidence (53/527) | Owner H2/p/Run-C line AND both prerequisites; R3 composition via 527(a) transcription or 527(b) counts-only CI re-run |
| 5 | T1/T2/T3 pre-registration candidates (PROVISIONAL, new in v6) | PAPER-ONLY | T1 non-HASH160 identity reuse; T2 replaced/mempool-archived spend versions, step-0 paper-kill cheapest; T3 signed-message harvest; none run, none authorised (54/536) | Pre-registration + authorisation; T2 step-0 paper-kill is the cheapest first move in this lane. Ranked below gated DIRECT lanes (no value estimate in any verdict) and above residual lanes only on named cheapness of the paper step |
| 6 | Mirror residual | RESIDUAL | Mirror-parameter trigger NOT FIRED, theme LR=1 (51/508); mirror PNG still an open parent leg (54/537, 59/587); controls CONTROLS-OPEN-CARRIED, A/B/C unrun, B-route ruling owed (59/587) | Mirror-parameter trigger fires, or mirror PNG lands; revival bar per 51/505-506 pattern (sourced parameter, not theme) |
| 7 | Skip-N | RESIDUAL | Trigger NOT FIRED; rainbow vocabulary-only, BSGS no interval, sourced-N definition frozen (51/507) | Sourced-N trigger fires under the frozen definition |

Exited, not re-ranked: S1 (closed in v5, 50/491). Grey and
token lanes stay out of the ranking proper: grey
GREY-DEMOTED-WEAK/NEAR-DEAD, never control-beating, revival
triggers only (50/495), trigger NOT FIRED with revival bar =
sourced axis parameter + control-beating corroboration
(51/505); token trigger NOT FIRED, parameter-vs-theme defined,
token-fork booking convention still owed (51/506). Either
re-enters only on its named trigger, at a rank set then —
no placeholder rank is held for them.

## Movement vs v5

- Promotions: none. Demotions: none. Every named trigger in
  batches 51/54 is recorded NOT FIRED, and batch 59 records
  every gate closed by absence of an owner line, explicitly
  "not by evidence" — so no verdict supplies a reason to
  reorder incumbents.
- Readiness changes that do NOT move rank: MITM/deferred
  pricing (53 recoveries) and gate-opening friction
  (59 decision pack). Both lower the cost of acting once a
  trigger fires; neither is itself a trigger.
- Sole insertion: T1/T2/T3 provisional at rank 5 (54/536),
  pushing mirror residual 5->6 and skip-N 6->7 by insertion
  only, not by demotion on evidence.
- Watch discipline carries into v6 unchanged: trigger-only
  recheck with single-seat detectors, no calendar rounds
  (59/586); prize watch on the batch-51 unmoved record;
  breakdown/surface absence remains INCONCLUSIVE /
  NOT-LANDED, never null (54, 59).

## What would re-rank (named triggers only)

1. Breakdown lands verbatim -> rank 1 converts from intake
   to classification; all conditional lanes re-priced.
2. Owner Gate-A line (A1/A2/A3) -> rank 2 activates,
   late-run Batch 49 pre-empts.
3. Owner B1 then B2/G11 lines + G9 benchmark -> rank 3
   becomes schedulable with hours; its verdict + measured
   rate are prerequisites that unblock rank 4.
4. Owner H2/p/Run-C line with prerequisites met -> rank 4
   activates; without them it stays decision-gated.
5. T2 step-0 paper-kill authorised and run -> T-lane either
   dies on paper or earns a value-ranked place.
6. Grey / token / mirror-parameter / generator / skip-N
   trigger fires under its frozen bar -> that lane re-enters
   or rises; theme-only material (LR=1, flip bars LR>=20/30
   above the statement cap LR<=10, 54/538) moves nothing.

Counts: candidates checked 0, hits 0, NOT SOLVED. Weights
K 6.4 / P 5.5 / N 88.1 verbatim.
