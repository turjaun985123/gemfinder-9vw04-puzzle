# Seat 739 — Coordinator boundary checklist, Round 8 (Batch 74)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
HEAD `3853792`, cumulative 620 agents entering Batch 74.
Weights unchanged verbatim: **K 6.4 / P 5.5 / N 88.1**, LR = 1.
TRIGGER-WATCH design/paper only: no detector, sweep, lookup, oracle
or gated execution run by this seat; no shared-file edit, no commit.
Counts/hits only; no candidate/fragment/scalar/key material.

Sources read: `agents/ROSTER8.md` (header, Batch 74, Batches 75–80),
`experiments/batch-72/agent-714.md` (window/lag dates),
`experiments/batch-73/README.md` (SKELETONS-READY, carried state).
**Sibling-conditional:** seats 731–738 had not landed when this was
written; detector definitions (731–734), escalation routes (735),
silence-ledger format (736), cost cap (737) and failure modes (738)
are taken from the roster lines only. Where a sibling lands a
stricter cap/rule than below, the stricter rule wins and this
checklist is re-read against it before first use.

## 0. Rules that bind every line below

1. **A batch boundary is not a date.** Batches 71–73 closed inside
   the promise window; 75–80 may too. A detector whose eligibility
   is date-gated rides a boundary only if the date condition also
   holds — otherwise it is recorded `DEFERRED-DATE`, never forced,
   and never silently dropped (see date boundaries, §2).
2. **Breakdown/index dates (seat 714, verbatim):** promise Sat
   2026-12-12; narrow window Mon 2026-12-14 – Sun 2026-12-20,
   silence first meaningful ~Tue 2026-12-22; loose window
   ~2026-12-19 – ~2026-12-25, ~2026-12-27. Earliest sensible index
   check ~Wed 2026-12-16 is **find-only** (a hit counts, silence
   means nothing, window still open). One search seat per milestone
   at most — milestones are 12-16 (find-only), 12-22 (narrow
   expiry), 12-27 (loose expiry); a milestone already searched is
   not re-searched at the next boundary. That is the whole cadence:
   ≤3 breakdown search seats in December, however many boundaries
   occur.
3. **Prize is the only regular-cadence leg** (ROSTER8 header):
   two-source explorer recheck, owed since Batch 69 seat 686,
   parent fetch flagged — never performed or claimed by a seat.
   It rides a boundary unless a fresh two-source result already
   landed the same calendar day (+06), in which case the line
   records `CARRIED-FRESH` with that date instead of re-fetching.
4. **Parent legs** (X top-level+replies, mirror PNG, promise
   screenshot, row12) are requested **once, bundled**, then only
   re-requested on a named trigger below — not re-asked at every
   boundary. **Video-429 and Reddit-native ride no boundary by
   default**; they fire only on their named triggers (§2), else
   the line says `none`. No detector becomes a calendar surface
   round by accretion (seat 737 cap, sibling-conditional).
5. **Skipped gated batches still have boundaries.** If 75/76/77/78/
   79 records GATE-CLOSED-SKIP, its seats stay uncounted and the
   boundary checklist line still applies before the next launch;
   a detector riding that boundary does not resurrect skipped
   seats. A breakdown search seat, if actually spawned, counts as
   an agent that ran; a parent fetch is not a seat.
6. **Recording:** each boundary line is closed in the silence
   ledger (seat 736 format) as fired / `no detector fired`
   (only if actually run) / `UNRUN` / `DEFERRED-DATE` /
   `CARRIED-FRESH`. Unrun or date-deferred silence is unmonitored
   silence, never evidence of absence; `SURFACE-INCONCLUSIVE`
   stands, `SURFACE-NULL` forbidden. Any delta ≠ 0 pauses the
   next launch: stop-and-report first (prize movement above all),
   then seat-586 §3 routing to late-run 61/48/58 or pre-emption
   per seat 735 — the checklist never routes around a firing.

## 1. The checklist — one line per Round 8 boundary

- **71→72, 72→73, 73→74 (already passed):** no detector rode any
  of them and none is claimed retroactively; prize recheck and
  parent legs carried owed/unmonitored into Batch 74, breakdown
  `DEFERRED-DATE` (all three boundaries inside the promise
  window + lag), video/Reddit none.
- **74→75:** prize two-source parent fetch requested (owed since
  seat 686 — this is the boundary it stops being merely "owed"
  and becomes a dated request) + one bundled parent-leg request
  (X replies / mirror PNG / promise screenshot / row12);
  breakdown one search seat **only if** date ≥ 2026-12-16
  (find-only until 12-22), else `DEFERRED-DATE`; video/Reddit none.
