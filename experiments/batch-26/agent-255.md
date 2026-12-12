# Agent 255 — Manual / by-eye construction: human typing the digits

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
Script: `tools/ci/check_255_puz.py` (written, syntax-checked
in-memory only, **not run locally**; CI only, counts/statistics only).
Sources: PUZZLE.md (525 digits in 21×25 letter/digit pairs; key-first
vs grid-first unresolved), agent-235 (grid rendered as 525
pair-elements snapped to integer pixels, residual jitter ≤0.04 px —
layout is machine-made, but that says nothing about who chose the
digits typed into the cells), agent-247 (retrofit hand-tweaks: pure
families fail jointly; asymmetric noticing repeat ≈1.0 / +1 ≈0.9 /
−1 ≈0.5 plus a re-pick flavour between add-bump and set-to-prev+3/+4
is the only shape that can bracket (+1=6, −1=28, share34=328,
lag1–3=0); three tuned knobs, provenance only), agent-238 anchors
(lag9/10/19/28/29 equality = 89/92/99/104/105, the ~9.5 repeat
clock).

**Headline (pre-CI, analytic): typing-by-eye is a different process
from 247's retrofit, and the difference prices the knobs. Rejection
at typing time renormalises the accepted distribution, so 247's
notice rates do not transfer: imported (1.0/0.9/0.5) should leave
−1 too high (~35–45 vs real 28) because unnoticed −1 proposals are
~5% of proposals but ~8% of accepted digits; matching −1 needs
minus-notice ≈0.7, a refit, not a transfer. The local fingerprint
(lags 1–3, ±1, share34) is reachable only in a tuned corner —
repeat-notice essentially exactly 1.0, memory window exactly 3,
re-pick mix q≈0.5 between add-bump and setprev — at an effort of
~850–900 mental proposals and ~3,300 comparisons for 525 cells.
And no local typing rule produces the held-out clock: lag28/29
should sit at ~52±7 in every model vs real 104/105, extreme
everywhere, joint_full = 0. Manual construction as the sole
mechanism is therefore expected rejected even if a tuned model
can_produce_local_only; a human typing freely does not generate a
period-28/29 repeat clock, an exact 3-digit memory window, and
perfect repeat avoidance while missing a third to a half of
descending steps. CI prices the 20 models below; the verdict stands
unless some model joint-matches full (local + clock) at ≥1%.**

## 1. What is new vs 247 / 238 / 235

247 repaired a finished iid stream; 238 tested code-shaped
constrained generators. Neither simulated a human *constructing*
the stream digit by digit: propose a digit mentally, glance at the
previous few, reject it if it repeats or steps by one, think of
another. Three consequences are testable and distinct:
(i) **renormalisation** — rejected proposals never enter the stream,
so every unnoticed-violation rate is divided by the per-proposal
acceptance probability (~0.6), inflating surviving ±1 counts
relative to retrofit at the same notice rates;
(ii) **effort is intrinsic** — proposals, re-picks and comparisons
per typed digit are outputs, not assumptions, and manual
plausibility can be priced in minutes;
(iii) **manual fingerprints** — row-boundary blindness (the previous
digit sits at the far end of the row above, 25 pairs/row per 235),
fatigue across the sitting, centre/favourite-digit proposal bias,
and a memory window set by eye (whole row visible) rather than by
code (exactly 3) all leave signatures no retrofit/code model has.
235 closes hand-*placement*; this seat prices hand-*choice* inside
the machine-rendered pair cells, which 235 leaves open.

## 2. Analytic arithmetic (estimates; CI decides)

Per proposal at a typical position (previous 3 distinct): repeat of
prev-3 ≈30%, +1 step ≈10%, −1 step ≈10%, clean ≈57% (overlaps
aside). With notice (1.0/0.9/0.5), acceptance per proposal
≈ 0.57 + 0.10·0.10 + 0.10·0.50 ≈ 0.63, hence:

- **Effort.** Proposals ≈ 525/0.63 ≈ 830–900; re-picks ≈ 310–380;
  comparisons ≈ 4 per proposal (3 window + step) ≈ 3,300. At
  1.5–3 s per propose-check-repick decision plus typing 525 pair
  cells, that is a focused **25–50 minute sitting** — plausible as
  deliberate construction, not a casual tidy-up, and it must be
  sustained without one repeat slip (below). Whole-row window
  checking multiplies comparisons several-fold (>10,000) and is
  priced implausible on effort alone before its fingerprint fails.
