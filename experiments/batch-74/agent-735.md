# Seat 735 — Escalation table per seat-586 §3 (Batch 74)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
HEAD `3853792`, cumulative 620 entering Batch 74 (Batch 73 close).
Weights unchanged verbatim: **K 6.4 / P 5.5 / N 88.1**, LR = 1.
Design/paper only: no detector, sweep, lookup, oracle, or gated
execution was run by this seat; no local build/linter/test/grind,
author contact, shared-file edit, or commit. Counts/hits only;
no candidate/fragment/scalar/key material.

Sources read: `agents/ROSTER8.md` (header: late-run precedence +
pre-emption; Batch 74 section), seat 586
(`experiments/batch-59/agent-586.md`, esp. recommendation §3),
`experiments/batch-73/README.md`. Routing bars are seat 539's,
carried unchanged; this seat only maps detector deltas onto them.

## Principle: a detector delta queues an audit, never a mechanism

Seat 586 §3 lists what reopens work; it does not authorise the
work. Every escalation below lands first on a trigger-audit seat
(601 for Batch 61, 471 for Batch 48, 571 for Batch 58) that may
return GATE-CLOSED-SKIP, or on stop-and-report. The detector seat
itself launches nothing, sizes nothing, and moves no weight.
Escalations queue at the next batch boundary and pre-empt the
roster from there; a delta mid-batch never interrupts an
in-flight batch (ROSTER8 late-run precedence rule). Original
seat numbers are kept; skipped seats stay uncounted until run.

Dependency order overrides batch-number order where they clash:
intake/classification (61) precedes mechanism (48/58) whenever
the delta is unclassified author/breakdown material, even though
48 < 61 numerically; 48 precedes 58 for mirror/skip-N mechanisms
(seat 572 yield rule). Several simultaneous deltas: one primary
by completeness/checkability, the rest queued — never merged,
never parallel (seat 539 bar 4).

## Escalation table (delta != 0 only; silence routes nowhere)

| Detector delta (seat 586 §3) | First action | Route if bar passes | If bar fails / ambiguous |
|---|---|---|---|
| Prize movement or claimed solve (either explorer source disagreeing counts as unconfirmed, not moved) | **Stop-and-report to parent/owner first**, pre-empts everything, no LR, counts/amounts only, sealed-hit rule | Owner/coordinator line decides; no batch is sized by this table | Single-source or stale-crawl disagreement: record UNCONFIRMED, recheck via parent two-source leg; roster does not stop on an artefact, and does not continue past a confirmed move |
| Breakdown/author post landed verbatim, parameter slot filled (seat-302/538 test: quoted + slot-valued + new + authenticated) | Queue **late-run Batch 61** (intake: capture/dedupe vs HINTS.md, classify) at next boundary | Inside 61, seat-609 routing: mirror/skip-N parameter → **late-run 48**; other dead-lane trigger → **late-run 58**; rainbow/BSGS/token/mask/grey parameter with no late-run home → **one bounded pre-emptive batch** instantiated from the Batch 73 skeleton, own authorisation line required | Partial parameter (any element seat-supplied): formalisation only, LR ≤ 2, checking 0, no sweep over missing axes (Batch 73). Theme/repeat/promise: LR = 1, archive/ledger only, no follow-up batch. Snippet-only or unauthenticated: not landed — ledger entry, detector stays armed |
| Parent X leg returns new top-level/reply material | Same as above **iff** verbatim author material; parent leg is flagged/performed by parent, never claimed by a seat | **61** first, then 48/58/pre-emption per classification | Theme-only or duplicate of HINTS.md: ledger, LR = 1, Batch 61 not launched for a repeat. Material reported but not captured verbatim: UNRUN leg stays open, no escalation on a summary |
| Mirror PNG obtained (provenance artefact, not a statement) | Provenance capture/record; test against seat-508 mirror bar (operational parameter: axis/scope/operation/anchor) | Parameter present → **late-run 48** directly (no 61 needed unless an author statement accompanies it, in which case 61 classifies first). 58 does not also launch for the same trigger | Image alone, no operational parameter: provenance leg closed-or-carried in ledger, LR = 1, Batch 48 stays GATE-CLOSED-SKIP. An image is not a parameter by resemblance |
| Video metadata leg unblocked (429 lifted) | **One bounded detector seat** runs that leg; the unblocking itself is not material and escalates nothing | Whatever that leg returns is reclassified through this table from the top | Leg returns delta 0: recorded as leg-run/delta-0 (a real null for that leg, unlike cached-crawl nulls); no batch, SURFACE-INCONCLUSIVE otherwise stands |
| Reddit-native leg run | As video leg: completing a seat-537 gap leg is detector output, not a trigger | New author/breakdown material → **61** path; parameter → 48/58/pre-emption per slot | Delta 0: leg recorded run; silence on other legs unchanged; SURFACE-NULL still forbidden while any seat-537 leg remains unrun |
| Bar-passing separation or hit inside a late run / pre-emptive batch | **Stop-and-report / sealed-hit first**, pre-empts everything remaining | One bounded pre-registered batch sized to the mechanism (ROSTER8), then resume at next unrun batch | Separation below the frozen bar (seat 539 bar 4: corrected p, excess, rate ratio, not single-variant): recorded plainly, trigger consumed, no cap extension, no re-run at a looser bar |

