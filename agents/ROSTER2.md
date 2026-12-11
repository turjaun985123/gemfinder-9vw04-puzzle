# ROSTER2.md — Round 2: seats 101-200 (batches 11-20 x 10)

Owner order 2026-12-11 22:38 +06: another 100 agents after round 1
closed NOT SOLVED (100/100, 275,629 CI oracle-checked, hits 0).
Count only agents that actually ran. Cumulative tally is /200.

## Laws (unchanged)
No local builds/tests/grinds; CI only. Candidate scripts print
counts/hits only, never candidates/scalars/passphrases/WIFs.
Pre-registered hard caps below are declared BEFORE running; exceeding
a cap = stop and report, not silently raise it. Never commit/print a
hitting WIF/privkey: stop, report hit exists without key, wait.
Each worker writes experiments/batch-NN/agent-NNN.md and, if it checks
candidates, tools/ci/check_NNN_*.py (own files only). Coordinator
wires CI, integrates roster+batch README, one push per batch, reports
CI verdict + cumulative tally per batch.

## Batches 11-12 pre-registration (grey-map cross-product, exact partition)
Canonical semantics (fixed here, before any run):
- Map sequence S: grey O digits 10219675314392290314 (digit granularity,
  20 values) or two-digit chunks 10,21,96,75,31,43,92,29,03,14
  (pair granularity, 10 values).
- Selection: cursor starts at pool index 0; for each value v, advance
  cursor by v+base (base 0 or 1) modulo pool length, take pool element
  at cursor (pair pool element = 2 chars). Sort-order variant: values
  stably sorted ascending before selection; take-order: as listed.
- Transform (applied to extracted string): T1 identity; T2 lowercase;
  T3 lowercase + 0->o; T4 O->0 first, then swapcase (coordinator ruling 2026-12-11, uniform across seats).
- Mirror: M0 extracted as-is; M1 extracted reversed.
- Encoding (scalar lane): E1 sha256(extract); E2 sha256(mask-frame:
  6 chars '******' replaced by first 6 of extract tiled + '9vw04' +
  extract tiled/truncated to 20 + '9vw04' = 36 chars); E3
  sha256(sha256(extract)) double-hash. Plus literal-WIF lane whenever
  an extracted/transformed string is 51/52 chars (gate-failed counts
  reported, not oracle-checked).
- Axes: pool 5 x base 2 x granularity 2 x order 2 x transform 4 x
  mirror 2 x encoding 3 = 960 combinations, covered EXACTLY ONCE:
  20 seats (101-120) = pool x base x granularity; each seat covers
  the remaining order x transform x mirror x encoding = 48 combos.
- Controls per seat, identical pipeline: M, G, N digit sequences and
  one fixed-seed shuffled grey sequence (seed 20261211). Control
  counts reported separately, never merged into candidate totals.
- HARD CAPS: per seat <=20,000 oracle checks (real+controls);
  per batch (11 and 12 separately) <=120,000. Expected real combos
  per seat = 48 (plus literal lane), so cap is a bug guard, not a target.


## Batch 11 — Grey-map cross-product I (seats 101-110)

