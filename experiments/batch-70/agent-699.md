# Seat 699 — Reproducibility v7 (batches 61–69)

Candidates checked: 0. Hits: 0. NOT SOLVED. Weights K 6.4 / P 5.5 /
N 88.1 verbatim, LR = 1, no movement in any batch below. Sources
read in-tree: `experiments/batch-60/README.md` (baseline),
`batch-62/README.md`, `batch-64/README.md`, `batch-65/README.md`,
`batch-66/README.md`, `batch-68/README.md`, `batch-69/README.md`,
synthesis templates 620/640/650/660/680/690, seat 599
(reproducibility v6), seat 676 (skipped-seat audit), `agents/ROSTER7.md`,
root `README.md`. No local build/test/grind, no author contact, no
lookup, counts/hits only. No commit by this seat.

Method limit, on the record: CI ids for batches 64–69 below are as
supplied in the seat brief (all GREEN); they are **not cited in their
batch READMEs** (only Batch 62's README cites its CI id in-tree) and
were not independently re-verified against GitHub by this seat.
That is a named traceability gap (§4.1), not silently papered over.

## 1. Batches 62, 64, 65, 66, 68, 69 — ran batches in window

Each batch: Actual 10/10 ran, candidates checked 0, hits 0, weights
verbatim, per its README. Commit chain is corroborated in-tree by
the next batch's synthesis template HEAD line (640: HEAD `247c6d2`
after Batch 62; 650: HEAD `4c26da8` Batch 64; 660: HEAD `2f9bad2`
Batch 65; 680: HEAD `d6801e5` Batch 66; 690: HEAD `ab7102b`
Batch 68). Batch 69's own commit id is cited in no file read here.

| Batch | Seats (cum.) | Verdict (README) | CI id | CI cited in README? |
|---|---|---|---|---|
| 62 T1/T2/T3 pre-registration pack + T2 step-0 | 611–620 (530) | T2-PAPER-KILLED (pack ready T1/T3 only, no lookup, no adoption) | 48937579302 GREEN | Yes |
| 64 Gate controls + provenance parent legs | 631–640 (540) | CONTROLS-OPEN-CARRIED (no leg closed, none dropped) | 48937766027 GREEN | No — brief-supplied |
| 65 UNSET/deferred closure, new artefacts only | 641–650 (550) | PRICEABLE-WITH-UNSET-CELLS (carry-unchanged, no run authorised) | 48937913958 GREEN | No — brief-supplied |
| 66 S-row refresh S2/S5/S4 | 651–660 (560) | REFRESH-COMPLETE (adoptable ≠ adopted, ranking S2>S5>S4>S6>S3(gated)>S7>S8 verbatim) | 48938069442 GREEN | No — brief-supplied |
| 68 Decision-pack refresh | 671–680 (570) | DECISION-PACK-READY (all gates closed by absence of owner/adoption lines) | 48938227679 GREEN | No — brief-supplied |
| 69 Surface-gap legs, unblock triggers only | 681–690 (580) | SURFACE-INCONCLUSIVE (delta 0, 0/7 legs unblocked, SURFACE-NULL forbidden) | 48938348415 GREEN | No — brief-supplied |

No batch in the window reports a candidate, a hit, a weight move, a
detector firing, a landed intake, an adoption line, or a run
authorised. Every verdict is a carry/refresh/inconclusive state, and
each README says so in those terms.

## 2. Batches 61, 63, 67 — GATE-CLOSED-SKIP, seats uncounted

Recorded in ROSTER7 headings and in the preceding batch README each
time; no `experiments/batch-61/`, `batch-63/` or `batch-67/`
directory, no seat files, seats never counted in the cumulative.

| Batch | Gate | Seats (uncounted) | Skip reason on record |
|---|---|---|---|
| 61 Breakdown/author intake | Trigger | 601–610 | At Batch 60 close: no landed breakdown/author material, no detector fired (batch-60 README) |
| 63 T1/T2/T3 bounded execution | Decision | 621–630 | At Batch 62 close: no adoption line naming T1/T3; T2 paper-killed seat 613, so late-run eligible T1/T3 only (batch-62 README) |
| 67 S-row bounded execution | Decision | 661–670 | At Batch 66 close: no adoption line naming any S-row (batch-66 README) |

Programme-wide skipped total (seat 676, re-asserted Batch 68
README): **11 gated batches, 110 seats uncounted** — 46–49
(451–490), 55–58 (541–580), 61, 63, 67 — all late-run
eligible-conditional, none eligible now, late-run queue empty.
Batches 68–69 added no new skip. Every flip path on record still
sits inside a skipped gated batch; that is the cost of the closed
gates, not a counting error.

## 3. Counts traceability

