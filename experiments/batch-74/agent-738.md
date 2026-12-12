# Seat 738 — Detector failure modes: UNRUN, not null (Batch 74)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Weights unchanged verbatim: **K 6.4 / P 5.5 / N 88.1**, LR = 1.
Design/paper only: no detector, sweep, lookup, search, fetch,
oracle, or gated execution was run by this seat; no shared file
edited; no commit. Counts/hits only; no fragment/scalar/key
material. HEAD at tasking `3853792`, cumulative 620 agents,
Batch 73 SKELETONS-READY / none instantiated.

ROSTER8 Batch 74 line: "Detector failure modes:
429/index-blindness/cached-crawl null-by-construction flagged
UNRUN not null." Batch 74 is TRIGGER-WATCH design, no flip path,
no sweep. Sibling seats 731–737/739/740 were not in tree when
this was written; this seat supplies the outcome vocabulary
they (and the seat-736 ledger, seat-739 checklist) should use.
Where a sibling wording conflicts, the stricter reading wins:
anything not demonstrably a valid measurement is UNRUN.

## Verdict

**FAILURE-MODE TAXONOMY READY — a detector that could not see
its target has not measured zero; it has not measured.**
Every failure mode below records as **UNRUN** (with a named
subreason), never as null, delta 0, silence-as-absence, or
evidence for SURFACE-NULL. SURFACE-INCONCLUSIVE stands;
SURFACE-NULL remains forbidden while the seat-537 legs are
unrun (ROSTER8 header; Batch 69 README).

## 1. The core distinction: three outcomes, only two are data

| Outcome | Meaning | Delta field | Weight |
|---|---|---|---|
| **FIRED** | Valid instrument observed the target and found delta != 0 | the counted delta | per seat-586 §3 escalation (seat 735) |
| **RUN-NULL** | Valid instrument observed the target, in-window and complete, and found nothing new | `0`, with instrument/window/scope stated | monitored silence only; still not SURFACE-NULL while other legs unrun |
| **UNRUN** | No valid observation of the target was made — not attempted, blocked, blind, stale, wrong-target, or partial | **blank / `—`, never `0`** | LR = 1; obligation remains owed |

The delta-field rule is the load-bearing one. `0` is a
measurement claim. Writing `0` for an unmade observation
manufactures a negative result that later seats will cite,
sum, and eventually mistake for a closed leg — exactly the
drift seat 686 documented for the prize ("unmoved" restated
for five batches on a Batch 51 measurement, boundary rechecks
since Batch 61 = 0). Restatement is not remeasurement;
attempted is not run; run-invalid is not run-null.

## 2. When is a null valid? (all five required)

A detector may record RUN-NULL only if **all** hold, each
stated in the record; failure of any one ⇒ UNRUN:

1. **Instrument can see the target class.** A positive control
   (known-present item of the same class, same route) is
   visible, or the route is direct (e.g. parent explorer fetch
   of the named target), not an index known blind to it.
2. **Target identity verified.** The thing observed is the
   named target (the prize address, the 1 known video, the
   named thread/account), not a same-shaped neighbour.
3. **Freshness.** Observation/crawl timestamp is after the
   event window it claims to cover, including index lag
   (breakdown: promised window + >= ~1.5-day lag, seat 733).
4. **Completeness of the named scope.** The whole pre-named
   scope was observable (e.g. replies, not only top-level
   posts; both prize sources, seat 732), not a visible subset.
5. **No blocking response.** No 429, login wall, truncation,
   or partial render stood between instrument and target.

## 3. Failure-mode taxonomy (all ⇒ UNRUN)

| # | Mode | Signature | Subreason code | Precedent |
|---|---|---|---|---|
| F1 | **Rate-limit / block (429)** | HTTP 429 or equivalent throttle; target neither confirmed present nor absent | `UNRUN-429` | Seat 683: video metadata 429 through the 6th seat at Batch 54, carried UNRUN not null; "a 429 proves neither existence nor deletion" |
| F2 | **Index-blindness** | Search index cannot see the surface; positive controls fail; zeros repeat identically | `UNRUN-BLIND` | Seat 684: Reddit-native leg, public index effectively blind to reddit.com; 5 censuses = one blind instrument re-read, not independent negatives, LR ~1 |
| F3 | **Cached-crawl / stale copy** | Aggregator/cache copy predates the material or the repo; delta 0 guaranteed before looking | `UNRUN-STALE` | Seat 685: cached-crawl null-by-construction flagged, no calendar re-crawl; aggregators stale, repo ahead of all copies (seat 689 U5/U6) |
| F4 | **Wrong-target return** | Query returns neighbours/other entities; named target absent from results | `UNRUN-WRONG-TARGET` | Seat 686: one authorised prize search returned other addresses only; recorded "UNRUN — not unmoved", no second check, no constructed URL |
| F5 | **Too-early window** | Detector run before the promised window + index lag could plausibly surface the material | `UNRUN-EARLY` | Seat 687 / ROSTER8 header: breakdown silence before window+lag is unmonitored, INTAKE-NOT-LANDED carried; last breakdown detector run = Batch 54 |
| F6 | **Access-shaped partial** | Route sees a subset only (no replies, no native search, login-walled remainder) | `UNRUN-PARTIAL` | Seat 682: X replies LEG-CARRIED-UNRUN, 0 viewed; top-level visibility would not close the replies leg |
| F7 | **Not attempted / no trigger** | Detector correctly did not ride this boundary, or no unblock was forwarded | `UNRUN-NOT-RUN` | Seats 683/684/685 else-branches: no unblock forwarded, no sweep run, silence = "no detector fired" |
| F8 | **Invisible-by-construction scope** | Query terms/scope cannot match the material even if present (e.g. video omitting token/handle/address from title/description) | `UNRUN-BLIND` (scope variant) | Seat 689 U5/U6: wider video surface invisible by construction to title/description search |

