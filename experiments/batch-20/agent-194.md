# Agent 194 — Generator verdict v2: final statement (Round 2, seat 194/200)

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
Synthesis only: no script, no simulation, no local run, no candidate
constructed or printed. Arithmetic below is derived from published
counts only. Sources: batch-15 README + agent-150 (synthesis,
pre-registered reading rules §6), seats 141–149 as summarised there;
agent-181 (fresh eyes: lag-28/29 peak, two length-7 repeats at
distance 29); agent-188 (grid-generation reconstruction).

**Headline verdict: the digit-stream generator is NOT identified, is
not worth further pursuit as a key-recovery lead, and is
provenance-only. Seat 188 narrows the *shape* of the process
(script/formula + monospace renderer; a distance-based selection rule
is a plausible code shape for the +1 suppression) without naming a
pipeline, PRNG, or seed — so agent-150 §5 stands unchanged. Seat
181's lag-28/29 equality peak changes nothing (it was already in
agent-150's fingerprint F5 and is the third harmonic of the ~9.5
repeat clock); the two length-7 repeats at distance 29 are the one
genuinely unpriced statistic, but even if real they are a feature to
explain, not an identification and not a key lead. One pre-registered
CI test (§3) is specified to price them; nothing else on the
generator line should be commissioned without author/tool evidence.**

## 1. Is generator ID still worth pursuing? Would it help key recovery?

No, and no — agent-150 §5 is upheld in full, and batch-15 CI plus
seat 188 strengthen rather than weaken it.

- **Batch 15 closed the roster.** CI run 48830548471 GREEN: every
  generator class rejected as sole mechanism (real stream extreme on
  75/162 metrics vs iid, 78/162 vs shuffled controls; 0 oracle
  candidates by design). This is agent-150 §6.6 territory ("all
  classes rejected"): rejection sampler (label-permutation symmetry
  forces uniform nonzero steps — +1:6 vs −1:28 impossible in
  expectation, seat 142), memoryless step kernel (forces ~69 lag-2
  repeats vs 0, seat 143), shuffle-bag at every block size (144),
  letter-arc system (P alone distinct=5, phase/letter
  unidentifiable, 145), raw human/keyboard (146), plain PRNG
  extraction (P(lag ban) ~10^-81, 147), Kronecker/Beatty (148),
  ciphertext/fixed-width payload (149). The residual gap remains
  agent-150 §4.9's conjunction: reflection asymmetry + hard lag-1–3
  bans + gap clock + per-digit tilt + phase effects. A composite
  PRNG + asymmetric postprocess fits everything by construction and
  is underdetermined by ~35 summary statistics; that is a
  description of ignorance, not an identification, and §6.4's
  identification bar (0 core flags, separation ≥3 flags, specific
  named pipeline) was not met by anything.
- **Seat 188 adds process shape, not a pipeline.** Two programmatic
  stages (script/formula generating the pair stream; monospace
  renderer colouring by letter class, advance 22.25 px, residual SD
  0.50 px) are now well evidenced, and a distance-based selection
  rule (e.g. next digit chosen among digits at |distance| ≥ 2 from
  the previous, outside the recent window) is a plausible
  author-code shape that suppresses small steps and breaks +1/−1
  symmetry at the mod-10 edges in the observed direction. That
  answers batch 15's author-plausibility objection ("why weight +1
  down ~5×?") at the level of *code shape*. It does not name the
  rule, the PRNG behind it, or any seed; the space of
  distance-based rules consistent with the fingerprint is still
  large, and the entropy source remains invisible behind the filter.
  Seat 188 itself concludes seed search stays closed. Nothing in
  188 triggers agent-150 §6.7 (exact reproduction) or §5's
  seed-search design.
- **Key-recovery value is still zero absent an extra link.** The
  digits are already known exactly (525 pairs, zero uncertain
  characters); regenerating them from an identified generator adds
  no bits about the key: I(key; generator ID | digits) = 0 if the
  seed was chosen independently of the key (agent-150 §5). The
  blocking unknown is the grey-map extraction function (pool,
  selection semantics, output encoding), on which generator ID is
  silent — batches 11–14 failed on semantics, not provenance, and
  grey has never beaten M/G/N/shuffled controls. Identification
  would help only under one of agent-150 §5's four extra hypotheses
  (seed = key material; generator = payload decoder with a named
  encoding; stream continuation; parameters encode the answer),
  each needing its own evidence. None has acquired any since:
  188's constants-reading (letter permutation, palette, 25×21 size
  look like arbitrary code literals) argues *against* hypothesis 4,
  and its complete-grid reading argues against hypothesis 3.
