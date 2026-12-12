# Agent 717 — Moderation/maintenance cost estimate if a breakdown post is posted (Batch 72, ROSTER8)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Ledger/design only: nothing published, no author contact, no
lookup/oracle/gated execution, no local build/linter/test/grind,
no shared-file edit, no commit. This file is the seat's only
write. Counts/hits only; no candidate, fragment, scalar, or key
material. State carried (brief-supplied): HEAD `fa37186`,
cumulative 600 agents, CI 48938713753 GREEN, weights
K 6.4 / P 5.5 / N 88.1 verbatim, LR = 1. Publication remains a
Gate A owner line (seat 718 drafts the options); **this estimate
authorises no post, no reply, and no moderation action.**
All figures below are seat-cost classes on paper, not
commitments, predictions, or measured rates.

## 0. Cost vocabulary (frozen for this estimate)

| Class | Meaning | Counted how |
|---|---|---|
| **0** | No seat spent; silence recorded in an existing batch README line | 0 |
| **S1** | One single seat at a batch boundary (detector or triage) | 1 seat |
| **B10** | One full rostered/pre-emption batch | 10 seats |
| **COORD** | Coordinator/owner/parent action (posting, replying, reporting, locking, explorer fetch) | Not a seat; never claimed by a seat |
| **PRE-EMPT** | ROSTER8 pre-emption: sealed-hit/stop-and-report, then one bounded batch sized to the mechanism | B10-class, queue-jumping |

