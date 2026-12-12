# Seat 733 — Breakdown detector protocol (Batch 74)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
HEAD `3853792`, cumulative 620 agents entering Batch 74.
Weights unchanged verbatim: **K 6.4 / P 5.5 / N 88.1**, LR = 1.
TRIGGER-WATCH design only: this seat designs the detector, it does
**not** run it. No search, sweep, lookup, oracle or gated execution
was performed; no shared-file edit; no commit from this seat.
Counts/hits only; no fragment/scalar/key material.

Sources read: `agents/ROSTER8.md` (header + Batch 74),
`experiments/batch-72/agent-714.md` (window/lag arithmetic),
`experiments/batch-69/README.md`, `experiments/batch-73/README.md`.
Sibling seats own the rest of Batch 74 and are referenced, not
pre-empted: census 731, prize detector 732, parent legs 734,
escalation table 735, silence ledger 736, cost cap 737, failure
modes 738, boundary checklist 739.

## 0. What this detector is, and its state on record

One public-index search seat whose only job is to notice whether
the author's promised breakdown has landed. The promise (seat 714
§0, from HINTS.md row 29): 2026-12-12 00:16 +06, status
`2131453014422716899`, "Sometime next week I'll do a fast breakdown
on the puzzle so far. Happy hunting".

State on record entering Batch 74: `INTAKE-NOT-LANDED`; Batch 69
seat 687 — 0 firings, **0 detector runs since Batch 54**; silence
to date is *unmonitored*, never evidence of absence;
`SURFACE-INCONCLUSIVE` stands, `SURFACE-NULL` forbidden while the
seat-537 legs are unrun (ROSTER8 header). Batch 73 carried the same
state unchanged. This protocol changes none of that; it only makes
future silence *monitored* silence, with named limits.

This detector is not: a surface sweep (the shape seat 586 retired
and ROSTER8 forbids re-running on a calendar), the parent X leg
(replies are index-blind; seat 734 owns that request format), the
prize recheck (seat 732), or intake/classification (late-run
Batch 61 / Batch 77, seats 302/538 taxonomy). A detector seat that
starts doing any of those has left its scope.

## 1. The timing rule: promised window + ≥~1.5-day index lag

Two constraints from the record bind every run:

- **Index lag ≥ ~1.5 days** (Batch 51 seat 501; Batch 54 seat 531,
  via seat 714 §1): the promise and grey-map posts themselves were
  unindexed at check. A public-index search inside the lag
  re-measures a blind index and returns absence by construction.
- **Detector rule** (seat 586, re-asserted in the ROSTER8 header):
  one search seat, *not before* the promised window has plausibly
  opened plus the ≥~1.5-day lag.