- **Expected value of more generator seats is negative.** Another
  fingerprint batch would re-measure a conjunction already priced,
  against a composite class that is unfalsifiable at fingerprint
  level. The only evidence that collapses this space is
  author/tool evidence (agent-150 §4.9.5; agent-188 P5 questions:
  code vs spreadsheet vs AI, and if AI, code or raw text) or an
  exact stream reproduction from a named pipeline + seed. Neither
  is obtainable by simulation. Per agent-150 §6.6: further
  generator work requires a *new* named mechanism or author/tool
  evidence, not more metrics. That condition is not met.

## 2. Seat 181's lag-28/29 findings: change, or noise?

Split verdict: the equality peak is neither new nor surprising; the
length-7 repeats are unpriced but cannot carry the weight of a
period-29 generator claim. Neither changes §1.

### 2.1 Lag-28/29 equality peak (~21%) — already known, predicted by the clock

Seat 181 (writing fresh-eyes, before reading the census) recorded
equality far above the 10% iid baseline at lags 9 (17%), 10 (18%),
19 (20%), 28 (21%), 29 (21%), 48 (18%), and far below at 14, 25, 26
(3%, 3%, 2%). Agent-150 F5 already contained the same counts:
lag-equality peaks 9:89, 10:92, 19:99, 28:104, 29:105 (iid ≈52),
with repeat gaps min 4, mode 9–10, max 22. So this is independent
corroboration, not a new feature — and its shape is exactly what
the known gap clock predicts: peaks at ~1×, 2×, 3× the ~9.5 mean
repeat gap (9/10, 19, 28/29), troughs near half-multiples
(14, 25/26; agent-150 also has lag-26 equality 10/499). A balancing
/ gap-clock process *must* produce elevated equality at clock
harmonics; observing the third harmonic confirms the clock, it does
not identify a period-29 mechanism. Quoting the iid z-score
(105/496 at lag 29 vs mean 49.6, SD ≈6.7, z ≈ 8) would be a
straw null: iid was rejected by batch 15 on 75/162 metrics, so
"impossible under iid" is true of the whole fingerprint and
discriminates nothing. The relevant null is the best composite
(clock + bans + asymmetry), under which lag-28/29 elevation is
expected. **Verdict: no change; do not add "period 29" to the
fingerprint.**

### 2.2 Two length-7 repeats at distance 29 — genuinely unpriced, honestly bounded

`4863152` and `6318527` each repeat exactly at distance 29 (181).
This statistic was not in agent-150's fingerprint and has not been
priced under any null. Reasoning from published counts only:

- Under iid it is damning but iid is already dead (§2.1): ~134k
  substring pairs, P(length-7 match) = 10^-7, expected ≈0.013,
  observed 2.
- Under a step-structured null it is still uncommon. A length-7
  match needs a first-digit match (~0.1) and six step matches;
  from agent-150 F3's step counts, P(two steps equal) =
  Σp² ≈ 0.13, giving per-pair P ≈ 0.1 × 0.13^6 ≈ 6×10^-7 and
  expected count over all pairs ≈0.08. Two observed is Poisson
  p ≈ 0.003 at that rate — before multiplicity.
- Multiplicity cuts the other way: the repeats were found by
  scanning all lengths and distances post hoc, and "both at
  distance 29" was noticed after seeing where they sit. The honest
  statistic is not "P(these two repeats at lag 29)" but "P(max
  repeat length ≥7, and max run of consecutive lag-L equalities
  ≥7 for some L, under the null)" — a maximum over ~57 lags and
  all positions. A length-7 repeat at distance 29 is 7 consecutive
  lag-29 equalities; with lag-29 equality rate 105/496 ≈ 0.21,
  independent indicators would give expected 7-runs ≈
  490 × 0.21^7 ≈ 0.009 at that lag — but equality indicators under
  a clock/balancing process are positively correlated (a digit
  recurring on-clock tends to keep neighbours on-clock), so the
  independence number understates the null rate by an unknown
  factor. That factor is exactly what has never been measured.
- Even taken at face value, two repeats do not identify a
  mechanism: a true period-29 or state-recurrence generator would
  be expected to show broader lag-29 structure (more long repeats,
  step-sequence recurrence at 29, elevated length-5/6 repeat counts
  at 29 specifically), none of which has been reported; and seat
  181's own Part 2 makes no claim beyond the counts. A single
  clustering statistic from one 525-digit sample, with no second
  sample obtainable, can at most become one more fingerprint
  feature (F9) for a future named mechanism to explain.

**Verdict: possibly a real clustering feature, possibly
clock-correlation + post-hoc selection. It does not revive
generator ID, does not suggest a seed space, and has no
key-recovery consequence either way.** It is worth exactly one
pre-registered CI pricing (§3), because it is the only unpriced
statistic left on this line — not a batch.

