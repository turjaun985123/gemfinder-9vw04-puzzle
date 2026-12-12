# Agent 521 — UNSET-cell inventory freeze (ROSTER6, Batch 53)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Bookkeeping only:
no enumeration, no oracle contact, no local build/test/grind, no
author contact, no fragment/scalar/key reproduced, no shared file
edited, no commit. Sources read: `experiments/batch-45/agent-448.md`
(the UNSET list frozen here, §2), `experiments/batch-45/README.md`,
`experiments/batch-52/README.md`, plus read-only inspection of the
batch-37 census scripts (`tools/ci/check_361_tiers.py` …
`check_368_tail.py`) and read-only `gh` checks of the CI runs named
below. Weights carry verbatim **K 6.4 / P 5.5 / N 88.1**; this
freeze moves no weight. Priceable only — no run authorised.

## 0. Freeze rules

1. **UNSET ≠ 0, ≠ closed, ≠ searched** (448 §0 rule 2). Freezing a
   cell names where its value could be recovered from; it does not
   fill the cell. No value is transcribed or estimated in this seat
   beyond counts already published in the sources above.
2. Recovery classes, exactly three plus one derived-only note:
   - **ARTEFACT** — value already recovered in a committed file;
     the cell is no longer UNSET, only un-merged into 448's table.
   - **CI-LOG** — value was printed (counts only) by a census script
     in a named CI run whose log was verified accessible read-only
     in this seat; recovery = transcription from that log, no new
     enumeration. Until transcribed and CI-asserted, the cell stays
     UNSET in every quotation.
   - **UNRECOVERABLE** — no existing artefact or log contains the
     value; filling it would require a new enumeration/census,
     which this programme has not authorised. Stays UNSET.
   - **DERIVED-ONLY** — arithmetic on published counts exists
     (448's R0 gross); quotable only labelled derived, never as a
     measured cell.
3. Gross = distinct F_clean before cross-row dedupe (448 §1). The
   batch-37 census printed per-(family, source, length) `cell`
   rows with `distinct_generated`, `distinct_censused`, `F_clean`,
   `truncated`, plus `union`, `novel`, `overlap`, `d4`,
   `subsumption`, and `gate`/`gate_r1b` rows (script
   `check_361_tiers.py`, lengths L29–44 only; companion scripts
   362–366 print their own cell/union/admission rows in the same
   run). Summing a length's real `cell F_clean` rows is the gross
   transcription; the `scan_semantics_nonadditive` subrow must be
   excluded (it is inside grey, non-additive by its own label).
   Post-token controls carry their own labels
   (`post_shuffled`/`post_word_shuffled`) and are never pooled with
   the digit-source controls M/G/N/shuffled.
4. Verified in this seat, read-only: CI run **48933814407**
   (batch-37 census, seats 361–368) conclusion `success`, log
   accessible; its 361 section prints `truncated=0`,
   `gate_truncated=0`, `subsumption_truncated=0`, and the explicit
   line `tier_row tier=R6 lengths=24..28 F_unique=UNSET
   note=excluded_seat217_no_census_in_this_script`. CI runs
   48927716865 (batch 24) and 48930083342 (batch 26) also
   conclusion `success` with logs accessible. Log retention is not
   guaranteed; a CI-LOG cell whose log expires before transcription
   degrades to UNRECOVERABLE, which is the practical argument for
   transcribing soon — a coordinator decision, not taken here.

## 1. Frozen inventory, cell by cell (448 §2 order)

### 1.1 Gross F_clean

| Cell | Class | Recovery source |
|---|---|---|
| R0 L36 gross | DERIVED-ONLY | 169 + 161 duplicate excess (448 §1); no measured gross cell in any source |
| R1 L40, L39, L38, L37 gross (4 cells) | CI-LOG | 48933814407, 361 `cell` rows (real, per family) summed per length; cross-check 362 cell/union rows same run |
| R1b L36 gross | CI-LOG | 48933814407, 361 `cell` rows L36 + 363 family rows; published union 471 / overlap 160 / novel 311 already in 448 |
| R3 L35 gross | CI-LOG | 48933814407, 361 `cell` rows L35; cross-check 365 rows |
| R4 L34 gross | CI-LOG | 48933814407, 361 `cell` rows L34; cross-check 366 rows (note 366's own census truncated — its rows are not the tier source; 361's are) |
| R5 L33, L32, L31, L30, L29 gross (5 cells) | CI-LOG | 48933814407, 361 `cell` rows per length |
| R6 L28–L24 gross (5 cells) | UNRECOVERABLE | No census supply: 361 family lengths start at L29; log prints R6 UNSET explicitly |

### 1.2 Removal-class splits and distinct counts (every tier row)

| Cell group | Class | Recovery source |
|---|---|---|
| Cross-row dedupe excess (= gross − F_unique), R1/R1b/R3/R4/R5 per length | CI-LOG | Arithmetic on §1.1 gross transcription minus published F_unique; `novel`/`overlap` rows in 48933814407 give the per-family split |
| Cross-row dedupe excess, R0 (161) and R1b R0-overlap (160) | ARTEFACT | Already published (448 §1); the only two reconciled cells |
| Subsumption split (pairs / dominated-longer), L29–44 pairs | CI-LOG | 48933814407, 361 `subsumption` rows, `subsumption_truncated=0` verified |
| Subsumption involving R6 lengths | UNRECOVERABLE | R6 never censused (as §1.1) |
| Distinct generated / distinct censused, per (family, source, L29–44) | CI-LOG | 48933814407, 361 `cell` rows print both columns |
| Distinct generated / censused, R6 | UNRECOVERABLE | As above |

### 1.3 Controls F (published only R0 202/254/267/228, R3 388/393/477/476)

| Cell | Class | Recovery source |
|---|---|---|
| R1 controls, L40–L37 (4 lengths × M/G/N/shuffled) | CI-LOG | 48933814407, 361 `union` rows per control source/length; post-token controls separate rows, never pooled |
| R1b controls (novel-vs-R0 per control) | CI-LOG | 48933814407, 363 rows (control sources) with 361 L36 union rows; not a single printed row — transcription must state its construction |
| R2 controls, L41–L44 | CI-LOG | 48933814407, 361 `cell`/`union` rows L41–44 (grey_exact supply only; other families print `supply=none_declared empty_by_supply=1`). Value not stated here; do not assume 0 before transcription |
| R4 controls L34 | CI-LOG | 48933814407, 361 `union` rows L34 per control source |
| R5 controls, L33–L29 | CI-LOG | 48933814407, 361 `union` rows per length/source |
| R6 controls, L28–L24 | UNRECOVERABLE | R6 never censused |

### 1.4 Gate-passer counts per placement

| Cell group | Class | Recovery source |
|---|---|---|
| Gate passers, union + R1b, all gated placements L29–44 | CI-LOG | 48933814407, 361 `gate` / `gate_r1b` rows; `gate_truncated=0` verified in log, so no placement row is UNSET-by-cap in that run |
| Tail p=10 / p=11 / p≥12 status | ARTEFACT | Already settled as admissible / declared-decision / dead (448 §2, batch-45 README); not a count cell |

### 1.5 Hash lanes

| Cell | Class | Recovery source |
|---|---|---|
| H1 per-cell counts | ARTEFACT — **no longer UNSET** | Recovered by seat 444 from CI 48926512066 log (batch-45 README: new_real_total=2 L40 only, controls new=2 each, direct_offered=10, truncated 0); supersedes 448's unpublished carry, written in parallel |
| H2 cells | UNRECOVERABLE (not yet existent) | Design only (445, batch-45 README); no run, no log, nothing to recover. Execution decision-gated |

### 1.6 R5/R6 tier cells and seat-211

| Cell | Class | Recovery source |
|---|---|---|
| R5 F_unique per length L33–L29 (only range 499..558 published) | CI-LOG | 48933814407, 361 `union` rows (real) per length |
| R5 truncated per length (only blanket-0 published) | CI-LOG | 48933814407, 361 `cell`/`union truncated_cells` rows per length |
| R6 F_unique, L28–L24 | UNRECOVERABLE | Log prints UNSET; excluded outright (seat 217 via 448); memory-bound infeasible at any F≥1 |
| R6 truncated | UNRECOVERABLE | Never censused; truncated is UNSET, not 0 |
| Seat-211 expansion true (uncapped) row counts | UNRECOVERABLE | 20,000 cap: its log/artefacts contain only the capped lower bounds; the uncapped values were never printed anywhere. Superseded in part by batch-37 tiers; closure scope stays void wherever quoted |

### 1.7 Adjacent UNSET-adjacent cells named in 448 §0/§4 and batch-45 README

| Cell | Class | Recovery source |
|---|---|---|
| Batch-24 oracle-lane truncated (not stated) | CI-LOG, with caution | Run 48927716865 log accessible and contains truncated rows, but per-script semantics must be checked row by row; word occurrence ≠ lane truncated=0. Until then D6 stands |
| Batch-26 oracle-lane truncated (not stated; D3 ≤4 gap) | CI-LOG, with caution | Run 48930083342 log accessible, same caution; D3 stands until transcribed |
| R3 admitted-subset composition (361 vs 365 scan-family tension) | CI-LOG | 48933814407, 365 admission/band rows vs 361 rows; settle before any Run C scope (batch-45 README) |
| Unique-candidate total (D7) | UNRECOVERABLE from existing artefacts | Cross-seat overlap never measured; retirable only by an authorised counts-only hash-set union in CI, never done. No log contains it |

## 2. Headline count of the freeze

Counting grouped cells as tabled above (a length×source block is
one cell; per-placement gate rows are one group): **the 448 UNSET
list freezes to 1 ARTEFACT-recovered group (H1, plus the two
already-published dedupe cells), 16 CI-LOG groups recoverable by
transcription from run 48933814407 (plus 2 caution-flagged
batch-24/26 truncated groups and the R3-composition group), 1
DERIVED-ONLY cell (R0 gross), and the UNRECOVERABLE remainder —
every R6 cell (gross, F_unique, truncated, controls, distinct,
subsumption), seat-211 uncapped counts, H2 (unrun), and the D7
unique total.** No UNSET cell is zero, closed, or searched; no
CI-LOG cell becomes quotable until transcribed and asserted in CI
on an exact commit.

## 3. What this freeze does not do

It fills nothing, prices nothing new, and authorises no run, no
census, and no transcription. The single actionable consequence is
ordering: CI-LOG cells depend on log retention for runs
48933814407 / 48927716865 / 48930083342, so if the coordinator ever
wants them, transcription should precede expiry; UNRECOVERABLE
cells need a new authorised enumeration and otherwise stay UNSET
permanently, which the tier table already tolerates (R6 excluded,
seat-211 superseded, D7 frozen).

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. This seat searched
nothing, ran nothing locally, contacted nobody, edited no shared
file, and committed nothing.

## Next step

Coordinator: accept this freeze as the quotable UNSET inventory
(448 list, H1 struck as recovered, R6/seat-211/H2/D7 unrecoverable,
the rest CI-LOG transcription candidates from 48933814407), or
commission the transcription as its own seat with a CI assertion
script. No run is authorised by this freeze.
