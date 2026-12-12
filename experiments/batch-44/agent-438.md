# Seat 438 — Counts reconciliation, seats 1–430: gross vs unique

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Counts/arithmetic
only, on the 43 batch READMEs, the seat-file census, and seat
374's reconciliation (seats 1–370), which this seat extends, not
replaces. No enumeration, no oracle query, no
candidate/fragment/scalar string reproduced, no author contact,
no shared file edited, no commit from this seat. Companion script
`tools/ci/check_438_counts.py` (pure stdlib, counts only) reuses
seat 374's parser for batches 01–37 and asserts everything below;
not run locally (CI-only law), so every figure here is
**CI-pending/unverified** until the coordinator wires the script
in and CI is green on the exact commit. Dependency note: seat 436
(batch-29 count correction) had not landed when this file was
written (batch-44 otherwise empty), so D1 is carried explicitly
below, per seat 430's readiness rule; the script accepts either
D1 state and will not go red if 436's correction lands first.

## Verdict in one paragraph

Seats 371–430 added **zero** oracle-lane candidates: batches
38–43 each publish an explicit zero-candidates line, and no seat
file in 371–430 reports a nonzero candidate count. The programme
gross therefore stands exactly where seat 374 left it:
**660,133 gross oracle-lane checks performed, seats 1–430, hits
0** — workload, not coverage. **No unique-candidate total
exists**, for the same reason as at seat 374: cross-seat overlap
is declared in places and quantified almost nowhere (D7). The
only large post-370 counts are in the S1 relation lane (8,196
real box cells; 311,444 gross control relations over synthetic
pairs), which must never be added to the oracle gross and whose
control sum is not a unique-relation count either (D8). Seat
census reconciles exactly: 430 seat files, 1–430, no gap, no
duplicate, each in its own batch directory; README cumulative
counts agree wherever stated (40 of 43 batches; D10).

## 1. The extension: batches 38–43

| Batch | Seats | Oracle gross | Published zero line | Cumulative stated |
|---|---|---:|---|---:|
| 38 | 371–380 | 0 | Candidates checked 0, hits 0 | 380 |
| 39 | 381–390 | 0 | Candidates checked 0, hits 0 | 390 |
| 40 | 391–400 | 0 | Candidates checked 0, hits 0 | 400 |
| 41 | 401–410 | 0 | Candidates checked 0, hits 0 | 410 |
| 42 | 411–420 | 0 | Candidates 0, hits 0 | 420 |
| 43 | 421–430 | 0 | Candidates checked 0, hits 0 | 430 |

Seat-level cross-check: a grep of all 60 seat files 371–430 for
nonzero candidate/oracle-checked counts returns only seat 374
quoting batch 26's historical 324 (D3). Batches 39, 40, 41 and
43 are decision/ledger/surface batches with no checker lane at
all; batches 38 and 42 ran relation-lane checkers (§3), not
candidate enumeration. Batch 40's README and seat 392 re-quote
the 660,133 gross with "no unique total" — consistent with seat
374, no drift in the carried figure across batches 38–43.

## 2. Programme gross, seats 1–430 (seat 374, extended)

Per-batch table and round subtotals are seat 374 §1, unchanged:
Round 1 (01–10) 275,629 + Round 2 (11–20) 207,557 + batches
21–29 176,947 = 660,133; batches 30–43 each 0. Split totals
unchanged: **known-split real 337,826 (~51%), known-split
control 90,930 (~14%), unsplit 231,377 (~35%)**, summing exactly
to 660,133, with batch 16's approximate split and the seat-074
caveat inherited (D2/D4). Sixty consecutive seats (371–430) of
ledger/decision/surface/relation work moved none of these
numbers; anyone quoting a larger cumulative candidate count for
seats 1–430 than for seats 1–370 has added a non-oracle lane.

Unique: still **unknown**, bounded only as seat 374 §3 left it —
unique oracle-checked scalars ≤ 660,133, conditional floor
229,225 (seat 079), 44,944 named within-script duplicates removed
before checking plus seat 093's 258 cross-seat exclusions, and
no counts-only hash-set union across seats has ever been run for
the oracle lane. Nothing in batches 38–43 narrows that interval:
zero new oracle checks means zero new overlap information.

## 3. Post-370 excluded lane: S1 relations (never added to gross)

| Count | Value | Evidence in record |
|---|---:|---|
| Real relation box (batch 42) | 8,196 = 4 × 2,049 | CI pinned line `real_relations_tested 8196`, hits 0, no `RELATION_HIT` |
| — seat 414 share | 2 | closed-form same-k / neg-k pair |
| — seat 415 share | 8,194 | residual list, box-minus-414 |
| Seat 371 control relations | 24,588 = 3 × 8,196 | batch-38 README: CI-asserted; real relations then 0 (fixtures absent) |
| Seat 414 control relations | 8 | design count in seat file; not in batch-42 pinned lines |
| Seat 415 control relations | 49,164 = 6 × 8,194 | batch-42 README says "controls 49,164 design" |
| Seat 416 control relations | 237,684 = 29 × 8,196 | CI pinned `CONTROLS_416_PASS=1`; 24 negative + 5 positive pairs |
| Gross control-relation sum | 311,444 | arithmetic only — see D8 |

