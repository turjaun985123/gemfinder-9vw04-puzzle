# Seat 375 — CI workflow/step audit (batches 28–37)

Candidates checked 0, hits 0, NOT SOLVED. Static audit only: read
`.github/workflows/verify.yml`, `tools/ci/` listing (187 `.py` files:
185 `check_*.py` + `harness.py` + `sim_076_generator.py`), batch
READMEs 28–37, plus text searches over those files. No local runs, no
workflow edits — recommendations only.

## 1. Current workflow: temporary steps removed — YES, verified in file

`verify.yml` is 18 lines, 4 steps, nothing batch-specific:

1. `actions/checkout@v4`
2. `actions/setup-python@v5` (Python 3.12)
3. `Oracle + data tests`: `python -m unittest discover -s tests -v`
   (2 test files; they import `tools/verify`, not `tools/ci/`)
4. `Census`: file counts for assets/sources/experiments + HIT grep

Zero references to `tools/ci/`, `check_*`, `harness`, or `sim_*` in the
workflow (0 matches). So every temporary per-batch step that batches
28, 29, 32, 34, 35, 36, 37 claim was removed is indeed absent now.
Batches 30/31 had no checker scripts; batch 33 explicitly had none
("no candidate scripts this batch"), so no removal was owed there.
Caveat: the current file proves the *end state* only; removal timing
rests on the README assertions.

## 2. Counts-only artefacts — mostly yes, one broken census leg

- No `upload-artifact`, no `actions/cache` (0 matches): the only CI
  artefacts are stdout logs. Nothing candidate-shaped is persisted.
- Checker scripts print counters: 185/185 `check_*.py` contain
  `print(`; sampled print lines (271, 281, 313, 331, 341, 354, 361,
  362) emit family names + counts (`checked=`, `hits=`, `truncated=`,
  `F_unique=`, caps) and metadata (JPEG markers/dimensions, font face
  names, grid letter/digit counts). No candidate/WIF strings in sampled
  output lines; `WIF|privkey` tokens appear in 90 files as code
  vocabulary, not printed values (static sample, not exhaustive proof).
- `harness.py` prints counters, then a bare `HIT`/`RELATION_HIT` line
  (lines 13, 443) — sealed-hit discipline intact in code.
- Only file-writing checker is `check_317_mitm.py`, and it writes
  inside `tempfile.TemporaryDirectory()` (line 330) — synthetic
  checkpoint fixtures, deleted with the runner, never uploaded.
- **Defect: the Census HIT grep cannot work as written.**
  `grep -R "HIT" experiments/ || echo "hits: 0"` currently matches
  188 lines across 88 experiment files (all documentation mentions;
  0 bare `HIT` lines). It therefore prints doc noise, never prints
  `hits: 0`, and — since grep success exits 0 — can never fail the
  step even if a real hit were recorded. It is decoration, not a gate.

## 3. Verdict traceability, batches 28–37 (from READMEs only)

| Batch | Commit(s) in README | CI run(s) in README | Steps removed? |
|---|---|---|---|
| 28 | — none | 48930753420 GREEN first push | "removed after green" |
| 29 | — none | 48931372409 RED, 48931417576 RED, 48931520740 GREEN | "Steps removed" |
| 30 | — none | 48931793792 GREEN first push | n/a, no scripts |
| 31 | — none | 48931955339 GREEN first push | n/a, no scripts |
| 32 | `c5d1a4b` RED → fix `d157fab` | 48932249666 RED, 48932294101 GREEN | verdict commit, unnamed |
| 33 | `0c086f4` | 48932589940 GREEN first push | n/a, no scripts |
| 34 | `6ed22ae` RED → fix `1439eaa` | 48932961967 RED, 48932995383 GREEN | verdict commit, unnamed |
| 35 | `536ba54` | 48933283866 GREEN first push | verdict commit, unnamed |
| 36 | `05816d3` | 48933498062 GREEN first push | verdict commit, unnamed |
| 37 | — none | 48933814407 GREEN first push | verdict commit, unnamed |

Gaps, counted:

- 5/10 READMEs (28, 29, 30, 31, 37) name no commit at all — batch →
  commit link exists only via CI run id.
- 7/10 (every batch that removed steps) do not record the
  removal/verdict commit or its CI run. That is structural: a commit
  cannot contain its own run id. The de facto proof the stripped
  workflow stayed green is the *next* batch's first push — which
  exists for 28–36 but not yet for 37 (batch 38's first push will be
  it). No README retro-records the previous verdict run.
- Red→fix→green chains are well recorded where they occurred
  (29, 32, 34), with failure causes named. Batch 32 also traces
  older artefacts precisely (batch-20 commit `7938071`, CI
  `48837408523`; batch-22 CI `48926232343`).

## 4. Orphan scripts / wired-but-undocumented

Definitions matter: by design, checker scripts are wired temporarily,
then unwired, and kept as archive. So "currently unwired" = 187/187
and is not itself a fault. The audit questions are documentation and
evidence of ever being wired:

- **Undocumented orphans: 0.** Every one of the 187 `tools/ci/*.py`
  files is mentioned by name/stem somewhere in `experiments/**/*.md`.
- **README-level documentation is sparse:** only 29/187 scripts are
  named in any batch README; 158 are documented only in seat files.
  READMEs 28–37 name 19 (incl. `harness.py` and the older
  `check_219_dedupe.py`, explicitly flagged in batch 32 as "not wired
  into current workflow" — a correctly labelled archival orphan).
- **Wired but unnamed in their own batch README (28–37): 23 confirmed
  + 1 ambiguous.** Batch 28: 8 scripts (271–278), counts per seat in
  README, 0 filenames. Batch 29: 8 counted (281, 282, 283, 284, 286,
  287, 288, 289), 0 filenames; `check_285_alg.py` exists and its seat
  file asks the coordinator to wire it, but the README checked-total
  excludes seat 285 — wired-with-unreported-count vs never-wired
  cannot be settled from the README. Batch 37: header says "seats
  361–368 census all pass" (8 scripts) but only `check_361_tiers.py`
  is named; 362–368 unnamed. Batches 32, 34, 35, 36 name every script
  they ran (4/4, 6/6, 4/4, 2/2) — the good pattern.
- **Never-wired cannot be proven from current files** for the 144
  pre-271 checkers + `sim_076_generator.py`: current workflow +
  READMEs 28–37 show only that they are unwired *now* and mentioned
  in seat files. Settling "never wired" needs workflow history,
  which was outside this seat's named sources.

## 5. Recommendations (no edits made)

1. Fix or drop the Census HIT grep: e.g. `grep -RxnE 'HIT|RELATION_HIT'
   experiments/` with a failing exit if matched (bare-line match
   excludes all 188 current doc mentions), or delete the leg and rely
   on harness exit codes.
2. Retro-record verdict runs: each batch README adds one line naming
   the previous batch's verdict commit + its CI run id, closing the
   structural self-reference gap (starting with batch 37's).
3. Name every wired script in the batch README CI line (the 32/34/35/36
   pattern); seat counts alone left 23 scripts filename-undocumented
   in 28/29/37, and seat 285's wiring status ambiguous.
4. Add a `tools/ci/MANIFEST` (script → batch → CI run → wired/removed)
   generated at verdict time, so orphan status is a lookup, not an
   audit. Backfill is optional; forward-only already pays.
5. Minor hardening when next touched: `permissions: contents: read`,
   `timeout-minutes`, and pinning actions beyond mutable `@v4`/`@v5`
   tags. None is load-bearing for a counts-only public repo.

Candidates 0, hits 0.
