# Agent 248 — Letter cycle under retrofit vs manual alphabet-skip

**Oracle candidates checked: 0. Hits: 0. NOT SOLVED.**
No key candidate is constructed or checked in this seat. The CI
script `tools/ci/check_248_retro.py` simulates *constructions* of
the public letter cycle only (synthetic WIF-like character strings
are a character-level model, never oracle-checked, never printed),
prints family/property names and integer counts only, and is capped
at 20,000 generated constructions (planned 18,000 simulated +
16 deterministic set tests = 18,016; the script asserts the cap).
**Not run locally** (workspace law); all CI numbers below are
pending coordinator run. The verdict rests on hand proofs in §1–§2
that CI can price but cannot overturn.

## Verdict up front

1. **Literal retrofit is dead — by membership, three times over.**
   If either block were determined by the uppercase letters present
   in a real WIF, that block could contain neither `I` nor `O`
   (Base58 excludes both). The alphabetical block
   `ACDEFGISTUVWYZ` contains `I`; the scrambled block
   `ROBMJKHLXQNP` contains `O`. So *neither* block can be the
   present-set, and therefore neither can be its complement either:
   every present/absent assignment is impossible for every WIF,
   compressed or not, whatever the character distribution. This
   extends agent 239's `O`/`I` observation to a symmetric kill:
   the forbidden letters are split one per block, which is exactly
   what a key-independent partition looks like (a uniform random
   12-subset splits `I`/`O` across the blocks with probability
   ≈0.48; CI prints the exact hypergeometric count).
2. **The 14/12 size split is the retrofit trap, and it is real but
   worthless.** A 52-char compressed WIF contains ≈14.5 distinct
   uppercase letters in expectation (one of `K`/`L` guaranteed by
   the prefix, each other uppercase present with probability
   ≈1−(57/58)⁵¹≈0.59), so present/absent predicts ≈14.5/11.5 —
   uncomfortably close to the observed 14/12. Size is the *only*
   thing retrofit predicts well, and §1 shows the set itself
   cannot be the WIF's. A model that predicts the size of a set
   it cannot contain has predicted nothing: under manual skip-12
   the size is chosen, under missed-letters it is ordinary, and
   14/12 needs no key to explain it.
3. **Two more independent retrofit kills.** (a) A compressed WIF
   (the form matching the P2WPKH address) starts with `K` or `L`,
   so the present-set must contain `K` or `L`; the alphabetical
   block contains neither — both are scrambled. Present=alpha is
   dead even before `I`. (b) First-appearance retrofit (scrambled
   block = distinct WIF letters in appearance order) predicts the
   scrambled block starts with `K` or `L`; it starts with `R`.
   Case-folding the WIF first (so `i`→`I`, `o`→`O` become legal)
   rescues membership but destroys the size: ≈21 distinct letters
   expected, a ≈21/5 split, not 14/12 (CI family
   `retro_casefold_*` prices how dead).
4. **Manual alphabet-skip survives, in its A-origin form only.**
   Write `A…Z` skipping 12 letters, append the skipped 12 shuffled:
   that predicts the alphabetical block, the scrambled block, and
   the block boundary at the alphabet wrap (`…Z` + scrambled +
   `A…`, as observed) in one move. The T-origin variant (write the
   alphabet from `T`, skip, append) predicts the grid start `T`
   but puts the scrambled block between `S` and `T`, contradicting
   the observed boundary — it is dead in pure form (CI:
   `manual_T_skip12…` should show `boundary_Z_block_A=0`,
   `start_T=2000`). So construction origin and grid start are
   different choices: A-origin construction, then a rotation to
   `T` for the grid. **Neither model predicts `T`** — retrofit
   needs the same editorial rotation manual does (`T` = first
   letter of "Today…" remains the standing guess, agent 239 §5;
   untested here beyond the `start_T` counters). Anyone claiming
   `T` as retrofit evidence must name the key-derived rule that
   outputs `T`; present/absent/first-appearance rules output
   `A`-ish or `K`/`L`, never `T` specifically.
5. **Loose retrofit is unfalsifiable and therefore worthless as a
   lead.** "Author had the key first and chose the skip-set
   inspired by it, then edited" can accommodate any set, predicts
   no membership, size, boundary, or start, and yields no oracle
   candidates. It is not excluded; it is empty. No seat should
   spend candidates on it. The cycle is a fixed public
   permutation either way (agent 239 §4): its provenance carries
   no key bits.

## 1. Hand proofs (script-asserted against `data/grid.txt`)

