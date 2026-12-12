# Seat 799 — Reproducibility v8 (batches 71–79)

Candidates checked: 0. Hits: 0. NOT SOLVED. Weights K 6.4 / P 5.5 /
N 88.1 verbatim, LR = 1, no movement in any batch below. Sources
read in-tree: seat 699 (reproducibility v7),
`experiments/batch-70/README.md` (baseline),
`batch-71/README.md`, `batch-72/README.md`, `batch-73/README.md`,
`batch-74/README.md`, `agents/ROSTER8.md`, root `README.md`, plus
read-only directory counts and `git log --oneline`. No local
build/test/grind, no author contact, no lookup, counts/hits only.
No commit by this seat.

Method limit, on the record: CI ids for batches 71–74 below are as
supplied in the seat brief (coordinator-watched, all GREEN); they
are **not cited in their batch READMEs** (grep of batch-71..74
READMEs + root README finds no CI id; only batch-70's README cites
the older 64–69 ids) and were not independently re-verified
against GitHub by this seat. Their commit ids, however, are
corroborated in-tree by `git log`. Named traceability gap (§4.1),
same pattern as v6/v7, not silently papered over.

## 1. Batches 71–74 — ran batches in window

Each batch: Actual 10/10 ran, candidates checked 0, hits 0, weights
verbatim, per its README. Commit chain corroborated in-tree by
`git log --oneline` (fa37186 → 6857fe0 → 3853792 → 9005ad6, on top
of f93cdb4 Batch 70 / 590 agents) and by each commit subject's
cumulative count. ROSTER8 boxes for 701–740 all checked.

| Batch | Seats (cum.) | Verdict (README) | Commit (in-tree) | CI id | CI cited in README? |
|---|---|---|---|---|---|
| 71 Controls execution design | 701–710 (600) | CONTROLS-DESIGN-READY / CONTROLS-OPEN-CARRIED stands (C execution-ready coordinator-only, A design-frozen gated, B ruling owed; 0 observed) | fa37186 | 48938713753 GREEN | No — brief-supplied |
| 72 Breakdown-post preparation | 711–720 (610) | POST-READY-DRAFT, Gate A publication CLOSED (nothing published, draft ≠ approved ≠ posted) | 6857fe0 | 48938885861 GREEN | No — brief-supplied |
| 73 Mechanism skeletons | 721–730 (620) | SKELETONS-READY, none instantiated (no parameter landed) | 3853792 | 48939038294 GREEN | No — brief-supplied |
| 74 Boundary-detector protocol | 731–740 (630) | PROTOCOL-READY, SURFACE-INCONCLUSIVE stands, SURFACE-NULL forbidden (no detector run) | 9005ad6 | 48939200696 GREEN | No — brief-supplied |

No batch in the window reports a candidate, a hit, a weight move,
a control observed, a post published, a parameter landed, a
detector run/firing, an adoption line, or a run authorised. Every
verdict is a design/draft/protocol-ready state with its execution
gate named closed, and each README says so in those terms.
Sibling-conditional synthesis seats (710, 720, 728–730, 740) were
each reconciled by the coordinator README against all ten landed
files with no material conflict — that reconciliation is on the
record per batch, not assumed.

## 2. Batches 75–79 — GATE-CLOSED-SKIP, seats uncounted

Recorded in ROSTER8 headings (boxes 741–790 unchecked) and in the
Batch 74 README gate audit, all five decided at Batch 74 close;
no `experiments/batch-75/` … `batch-79/` directory exists, no seat
files, no commits of their own — the skip record rides in 9005ad6.
Seats never counted in the cumulative; all late-run eligible.

| Batch | Gate | Seats (uncounted) | Skip reason on record (batch-74 README) |
|---|---|---|---|
| 75 T/S staleness audit | State-change | 741–750 | No adoption line, late run, or archive-drift report since Batch 66/68; drafts stand |
| 76 Controls execution | Coordinator/ruling | 751–760 | No coordinator line for control C, no B-route ruling; owner approval covers normal integration, not planted-failure scratch pushes; fail-closed |
| 77 Second-wave intake | Trigger | 761–770 | Batch 61 not run late, no new breakdown/author material landed |
| 78 UNSET/provenance closure | State-change | 771–780 | No new artefacts touching UNSET cells since Batch 65/64; carry-unchanged stands |
| 79 Decision-pack refresh v8 | State-change | 781–790 | No owner line, detector delta, late run, T/S outcome, controls verdict, or post-draft decision since Batch 68; Batch 68 pack stands into seat 798 |

Programme-wide skipped total now: **16 gated batches, 160 seats
uncounted** — 46–49 (451–490), 55–58 (541–580), 61 (601–610),
63 (621–630), 67 (661–670), 75–79 (741–790) — all late-run
eligible-conditional, none eligible now, late-run queue empty.
Round 8 as run: 4 batches / 40 seats (71–74) + Batch 80 in flight;
the ~40-seat quiet-round shape seat 700 predicted. Every flip
path on record still sits inside a skipped gated batch (incl.
Batch 76's readiness-only controls flip and Batch 77's intake
flip); that is the cost of the closed gates, not a counting error.

## 3. Counts traceability

- **Seat census: 630 exact at Batch 74 close, verified three
  ways by this seat.** (a) Agent files on disk:
  `experiments/batch-*/agent-*.md` = **630 total**, with exactly
  10 each in batch-70/71/72/73/74 and no batch-75..79 directories.
  (b) README cumulative chain: 590 (Batch 70) → 600 → 610 → 620 →
  630, each step +10 "Actual 10/10 ran", skipped batches adding 0;
  commit subjects carry the same counts. (c) Identity: highest
  ran seat 740 − 110 skipped seats below it = 630 (equivalently
  790 − 160 skipped through Batch 79 = 630). ROSTER8 boxes:
  71–74 checked, 75–79 unchecked, 80 unchecked/in flight and
  uncounted here.
