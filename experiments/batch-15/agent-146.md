# Agent 146 — Human-typing / manual-generation hypothesis

Seat 146/200, batch 15 (digit-generator fingerprint). Statistics and
literature comparison only; no candidates generated or checked.

## Hypothesis

The author produced the 525 grid digits by hand — typing what felt
random on a keyboard/numpad/phone keypad, or writing digits manually —
so the digit fingerprint is just known human random-number-generation
(RNG) bias plus keyboard geometry, with no algorithmic generator and
no encoded payload in the digit layer.

Sub-hypotheses, kept separate because they predict differently:

- **H1 raw human RNG**: unaided, unedited human production.
- **H2 edited human**: human production plus checking/fixing (e.g. in a
  spreadsheet: delete repeats, balance rows) before rendering.
- **H3 keyboard-geometry walk**: transitions biased by physical key
  distance on a numpad, phone keypad, or top number row (nearby keys
  easier / same finger), possibly with hand alternation on the top row.
- **H4 deliberate far-hop typing**: author consciously jumps to distant
  keys to "look random" (anti-adjacency), which is H3 with the sign
  flipped; post hoc, included as a control model in CI.

## Method

1. Fingerprint taken from prior seats (not recomputed locally):
   agents 004/045/076. 525 digits row-major; marginals near-uniform
   (counts 43–61, chi2 4.96, df 9, p≈0.84; digit 2 high at 61, 8/9 low
   at 45/43, 0 ordinary at 52, 5 ordinary at 53); zero equal digits at
   lags 1, 2 and 3 (0/524, 0/523, 0/522 vs ~52 expected each under
   iid), lag 4 only 6, lag 5 only 8, lag 10 excess 92; every row
   contains all 10 digits, per-row counts almost always 2–3;
   mod-10 steps `0:0, 1:6, 2:46, 3:92, 4:75, 5:66, 6:76, 7:85, 8:50,
   9:28`, i.e. ±3/±4 share 62.6%, mean |step| 3.887, step ACF(1)
   −0.485; signed +1 = 5 vs −1 = 26; P-phase digits only {0,1,6,7,8}
   (20/20 in the 6-arc {6,7,8,9,0,1}); most common trigram occurs 7
   times, 487/521 5-gram slots distinct, no 5-gram more than twice.
2. Compared each fingerprint element against the human-RNG literature
   (web search/fetch only; sources below) and against keyboard
   geometry worked out analytically.
3. Wrote `tools/ci/check_146_gen.py`: CI-only simulation of six
   pre-registered human/keyboard models (below), 1,000 replicates of
   length 525 each = 6,000 simulated sequences, cap 20,000,
   truncated=0, oracle checked=0, hits=0 by construction. It prints
   the real fingerprint, deterministic keyboard-neighbour step
   censuses, and per model/metric the sim mean and percentile of the
   real value (flag at ≤0.005 / ≥0.995, following seat 076). Simulated
   streams are never printed. **Not run locally** (CI-only law); all
   sim outcomes below are pre-registered predictions, not results.

## Evidence

### What human RNG actually does (literature)

- **Repetition avoidance**: the most robust finding — immediate
  repeats are strongly reduced, "exceedingly rare", across speed, set
  size, modality and load (Angelike & Musch 2025, reviewing the RNG
  task; Frontiers/ESPro model paper likewise: subjects "strongly avoid
  consecutive repetitions" where ~1/10 should repeat for a 10-item
  set). Reduced, however, is not abolished over hundreds of responses,
  and the literature effect is at lag 1; it does not produce an
  absolute ban at lags 1–3 plus near-abolition at lags 4–5.
- **Cycling / gambler's fallacy**: probability of choosing a digit
  rises the longer it has not appeared; people cycle through the set
  too fast and over-balance frequencies (Angelike & Musch 2025:
  adding a cycling parameter lifted next-choice prediction to 26.48%
  vs 11.1% chance for 1–9). This qualitatively matches the grid's
  balance, gap clock (mode gap 9–10) and lag-10 excess — the strongest
  point in favour of a human-like process, but equally predicted by
  shuffle-bag/balanced-window algorithms (seat 076).