Cycle `TUVWYZROBMJKHLXQNPACDEFGIS` (525 grid letters, period 26),
rotated to `A`: `ACDEFGISTUVWYZ` + `ROBMJKHLXQNP` (agent 239).

- `I` ∈ alphabetical block, `O` ∈ scrambled block; `I,O` ∉ Base58.
  Hence neither block ⊆ (uppercase letters of any WIF), and
  neither block = complement of that set. Literal present/absent
  retrofit impossible in both directions. ∎
- `K,L` both ∈ scrambled block. Compressed WIF first char ∈
  {`K`,`L`} ⇒ present-set ∩ {`K`,`L`} ≠ ∅ ⇒ alphabetical block
  ≠ present-set, independently of `I`. First-appearance order
  starts with that first char ⇒ scrambled block ≠ first-appearance
  order (it starts `R`), independently of `O`. ∎
- Case-folded WIF: 23 letters have both cases in Base58, `I`,`O`,
  `L` have one each. Expected distinct letters in 52 chars
  ≈23·(1−(56/58)⁵²)+3·(1−(57/58)⁵²)≈21.1. A 14/12 split is
  ~4σ+ away from the case-folded prediction; CI counts
  `both_14_12` for the exact price. (Character-uniformity is an
  approximation to Base58Check; it cannot move 21 to 14.)
- Other key-char sources fail deterministically (CI `source=`
  lines print overlap counts): hex key letters `ABCDEF` split
  5/1 across the blocks (and a 64-char hex key contains all six
  with probability ≈0.91, so a hex-determined block would be
  `ABCDEF`-shaped, which neither is); Base58 uppercase charset
  overlaps 13/11 (the `I`/`O` split again); bech32 letters 13/10;
  the public address's 18 distinct letters split 9/9; token
  letters `V,W` both sit in the alphabetical block. No public
  key-derived alphabet separates the blocks.
- Boundary: scrambled block sits between `Z` and `A`. A-origin
  skip+append predicts block-at-wrap conditional on `A,Z` both
  kept (probability (14/26)(13/25)≈0.28 under random skip-12;
  ≈0.35 under present=alpha — the boundary does **not**
  discriminate manual from retrofit, only A-origin from
  T-origin). T-origin skip+append predicts block between the
  last kept letter and `T`: boundary match impossible. ∎

## 2. What each model predicts (scoreboard)

| Feature | Retro present=alpha | Retro first-appearance | Retro case-fold | Manual A-skip12 | Manual T-skip12 | Observed |
|---|---|---|---|---|---|---|
| Block sizes (alpha/scrambled) | ≈14.5/11.5 ✓-ish | ≈11.5/14.5, roles swapped | ≈21/5 ✗ | 14/12 by choice | 14/12 by choice | 14/12 |
| `I` in alpha, `O` in scrambled | impossible ✗ | impossible ✗ | legal ✓ | ordinary (p≈0.48 split) | ordinary | split |
| `K`/`L` both scrambled | impossible ✗ | first letter `K`/`L` ✗ | impossible ✗ (prefix letter is present) | p≈0.20 | p≈0.20 | both scrambled |
| Boundary at `Z\|block\|A` | if `A,Z` present | if `A,Z` absent | rare | if `A,Z` kept | never ✗ | yes |
| Grid start `T` | rotation needed | rotation needed | rotation needed | rotation needed | predicted ✓ | `T` |
| Scrambled order | shuffled absent: random | appearance order: random | random | shuffled skip: random | random | see §3 |

Every retrofit column has a ✗ that is a proof, not a p-value.
Manual A-skip12 has no ✗; its costs are two unexplained choices
(which 12, and rotate-to-`T`), which is what "manual construction
with arbitrary literals" means (cf. agent 188/240 on arbitrary
literals). Manual T-skip trades the rotation choice for a
boundary contradiction — strictly worse.

## 3. Set and order properties (deterministic, CI-priced)

Property overlaps vs the exact hypergeometric null for a uniform
random 12-subset (CI `property=` lines; hand counts here):
vowels 1/5 in scrambled; coloured `GMNO` 3/4; QWERTY right-hand
8/11 (alpha 3/14 — the largest tilt, agent 239); top row 4/10;
frequency-top-13 5/13; Scrabble≥4 5/10 (scrambled score sum
48 vs alpha 39, frequency-rank sum 184 vs 167: scrambled letters
are somewhat rarer/higher-scoring); prime positions 4/9; even
positions 8/13. Reading, pre-registered: these are ~10 correlated
post-hoc properties; a single tail at the 0.01–0.05 level (right
hand is the candidate) is expected under multiplicity and does
not resurrect any model. Directionally, rarer-letter tilt is
what "letters the author missed/skipped writing the alphabet"
weakly predicts and what retrofit present/absent does **not**
predict (absent uppercase letters are a uniform subset — every
Base58 uppercase is symmetric except the `K`/`L` prefix, which
points the wrong way, §1). At most this is a nudge toward
manual-missed over manual-chosen; it is not evidence at seat
level and no follow-up is authorised by it alone.