- **Candidates/hits: 0 / 0 in every ran batch 71–74**, so the
  gross oracle-lane workload figure 660,133 (seat 692 / Batch 70,
  final for quotation) is unchanged by construction — no
  increment is possible. No unique candidate total exists (D7,
  frozen; ≤660,133, conditional floor 229,225); never quote
  660,133 as unique candidates, and lanes are never summed.
- **Weights:** K 6.4 / P 5.5 / N 88.1 stated verbatim, LR = 1, in
  all four ran-batch READMEs. No Δ claimed anywhere in the window.
- **Root README now current** (v7's stale-surface gap closed):
  status line reads 630 agents, batches …68–74 ran, 46–49 +
  55–58 + 61 + 63 + 67 + 75–79 GATE-CLOSED-SKIP, 160 seats
  uncounted, latest experiments/batch-74/. It will lag again by
  design once Batch 80 lands; coordinator refresh owed at Batch
  80 close. This seat writes only this file.

## 4. Untraceable / qualified items, flagged by name

1. **CI ids 48938713753 (71), 48938885861 (72), 48939038294 (73),
   48939200696 (74)** — GREEN per the seat brief
   (coordinator-watched), cited in no batch README, not
   independently GitHub-verified by this seat. Commit ids
   fa37186/6857fe0/3853792/9005ad6 are in-tree via `git log`, so
   the artefacts are traceable; the CI verdicts trace only via
   brief + coordinator record until transcribed in-tree. (Seat
   699 found the same pattern for batches 64–69; Batch 70's README
   later transcribed those ids, closing that instance — the same
   one-line transcription is owed for 71–74, e.g. in Batch 80's
   README.)
2. **Unique candidate total** — does not exist (D7). Gross
   660,133 is workload only and inherits its split qualifications
   (337,826 known-real / 90,930 known-control / 231,377 unsplit).
3. **Controls A/B/C still unrun** (Batch 71 design-ready, Batch 76
   execution GATE-CLOSED-SKIP): 0 observed per control. Green
   main CI proves gates pass on good input, not that they fail on
   bad. B-route ruling + coordinator C line still owed.
4. **Prize "unmoved" is still a Batch 51 measurement**, carried
   since: Batch 74 seat 731 records D1 prize recheck OVERDUE,
   rechecks since Batch 61 = 0, seat-686 search UNRUN; two-source
   explorer recheck owed via parent (74→75 boundary request on
   record in batch-74 README), not performed by any seat.
   Breakdown detector: 0 runs, 0 firings, all silence unmonitored,
   INTAKE-NOT-LANDED carried — silence is not evidence.
5. **Provenance/surface legs all carried, none closed** (Batch
   74): mirror PNG still missing, promise screenshot partial,
   HINTS row 12 gloss-only, X replies REPLIES-NOT-RUN, video 429
   UNRUN, Reddit-native index-blind. Absence is inconclusive,
   never null; SURFACE-NULL remains forbidden.
6. **UNSET cells carried unchanged** (Batch 78 skip): R6 all
   cells, R1b 311-vs-484, R3 composition (Run C scope blocker),
   truncated-366 correction, gross/splits/controls/gate-passers
   per-cell carry, R4 qualifiers ≥143 a floor, no measured rate
   so no hours priced. None zero-filled; no new artefact touched
   them in the window.
7. **Design-ready ≠ authorised** (Batches 71–74): post draft
   unapproved/unposted (Gate A closed, A1–A5 absent), skeletons
   uninstantiated (no parameter landed; Batch 48 execution-seat
   gap flagged seat 722), detector protocol unrun. PUZZLE.md
   "all 26 posts" vs counted 29 HINTS rows paperwork fix still
   owed (seat 712). No run in the window was authorised by any
   verdict.

Everything else in batches 71–79 — seats, candidates 0, hits 0,
four verdicts, cumulative chain 590→630, skipped-batch list
(16/160), weights verbatim, commit chain — traces to a README
line, a roster heading, `git log`, or a directory count with no
discrepancy found.

## Candidates checked (this seat)

0. README/roster/seat-file/git-log read-only audit only.

## Hits

0 (programme: 630 agents ran through Batch 74, 16 gated batches /
160 seats skipped uncounted, 660,133 gross oracle-lane checks
incl. controls and unsplit, hits 0, NOT SOLVED).

## Verdict

**REPRODUCIBLE-WITH-NAMED-GAPS** — batches 71–74 fully traceable
in-tree (10/10 each, 0/0, four verdicts, cumulative 590→630,
weights verbatim, commits fa37186/6857fe0/3853792/9005ad6 in
`git log`), batches 75–79 GATE-CLOSED-SKIP with seats 741–790
uncounted (16 batches / 160 seats skipped programme-wide, skip
record in 9005ad6, no directories/commits of their own), census
630 verified three ways (630 agent files on disk, README chain,
seat identity) and gross 660,133 unchanged; the named gaps are
the four brief-supplied CI ids (48938713753 / 48938885861 /
48939038294 / 48939200696, all GREEN) uncited in-tree and not
GitHub-reverified by this seat, the D7 unique total, controls
A/B/C still 0-observed with Batch 76 skipped, the Batch-51-only
prize measurement with two-source recheck overdue via parent,
all-carried provenance/surface legs, UNSET cells unchanged, and
design-ready artefacts (post draft, skeletons, detector
protocol) none authorised or run.
