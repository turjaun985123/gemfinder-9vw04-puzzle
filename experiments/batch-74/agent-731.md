# Seat 731 — Detector census (Batch 74, ROSTER8)

**Verdict: DETECTOR-CENSUS-COMPLETE — 5 detectors censused, 0 run by
this seat, 0 firings on record, 1 detector overdue (prize), 4
trigger-blocked. Candidates checked: 0. Hits: 0. NOT SOLVED.**
Weights **K6.4/P5.5/N88.1** verbatim (K 6.4 / P 5.5 / N 88.1),
LR = 1. HEAD `3853792` (Batch 73 close, cumulative 620 agents).
Design/paper only: no detector, sweep, lookup, oracle, or gated
execution was run by this seat; no parent leg was performed or is
claimed; no shared file edited; no commit. Counts/hits only.

Sources: `agents/ROSTER8.md` header (no-calendar-surface-rounds rule)
+ Batch 74 section; `experiments/batch-69/README.md` and seats
681/682/683/684/686/687/689; `experiments/batch-73/README.md`;
seat 586 (watch-cadence ledger, Batch 59). Batches 70–73 READMEs
checked for detector runs since Batch 69: none recorded — each
restates "prize recheck owed" and nothing more, which is a
restatement, not a run (definitions below).

## Definitions (seat 687, carried so silence cannot drift)

- **Detector run** = an actual check of a surface that could return
  delta ≠ 0 (explorer fetch, index search, parent leg, native route).
- **Detector firing** = a run, or a landed artefact, returning
  delta ≠ 0.
- **Restatement** = a later seat quoting an earlier state. Neither a
  run nor a firing; adds no observation. Batches 62–73 are full of
  restatements of the Batch 51/54 records; quoting delta 0 N times
  is still one delta-0 observation.
- **Silence** = "no detector fired", in exactly those words. Where no
  detector ran it is *unmonitored* silence and never evidence of
  absence. SURFACE-INCONCLUSIVE stands; SURFACE-NULL stays forbidden
  while the seat-537 legs are unrun (ROSTER8 header).

## Census table