## Fail-closed defaults (apply before any row above)

1. **Ambiguity resolves downward.** Parameter-vs-theme unclear →
   classification (61) at most, never mechanism. Authenticity
   unclear → not landed. Slot value would have to be invented →
   partial, formalisation only.
2. **No double-launch.** One trigger, one route: 61→48 is a
   sequence, not two escalations; 48 and 58 never both launch
   for mirror/skip-N; a Batch 73 skeleton instantiation is the
   pre-emptive batch, not an addition to it.
3. **Second wave goes to Batch 77, not a 61 re-run.** If 61 has
   already run late and new material lands, ROSTER8 Batch 77 is
   the intake; re-running 61 would double-count seats.
4. **Decision gates are untouched.** No delta in this table
   opens Gate A (49), H2 (55), tail (56), Run C (57), B1/B2
   (46/47), or T/S adoption (63/67); each still needs its own
   owner/coordinator line. A BSGS parameter, in particular,
   opens no solver gate (Batch 73 seat 725).
5. **Weights move only on the bar, not on the delta.** Statement
   alone LR ≤ 10 (≤ 2 if partial), below flip bars 20/30;
   theme/silence/promise LR = 1; prize movement takes no LR.
   Detector silence is "no detector fired", never absence.
6. **Staleness does not widen scope.** A late run arriving a
   round or more after its freeze revalidates first (ROSTER8);
   drift beyond a frozen cap kills the row, never extends it.

## Worked ordering (all deltas at one boundary)

Prize confirmed moved → stop-and-report, everything else waits.
Else verbatim breakdown with a skip-N parameter → 61 queues,
classifies, routes to 48; a simultaneous mirror PNG queues
behind 48's audit, not parallel. Else 429 lifted alone → one
detector seat rides the boundary; roster otherwise continues.
Else theme-only post → ledger line, roster continues un-pre-empted.

## Counts

Candidates checked **0**, hits **0**, NOT SOLVED. Detectors run
by this seat: **0**. Escalations triggered: **none** — this is
the table, not a firing. Verdict: **ESCALATION TABLE READY,
fail-closed** — every seat-586 §3 delta routes to stop-and-report,
late-run 61 (then 48/58), a single detector seat, or one bounded
pre-emptive batch from a Batch 73 skeleton, with ambiguity,
partials, themes, and unblocking events all resolving to
ledger/formalisation only. Weights K 6.4 / P 5.5 / N 88.1
verbatim, LR = 1, SURFACE-INCONCLUSIVE stands, SURFACE-NULL
forbidden.
