# Agent 234 — Spreadsheet generation (Excel/Sheets RAND/RANDBETWEEN, copy patterns) vs real fingerprint

Status: NOT SOLVED. Candidates checked: **0**. Hits: **0 pending CI**
(no hit claimed before the CI verdict). Script:
`tools/ci/check_234_gen.py` — simulation only, 15 lanes × 1,200
replicates = **18,000 simulated grids ≤ 20,000 cap**, counts only,
**not run locally** (syntax-checked only, per workspace law).

**Headline: a spreadsheet remains a plausible *renderer* (agent-188,
~15%), but every simple spreadsheet *digit-generator* shape —
plain `RANDBETWEEN`/`RAND` fill, `ROUND(RAND()*9)`, relative-
reference step formulas, amateur `IF`-equal fixes, helper-column
shuffles, and copy/fill/sort patterns — is analytically killed by
the recorded fingerprint, each on a different feature. The only
spreadsheet survivor is the agent-150 composite (lag-3 ban +
step asymmetry + gap clock + phase term) re-implemented as
formulas, which is no longer a simple author workflow and, because
`RAND`/`RANDBETWEEN` take no user seed, could never be ground or
reproduced even if identified. The CI simulation below turns each
analytic kill into a counted per-feature verdict; it cannot
identify a generator and constructs no candidate.**

Sources: `PUZZLE.md`, `HINTS.md`, `data/grid.txt`, agent-150
(fingerprint F1–F8, composite verdict, seed-search closure),
agent-188 (process census: mono cells, colour = f(letter),
spreadsheet ~15% as renderer), agent-146 (human/manual fix-up
fingerprint, via 150). No new enumeration of key material.

## 1. The real fingerprint, as the target

525 digits, row-major, 25 pairs/row (agent-150): counts 43–61
(0:52, 1:51, 2:61, 3:58, 4:54, 5:53, 6:55, 7:53, 8:45, 9:43);
zero equal digits at lags 1, 2, 3; mod-10 steps +1 = 6, −1 = 28,
steps {±3, ±4} = 328/524 (62.6%); repeat gaps min 4, max 22;
every length-10 window has digit-count spread ≤ 2; lag-10
equality 92; vertical (lag-25, same column, row above) equality
16/500; letter-P phase digits 20/20 inside the 6-arc {6,7,8,9,0,1};
17/21 rows contain every digit 2–3 times. The script recomputes
and asserts every one of these from `data/grid.txt` before
simulating, so a definition drift fails CI rather than rescoring.

Two features do most of the work against spreadsheets specifically:
the **lag-1–3 hard ban** (a single-cell formula cannot re-roll; see
§3) and the **+1/−1 asymmetry with ±3/±4 concentration** (every
reflection-symmetric formula predicts +1 = −1 in expectation).

## 2. Spreadsheet mechanics that leave fingerprints

- **Volatility.** `RAND`, `RANDBETWEEN` (and integer `RANDARRAY`)
  are volatile: any edit recalculates every unfrozen cell. A
  spreadsheet author must paste-values (or screenshot before any
  further edit) to freeze a grid. Volatility itself leaves no
  distributional fingerprint — but it forbids the natural
  "generate, then hand-fix the duplicates" order unless values are
  frozen *first*, and it means there is **no seed**: neither Excel
  nor Sheets exposes a seed parameter for these functions, so a
  spreadsheet-generated stream is unreproducible by construction.
  Even a proven spreadsheet origin yields zero grindable key bits
  (agent-150 §5, strengthened: there is not even a seed space).
- **No re-roll in one cell.** `=RANDBETWEEN(0,9)` cannot say "again
  if equal to the previous digit." The available shapes are:
  (a) accept iid; (b) an `IF` that transforms a colliding draw
  deterministically (bump lanes); (c) a helper-column allowed-list
  pick (`INDEX`/`FILTER` over digits absent from recent cells —
  modern dynamic-array Excel, awkward in Sheets); (d) freeze values
  and hand-edit cells flagged by conditional formatting (manual
  fix-up, agent-146 territory); (e) recursive `LET`/`LAMBDA` or
  iterative-calculation circular references (expert-only, and
  indistinguishable in output law from (c) if done uniformly).
- **Relative vs absolute references are the copy-pattern channel.**
  Filling a formula across/down shifts its references; `$`-locking
  freezes them. A digit formula referencing "the digit two cells
  left" (letter cells intervene — see §4) implements a stream
  constraint; referencing the cell above implements a column
  constraint; locking the reference makes every digit a function of
  one anchor (constant or iid-shifted). Fill-handle on a constant
  increments it (series); fill on a row/column duplicates it.
- **Helper-column shuffle.** Sorting 0–9 by a `RAND()` key column
  (`SORTBY(SEQUENCE(10),RANDARRAY(10))` in dynamic-array Excel, or
  sort-by-helper in Sheets) is the standard no-repeat recipe and
  produces permutation blocks, with forced counts.
