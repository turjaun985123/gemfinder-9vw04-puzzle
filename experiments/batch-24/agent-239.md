# Agent 239 — Letter-cycle order provenance (TUV… permutation)

**Oracle candidates checked: 0. Hits: 0. NOT SOLVED.**
No key candidate is constructed in this seat. The CI script
`tools/ci/check_239_gen.py` generates permutations only, prints
family names and integer counts only, and is capped at 20,000
generated permutations (planned ≤18,333; the script asserts the cap
and prints the actual total). **Not run locally** (workspace law);
all CI numbers below are pending coordinator run. Structure claims
in §1 are hand-derived from the public cycle (agent 003) and are
re-asserted by the script against `data/grid.txt` before any family
runs (525 letters, period 26).

## Verdict up front

1. **The cycle is not shaped like a uniform random shuffle.** It is
   one alphabetical block plus one scrambled block (§1). A uniform
   shuffle (any engine, any seed) producing ≥9 linear successor
   adjacencies has probability ~10⁻⁶ (Poisson(1) approximation;
   script prints the exact inclusion–exclusion count). So "author
   shuffled the alphabet with a standard RNG" is effectively dead
   as a *shape* explanation before any seed scan — the seed scan in
   CI is a formality that also covers the astronomically unlikely
   exact hit for small Python seeds.
2. **Keyboard / frequency / keyword / transposition / affine /
   hash-sort / first-appearance provenance** are each tested
   exactly in CI (§2). Pending CI, none is claimed dead here; the
   decision rules in §4 say what an exact/rotation match or a null
   closes. Hand inspection already makes them unlikely: no standard
   layout or table starts `TUVWYZR…`, and the two-block shape is
   not a property of any of those families.
3. **The shape that fits is partial/manual construction:** write
   the alphabet skipping 12 letters, append/insert the skipped 12
   in scrambled order, start the grid at `T` (§3). The simulations
   in CI price how often each flawed-shuffle model reproduces the
   observed metrics; the remove-block model matches by construction
   and is therefore consistency, not evidence — the open question
   is *which* 12 letters and *why*, which is seat 248's
   retrofit-vs-real question, with one new constraint from here:
   the scrambled set contains `O` and the alphabetical set
   contains `I`, so the scrambled set is **not** literally the set
   of uppercase letters in a Base58 WIF (which contains neither).

## 1. Observed structure (hand-derived, script-asserted)

Cycle: `TUVWYZROBMJKHLXQNPACDEFGIS` (agent 003; PUZZLE.md: fixed
order starting with `T`, all 26 letters).

- Successor adjacencies (`x` immediately followed by the next
  alphabet letter, `Z→A` wrapping): **10 cyclic / 9 linear** —
  `T-U, U-V, V-W, Y-Z, J-K, C-D, D-E, E-F, F-G` plus cyclic `S-T`.
  Uniform-shuffle expectation is 26/25 ≈ 1.04 cyclic, 1.0 linear.
- Longest alphabetical run: `CDEFG` (5). Longest subsequence in
  alphabetical order (T-rotation values): 14 —
  `T U V W Y Z A C D E F G I S`.
- Positional matches against the plain T-rotation
  `TUVWXYZABCDEFGHIJKLMNOPQRS`: 5 (`T,U,V,W,S`; agent 003).
- **Two-block decomposition.** Rotated to start at `A`, the cycle is
  `ACDEFGISTUVWYZ` + `ROBMJKHLXQNP`: a 14-letter block that is
  exactly the alphabet with 12 letters removed, in order, followed
  by those 12 letters in scrambled order. In grid order the
  scrambled block sits between `Z` and `A` (the alphabet wrap
  point), i.e. the decomposition is rotation-natural, not an
  artefact of where the grid starts.
  - Alphabetical set (14): `A C D E F G I S T U V W Y Z`
  - Scrambled set (12), in cycle order: `R O B M J K H L X Q N P`
- No obvious property splits the sets (hand checks): vowels split
  4/1 (`AEIU` vs `O`); Base58-excluded letters split (`I`
  alphabetical, `O` scrambled); coloured-pair letters split (`G`
  alphabetical, `M,N,O` scrambled); QWERTY hand splits 11L/3R vs
  4L/8R — the closest to a pattern, still 7 exceptions; Scrabble
  score, frequency rank, keyboard row, straight-vs-curved strokes
  and symmetry classes all interleave. A property-split therefore
  looks less likely than a chosen/removed subset.
