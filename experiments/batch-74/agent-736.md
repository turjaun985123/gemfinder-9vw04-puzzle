# Seat 736 — Monitored-silence ledger format (Batch 74)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
HEAD `3853792`, cumulative 620 agents entering Batch 74
(Batch 73 close). Weights K 6.4 / P 5.5 / N 88.1 verbatim, LR = 1.
TRIGGER-WATCH design only: **no detector, sweep, lookup, oracle, or
gated execution was run by this seat**; no shared file edited, no
commit. Counts/hits only; no candidate/fragment/scalar/key material.

Sources read: `agents/ROSTER8.md` header + Batch 74 section;
`experiments/batch-68/README.md`, `batch-69/README.md`,
`batch-73/README.md`; watch precedents seats 677, 686, 687.

## Verdict

**LEDGER-FORMAT-READY (paper).** One row per detector per batch
boundary, append-only, with a controlled `silence_class` vocabulary
in which monitored silence must be *earned* by a completed, capable
run — and every other state (no run, restatement, failed attempt,
blind instrument, unreturned parent leg, gate skip) is recorded as
unmonitored and can never be upgraded by repetition, age, or
restatement. Current state on the record read: **all watch silence
is unmonitored** (prize unrechecked since Batch 51; breakdown
detector unrun since Batch 54; X/video/Reddit legs UNRUN/carried),
SURFACE-INCONCLUSIVE stands, SURFACE-NULL forbidden.

## 1. Why a format, not prose

Seats 677/686/687 each had to reconstruct, by hand, that "0 firings"
rested on "0 runs" — and that restatements of Batch 51/54 records
had been quoted for ~15 batches without adding an observation. Prose
lets that drift back ("prize unmoved" shedding its Batch 51 date).
The ledger makes the run/firing/silence triple a required,
checkable row, so a future seat reads coverage off the table instead
of re-deriving it — and cannot mistake a stack of restatements for
monitoring.

## 2. Definitions (normative)

- **Boundary** — a batch close/launch point (including a
  GATE-CLOSED-SKIP advance and a late-run queue point). Boundaries
  are the only ledger timestamps; mid-batch events are recorded at
  the next boundary, with their own event time in the row.
- **Detector run** — an actual check, by its named owner, of a
  surface that could return delta ≠ 0 (seat 687 definition carried).
  A restatement, a skip record, a request to the parent, and a
  design seat are **not** runs.
- **Firing** — a run (or landed artefact) returning delta ≠ 0.
  Firings leave the ledger's silence columns entirely and route per
  seat 735's escalation table / seat-586 §3; the row records the
  route taken, counts only.
- **Monitored silence** — a completed run returning delta 0 where
  the instrument is shown capable of seeing the thing watched for,
  over a stated scope, at a stated time. It asserts exactly:
  "delta 0, in this scope, as of this time." Nothing wider, nothing
  about the interval before or after (no detector here is
  continuous), and never SURFACE-NULL while seat-537 legs are unrun.
- **Unmonitored silence** — no detector fired *and* no capable run
  covers the boundary. Recorded in exactly those words: "no
  detector fired." It is not evidence of absence, does not
  compound across boundaries, and moves no weight (LR = 1).

## 3. Row schema — one row per detector per boundary

Proposed home: a single append-only `experiments/watch-ledger.md`,
**coordinator-written at integration**; seats propose their row(s)
inside their own agent file (parallel seats never edit the shared
ledger). Until the coordinator creates it, each batch README carries
that boundary's rows verbatim. Corrections are superseding rows
referencing the corrected row; history is never edited in place.