- **Whole-sheet re-roll (F9 / recalc until it "looks right")**
  cannot manufacture the lag ban: an iid grid has zero lag-1–3
  repeats with probability ≈ e^(−157) ≈ 10^(−68). Cherry-picking
  whole grids is dead as an explanation; per-cell intervention is
  required, which is exactly lanes (b)–(d) above.

## 3. Lane-by-lane analytic verdicts (CI counts in §5)

Distributionally identical spellings are merged: `RANDBETWEEN(0,9)`,
`INT(RAND()*10)`, integer `RANDARRAY`, and `MOD(RANDBETWEEN(0,99),10)`
are one lane. Range-error spellings die on marginals alone and are
not simulated: `RANDBETWEEN(1,9)`, `RANDBETWEEN(0,8)`,
`INT(RAND()*9)` omit a digit (real minimum count 43);
`MOD(RANDBETWEEN(0,10),10)` doubles 0 (expected ≈ 95, real 52).

| Lane (formula shape) | Killed by | Analytic expectation vs real |
|---|---|---|
| `iid_uniform` plain fill | lag ban, steps, clock, vertical | ≈52 repeats at each of lags 1–3 (real 0); step +1 ≈ 52 (real 6); vertical equality ≈50 (real 16) |
| `round_rand9` `=ROUND(RAND()*9,0)` | marginals + all iid failures | endpoints at 1/18: E[count 0] = E[count 9] ≈ 29.2, SD ≈ 5.3; real 52 and 43 (χ² vs this model ≈ 30, df 9) |
| `step_randbetween_1_9` `=MOD(prev+RANDBETWEEN(1,9),10)` | lag-2/3, steps | lag-1 ban only; lag-2 equality prob 1/9 (≈58, real 0); steps uniform 1–9, +1 ≈ 58 (real 6), ±3/±4 ≈ 233 (real 328) |
| `step_randbetween_2_8` | −1 step, lag-2 | step −1 = 0 exactly (real 28) and +1 = 0 (real 6); lag-2 equality prob 1/7 (≈75, real 0). Its ±3/±4 share (4/7 ≈ 57%) is the closest any simple lane gets to 62.6% — and it still dies twice over |
| `if_equal_plus1` amateur fix | +1 step, sign reversed | P(step +1) = 0.2 (draw prev+1 kept, or draw prev bumped): E ≈ 105 vs real 6. The most natural spreadsheet no-repeat fix produces the *opposite* asymmetry |
| `bump_until_allowed` nested-IF / manual bump | predicted +1 excess (CI decides size) | lag ban by construction, but every repair moves the digit *up* 1–3, a directional bias against the real +1 suppression (6 vs 28). Pre-registered as a prediction, not a proof |
| `lag3_reject_stream` helper allowed-list / uniform manual re-roll | step symmetry, clock, phase, vertical | reflection-symmetric ⇒ E[+1] = E[−1]; real 6 vs 28 (p ≈ 2×10⁻⁴ conditional on 34, agent-150). Steps ≈ uniform over 1–9 ⇒ ±3/±4 ≈ 233 (real 328); lag-10 equality ≈ 52 (real 92); vertical ≈ 50 (real 16); P-arc phase-blind |
| `lag3_reject_row_reset` copy-across, own-row refs only | row boundaries + same as above | lag ban holds inside rows but the 20 row starts are unconstrained: expected ≈ 2 lag-1 boundary repeats, P(zero lag-1) ≈ 0.9²⁰ ≈ 12%, and lag-2/3 boundary windows fail more often. The natural copy-across shape is *almost* the stream lane — boundary counts are its tell |
| `lag3_reject_column` fill-down refs / transposed paste | stream lag ban | vertical equality = 0 (real 16, passes that band) but stream lag-1 repeats ≈ 52 (real 0). Column-first generation read row-major puts the ban in the wrong direction; real data has the ban in stream direction and only *suppression* (16/500) vertically |
| `shuffle_bag_blocks10` sort-by-RAND blocks | counts, boundary repeats, steps | counts forced to 52–53 (real 43–61); lag-1 repeats only at 52 block boundaries, E ≈ 5.2 (real 0); steps ≈ uniform 1–9 (+1 ≈ 58) |
| `shuffle_row_2perm5` per-row permutations | rows-balanced exact, steps | every row has each digit 2–3 times ⇒ 21/21 balanced rows (real 15/21, corrected in CI fix); permutation-boundary repeats inside rows |
| `copy_row_down` / `copy_col_across` | exact duplication | 1 distinct digit row / column; vertical equality 500/500 or horizontal equality everywhere. Real grid: script prints distinct digit rows/columns (expected 21/25); no duplication structure (agent-005/188 census) |
| `sorted_rows` Data>Sort per row | step signs | within-row steps all ≥ 0; real steps occupy every mod-10 class |
| `fill_series_plus1` drag-fill increment | step +1 | step +1 = 524/524 (real 6); period-10 stream |

