# Agent 524 — Control rows R1/R1b/R2/R4/R5/R6: recovered or UNSET (ROSTER6, Batch 53)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Artefact/CI-log
recovery only: no enumeration, no oracle query, no local
build/test/grind, no author contact, no candidate/fragment/scalar
string reproduced, no shared file edited, no commit. Sources:
`experiments/batch-45/agent-448.md` (controls UNSET except R0/R3),
batch-37 README + seats 361–366, scripts
`tools/ci/check_361_tiers.py` … `check_366_r4.py` (read, not run),
and the batch-37 CI log, run **48933814407** (verified
`status=completed, conclusion=success`, head
`0a3009c8c99025cfa5a42694608deabd2bdc6de6`, workflow `verify`;
log fetched once via `gh run view --log`). Every count below is
quoted from that log; nothing was re-measured. **Absence of a row
is never read as a pass, a zero, or closure** — it is carried
UNSET by name (§3).

## 1. Construction caveat (load-bearing, read before quoting)

Seat 361's union rows are **not** one like-for-like quadruple:

- Digit-source controls (`control_M/G/N/shuffled`) union
  grey_exact + grey_prefix + mirror_dihedral only. They cannot
  include post_token, whose controls are a different construction
  (pool shuffles, seat 215), printed under own labels
  `post_shuffled` / `post_word_shuffled` as post_token alone.
  Sources are never merged (361 script docstring).
- Real union rows **do** include post_token. Comparing real union
  (e.g. R1 L40 = 336) against digit controls (219/199/293/226)
  is therefore construction-mismatched. The like-for-like real
  comparator is the printed `union_grey_mirror_only` row, and
  post_token real must be read against the two post controls.
- This explains the known R3 quadruple: 365's shuffled union
  (476) folds the post_shuffled pool into `control_shuffled`,
  while 361's shuffled row (419) does not; 419 + post_shuffled
  57 = 476 exactly. R3 stays **388/393/477/476, real 479 not
  control-beating** (448, batch-37 README) in the 365
  construction; the 361 rows below are a different, labelled
  construction, not a correction of it.
- All 361 union rows below carry `truncated_cells=0`;
  `total census_objects_admitted=279588 cap=10000000 truncated=0
  oracle_checked=0 hits=0`. Seat 362 independently reproduces the
  R1 control F_unique values exactly (same counts, truncated=0).

## 2. Recovered control rows (CI 48933814407, seat-361 step)

F_unique per source. Real shown both ways: full union (incl.
post_token) and grey+mirror-only (like-for-like vs digit
controls). Post controls are post_token alone, never pooled.

### R1 (L40–37) — RECOVERED

| L | Real union | Real grey+mirror | M | G | N | shuffled | post_shuf | post_word_shuf |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 40 | 336 | 209 | 219 | 199 | 293 | 226 | 34 | 78 |
| 39 | 338 | 210 | 222 | 204 | 295 | 226 | 39 | 84 |
| 38 | 346 | 216 | 238 | 210 | 298 | 228 | 43 | 91 |
| 37 | 348 | 216 | 241 | 215 | 300 | 229 | 49 | 97 |

Like-for-like, real grey+mirror sits inside/below the control
range at every length (below M/N/shuffled, above G at L40 only:
209 vs 199). No control-beating reading is claimed here; D4
flags are per-family rows, not union rows.

### R1b (L36 union) — union RECOVERED, novel-control UNSET

| Row | Real | M | G | N | shuffled | post_shuf | post_word_shuf |
|---|---:|---:|---:|---:|---:|---:|---:|
| L36 union F_unique | 471 | 368 | 386 | 472 | 406 | 53 | 103 |
| grey+mirror only | 336 | 368 | 386 | 472 | 406 | — | — |
| novel vs own R0 (361 construction) | 311 | UNSET | UNSET | UNSET | UNSET | UNSET | UNSET |

361 prints no control novel-vs-R0 row, and union − R0-anchor
(e.g. 368 − 202) is **not** novel: the overlap term is
unprinted, so subtraction would invent a count. Carried UNSET.

