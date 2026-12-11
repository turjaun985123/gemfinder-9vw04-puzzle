# Agent 150 — Digit-generator synthesis: exact residual fingerprint gap

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
Synthesis only: no script, no simulation, no candidate constructed or
printed, no local run. Sources: `README.md`, `PUZZLE.md`, `HINTS.md`,
`agents/ROSTER2.md` (batch 15 = seats 141–150), `data/grid.txt`,
agent-005 (pair census), agent-045 (fingerprint + deterministic-fit
kills), agent-076 (generator simulation design + CI outcome via
batch-08 README), agents 091/097/099/100 (ranking, ledger, gap,
decision pack), batch-14 README + agent-140 (synthesis style).

**Batch-15 status at write time, stated plainly:** seats 141–149 run
in parallel with this seat. When checked before finalizing,
`experiments/batch-15/` contained agent-141 (metric suite v2),
agent-142 (rejection sampler), agent-146 (human), agent-148
(low-discrepancy), and agent-149 (payload); seats 143–145 and 147
had not landed. None of the landed seats claims a generator
identification or an exact stream reproduction — all are analytic
results plus CI-pending simulations (checked 0, hits 0 each) — and
their analytic verdicts agree with §4 below (142: rejection step
marginal is exactly uniform over nonzero steps, so +1 suppression
is impossible in expectation; 146: human generation fails at
absolute/algorithmic levels; 148/149: deterministic and payload
classes do not reproduce the fingerprint). Batch-15 CI is
**pending**; no batch-15 CI result is claimed here.
§6 pre-registers how its results must be read. Programme state:
140/200 seats done, hits 0; batch-14 mask-middle enumerations all
missed (real 9,304 checked, CI green run 48829504424, per
coordinator context); batches 11–13 grey-map/scan enumerations
likewise null (real 334 + 270 + 6,035, controls 1,208 + 990 +
23,464, hits 0).

**Headline verdict:** prior work has **not** identified the digit
generator, so the seed-search branch of this seat does not trigger.
What exists is an exact residual gap: a conjunction of fingerprint
features that no single candidate class explains, where each class
fails on a *different* feature — and even a future identification
would, on current evidence, be provenance rather than a key-recovery
step (§5).

## 1. Hypothesis

The 525-digit stream (row-major, letters stripped; 525 pairs, letter
cycle `TUVWYZROBMJKHLXQNPACDEFGIS`, grey O digits
`10219675314392290314`) was produced by one identifiable generator
class, and identifying it would advance key recovery. Both halves
are tested below against the recorded fingerprint. The first half
is currently **unproven for every class**; the second half is
**false unless an extra link** (seed = key material, generator =
payload decoder, or stream continuation) is independently evidenced.

## 2. Method

