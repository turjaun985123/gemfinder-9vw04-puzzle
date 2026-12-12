# Seat 586 — Watch-cadence cost ledger (Batch 59)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
HEAD `a1192f8`, cumulative 500 entering Batch 59.
Weights unchanged verbatim: **K 6.4 / P 5.5 / N 88.1**, LR=1.
No new search was performed by this seat, and none was needed:
this is a ledger over the recorded watch states only.
No enumeration, oracle contact, local build/test, author
contact, shared-file edit, or commit from this seat.
Counts/hits only; no fragment/scalar/key material.

Sources read: `experiments/batch-51/README.md`,
`experiments/batch-54/README.md` (only).

## The three watch states, as recorded

| Watch | Last recorded state | As of | Quality of the state |
|---|---|---|---|
| Breakdown / author intake | **INTAKE-NOT-LANDED** on public index; promise + grey-map posts unindexed, index lag ≥~1.5 days; "sometime next week" window may not have opened, absence expected | Batch 51, checked 2026-12-12 ~11:27 +06, ~11 h after the 00:16 promise; Batch 54: Dec 11/12 posts still unindexed, delta 0, **REPLIES-NOT-RUN** | Weak absence. The index demonstrably excludes the very posts being watched for, so "not landed" is a statement about the index, not about the author. Parent live-browser leg (@GemfinderOfX top-level + replies) still owed. |
| Public surface | **SURFACE-INCONCLUSIVE** — delta since Batch 43 = 0 on every reachable public surface; **SURFACE-NULL forbidden** | Batch 54 (seats 531–540), CI 48937017476 GREEN | Delta-0 where reachable, unrun where it matters: X replies, video metadata (HTTP 429 again, 6th seat blocked), and Reddit-native legs remain unrun; 7 named gap legs carried (seat 537), none dropped. Several "no delta" legs rest on cached crawls and are null-by-construction (seats 533, 535). |
| Prize | **UNMOVED**: 2,020,760 sats, 2 UTXOs, 4 confirmed txs, mempool 0, both explorers identical | Batch 51 seat 502, 2026-12-12T05:27Z (explorer copies crawled 05:10 UTC) | The only crisp watch: binary, cheap, two-source identical, stale only by crawl lag (~17 min at check). Note honestly: the Batch 54 README records no fresher prize recheck, so the prize state on record is Batch 51's, not Batch 54's. |

All author-side triggers recorded across both batches are
**NOT FIRED**: grey (505), token (506), skip-N/rainbow (507),
mirror/generator (508), and Batch 54 routing (539) is
fail-closed with follow-up NONE. Nothing in either watch
moved the weights; both batches close at LR=1.

## What a watch round costs, measured

- Batch 51: 10/10 seats, candidates 0, hits 0, CI
  48936338223 GREEN, cumulative 470.
- Batch 54: 10/10 seats, candidates 0, hits 0, CI
  48937017476 GREEN, cumulative 500.
- Combined watch spend across the two rounds: **20 seats +
  2 CI runs for delta 0 on every reachable surface**, with
  the three legs most likely to carry new material (X
  replies, video metadata, Reddit-native) still unrun at
  the end of both.

That is not an argument the rounds were worthless — they
bought gate discipline (triggers defined before material
lands, seat-302/386 classification frozen, dedupe 0/0/0
against HINTS, SURFACE-NULL correctly forbidden). But the
*marginal* value of repeating the same reachable-surface
sweep is now measured, and it is zero per round until
something upstream changes. Two structural reasons:

1. **Index lag ≥~1.5 days** (501, 531): any recheck cadence
   shorter than the lag re-measures the same blind index
   and returns absence by construction. Batch 51 checked
   ~11 h after the promise, inside both the lag and
   possibly before the "sometime next week" window opened;
   that absence was expected before the seats ran.
2. **Cached-crawl nulls** (533, 535) and the **video 429**
   (532, sixth blocked seat): re-fetching the same crawl
   or re-hitting the same rate limit produces a
   null-by-construction leg each time, billed at a full
   seat, without closing the gap it names.

A fixed-interval full-batch watch therefore spends 10 seats
per round to re-derive LR=1, and — worse — each delta-0
round risks being misread as accumulating evidence of
absence, when the unrun legs mean it is not.

