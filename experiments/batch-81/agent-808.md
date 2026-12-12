# Agent 808 — Cap accounting per seat 737 (Batch 81, ROSTER9)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Accounting/paper only: no detector, sweep, lookup, oracle, or
gated execution run by this seat; no shared-file edit; no
commit. This file is the seat's only write. Counts only; no
candidate, fragment, scalar, or key material. State carried
(brief + Batch 80 README): HEAD `f02158f`, cumulative 640
agents at Batch 80 close, weights K 6.4 / P 5.5 / N 88.1
verbatim, LR = 1, SURFACE-INCONCLUSIVE stands, SURFACE-NULL
forbidden. Batch 81 is the first boundary of Round 9
(seats 801–900). Sibling seats 801–807/809–810 had not landed
when this was written; counts below are from the brief and
the record, and flip by the rules in §3 if a sibling reports
an actual seat-performed check.

## 1. Decision: parent legs do NOT count as detector-execution seats

Prize two-source recheck and the X-replies leg (with mirror
PNG, promise screenshot, row 12) are **COORD** actions, priced
**0 seats**, whether landed, not-run, or overdue. Reasoning,
all from the adopted protocol, not this seat's invention:

- Seat 737 §1 rule 3 names exactly these legs — "The prize
  two-source recheck…, parent X leg, mirror-PNG/provenance
  fetches, and Reddit-native runs are parent/COORD actions" —
  and prices them "0 seats but logged". A seat recording their
  counts-only outcome spends 0; a seat is spent only when a
  seat itself performs a check, and classification of landed
  material is intake, not detector spend.
- Seat 739: "a parent fetch is not a seat"; a breakdown search
  seat, if actually spawned, is the thing that counts.
- ROSTER9 header: the prize recheck "is a parent explorer
  fetch, flagged never performed by a seat".

Consequences: parent legs draw nothing from the ≤4/round,
≤1/boundary, or ≤2/detector caps, and their cadence is
governed by seats 732/734, not by the cap. The price of the
0 is visibility, not invisibility: each leg is still logged
(landed / not-run / overdue) in the monitored-silence ledger
(seat 736), and COORD silence is unmonitored silence, never
evidence of absence. The one way a parent leg could spend
cap: a seat performing the check itself instead of recording
the parent's return — that would count as the S1 it is
(seat 737 §1 rule 2, anti-laundering) and would also breach
"never performed by a seat". No such seat check is on record
or in the brief for this boundary.

## 2. The count at the first Round 9 boundary

| Detector | Seat-execution spent | Cap | Remaining |
|---|---|---|---|
| Breakdown/index search | **0** (0/3 December milestone seats, brief; floor ~2026-12-16 not reached on 2026-12-12, seats 733/739) | ≤2/round; ≤3 December | 2 this round (see §4) |
| Prize two-source | **0** (parent/COORD leg, §1) | ≤2 seat-runs/round | 2 (COORD runs uncapped by seat cap, logged) |
| X replies / parent legs | **0** (parent/COORD leg, §1) | ≤2 seat-runs/round | 2 (as above) |
| Video-429 / Reddit-native | **0** (UNRUN carried, no seat check; seat 805 records state) | ≤2/round | 2 |
| Breakdown post (seat 717) | **0** (no post; Gate A closed) | ≤2/round, 717 active-window exception ≤4 inside round cap | — |
| **All detectors combined** | **0** | **≤4/round** | **4** |
| **This boundary (Batch 81)** | **0** | **≤1/boundary** | slot unused, expires with the boundary |

This seat (808) and the other Batch 81 recording/ledger seats
are not detector-execution seats: they perform no check.
Recording an outcome — including naming an UNRUN — is the
0-cost default (seat 737 §1 rule 2). The distinction that
keeps the cap honest: an *attempted* check that fails
(429, index-blind, stale cache) spends its S1 (seat 737 §1
rule 4; seat 738: cap counts attempts), while a
not-attempted, gate-closed UNRUN-NOT-RUN (seat 738 F7) with
no seat spawned to check spends nothing. Breakdown at this
boundary is the latter: 0/3 December, milestone floor not
reached, no search seat spawned.

## 3. Cap state and what would change it

- **Round cap:** 0/4 spent, 4 remain for the remaining
  Round 9 boundaries, still ≤1 at any one boundary and ≤2
  per detector. The unused Batch 81 slot does not stack:
  the next boundary may spend at most 1, not 2 to catch up.
- **Consecutive-boundary bound** (seat 737 §1, ≤2 then a
  boundary with none): current streak 0.
- **No banking:** any of the 4 unspent at Round 9 end
  expires; Round 10 starts from its own roster line, and
  the silence ratchet applies as written — a round spending
  the full 4 with zero firings halves the next cap to 2
  absent a named trigger; two consecutive zero-firing rounds
  at any spend retire the silent detectors to COORD/0
  recording until a trigger re-names them. At 0 spent, no
  ratchet is triggered by spend; the two-round retirement
  clock is seat 877's to audit, not this seat's to pre-empt.
- **Trigger discipline unchanged:** a cap slot is necessary,
  not sufficient — each future detector S1 still needs its
  named trigger, material separation from the last run of
  that detector, frozen scope, and sunset (seat 737 §2).
  "A boundary occurred" authorises nothing; this accounting
  authorises nothing.
- **Cap never blocks a firing:** a delta ≠ 0 from any leg,
  COORD or seat, exits the cap into seat-586 §3 / seat 735
  escalation or PRE-EMPT immediately (seat 737 §4). Cap
  exhaustion defers *watching*, recorded cap-deferred/UNRUN,
  never as evidence of absence.
- **Flip conditions for this count:** if a sibling seat
  reports it itself performed a check this boundary (or
  attempted one and failed), add 1 to that detector, to this
  boundary (making it 1/1), and to the round (1/4) — the
  caps still hold. Parent-leg returns landing change the
  ledger, not the seat count.

## 4. One unreconciled pair of caps, flagged

Breakdown carries two ceilings that do not compose as
written: ≤3 search seats in December (seats 733/739, carried
into ROSTER9 seat 803) versus ≤2 runs of any single detector
per round (seat 737). All three December milestones
(~12-16/22/27) fall inside Round 9's span, so the binding
constraint this round is **2**, not 3: only two of the three
December breakdown slots are spendable in Round 9. Seat 739
anticipated this ("if 737 lands tighter, milestones are cut")
and 737 did land tighter. A third December breakdown seat
would need an owner/coordinator line naming the detector,
the round, and the raised bound (seat 737 §4), or it falls
outside Round 9. Recorded here so the third milestone is
cut by decision, not discovered as an overrun. Current
spend 0/3 December and 0/2 round-cap either way; no breach,
no spend authorised by this flag.

## Verdict

**CAP-CLEAN-AT-FIRST-BOUNDARY: detector-execution seats
spent 0/4 this round, 0/1 at the Batch 81 boundary, 0/2 per
detector (breakdown 0/3 December, effective Round 9 ceiling
2 per §4), prize/X parent legs COORD-priced at 0 seats and
logged, no banking, unused boundary slot expired, cap
authorises no run and blocks no firing.** Candidates
checked: **0**. Hits: **0**. NOT SOLVED.