Throughput assumption, unmeasured and labelled as such: one
triage seat classifies and dedupes roughly **10–25 short
replies** against HINTS.md / the seat-302/538 taxonomy (seat
715's pipeline), counts only. Long, linked, or
attachment-bearing replies sit at the low end or below it.
No hours are estimated anywhere: no measured reply-handling
rate exists on record, so seat classes are the only currency.

## 1. What moderation actually consists of (and whose job it is)

Seats never post, reply, edit, report, or contact anyone.
Splitting the work honestly:

- **COORD only:** the post itself; any clarifying reply (only
  from pre-approved canned text naming no new parameter, slot
  value, or method detail — anything beyond the canned set is a
  fresh owner decision, not a moderation reflex); reporting
  scam/copycat replies to venue moderators; requesting a lock,
  edit, or removal; the prize two-source explorer fetch
  (parent leg, still owed since Batch 69 seat 686).
- **Seat work:** classification of replies already captured by
  COORD/parent, dedupe vs HINTS.md, parameter-vs-theme test,
  LR routing under seat-386 caps, counts-only ledger lines.
- **Nobody:** debating theme replies, answering "try X" method
  suggestions in-thread, bumping the post, cross-posting to
  chase volume, or re-posting after a lock/removal. Each is
  either zero-value spend or an anti-spam/duplicate-post risk
  (seat 714's venue rules govern).

## 2. Reply-volume scenarios (assumptions, not forecasts)

Venue and timing are seat 714's options, undecided; volume is
therefore scenario-priced, not predicted. "Replies" = captured
replies needing classification, excluding the post itself.

| Scenario | Volume shape | Triage cost | Moderation (COORD) | Total seat class |
|---|---|---|---|---|
| **Silence** | 0 replies through the monitored window (§3) | 0 | Post + scheduled checks only | Detector S1s only (§3) |
| **Theme-only trickle** | 1–25 replies, all theme/method chatter, no parameter | 1 S1 total, batched, not per-reply | 0–1 canned replies | **S1** |
| **Steady discussion** | 26–100 replies over the window, duplicates common | 2–5 S1s (dedupe absorbs repeats; unique count is what costs) | Occasional canned reply / scam report | **2–5 × S1** |
| **Flood / copycat wave** | >100 replies, or scam/impersonation cluster at any count | Capped: triage stops at the §4 cap; remainder recorded as unclassified count, never silently dropped | Report cluster, request lock if venue allows | **Capped at B10-equivalent, then stop rule fires** |
| **Parameter lands** | ≥1 reply passes the seat-538 parameter test, any volume | Triage S1 that finds it, then stop | Stop-and-report to owner | **PRE-EMPT** (late-run 61 first-wave / Batch 77 second-wave routing; Batch 73 skeleton instantiation) |
| **Hit-shaped claim** | Any reply claiming a solve/key | 0 further triage until sealed-hit handling clears | Stop-and-report first | **PRE-EMPT**, sealed-hit rule; claim text never copied into the repo |

Key property: cost scales with **unique** replies, not raw
count — dedupe vs HINTS.md and vs already-classified replies
is the first step of every triage seat, so a duplicate-heavy
flood is cheaper than its headline number, and the flood cap
(§4) bounds the worst case regardless.

## 3. Detector cadence if posted

Detector state carried from Batch 69: breakdown detector
0 firings / 0 runs since Batch 54, silence unmonitored,
INTAKE-NOT-LANDED; prize recheck owed via parent explorer
fetch, prize UNMOVED-as-last-measured Batch 51. Posting
changes what is monitored, not the discipline: trigger/boundary
checks only, never a calendar surface sweep (ROSTER8 header;
Batch 74 designs the general protocol — this section is the
post-specific instance and must not outgrow it).

Proposed cadence, priced:

1. **Posting + index lag:** no reply-detector seat before the
   ≥~1.5-day index lag has plausibly elapsed (ROSTER8 rule).
   Checking earlier is a null-by-construction spend. Cost 0.
2. **Active window:** one S1 detector/triage seat per batch
   boundary, for at most the first **4 boundaries** after the
   lag, and only while replies are actually arriving or
   unclassified backlog exists. A boundary with no new captured
   replies spends 0 and records "no detector fired" — silence
   is never recorded as evidence of absence, and
   SURFACE-INCONCLUSIVE stands.
3. **Taper:** after 4 active boundaries, or 2 consecutive
   boundaries with 0 new replies (whichever first), cadence
   drops to **trigger-only**: a detector seat runs only on a
   named trigger (COORD reports new replies, author/breakdown
   statement sighted, prize movement). No standing per-boundary
   seat survives the taper.
4. **Prize detector is separate and pre-existing:** the owed
   two-source recheck (seat 686) is a parent COORD leg, not
   created or discharged by posting; if posted, pairing one
   prize recheck with the first active-window boundary is
   efficient but still COORD-priced, 0 seats. Prize moved =
   stop-and-report, pre-empts everything (seat-586 §3).
5. **Sunset:** if the active window + taper produce no
   parameter, the post enters the monitored-silence ledger
   (Batch 74 seat 736 format) and costs 0 thereafter. No bump,
   no re-post, no re-draft on a calendar (seat 719 fallback
   logic applies symmetrically).

Worst-case detector-only cost if posted and met with silence:
**4 × S1 maximum, realistically 0–2** (boundaries with nothing
captured spend nothing). This is the floor price of posting;
§2's triage sits on top only if replies exist.

## 4. Stop rules (any one fires → stop, record, owner decides)

1. **Parameter or hit-shaped reply:** stop triage of everything
   else, sealed-hit/stop-and-report first, PRE-EMPT routing.
   Moderation of the thread pauses except COORD safety actions.
2. **Prize movement** on any recheck: stop-and-report, pre-empts
   the roster; post maintenance is suspended until routed.
3. **Cost cap:** cumulative post-related spend reaches
   **B10-equivalent (10 seats) with no parameter landed** →
   maintenance stops, post left as-is or locked by COORD,
   further spend needs a fresh owner line. This caps the flood
   scenario and prevents accretion into a standing programme.
4. **Scam/impersonation cluster or personal-data posting** in
   replies: COORD reports; seats classify counts only and never
   archive the offending content verbatim; if the venue cannot
   contain it, COORD requests lock/removal and maintenance ends.
5. **Author or venue-moderator objection / removal / lock:**
   maintenance ends immediately. No re-post, no alternate-venue
   chase, no appeal by seat. Recorded as a Gate A outcome, LR
   unchanged (an objection is not a parameter; seat-386 caps
   and theme LR = 1 are untouched).
6. **False-parameter repetition:** the same failed slot value
   re-arriving is deduped to a count, not re-triaged; three
   distinct false parameters in one slot trigger a note in the
   ledger, not extra seats and not a public correction thread.
7. **Silence sunset:** §3 taper conditions met → trigger-only,
   then ledger-only. Silence moves no weights.
8. **Key-shaped material in any reply:** never copied, quoted,
   or committed; sealed-hit handling only, COORD notified,
   counts-only record ("1 key-shaped claim, sealed").

Abort ≠ failure ≠ closure, as with Batch 71's controls: a
stopped maintenance programme leaves INTAKE-NOT-LANDED /
SURFACE-INCONCLUSIVE exactly as carried, with the stop reason
named.

## 5. Maintenance ledger (counts only, one line per boundary)

`boundary | days since post (COORD-supplied) | new replies
captured | unique after dedupe | theme | parameter-shaped |
scam/reported | unclassified backlog | seats spent this
boundary | cumulative post seats | detector fired? | stop rule
fired?` — appended to the batch README that hosts the boundary
seat, or recorded as "no detector fired, 0 spent" when no seat
ran. Cumulative column is what §4 rule 3 reads; without it the
cap is unenforceable.

## 6. Total price of posting, by outcome

| Outcome | Seat cost | COORD cost |
|---|---|---|
| Silence | 0–4 × S1 (detector floor, §3) | Post + checks + owed prize recheck |
| Theme-only | Detector floor + 1 S1 | + 0–1 canned replies |
| Steady discussion | Detector floor + 2–5 × S1, under cap | Occasional canned/report |
| Flood/scam | Capped at 10 seats, then stop | Report/lock request |
| Parameter lands | Triage-to-discovery + PRE-EMPT B10 (late-run 61/77 routing) | Stop-and-report |
| Never posted (seat 719) | 0 | 0 |

The asymmetry is the finding: **downside is bounded and small**
(≤10 seats worst case, ≤4 if silence, 0 if never posted)
because the cap and taper are pre-committed; upside is the
only PRE-EMPT path in this batch's scope, and it is priced as
the standard bounded batch, not open-ended maintenance. The
real cost risk is not volume — it is uncapped accretion
(per-reply seats, calendar checking, thread debate), which
§1/§3/§4 explicitly forbid.

## Verdict

**COST-BOUNDED-ON-PAPER, publication NOT authorised.**
Moderation splits COORD (post/reply/report/lock/prize fetch)
vs seats (classify/dedupe/route, counts only); reply handling
is scenario-priced at S1 per ~10–25 unique replies
(unmeasured assumption); detector cadence is lag-gated,
≤4 active boundaries, then trigger-only, then ledger-only;
eight stop rules cap total exposure at B10-equivalent with no
parameter. Nothing here posts, replies, or contacts anyone —
Gate A remains the owner's line. Candidates checked: **0**.
Hits: **0**. NOT SOLVED.
