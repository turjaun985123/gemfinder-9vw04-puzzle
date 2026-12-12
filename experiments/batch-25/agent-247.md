# Agent 247 — Retrofit hand-tweaks: swap vs bump +3/+4 vs redraw

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
Script: `tools/ci/check_247_retro.py` (written, syntax-checked
in-memory only, **not run locally**; CI only, counts/statistics only).
Sources: agent-231 (reflection-symmetric rules force E[+1]=E[−1];
distance rules suppress −1 as hard as +1, both ≈6 wrap-only;
explicit +1 ban leaves −1 ≈65, share ≈50%), agent-238 (sequential
constrained generation head-to-head; anchors lag1–3 = 0/0/0,
+1 = 6, −1 = 28, ±3/±4 count = 328/524 = 62.6%), batch-24 README
(all simple generator classes rejected as sole mechanism; generator
CLOSED provenance-only per agent-240).

**Headline (pre-CI, analytic): no pure tweak family can jointly
produce (+1=6, −1=28, share34=328, lag1–3=0). Swap and redraw are
provably dead under any symmetric violation rule — reflection
d → −d (mod 10) invariance forces E[+1] = E[−1], and their share34
is capped near 44–55%. The directed bump family is the only one
that moves both numbers the right way (it destroys +1 steps by
pushing them to +4/+5 and lands repaired steps in the ±3/±4 zone),
but every pure form misses one leg: perfect sequential bump forces
−1 = 0, repeat-only bump leaves ±1 ≈ 42 each, and one parallel
pass (no recheck) destroys the lag bans and the share via the
outgoing-step shift. Matching all three legs needs a composite —
sequential scan, perfect repeat repair, asymmetric noticing
(repeat ≈ +1 ≫ −1), and a bump flavour between add-to-current
(share undershoots) and set-to-prev+3/+4 (share overshoots) —
three tuned knobs for three numbers. That is a fit, not an
identification, and it is provenance only (agent-194/240): the
digits are already known exactly, so tweak-process ID adds no
key bits. CI prices the 20 models below against the pre-registered
joint-match rule; the analytic verdict stands unless a model the
arithmetic says cannot joint-match does so at ≥1%.**

## 1. Retrofit framing, and what is new vs 231/238

Key-first retrofit (agents 187/189 shape): the key predates the
grid, the 525 digits are filler, and the author generated them
naively (modelled here as iid uniform) then hand-tweaked ugly
spots — repeats and small steps — before rendering. Seats 231/238
priced *generation* rules (digit chosen constrained at birth).
Repair of a finished stream differs in three testable ways:
(i) **locality** — a sequential left-to-right scan rechecks the
current digit against already-final predecessors, while a single
parallel pass flags violations in the original stream, repairs
them once, and never revisits the outgoing step each repair
disturbs; (ii) **direction** — bump +3/+4 is not reflection
symmetric, redraw/swap are; (iii) **noticing** — a human scanner
can miss violations at rates that depend on salience, which no
code loop in 231/238 did. Base-stream confounding is stated up
front: if the filler itself was step-biased at birth, tweak
inference from the final digits alone is underdetermined — this
seat prices tweak processes on an iid base, nothing more.

## 2. Analytic arithmetic (estimates; CI decides)

Iid base: +1 ≈ −1 ≈ 52, share34 ≈ 210 (40%), each lag equality
≈ 52. Violation rates on the base: repeat-within-prev-3 flags
≈27% of positions (~140); repeat-or-|mod step|=1 flags ≈43%
(~225); repeat-or-(+1 step) flags ≈35% (~184). Those flagged
counts are also the author-effort price: hand-tweaking 140–225 of
525 digits, each checked against the previous three, is not a
casual tidy-up — done by script it is just a generator again
(231/238/240, closed); done by hand it needs the salience story
in §3.

- **Swap / redraw, symmetric violation (R or abs1): dead by
  symmetry.** Both repairs and both violation sets are invariant
  under d → −d, so E[+1] = E[−1] exactly, whatever the scan.
  Perfect sequential versions force +1 = −1 = 0; repeat-only
  versions leave ±1 ≈ 42 each (base ±1 steps survive unless the
  digit also repeats lag2/3, ≈19%). Share34: redraw-until-clear
  under abs1 samples from ~5–7 allowed digits of which the
  ±3/±4 digits are ~3.2 expected survivors → share ≈52%;
  swap additionally preserves the iid multiset exactly, so
  marginals stay iid-wide. Neither reaches 62.6%, and neither
  splits 6 from 28. Swap-anywhere in parallel also re-breaks
  already-clean positions, so lag bans fail.