"Sometime next week" (promised Saturday 2026-12-12) has two paper
readings (seat 714 §1; neither asserted as the author's intent).
Weekdays re-verified for this seat:

| Reading | Window | First landing-detection run (window-open + lag) | Silence first meaningful (window-end + lag) |
|---|---|---|---|
| Narrow (next calendar week) | Mon 2026-12-14 – Sun 2026-12-20 | ~Wed 2026-12-16 | ~Tue 2026-12-22 |
| Loose (~7–13 days out) | ~2026-12-19 – ~2026-12-25 | ~2026-12-21 | ~2026-12-27 |

Rules derived from the table:

1. **No run before ~2026-12-16, full stop.** As of this seat
   (2026-12-12) the window has not even opened under either
   reading; a detector seat launched now could only manufacture a
   null-by-construction. Boundaries before the eligibility date
   record `NOT-YET-ELIGIBLE` (§4) — that is not a run and the seat
   is not counted.
2. **Landing-detection ≠ missed-declaration** (seat 714 §1). A run
   between window-open + lag and window-end + lag can only *find*
   a landed breakdown. Silence in that interval means "not yet
   indexed as landed", nothing more — the window is still open.
3. **Silence upgrades only at window-end + lag, under a named
   reading.** The recording must name which reading it is scored
   against. Silence on ~2026-12-22 is a (weak, index-qualified)
   schedule fact under the narrow reading and still mid-window
   under the loose one; recording it without the reading invites
   exactly the over-claim seat 714 warned against. Both readings
   stay on the record until one expires; the detector does not
   pick the author's intent.
4. **Spacing floor: no repeat run within <~1.5 days of the
   previous run.** The lag that justifies waiting before the first
   run also caps useful frequency after it: re-searching sooner
   re-measures substantially the same index state. This floor is
   what stops "one per boundary" (§2) becoming a sweep when
   batches turn over faster than the index does.

## 2. One search seat per boundary, at most

- A **boundary** is a coordinator integration point between
  batches (where seat 739's checklist is applied), not a moment
  inside a batch. The detector rides a boundary; it does not
  displace a rostered seat, interrupt an in-flight batch, or get
  counted unless it actually ran (ROSTER8: count only agents that
  actually ran).
- **At most one** breakdown-detector seat per boundary, and the
  §1 spacing floor applies on top: a boundary inside the floor
  records `SPACING-HOLD`, not a run.
- **Frozen query set.** The run executes a fixed, pre-registered
  query list and nothing else. Proposed frozen set (coordinator
  freezes verbatim before first run; this seat does not run it):
  (a) the promise status ID `2131453014422716899`; (b) the quoted
  promise phrase; (c) author identity + puzzle identifier `9vw04`;
  (d) author identity + "breakdown". Counts recorded per query:
  results returned, results new vs HINTS.md. **No query expansion
  on silence** — widening the net after a null is how a detector
  becomes the retired surface sweep by accretion (seat 737 caps
  the round-level cost; this rule caps the per-run shape).
- **No new surfaces.** Reddit, X replies, video, aggregators are
  other detectors/legs (731/734) with their own triggers. This
  seat searches the public index only; a result pointing at an
  index-blind surface is recorded as a pointer for the parent leg,
  not chased by the detector seat.
- **Timebox = one seat.** If the frozen set cannot be completed
  (error, 429, index failure), the run is `UNRUN` (§4), not
  extended, retried same-boundary, or quietly converted into a
  broader search. The next boundary's seat is the retry, subject
  to the spacing floor. Seat 738 owns failure-mode detail; the
  binding rule here is only: failure is recorded as unrun, never
  as null.

## 3. Preconditions checklist (fail-closed)

A detector seat may run at a boundary only if all hold; any
failure records the named non-run outcome instead of running:

1. Date ≥ first-eligibility (~2026-12-16) and ≥~1.5 days since
   the last run — else `NOT-YET-ELIGIBLE` / `SPACING-HOLD`.
2. No breakdown-detector seat already ran at this boundary.
3. The frozen query set is on record unchanged since freeze; any
   change is a coordinator amendment recorded before the run, not
   a detector-seat improvisation.
4. The breakdown has not already landed and been taken into
   intake — once fired-landed (§4), this detector **retires**;
   further material is second-wave intake (Batch 77) territory,
   not detector re-runs.
5. Prize state noted, not gated: the owed two-source prize
   recheck (seat 732; unmoved-as-last-measured Batch 51) does not
   block a *search*, but the run record states its status so a
   firing is never interpreted against a silently stale prize
   state. Prize movement, whenever found, is stop-and-report and
   pre-empts everything (ROSTER8 header).

## 4. Outcome taxonomy — silence = no-detector-fired

Every boundary produces exactly one recorded outcome:

| Outcome | Meaning | Weight / state effect |
|---|---|---|
| `FIRED-LANDED` | New breakdown material found on public index, not in HINTS.md | Stop-and-report to coordinator; provenance captured (URL, status/post ID, timestamp) and routed to intake (late-run 61 / Batch 77) for seat-302/538 classification. Detector retires. No weight movement by the detector itself. |
| `FIRED-OTHER` | New author material that is not the breakdown (e.g. a parameter-bearing statement) | Same routing as above; escalation per seat 735 / seat-586 §3. Detector does **not** classify parameter vs theme beyond "new and author-attributed". |
| `NO-DETECTOR-FIRED` | Frozen set completed, 0 new material | Silence. See below. |
| `UNRUN` | Search could not complete (429/error/index failure) | Establishes nothing. Never recorded as silence or null. |
| `NOT-YET-ELIGIBLE` / `SPACING-HOLD` | Timing rule forbade the run | Not a run; seat uncounted; silence remains unmonitored for that boundary. |

**Silence semantics (the core rule of this seat).**
`NO-DETECTOR-FIRED` is recorded as exactly that phrase and
nothing stronger:

- It is **never evidence of absence**: not of the breakdown, not
  of author activity, not of anything on index-blind surfaces
  (X replies, DMs, deleted/edited posts, anything inside the
  ~1.5-day lag). `SURFACE-INCONCLUSIVE` stands; `SURFACE-NULL`
  stays forbidden.
- `INTAKE-NOT-LANDED` may be re-asserted only in index-qualified
  form: "not landed on public index as of <date>, reading
  <narrow|loose>, lag state <mid-window|post-window-end+lag>".
  Mid-window silence does not even support that much beyond
  "not yet indexed".
- LR = 1. Weights K 6.4 / P 5.5 / N 88.1 do not move on silence,
  on a firing, or on any count this detector produces; movement
  requires classified intake material under its own caps
  (seat-386), which is not this seat.
- **Monitored vs unmonitored silence are different records.**
  Boundaries with a completed run produce monitored silence;
  boundaries skipped, held, or unrun produce unmonitored silence
  and are never upgraded retroactively (seat 736 owns the ledger
  format; the distinction itself is binding here). The Batch 69
  state — 0 runs since Batch 54 — is the cautionary example:
  fifteen batches of silence that prove nothing because nobody
  was watching.

## 5. Cadence over time, and when the detector stops

- **2026-12-12 → ~2026-12-16:** no runs. `NOT-YET-ELIGIBLE`.
- **~2026-12-16 → window-end + lag (per reading):** at most one
  run per boundary, spacing floor ≥~1.5 days, landing-detection
  only. Expected yield is a firing or uninformative silence; both
  are recorded the same way.
- **Post window-end + lag:** silence becomes the weak schedule
  fact of §1 rule 3. This is also precondition (c) of seat 714's
  posting option T1 — but this protocol authorises no post;
  publication remains a Gate A owner line (Batch 72 seat 718),
  and detector silence under one reading must not be presented to
  the owner as silence under both.
- **After both readings expire (~2026-12-27) with continued
  silence:** the detector does not acquire a calendar of its own.
  It continues at most one-per-boundary only while the
  coordinator re-justifies it at each synthesis/decision-pack
  point (Batches 79/80); absent re-justification it lapses to
  unmonitored, recorded as such. "Author will never post" is not
  a conclusion this detector can ever reach — late landing stays
  possible, which is precisely why expiry is a cost decision
  (seat 737), not a factual one.
- **Immediate retirement:** on `FIRED-LANDED`, on prize movement,
  or on any pre-emption event in the ROSTER8 header (hit,
  parameter-bearing statement, bar-passing separation). The
  detector never competes with the thing it was watching for.

## 6. Run record (minimum fields; seat 736 owns the ledger)

Date/time (+06) · boundary ID · reading(s) in force · lag state ·
queries run (count, frozen-set version) · results returned
(count) · new vs HINTS.md (count) · outcome code (§4) · prize
recheck status noted · provenance pointers if fired. Counts only;
no candidate/fragment/scalar/key material ever enters the record.
A run missing any field is treated as `UNRUN` for silence
purposes — an unrecorded watch is an unmonitored one.

## 7. What this protocol does not do

It does not search today, authorise a search today, classify
anything, contact the author, publish anything, move weights, or
close any seat-537 leg. It does not make silence meaningful
before ~2026-12-22 (narrow) / ~2026-12-27 (loose), and after
those dates it makes silence only weakly, index-qualifiedly
meaningful. The first eligible run is a coordinator boundary
decision under seat 739's checklist, on or after ~2026-12-16.

**Verdict: PROTOCOL-DESIGNED — promised-window + ≥~1.5-day
index-lag eligibility (first run ~2026-12-16, silence meaningful
~2026-12-22 narrow / ~2026-12-27 loose), one search seat per
boundary at most with a ≥~1.5-day spacing floor and frozen query
set, silence recorded strictly as no-detector-fired (LR = 1,
SURFACE-INCONCLUSIVE stands). Detector not run by this seat.
Candidates checked 0, hits 0, NOT SOLVED.**
