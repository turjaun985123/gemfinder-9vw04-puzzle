# Seat 791 — Ranking v8 (batch verdicts + named triggers only)

Batch 80, Gem Finder 9vw04. HEAD 9005ad6, cumulative 630
agents (Batch 74 README), hits 0, NOT SOLVED. This seat:
candidates checked 0, hits 0. Paper only: no mechanism,
lookup, oracle, detector or gated execution, nothing
committed by this seat. Weights K 6.4 / P 5.5 / N 88.1
verbatim, LR = 1 — no verdict read here moves them.

Scope: ranking v8 derived ONLY from the ranking v7 (seat
691, Batch 70), the Batch 71-74 README verdicts and the
triggers named in them, and the Batch 74 gate audit
recording Batches 75-79 GATE-CLOSED-SKIP. No other source,
no new evidence, no re-estimation. Where a verdict gives
no value delta, the v7 order is held — design-readiness
lowers acting friction, it is not itself a trigger (the
v7 rule, re-applied).

## Verdict intake (what each batch changed)

| Batch | Verdict | Ranking effect |
|---|---|---|
| 70 | Ranking v7 (691): breakdown intake > author ask > MITM A+R1 > H2/tail/RunC > T1/T3 + S-pack (provisional, shared) > mirror > skip-N; T2 exited paper-killed; grey/token out, re-enter only on named trigger | Baseline order inherited |
| 71 | CONTROLS-DESIGN-READY / CONTROLS-OPEN-CARRIED stands: control C EXECUTION-READY coordinator-only (no ruling needed, 0 observed); control A DESIGN-FROZEN, decoupling from B-route recommended only, coordinator line still required; control B NOT EXECUTION-READY, blocker is the B-route ruling (0 ruling lines since seat 633, silence selects none); run-book and one-line options draft-ready; execution in Batch 76 coordinator/ruling-gated, nothing authorised | Readiness only. No control ran, so no lane promoted or demoted; mirror residual unchanged (its control-B trigger is the ruling, which has not landed). Controls closure would be a readiness flip, not a puzzle flip (ROSTER8 header), so it holds no rank of its own |
| 72 | POST-READY-DRAFT, publication gate (Gate A) CLOSED: draft post text, parameter request list, venue/timing options, reply-intake design, risk/cost bounds, owner one-lines and fallback annex all draft-ready; nothing published, no author contact; publication is a Gate A decision, neither discharged by nor a substitute for A1/A2, and ≠ A1-A5 (two separately recorded lines if both); A4-shaped sequencing recommended (decide after the author's breakdown window); Gate A UNAPPROVED, A1-A5 absent, breakdown INTAKE-NOT-LANDED carried | The post draft is absorbed into rank 2 as a second, separately-gated Gate A instrument — it does not create a new rank, split rank 2, or outrank breakdown intake: no verdict prices post-vs-ask, and the draft's own audit caps it as a flip instrument at best (LR ceilings below flip bars). Acting friction for rank 2 falls; rank does not move |
| 73 | SKELETONS-READY, none instantiated: five slot shapes defined (mirror, skip-N, rainbow-table, BSGS, token/mask), NONE LANDED; mirror skeleton is the pre-registration inside late-run Batch 48, not a parallel batch; rainbow NOT PRICEABLE TODAY and dominance-checked fail-closed; a BSGS parameter opens no gate and an MITM B1 line does not cover a BSGS variant; token/mask sub-slots author-quote-only; dead-lane screen PASS-WITH-BOUNDARIES; instantiation requires a landed parameter (quoted + slot-valued + new + authenticated) plus its own authorisation line | Mirror/skip-N skeletons lower friction inside ranks 6/7 without moving them. Rainbow, BSGS and token/mask skeletons create no rank: like grey/token in v7, each re-enters only on a landed parameter, at a rank set then — no placeholder rank is held. BSGS readiness does not promote or substitute for MITM rank 3 (separate gate, per verdict) |
| 74 | PROTOCOL-READY, SURFACE-INCONCLUSIVE stands, SURFACE-NULL still forbidden: 5-detector census/protocol/cost cap landed as design; detector runs 0, firings 0, all silence to date unmonitored; D1 prize two-source recheck OVERDUE (only detector whose launch condition is already met; last measured Batch 51, recheck owed since seat 686, parent fetch flagged not performed); D2 breakdown timing-blocked, D3 parent X leg owner-blocked, D4 video instrument-blocked UNRUN, D5 Reddit trigger-blocked; escalation fail-closed, no delta opens any gate | Rank 1's watch is now protocolised but unrun: monitored silence does not yet exist, so nothing demotes breakdown intake, and protocol-readiness does not promote it. Prize recheck remains a watch debt owed via parent, not a ranking input (as in v7) |
| 75-79 | GATE-CLOSED-SKIP ×5 (Batch 74 gate audit, seats uncounted, late-run eligible): 75 T/S staleness (no adoption line/late run/drift since Batch 66/68, drafts stand); 76 controls execution (no coordinator line for C, no B-route ruling); 77 second-wave intake (Batch 61 not run late, no new material landed); 78 UNSET/provenance (no new artefacts since Batch 65/64, carry-unchanged stands); 79 decision-pack refresh (no state change since Batch 68, Batch 68 pack stands into seat 798). Skipped gated batches now 16, seats uncounted 160, cumulative stays 630 | Five explicit confirmations that no trigger fired and no gate opened. Rank 5 (T/S unadopted), ranks 3/4 pricing (UNSET carry-unchanged) and rank 1 (no second-wave material) hold by verdict, not by silence. No lane exits, none enters |

## Ranking v8

Order identical to v7, lane for lane. Round 8's four run
batches were all LEDGER/design or TRIGGER-WATCH design
with no flip path (ROSTER8 header), and the five gated
batches all skipped closed — so by construction no verdict
supplies a value delta. The only changes are annotations
inside existing ranks: rank 2 gains the post draft as a
separately-gated instrument, ranks 6/7 gain ready
skeletons, rank 1 gains a ready detector protocol, and
the controls state gains execution-ready/design-frozen
detail without gaining a rank.

| # | Lane | Type | Gate / state | Named trigger that moves it |
|---|---|---|---|---|
| 1 | Breakdown intake | CONDITIONAL | INTAKE-NOT-LANDED (72, 74); SURFACE-INCONCLUSIVE, SURFACE-NULL forbidden; detector protocol READY but runs 0 / firings 0, silence unmonitored, D2 timing-blocked (74); second-wave Batch 77 GATE-CLOSED-SKIP, Batch 61 not run late (74 audit) | Breakdown/author material lands verbatim (late-run Batch 61 first-wave; Batch 77 only after 61 has run late and further material lands); then capture-before-classification. Detector silence — monitored or not — never demotes this lane |
| 2 | Author ask bundle-of-3, plus breakdown-post draft as separately-gated Gate A instrument | CONDITIONAL | Gate A UNAPPROVED, A1-A5 absent (72); POST-READY-DRAFT, publication gate CLOSED, draft ≠ approved ≠ posted, silence selects nothing; post publication neither discharges nor substitutes for A1/A2 and is ≠ A1-A5 — two separately recorded lines if both (72); A4-shaped sequencing recommended | Owner Gate-A line for the ask (A1/A2/A3 landing pre-empts via late-run Batch 49), and/or a separate owner approve-to-post line naming exact frozen text, venue and timing vs window+lag. Neither line implies the other |
| 3 | MITM A+R1 | DIRECT | Gate B closed as in v7 (B1 ABSENT/solver UNBUILT, B2 ABSENT); UNSET/deferred carry-unchanged re-confirmed by Batch 78 GATE-CLOSED-SKIP (no new artefacts since Batch 65/64); BSGS skeleton ready but opens no gate and is not covered by an MITM B1 line (73) | Owner B1 line (late-run Batch 46), then B2/G11 + measured benchmark (late-run Batch 47); B1 does not open B2; R1b settlement = coordinator/owner definition ruling |
| 4 | H2 hash lane (with tail p=10/p=11, Run C) | DIRECT, decision-gated | Owner lines all ABSENT, H2/tail/Run C CLOSED, p>=12 dead, prerequisites absent — all as v7; no Round 8 verdict touches this lane except Batch 78/79 skips confirming no state change | Owner H2/p/Run-C line AND both prerequisites (A+R1 verdict + measured rate); R3 composition evidence alone unblocks Run C scope, not its gate |
| 5 | Adoption-gated pre-registration packs (PROVISIONAL): T1/T3, and S-pack S2 > S5 > S4 > S6 > S3(gated) > S7 > S8 | PAPER-ONLY | As v7 (T2 paper-killed and exited; S2/S5/S4 adoptable as drafted unadopted; S3 gated; S8 trigger not fired), re-confirmed by Batch 75 GATE-CLOSED-SKIP: no adoption line, late run or archive-drift report since Batch 66/68, drafts stand; staleness revalidation owed if 63/67 run in Round 9 or later (ROSTER8 late-run rule) | Owner/coordinator adoption line naming a row (T1/T3 late-run Batch 63; any S-row late-run Batch 67), then execution under the frozen draft after any owed staleness revalidation; null kills the row as stated, control failure = UNRUN not null. S3 re-enters only on a signature-count event; S8 only on its named trigger; T2 revival needs new material + fresh pre-registration |
| 6 | Mirror residual | RESIDUAL | Mirror PNG STILL-MISSING/OPEN (74 parent legs); mirror skeleton READY as the pre-registration inside late-run Batch 48, none instantiated, no parameter landed (73); controls CONTROLS-OPEN-CARRIED with C execution-ready / A design-frozen / B ruling-blocked, Batch 76 execution GATE-CLOSED-SKIP (71, 74 audit); mirror/skip-N precedence to Batch 48 stands | Mirror parameter lands (quoted + slot-valued + new + authenticated) instantiating the Batch 48 skeleton, mirror PNG lands via parent/owner, or the control-B route ruling lands. Theme-only material (LR = 1) moves nothing; controls closure alone is readiness, not a rank change |
| 7 | Skip-N | RESIDUAL | Trigger NOT FIRED as in v7; skip-N skeleton ready unfilled, tuple-level dedupe gate fail-closed, no parameter landed (73) | Sourced-N parameter lands under the frozen definition, instantiating the skeleton under its own authorisation line |

Exited, not re-ranked: S1 and T2, as in v7 — no Round 8
verdict revives either. Grey, token/mask, rainbow-table
and BSGS lanes stay out of the ranking proper: Batch 73
readied skeletons for the latter three without any
parameter landing, and skeleton-readiness is not a value
estimate, so each re-enters only on its named landed-
parameter trigger, at a rank set then. Controls execution
likewise holds no rank: Batch 71 readied the design and
Batch 76 skipped closed, and closure would flip readiness
only, not the puzzle state.

## Movement vs v7

- Promotions: none. Demotions: none. Exits: none.
  Insertions: none. Every named trigger in Batches 71-74
  is recorded not landed, not fired, unrun or closed, and
  the Batch 74 audit records all five gated batches
  (75-79) closed on the record — 16 skipped gated batches,
  160 seats uncounted, cumulative 630.
- Readiness changes that do NOT move rank (v7 rule
  re-applied four times): controls design ready with C
  execution-ready (71), post draft ready (72), mechanism
  skeletons ready (73), detector protocol ready (74).
  Each lowers the cost of acting once its trigger fires;
  none is itself a trigger, and each verdict says so in
  its own terms (draft ≠ approved, skeleton ≠ instantiated,
  protocol ≠ run, design ≠ executed).
- Carry-unchanged confirmations that hold rank by explicit
  verdict, not by silence: T/S drafts stand (75 skip),
  controls still open (76 skip), no intake material (77
  skip), UNSET cells carry-unchanged (78 skip), Batch 68
  decision pack stands (79 skip).
- Watch debt carried, not a ranking input: prize two-source
  recheck OVERDUE, owed via parent since seat 686, launch
  condition already met (74/D1); bundled parent legs (X
  replies, mirror PNG, promise screenshot, row12) due at
  the 74→75 boundary and still open on this record.

## What would re-rank (named triggers only)

1. Breakdown lands verbatim -> rank 1 converts from intake
   to classification (late-run Batch 61; Batch 77 only
   thereafter); all conditional lanes re-priced. A detector
   delta != 0 escalates fail-closed per Batch 74 — it
   queues audit/stop-and-report, never a mechanism directly,
   and opens no gate.
2. Owner Gate-A ask line (A1/A2/A3) -> rank 2 ask activates,
   late-run Batch 49 pre-empts. Owner approve-to-post line
   -> rank 2 post instrument activates separately; reply
   intake then runs under the Batch 72 design, authenticated
   author replies only.
3. Owner B1 then B2/G11 lines + measured benchmark -> rank 3
   becomes schedulable with hours; its verdict + measured
   rate unblock rank 4's prerequisites. R1b definition
   ruling settles pricing scope inside rank 3.
4. Owner H2/p/Run-C line with prerequisites met -> rank 4
   activates; R3 composition evidence alone unblocks Run C
   scope, not its gate.
5. Adoption line naming T1, T3 or an S-row -> that row
   leaves paper-only status (after staleness revalidation
   if run in Round 9+) and earns or loses a value-ranked
   place; S3 count event or S8 trigger moves only that row.
6. Coordinator line for control C (and/or B-route ruling
   for A/B) -> Batch 76 late-runs; closure flips readiness
   only and re-ranks nothing by itself, but a control
   failure re-prices trust in every gate it guards.
7. A landed parameter for mirror / skip-N / rainbow / BSGS
   / token-mask (quoted + slot-valued + new + authenticated)
   -> its Batch 73 skeleton instantiates as one bounded
   pre-registered batch (mirror/skip-N via late-run Batch 48
   precedence, 48 before 58); rainbow/BSGS/token enter the
   ranking at a rank set then. Grey/generator revival
   likewise only on its frozen bar. Theme-only material
   (LR = 1) moves nothing.

Counts: candidates checked 0, hits 0, NOT SOLVED. Weights
K 6.4 / P 5.5 / N 88.1 verbatim.
