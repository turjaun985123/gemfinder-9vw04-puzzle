# Agent 523 — Removal-class splits recovered or carried UNSET per tier (ROSTER6, Batch 53)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Artefact/CI-log
recovery only: no new enumeration, no oracle query, no local
build/test/grind, no author contact, no candidate/fragment/scalar
string reproduced, no shared file edited, no commit. Sources:
`experiments/batch-45/agent-448.md` (the UNSET list this seat
attacks), batch-37 README + seats 361/362/363/365/366/370, and
the batch-37 CI log recovered read-only via `gh`.

## 1. Recovery source

- CI run **48933814407**, workflow `verify`, conclusion
  `success`, head SHA `0a3009c8c99025cfa5a42694608deabd2bdc6de6`
  (batch-37 README: GREEN first push, seats 361–368 census,
  truncated=0 everywhere — lane-qualified per agent-448 rule 3).
- Run artefacts: **0** (`gh api .../actions/runs/48933814407/artifacts`
  total_count=0). Recovery is from the run log only
  (`gh run view 48933814407 --log`, 3,188 lines): steps
  `Batch37 seat 361` (2,048 lines) through `seat 368`. All counts
  below are quoted from those log rows or are arithmetic on them,
  labelled derived. Nothing was re-measured.

## 2. Definitions (agent-370 §2.1, agent-362 §3)

- **Gross F_clean** = sum over the tier-census rows of distinct
  F_clean before cross-row dedupe (within-row duplicates already
  removed by "distinct"). Gross prices nothing; only F_unique
  prices.
- **Cross-row dedupe** = gross − union F_unique, under a named
  row definition. The split is definition-dependent (see §4):
  a finer family split moves counts between gross and dedupe
  without changing F_unique.
- **Subsumption** is **not** a subtraction from published
  F_unique. Per agent-362 §3 it removes placements, not
  fragments, and only after a shorter-length null (Run A is
  NOT STARTED, so nothing is removed today). Agent-370 §2.1's
  template identity "gross − F_unique = sum of removal classes"
  therefore does **not** hold for the published table if
  subsumption is included; it holds for dedupe (+ R0-overlap
  for R1b) alone, as shown below. Subsumption counts are
  recovered as their own conditional class, never netted.
- **R0-overlap** applies to R1b only; removals shrink R1b,
  never R0.
- **UNSET ≠ 0.** A class with no recovered row is UNSET by
  name, never zero-filled.

## 3. Per-tier splits (real source; seat-361 tier-census rows)

Seat-361 `cell` rows (families grey_exact / grey_prefix /
post_token / mirror_dihedral, source=real, truncated=0 in every
cell) summed per length, against seat-361 `union` F_unique —
the same F_unique values the batch-37 README and agent-448
publish. Distinct generated/censused are sums of cell values
(cross-row double-counting included), not union distinct.

| Tier / L | Σ distinct gen = censused (cells) | Gross F_clean (Σ cells) | − cross-row dedupe | − R0 overlap | F_unique | Subsumption vs L−1 (pairs / dominated longer) | Status |
|---|---:|---:|---:|---:|---:|---|---|
| R0 L36 frozen | UNSET (distinct 1586 published) | 330 derived* | 161 published* | n/a | 169 | UNSET (template "—", 370 §2.2) | dedupe recovered (published); subsumption UNSET |
| R1 L40 | 2754 | 371 | **35** | n/a | 336 | 433 / 319 | recovered |
| R1 L39 | 2552 | 338 | **0** | n/a | 338 | 436 / 321 | recovered |
| R1 L38 | 2590 | 346 | **0** | n/a | 346 | 444 / 328 | recovered |
| R1 L37 | 2635 | 348 | **0** | n/a | 348 | 448 / 330† | recovered |
| R1b L36 | 6632 | 518 | **47** | **160** | 311 | 574 / 453 | recovered: 518−47−160=311 |
| R2 L41–44 | 16/8/16/16 | 0 | **0** | n/a | 0 | UNSET (no log row; 0 by arithmetic on F=0) | recovered zero-by-supply |
| R3 L35 | 5877 | 479 | **0** | n/a | 479 | 584 / 460 | recovered |
| R4 L34 | 5871 | 490 | **0** | n/a | 490 | 597 / 470 | recovered |
| R5 L33 | 5857 | 499 | **0** | n/a | 499 | 612 / 478 | recovered |
| R5 L32 | 5871 | 517 | **9** | n/a | 508 | 624 / 486 | recovered |
| R5 L31 | 5828 | 522 | **0** | n/a | 522 | 644 / 498 | recovered |
| R5 L30 | 5798 | 543 | **0** | n/a | 543 | 669 / 517 | recovered |
| R5 L29 | 5785 | 558 | **0** | n/a | 558 | **UNSET** (no L28 row; matrix starts at short=29) | dedupe recovered; subsumption UNSET |
| R6 L24–28 | UNSET | UNSET | UNSET | n/a | UNSET | UNSET | **all UNSET** — not censused by 361 script |