| Field | Rule |
|---|---|
| `boundary_id` | e.g. `B74-close`; skips included (`B67-skip`) |
| `boundary_time_utc`, `head`, `cumulative` | as of the boundary |
| `detector_id` | stable ID from seat 731's census (proposed: `D-PRIZE`, `D-BREAKDOWN`, `D-XLEG`, `D-VIDEO`, `D-REDDIT`; parent sub-legs mirror-PNG/promise/row12 as `D-XLEG.*` or siblings per 734) |
| `due` | `DUE` / `NOT-DUE(trigger named)` / `OWED-SINCE-<boundary>` |
| `owner` | seat / parent / coordinator — a parent leg is owned by the parent, never claimed by a seat |
| `run_status` | controlled vocabulary, §4 |
| `run_time_utc` | required iff a run completed; blank otherwise (never back-filled from boundary time) |
| `instrument_scope` | sources actually checked + scope covered, counts only (e.g. prize: two explorers, counts; breakdown: N searches, index only) |
| `capability_check` | why this run could have seen a firing (positive control / known-item indexed / two-source agreement); blank ⇒ cannot be monitored |
| `delta` | `0`, `≠0 (counts)`, or `UNESTABLISHED` |
| `silence_class` | controlled vocabulary, §4; blank is a ledger defect |
| `evidence` | pointer to the seat/file that ran or restated it |
| `next_trigger` | what makes it due again; `none — trigger-only` is valid |
| `escalation` | route if fired; `none` iff delta 0/unestablished |

Per-boundary summary line (counts only, reconciled against rows):
`detectors N · due N · runs completed N · firings N ·
monitored-silent N · unmonitored N · unrun/inconclusive N`.
Coverage counts are descriptive bookkeeping, never evidence.

## 4. Controlled vocabulary

`run_status` ∈ {`RAN`, `ATTEMPTED-UNRUN`, `NOT-RUN`,
`REQUESTED-AWAITING-PARENT`, `RESTATEMENT-ONLY`, `NOT-DUE`}.

