# Seat 807 — Monitored-silence ledger rows (Batch 81)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
HEAD `f02158f` (Batch 80 close), cumulative 640 agents entering
Batch 81. Weights K 6.4 / P 5.5 / N 88.1 verbatim, LR = 1.
Ledger rows only, per seat 736 (`experiments/batch-74/agent-736.md`):
this seat ran no detector, sweep, lookup, or oracle; completed runs
below are parent-reported for 2026-12-12 and are recorded, not
claimed. No shared file edited, no commit. Counts/hits only; no
candidate/fragment/scalar/key material.

## Verdict

**LEDGER-ROWS-ISSUED: 2 MONITORED-SILENCE rows (D-PRIZE, D-XLEG
timeline-scope only); D-BREAKDOWN, D-VIDEO, D-REDDIT UNRUN with no
silence row issued.** Silence asserts "no detector fired" in the
stated scope as of 2026-12-12 and nothing wider; SURFACE-INCONCLUSIVE
stands, SURFACE-NULL forbidden.

## 1. Ledger rows — boundary B81 (2026-12-12)

Append-only rows proposed for the coordinator-written ledger
(seat 736 §3); until that file exists they live here verbatim.
Run times are recorded at the precision supplied (date only);
no time is back-filled from the boundary (seat 736 §3).

| Field | Row 1 | Row 2 |
|---|---|---|
| `boundary_id` | `B81` | `B81` |
| `boundary_time_utc` | 2026-12-12 (time not supplied) | 2026-12-12 (time not supplied) |
| `head` / `cumulative` | `f02158f` / 640 entering Batch 81 | `f02158f` / 640 entering Batch 81 |
| `detector_id` | `D-PRIZE` | `D-XLEG` |
| `due` | `OWED-SINCE-B69` (seat 686 attempt discharged nothing) — discharged by this run | trigger-only; parent leg |
| `owner` | parent (explorer fetch, flagged never claimed by a seat) | parent (X leg, flagged never claimed by a seat) |
| `run_status` | `RAN` | `RAN` (partial scope, see below) |
| `run_time_utc` | 2026-12-12 (date precision only) | 2026-12-12 (date precision only) |
| `instrument_scope` | prize address checked on two independent explorers; counts only, vs Batch 51 baseline (2,020,760 sats, 2 UTXOs, 4 txs, mempool 0) | author X timeline posts only; **replies excluded — login-walled, 0 replies viewed** |
| `capability_check` | two-source agreement: either explorer would show a spend/dust move; disagreement would have read SUSPECTED, not averaged (seat 732) | timeline rendered and readable, so a new timeline post would have been seen; instrument is blind to replies, which are outside this row's scope |
| `delta` | `0` | `0` (timeline scope only) |
| `silence_class` | `MONITORED-SILENCE` | `MONITORED-SILENCE` (timeline scope only; replies unmonitored, §2) |
| `evidence` | parent-reported completed two-source run, 2026-12-12; outcome record is seat 802's, not this seat's | parent-reported completed timeline run, 2026-12-12; outcome record is seat 804's, not this seat's |
| `next_trigger` | none — trigger-only (next boundary starts unmonitored, rule 7) | none — trigger-only; replies remain owed as a parent leg until a capable run lands |
| `escalation` | `none` (delta 0) | `none` (delta 0 in scope) |

Licensed quotations (seat 736 §5 template):
- `D-PRIZE`: no detector fired; silence `MONITORED-SILENCE`;
  last capable run 2026-12-12, two-source scope; next trigger
  trigger-only. Licensed phrasing is "unmoved as measured
  2026-12-12 (two-source)", never bare "still unmoved".
- `D-XLEG`: no detector fired; silence `MONITORED-SILENCE` for
  timeline posts as of 2026-12-12; replies not covered by this row;
  next trigger trigger-only. Never "author silent".

## 2. UNRUN detectors — no silence row issued

Per this seat's tasking, unrun detectors receive **no silence row**:
no `silence_class` is assigned to them here, and nothing below is
evidence of absence. They are accounted for so the boundary is not
mistaken for full coverage; each remains "no detector fired" in the
plain sense only, delta `UNESTABLISHED`, due-ness undischarged.

