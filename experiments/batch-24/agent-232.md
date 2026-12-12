# Agent 232 — JS `Math.random` / V8 xorshift128+ fingerprint vs real

Status: NOT SOLVED. Candidates checked locally: **0** (CI only, per
law; script not run locally). Hits: **0 pending CI** — no hit or
simulation result is claimed before the CI verdict. Script:
`tools/ci/check_232_gen.py`, statistics only, counts/flags only.
Sources: batch-15 README + agent-147 (plain PRNG extraction dead by
counting) + agent-150 (fingerprint F1–F8, §6 reading rules);
agent-194 (generator provenance-only, reopen only for a *new named
mechanism* or author/tool evidence). No earlier seat covers JS:
searched `experiments/` + `tools/ci/` for `Math.random`,
xorshift128, JS sort-shuffle — no hits. That novelty is the whole
justification for this seat; it is one seat, not a reopened
generator line.

**Headline (analytic, pre-CI): plain `Math.random` digit extraction
is dead for exactly agent-147's reason — V8's xorshift128+ core
changes nothing at fingerprint level. The one genuinely new JS
mechanism is `arr.sort(() => Math.random() - 0.5)` on an ordered
digit bag: it breaks label-permutation symmetry without the author
intending any asymmetry, so it is the only pipeline here that could
in principle produce a +1/−1 split. It is predicted to split the
wrong way (ascending-preservation ⇒ +1 elevated, not suppressed)
and its exact bag counts (52–53 per digit vs real 43–61) kill it as
sole mechanism regardless. JS constrained picks are agent-194's
composite in JS clothing. And `Math.random` is unseedable: even a
fingerprint match would identify no seed, authorise no seed search,
and add no key bits.**

## 1. What V8 `Math.random` is, and what it cannot do

V8 (Chrome/Node) implements `Math.random` with xorshift128+ over a
128-bit state, returning a double in [0, 1) built from 52 bits of
the state sum (low-52-bit construction in the publicly documented
form; the script implements that form, a top-53-bit variant, and
canonical Vigna xorshift128+ shifts 23/18/5 as contrasts). Exact
state naming, output timing, and any double-cache refill order vary
by V8 version — stated plainly as a caveat, and irrelevant here:
every variant emits uniforms that are iid for fingerprint purposes,
and permuting iid uniforms (cache order) changes no pipeline
distribution in this seat. The known weakness of xorshift128+ low
bits (linear structure, state recovery from full doubles) also
changes nothing: `floor(r*10)` coarse-grains each double to
~3.32 bits, and no linear relation among state bits manufactures a
lag-1–3 equality ban, a +1 suppression, or a P-arc.

Two consequences are decisive before any simulation:

- **Counting (agent-147, unchanged).** Real fingerprint: lag-1/2/3
  equality 0/0/0 (~52 expected each iid), mod-10 +1 = 6 vs −1 = 28
  (signed +1 = 5 vs −1 = 26), ±3/±4 share 62.6%, counts 43–61
  (range 18), P-distinct 5 (agent-150 F1–F6). Under iid uniform
  digits the lag ban alone costs ~0.7^522 ≈ 10^-81 per stream. No
  extraction that is a fixed function of successive `Math.random`
  doubles escapes this; the PRNG brand is not a loophole.
- **No seed exists to search.** `Math.random` cannot be seeded from
  JS; V8 seeds its 128-bit state from OS entropy. There is no seed
  space, no date-seed lane, no reproduction path — for the author
  either. Agent-150 §5's seed-as-key hypothesis cannot even be
  stated for this mechanism. (A *seeded* JS PRNG library —
  mulberry32, sfc32, seedrandom — is a different named mechanism,
  not covered here, and needs author/tool evidence before a seat.)

## 2. Pipelines and pre-registered expectations