- **Seat census: 580 exact at Batch 69 close.** README cumulative
  chain: 520 (Batch 60) → 530 → 540 → 550 → 560 → 570 → 580, each
  step +10 "Actual 10/10 ran", skipped batches adding 0. Identity:
  highest seat reached 690 − 110 skipped seats below it = 580.
  Seat 676 verified 560 three ways at Batch 66 close (agent files
  on disk, roster checkboxes, README increments); Batches 68+69
  add 20 on top by the same README rule, with ROSTER7 boxes for
  62/64–66/68/69 checked and 61/63/67 unchecked. Batch 70 seats
  691–700 are in flight and uncounted here.
- **Candidates/hits: 0 / 0 in every ran batch 62–69**, so the gross
  oracle-lane workload figure 660,133 (seat 599 / Batch 60) is
  unchanged by construction — no increment is possible. No unique
  candidate total exists (D7, frozen); never quote 660,133 as
  unique candidates, and lanes are never summed.
- **Weights:** K 6.4 / P 5.5 / N 88.1 stated verbatim, LR = 1, in
  all six ran-batch READMEs. No Δ claimed anywhere in the window.
- **Stale surface, named:** root `README.md` status line still
  reads "570 agents ran (…62, 64-66, 68…)" and "Latest:
  experiments/batch-68/". It lags Batch 69 (580). The batch
  READMEs + seat 676 census are authoritative; coordinator README
  refresh owed at Batch 70 close. This seat writes only this file.

## 4. Untraceable / qualified items, flagged by name

1. **CI ids 48937766027 (64), 48937913958 (65), 48938069442 (66),
   48938227679 (68), 48938348415 (69)** — GREEN per the seat brief,
   cited in no batch README, not independently GitHub-verified by
   this seat. Traceable only via brief + coordinator record until
   transcribed in-tree. Batch 62's 48937579302 is the only in-tree
   CI citation in the window. (Seat 599 found the same pattern for
   verdict-commit runs in batches 51–59; the gap persists in v7.)
2. **Unique candidate total** — does not exist (D7). Gross 660,133
   is workload only and inherits its split qualifications.
3. **UNSET cells carried unchanged** (Batch 65): R6 all cells,
   R1b 311-vs-484 unreconciled (definition gap, quote only with
   label), R3 composition evidence owed (Run C scope blocker),
   truncated-366 correction (truncated=8790; truncated=0 only
   lane-qualified), gross/splits/controls/gate-passers per-cell
   carry, R4 qualifiers ≥143 a floor never an expect value, no
   measured rate so no hours priced. None zero-filled.
4. **Negative controls A/B/C still unrun** (Batch 64
   CONTROLS-OPEN-CARRIED; B-route ruling still owed). Green CI
   proves gates pass on good input, not that they fail on bad.
5. **Provenance/surface legs all carried, none closed** (Batches
   64, 68, 69): mirror PNG still missing, promise screenshot
   partial, HINTS row 12 gloss-only, duplicate Shanks + seat-537
   legs (X replies, video 429, Reddit-native) unrun. Absence is
   inconclusive, never null; SURFACE-NULL remains forbidden.
6. **Prize "unmoved" is a Batch 51 measurement**, carried since:
   Batch 69 seat 686 records boundary rechecks since Batch 61 = 0
   and one search check UNRUN (established nothing); two-source
   explorer recheck still owed via parent. Breakdown detector:
   0 firings and 0 runs since Batch 54, silence unmonitored,
   INTAKE-NOT-LANDED carried — silence is not evidence.
7. **Adoptable ≠ adopted** (Batches 62, 66, 68): T1/T3 and
   S2/S5/S4 drafts frozen/adoptable, no adoption line on record;
   T2 paper-killed (613) is not revivable by an adoption line
   naming it. No run in the window was authorised by any verdict.

Everything else in batches 61–69 — seats, candidates 0, hits 0,
six verdicts, cumulative chain 520→580, skipped-batch list,
weights verbatim — traces to a README line, a roster heading, or
seat 676 with no discrepancy found.

## Candidates checked (this seat)

0. README/roster/seat-file read-only audit only.

## Hits

0 (programme: 580 agents ran through Batch 69, 11 gated batches /
110 seats skipped uncounted, 660,133 gross oracle-lane checks incl.
controls and unsplit, hits 0, NOT SOLVED).

## Verdict

**REPRODUCIBLE-WITH-NAMED-GAPS** — batches 62/64/65/66/68/69 fully
traceable in-tree (10/10 each, 0/0, six verdicts, cumulative
520→580, weights verbatim), batches 61/63/67 GATE-CLOSED-SKIP with
seats 601–610/621–630/661–670 uncounted (110 skipped
programme-wide), census 580 and gross 660,133 reconcile exactly;
the named gaps are the five brief-supplied CI ids uncited in-tree
and not GitHub-reverified by this seat, the stale root README
(570 vs 580), the D7 unique total, Batch 65 UNSET cells, unrun
controls A/B/C, all-carried provenance/surface legs, and the
Batch-51-only prize measurement with recheck still owed.