- [x] Agent 101: cross-product slice pool=grid-letters(525), base=0, granularity=digit; all 48 order/transform/mirror/encoding combos + M/G/N/shuffled controls; cap 20,000
- [x] Agent 102: cross-product slice pool=grid-letters(525), base=0, granularity=pair; all 48 order/transform/mirror/encoding combos + M/G/N/shuffled controls; cap 20,000
- [x] Agent 103: cross-product slice pool=grid-letters(525), base=1, granularity=digit; all 48 order/transform/mirror/encoding combos + M/G/N/shuffled controls; cap 20,000
- [x] Agent 104: cross-product slice pool=grid-letters(525), base=1, granularity=pair; all 48 order/transform/mirror/encoding combos + M/G/N/shuffled controls; cap 20,000
- [x] Agent 105: cross-product slice pool=grid-pairs(525), base=0, granularity=digit; all 48 order/transform/mirror/encoding combos + M/G/N/shuffled controls; cap 20,000
- [x] Agent 106: cross-product slice pool=grid-pairs(525), base=0, granularity=pair; all 48 order/transform/mirror/encoding combos + M/G/N/shuffled controls; cap 20,000
- [x] Agent 107: cross-product slice pool=grid-pairs(525), base=1, granularity=digit; all 48 order/transform/mirror/encoding combos + M/G/N/shuffled controls; cap 20,000
- [x] Agent 108: cross-product slice pool=grid-pairs(525), base=1, granularity=pair; all 48 order/transform/mirror/encoding combos + M/G/N/shuffled controls; cap 20,000
- [x] Agent 109: cross-product slice pool=post-text-alnum, base=0, granularity=digit; all 48 order/transform/mirror/encoding combos + M/G/N/shuffled controls; cap 20,000
- [x] Agent 110: cross-product slice pool=post-text-alnum, base=0, granularity=pair; all 48 order/transform/mirror/encoding combos + M/G/N/shuffled controls; cap 20,000

## Batch 12 — Grey-map cross-product II (seats 111-120)

- [x] Agent 111: cross-product slice pool=post-text-alnum, base=1, granularity=digit; all 48 order/transform/mirror/encoding combos + M/G/N/shuffled controls; cap 20,000
- [x] Agent 112: cross-product slice pool=post-text-alnum, base=1, granularity=pair; all 48 order/transform/mirror/encoding combos + M/G/N/shuffled controls; cap 20,000
- [x] Agent 113: cross-product slice pool=alphabet-cycle(26), base=0, granularity=digit; all 48 order/transform/mirror/encoding combos + M/G/N/shuffled controls; cap 20,000
- [x] Agent 114: cross-product slice pool=alphabet-cycle(26), base=0, granularity=pair; all 48 order/transform/mirror/encoding combos + M/G/N/shuffled controls; cap 20,000
- [x] Agent 115: cross-product slice pool=alphabet-cycle(26), base=1, granularity=digit; all 48 order/transform/mirror/encoding combos + M/G/N/shuffled controls; cap 20,000
- [x] Agent 116: cross-product slice pool=alphabet-cycle(26), base=1, granularity=pair; all 48 order/transform/mirror/encoding combos + M/G/N/shuffled controls; cap 20,000
- [x] Agent 117: cross-product slice pool=digit-stream(525), base=0, granularity=digit; all 48 order/transform/mirror/encoding combos + M/G/N/shuffled controls; cap 20,000
- [x] Agent 118: cross-product slice pool=digit-stream(525), base=0, granularity=pair; all 48 order/transform/mirror/encoding combos + M/G/N/shuffled controls; cap 20,000
- [x] Agent 119: cross-product slice pool=digit-stream(525), base=1, granularity=digit; all 48 order/transform/mirror/encoding combos + M/G/N/shuffled controls; cap 20,000
- [x] Agent 120: cross-product slice pool=digit-stream(525), base=1, granularity=pair; all 48 order/transform/mirror/encoding combos + M/G/N/shuffled controls; cap 20,000

## Batch 13 — Next-matching-digit scan + scan/selection semantics (seats 121-130)

- [x] Agent 121: Next-matching scan: continuous fwd, take letter, lengths 20/36/40/52, all encodings E1-E3 + controls (audit 074 coverage first, only new lanes)
- [x] Agent 122: Next-matching scan: continuous backward + restart-per-anchor variants beyond 074 enumeration
- [x] Agent 123: Next-matching scan: take pair / take digit / take next-letter-after-match semantics
- [x] Agent 124: Scan where grey digit = count to skip then take (skip-d, skip-d+1, skip-d-1) across pools
- [x] Agent 125: Scan with no-wrap (stop at grid end) and wrap-once semantics; length outcomes census
- [x] Agent 126: Bucket/order semantics: stable sort by digit over special pairs, first-appearance, descending
- [x] Agent 127: Per-O local window selection: digit indexes within row / within 26-cycle block / within colour class
- [x] Agent 128: Two-digit chunk scan: chunk = absolute pair index / row+col coordinate / offset from anchor
- [x] Agent 129: Scan starting points: each O anchor as start, token-position starts, mirror starts
- [x] Agent 130: Scan synthesis: which scan semantics remain untested after 121-129; pre-register batch-14 inputs