- **Add-bump +3/+4 (digit += 3/4 mod 10, until clear), sequential,
  abs1 violation: share right, asymmetry absent.** A flagged step
  s ∈ {9,0,1} lands at s+3/4 ∈ {2,3,4,5}; unflagged steps keep
  s ∈ {2..8}. Ignoring lag2/3, final step masses are roughly
  P(2)=P(3)=P(4)≈0.20, P(5..8)≈0.10, so share34 ≈60%, and
  repeat-triggered extra bumps mostly preserve share (3→6, 4→7
  stay in-zone; 6→9→2, 7→0→3 re-clear into/near zone). This is
  the only pure family that plausibly lands share34 in
  [308,348]. But perfect scanning forces +1 = −1 = 0 exactly —
  real −1 = 28 is then impossible, joint-match = 0 by
  construction. The mirror control (bump −3/−4) is identical
  under a symmetric violation set: bump direction only bites
  when the violation/notice rule is itself asymmetric, or when
  there is no recheck.
- **Set-to-prev+3/+4: share overshoots.** Every repaired step is
  exactly +3/+4, i.e. in-zone with probability 1. Under abs1:
  flagged ≈43% all in-zone plus unflagged in-zone steps
  ≈0.40·0.81 ≈32% → share ≈75% (~395), far above 328. Under
  plus1-only violation: ≈35% + 32% ≈67% (~354), still high, and
  −1 ≈42 survives. Under repeat-only: ≈27% + 32% ≈59% (~311,
  in-window) but ±1 ≈42 each. No violation set fixes ±1.
- **Repeat-only repair, any family: ±1 leg dead.** Even the most
  share-generous repair (setprev) only reaches share ≈59% while
  leaving +1 ≈ −1 ≈ 42. The ±1 suppression in the real stream
  (6 and 28 vs iid 52) requires small steps themselves to have
  been targeted; repeats alone cannot do it.
- **Plus1-only targeting (author hates counting up): direction
  right, magnitudes wrong** — agent-231's ban-+1 arithmetic in
  repair form. Perfect sequential repair gives +1 = 0, but −1
  survives at ≈42 (only repeat-flagged −1 steps get repaired,
  and add-bump creates a few new −1 from s=6/5 repeat repairs),
  vs real 28; share ≈50% (add-bump) to ≈67% (setprev). −1 is
  too high in every variant: real −1 was itself suppressed to
  roughly half of iid, so descending steps were targeted too,
  just less effectively than ascending ones.