- **75→76:** prize rides unless `CARRIED-FRESH` same-day (if the
  74→75 request is still unanswered, re-flag it once as overdue,
  do not spawn a seat for it); breakdown only if an unsearched
  milestone (12-16 / 12-22 / 12-27) has been reached; parent legs
  not re-requested; video/Reddit none. Applies identically if
  Batch 75 GATE-CLOSED-SKIPs.
- **76→77:** prize rides unless same-day fresh — but if Batch 77
  is actually launching, seat 767's in-batch prize re-verify
  satisfies this line, no duplicate fetch; breakdown milestone
  rule as above; parent X leg re-requested only if a breakdown
  hit landed or the 77 launch audit needs the unanswered leg
  named as its blocker; video/Reddit none.
- **77→78:** if 77 ran, prize already covered by seat 767
  (`CARRIED-FRESH` with its date) and breakdown search becomes
  reply/intake-watch only if material landed — otherwise no new
  detector; if 77 GATE-CLOSED-SKIPs, prize cadence + breakdown
  milestone rule apply as at 75→76; video/Reddit none either way.
- **78→79:** prize rides (decision-pack freshness for seat 788's
  watch ledger — a stale prize line must not enter Batch 79);
  breakdown milestone rule; parent legs: status recorded for the
  ledger, one re-request only for a leg still owed *and* named
  in the Batch 79 pack; video/Reddit none.
- **79→80:** prize rides unless same-day fresh; breakdown
  milestone rule; no new parent-leg request unless a Gate A line
  landed in Batch 79's window, in which case §2 pre-post line
  replaces this one; video/Reddit none.
- **80→Round 9:** prize two-source fetch as the closing state of
  record; breakdown milestone rule, with any unreached milestone
  (e.g. 12-27 if Round 8 ends early) handed to seat 800's Round 9
  roster as a dated trigger, not dropped; silence ledger closed
  for the round (monitored vs unmonitored distinguished);
  video/Reddit none.

## 2. Off-roster boundaries (same one-line discipline)

- **Date boundary (2026-12-16 / 12-22 / 12-27):** if no batch
  boundary falls on/after a milestone within ~1 day, the
  coordinator may spawn the single breakdown search seat at the
  milestone itself rather than waiting for a batch — and then
  that milestone is spent; the next batch boundary does not
  repeat it. If batches are paused past 12-27 with no search run,
  silence stays unmonitored and is recorded as such, never
  upgraded.
- **Late-run pre-emption boundary (46–49, 55–58, 61, 63, 67):**
  prize recheck first, before the late batch launches (moved =
  stop-and-report, late batch does not launch); the detector or
  gate that fired is the intake — no additional sweep rides
  alongside; breakdown search only if the trigger *is* the
  breakdown, and then capture/dedupe belongs to late-run 61 /
  Batch 77, not an extra seat.
- **Gate A pre-post boundary (only if an owner line approves
  posting):** seat 714 §4.4 check-before-post in full — fresh
  prize recheck, breakdown detector state, HINTS.md delta since
  draft, existing-thread parent check on the chosen venue
  (Reddit-native fires here if venue V6; X-replies leg if
  V1/V2); video-429 fires only if the post would cite the video.
  Any hit aborts or re-drafts per seat 714 §2 expiry rule.
- **Video-429 / Reddit-native standalone triggers:** video rides
  a boundary only when a parent leg is already being requested
  for another reason *and* new material cites the video;
  Reddit-native only on a breakdown hit referencing Reddit or
  the Gate A venue check above. Absent those, every boundary
  line reads `none` — by design, not by omission.

## 3. What this seat does not do

This checklist authorises no detector run, no parent request and
no launch; it tells the coordinator which single detector (if
any) is eligible at each boundary so that eligibility is decided
before the boundary arrives, not improvised at it. Total detector
cost if every eligible line fires: ≤3 breakdown search seats in
December + parent fetches (not seats) — inside any plausible
seat-737 cap; if 737 lands tighter, milestones are cut from the
find-only 12-16 line first, never from prize or the expiry lines.

**Verdict: CHECKLIST-READY (sibling-conditional on 731–738) —
every Round 8 boundary has exactly one detector line, breakdown
search is milestone-capped at 12-16/12-22/12-27 and date-gated
off early boundaries, prize rides on a same-day-fresh rule from
the owed 74→75 request, parent legs are bundled-once, and
video/Reddit default to none. Candidates checked 0, hits 0,
NOT SOLVED.**