- The scrambled block itself has one successor adjacency (`J-K`)
  and repeated −3 steps (`R→O, M→J, K→H, Q→N`), consistent with a
  small hand/RNG shuffle of 12 (expectation ≈0.46 successor
  adjacencies in 12) and not, on its own, a second structure.
  The CI transposition/affine families cover the systematic
  readings of those steps anyway.

## 2. Deterministic provenance families (CI, exact-match)

Each generated permutation is compared with the cycle exactly, up
to rotation, and up to reversal+rotation; per family CI prints
`generated, exact, rotation_exact, reverse_exact,
first_exact_ordinal, max_pos, pos_ge6, max_succ` (counts only;
`first_exact_ordinal` lets the coordinator reproduce a match
privately without printing it). Families (≤893 generated total,
deduped within family):

| Family | Contents |
|---|---|
| `keyboard_layouts` | QWERTY, QWERTZ, AZERTY, Dvorak, Colemak, alphabetical rows; row-major / column-major / snake traversals; phone-keypad order; each as-is / reversed / rotated to `T` / reversed+rotated |
| `frequency_scrabble_morse_tables` | Two standard English frequency orders, Scrabble score asc/desc, Morse length+lexicographic, NATO word length, letter-name length, single-letter element atomic number, keypad digit; same 4 variants each |
| `keyword_keyed_alphabets` | 20 keywords from author/hints (`GEMFINDER`, `GEMFINDEROFX`, `BITCOIN`, `RAINBOW`, `RAINBOWTABLE`, `SHANKS`, `DANIELSHANKS`, `BRIAN`, `MIRROR`, `BINGO`, `PUZZLE`, `PRIVATEKEY`, `SATOSHI`, `NAKAMOTO`, `BLOCKCHAIN`, `WALLET`, `SECRET`, `TODAY`, `SPECIAL`, `KEY`) × 4 keyed constructions (keyword+rest, rest+keyword, keyword+reversed-rest, reversed-rest+keyword) × as-is/rotated |
| `hash_sort_keyword` | Sort alphabet by md5/sha1/sha256 of `keyword+letter` and `letter+keyword`, 10 author/token keywords incl. empty and `9VW04`, as-is/rotated |
| `transposition_rectangles` | Alphabet / reversed / T-rotation written row-wise at widths 2–13, read column-wise and snake-column-wise, as-is/rotated |
| `affine_alphabets` | All `(a·i+b) mod 26`, `a` coprime to 26, all `b` (312; includes Caesar rotations and step orders) |
| `first_appearance_and_charsets` | First-appearance letter order in the post text, bio, author name, mirror/rainbow hint phrases, prize address (completed alphabetically); bech32 and Base58 uppercase charset orders (completed), base32; 4 variants each |

## 3. Seed scans and construction simulations (CI)

Seed scans (7,040 trials; exact/rotation match + metric counts):
Python `random.shuffle` of the alphabet, seeds 0–3999; shuffle of
the T-rotation, seeds 0–999; `random.sample`, seeds 0–999;
md5-seed hash sort, seeds 0–999; date/token seeds around
2024-12-21 (40). **Not covered:** JS `Math.random` / numpy shuffle
engines (seats 232/233 own those RNGs; a letter-shuffle under those
engines remains formally open, but §1's shape argument applies to
every uniform shuffle regardless of engine/seed), seeds ≥4000,
string seeds, and spreadsheet `RAND()` sorts (seat 234).

Construction simulations (10,400 trials; 400 per family except
2,000 uniform; each from a fixed seeded stream, starting from the
T-rotation unless stated). Per family CI prints mean/max successor
adjacencies and counts reaching the observed successor count,
observed LIS, both jointly, observed longest run, and
`pos_rot_ge10` (≥10 positional matches vs the T-rotation; observed
is 5, the discriminator against subset-in-place models):