F8 is F2 at scope level: the instrument works, the query
cannot hit. Both are blindness, both LR ~1, both fixed only
by changing instrument or scope under a named trigger —
never by repetition.

## 4. Rules per mode

**429 (F1).** Record attempt count, route, and date; the leg
stays owed and named. No retry loop, no hammering, no
route-shopping within the same boundary to force a result
(seat 686's one-check discipline generalises). Repeated 429s
do not accumulate as evidence in either direction and do not
escalate scope. The clearing event — a recorded non-429 fetch,
ideally parent live-browser — is itself the named trigger
(ROSTER8 header lists "video 429 lifted" as an escalation
delta); only then does classification run, and only on the
forwarded material. A deleted/unreachable outcome on a valid
fetch closes the leg only as unrecoverable-by-that-route,
never as SURFACE-NULL (seat 683 fork, step 3).

**Index-blindness (F2/F8).** Zeros from a blind instrument are
perfectly correlated: the *n*-th identical zero adds no
information over the first, so no count of them may be summed,
averaged, or cited as "checked *n* times, absent". The only
fix is an instrument change (parent live browser, the
surface's own native search) on a named trigger — breakdown
lands, prize moves, named solver claim — never a calendar
re-census (seat 684). Until then LR ~1 and the leg is carried
open and named, not dropped.

**Cached-crawl null-by-construction (F3).** Any aggregator/
cache observation must carry its crawl timestamp; if the copy
predates the event, the trigger, or the repo state it is
compared against, delta 0 was guaranteed in advance and the
record is `UNRUN-STALE`, however clean the page looked.
Freshness alone closes nothing either (seat 689): a fresh
crawl of a surface with no trigger fired is still not owed,
and running it on a calendar manufactures "no delta"
observations (seat 685). Aggregator delta checks run only
scoped to fired material.

**Wrong-target / early / partial / not-run (F4–F7).** Same
disposition, cheaper to state: the observation does not cover
the named target/window/scope, so nothing was measured.
`UNRUN-EARLY` additionally must not be re-run immediately to
"fix" it — the window+lag rule (seat 733) is the schedule;
an early run consumes a boundary slot without discharging
the obligation. `UNRUN-PARTIAL` may record what the visible
subset contained, labelled subset-only, but the leg's delta
field stays blank until the full named scope is observable.

## 5. Recording format (for seat 736 ledger / seat 739 checklist)

One line per detector per boundary it was considered for:

```
detector | boundary | attempted? | instrument/route |
target-identity check | positive control / freshness |
outcome: FIRED | RUN-NULL | UNRUN-<subreason> |
delta (blank unless FIRED/RUN-NULL) | owed? next trigger
```

Anti-upgrade rules, binding on synthesis seats:

- UNRUN lines never convert to delta 0 in any table, README,
  or cumulative count; "detectors run" counts only FIRED and
  RUN-NULL lines. Attempts are counted separately, as
  attempts (seat 686: "1 attempted, UNRUN").
- Monitored silence = RUN-NULL lines only. Unmonitored or
  UNRUN silence is never upgraded, however long it lasts
  (ROSTER8 header; seat 687).
- No UNRUN outcome moves weights, fires or discharges a
  trigger, routes to a late-run batch, or counts toward
  SURFACE-NULL. The obligation it failed to discharge stays
  owed with its original owner and close trigger.
- A failure mode is not itself a delta != 0 and does not
  escalate under seat 735 — except its *clearing* where the
  roster names it (429 lifted, Reddit-native run becoming
  possible, mirror PNG landing via parent leg, seat 734).
- Failure never authorises widening: no broader sweep, no
  extra seats, no calendar cadence as compensation. Cost cap
  (seat 737) counts attempts; UNRUN does not earn a retry
  seat at the same boundary.

## 6. Per-detector failure map (Batch 74 census, seat 731)

| Detector | Likely failure modes | Valid-null requires |
|---|---|---|
| Prize two-source recheck (owed since seat 686) | F4 wrong-target (search route, proven), F3 stale explorer copy, F1 throttle | Parent explorer fetch, both sources, target identity + counts vs seat-502 baseline; moved = stop-and-report (seat 732) |
| Breakdown/index search | F5 early, F2 index lag/blindness, F3 cached index | Window + >= ~1.5-day lag elapsed, one search seat per boundary at most (seat 733) |
| Parent X leg (replies/mirror/promise/row12) | F6 partial, F7 not forwarded | Parent outcome forwarded with provenance; seat never claims it (seat 734) |
| Video metadata (1 known video) | F1 429 (standing), F8 scope blindness beyond it | Recorded non-429 fetch of that one video's public metadata (seat 683 fork) |
| Reddit-native | F2 index-blindness (standing) | Route that can see reddit.com, on named trigger only (seat 684) |
| Aggregator/alliance/privatekeys/agntn | F3 cached-crawl (standing) | Detector/new-material firing first; crawl timestamp after fired material (seat 685) |

## Counts

Candidates checked **0**, hits **0**, NOT SOLVED.
Detectors run by this seat: **0**. Failure modes catalogued:
**8** (F1–F8), all dispositioned UNRUN-not-null. Precedents
cited: seats 682, 683, 684, 685, 686, 687, 689 (Batch 69).
Weights K 6.4 / P 5.5 / N 88.1 verbatim, LR = 1.
SURFACE-INCONCLUSIVE stands; SURFACE-NULL forbidden.

## Next step

Seat 740 synthesis: adopt the FIRED / RUN-NULL / UNRUN-*
vocabulary and blank-delta rule into the Batch 74 protocol,
or name the gap. No detector is run, owed-discharged, or
re-scheduled by this seat.