Seat 363 prints novel rows, but in a **different family set**
(11 families): union F_clean real 644 / M 536 / G 503 / N 602 /
shuffled 654 / word_shuffled 103; novel vs R0 real 484 / M 357 /
G 270 / N 349 / shuffled 434 / word_shuffled 103,
`truncated_union=0`. These are quotable only inside the 363
construction — never against the 361-construction novel 311.

### R2 (L41–44) — RECOVERED as measured zero (digit controls)

All four lengths: real 0, M 0, G 0, N 0, shuffled 0,
`truncated_cells=0` — measured empty-by-supply, consistent with
448/README. **No post-control row is printed** at L41–44; the
361 script states mirror/post supply ends at L40 (0 by
construction). That is a construction statement, not a measured
post row: post-control R2 = **UNSET (no printed row)**, not a
recovered zero.

### R4 (L34) — RECOVERED (361); 366 lane truncated, see §4

Real union 490, real grey+mirror 347; M 393, G 401, N 491,
shuffled 423; post_shuffled 63, post_word_shuffled 118;
`truncated_cells=0`. Like-for-like real 347 is below every digit
control. Qualifiers 143 / lower-bound caveat unchanged (448).

### R5 (L33–29) — RECOVERED

| L | Real union | Real grey+mirror | M | G | N | shuffled | post_shuf | post_word_shuf |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 33 | 499 | 351 | 399 | 410 | 495 | 427 | 70 | 124 |
| 32 | 508 | 356 | 404 | 419 | 508 | 434 | 75 | 131 |
| 31 | 522 | 362 | 410 | 434 | 517 | 437 | 82 | 138 |
| 30 | 543 | 376 | 428 | 443 | 529 | 437 | 88 | 146 |
| 29 | 558 | 386 | 436 | 472 | 570 | 454 | 95 | 155 |

Like-for-like real grey+mirror is below every digit control at
every length. R5 remains deferred/excluded; recovered controls
change no admission, price, or weight.

### R6 (L24–28) — UNSET, carried

No census exists. The log's only R6 line is explicit:
`tier_row tier=R6 lengths=24..28 F_unique=UNSET
note=excluded_seat217_no_census_in_this_script`. Real, all four
digit controls, both post controls, and truncated are **UNSET**
— not zero, not closed, not searched, not a pass.

## 3. UNSET ledger (complete for this task)

- R1b novel-vs-own-R0 controls, 361 construction (M/G/N/
  shuffled/post/post_word): UNSET — overlap term unprinted.
- R2 post_shuffled / post_word_shuffled rows L41–44: UNSET —
  no printed row (supply-0 by construction statement only).
- R6 everything (real + all controls + truncated): UNSET —
  excluded, never censused.
- Any single "controls F" quadruple per tier comparable to
  R0 202/254/267/228: **does not exist** for R1/R1b/R4/R5 in
  the artefact — digit controls and post controls are separate
  constructions and must be quoted as the two labelled rows
  above, never merged into one quadruple. (R3's quadruple
  exists only via 365's folded shuffled construction, §1.)

## 4. Discrepancy flagged, not smoothed

Batch-37 README / 448 quote "truncated=0 everywhere" for seats
361–368. The 366 step of the same CI log prints
`total census_objects_admitted=20000 cap=20000
distinct_generated=28790 truncated=8790` and a capped real union
`F_unique=426` (vs 361's uncapped 490), with per-cell truncation
in scan/mask rows for real and controls alike. So the blanket
claim is **lane-false for seat 366**; it holds for the 361/362/
363/365 rows quoted here (each printed truncated=0). This is
consistent with `R4_VERDICT=QUALIFIERS_LOWER_BOUND` and does not
touch the recovered 361 R4 control row, but any future quotation
of "truncated=0 everywhere" must exclude 366. Coordinator to
disposition; this seat edits no shared file.

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. Controls were recovered
from the CI artefact only; none were searched, and recovery
authorises no run. Run A unchanged (NOT STARTED, solver UNBUILT,
NO-GO); weights unchanged.

## Next step

Coordinator: adopt §2 as the quotable control state (two labelled
constructions, never one quadruple), carry §3 UNSETs by name,
and disposition the §4 truncated-blanket correction. Filling the
R1b novel-control or R6 cells requires a new pre-registered CI
census — not arithmetic on this table.