\* R0: dedupe duplicate excess 161 and gross 330 (=169+161)
are the published/derived pair from agent-448 §1; the CI log's
seat-361 step prints only `r0 source=real distinct=1586
F_clean=169`, no R0 family cells, so no finer R0 split is
recoverable from this log.
† R1 L37 subsumption short=36 is against the L36 union set
(471), not against R0 (169). Seat-362's R0-specific rows are
separate (§4).

Subsumption source: seat-361 `subsumption` rows, 66
(short,long) pairs over L29–40, all truncated=0,
`subsumption_total pair_checks=13513370 cap=20000000
truncated=0`. The table quotes the adjacent-shorter (L−1) row
per length; the full matrix is in the same log step and is
recovered by reference, not reprinted. Dominated-longer counts
are conditional placement/fragment exposure after a shorter
null — they shrink nothing today and must not be subtracted
from F_unique.

Reconciliation: every row above satisfies
gross − dedupe − R0-overlap = F_unique exactly, with
truncated=0. This closes agent-448 §2's "removal-class splits
… every tier row" and "gross F_clean" UNSET cells for
R1/R1b/R2/R3/R4/R5 under the seat-361 row definition, and the
distinct generated/censused columns for the same rows.
Controls splits were not recovered here (controls never
searched; agent-448 controls UNSET cells stand except R0/R3
as published).

## 4. Definition-dependence and non-reconciling sibling censuses

The same log contains finer family splits whose gross/dedupe
split differs while F_unique agrees (R1, R3) or does not
(R1b, R4). These must be quoted only with their row definition
named; merging them into §3 would double-count removals.

- **R1, seat-362 six-family rows** (grey_exact, grey_prefix,
  scan, mirror, post_text, token_frame): gross Σ F_clean =
  489 / 487 / 473 / 505 for L37/38/39/40, cross-row dedupe =
  **141 / 141 / 135 / 169** (= gross − 348/346/338/336; the
  scan row is wholly duplicate, novel_F=0 each length). Union
  distinct_censused = 2622/2585/2547/2363. The union rows'
  `clean_duplicate_excess_vs_gross` = 261/260/251/431 is
  offer-level (within-row + cross-row combined) and is **not**
  the cross-row removal class; do not quote it as such.
  Seat-362 subsumption vs R0 specifically (real): L37–40
  containment pairs 44/44/39/51, placement pairs closed by an
  R0 null 308/264/195/204 of 2436/2076/1690/1344, fragments
  fully closed 44/44/39/51 — conditional on a Run A null that
  has not happened.
- **R3, seat-365 four-family rows**: gross Σ F_clean = 479,
  dedupe **0** (overlap matrix all-zero off-diagonal), union
  distinct 3559 — agrees with §3.
- **R1b, seat-363 eleven-family rows**: gross Σ F_clean = 662,
  cross-row dedupe **18**, union F_clean 644, R0-overlap 160,
  novel 484 — a wider family set than seat-361's, yielding
  F_unique 484 ≠ the adopted 311. The batch-37 README adopted
  361's 471−160=311 and does not reconcile 363's 484. This
  seat does not resolve that: §3's R1b split is quotable only
  as the seat-361-definition split, and the 363-definition
  split (662−18−160=484) stands as an unreconciled sibling
  census, neither merged nor silently dropped.
- **R4, seat-366**: union F_unique=426 with
  `total … distinct_generated=28790 truncated=8790` — a
  capped, lower-bound census under a different family set; it
  recovers no R4 split. §3's R4 row rests on seat-361 alone
  (truncated=0). Agent-448's lane-qualified truncated=0
  wording is unaffected.

## 5. Carried UNSET (complete list after recovery)

- R0 subsumption class and R0 per-family gross/dedupe split.
- R2 subsumption rows (no log row; zero only by arithmetic).
- R5 L29 subsumption (no L28 census row exists).
- R6 L24–28: gross, dedupe, subsumption, F_unique, truncated,
  distinct — all UNSET, excluded outright.
- Controls removal splits for R1/R1b/R2/R4/R5/R6 (not
  recovered in this seat; controls are D4 baselines only).
- R1b definition reconciliation (361: 311 vs 363: 484) —
  open bookkeeping item, not a count this seat can settle
  without a coordinator ruling on the family set.

No UNSET cell above is zero, closed, or searched. Filling any
of them needs a new CI census or a ruling, not arithmetic.

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. This seat searched
nothing, enumerated nothing, ran nothing locally, contacted
nobody, edited no shared file, and committed nothing. Run A
unchanged: NOT STARTED, solver UNBUILT, NO-GO, L=36, F=169,
tier12=66, distinct=1586, truncated=0, controls never searched.

## Next step

Coordinator: §3 may replace agent-448 §2's gross/removal-split
UNSET cells for R1–R5 (seat-361 row definition named wherever
quoted); R0/R6 and §5 items stay UNSET. The R1b 311-vs-484
family-set reconciliation is owed a ruling before any R1b
split is quoted without its definition label. No run is
authorised by this recovery.
