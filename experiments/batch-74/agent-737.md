# Agent 737 — Detector cost cap (Batch 74, ROSTER8)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
TRIGGER-WATCH design/paper only: no detector, sweep, lookup,
oracle, or gated execution run by this seat; no local
build/linter/test/grind; no shared-file edit; no commit. This
file is the seat's only write. Counts/hits only; no candidate,
fragment, scalar, or key material. State carried (brief):
HEAD `3853792`, cumulative 620 agents, CI 48939038294 GREEN,
weights K 6.4 / P 5.5 / N 88.1 verbatim, LR = 1,
SURFACE-INCONCLUSIVE stands, SURFACE-NULL forbidden.
**This cap authorises no detector run** — it only bounds runs
that a named trigger plus a coordinator boundary assignment
(seat 739) separately authorise.

## 0. Why a cap, in the record's own numbers

ROSTER8 header (no-calendar-surface-rounds): batches 51+54
spent 20 seats for delta 0 on every reachable surface;
Batches 64/68/69 spent 30 more confirming delta 0. That is
50 seats — half a round — for monitored silence. The failure
mode this seat caps is the same spend reassembled slowly:
five named detectors (prize, breakdown/index, parent X leg,
video 429, Reddit-native — seat 731 census) riding every
batch boundary would be 5 × 10 = 50 seats per round, and even
one detector per boundary is 10 seats per round, i.e. a
B10 surface batch wearing boundary clothing. Accretion, not
any single check, is the cost risk (same finding as seat 717
§6 for post maintenance).

Cost vocabulary is seat 717's, frozen: **0** (silence recorded
in an existing batch README line), **S1** (one seat at a batch
boundary), **B10** (one full batch), **COORD** (coordinator/
owner/parent action, never a seat, never claimed by a seat),
**PRE-EMPT** (sealed-hit/stop-and-report, then one bounded
batch). No hours anywhere: no measured detector rate exists.

## 1. The cap (proposed; coordinator adoption is seat 739/740's)

Per round (100 rostered seats, 10 batch boundaries):

| Bound | Limit |
|---|---|
| Detector-execution seats, all detectors combined | **≤ 4 × S1 per round** |
| Detector seats at any one batch boundary | **≤ 1 × S1** |
| Runs of any single detector | **≤ 2 × S1 per round** (one exception, §3) |
| Consecutive boundaries with a detector seat | **≤ 2**, then a boundary with none |
| Unused cap carried into the next round | **0 — no banking** |

Accounting rules that make the cap real:

1. **Global, not per-detector.** Sub-caps are ceilings inside
   the 4, never additive. A new detector (new surface, new
   source, split of an old one, renamed check) draws from the
   same 4; adding a detector never raises the round total.
2. **Counted, never hidden.** A detector S1 that runs is a
   counted agent in the cumulative total, additional to the
   rostered 10 of its host batch. Detector work folded into a
   synthesis/ledger seat still counts as the S1 it is —
   laundering a check through a rostered seat is accretion
   with better paperwork. Recording an outcome in a batch
   README, with no check performed, is 0 and is the default.
3. **COORD legs cost 0 seats but are logged.** The prize
   two-source recheck (owed since seat 686), parent X leg,
   mirror-PNG/provenance fetches, and Reddit-native runs are
   parent/COORD actions. A seat recording their counts-only
   outcome in the README spends 0. A seat is spent only when
   a seat itself performs a check (e.g. the one breakdown/
   index search seat) or classifies returned material — and
   classification of landed material is intake (late-run 61 /
   Batch 77), not detector spend (§4).
4. **Failed checks spend cap.** A detector seat that returns
   UNRUN (429, index-blind, cached crawl — seat 738) has still
   spent its S1. Otherwise retry loops evade the cap by
   failing. A retry needs a fresh trigger (§2) and a fresh
   cap slot; there is no free re-roll.
5. **Cap exhausted = deferred, named.** Further detectors that
   round are recorded cap-deferred / UNRUN in the monitored-
   silence ledger (seat 736). Cap-deferred silence is
   *unmonitored* silence: recorded as "no detector fired",
   never as evidence of absence, and it upgrades nothing.
6. **Round 8 remainder.** Batch 74 itself is a one-off B10
   *design* batch, not detector execution, and does not draw
   on the 4 — but it is also not a precedent: protocol
   re-design is not re-bought per round (§5). For the
   boundaries remaining in Round 8 (after Batches 75–80),
   seat 739 assigns from the same ≤4, ≤1-per-boundary bounds;
   the cap is not pro-rated upward because design ran first.

## 2. Trigger discipline (what a cap slot may be spent on)