## Batch 14 — Mask-middle preimage deep dive (seats 131-140)

- [x] Agent 131: 20-char middle from best grey extractions (batches 11-13) in 36-char frame, hash variants sha256/sha512/ripemd160-combos, cap 20k
- [x] Agent 132: Frame slot variants: 6-char head rules (token-derived, cycle, grey-derived) x token 9vw04/9vwo4 x middle sources
- [x] Agent 133: Each-char-twice filter applied to middle candidates; type-constrained chance accounting
- [x] Agent 134: Middle = 20 chars but frame lengths 36/40/51/52 placements; literal-WIF gate census
- [x] Agent 135: Passphrase forms of frame: separators, spaces, case, reversed, mirrored; sha256 lane cap 20k
- [x] Agent 136: Preimage as hex/base58/base36 decoding lanes (validity gates first)
- [x] Agent 137: Token-twice in output vs preimage: designability analysis + filter maths update
- [x] Agent 138: 36-char fragment as WIF prefix: BSGS union width recomputation with round-2 extractions
- [x] Agent 139: Controls: same frame pipeline on M/G/N/shuffled middles; separation test
- [x] Agent 140: Mask-middle synthesis: live/dead verdict with exact enumeration bounds

## Batch 15 — Digit-generator fingerprint (seats 141-150)

- [x] Agent 141: Fingerprint metric suite v2: exact metrics + null distributions (CI sim, counts only)
- [x] Agent 142: Rejection sampler with lag1-3 equality bans: can it reproduce +1 suppression + P-arc?
- [x] Agent 143: Step-kernel Markov models: fit transition matrix, simulate, fingerprint score
- [x] Agent 144: Shuffle-bag / permutation-block generators (blocks of 10/20/25/26/50)
- [x] Agent 145: Letter-conditioned digit generation: P-arc and other letter arcs census
- [x] Agent 146: Human-typing / manual generation hypothesis: digit biases vs known human RNG data
- [x] Agent 147: PRNG candidates: LCG/xorshift/Mersenne digit extraction modes, seed-space feasibility
- [x] Agent 148: Low-discrepancy / van der Corput / golden-ratio digit sequences vs fingerprint
- [x] Agent 149: Generator = encrypted/encoded payload? entropy + structure tests on digit stream
- [x] Agent 150: If generator identified: seed search design + cap; else exact residual fingerprint gap

## Batch 16 — Mirror mechanisms (seats 151-160)

- [x] Agent 151: Mirrored grid reading: row-reversed, column-reversed, both; extraction lanes E1-E3 + controls
- [x] Agent 152: Mirror doubling of grey picks: forward+reverse, reverse+forward, interleavings; mask frame
- [x] Agent 153: Dihedral group D4 readings of grid (8 transforms) as pools for grey map
- [x] Agent 154: Mirror image semantics: identical faces = identity map? author-image analysis vs 2025 mirror hint
- [x] Agent 155: Palindromic structures in grid/token/mask; mirror-pair layout 11+5+20+5+11 deep dive
- [x] Agent 156: Reversed post text / reversed token / reversed address as pools and passphrases
- [x] Agent 157: Mirror + skip cipher: fixed N on mirrored sequences, pre-registered N set; + match-count scan sub-family (agent 130 top untested, coordinator fold-in)
- [x] Agent 158: Mirror + colour classes: special pairs mirrored positions census
- [x] Agent 159: Left/right face asymmetry hunt in 2026-12-11 image (pixel diff of two grid blocks)
- [x] Agent 160: Mirror synthesis: which mirror operation, if any, beats controls

## Batch 17 — Rainbow-table metaphor reinterpretations (seats 161-170)

