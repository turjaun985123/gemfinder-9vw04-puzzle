# Agent 525 — Gate-passers per placement: CI-log recovery (ROSTER6, Batch 53)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Artefact/CI-log
recovery only: no enumeration, no gate evaluation, no oracle query,
no local build/test/grind, no author contact, no shared file edited,
no commit. Sources: agent-448 (batch 45, §2 UNSET list), agent-368
(batch 37, tail gates), agent-446 (batch 45, tail refresh), agent-361
+ `tools/ci/check_361_tiers.py` (read, not run), and the retained CI
log of run **48933814407** (batch-37 census, GREEN, head
`0a3009c8c99025cfa5a42694608deabd2bdc6de6`), step "Batch37 seat 361",
fetched read-only. Counts only; no fragment/candidate/scalar string
reproduced. Weights, Gates A/B, Run A state: unchanged, not
re-asserted here beyond §4. No run authorised.

## 1. Verdict

**Recovered, in part.** The gate-passer counts agent-448 §2 carried
as UNSET ("not in the source files; 361 table left them UNSET pre-CI;
batch-37 README does not transcribe them") **were printed by the
batch-37 census and survive in the CI log**. The seat-361 step
contains 936 `gate source=…` rows: 144 real, 144 each for
control_M/G/N/shuffled, 108 each for post_shuffled /
post_word_shuffled, with **zero** `gate_status=truncated` /
`gate_passers=UNSET` rows. §2 transcribes the 144 real rows.
What the log does **not** contain stays UNSET by name in §3 —
recovery closes the union-level cells only, nothing wider.

## 2. Recovered: real gate passers per gated placement (union level)

Seat-228 exact integer gate over the free-checksum superset, applied
by `check_361_tiers.py` to the deduplicated union per
(source, length) at gated placements only (prefix p=0,1 and tail
beyond the ungated interior). Interior placements have no gate row
by design: gate count there is **n/a, not 0**. Format `p:passers`.

| Tier / L | F_unique (union) | Gate passers by placement |
|---|---:|---|
| R1 L40 | 336 | 0:0, 1:45, 6:13, 7:2, 8:1, 9:2, 10:2, 11:2, 12:2 |
| R1 L39 | 338 | 0:0, 1:45, 7:10, 8:1, 9:2, 10:2, 11:2, 12:2, 13:2 |
| R1 L38 | 346 | 0:0, 1:46, 8:10, 9:2, 10:2, 11:2, 12:2, 13:3, 14:8 |
| R1 L37 | 348 | 0:0, 1:46, 9:13, 10:2, 11:2, 12:2, 13:2, 14:9, 15:12 |
| L36 union (R0∪R1b) | 471 | 0:0, 1:79, 10:16, 11:2, 12:3, 13:4, 14:10, 15:18, 16:33 |
| R3 L35 (pre-cut union) | 479 | 0:0, 1:80, 11:16, 12:3, 13:3, 14:9, 15:19, 16:34, 17:62 |
| R4 L34 (pre-admission union) | 490 | 0:0, 1:81, 12:17, 13:3, 14:10, 15:21, 16:35, 17:63, 18:113 |
| R2 L41 | 0 | p=0,1,5–11: all 0 (9 rows, empty-by-supply) |
| R2 L42 | 0 | p=0,1,4–10: all 0 (9 rows) |
| R2 L43 | 0 | p=0,1,3–9: all 0 (9 rows) |
| R2 L44 | 0 | p=0–8: all 0 (9 rows) |
| R5 L33 | 499 | 0:0, 1:82, 13:38, 14:10, 15:20, 16:37, 17:63, 18:116, 19:277 |
| R5 L32 | 508 | 0:0, 1:83, 14:70, 15:23, 16:39, 17:66, 18:117, 19:282, 20:508 |
| R5 L31 | 522 | 0:0, 1:85, 15:165, 16:47, 17:69, 18:116, 19:285, 20:522, 21:522 |
| R5 L30 | 543 | 0:0, 1:90, 16:352, 17:81, 18:123, 19:293, 20:543, 21:543, 22:543 |
| R5 L29 | 558 | 0:0, 1:93, 17:558, 18:146, 19:305, 20:558, 21:558, 22:558, 23:558 |

Reading rules (368/446, unchanged): a gate pass is not signal —
controls pass at the same rate; far-tail rows where passers = F
(L29–32) are the gate going trivial, not evidence. Counts size a
priced append row; they rank nothing. Control/post rows (792) are
recovered in the same log step but **not transcribed here**; they
are quotable only by re-fetching that log, never from this seat.

## 3. Carried UNSET (not in the log; UNSET ≠ 0)

- **R0 subset (F=169) and R1b novel subset (F=311) gate passers
  per p:** only the L36 union (471) was gated. The split is not
  derivable by subtraction (per-placement R0∩R1b passer overlap
  unpublished). In particular L36 p=10:16 / p=11:2 are **union**
  counts — they are not the actual survivor count S for Run A, R0,
  or R1b, and must not budget p=10/p=11 (446: budget by actual S
  of the declared family, still owed if ever declared).
- **R3 admitted subsets (14 frozen / 218 tiled) and R4 qualifiers
  (143, lower bound):** gated at pre-cut union level only;
  subset gate counts UNSET (361 §3 pre-registered exactly this).
- **Per-family gate passers:** script comment promised "union +
  per family"; the code prints union rows only. Per-family cells
  UNSET.
- **R6 L24–28:** not censused, no gate rows; F_unique and
  truncated remain UNSET (448 §2).
- All other 448 §2 UNSET cells (gross, removal splits, controls F
  for R1/R1b/R2/R4/R5/R6, hash-lane per-cell) are untouched by
  this recovery and stay UNSET.

## 4. Truncated=0 stays lane-qualified

From the same seat-361 log step, verbatim counts:
`total census_objects_admitted=279588 cap=10000000 truncated=0
oracle_checked=0 hits=0`; `gate_total evaluations=229347
cap=500000 truncated=0`; `subsumption_total pair_checks=13513370
cap=20000000 truncated=0`; `anchors r0=ok real_F=169
controls_F=202,254,267,228`. So "truncated=0" is quotable **only**
as: batch-37 census lane, seats 361–368, CI 48933814407 GREEN —
now including its gate lane explicitly (229,347/500,000
evaluations, no truncated gate row). It still does **not** cover
seat-211's 20,000-capped expansion, batches 24/26 oracle lanes
(truncated not stated), R6, or hash-lane per-cell counts
(448 rule 3 / D6, carried). This seat adds no new truncated claim;
it transcribes the lane's own.

Tail states stand as 368/446 left them — p=10 admissible (own
priced row, not inside Run A), p=11 declared-decision-only
(owner, four evidence items, none on record), p≥12 dead at family
scale / gate-record-only, triggers T1–T3 sole re-entry. The
recovered union counts move none of these states and authorise
no search of any passer.

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. Recovery and
transcription only; nothing was generated, gated, searched, or
run locally.

## Next step

Coordinator: quote §2 as the recovered union-level gate table
(source: CI 48933814407, seat-361 step) and §3 as the surviving
UNSET list in the Batch 53 synthesis; retire 448 §2's
"gate-passers per placement" UNSET line only at union level.
Subset/per-family/R6 cells, if ever wanted, need a new CI census
printing those rows — not arithmetic on §2. No run authorised.