- **±1 transfer failure.** Final +1 ≈ unnoticed +1 proposals /
  accepted ≈ 0.01/0.63 ≈ 1.6% ≈ 8 (window [0,12]: pass). Final −1
  ≈ 0.05/0.63 ≈ 7.9% ≈ 41, less whatever re-pick flavours remove
  (setprev re-picks never create −1; add-bump rarely) → ~35–45 vs
  real 28, mostly above the [20,36] window. Minus-notice 0.3 →
  −1 ≈ 55 (fail high); 0.7 → −1 ≈ 26 (pass). Plus-notice 0.7 →
  +1 ≈ 24 (fail); 1.0 → +1 ≈ 0–2 (pass, but then ascending steps
  are perfectly policed while descending are half-missed — the
  salience gap widens). So the notice knob that fits typing
  (≈0.7) is not the knob that fit retrofit (0.5): whichever process
  ran, its parameters were tuned to the same three numbers, which
  is fitting, not identification (247's conclusion, now priced
  from the other direction).
- **Repeat perfection.** Repeat-classified proposals total ~250
  over the stream (first proposals plus re-picks). Repeat-notice
  0.98 leaves ~3–6 typed lag1–3 equalities → joint_local ≈ 0.
  Even 0.995 leaves ~1 expected leak. The exact 0/0/0 ban needs
  repeat-notice ≳0.999 sustained over ~850 decisions, while
  −1-notice sits at 0.5–0.7. Repeats are salient, but that is a
  >300× miss-rate ratio between two things the eye checks in the
  same glance.
- **Window exactly 3 is code-shaped.** k=1 leaks lag2/lag3 at
  ~40 each. k=5 forces lag4=lag5=0; whole-row forces lag4–24
  within-row repeats to ~0, against real lag9=89, lag10=92 —
  extreme by construction. A human with the row in front of them
  sees more than 3 back; a human remembering only the last digit
  sees less. Exactly-3 is what a loop `for lag in 1..3` does.
  (Real lag4 is printed by CI as the k=5 discriminator.)
- **Share34 and the q knob.** Typing renormalisation lifts all
  flavours vs retrofit: redraw ≈52–56% (below window
  [58.8%, 66.4%]), add-bump ≈57–61% (repaired +1→+4/+5, −1→+2/+3
  land half in-zone), setprev ≈66–72% (every re-pick in-zone),
  jump34 (re-pick step ∈ ±3/±4) highest of all. Mix q=P(setprev)
  interpolates: q≈0.25–0.75 plausibly lands share34 in-window, so
  q is a *broad* knob for share — the binding constraints are
  −1 (notice) and lags (repeat perfection + window), not q.
  247's bracket survives typing, shifted up by renormalisation.
- **Clock (held out).** Every model here is local (window ≤ row),
  so lag28/29 equality ≈ 52±7, lag9/10/19 likewise near-iid,
  vs real 104/105 and 89/92/99. Extreme in every model;
  joint_full (local ∧ lag28≥85 ∧ lag29≥85) = 0 expected. A typist
  copying/transforming a source with period-28/29 structure could
  inherit the clock, but that is no longer free manual
  construction — it relocates the generator to the source.
- **Manual fingerprints (held out, real values printed by CI).**
  Row-blind (boundary notice ×0.25): boundary_small ≈3–4 of 20
  vs ≈1–2 under uniform notice; if real boundary_small is extreme
  high vs notice_mix50 and matches rowblind, that is the first
  positive manual evidence in the programme — and it would still
  not explain the clock. Fatigue: late_minus_early_small > 0
  materially only in the fatigue model. Centre-biased proposals:
  marginal_range inflated vs the near-uniform real marginals
  (agent-231) — favourite-digit typing should show there first.

## 3. CI script design (`tools/ci/check_255_puz.py`)

- 20 models × 1,000 replicates = 20,000 simulated 525-digit
  streams = cap 20,000, asserted. Deterministic seeds
  255001–255020, never printed; streams summarised in memory,
  counts/aggregates only; `candidates_checked=0 hits=0`.
- Families: 2 perfect-typing controls (repeat-only redraw,
  abs1 redraw); 7 asymmetric-notice (1.0/0.9/0.5 imported from
  247) × re-pick flavour {redraw, addbump34, setprev34, mix
  q=0.25/0.50/0.75, jump34}; 11 knob-pricing variants around
  notice+mix50 (minus-notice 0.3/0.7, plus-notice 0.7/1.0,
  repeat-notice 0.98, window k=1/k=5/whole-row, row-boundary
  notice ×0.25, centre-biased proposals, fatigue decay
  repeat 1.0→0.92 / plus 0.9→0.6 / minus 0.5→0.25).