- [x] Agent 161: Reduction function as grey map: R(digit) formalisation, chain H->R iterations on extracts
- [x] Agent 162: Rainbow chains over passphrase space: chain length / table size feasibility recount
- [x] Agent 163: Colour-order = reduction order: spectrum/colour-class sequencing as R1-R3
- [x] Agent 164: 'I don't like rainbows' = use grey only: non-rainbow extraction exhaustive lanes
- [x] Agent 165: Hash-chain lanes: iterated sha256 2..1000 on best extracts, cap 20k
- [x] Agent 166: Rainbow table as lookup of grey digits in grid (index table reading)
- [x] Agent 167: TMTO with distinguished points over mask-frame space: cost model
- [x] Agent 168: Brainwallet rainbow: known rainbow-table corpora coverage argument update
- [x] Agent 169: Plate '#' image re-analysis: hash symbol placements / hidden parameters
- [x] Agent 170: Rainbow synthesis: metaphor vs mechanism verdict v2

## Batch 18 — Shanks reinterpretations + BSGS interval (seats 171-180)

- [x] Agent 171: Tonelli-Shanks: sqrt of pubkey x / hash values as scalar lanes (gates first)
- [x] Agent 172: SQUFOF / factorisation of grid-derived integers; Shanks class-group reading audit
- [x] Agent 173: BSGS interval from grey extraction: contiguous constraint derivation attempts
- [x] Agent 174: Kangaroo with distinguished points: cost if interval 2^90/2^100/2^110 (paper only)
- [x] Agent 175: Baby-step = small grey steps, giant-step = chunk steps: two-level map semantics
- [x] Agent 176: Shanks meme image re-analysis: face/overlook/obvious parameter hunt
- [x] Agent 177: Interval from token+middle: combined constraint bits accounting v2
- [x] Agent 178: Pubkey arithmetic: point additions of grid-derived scalars vs target (relation hunt, cap 20k)
- [x] Agent 179: BSGS on negated/related points; x-only match implications
- [x] Agent 180: Shanks synthesis: GO/NO-GO checklist v2 with exact missing bits

## Batch 19 — Adversarial fresh eyes (seats 181-190)

- [x] Agent 181: Re-derive from raw post+grid only (no round-1 docs): independent mechanism proposal
- [x] Agent 182: Re-derive from hints only: what pipeline would a non-expert author actually build?
- [x] Agent 183: Assume grey-map hint is misdirection: strongest non-grey mechanism
- [x] Agent 184: Assume token is misdirection: strongest token-free mechanism
- [x] Agent 185: Community close-call mining update: public sources since round 1 (web search, cited)
- [x] Agent 186: Author-behaviour model v2: hint timing vs solver theories, falsifiability audit
- [x] Agent 187: Solvability audit v2: is there a no-software by-hand pipeline? construct it or prove gap
- [x] Agent 188: Grid generation by author: how was grid probably made? tool/process reconstruction
- [x] Agent 189: Wallet/key generation reconstruction: how was the key probably created in 2021?
- [x] Agent 190: Red-team round-1 conclusions: find one wrong kill or overstated bound

## Batch 20 — Synthesis v2 (seats 191-200)

- [ ] Agent 191: Ranking v2: all round-1+2 hypotheses, live/weak/dead with evidence
- [ ] Agent 192: Negative census v2: round-2 enumerations with exact bounds, reconciled totals
- [ ] Agent 193: Hint cross-check v2 incl. any new hints found in batch 19
- [ ] Agent 194: Generator fingerprint verdict synthesis (batch 15)
- [ ] Agent 195: Grey-map verdict synthesis (batches 11-14,16-17): beaten controls or not
- [ ] Agent 196: BSGS/rainbow verdict synthesis (batches 17-18)
- [ ] Agent 197: Exact remaining gap v2: single unknown restated or narrowed
- [ ] Agent 198: Decision pack v2: ask author / park / grind, with updated questions
- [ ] Agent 199: Reproducibility audit: every CI count in round 2 traced to run id + commit
- [ ] Agent 200: Final report draft: solved or not, totals, ranked live, gap
