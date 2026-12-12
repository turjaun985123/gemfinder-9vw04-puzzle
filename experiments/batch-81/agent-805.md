# Seat 805 — Video-429 / Reddit-native detector state (Batch 81)

**Verdict: UNRUN — both legs carried, neither null. Candidates
checked: 0. Hits: 0. NOT SOLVED.** Weights K 6.4 / P 5.5 / N 88.1
verbatim, LR = 1, Δ = 0. Paper only: no detector, search, fetch,
lookup, oracle, or gated execution run by this seat; no web browsing;
no shared file edited; no commit/push. Counts/hits only.

Basis: Batch 74 seats 731 (detector census, D4/D5), 738 (failure-mode
taxonomy), 739 (boundary checklist), 735/736/740 (escalation/ledger/
synthesis wording), read by grep for `429`/`Reddit`. Parent report
today (2026-12-12): **no instrument change and no trigger change**
for either leg. That report is a restatement of state, not a detector
run and not a firing (seat 731 definitions).

## State of record

| Detector | State today | Subreason (seat 738) | Delta | Next trigger (unchanged) |
|---|---|---|---|---|
| D4 Video metadata (1 known video) | **UNRUN** — HTTP 429 through the 6th seat at Batch 54; title/channel/date/description still unverified; retries since: 0, firings: 0 | `UNRUN-429` (F1 rate-limit/block), compounded by `UNRUN-NOT-RUN` (F7: no unblock forwarded, no retry authorised) | blank / `—`, never `0` | Forwarded unblock: a recorded non-429 fetch of that one video's public metadata (parent live-browser is the only retry route), or an explicit owner/parent line authorising that single retry; standalone ride only if a parent leg is already requested *and* new material cites the video (seat 739 §2) |
| D5 Reddit-native | **UNRUN** — native runs: 0, firings: 0; seat 426 weak negative only; A/B/E = 0/0/0 from a blind instrument | `UNRUN-BLIND` (F2 index-blindness), compounded by `UNRUN-NOT-RUN` (F7: no named trigger, no native route run) | blank / `—`, never `0` | Named trigger only — breakdown lands (esp. referencing Reddit), prize moves, a named solver claim surfaces elsewhere, or Gate A venue check if venue V6 — **plus** a route that can actually see reddit.com (parent live browser or Reddit's own search) |

## Why neither leg may be recorded as null

- **Video-429 is null-by-construction if entered as zero.** A 429
  proves neither existence nor deletion (seat 638 via 683, carried in
  731/738); the target was never observed, so seat 738's valid-null
  bars 1 (instrument can see target), 2 (target identity verified),
  and 5 (no blocking response) all fail. "429 not lifted" is a
  statement about the instrument, not about the video. Further 429
  on a future authorised retry would keep it `UNRUN-429`; only a
  valid non-429 fetch can close it (run-and-theme-only at LR = 1,
  parameter-bearing routed per seat 539, or
  unrecoverable-by-that-route if deleted/unreachable — never
  SURFACE-NULL).
- **Reddit index-blindness is null-by-construction if entered as
  zero.** The public index is effectively blind to reddit.com
  (positive controls fail; seats 426/684 via 731/738): the 5 prior
  censuses (084/185/265/325/426) are one blind instrument re-read,
  not five independent negatives, LR ~1. A sixth re-read would be a
  perfectly correlated zero and is forbidden spend. Seat 738 bars 1
  and 4 fail; the zeros are a statement about the index, not about
  the author or the surface. Only an instrument change on a named
  trigger can produce a real RUN-NULL or firing for this leg.
- **No-change-today adds no observation.** With no instrument change
  and no trigger change reported, today contributes no run, no
  firing, and no monitored silence for either leg. Unmonitored
  silence is never evidence of absence; SURFACE-INCONCLUSIVE stands
  and SURFACE-NULL remains forbidden while these (and the other
  seat-537) legs are unrun. Neither leg rides a boundary by default
  (seat 739): the boundary line for both is `none` by design, and
  that `none` records as UNRUN above, not as delta 0.
- **Failure is not a delta and earns no retry.** Per seat 738 §5,
  these UNRUN lines do not move weights, fire or discharge a
  trigger, escalate under seat 735, or authorise widening, a
  calendar cadence, or a compensating sweep. Only the *clearing*
  events named in the table (429 lifted / Reddit-native run becoming
  possible on trigger) are escalation deltas. The obligations stay
  owed, open, and named — not dropped, not nulled.

## Counts

Candidates checked **0**, hits **0**, NOT SOLVED. Detectors reviewed
**2** (D4 video-429, D5 Reddit-native); detector runs by this seat
**0**; firings **0**; both legs **UNRUN** (`UNRUN-429` / `UNRUN-BLIND`,
each compounded by `UNRUN-NOT-RUN`), delta blank, never null.
Weights K 6.4 / P 5.5 / N 88.1 verbatim, LR = 1.
SURFACE-INCONCLUSIVE stands; SURFACE-NULL forbidden.