- Typing loop: propose → classify (repeat-in-window > +1 > −1) →
  noticed: reject/re-pick; unnoticed: type anyway. After 12
  consecutive rejects at one position, re-pick falls back to fresh
  redraw (counted; prevents setprev oscillation deadlock, as 247).
  Attempt budget 200/position; truncated streams excluded,
  reported, verdict `inconclusive_truncated` (expected 0).
- Metrics: lags 1,2,3,4,9,10,19,25,26,28,29; plus1, minus1,
  share34, wrap counts, marginal_range, boundary_small (/20),
  within_small (/504), late_minus_early_small; effort proposals /
  repicks / comparisons / unnoticed / fallbacks (sim only).
  Real anchors asserted before simulation (lags 1–3 = 0, +1 = 6,
  −1 = 28, share34 = 328, lag9/10/19/28/29 = 89/92/99/104/105);
  other real metrics printed for the §2 discriminators.

## 4. Pre-registered reading rules

1. **joint_local** = lag1=lag2=lag3=0 ∧ plus1 ∈ [0,12] ∧
   minus1 ∈ [20,36] ∧ share34 ∈ [308,348] (247's rule).
   **joint_full** = joint_local ∧ lag28 ≥ 85 ∧ lag29 ≥ 85.
   `can_produce_full` iff joint_full ≥ 1% with ≤1 core extreme
   (real percentile ≤0.005 or ≥0.995; core = lag1,lag2,lag3,
   plus1,minus1,share34,lag28,lag29; notice models exempt
   plus1/minus1, fitted in 247). `can_produce_local_only` iff
   joint_local ≥ 1% but not full. joint_local > 0 below 1% =
   borderline. Else rejected as sole manual process.
2. Expected outcome per §2: **no can_produce_full; at most
   can_produce_local_only** for a tuned subset — most likely
   notice_mix50_minus07 (and possibly mix25/mix75 at imported
   notice if −1 lands lower than estimated), each with lag28/29
   extreme. Perfect controls fail ±1/share by symmetry or
   construction; repeat098 fails lags; k1 fails lag2/3; k5 and
   rowwindow fail lag4/lag9; centre fails marginal_range;
   rowblind/fatigue match local legs only as well as mix50 does
   and are read on boundary_small / late_minus_early_small
   percentiles, not joint. That outcome prices manual
   construction as: local fingerprint purchasable with 4 tuned
   knobs (repeat-notice ≈1, plus-notice ≈0.9, minus-notice ≈0.7
   refit, window exactly 3; q broad) plus ~850 proposals of
   effort — and the clock not purchasable at any knob setting.
   Verdict: **manual/by-eye rejected as sole construction;
   provenance only, no key bits** (agents 194/240 closure).
3. If imported-notice mix50 itself reaches joint_local ≥ 1%, the
   transfer price drops (247's rates serve both processes) but
   the clock leg and window/repeat-perfection prices stand;
   record local-only sufficiency, still not identification.
4. If any model reaches can_produce_full, §2's clock arithmetic
   is wrong somewhere — stop and re-derive before any synthesis
   claim; do not seed-search the surviving model.
5. Effort plausibility is a price, not a fit metric: a surviving
   local shape costing ≳1,000 proposals / ≳4,000 comparisons, or
   requiring repeat-notice ≥0.999 with minus-notice ≤0.7, is a
   script wearing a human costume and collapses into the closed
   generator question (240). Boundary/fatigue percentiles are
   the only outcomes that could argue *for* a human hand, and
   only as a component (e.g. hand-finishing a generated stream),
   never as sole mechanism while the clock stands.

## Candidates checked

0. No candidate constructed, checked, or printed; no local run.

## Hits

0. Puzzle remains NOT SOLVED.

## Next step

Coordinator: run `tools/ci/check_255_puz.py` in the batch-26 CI
job and read it only through §4. Expected: tuned notice+mix models
can_produce_local_only at best (minus-notice 0.7 the likely
survivor), lag28/29 extreme in all 20, effort ~850 proposals —
record manual construction as rejected-as-sole / composite-only
provenance in the batch-26 synthesis, and do not commission
further manual-process seats without author evidence about how
the digits were made.