- **Linear |diff| ≤ 1 targeting (author's eye, not mod-10):**
  9→0 and 0→9 are not small steps visually, so perfect repair
  leaves +1 and −1 as wrap-only counts, ≈6 each (agent-231
  distance-rule arithmetic). That matches real +1 = 6 and
  share ≈60% under add-bump, but predicts −1 ≈6, not 28. The
  script prints the real wrap counts (plus1_wrap, minus1_wrap)
  as a diagnostic: if most of the real 28 are linear descending
  steps, the eye/distance reading is dead for −1 however well
  it fits +1.
- **Parallel one-pass repair (flags on original, repair once, no
  recheck): lag and share collapse.** Final step at i is
  s_i + bump_i − bump_{i−1}; the outgoing shift −3/−4 undoes the
  in-zone landing whenever the previous position was also
  flagged (≈43% under abs1), pulling share back toward ~40%,
  and repairs create fresh lag1–3 equalities nobody revisits.
  This is the one form where bump direction creates genuine
  +1/−1 asymmetry in the outgoing steps — and it is exactly the
  form that cannot keep lag1–3 = 0/0/0 over 525 digits. A
  hand author who repaired in one pass and never rechecked
  would have left repeats; the real stream has none at lags
  1–3, so either the scan was sequential-with-recheck or there
  were multiple passes (which converge toward the sequential
  models above).
- **Asymmetric noticing is the only shape that fits ±1 + lags:**
  repeat noticed ~always (lag bans are exact over 525 — a miss
  rate above ~0.5% on ~140 repeat flags would likely leave a
  survivor), +1 noticed ~90% (52 → 6), −1 noticed ~50%
  (52 → 28). Salience ordering repeat > ascending > descending
  is behaviourally narratable. But with notice rates fitted to
  ±1, the held-out leg is share34, and the two bump flavours
  bracket it from opposite sides: add-bump ≈52–56% (repaired
  steps land in-zone only ~half the time) vs setprev ≈71%
  (repaired steps always in-zone; 38% noticed-flagged + 32%
  unflagged in-zone). Real 62.6% sits between, reachable by
  mixing flavours or tuning a bump-until-in-zone rule — i.e. by
  adding the third knob. CI tests whether either pure flavour
  nevertheless joint-matches at ≥1%; arithmetic says no.

## 3. CI script design (`tools/ci/check_247_retro.py`)

- 20 models × 1,000 replicates = 20,000 simulated 525-digit
  streams = cap 20,000, asserted. Deterministic seeds
  247001–247020, never printed; streams summarised in memory,
  counts/aggregates only; `candidates_checked=0 hits=0`.
- Families: 14 sequential (violation {R, abs1, plus1, linabs1} ×
  repair {redraw, addbump3, addbump34, setprev34, swapfuture},
  plus mirror-bump control), 4 parallel one-pass (redraw /
  addbump34 / swapany under abs1, addbump34 under R), 2
  asymmetric-notice sequential (addbump34, setprev34; notice
  rates repeat 1.0 / +1 0.9 / −1 0.5, labelled FITTED).
- Metrics per stream: lag1/2/3 equality, plus1, minus1, share34,
  plus1_wrap, minus1_wrap, marginal_range, tweaked-position
  count (author effort). Real anchors asserted before simulation
  (lags 0/0/0, +1 = 6, −1 = 28, share34 = 328); real wrap counts
  and marginal range printed for the §2 diagnostics.
- Repair-loop attempt budgets counted via `truncated`; a
  truncated stream is excluded, reported, and makes that model's
  verdict `inconclusive_truncated` (expected truncated = 0;
  setprev oscillation between prev+3/prev+4 falls back to an
  add-bump after 12 attempts, swapfuture at the last position is
  the only structural truncation risk).

## 4. Pre-registered reading rules

1. **Joint-match** = lag1=lag2=lag3=0 ∧ plus1 ∈ [0,12] ∧
   minus1 ∈ [20,36] ∧ share34 ∈ [308,348] in one replicate.
   A family **can produce** the fingerprint iff joint-match
   fraction ≥ 0.01 and ≤1 core extreme flag (real percentile
   ≤0.005 or ≥0.995; core = lag1,lag2,lag3,plus1,minus1,share34;
   fitted notice models exempt plus1/minus1, which their notice
   rates were chosen to match). Joint > 0 but < 0.01 =
   borderline. Joint = 0 or ≥3 core extremes = rejected as sole
   tweak process.
2. Expected outcome per §2: **no model can_produce.** Perfect
   sequential abs1 models joint-match 0 by construction
   (minus1 = 0); repeat-only and plus1-only models fail minus1
   (≈42, extreme) and mostly share; parallel models fail lags
   and share; swap/redraw fail symmetry/share; notice models
   pass lags and (by construction) ±1 but miss share34 in
   opposite directions (addbump low, setprev high), each with
   share34 extreme. That outcome confirms the headline: retrofit
   hand-tweaking as a *pure* process is dead; only a tuned
   composite fits, which identifies nothing.
3. If any unfitted model reaches can_produce, it is a named
   tweak shape for the batch-25 synthesis and nothing else — no
   seed/base-stream search, no oracle candidates (agent-194/240
   closure stands; a surviving repair shape does not recover
   the pre-tweak filler, let alone key material).
4. If a fitted notice model joint-matches ≥1% despite §2, the
   reading is narrow: asymmetric noticing + that bump flavour
   is *sufficient* for the three legs — still fitted on ±1, so
   evidence only for share/lag compatibility, and the salience
   story then owes an author answer (did you edit the digits by
   hand, and what did you fix?) before any further seat.
5. Tweaked-count is plausibility, not fit: any surviving shape
   requiring ≳150 tweaked positions is a script, not a hand,
   and collapses back into the closed generator question.

## Candidates checked

0. No candidate constructed, checked, or printed; no local run.

## Hits

0. Puzzle remains NOT SOLVED.

## Next step

Coordinator: run `tools/ci/check_247_retro.py` in the batch-25 CI
job and read it only through §4. Expected: all 20 rejected or
borderline, bump family closest on share, notice models bracketing
share34 — record retrofit hand-tweak as composite-only/provenance
in the batch-25 synthesis, and do not commission further tweak
seats without author evidence about how the filler was made.