- **Side-switching / alternation**: tendency to switch low↔high halves
  (e.g. 3→8), over-alternation generally (Yousif et al. model as
  summarised in Angelike & Musch 2025; Warren et al. on alternation
  bias). This predicts large |steps| and negative step autocorrelation,
  qualitatively matching mean |step| 3.887 (iid uniform expectation
  3.3) and ACF(1) −0.485.
- **Counting / adjacent-pair intrusion — the opposite sign**: humans
  also leak stereotyped sequences, above all counting in increments of
  one (Schulz et al. 2012; Sci Rep 2021 "cognitive fingerprint":
  "cycling of response alternatives, a tendency to count in increments
  of one, suppression of response repetitions"; Brugger et al. 1996:
  counting bias = arranging consecutive numbers in ascending series;
  Towse, cited in Angelike & Musch 2025: tendency to generate adjacent
  pairs, i.e. small numerical distance). Faster generation and higher
  load increase stereotypy/counting. A raw human stream should show
  **+1 at or above chance, not nearly abolished**.
- **Digit preferences / marginals**: typed human digits cluster toward
  the middle of the keyboard and under-use edge digits (Rollason/AI
  Factory 2016–17 informal trial: 20 people, 5,859 typed digits 0–9,
  distribution clustered around 5, 0 and 9 low; doubles 324 vs ~448
  expected — reduced ~28%, nowhere near zero; lag-2 repeats also
  reduced but present in the hundreds). Single-choice studies favour
  7 and avoid boundaries/middle, though that is a different task.
  Either way, human marginals over 525 from one person are expected
  visibly uneven with a centre/edge or favourite-digit shape.
- **Pattern reuse**: individuals reuse predominant n-gram patterns and
  variations, enough to identify the person and predict the next item
  well above chance (Schulz et al. 2012; Sci Rep 2021). Sustained
  production (525 digits is long; fatigue after ~200 was a design
  concern even in the informal typed trial) should increase, not
  erase, stereotypy.

### Fingerprint vs human RNG, element by element