CI script: 18 pipelines × 1,000 replicates of 525 digits =
**18,000 offers ≤ cap 20,000, truncated = 0** (asserted in-script).
Metrics: count range / count0 / count9, mod-10 and signed ±1,
±3/±4 share, mean |step|, lag equality 1/2/3/9/10/19/28/29, gap
max, length-10 window spread max, block position-9-minus-0 mean
digit, P-distinct, mean phase distinct. Flag = real value outside
central 99% of simulated (percentile ≤0.005 or ≥0.995, agent-150
§6.2); core metrics predeclared in-script. By-construction matches
(banned lags, bag counts) earn no credit (§6.1) — they print so the
transfer failures are visible next to them.

### A. Plain JS extraction (6) — all predicted dead

| Pipeline | Prediction |
|---|---|
| `v8_floor10`, `v8_top53_floor10`, `canonical128plus_floor10` | iid: lag-eq ≈52 each, +1 ≈ −1 ≈52, share34 ≈0.40, P-distinct ≈8.8, `frac_lag123_zero` = 0. The three cores must be indistinguishable; any separation between them is Monte Carlo noise, not a V8 signature. |
| `v8_round9` (`Math.round(r*9)`) | Endpoint bias: count0 ≈ count9 ≈ 525/18 ≈ 29, others ≈58 (real 52 and 43). Lag-eq ≈55. Dead on marginals *and* lags/steps. |
| `v8_tostring_digits` (`r.toString().slice(2)` concatenated; Python-repr approximation, exponent thresholds differ from JS) | Decimal digits of a uniform are iid uniform in the ideal model; shortest-repr last-digit/length biases are marginal-only. Lag-eq ≈52, dead. |
| `v8_floor1000_pad3` | iid (agent-147 decimal-block class in JS form), dead. |

`(r*10)|0`, `"0123456789"[floor(r*10)]`, `Math.ceil(r*10)-1` are
the same distribution as `v8_floor10` and are not re-run.

### B. JS shuffle idioms (6) — one new mechanism, predicted wrong-way

Fisher–Yates bag-10 and random-key sort bag-10 are uniform
permutations (agent-144/147 shuffle-bag class, controls): counts
52–53, lag-1 eq ≈5 (block boundaries only), +1 ≈58, share34
≈44%, reflection-symmetric.

`sort(() => Math.random() - 0.5)` is different. The comparator is
inconsistent (re-rolled every comparison), so the result is a
biased permutation whose bias depends on the engine's sort
algorithm *and on the initial array order* `[0..9]`. Digit labels
are therefore not exchangeable: this is the only pipeline in the
seat that breaks label/reflection symmetry without an author-coded
asymmetric rule, i.e. the only one that could produce +1 ≠ −1 in
expectation. Three sort classes bracket engine/version:
insertion sort, binary insertion sort (TimSort minrun class at
length 10), and Python TimSort with random comparator (labelled
approximation of the V8 TimSort class — run detection/galloping/
minrun details differ; not exact V8). Plus insertion-sort bag-20
(`[0..9,0..9]`).

Pre-registered reading, fixed now:

- **Predicted:** bias preserves initial ascending order (an element
  bubbles left only while the comparator keeps saying so), so
  mean digit rises with position in block
  (`block_pos9_minus_pos0` > 0), adjacent +1 steps are *elevated*
  relative to −1, and share34 stays near the bag value ~44%. Real
  is +1 = 6 ≪ −1 = 28 with share34 = 62.6% — the opposite
  direction. If CI shows that, sort-comparator shuffle is dead as
  sole mechanism on direction alone.
- **Regardless of steps:** every bag pipeline forces counts to
  52–53 (bag-10/20), count_range ≈1 vs real 18 — a core flag by
  construction of the real stream, not of the sim. A bag can only
  ever be one ingredient of a composite (agent-150 §4.4).
- **What would make it a live lead:** a sort class with
  mean +1 ≪ mean −1 *and* share34 approaching 0.626 *and*
  `frac_f2f3_joint` materially above 0. That would contradict the
  ascending-preservation argument and would justify exactly one
  follow-up: exact-V8 sort replication (Node in CI) — still
  provenance, still no seed, still no key bits (agent-194 §1).
  Anything weaker closes it.
- Caveat: block alignment is assumed to start at stream position 0.
  An unknown offset would dilute `block_pos9_minus_pos0` in the
  real stream; it would not rescue counts, lags, or step direction.