Consolidate the fingerprint from agents 005/045/076 into numbered
features (§3); score each of the eight roster classes — rejection
sampler, Markov step-kernel, shuffle-bag, letter-conditioned,
human, PRNG+postprocess, low-discrepancy, payload — on which
features it can/cannot explain, separating by-construction matches
(fitted/banned-in, worth nothing per agent-076's rule) from transfer
predictions (§4); name the observation that would discriminate the
survivors (§4.9); trace the seed→digits→grey-map chain for key
recovery value (§5); pre-register batch-15 CI reading rules (§6).
No new enumeration; arithmetic below is derived from recorded
counts only.

## 3. Evidence: the fingerprint, as features

- **F1 Marginals near-uniform but tilted.** Counts 43–61 per digit
  (0:52, 1:51, 2:61, 3:58, 4:54, 5:53, 6:55, 7:53, 8:45, 9:43;
  chi2 4.96, df 9), yet per-digit mean repeat gaps run 8.65 (digit
  2) to 12.21 (digit 9) — a value tilt, not just noise-shaped
  uniformity (045).
- **F2 Hard short-lag exclusion.** Zero equal digits at lags 1, 2, 3
  (0/524, 0/523, 0/522; ~52 expected each iid); every length-4
  window all-distinct, length-5 windows 515/521 all-distinct.
- **F3 Step asymmetry.** Mod-10 steps 0:0, 1:6, 2:46, 3:92, 4:75,
  5:66, 6:76, 7:85, 8:50, 9:28. Pairs (2,8), (3,7), (4,6) are
  near-symmetric; step 0 is absent and +1 is nearly absent (6 vs
  −1:28 mod-10; signed +1:5 vs −1:26). Mod-10 ±3/±4 share 62.6%,
  mean |step| 3.887.
- **F4 Anti-persistence.** Step autocorrelation lag-1 −0.485;
  Var(d[n+k]−d[n]) does not grow with k (mean-reverting inside
  0–9, not a diffusive walk).
- **F5 Repeat clock / local balance.** Repeat gaps min 4, mode
  9–10, max 22 (far tighter than geometric); lag-equality peaks at
  9:89, 10:92, 19:99, 28:104, 29:105 (iid ≈52); every length-10
  window has digit-count spread ≤2; 17/21 rows contain each digit
  exactly 2–3 times.
- **F6 Phase effects.** Letter P (phase 17 mod 26) pairs only with
  {0,1,6,7,8} — 20/20 inside the 6-arc {6,7,8,9,0,1}, P8 ×7,
  p≈0.00023 per-phase iid, ≈0.0047 any-of-26-phases (005, 045).
  W2 ×7 with W missing {1,7}; only M, Q show all 10 digits (005).
  Mod-10 phase 2 is zero-heavy (0 ×17 of 53, chi2 34.4). Lag-26
  (same letter, next cycle) mod-10 diff modes at +1 (80/499,
  equality 10/499); vertical lag-25 diffs are closer than
  horizontal (mean |diff| 3.19 vs 3.89, equality 16/500).
- **F7 No deterministic fit.** Constant/alternating/periodic step,
  LCG/quadratic/order-2–3 recurrences mod 10, rotation
  `floor(10·frac(αn+β))` (400k grid), sine, plane mod 10: best
  exact-match 15–18%, at post-search overfit level (045). Order-1
  Markov majority predictor 25.6% in-sample — real structure, far
  from deterministic.
- **F8 Grey subsequence is ordinary.** Grey digits miss 8, counts
  1:4, 2:3, 3:3, 9:3, 0:2, 4:2, 5:1, 6:1, 7:1, and contain an
  adjacent equal pair (…2,2… at positions 14–15) — the F2 ban is a
  property of the full stream's spacing, not of the grey picks
  themselves. No P-arc-like restriction at O (9 distinct digits).
  The phase anomaly sits at P, which is **not** in the
  special-colour set {G,M,N,O}.

Agent-076's CI simulation (batch-08) is the one direct test so far:
11 generators × 1,000 replicates, and **every** simulated generator
left ~24–31 fingerprint metrics in the extreme tail. No tested
label-symmetric or constrained sampler reproduces F2+F3+F6 jointly
(091 row 5, 097 §A/§E).

## 4. Class-by-class: can / cannot explain, ranked

Ranking is by explanatory coverage of F1–F8 as a *sole* mechanism,
discounting by-construction matches. "Cannot" means cannot without
adding a second mechanism (at which point it is a composite, §4.9).

### 4.1 Composite PRNG + postprocess (rejection + step asymmetry + balancing) — best coverage, underdetermined

- **Can:** everything, by assembling one ingredient per feature:
  lag-1–3 ban → F2; step-asymmetric weights → F3; count/gap
  balancing → F5; per-digit weights → F1 tilt; phase term → F6.
- **Cannot:** be *identified* from the fingerprint. ~35 summary
  statistics cannot pin down a pipeline with this many free
  ingredients; many distinct composites produce indistinguishable
  fingerprint distributions, and the underlying PRNG (LCG /
  xorshift / Mersenne / language `random`) is invisible behind a
  strong filter — output distribution is set by the postprocess,
  not the entropy source. Each ingredient beyond the lag ban is
  currently post hoc: no author-plausible code story yet says why
  a puzzle author would weight +1 steps down ~5× or balance
  length-10 windows. This class "wins" only by being unfalsifiable
  at fingerprint level; it earns a seed search only if a *specific*
  pipeline is named in advance (§6).

### 4.2 Markov step-kernel (+ lag ban) — explains F3/F4, fails clock and phase

- **Can:** F3 if weights are fitted (circular — 8 free step
  weights describing 524 steps; step metrics then count for
  nothing, transfer metrics are the test, per 076); F4 partially
  (bounded digits + large steps mean-revert, giving negative step
  ACF); F2 only with an added lag-1–3 ban (composite).
- **Cannot:** F5 (a step-only order-1 chain has no gap clock: no
  mechanism forces recurrence at ~9.5, window-10 spread ≤2, or
  lag-19/28/29 equality peaks); F1 tilt (a translation-invariant
  kernel has uniform stationary distribution — digit 2 vs 9 mean
  gaps 8.65 vs 12.21 unexplained); F6 (phase-blind). A full 10×10
  value-dependent transition matrix could absorb F1 but is 90 free
  parameters against 524 observations — overfit, not
  identification, and still phase-blind.

### 4.3 Rejection sampler (uniform among digits not in previous k) — explains F2, refuted on F3 by symmetry

- **Can:** F2 by construction (k=3); F1 count range (counts drift
  like the real 43–61, unlike shuffle-bag); part of F4.
- **Cannot:** F3, by proof, not by tuning: the rule is invariant
  under digit reflection d→−d (mod 10), so +1 and −1 step counts
  are exchangeable, E[+1]=E[−1] exactly. Real is 6 vs 28;
  conditioning on the total 34, symmetry gives +1~Binomial(34,½),
  P(+1≤6)≈2×10⁻⁴ (076). Also cannot: ±3/±4 share 62.6% (allowed
  steps are near-uniform; 076 predicts +1≈50, not 6); F5 clock
  (gap distribution too wide, no forcing recurrence); F6
  (phase-blind); F1 tilt (label-symmetric). Dead as sole
  mechanism; survives only as one ingredient of §4.1. Adding a
  "+1 ban" to rescue it converts it into §4.2 with extra steps
  and owes an author-plausibility story for the ban.

### 4.4 Shuffle-bag / permutation blocks (10/20/25/26/50) — explains balance flavour, fails counts, steps, zeros

- **Can:** F5 qualitatively (tight gap clock, small window
  spread); F1 uniformity.
- **Cannot:** F1 range at block 10 (counts forced to 52–53 vs real
  43–61; larger blocks relax counts but weaken the clock that was
  the point); F2 (boundary repeats give lag-1 equality ≈5 and
  small-but-nonzero lag-2/3 vs real 0); F3 (reflection-symmetric,
  same binomial refutation as §4.3; within-bag steps are uniform
  over mod steps 1–9, so +1≈58 and ±3/±4 share ≈4/9=44% vs real
  62.6%); F6 (block alignment to 25/26 makes position-within-block
  a letter/row phase, but the digit drawn at a phase is still
  exchangeable across phases — no P-arc). A per-row bag (two
  0–9 permutations + 5) would force *every* row to 2–3 per digit;
  real is 17/21 rows. Dead as sole mechanism (076 flags it on
  counts, +1, and lag zeros simultaneously).

### 4.5 Letter-conditioned generation — only class that natively explains F6, explains nothing else

- **Can:** F6 P-arc/W2, if digit distribution depends on the
  paired letter (or equivalently on phase mod 26 — the two are
  indistinguishable here since letter = f(phase)).
- **Cannot:** F2/F3/F5 alone: letters cycle deterministically, so
  letter-conditioned independent draws still produce lag-1–3
  repeats, near-uniform steps, and geometric gaps. Needs a
  sequential constraint bolted on (composite). Two further
  problems: (a) census shape — a general letter→arc rule predicts
  many restricted letters, but only P is extreme (M, Q show all 10
  digits; most letters 8–9 distinct, 005), so the rule would have
  to be P-specific, and P has no special colour or known author
  motive (F8); (b) resonance confound — a ~9.5-step repeat clock
  beating against the 26-cycle can manufacture apparent
  phase-digit restriction over only 20 samples per phase, so F6
  may be an emergent artifact of §4.1/§4.2 dynamics rather than
  letter conditioning. Seat 145's census only discriminates if
  its null is the best sequential composite, not iid (the iid
  any-phase p≈0.0047 overstates the anomaly if the clock widens
  the any-phase distribution). Mod-10 phase-2 zero-heaviness
  (F6) is a *position* effect, not a letter effect, and
  letter-conditioning does not predict it.

### 4.6 Human manual generation — directionally right on repeats, quantitatively impossible unaided

- **Can:** qualitative F2/F3 flavour — humans underuse repeats and
  ascending runs, which points the same way as +1 suppression.
- **Cannot:** the quantitative conjunction over 525 digits: zero
  lag-1–3 repeats in 1,569 trials, gap max 22, every length-10
  window spread ≤2, 17/21 rows balanced 2–3 per digit. That is
  spreadsheet/script consistency, not unaided typing; a human
  checking and fixing violations *is* a postprocess (§4.1 with a
  human filter), and then the fingerprint identifies the filter,
  not the human. No human story predicts F6's P-arc or the F1
  tilt pattern. Ranked low; seat 146 can only revive it by
  matching a *quantitative* human-RNG signature (e.g. value-
  specific transition matrix from keyboard geometry) better than
  §4.2's step kernel out-of-sample — fingerprint resemblance is
  not enough.

### 4.7 Low-discrepancy / rotation / van der Corput — dead as pure mechanism

- **Can:** F5-style balance and tight gaps in flavour.
- **Cannot:** F7 already kills the pure forms empirically:
  rotation fit best 90/525 exact, sine 84/525, plane 79/525 —
  overfit-level (045). Structurally, a deterministic
  low-discrepancy sequence has a tiny step set and near-exact
  periodicity; the real stream has all mod-10 steps except 0
  substantially present, count range 43–61, and broad gap
  distribution (4–22). Jittered/randomized low-discrepancy is
  §4.1 again. Seat 148's remaining value is closing named
  constructions (van der Corput base-b digit reversal, golden-
  ratio Kronecker with stated α/β grids) with exact bounds, not
  reviving the class.

### 4.8 Encrypted/encoded payload — unfalsifiable as stated, evidence against

- **Can:** in principle anything, which is the problem: with a
  free choice of code, any stream "encodes" any payload.
- **Cannot / against:** raw ciphertext or hash output mapped to
  digits looks iid uniform — it would violate F2/F3/F5 decisively,
  so a payload story needs a *constrained* code (no-repeat
  channel code, digit-difference encoding, etc.), at which point
  the fingerprint describes the code, and the payload is
  unrecoverable without the codebook — no candidate codebook has
  been proposed. Capacity is not the obstacle (lag-3 ban alone
  allows log2(7)≈2.81 bits/digit, ≈1,474 bits over 525 digits,
  vs 256 needed; nominal 525·log2(10)≈1,744 bits), so entropy
  tests (seat 149) can bound but never confirm. Prior evidence
  also points away: the author's grey-map hint assigns meaning to
  the 20 grey digits as a selection map, not to the whole stream
  as payload; position/A1Z26 stream decodings (11,848 checked,
  batch-08) and grid-digits-as-BSGS-endpoints are already dead
  (097 §C/§E). Ranked last as a *generator* explanation: it is a
  relabelling of ignorance until a specific encoding is stated
  and beats controls.

### 4.9 The exact residual gap, and what would discriminate

The residual gap is the conjunction, not any single feature:
**(a)** reflection asymmetry (+1 suppression) requiring a
step- or value-asymmetric ingredient; **(b)** hard lag-1–3 zeros
requiring a ban or bag; **(c)** gap clock + window/row balance
requiring memory beyond order-1; **(d)** per-digit tilt requiring
value weights; **(e)** phase effects (P-arc, mod-10 phase 2,
lag-26 +1 tilt) requiring position/letter awareness *or* a
clock×cycle resonance explanation; **(f)** intermediate count
range excluding both bag-tight and (for steps/gaps) iid-wide.
Every single-mechanism class supplies at most two of (a)–(e);
a composite supplying all five fits by construction and is
underdetermined by ~35 summary statistics. That — not a missing
simulation — is the gap batch 15 must narrow.

Discriminating observations, in order of decisiveness:

1. **Exact stream reproduction.** A named pipeline + seed that
   regenerates all 525 digits in CI is identification regardless
   of fingerprint scores. Nothing short of this identifies a
   PRNG behind a postprocess.
2. **Out-of-sample predictive likelihood.** Fit each class on
   digits 1–262, score log-loss on 263–525, and vice versa.
   Identification requires winning *both* halves by a margin
   exceeding the parameter-count penalty. In-sample fingerprint
   fit (especially fitted-kernel step tables) is explicitly not
   evidence.
3. **Sufficient-statistic probes.** Each survivor predicts a
   different conditioning variable for the next digit: balancing
   → hazard rises with gap age / absence from last-10 window
   beyond the lag-3 ban; step-kernel → depends only on previous
   digit via step weights; bag → depends on offset mod block size
   and remaining multiset (boundary-repeat rate periodic in n);
   letter-conditioned → phase term survives after controlling for
   previous digits and gap age; human → row-boundary effects and
   early-vs-late drift across the 21 rows; low-discrepancy →
   spectral peaks / exact recurrence residuals. A probe where
   one class's statistic adds predictive power and the others'
   do not is the cheapest real discriminator available without
   new data.
4. **Block/phase alignment scan with multiplicity control.**
   F6's mod-10 phase-2 and lag-26 effects are exactly what
   alignment artifacts look like — and exactly what scanning many
   moduli × phases manufactures. Any alignment claim must state
   the modulus set in advance and survive correction across it.
5. **Author/tool evidence.** "How was the grid made?" (batch-19
   seat 188's reconstruction; agent-100's ask-the-author pack)
   would collapse this space faster than any statistic: one
   named tool (spreadsheet RAND + manual fix-up, a Python script,
   an online random-digit generator with no-repeat option) is
   worth more than another fingerprint metric. There is no
   second sample and none can be manufactured.

## 5. Would generator identification help solve? The seed→digits→grey-map chain

Mostly **no — it is a dead end for key recovery unless an extra
link is evidenced.** The chain has three links and identification
only touches the first:

- **Seed → digits:** we already *have* the digits, exactly
  (525 pairs, zero uncertain characters, 099). Regenerating them
  from a seed adds zero bits about anything downstream. Formally:
  if the seed was chosen independently of the key, then
  I(key; generator ID | digits) = 0 — knowing which distribution
  produced a known string does not constrain the key.
- **Digits → grey map:** this is the programme's actual blocking
  unknown (099: pool, per-digit selection semantics, output
  encoding as one unspecified function), and generator ID says
  nothing about it. Batches 11–14 (grey-map cross-product, scan
  semantics, mask-middle; real 9,304 in batch 14 alone, all null)
  failed on semantics, not on digit provenance. Knowing the
  digits came from, say, a seeded script with a no-repeat rule
  does not choose among pool/semantics/encoding, and grey has
  never beaten M/G/N/shuffled controls in any pipeline.
- **Grey map → key:** unchanged; still needs the ≥~176 bits of
  constraint BSGS requires or a hash-preimage construction
  (097 §C), neither supplied by provenance.

Identification helps **only** under one of four extra hypotheses,
each needing its own evidence and pre-registration:

1. **Seed = key material.** The seed (or passphrase behind it) is
   reused as brainwallet passphrase / scalar / WIF fragment. Then
   the seed is a candidate source — but that is a seed-as-key
   hypothesis, testable only once a specific seed space is named
   (date seeds and small scalars [1, 200000] are already
   CI-exhausted, batch-08 seat 079; status-ID seed is
   proof-dead, 097 §B). Cap any such lane at 20,000 oracle checks
   like every other seat; do not let a fingerprint fit authorize
   an unbounded seed grind.
2. **Generator = payload decoder.** §4.8 with a named encoding.
   No candidate encoding exists; fingerprint fit alone does not
   create one.
3. **Stream continuation.** The generator extends past the 525
   visible pairs and the map needs more digits. Against: the
   21×50 grid is deliberate, crop/continuation readings are dead
   (097 §A), and 20 grey picks already match the mask-middle
   length exactly.
4. **Parameters encode the answer.** Step weights / block size /
   seed digits themselves spell token or middle. Pure invention
   until a parameter set is independently pinned.

Expected value accordingly: batch 15 is worth its ten seats as
*negative* knowledge (closing classes with exact bounds, pricing
the P-arc under the right null, testing sufficient statistics),
and as insurance against hypothesis 1–2 surprises. It should not
be sold — to the owner or in batch-20 synthesis (seat 194) — as
progress toward the key unless a §5.1–5.4 link is actually
evidenced. If a specific pipeline + small seed space *is* named
by seats 141–149, the seed-search design is: regenerate-and-
compare against the full 525 digits as the verifier (false-
positive rate ~0 at that length), counts/hits only in CI, hard
cap declared before running (≤20,000 oracle checks for any
seed-as-key lane; digit-regeneration comparisons are not oracle
checks but must still be capped and counted), stop-and-report on
any exact reproduction, never print a hitting key/WIF (ROSTER2
law). Absent a named pipeline, there is nothing to search: the
pipeline space, not the seed space, is the unbounded part.

## 6. Pre-registered reading rules for batch-15 CI

Fixed now, before batch-15 CI exists, so the verdict cannot be
fitted to the outcome. "Core metrics" = plus1_mod (and signed),
lag-1/2/3 equality, ±3/±4 share, gap mode/max, length-10 window
max spread, digit-count range, P-arc any-phase coverage (the
multiple-comparisons-corrected version, per 076). All other
metrics in seat 141's suite are non-core.

1. **By-construction matches count for nothing.** Fitted-kernel
   step tables, rejection lag zeros, bag/balanced window spread,
   letter-conditioned P-arc: excluded from that class's score.
   Only transfer metrics judge a class (076's rule, retained).
2. **Flag definition.** A metric flags if the real value sits
   outside the central 99% of the simulated distribution
   (percentile ≤0.005 or ≥0.995), as in 076. With ~35 metrics, a
   *true* generator still flags ≥1 metric ~30% of the time
   (1−0.99³⁵, independence approximation; metrics are correlated,
   so treat as scale, not exact) — therefore a lone non-core flag
   rejects nothing.
3. **Rejection of a sole mechanism:** ≥2 core flags, or 1 core
   flag at extreme tail (percentile ≤0.001 or ≥0.999 — which
   requires ≥10,000 replicates or an analytic argument like the
   §4.3 symmetry binomial; 1,000 replicates cannot resolve it and
   must not be quoted as if it does).
4. **Identification** (the only outcome that triggers §5's
   seed-search design): one class with **0 core flags and ≤1 flag
   total** on transfer metrics, **every rival class ≥4 flags
   total and ≥2 core flags** (separation ≥3 flags from the
   runner-up), parameters not fitted on the metrics being scored,
   and the class named as a specific pipeline, not a family with
   free ingredients. Under a true-generator null, ≥4 flags in ~35
   metrics at 1% tails is ~5×10⁻⁴ (Poisson λ=0.35 scale), so this
   separation is not a chance artifact of metric count; anything
   weaker is.
5. **Composite / underdetermined verdict:** two or more classes
   within 3 flags of each other, or the best class needing ≥3
   ingredients from §4.9(a)–(e) to reach ≤1 flag. Reading: the
   residual gap stands as stated in §4.9; do not promote the
   least-bad class to "identified", do not authorize a seed
   search, and record which ingredient each class is missing.
6. **All classes rejected** (every class ≥2 core flags): the
   fingerprint's conjunction is unexplained by the roster space;
   batch-20 seat 194 records generator ID as an open provenance
   question with no key-recovery consequence (§5), and further
   generator seats require a *new* named mechanism or author/tool
   evidence (§4.9 item 5), not more metrics.
7. **Exact reproduction overrides all scoring:** any seat whose
   named pipeline + seed regenerates the full 525 digits in CI
   has identified the generator; §5's capped seed-as-key lane may
   then be pre-registered as a separate seat. Partial matches
   (prefix agreement, elevated exact-match %) are overfit until
   proven otherwise (045's 15–18% lesson).
8. **Hits discipline:** generator seats are expected to check 0
   oracle candidates. Any hit claim from batch 15 counts only if
   oracle-verified in CI (pubkey + address), counts/hits only,
   key never printed or committed. A fingerprint "win" is not a
   hit and must not be reported as progress toward SOLVED.

## Candidates checked

0. No candidate was constructed, checked, or printed in this seat;
no simulation was run locally.

## Hits

0. Puzzle remains NOT SOLVED (140/200 seats, cumulative hits 0;
batch-15 CI pending at write time).

## Next step

1. Coordinator: integrate seats 141–149 when they land, run
   batch-15 CI once, and read the results **only** through §6 —
   publish per-class core/non-core flag counts (transfer metrics
   only), replicate counts, and the resulting
   identified / composite / all-rejected verdict in the batch-15
   README.
2. If §6.4 identification fires: pre-register the §5 seed-search
   as a new capped seat (regenerate-and-compare verifier;
   ≤20,000 oracle checks for any seed-as-key lane) before running
   anything. If §6.5/§6.6 fires: close the generator line as
   provenance-only and carry the §4.9 residual gap verbatim into
   batch-20 seat 194; the next generator evidence worth having is
   author/tool reconstruction (seat 188) or an author answer
   (agent-100 pack), not another simulation batch.
3. Either way, key-recovery effort stays where agents 099/100
   left it: on the grey-map extraction function. Generator ID
   does not substitute for it.