Order anomaly neither model predicts: scrambled order
`ROBMJKHLXQNP` has 4 adjacencies of exactly −3 (`R→O, M→J, K→H,
Q→N`) out of 11, against ≈0.58 expected for a uniform shuffle of
this set (7 directed −3 pairs exist in the set, each adjacent
with probability 1/12), 1 successor adjacency (`J→K`), and 28/66
inversions (near-random). CI family
`order_shuffle_observed_scrambled` prices `minus3_ge4` exactly.
Pre-registered reading: the −3 statistic was noticed post hoc
(agent 239), so its tail must be discounted for selection; even
taken at face value it discriminates *shuffle vs something
structured in the ordering*, not retrofit vs manual — both
predict a uniform order. It does not reopen retrofit, and a
structured-order hunt (transposition/affine readings were
already covered for the full cycle by agent 239) needs its own
pre-registration, not a rider on this seat.

## 4. Simulation design (CI, counts only)

9 families × 2,000 = 18,000 constructions + 10 property tests +
6 source-set tests = 18,016 ≤ 20,000 cap. Synthetic WIF strings:
compressed = `K`/`L` + 51 uniform Base58 chars; uncompressed =
`5` + 50. This ignores Base58Check range/checksum character bias;
membership verdicts are distribution-free, size expectations are
robust to it. Families: `retro_upper_present_alpha`,
`retro_upper_present_alpha_uncompressed` (isolates the `K`/`L`
kill: `I` still kills it), `retro_upper_first_appearance`,
`retro_casefold_present_alpha`, `retro_casefold_first_appearance`,
`manual_A_skip12_append_shuffled`,
`manual_T_skip12_append_shuffled`,
`manual_A_missed_p50_append_shuffled` (skip count unfitted:
prices whether 14/12 is ordinary without choosing 12),
`order_shuffle_observed_scrambled` (order metrics only; set
metrics exact by construction, meaningless).
Per family CI prints: mean alpha size, `alpha_eq14`,
`both_14_12`, `alpha_has_I`, `scrambled_has_O`,
`alpha_has_K_or_L`, `scrambled_both_KL`, `exact_alpha_set`,
alpha-overlap mean/`ge12`/max, `boundary_Z_block_A`,
`alpha_A_to_Z`, `start_T`, `first_scrambled_R/KL`, minus-3
mean/`ge4`, `inversions_le28`.

## 5. Decision rules for the coordinator

- `alpha_has_I=0` and `scrambled_has_O=0` in every
  `retro_upper_*` family are certainties, not results; if CI
  shows otherwise the script is wrong, not the proof. Likewise
  `exact_alpha_set=0` everywhere is forced for retrofit families
  and expected (≈2000/C(26,12)≈0) for manual ones — an exact-set
  hit in a manual family would be a script bug or a miracle,
  in that order.
- The informative CI numbers are prices, not verdicts:
  `both_14_12` under retrofit (≈size-coincidence rate),
  case-fold (≈0 expected), and missed-p50 (ordinariness of
  14/12); `boundary_Z_block_A` A-origin vs T-origin (0);
  `start_T` under first-appearance (0) vs manual-T (2000);
  `minus3_ge4` for the order anomaly. **No CI outcome can
  resurrect literal retrofit** — §1 is a proof over all WIFs,
  and the simulation only samples the space the proof already
  closed. Quote retrofit as dead-by-membership, with the size
  coincidence named as the trap it is.
- Property tails: report with multiplicity (§3). A lone
  0.01–0.05 tail closes nothing and opens nothing.
- Downstream: letter-cycle provenance is settled enough —
  manual A-origin skip+append+rotate, skip-set choice
  unexplained, order −3 anomaly noted. It supplies no extraction
  rule, no seed, and no candidates. Do not spend further seats
  on cycle provenance without new author evidence (agent 240
  trigger discipline applies by analogy).

## Candidates / hits

Oracle candidates checked: 0. Constructions generated in CI:
18,016 planned under the 20,000 cap (actual count printed by CI).
Hits: 0. Puzzle NOT SOLVED. CI verdict pending coordinator.
No commit or push from this seat.