## 3. Pre-registered CI test to price the length-7 repeats (specify only; not run)

Fixed here in advance; CI only; statistics only; 0 oracle
candidates. If the coordinator does not run it, §2.2's "unpriced"
verdict stands and nothing else changes.

- **Null generators** (each must first pass agent-150 §6 core
  metrics at the §6.2 flag definition on transfer metrics; a null
  that fails core metrics is reported but cannot acquit or convict):
  (a) distance-based selection per agent-188 §2 (next digit uniform
  among digits with |d − prev| ≥ 2, d not in previous 3);
  (b) rejection sampler with lag-1–3 ban + fitted step-asymmetric
  weights (agent-150 §4.1 composite, minimal version);
  (c) gap-clock balancing sampler (hazard rising with gap age,
  lag-1–3 ban) — the clock-correlation suspect;
  (d) shuffle-bag block 10 with lag-1–3 constrained shuffle
  (control; expected to fail core metrics).
  Parameters fitted on core metrics only, never on repeat
  statistics.
- **Replicates:** 20,000 streams of 525 digits per null (resolves
  p ≈ 0.001 with MC error; counts/percentiles only in output).
- **Statistics, computed identically on real and simulated
  streams:** T1 = number of exact repeated substrings of length
  ≥7 (maximal, non-overlapping occurrences counted once per pair);
  T2 = max over lags L = 4..60 of the longest run of consecutive
  lag-L equalities; T3 = lag-29 equality count (calibration: real
  105). Real values: T1 = 2, T2 ≥ 7 (exact value to be computed in
  CI from `data/grid.txt`, not asserted here), T3 = 105.
- **Decision rule, pre-registered:** the clustering is a real
  extra fingerprint feature iff P(T1 ≥ 2) < 0.001 **and**
  P(T2 ≥ real T2) < 0.001 under *every* core-passing null.
  If any core-passing null gives P ≥ 0.01 on either statistic, the
  repeats are priced as clock-correlation/selection noise and the
  matter is closed. Between 0.001 and 0.01: inconclusive, recorded
  as such, no follow-up batch authorised by that outcome alone.
- **Consequence either way:** a "real feature" outcome adds F9
  (repeat clustering at clock harmonics) to the residual gap for
  any future *named* mechanism or author answer to explain. It
  does not authorise a seed search, a period-29 lane, or oracle
  candidates. A "noise" outcome closes seat 181's observation
  entirely.

## 4. Provenance-only or live lead?

**Provenance-only. Closed as a key-recovery lead.**

Final statement of what is known: the digit stream was produced by
someone's code (or formula system) enforcing constraints —
no repeats within lag 3, small steps suppressed with +1 nearly
absent (6 vs −1:28), ±3/±4 steps dominant (62.6%), a ~9.5 repeat
clock with harmonics at 19 and 28/29, near-uniform tilted
marginals, and a P-phase arc {0,1,6,7,8} that may be letter
conditioning or clock×cycle resonance — then rendered in a
monospace cell grid coloured by letter class and cropped/exported,
plausibly via an Apple device (188). A distance-based selection
rule is the most author-plausible code shape for the asymmetry.
No single-mechanism class survives batch-15 CI; the composite that
fits is underdetermined; no pipeline, PRNG, or seed is identified;
and identification would add no key bits absent an evidenced
seed=key/payload link (150 §5), for which there is still no
evidence and some counter-evidence (188's arbitrary-literals
reading). The generator question's remaining value is as
provenance and as a prior on extraction semantics (stream-primary,
columns are wrap artefact, extraction probably simple code — 188
§4), which batch-20 synthesis should carry, and as questions for
the author (188 P5), which are worth more than any further
simulation.

Reopen triggers, exhaustive: (i) author/tool evidence naming the
generator or tool; (ii) a named pipeline + seed reproducing all
525 digits in CI (150 §6.7), which would then — and only then —
justify pre-registering the capped seed-as-key lane (≤20,000
oracle checks); (iii) independent evidence linking seed/parameters
to key material. Absent one of these, no further generator seats.

## Candidates checked

0. No candidate was constructed, checked, or printed in this seat;
no simulation was run locally.

## Hits

0. Puzzle remains NOT SOLVED.

## Next step

Coordinator: carry "generator = provenance-only, closed" into
batch-20 synthesis; optionally run the §3 pricing test once in CI
(statistics only, 0 candidates) and record F9-or-noise per its
pre-registered rule. Key-recovery effort stays on the grey-map
extraction function and the author-question pack; generator ID is
not a substitute for either.