| # | Detector | Last actual run / measurement | Runs / firings since | Owner | Cadence | Launch trigger | Firing (delta ≠ 0) → escalation |
|---|---|---|---|---|---|---|---|
| D1 | Prize two-source recheck | Batch 51 seat 502, 2026-12-12T05:27Z: 2,020,760 sats, 2 UTXOs, 4 confirmed txs, mempool 0, two explorers identical | Rechecks since Batch 61: **0**; seat 686: 1 search attempt, **UNRUN** (established nothing); firings **0** | **Parent** (explorer fetch, flagged, never performed by a seat); seat records counts only | Only leg worth any regular cadence (586): rides a batch boundary that runs for any reason; never its own batch, never a calendar sweep | **Already met and overdue** — owed since seat 686; needs only parent fetch at a boundary | Any count differing from baseline, or mempool > 0 → **moved = stop-and-report first**, pre-empts everything |
| D2 | Breakdown / index search | Batch 54 seat 531 (8 searches; seat 533 aggregators), delta 0, INTAKE-NOT-LANDED | Runs since Batch 54: **0**; firings **0**; silence unmonitored | **Seat** (one search seat) once timing is met; the author owns whether anything lands | At most one search seat per boundary (seat 733 designs the protocol); **not before** the promised "sometime next week" window has plausibly opened **plus** ≥~1.5-day index lag | Timing condition met, or parent X leg returns material (then intake, not search, is the route) | Breakdown/author material landed verbatim → late-run Batch 61 intake at next boundary; parameter inside it → Batch 48 before 58 / one bounded batch (seat 687 routing) |
| D3 | Parent X leg (profile top-level + replies) | Never run: `REPLIES-NOT-RUN`, 28 exact status targets (P0 9 / P1 8 / P2 11) + profile tabs, **0 viewed** | Runs **0**; firings **0**; nothing forwarded to seats 682/681 | **Parent** (one read-only live-browser session, no contact); seat only captures/dedupes/classifies forwarded material (302/538) | No cadence; one session when the parent runs it; a seat cannot initiate, substitute, or claim it | Parent session outcome forwarded — material, or explicit deleted/unreachable outcome | New top-level/reply material → capture/dedupe/classify; parameter-bearing → seat-539 routing; theme/promise/silence → LR = 1 |
| D4 | Video metadata (429 leg) | HTTP 429 through the 6th seat at Batch 54; title/channel/date/description of the 1 known video still unverified | Retries since: **0**; firings **0**; state **UNRUN, not null** | **Neither** (external 429); parent live-browser is the only retry route | No cadence, no calendar retry; single retry only | Forwarded unblock: a recorded non-429 fetch of that one video's public metadata, or an explicit owner/parent line authorising that single retry | Reconstructible method in metadata → record verbatim, route per seat 539; theme-only → LR = 1, leg closes run-and-theme-only; further 429 → stays UNRUN; deleted/unreachable → closes only as unrecoverable-by-that-route |
| D5 | Reddit-native | Seat 426: weak negative only; public index effectively blind to reddit.com (positive controls fail); A/B/E = 0/0/0; 5 censuses are one blind instrument re-read | Native runs **0**; firings **0**; LR ~1 | **Parent** (a route that can actually see reddit.com: parent live browser or Reddit's own search) | Never on a calendar; re-reading the blind index is forbidden spend (a sixth correlated zero) | Named trigger only: breakdown lands, prize moves, or a named solver claim surfaces elsewhere | Material returned → census/dedupe/classify per 302/538, theme LR = 1; parameter-bearing → seat-539 routing |

Scope boundary, so nothing is dropped or double-counted: the mirror
PNG, promise screenshot, row-12, and duplicate-Shanks legs
(seat-537 legs 2/3/4/7) are parent/coordinator legs, not detectors
in this census; seat 734 designs their request format. They may ride
the same parent session as D3 but close on different evidence
(seat 689 overlap note). Aggregator re-crawl is not a sixth detector:
seat 685 ran none, cached-crawl nulls are null-by-construction
(586), and aggregator freshness alone closes nothing.

## Per-detector notes

### D1 Prize — the only overdue detector

The launch condition is already satisfied; what is missing is the
owner leg, not a trigger. Seat 686 proved the search-index route
cannot establish the address page (all results were other
addresses), so the owed run is specifically a parent-session text
fetch of a public explorer's address + UTXO endpoints, two-source
as seat 502 did, counts only. Until it lands, every "prize unmoved"
must carry its Batch 51 date: the correct state is
**UNMOVED-as-last-measured, unrechecked since**, and Batches 70–73
restating "recheck owed" changed nothing. A one-source or failed
fetch records as UNRUN, never as unmoved. This is the cheapest
detector and the only one guarding a stop condition, which is why
586 gave it the sole regular cadence — and it is the one that has
not run (seat 689 §3, still true at HEAD `3853792`).

### D2 Breakdown/index — timing-blocked, silence unmonitored

The promise is dated 2026-12-12 ("sometime next week", HINTS row 29)
and the index demonstrably excludes the promise and grey-map posts
themselves, with lag ≥~1.5 days (seats 501/531/533). Seat 687's
three bars on upgrading silence all still hold: no observation since
Batch 54, a blind instrument, and a window that had not plausibly
opened at last record. Running D2 inside the lag pays a seat for a
known null. When the timing condition is met, D2 is the one detector
a seat may execute itself — one search seat, not a round — and even
a monitored delta 0 records only as "no detector fired", because
the index cannot see the posts it watches for and D3 replies remain
unobserved.

### D3 Parent X leg — owner-blocked, plausibly the breakdown venue

Replies were not visible logged-out even at promise capture, so the
capture on record is top-level only (seat 687). A breakdown could
land in replies where D2's index and a logged-out read both miss it;
that is what makes D3 a detector and not merely provenance. Its
cadence is deliberately none: it fires when the parent runs the
session, and a seat's only lawful moves are flagging the request
(seat 734) and classifying what is forwarded. "No material arrived"
(seat 682) is never evidence that no replies exist.

### D4 Video 429 — instrument-blocked, UNRUN not null

A 429 proves neither existence nor deletion (seat 638 via 683), and
not fetching proves even less. Identity between the 1 known video
and the HINTS row-12 linked video is plausible, unproven; neither
leg closes the other without a dated link. The wider video surface
(U5/U6, identifier-free videos invisible by construction) is a
separate carried leg and no branch of D4 authorises re-censusing it.

### D5 Reddit-native — blind-instrument leg, trigger-only

Five index censuses (084/185/265/325/426) are one blind instrument
re-read, not five independent negatives; their zeros carry LR ~1 in
either direction. D5 therefore has the strictest launch rule in the
census: a named external trigger plus a route that can see
reddit.com. Absent both, the leg stays open and named — not dropped,
not nulled (seat 684).

## What this census does and does not settle

Settled here: the detector set is exactly five; owner, cadence, and
launch/firing triggers per detector as tabled; D1 overdue, D2
timing-blocked, D3 owner-blocked, D4 instrument-blocked, D5
trigger-blocked; firings 0 across all five; no detector has run
since Batch 54 (D2) / Batch 51 (D1 measurement), and restatements
in Batches 62–73 added zero observations.

Left to sibling seats, not pre-empted here: D1 protocol detail
(732), D2 protocol detail (733), parent-leg request format (734),
escalation table (735), monitored-silence ledger format (736), cost
cap per round (737), failure-mode flagging (738), and which detector
rides which Round 8 boundary (739). One design question this census
hands to 737/739 explicitly: D1's "rides any boundary" cadence has
produced 0 runs across the boundaries since Batch 61, so the
protocol needs a named boundary or an explicit overdue flag at each
boundary close — cadence-by-riding, unnamed, is how the cheapest
detector went unrun. That is a scheduling observation, not a new
cadence authorised by this seat.

No flip path: this census moves no weight and authorises no run,
contact, or publication. A delta ≠ 0 from any detector escalates per
seat 586 §3 / ROSTER8 header (landed parameter, parent X material,
mirror PNG, video 429 lifted, Reddit-native run, prize movement =
stop-and-report first); seat 735 owns that table.

## Counts

Candidates checked **0**, hits **0**, NOT SOLVED. Detectors
censused **5** (D1–D5); detector runs by this seat **0**; firings on
record **0**; overdue **1** (D1 prize, owed since seat 686);
trigger/timing/owner/instrument-blocked **4** (D2–D5). Weights
K6.4/P5.5/N88.1 verbatim, LR = 1, Δ = 0. SURFACE-INCONCLUSIVE
stands; SURFACE-NULL forbidden.