## Cost of doing neither, honestly

"Doing neither" = no scheduled watch **and** no trigger
monitoring; the puzzle is simply left until someone happens
to look. Its honest ledger:

**Saved, real:** 10 seats and a CI run per skipped round;
no repeated 429 pressure on the video leg; no
null-by-construction seats; no false comfort from
delta-0 rounds. Given N=88.1 and every trigger NOT FIRED,
the modal outcome of any given watch round is in fact
"nothing", so the saving is the expected case, not a
tail case.

**Paid, also real:**

- **Unbounded detection latency on the one upside that
  matters.** A parameter-bearing breakdown is the main
  remaining route off LR=1 (flip bars LR≥20/30 vs statement
  cap LR≤10, seat 538). If it lands unwatched, it sits
  unrouted while roster batches keep spending seats under
  pre-breakdown assumptions — the saving is then repaid,
  with interest, in misdirected batches.
- **Prize-move / claimed-solve blindness.** Prize movement
  is a stop-and-report condition. Doing neither means the
  stop condition can fire with nobody listening, and work
  continues on a moved or solved puzzle. This is the
  cheapest watch of the three to keep and the most
  embarrassing to miss.
- **Trigger-only becomes fiction.** Triggers do not detect
  themselves. With no detector at all, "we will act when a
  trigger fires" is unfalsifiable bookkeeping: the gate
  state (Batches 55–58 GATE-CLOSED-SKIP, Batch 58
  trigger-gated) can never legitimately change, in either
  direction.
- **Gap legs never close.** The 7 named legs (537) stay
  open forever, so SURFACE-NULL stays forbidden forever —
  acceptable if stated, corrosive if a later synthesis
  quietly upgrades inconclusive to null because "we
  haven't seen anything in weeks" (weeks in which nobody
  looked).

Net: doing neither is cheap in expectation and expensive
in the tail, and the tail is precisely the scenario the
whole watch apparatus exists for. It is a defensible choice
only if made explicitly as "accept unbounded latency",
not dressed up as trigger-only.

## Recommendation: trigger-only recheck, with a named detector

1. **No fixed-interval 10-seat watch rounds.** The measured
   marginal yield is delta 0 at 10 seats/round; do not
   re-run Batch 51/54 shape on a calendar.
2. **Cheap single-seat detectors instead** (each 1 seat,
   counts only, escalate only on delta ≠ 0):
   - Prize: one explorer recheck (two-source, as seat 502)
     — binary, minutes, closes the stop-condition risk.
     This is the only leg worth any regular cadence, and
     even it can ride along with any other seat's round
     rather than owning a batch.
   - Breakdown/index: one search seat, but **not before**
     the "sometime next week" window has plausibly opened
     **plus** the ≥~1.5-day index lag; checking inside the
     lag is paying for a known null.
3. **Escalation triggers** (any one reopens a full round,
   sized to the material, fail-closed per seat 539):
   breakdown or author post landed verbatim with a
   parameter slot filled (302/386 template); parent
   live-browser X leg returns new top-level/reply material;
   mirror PNG obtained; video metadata leg unblocked
   (429 lifted); Reddit-native leg run; prize movement or
   claimed solve (stop-and-report first, no LR).
4. **Until a trigger fires:** weights verbatim K 6.4 /
   P 5.5 / N 88.1, LR=1, SURFACE-INCONCLUSIVE stands,
   SURFACE-NULL remains forbidden, gated batches stay
   GATE-CLOSED-SKIP. Silence under trigger-only watch is
   recorded as "no detector fired", never as evidence of
   absence.
5. **Re-price cadence only on evidence:** if a detector
   round ever returns delta ≠ 0, or the breakdown window
   passes entirely with the index caught up and still
   nothing landed, that is new information and the ledger
   should be re-opened then — not before.

## Counts

Candidates checked **0**, hits **0**, NOT SOLVED.
New searches by this seat: **0** (none needed; none run).
Watch rounds costed: 2 (20 seats, delta 0, LR=1 both).
Recommendation: **trigger-only recheck with named
single-seat detectors; no calendar-cadence full-batch
watch; doing neither rejected unless unbounded detection
latency is accepted explicitly.**