| Element | Human prediction | Grid | Match? |
|---|---|---|---|
| Lag-1 equality | strongly reduced, nonzero | 0/524 | direction yes, magnitude **no** |
| Lag-2/3 equality | mildly reduced at most | 0/523, 0/522; lag4=6, lag5=8 | **no** — absolute 4-window all-distinct is an editing/algorithm signature |
| +1 step | counting intrusion: ≥ chance (~52 mod-10), adjacent pairs favoured | 6 mod / 5 signed, vs −1 28/26 | **opposite sign** — single most anti-human element |
| ±3/±4 dominance (62.6%) | side-switching gives large steps, but adjacent/counting pulls the other way; no literature mechanism concentrates specifically on ±3/±4 | ±3: 177, ±4: 151, ±2: 96, step5: 66, ±1: 34 | partial (large steps yes, exact kernel no) |
| Step symmetry | any stationary symmetric bias (repetition, side-switch, distance) gives +k ≈ −k for all k | +2/−2 46/50, +3/−3 92/85, +4/−4 75/76 symmetric; only ±1 wildly asymmetric (6/28) | **no** — asymmetry is surgically confined to +1, as if +1 specifically was banned/penalised, not a general human bias (seat 076 symmetry argument, p≈2×10⁻⁴ under exchangeability) |
| Marginals | centre-clustered / favourite digits, edges low | chi2 p≈0.84, 5 and 0 exactly ordinary, 2/3 high, 8/9 low | **no** centre cluster; too uniform, wrong shape |
| Row balance | no row concept in raw production; cycling balances globally, not per 25 with every row containing all 10 digits at 2–3 each | 21/21 rows all-digits, near-perfect 2–3 | **no** for H1; yes for H2/algorithm |
| Pattern reuse | repeated motifs, identifiable fingerprint | max trigram 7, 487/521 distinct 5-grams | **no** — too varied for one human over 525 |
| P-arc {0,1,6,7,8} | no mechanism: digit choice conditioned on the letter 17 steps into a 26-cycle, restricting to a 6-arc, is not a human RNG bias | 20/20 in arc, p≈0.00023 uncorrected (agent-045/091) | **no** — needs phase-aware mechanism or coincidence (seat 145's census) |
| Balance / gap clock / lag-10 excess | cycling predicts exactly this flavour | present | yes, but non-discriminating (algorithms predict it too) |

### Keyboard geometry: do ±3/±4 match key distances?

Layouts (rows top→bottom): numpad `789/456/123/0`, phone
`123/456/789/0`, top row `1234567890` linear.

- On both 3×3 pads, king-neighbour moves are exactly: horizontal ±1,
  vertical ±3, diagonals ±2 and ±4. So ±3/±4 **are** neighbour moves
  (vertical/diagonal) — superficially tempting. But a neighbour-biased
  walk (H3) must then also produce abundant ±1 (horizontal neighbours)
  and ±2 (other diagonal), and can **never** produce step 5 or
  |step| ≥ 6 signed (e.g. 1→9, 2→8 are not neighbours on either pad).
  Grid: ±1 total only 34/524 (6.5%), step 5 alone 66, and signed
  large steps are common (mean |step| 3.887). A soft distance kernel
  (nearby keys merely likelier) fixes the impossibility but keeps the
  ordering wrong: it predicts ±1/±2 > ±3/±4, the reverse of the grid.
  The CI script prints the exact ordered-neighbour step census per
  layout so this is checked, not asserted.
- Anti-adjacency (H4, deliberately hopping to non-neighbour keys)
  inverts the ordering and can concentrate mass on ±3/±4/5 — but it is
  symmetric, so it suppresses −1 exactly as much as +1, and it
  suppresses ±2 (diagonal neighbours) as much as ±1; grid has −1=28
  and ±2=96, neither suppressed. It also requires sustained conscious
  distance monitoring over 525 digits interleaved with a letter cycle
  and colouring — that is no longer "typing what feels random", it is
  executing a constraint, i.e. H2/algorithm territory. Included in CI
  as `numpad_far_edited` precisely to price how much of the fingerprint
  even this post-hoc model cannot reach (prediction: +1/−1 symmetry
  and P-arc still fail).
- Top row: ±3/±4 = keys 3–4 apart, ±1 = adjacent keys. Avoiding the
  neighbouring key (same-finger/double-tap avoidance) suppresses both
  ±1 signs; hand alternation (left hand 1–5, right hand 6–0) produces
  centre-crossing steps of typical size 1–5 in both directions,
  symmetric in aggregate. Neither gives +1-only suppression: the one
  centre-crossing +1 (5→6) is a hand switch and should be favoured,
  not banned. Top-row typing also predicts centre-digit clustering
  (Rollason trial), absent here.
- Letter-key proximity does not rescue the P-arc: on QWERTY, P sits
  below/right of 9–0; a digit typed near the P key would favour 9/0,
  but P pairs with {0,1,6,7,8} and never 9 — the opposite corner.
  No layout puts {0,1,6,7,8} in one neighbourhood while excluding
  {2,3,4,5,9} for one letter phase only.

### Pre-registered CI models and predictions

`tools/ci/check_146_gen.py`, 6 models × 1,000 reps × 525, cap 20,000
sequences (6,000 used), truncated=0, checked=0, hits=0:

| Model | Construction | Prediction vs real |
|---|---|---|
| `human_soft` | repetition ×0.12, counting +1 ×1.9, adjacency ×1.35, side-switch ×1.45, cycling recency weight, mild centre preference | lag1 reduced but ≫0; lag2/3 near chance; **+1 above chance** (extreme high flag vs real 6); ±3/±4 share below 62.6%; marginals centre-tilted |
| `human_edited` | human_soft + hard ban on previous 3 | lag1–3 zero by construction (counts for nothing); +1 **still** excess — editing repeats does not remove counting; ±3/±4 still short |
| `numpad_walk` / `phone_walk` | weight exp(−1.2·key distance), repetition ×0.2 | ±1/±2 dominate, ±3/±4 share far below real, step5 rare, mean \|step\| low; +1≈−1 |
| `toprow_walk` | 1-D distance kernel + hand-alternation ×1.6 | small steps dominate, centre marginals, +1≈−1, lag repeats present |
| `numpad_far_edited` | king-neighbours ×0.05 + lag-3 ban (post-hoc) | closest on ±3/±4 share and lag zeros, but +1≈−1 (real 6 vs 28 flags), ±2 too low, count range/marginals off |

Decision rule (seat 076's): a model is a plausible sole mechanism
only if the real value is central (percentile 0.005–0.995) on
essentially all non-by-construction metrics. Prediction: every model
flags on +1 (human models high, geometry models symmetric), and all
flag on at least one of lag profile, ±3/±4 share, marginals. If CI
contradicts a prediction — e.g. `human_edited` somehow suppresses +1
— that is the surprise worth a follow-up seat.

### Sources

- Angelike & Musch (2025), "An improved modeling approach to
  investigate biases in human random number generation", PLoS ONE
  20(5): e0324870. https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0324870
- Schulz et al. (2012), "Analysing Humanly Generated Random Number
  Sequences: A Pattern-Based Approach", PLoS ONE 7(7): e41531
  (counting, cycling, repetition suppression, pattern reuse).
- "A cognitive fingerprint in human random number generation",
  Scientific Reports (2021) (same bias list; individual patterns).
- Brugger et al. (1996), random number generation / counting bias,
  Neuropsychologia 34(2):97–103 (abstract via PsycNet).
- "An architecturally constrained model of random number generation",
  Frontiers in Psychology (2014) (repetition avoidance, stereotypy
  increases with rate). https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2014.00670/full
- Rollason, "Human Randomness", AI Factory newsletter (2016–17):
  informal typed-digit trial, 20 people / 5,859 digits, centre
  clustering, doubles reduced ~28% but present.
  http://www.aifactory.co.uk/newsletter/2016_02_human_random.htm
  (Informal, small, self-selected — used only for typed-digit
  marginals/repeat magnitudes, not as a clinical source.)

## Checked

- Oracle candidates checked by this seat: **0** (locally; CI sim
  pending coordinator wiring — statistics only, checked=0/hits=0 by
  construction, 6,000 simulated sequences ≤ cap 20,000, truncated=0).
- No local builds/tests/sims run. Reading, grep, web search/fetch and
  analytic geometry only.

## Hits

0. Puzzle remains NOT SOLVED (programme: 140/200 done before this
batch, hits 0).

## Verdict

**H1 (raw human typing/manual generation) is dead as a sole
mechanism, on sign, not just magnitude.** Human RNG biases point the
right way on repetition avoidance, cycling/balance and large
side-switching steps, but the grid overshoots every one of them to
absolute/algorithmic levels (lag 1–3 exactly zero, per-row 2–3
balance, near-perfect marginal uniformity, no pattern reuse over 525
digits) and reverses the most stereotyped human leak: counting/+1 is
nearly abolished (6 vs −1's 28) where humans intrude +1. The
asymmetry being confined to ±1 while ±2/±3/±4 are symmetric is the
signature of a rule that penalises +1 specifically, not of a hand or
a brain. **H3 (keyboard-geometry walk) is dead**: ±3/±4 are indeed
vertical/diagonal neighbour moves on numpad/phone pads, but any
nearby-key bias also demands abundant ±1/±2 and forbids/rare-fies
step 5 (grid: 66), and top-row/hand-alternation accounts predict
centre clustering and ±1 symmetry, both absent. **H4 (deliberate
far-hop)** can mimic the ±3/±4 concentration only by becoming a
consciously executed constraint and still cannot break +1/−1 symmetry
or produce the P-arc. **H2 (human + editing)** remains formally open
but is unfalsifiable as stated and explanatorily empty: once the
author is checking lag-3 repeats, balancing rows and suppressing +1
in a tool, the fingerprint describes the editing rules, not the
human, and yields no seed, no extraction and no candidate family.
The human-like flavour (balance, cycling, repeat avoidance) is real
but non-discriminating — balanced algorithmic generators (seats
142–144) predict it without predicting counting.

## Next step

1. Coordinator: wire `python3 tools/ci/check_146_gen.py` into CI and
   report the percentile table against the predictions above; the
   neighbour censuses settle the geometry claim exactly.
2. Do not spend further seats on raw-human or keyboard-walk models
   unless CI surprises on +1. If batch 15 needs a human-adjacent
   model, the only live form is H2-as-algorithm: state the editing
   rules explicitly (lag-3 ban + +1 penalty + balance) and hand it to
   seats 142/143 as a constrained-sampler specification — at which
   point it is a generator hypothesis, not a typing hypothesis, and
   still owes an explanation of the P-arc (seat 145) before any
   digit→scalar encoding is entertained.