`silence_class` ∈ {
`FIRED` (not silence; escalation required),
`MONITORED-SILENCE` (RAN + delta 0 + capability check + scope + time),
`UNMONITORED-SILENCE` (NOT-RUN / RESTATEMENT-ONLY / NOT-DUE),
`UNRUN-NOT-NULL` (ATTEMPTED-UNRUN, 429, fetch established nothing —
seat 686's prize attempt is the type specimen),
`INCONCLUSIVE-BLIND` (ran, but instrument cannot see the venue —
index excluding the watched posts, seat 687; Reddit index-blindness),
`AWAITING-PARENT` (requested, not returned; unmonitored until the
parent result lands, then re-rowed at the next boundary)
}.

Seat 738's failure modes map onto `UNRUN-NOT-NULL` /
`INCONCLUSIVE-BLIND`; a failure mode with no mapping is a format
gap for seat 740, not a new silence class invented mid-row.

## 5. Anti-upgrade rules (the point of the ledger)

1. **Restatements add rows, not observations.** N
   `RESTATEMENT-ONLY` rows citing one Batch 51/54 measurement are
   one observation, N boundaries old. The `evidence` pointer must
   cite the original measurement, so the age is visible in the row.
2. **Age is staleness, not confidence.** "Unmoved-as-last-measured
   <date>" is the only licensed prize phrasing until a run lands;
   elapsed batches/time never raise a silence class.
3. **Failed ≠ null.** `ATTEMPTED-UNRUN` (search established
   nothing, 429 not lifted, cached crawl) records delta
   `UNESTABLISHED`; it discharges no due-ness — `due` becomes
   `OWED-SINCE-<boundary>` and stays owed (prize: owed since
   seat 686).
4. **Blind ≠ silent.** A run whose instrument excludes the venue
   is `INCONCLUSIVE-BLIND`, even with delta 0 on what it can see.
   Partial scope monitors only that scope; the row's
   `instrument_scope` bounds every later quotation of it.
5. **Requested ≠ returned.** A parent leg (X replies, mirror PNG,
   explorer fetch) is `AWAITING-PARENT` until the result lands
   in-tree; seats record the request, never the outcome.
6. **Skip ≠ check.** A GATE-CLOSED-SKIP boundary still gets rows;
   every detector not run there is `UNMONITORED-SILENCE`.
7. **Monitored silence expires.** It covers its run time and scope
   only. The next boundary starts unmonitored again unless the
   detector re-runs or its protocol (731–734) names a validity
   window — in which case the window, not habit, is cited.
8. **No retroactive monitoring.** Back-filled rows for boundaries
   before this format (Batches 51–73) are marked `RECONSTRUCTED`
   with their source seat; a boundary with no source is
   `UNMONITORED-SILENCE / NOT-RECORDED`, never inferred monitored.
9. **Weights untouched by silence.** Any silence class, monitored
   or not, is LR = 1 unless a pre-registered protocol said
   otherwise *before* the run; SURFACE-NULL stays forbidden while
   seat-537 legs are unrun, however many monitored rows accumulate
   on other detectors.

Forbidden phrasings in any artefact quoting the ledger: "still
unmoved" / "author silent" / "no breakdown exists" / "surface
clear" — unless the cited row is `MONITORED-SILENCE` and the
sentence carries its scope and as-of time. Licensed template:
"`<detector>`: no detector fired; silence `<class>`; last capable
run `<boundary/time or never>`; next trigger `<…>`."

## 6. Worked example — state entering Batch 74 (reconstructed)

From the records read; this seat ran nothing. Illustrates the
format and freezes the honest starting rows for seat 739's
checklist and Batch 79 seat 788's refresh.

| boundary | detector | due | run_status | delta | silence_class | evidence / next trigger |
|---|---|---|---|---|---|---|
| B73-close | D-PRIZE | OWED-SINCE-B69 | NOT-RUN (686 attempt ATTEMPTED-UNRUN) | UNESTABLISHED since B51 measurement | UNMONITORED-SILENCE | last capable run B51 seat 502; next: parent two-source explorer fetch (732) |
| B73-close | D-BREAKDOWN | NOT-DUE (window + ≥~1.5-day index lag, seat 586) | NOT-RUN since B54 | UNESTABLISHED | UNMONITORED-SILENCE | last run B54 seats 531/533 (INCONCLUSIVE-BLIND for unindexed posts); next: window-open + lag, one search seat (733) |
| B73-close | D-XLEG | trigger-only | NOT-RUN (replies 0 viewed, B69) | UNESTABLISHED | UNMONITORED-SILENCE | parent leg, flagged never claimed (734) |
| B73-close | D-VIDEO | trigger-only | ATTEMPTED-UNRUN (429 not lifted) | UNESTABLISHED | UNRUN-NOT-NULL | next: 429 lifted |
| B73-close | D-REDDIT | trigger-only | NOT-RUN | UNESTABLISHED | INCONCLUSIVE-BLIND (index-blindness carried) | next: Reddit-native parent leg |

Summary: detectors 5 · runs completed at this boundary 0 ·
firings 0 · monitored-silent 0 · unmonitored/unrun/blind 5.
Batches 68–73 boundaries reconstruct identically in substance
(677: 0 runs/0 firings since B59; 686/687; Batch 73 README carries
prize-owed + INTAKE-NOT-LANDED + SURFACE-INCONCLUSIVE) — no run is
recorded in the sources read, so none is claimed.

## 7. Coordinator validation (grep/count level, CI is judge)

At each integration: (a) completeness — every boundary × every
census detector has exactly one row; (b) no blank `silence_class`;
(c) every `MONITORED-SILENCE` row has run time, scope, and
capability check, else downgrade in a superseding row; (d) every
`FIRED` row names its escalation; (e) summary counts reconcile
with rows; (f) no forbidden phrasing quoting an unmonitored row.
A failed check is a ledger defect to fix by superseding row, never
by editing history.

## Counts

Candidates checked **0**, hits **0**, NOT SOLVED. Detector runs by
this seat: **0**. Firings: **0**. Monitored silence on record
entering Batch 74: **0 detectors**; unmonitored/unrun/blind: **5**
(prize owed since seat 686). Weights K 6.4 / P 5.5 / N 88.1
verbatim, LR = 1; SURFACE-INCONCLUSIVE stands, SURFACE-NULL
forbidden. Format ready for seats 737–740 to cap, stress, schedule,
and synthesise; it authorises no detector run.