### C. JS constrained picks (6) — composite in JS clothing

`reroll_prev3` (while-loop rejection), allowed-list filter
`abs(d-prev) >= 2` with/without previous-3 ban and `>= 3`
(agent-188's distance rule as JS `filter` + pick),
`reroll_ban_prev_plus1_prev23` (author bans `prev+1`, forgets
`prev-1`), distance-weighted roulette with previous-3 ban.
Predictions, all analytic:

- Lag-1–3 zero wherever banned — by construction, no credit.
- `reroll_prev3`: allowed steps near-uniform ⇒ +1 ≈ −1 ≈ 58,
  share34 ≈44%. Dead on F3 (agent-142 symmetry).
- Distance ≥2: signed ±1 = 0 exactly (real 5/26); mod-10 −1 can
  only come from the 0→9 wrap, expected ≈9, not 28. Reflection
  symmetry forces E[+1] = E[−1] in both signed and mod-10 counts.
  Share34 rises but the −1 count and signed counts kill it as sole
  mechanism. Distance ≥3 additionally zeroes signed ±2 (real
  mod-10 steps 2/8 are 46/50). Without the previous-3 ban,
  lag-2/3 equality returns in bulk.
- Ban-`prev+1`: +1 suppressed to the wrap only, −1 stays
  near-uniform among allowed (~58, real 28), share34 ~44–50%.
  Direction right, shape wrong (agent-147's asymmetric-ban verdict,
  JS form).
- Distance-weighted: reflection-symmetric ⇒ E[+1] = E[−1] with both
  small; real 6 vs 28 rejects it in expectation (agent-150 §4.3
  binomial). Share34 elevated, P-distinct ≈8.8 (phase-blind, as
  are all pipelines here — none predicts the P-arc).

None of these identifies JS: the same rules in Python, a
spreadsheet, or by hand produce identical distributions. The
entropy source is invisible behind the filter (agent-194 §1).

## 3. Verdict and reading rules for CI

Analytic verdict, not awaiting CI: **JS `Math.random` as sole
generator is dead** — plain extraction by counting (10^-81 lag
ban), `round9`/`toString` on marginals-plus-lags, shuffle bags on
exact counts, sort-comparator bag predicted wrong-direction on
+1/−1, constrained picks either reflection-symmetric (cannot split
+1/−1) or wrong-shaped (ban-`prev+1`). CI's job is narrower:
confirm the three xorshift128+ cores are fingerprint-identical,
measure the sort-comparator bias direction/magnitude (the one
quantity analysis bounds but does not pin), and put counts on the
constrained-pick failures. Read the log only through §2's
pre-registered predictions and agent-150 §6: identification would
require 0 core flags on transfer metrics with separation from
rivals — no pipeline here is predicted to come close, and a lone
non-core flag rejects/promotes nothing.

Key-recovery consequence: **none, in every outcome.** Unseedable
128-bit state ⇒ no seed search, no exact reproduction, no
seed-as-key lane; digits already known ⇒ generator ID adds no key
bits (agent-150 §5, agent-194 §1). Even the live-lead outcome in
§2B buys provenance ("author plausibly used a JS sort-shuffle")
and one exact-V8 replication seat — nothing toward the grey-map
extraction function, which remains the blocking unknown.

## Candidates checked

0. No candidate was constructed, checked, or printed in this seat;
no simulation was run locally. Planned CI offers: 18,000 streams,
cap 20,000, truncated 0 by construction.

## Hits

0 pending CI. Puzzle remains NOT SOLVED.

## Next step

Coordinator: wire `tools/ci/check_232_gen.py` into batch-24 CI and
read it against §2 (plain cores iid-identical and dead;
sort-comparator +1 vs −1 direction is the single informative
number; constrained picks fail on −1/share34/P as predicted).
Unless §2B's live-lead condition fires in full, close JS
`Math.random` with the rest of the generator line per agent-194:
provenance-only, no seed lane, no follow-up seat without
author/tool evidence naming JS (or a seeded JS library).
