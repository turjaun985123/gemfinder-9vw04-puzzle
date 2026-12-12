# Batch 74 — Boundary-detector protocol design (seats 731-740)

Verdict: **PROTOCOL-READY — SURFACE-INCONCLUSIVE stands, SURFACE-NULL
still forbidden, NOT SOLVED.** Actual 10/10 ran; cumulative **630
agents**; candidates checked 0; hits 0. Design/paper only: no detector
run, no sweep. Weights K 6.4 / P 5.5 / N 88.1 verbatim, LR = 1.
Seat 740 was sibling-conditional; this README reconciles all ten
landed files — every deliverable landed as rostered, PROTOCOL-READY
asserted unqualified **as protocol**. Designing a detector runs
nothing: detector runs/firings remain 0, all silence to date
unmonitored.

## Protocol landed

- 731 Census: 5 detectors. D1 prize two-source recheck OVERDUE — only
  detector whose launch condition is already met (last measured Batch
  51; rechecks since Batch 61 = 0; seat 686 search = UNRUN). D2
  breakdown/index timing-blocked; D3 parent X leg owner-blocked
  (REPLIES-NOT-RUN, 0 viewed); D4 video 429 instrument-blocked UNRUN;
  D5 Reddit trigger-blocked, index-blind.
- 732 Prize protocol: baseline frozen (2,020,760 sats, 2 UTXOs, 4 txs,
  mempool 0, Batch 51); two independent explorers, field-by-field
  agreement, freshness floor; search-index route retired; MOVED (any
  delta, dust included) = stop-and-report first; disagreement =
  SUSPECTED, never averaged; only fresh two-source UNMOVED discharges
  the recheck owed since seat 686. Parent fetch flagged, not performed.
- 733 Breakdown protocol: no run before ~2026-12-16 (window open +
  ≥~1.5-day lag); silence first meaningful ~2026-12-22 narrow /
  ~2026-12-27 loose, recorded under named reading; ≤1 search seat per
  boundary + spacing floor; frozen query set; silence = "no detector
  fired", never evidence of absence; sunset re-justification at
  Batch 79/80 points.
- 734 Parent-leg protocol: four legs OPEN (X replies, mirror PNG
  STILL-MISSING, promise screenshot PARTIAL, row12 GLOSS-ONLY);
  verbatim request template, outcome codes LANDED/…/NOT-RUN/WAIVED,
  never-claimed rules; capture-before-classification.
- 735 Escalation table fail-closed: delta queues a trigger-audit seat
  or stop-and-report, never a mechanism directly; 61 before 48/58,
  48 before 58; ambiguity resolves downward; no delta opens any gate.
- 736 Monitored-silence ledger format: append-only row per detector
  per boundary; MONITORED-SILENCE only for completed delta-0 runs with
  scope/time/capability; 9 anti-upgrade rules; entering state: 5
  detectors, 0 runs, 0 firings, 0 monitored-silent.
- 737 Cost cap: ≤4 detector-execution seats/round globally, ≤1 per
  boundary, ≤2 per detector, no banking; COORD legs at 0; cap never
  blocks a firing; silence ratchet + round-end expiry.
- 738 Failure modes: FIRED / RUN-NULL / UNRUN only; UNRUN delta field
  blank, never 0; valid null needs all five conditions; 8 modes
  catalogued UNRUN with subreason codes.
- 739 Boundary checklist: a batch boundary is not a date; breakdown
  search milestone-capped (2026-12-16/22/27, ≤3 seats in December);
  prize rides every boundary from a dated 74→75 request onward
  (parent fetch); parent legs bundled once at 74→75; video/Reddit
  default none.
- 740 Synthesis (sibling-conditional, reconciled above).

## Gate audit Batches 75-79 (coordinator, at Batch 74 close)

All five are gated and every gate is closed on the record; each is
recorded **GATE-CLOSED-SKIP**, seats uncounted, late-run eligible:

- Batch 75 (741-750) T/S staleness audit: no adoption line, late run,
  or archive-drift report since Batch 66/68. Drafts stand.
- Batch 76 (751-760) controls execution: no coordinator line for
  control C and no B-route ruling on record. Owner approval on record
  covers normal batch integration, not planted-failure scratch pushes
  to the public repo; fail-closed. C-only execution awaits a
  coordinator/owner line (seat 709 draft).
- Batch 77 (761-770) second-wave intake: Batch 61 has not run late and
  no new breakdown/author material has landed.
- Batch 78 (771-780) UNSET/provenance: no late-run outputs, detector/
  intake material, or other new artefacts since Batch 65/64 that touch
  UNSET cells; carry-unchanged stands.
- Batch 79 (781-790) decision-pack refresh: no owner line, detector
  delta, late run, T/S outcome, controls verdict, or post-draft
  decision since Batch 68 (Batch 72 draft-ready is design state, no
  decision); Batch 68 pack stands, carried into Batch 80 seat 798.

Skipped gated batches now 16, seats uncounted 160. Cumulative stays
630 until Batch 80.

## Parent-leg requests now due (seat 739 checklist, 74→75 boundary)

1. Prize two-source explorer recheck per seat 732 protocol (counts/
   amounts only; moved = stop-and-report).
2. Bundled parent legs per seat 734 template: X replies, mirror PNG,
   promise screenshot, HINTS row 12.

Next: Batch 80 (synthesis v8 + Round 9 design) per ROSTER8, launched
automatically.