The P-arc deserves one line of its own: P sits at stream phase 17
mod 26, hence at *varying* columns row to row (25 pairs/row shifts
phase by −1). No column-based or row-based spreadsheet rule can
single out P; only a formula that references the letter cell
(`=IF(letter="P",MOD(RANDBETWEEN(6,11),10),…)`) or a stream-index
formula can. That is a deliberate letter-conditioned composite,
not a copy pattern — and it would still need the lag ban, the
asymmetry, and the clock bolted on separately. Phase-blind lanes
pass the p_arc ≥ 19 band with probability ≈ 5×10⁻⁴ each
(20 draws, arc prob 0.6), so ≈ 0–1 of 1,200 replicates per lane is
the null expectation, not evidence.

## 4. The letter cycle and colour, spreadsheet-side

- `=CHAR(RANDBETWEEN(65,90))` letters are iid — the exact 26-cycle
  kills random-letter formulas outright.
- The natural sheet cycle, `=MID("TUVW…",MOD(COLUMN()-1,26)+1,1)`,
  repeats identical letters every row. The real −1 phase shift per
  row requires a stream-index formula
  (`MOD((ROW()-1)*25+COLUMN()-1,26)`) or generating one long
  column and wrapping it into rows — i.e. thinking of the grid as
  a wrapped stream, which is script thinking (agent-188 §2), not
  sheet thinking. Possible, but it is a deliberate construction,
  and it pairs naturally with stream-order digit constraints
  (references two/four/six cells left), not with column rules.
- Colour = f(letter class) needs letter and digit in *separate*
  cells (50 columns): conditional formatting cannot colour part of
  a concatenated pair cell. So a spreadsheet original is a 21×50
  cell grid with neighbour-referencing format rules for the
  white/pink split — buildable (agent-188), but every digit
  constraint formula must then reach back 2/4/6 columns, past the
  intervening letter cells. Awkwardness is not impossibility; it
  is a prior against the composite-in-formulas survivor.

## 5. CI simulation design and pre-registered reading

`check_234_gen.py`: 15 lanes above × 1,200 replicates, deterministic
seeds, 18,000 grids total (cap 20,000). Per lane it prints counts
only — replicates passing each single-feature band (lag-1–3 zero;
step +1 ≤ 12; step −1 ≥ 20; ±3/±4 ≥ 300; max gap ≤ 26; window-10
spread ≤ 2; lag-10 equality ≥ 75; vertical equality ≤ 28; P-arc
≥ 19/20; ≥ 15 balanced rows; count range within [40, 64]) — and
the joint core conjunction **C** = the first nine bands. The real
grid passes C (asserted in-script).

Reading rules, fixed before the run:

1. **Joint count 0** for a lane = that spreadsheet shape is killed
   as the sole mechanism by C; the per-feature counts name which
   feature(s) did it, and §3's analytic table says whether that
   was the predicted killer. Expected outcome: joint 0 for all
   15 lanes, with `lag3_reject_stream`/`row_reset` passing the lag
   band and failing steps/clock/vertical, `step_randbetween_2_8`
   passing ±3/±4 most often and failing −1/lag, shuffle lanes
   passing clock/window bands and failing counts/steps, and
   copy/sort/series lanes failing almost everything.
2. **Nonzero joint count** for any lane = only "not killed by C."
   It is not identification (1,200 replicates, one conjunction,
   post-hoc bands): that lane would owe transfer-metric scoring
   (agent-076/150 rules) before any process claim, and §2's
   no-seed point would still block any key-recovery use.
3. A lane passing a band it was predicted to fail (e.g.
   `bump_until_allowed` showing no +1 excess) revises §3's
   prediction for that lane only; it does not revive other lanes.
4. Nothing in this seat bears on extraction semantics, the grey
   map, or candidate space. Candidates checked: 0 by design.

## 6. Verdict and next step

Spreadsheet-as-renderer stays at agent-188's ~15% (pixels cannot
separate it from script+HTML). Spreadsheet-as-digit-generator:
every simple formula/copy shape is dead on at least one recorded
feature, most on several, and the two most author-natural shapes
(plain `RANDBETWEEN` fill; `IF`-equal bump fix) fail in opposite
directions on the +1 step (52 and ≈105 expected vs 6 real) — the
real stream's +1 suppression is precisely what spreadsheet
no-repeat recipes do *not* produce. The survivor is the agent-150
composite implemented in formulas, which inherits that seat's
verdict: underdetermined, post hoc per ingredient, and — unique to
the spreadsheet version — seedless and unreproducible, so it can
never feed a grind, a rainbow table, or BSGS.

Next step: coordinator adds `tools/ci/check_234_gen.py` to the
batch-24 CI run and reads it only through §5. Do not commission
further spreadsheet seats unless an author answer (agent-188 P5:
code vs spreadsheet vs AI) names a spreadsheet, in which case the
only live question is the composite-in-formulas shape and the
manual fix-up edit rule — provenance, still not key material.

## Candidates checked

0. No candidate was constructed, checked, or printed; the
simulation generates digit grids for fingerprint counts only and
prints none of them.

## Hits

0 pending CI. Puzzle remains NOT SOLVED.
