# Seat 600 — Round 7 roster design (ROSTER7, seats 601-700)

Candidates checked 0, hits 0, NOT SOLVED. Authorises nothing:
no author contact, no run, no build, no lookup. Counts/hits only.
No shared file edited except the deliverable roster; no commit
(coordinator commits, CI is judge).

## Sources read

`agents/ROSTER6.md` (format, gating, pre-emption, dead-lane
rules), `experiments/batch-54/README.md`
(SURFACE-INCONCLUSIVE, cumulative 500, CI 48937017476 GREEN),
`experiments/batch-59/README.md` (DECISION-PACK-READY / ALL
GATES CLOSED, cumulative 510, CI 48937156791 GREEN),
`experiments/batch-54/agent-536.md` (T1/T2/T3 candidates),
`experiments/batch-59/agent-585.md` (skipped-seat audit),
`experiments/batch-59/agent-586.md` (watch cost ledger).
No sibling batch-60 files read. State at design: HEAD ae6186f,
cumulative 510 ran at batch-59 close, weights K 6.4 / P 5.5 /
N 88.1 verbatim, batches 46-49 + 55-58 GATE-CLOSED-SKIP
(80 seats uncounted), batch 60 in flight, seats uncounted here.

## Deliverable

`agents/ROSTER7.md` — Round 7, seats 601-700, batches 61-70,
10 seats each, synthesis last.

| Batch | Class | Flip path (honest) |
|---|---|---|
| 61 Breakdown/author intake | TRIGGER-GATED | Only via landed parameter pre-empting; theme LR=1 |
| 62 T1/T2/T3 pre-registration pack + T2 step-0 | LEDGER/design | None; paper-kill/promotion only, no lookup |
| 63 T1/T2/T3 bounded execution | DECISION-GATED (adoption line) | Extra signature/identity artefact, sealed; null kills row as stated |
| 64 Gate controls + provenance parent legs | LEDGER | None |
| 65 UNSET/deferred closure on new artefacts | LEDGER | None; priceable only |
| 66 S-row pre-registration refresh S2/S5/S4 | LEDGER/design | None; none run |
| 67 S-row bounded execution | DECISION-GATED (adoption line) | Extra signature/artefact, sealed; null kills row as stated |
| 68 Decision-pack refresh | STATE-CHANGE-GATED LEDGER | None; authorises nothing |
| 69 Surface-gap legs on unblock triggers | TRIGGER-WATCH | None without new material; parameter pre-empts |
| 70 Synthesis v7 + Round 8 design | LEDGER | None |

Headline: 7/10 batches have no flip path; only 61 (trigger),
63 and 67 (decision/adoption) can flip the puzzle state, plus
the late-run batches 46-49/55-58, which hold every other flip
path on record (seat 585). None launches without its trigger
or line.

## Rules applied, per brief

- **No calendar surface rounds (seat 586).** No Batch 51/54
  repeat. Watch is trigger-only: single-seat detectors (prize
  two-source recheck; breakdown/index search not before the
  promised window plus >=~1.5-day index lag) ride at batch
  boundaries; Batch 61 launches only on landed material,
  Batch 69 touches only legs whose unblock trigger fired,
  Batch 68 only on state change. Detector silence is recorded
  as "no detector fired", never evidence of absence;
  SURFACE-INCONCLUSIVE stands, SURFACE-NULL forbidden.
- **T1/T2/T3 included (seat 536).** Batch 62 drafts the
  coordinator-adopted pre-registrations seat 536 requires —
  frozen lists/caps/controls/sealed-hit rules per row — and
  runs only T2 step 0 (sequence class from in-tree fixtures,
  ordering declared first, counts only), the cheapest
  paper-kill/promotion in the census. Batch 63 executes only
  rows named in an adoption line, controls first (UNRUN, not
  null, if controls fail), caps as censused (T1 <=6 lookups,
  T2 <=6 queries, T3 <=200 inspected). A landed signature/
  identity is sealed; using it needs its own pre-registration.
- **Breakdown intake (Batch 61).** Trigger-gated, first in
  the round so a landed breakdown is never queued behind
  ledger work; classification per seat-302/538 (parameter
  slot test, theme LR=1, statement cap LR<=10 below flip bars
  LR>=20/30), skip-N/mirror trigger checks route to late-run
  Batch 48, routing fail-closed per seat 539.
- **Late-run precedence for 55-58 (seat-585 §4 gap closed).**
  Recorded in the ROSTER7 header as rule, not recommendation:
  late runs of 46-49 AND 55-58 pre-empt Round 7, keep original
  seat numbers, queue at the next batch boundary (never
  interrupt an in-flight batch), batch-number order subject
  to dependency order (46 -> 47 -> {56,57}; 48 before 58 for
  mirror/skip-N; 49 and 55 free). Hit/parameter/bar-passing
  separation pre-empts everything: sealed-hit/stop-and-report,
  one bounded pre-registered batch, then resume.
- **Gated batches named honestly.** 61/69 trigger, 63/67
  decision (adoption), 68 state-change; closed gates are
  GATE-CLOSED-SKIP with seats uncounted and late-run eligible,
  programme advances keeping seat numbers. S-rows (Batch
  66/67) follow the same adoption discipline as T-rows;
  ranking S2 > S5 > S4 carried from agent-428 via seat 536,
  no trigger invented to promote a row.
- **Carried open items, not re-spent.** Controls A/B/C +
  provenance legs (587) in Batch 64; UNSET/deferred incl.
  R1b 311-vs-484, R3 composition blocker, truncated-366
  (588) in Batch 65, closure only on new artefacts. Dead
  lanes and seat-536 §2 renames excluded without named
  trigger. Parent live-browser legs flagged, never claimed
  by a seat. Counts/hits only; never fragments, scalars, keys.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED.
Cumulative 510 agents at batch-59 close (HEAD ae6186f); this
seat is design only. Deliverables: `agents/ROSTER7.md` and
this file (`experiments/batch-60/agent-600.md`) only.

## Next step

Coordinator: commit + CI; then Batch 61 trigger audit at the
next batch boundary (detectors first), or GATE-CLOSED-SKIP to
Batch 62 if no breakdown material has landed. Owner lines per
seat-589 wording remain the only way gated batches launch.