The real box partitions exactly: 2 + 8,194 = 8,196, no cell
double-counted between seats 414 and 415, and seat 371's earlier
0-real / fixtures-missing state is superseded, not additive —
the box was tested once on real signatures, in batch 42.
Control relations repeat the same box over synthetic pairs
(3 + 29 full-box replicates, 6 residual-box replicates, plus
seat 414's 8), so 311,444 counts pair×cell workload. The unique
relation cells per pair remain 8,196; summing controls into a
"relations checked" headline without the pair multiplier would
repeat, inside the relation lane, exactly the gross-vs-unique
error seat 374 flagged for the oracle lane. Other post-370
counts (seat 413's 52 integrity checks, seat 403's 36 taxonomy
statements, prize/surface counts in batch 43) are likewise
other lanes and stay out of every candidate total.

## 4. Seat census, 1–430

430 agent files: seats 1–430 each exactly once, each in the
batch directory its number implies ((seat−1)÷10+1), 10 per batch
for 43 batches. README cumulative phrases: present and exact
(batch×10) in 40 batches, final stated 430 at batch 43; absent
in batches 08, 09, 10 (D10), whose 30 seat files are present
regardless. Counting only agents that actually ran: the census
proves 430 seat records exist; the 10/10 lines in every batch
README are the ran-claims, and this seat found no seat file
contradicting its batch's claim. Root `README.md` status line
still says 400 agents / batches 01–40 (D9) — stale by exactly
the 30 seats of batches 41–43, a coordinator shared-file fix,
not a census discrepancy.

## 5. Discrepancies, listed not smoothed

Carried from seat 374, status at seat 430:

- **D1 — Batch-29 headline, 1,000 gap: STILL OPEN at writing.**
  Batch-29 README still prints ~39,930+808 against a seat sum of
  38,930; the 660,133 cumulative uses 38,930. Seat 436 owns the
  correction; if it lands before this seat's CI run, the script
  reports `state=corrected` instead of `carried_open`. Until
  then the discrepancy is carried, not smoothed, and the 808
  point checks' inside/outside status remains unstated.
- **D2 — Seat 074 checked (486) > generated (460), controls
  disputed inside Round-1 "real": unchanged.** Immaterial to
  hits, material to quoting 275,629 / 337,826 as pure real.
- **D3 — Batch-26 offers ≤328 vs checked 324, ≤4 gap:
  unchanged.**
- **D4 — Batch-16 split approximate (~): unchanged; known-split
  totals inherit it.**
- **D5 — Lane definition shifts across rounds: unchanged, and
  batches 38–43 add a fourth presentation** (zero oracle with
  relation-lane counts beside it) — correctly separated in both
  READMEs, but one more reason the gross is a workload sum under
  shifting definitions, not one quantity.
- **D6 — Truncation refrain lane-false: unchanged** for the
  oracle lane; post-370 NOT_RUN legs (batch-43 replies/video
  legs) are surface-lane and named as unrun in that README, not
  folded into any null.
- **D7 — Cross-seat overlap unquantified: unchanged, and now
  frozen** — with zero oracle checks since seat 370, the
  unique-total blocker can only be retired by the CI hash-set
  union seat 374 named, never by further ledger batches.

New at this seat:

- **D8 — Relation-lane evidence tiers differ.** Seat 371's
  24,588 and seat 416's 237,684 control relations are
  CI-asserted/pinned in their batch READMEs; seats 414/415
  control counts (8; 49,164) appear as design counts, with
  batch 42's pinned lines covering only the real box and seat
  416. Whether 414/415 controls ran in CI at those exact counts
  is not evidenced by the batch-42 README. Quote 311,444 only as
  gross designed-plus-asserted control workload, or quote the
  tiers separately; never as unique relations (8,196 cells/pair).
- **D9 — Root README stale:** 400 agents / batches 01–40 vs
  census 430 / batches 01–43, delta 30. Coordinator fix.
- **D10 — Cumulative phrase missing** in batch 08/09/10 READMEs
  (the only three); census unaffected. Cosmetic, named so the
  script's exception list is explicit, not silent.

No other count failed arithmetic: batches 38–43 zero lines,
cumulative sequence 380→430, relation partition 2+8,194=8,196,
control multipliers 3×/29×/6×, and the seat census all reconcile
exactly as printed.

## 6. Quoting rules (carry forward, extending seat 374 §5)

1. Quote: "660,133 gross oracle-lane checks performed, seats
   1–430 (337,826 known-split real incl. batch-16 approximate
   split and the seat-074 caveat, 90,930 known-split control,
   231,377 unsplit), hits 0, NOT SOLVED." Never a unique total,
   and never a seats-1–430 figure larger than the seats-1–370
   figure — batches 38–43 added zero.
2. Relation lane quoted separately, with pair multipliers:
   8,196 real box cells tested once (batch 42); control workload
   by evidence tier (D8), never summed into candidate counts.
3. Seat counts: 430 ran per batch READMEs, 430 seat files
   censused; root README's 400 is stale (D9) until fixed.
4. Future batch READMEs keep per-seat generated / duplicates /
   checked / real / control / truncated; a zero-oracle batch
   says so in its status line, as batches 38–43 do.

## Candidates checked (this seat)

0. Arithmetic and parsing design on published README counts and
the seat-file census only; script written for CI, not run
locally; no enumeration, no oracle query, no author contact.

## Hits

0 (programme seats 1–430: 660,133 gross oracle-lane checks incl.
controls and unsplit, hits 0, NOT SOLVED).

## Verdict

Gross reconciles exactly and is unchanged since seat 370 —
275,629 + 207,557 + 176,947 + 0 (batches 30–43) = 660,133 —
because batches 38–43 checked zero oracle candidates; unique
still does not exist as a number (D7 frozen). The post-370
relation lane partitions cleanly (2 + 8,194 = 8,196 real cells,
tested once) but its 311,444 gross control sum is pair×cell
workload across two evidence tiers (D8), not unique relations
and not candidates. Seat census is exact at 430 with no gaps or
duplicates. Ten discrepancies stand named: D1 carried open
pending seat 436, D2–D7 unchanged from seat 374, D8–D10 new and
small. The one-line fixes owed are D1 (seat 436) and D9 (root
README); the permanent blocker remains D7.