A cap slot is necessary, not sufficient. Each detector S1
additionally needs, named before it runs:

- **A trigger**, one of: the promised-breakdown window has
  plausibly opened plus the ≥~1.5-day index lag (breakdown/
  index); a COORD/parent sighting or returned parent leg
  needing seat classification; a stated milestone that
  changes what a check could find. "A batch boundary
  occurred" is placement, not a trigger.
- **Material separation from the last run of that detector.**
  Batch boundaries are programme events, and batches can run
  fast; boundary cadence must not become polling cadence. A
  repeat breakdown/index check needs a new lag/window
  milestone since the previous one, not merely the next
  boundary. The prize leg is the sole regular-cadence
  exception the header allows, and it is COORD-priced (0
  seats), so the exception cannot spend the cap.
- **A frozen scope**: one detector, one question, the source
  set named in advance. Widening sources mid-seat, or
  checking a second surface "while here", is a second
  detector and needs its own trigger and cap slot.
- **A sunset.** A no-fire result schedules nothing. The next
  run needs its own trigger; silence never renews a detector.
  The only pre-committed multi-run schedule on record is
  seat 717's post-active-window cadence (§3), and it is
  finite by construction.

## 3. Reconciliation with seat 717 (post detector)

Seat 717 priced a posted breakdown post at ≤4 active-window
boundary S1s, then trigger-only, then ledger-only, with total
post-related spend capped at B10-equivalent. Those 4 are a
ceiling *inside* this seat's round cap, not in addition to
it, and they are the single exception to the ≤2-per-detector
bound. Consequence, stated plainly: in a round where the
post active window consumes all 4 slots, every other detector
that round is COORD-only (0) or cap-deferred. That trade is
correct — a live post with arriving replies is the highest-
value monitored surface — but it must be visible in the
ledger as a choice, not discovered as an overrun. Triage of
replies that actually arrived is intake classification under
seat 717's B10 post cap, not detector spend; checking
*whether* replies exist is detector spend. The two caps
compose: neither may be used to top up the other.

## 4. What the cap does not block

- **Delta ≠ 0.** A detector firing (landed parameter, parent
  X leg material, mirror PNG, video 429 lifted, Reddit-native
  run, prize movement) exits the cap immediately into seat-
  586 §3 escalation / PRE-EMPT (seat 735 table): stop-and-
  report first for prize movement and hit-shaped material,
  then one bounded batch sized to the mechanism, or late-run
  61/48/58 routing. The cap bounds *watching*; it must never
  be citable as a reason to delay routing a firing. One
  verification S1 to confirm a delta is real (vs theme or
  stale cache) may draw on the cap; beyond that, escalation
  pricing governs.
- **Late-run gated batches** (46–49, 55–58, 61, 63, 67) and
  Batch 77 intake: pre-emption/roster pricing, not detector
  spend, when their own gates/triggers open.
- **Owner exception.** Only an owner/coordinator line naming
  the detector, the round, and the raised bound can exceed
  the cap, and it expires with that round. Renaming,
  splitting, folding into ledger seats, or "one quick check"
  by a seat are not exceptions.

## 5. Anti-accretion audit (round synthesis reads this)

Detector definitions expire at round end. The next roster's
design seat re-names each detector with its runs / firings /
seats spent that round, or drops it; no detector inherits
standing status, and no protocol re-design batch is rostered
without a firing, a new detector class, or a cap breach to
explain. The monitored-silence ledger (seat 736) carries a
cumulative detector-seats-this-round column — without it the
cap is unenforceable, exactly as seat 717 §5 noted for the
post cap — and seat 739's boundary checklist reads the
remaining budget before assigning any detector.

Silence ratchet: a round that spends its full 4 with zero
firings halves the next round's cap to 2, unless a named
trigger (new window, landed post, returned parent leg)
justifies restoring 4 in the roster line itself. The cap
ratchets down on silence and up only on evidence or an owner
line — never on habit. Two consecutive zero-firing rounds at
any spend retire the silent detectors to COORD/0 recording
until a trigger re-names them.

## Verdict

**CAP-DESIGNED-ON-PAPER, no detector authorised or run.**
Detector execution is bounded at ≤4 × S1 per round globally,
≤1 per boundary, ≤2 per detector (seat 717's post window the
sole, cap-consuming exception), no banking, failures spend
cap, COORD legs logged at 0, hidden/folded checks counted,
each run needing a named trigger with material separation
and a sunset. Firings exit into PRE-EMPT unblocked; silence
ratchets the cap down. By construction no detector, and no
set of detectors, can reassemble the 20- and 30-seat calendar
surface rounds the header forbids. Candidates checked: **0**.
Hits: **0**. NOT SOLVED.
