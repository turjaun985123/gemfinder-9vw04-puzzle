# Seat 620 — Batch 62 synthesis template (fail-closed)

Candidates checked 0, hits 0, NOT SOLVED. Authorises nothing:
no author contact, no lookup, no archive query, no oracle run,
no build. Counts/hits only; never fragments, scalars, or keys.
No shared file edited; no commit (coordinator commits, CI is
judge). No sibling batch-62 files read by this seat — this is a
fill-in template, not a verdict on seats 611-619.

State at writing: HEAD 759a357, cumulative 520 agents, hits 0,
weights K 6.4 / P 5.5 / N 88.1 verbatim (no movement: a
pre-registration pack is not evidence, LR = 1). Batch 61 was
GATE-CLOSED-SKIP, seats uncounted. Batch 62 class per
`agents/ROSTER7.md`: LEDGER/design, no flip path, no lookup run.

## Fail-closed verdict rule (coordinator fills, default = not ready)

Exactly one verdict may be entered, and only from the landed
611-619 files plus CI. Ambiguity, a missing seat, a cap/list
left unfrozen, or a control left unnamed all resolve DOWNWARD:

| Verdict | Required, all of it |
|---|---|
| `PACK-READY` | 611-619 all present and CI-green; 612 ordering declared before 613 ran; 613 outcome = T2 survives/promoted under the frozen rule; T1/T2/T3 drafts (614-616) each carry frozen lists, caps, controls, sealed-hit rule; 617-619 complete |
| `T2-PAPER-KILLED` | As `PACK-READY` except 613 kills T2 on paper under 612's frozen rule: pack is ready for T1/T3 only, T2 row struck, its archive leg (614) archived as moot, never revived without new material + fresh pre-registration |
| `PACK-NOT-READY` | DEFAULT. Anything missing, ambiguous, contradictory, cap-extended, or control-free. No row is adoptable; Batch 63 does not launch on this pack |

No intermediate verdict ("mostly ready", "ready pending
controls") exists. A T2 outcome neither clearly surviving nor
clearly killed under the frozen rule is `PACK-NOT-READY`, not
a promotion. Paper-kill is a kill of the row as stated, not
evidence about the puzzle: weights do not move either way.

## Per-row slots 611-619 (one line each, coordinator completes)

Each slot: `PASS` only with the named artefact in the landed
file; otherwise `FAIL` (which forces `PACK-NOT-READY`, except
613-kill routing to `T2-PAPER-KILLED` as above).

- 611 Adoption pack assembly: ___ — T1/T2/T3 as unadopted
  candidates, provisional insertion stated (T2/T3 with S2, T1
  below S4), adoption named coordinator/owner decision.
- 612 T2 step-0 ordering: ___ — sequence class from in-tree
  fixtures declared BEFORE any leg ran, counts only,
  paper-kill/promotion rule frozen in writing.
- 613 T2 step-0 executed: ___ — in-tree fixtures only, no
  archive query, no oracle; outcome one of SURVIVES / KILLED /
  AMBIGUOUS(=FAIL), counts stated, prior revised or row killed
  per 612's rule and no other.
- 614 T2 archive pre-registration: ___ — frozen archive list
  (<=3), queries keyed only on the two known spends (<=6),
  positive + negative controls named, sealed-signature rule.
  Moot-but-archived if 613 = KILLED.
- 615 T1 pre-registration: ___ — frozen derivations x archives
  (<=3 x <=2, <=6 lookups), test-vector + present/absent
  fixture controls, no graph expansion from a hit.
- 616 T3 pre-registration: ___ — exact query strings/indices,
  result cap <=200, dedupe vs seats 323-327/422-427 stated,
  CI verification controls, message text not reproduced.
- 617 Shared stop/sealed-hit rules: ___ — extra signature or
  identity archived/sealed, use needs its own pre-registration;
  null with controls passing kills the row as stated; controls
  failing = UNRUN, never null.
- 618 Dead-family screen: ___ — no candidate is a seat-536 §2
  rename or a re-spend of S2/S4/S5 or a dead lane, checked
  per row, not asserted in bulk.
- 619 Adoption options: ___ — one-line adopt/decline/defer
  wording per row for owner/coordinator; draft only.

## Batch 63 gate (named, not opened)

Batch 63 (T1/T2/T3 bounded execution) is DECISION-GATED. It
launches only on an owner/coordinator adoption line on record
naming the row(s), with Batch 62's frozen lists/caps/controls
unchanged, and — if T2 is named — 613 not paper-killed.
Unadopted rows are not run; no adoption line = GATE-CLOSED-SKIP,
seats 621-630 uncounted, late-run eligible, programme advances
keeping seat numbers. Controls run first in CI; a leg whose
controls fail is UNRUN, not null. Caps as censused: T1 <=6
lookups, T2 <=6 queries, T3 <=200 inspected; no mid-batch cap
extension. Any landed signature/identity is sealed and
stop-and-report; using it needs its own pre-registration.

This template authorises nothing: not Batch 63, not any row,
not any lookup. Only the adoption line does, and only for the
rows it names.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED.
Cumulative 520 agents at HEAD 759a357; Batch 62 seats count
only when landed and CI-green, per coordinator accounting.

## Next step

Coordinator: fill the nine slots from landed 611-619, enter
exactly one verdict under the fail-closed rule, commit + CI.
Then Batch 63 only on an adoption line naming row(s), else
GATE-CLOSED-SKIP to Batch 64. Weights stay K 6.4 / P 5.5 /
N 88.1 until a landed artefact — not a pack — moves them.