- `sim_uniform_shuffle` — the null. Expected: `ge_succ` ≈ 0/2000.
- `sim_k_swaps_{2,4,6,8,10}`, `sim_early_fy_{5,10,15}` — partial
  shuffles of a sorted alphabet.
- `sim_bucket_{2,3,4}` — stable sort by a coarse random bucket
  (spreadsheet rounded-`RAND()` flavour): produces alphabetical
  blocks only, so it should fail the scrambled-block shape.
- `sim_riffle_{1,2,3}` — card-style riffles of the alphabet.
- `sim_remove_block_12_shuffled / _12_ordered / _6_shuffled` —
  remove 12 (or 6) random letters and reinsert as one block: the
  §1 shape by construction. High `ge_both` here is consistency,
  not evidence; its value is showing the observed metrics are
  *ordinary* under this model while extraordinary under uniform.
- `sim_subset_in_place_12` — shuffle 12 letters among their own
  slots, 14 fixed: predicts `pos_rot_ge10` always, observed
  positional matches are 5, so this model is excluded by that
  metric regardless of successor counts.
- `sim_naive_shuffle` — swap-each-with-random (near-uniform;
  should behave like the null).
- `sim_markov_succ_w{5,20}` — draw without replacement favouring
  the alphabetical successor (manual-generation flavour).

## 4. Decision rules for the coordinator

- **Any `exact ≥ 1` or `rotation_exact ≥ 1`** in a deterministic
  family is provenance found (rotation-only means same cycle,
  different start offset — equally decisive). Reproduce privately
  from `first_exact_ordinal`; do not print the permutation/keyword
  derivation beyond the family name until 240 rules on it. A seed
  exact hit likewise identifies engine+seed+start-list (chance of
  a false exact across 7,040 uniform trials ≈ 7040/26! ≈ 0).
- **All deterministic families null** closes exactly the listed
  layouts/tables/keywords/constructions/widths/affine maps/texts —
  not "keyboard" or "keyword" in general (unlisted layouts,
  keywords, or constructions remain formally open, demoted by the
  §1 shape mismatch).
- **Seed scans null** closes only Python-engine seeds as listed;
  quote with the engine/seed scope, never as "not a shuffle" —
  the anti-shuffle argument is §1's shape tail, which the script
  prints exactly (`uniform_null succ_linear_ge_observed_count /
  permutations_total`).
- **Simulation reading:** compare `ge_both/400` across models.
  Models with `ge_both = 0` at 400 trials are shape-inconsistent
  at roughly the 1/400 level; remove-block's rate is not evidence
  for remove-block (fitted to the shape), only a calibration that
  the metrics are unremarkable once a two-block construction is
  assumed. `sim_subset_in_place_12` is judged on `pos_rot_ge10`,
  not `ge_both`.
- No outcome of this seat, short of an exact provenance match,
  changes any digit-stream or grey-map verdict: the letter cycle
  is a fixed public permutation either way. Its only downstream
  value is construction-direction evidence for 240/248/249.

## 5. What remains open after this seat

1. **Why those 12 letters?** Candidate classes for 248: letters of
   a passphrase/keyword set appended shuffled (but `X,Q,J,K` in the
   scrambled set make an English first-appearance order implausible;
   a shuffled append is the live version); letters the author
   "missed" writing the alphabet by hand and appended from memory
   (manual construction, seat 235); a subset chosen by a property
   not in §1's hand checks. Literal WIF-uppercase-set is excluded
   by `O`/`I` (§1); a key-first variant would need the set defined
   over something that can contain `O` (e.g. a passphrase, or the
   token/address text), not the WIF itself.
2. **Why start at `T`?** Grid offset vs cycle origin is
   indistinguishable from the grid alone; `T` is also the post's
   first letter ("Today…") and the keypad-8 group start (`TUV`),
   both noted, neither tested as a start rule here beyond the
   rotated variants.
3. JS/numpy/spreadsheet shuffle engines and larger/string seed
   spaces — formally open, shape-demoted (§3); no further seed
   seat is justified without a sourced engine/seed hint.

## Candidates / hits

Oracle candidates checked: 0. Permutations generated in CI:
≤18,333 planned under the 20,000 cap (actual count printed by CI).
Hits: 0. Puzzle NOT SOLVED. CI verdict pending coordinator.