| detector | run_status | delta | silence row | state / next trigger |
|---|---|---|---|---|
| `D-BREAKDOWN` | `NOT-RUN` | `UNESTABLISHED` | none issued | search UNRUN; milestone floor ~2026-12-16 (window open + ≥~1.5-day index lag, seats 586/733) not reached on 2026-12-12; last run Batch 54, blind to unindexed posts |
| `D-VIDEO` | `NOT-RUN` | `UNESTABLISHED` | none issued | UNRUN; 429-not-lifted state carried from Batch 73 record; next: 429 lifted |
| `D-REDDIT` | `NOT-RUN` | `UNESTABLISHED` | none issued | UNRUN; index-blindness carried (a search-index null would be null-by-construction); next: Reddit-native parent leg |
| `D-XLEG` replies sub-leg | `NOT-RUN` | `UNESTABLISHED` | none issued | replies login-walled in today's run, 0 viewed; the timeline row in §1 does not cover them (rule 4) |

Note on format tension, recorded not resolved: seat 736 §7(a)
asks for one row per census detector per boundary with no blank
`silence_class`. This seat's tasking forbids silence rows for
unrun detectors, so §2 accounts for them outside the silence
columns instead. If the coordinator prefers strict §7(a), the
superseding-row route (seat 736 §3) can re-row §2 as
`UNMONITORED-SILENCE` / `UNRUN-NOT-NULL` without editing this file's
history; either way their class cannot exceed unmonitored.

Per-boundary summary (counts only, descriptive bookkeeping, never
evidence): detectors 5 · runs completed 2 (1 full-scope, 1
partial-scope) · firings 0 · monitored-silent 2 (1 timeline-scope
only) · unrun with no silence row 3 (+1 replies sub-leg).

## 3. The 9 anti-upgrade rules, applied (seat 736 §5)

1. **Restatements add rows, not observations.** Today's two rows
   rest on two runs completed 2026-12-12, not on the Batch 51
   prize measurement or any prior X record; prior records are cited
   as baseline/history only, with their dates visible.
2. **Age is staleness, not confidence.** Prize phrasing is dated
   ("as measured 2026-12-12"); the ~30-batch gap since Batch 51
   raised nothing, and elapsed time from today will raise nothing.
3. **Failed ≠ null.** Seat 686's `ATTEMPTED-UNRUN` prize attempt
   kept `D-PRIZE` owed until today's completed run discharged it;
   the three UNRUN detectors in §2 discharge no due-ness.
4. **Blind ≠ silent.** The X row monitors timeline posts only;
   login-walled replies are excluded from its scope and get no
   silence row. Reddit index-blindness likewise blocks any null.
5. **Requested ≠ returned.** Both runs are recorded as
   parent-reported completions with outcome records owned by seats
   802/804; this seat claims neither run. Any parent leg not
   reported completed today (mirror PNG, promise screenshot,
   row 12) is not rowed as returned.
6. **Skip ≠ check.** No detector is credited for Batches 75–79
   GATE-CLOSED-SKIP boundaries; those boundaries remain
   unmonitored in substance (seat 736 §6 reconstruction stands).
7. **Monitored silence expires.** Both §1 rows cover 2026-12-12
   and their stated scopes only. The next boundary starts
   unmonitored unless a detector re-runs or a protocol validity
   window is cited; none is cited here.
8. **No retroactive monitoring.** Nothing here back-fills Batches
   51–80 as monitored; seat 736's `RECONSTRUCTED` B73-close rows
   (0 monitored, 5 unmonitored/unrun/blind) stand unamended.
9. **Weights untouched by silence.** Both monitored rows are
   LR = 1; K 6.4 / P 5.5 / N 88.1 verbatim. SURFACE-NULL stays
   forbidden while seat-537 legs are unrun, however many monitored
   rows accumulate elsewhere.

Forbidden phrasings checked absent as claims: "still unmoved",
"author silent", "no breakdown exists", "surface clear" — each
appears above only as a forbidden example, never asserted.

## Counts

Candidates checked **0**, hits **0**, NOT SOLVED. Detector runs by
this seat: **0**. Firings: **0**. Ledger rows issued: **2**
`MONITORED-SILENCE` (D-PRIZE full scope; D-XLEG timeline scope
only), both 2026-12-12, parent-reported. UNRUN with no silence row:
**3** detectors (D-BREAKDOWN, D-VIDEO, D-REDDIT) + D-XLEG replies
sub-leg. Weights K 6.4 / P 5.5 / N 88.1 verbatim, LR = 1;
SURFACE-INCONCLUSIVE stands, SURFACE-NULL forbidden.
