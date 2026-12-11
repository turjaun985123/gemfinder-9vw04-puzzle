# Agent 059 — Grey map chained / repeated

## Hypothesis

The 20 grey (`O`-pair) digits `10219675314392290314` are a map
(selection + order, per the 2026-12-11 author hint). Since 20 selections
do not reach the 36-char mask or a 51/52-char WIF, the map might be
**chained** (output positions/digits fed back as the next input) or
**repeated** (applied again, possibly mirrored) until the target length
is reached. This seat tests whether any such iteration stays
information-bearing, or whether it collapses onto attractors.

## Method

Pure structural analysis of the digit sequence and of `data/grid.txt`
(21×50 chars = 525 letter/digit pairs; the 20 `O` pairs are at pair
indices 7, 33, 59, …, 501, step 26, digits verified against the grey
sequence). No oracle check was run. No WIF-shaped string is printed;
any selected output is described only by length, counts, and classes.

Variants tested:

1. Map as a function on the 20 `O` positions: `f(i) = d_i`
   (digit = next index), plus invented-offset variants that cover
   indices 10–19, plus step variants `f(i) = i ± d_i (mod 20)`.
2. Map as a function on the 10 digit classes (successor transitions,
   frequencies, first/last occurrence, two-digit chunks mod 10/20).
3. Plain and mirrored repetition of a 20-selection block to 36/51/52.
4. Position-feedback walks on the grid: cumulative steps from the
   repeated grey digits, and true feedback where the landed pair's
   digit becomes the next step (exhaustive over all starts).

## Evidence

### 1. Raw map `f(i) = d_i` collapses immediately

- Digit frequencies: 0×2, 1×4, 2×3, 3×3, 4×2, 5×1, 6×1, 7×1, 9×3.
  **Digit 8 never occurs.** Image of `f` is only 9 values
  {0,1,2,3,4,5,6,7,9}; indices **8 and 10–19 are never reached** —
  after one chained step the entire second half of the `O` positions
  is dead, exactly the "digits only cover half" problem.
- Cycles: `(0 1)`, `(2)`, `(5 6 7)`. Only fixed point: **2**.
  Basins: `(0 1)` ← 14 of 20 starts, `(2)` ← {2,13,14},
  `(5 6 7)` ← {5,6,7}. Every orbit is periodic with period ≤ 3
  after at most a few steps.
- Restricting to the first half (`f` on 0–9, `f = [1,0,2,1,9,6,7,5,3,1]`)
  is no better: image size 8 (4 and 8 unreached), same three cycles,
  basins 6/1/3.
- Iterating the whole 20-digit block by composition
  (`d'[i] = d[d[i]]`): distinct digits shrink 9 → 7 → 6, and by
  iteration 2 the block is locked in a period-2 oscillation between
  two patterns differing in only 3 of 20 positions, each pattern
  dominated by 1×8, 0×6, 2×3. Chaining destroys information instead
  of extending it; a 36/51/52 output built this way is repeats of a
  near-constant block.

### 2. Covering indices 10–19 requires an invented offset — all variants still collapse

| Variant | Image size | Fixed points | Cycles | Basins |
|---|---|---|---|---|
| `d_i + 10` if `i < 10`, else `d_i` (half-swap) | 14/20 | none | `(3 11)`, `(4 19)` | 15 / 5 |
| `d_i + 10` if `i ≥ 10`, else `d_i` | 14/20 | 2 | `(0 1)`, `(2)`, `(5 6 7)`, `(12 19 14)` | 6 / 1 / 3 / 10 |
| `d_i + 10·(i mod 2)` (parity) | 15/20 | 2 | `(9 11 13 12)`, `(2)` | 14 / 6 |
| `(i + d_i) mod 20` (step forward) | 12/20 | 1, 16 | `(1)`, `(16)`, `(4 13 15)` | 5 / 7 / 8 |
| `(i − d_i) mod 20` (step back) | 14/20 | 1, 16 | `(1)`, `(16)`, `(6 19 15)` | 1 / 1 / 18 |

- No variant is a permutation; all are many-to-one with 2–4 attractors
  of period ≤ 4. A long chain therefore ends up cycling through at
  most 4 positions — it cannot yield 36+ independent selections.
- The second-half-offset variant never mixes halves (first half feeds
  its own cycles, second half feeds `(12 19 14)`), so "chaining" there
  is two independent half-maps.
- Step-variant fixed points 1 and 16 are exactly the two zero digits
  (`d_1 = d_16 = 0`) — trivial, not a designed signal.
- Nothing in the author hint picks an offset rule, so each variant is
  an extra free choice stacked on an already unspecified base pool.

### 3. Map on the 10 digit classes is not a function

- Successor transitions in `10219675314392290314` (no wrap):
  0→{2,3}, 1→{0,9,4}, 2→{1,2,9}, 3→{1,9}, 4→{3}, 5→{3}, 6→{7},
  7→{5}, 9→{6,2,0}, and 8 absent. Only 4, 5, 6, 7 have a unique
  successor; class-level chaining needs an arbitrary tie-break, and
  class 8 is undefined everywhere (first/last occurrence, successor).
- Frequency map `f(d) = count(d) = [2,4,3,3,2,1,1,1,0,3]` collapses
  all 10 classes onto the single fixed point 3.
- Two-digit chunks `10 21 96 75 31 43 92 29 03 14` mod 10 give
  `[0,1,6,5,1,3,2,9,3,4]`: cycles `(0)`, `(1)`, `(2 6)`, `(3 5)`,
  basins 1/2/2/5 — again attractor collapse, and mod-10 discards the
  tens digit (e.g. 96→6) for no stated reason. Mod 20 the chunks hit
  only 9 distinct indices {1,3,9,10,11,12,14,15,16}.

### 4. Plain / mirrored repetition: length arithmetic fights the mask

- Single-char selections: 36 = 20+16, 51 = 2·20+11, 52 = 2·20+12.
  Repetition forces position `i` = position `i+20` (16 such equalities
  at length 36; 31 at 51; 32 at 52). Mirrored repetition
  (block + reversed block) has the same repeat counts.
- The 36-char author mask places `9vw04` at offsets 6 and 31 — a
  repeat distance of **25**, not 20. A period-20 repetition is
  incompatible with that mask if the token placement is literal;
  25 is the grid's pairs-per-row, which points away from pure
  20-block repetition.
- Pair-sized selections (letter+digit per pick) give only even
  lengths: 36 = 18 pairs (map truncated before completion),
  52 = 26 pairs (20 + 6 of a second pass), and **51 is impossible**
  pair-aligned — it would need a split/dropped character.

### 5. Position-feedback walks on the grid

- **Cumulative walk** (repeat grey digits as steps over the 525 pairs,
  start at first `O` pair, index 7): selections reach pair 143 / 190 /
  193 at lengths 36 / 51 / 52, with 33 / 46 / 47 distinct positions.
  The repeats are exactly the zero digits (steps 2, 17, 22, 37, 42 in
  a 52-walk) causing immediate re-selection. Literal output would
  contain non-Base58 symbols (letters `O`/`I`: 1–2 occurrences;
  digit `0`: 2–4) — not a WIF alphabet without a further transform
  (the author's known contradictions mean this is a cost, not a
  disproof). Start point and direction are unspecified free choices.
- **True feedback** (landed pair's digit = next step): exhaustive over
  all 525 starts × 10 initial steps, **every** orbit collapses to a
  cycle of length 1 (max transient 37, mean ≈ 8.6). A landed digit 0
  is absorbing (step 0 = stay forever), and every start eventually
  lands on one. From the first `O` pair with initial step 1, collapse
  takes 5 steps; 47 of 52 steps are zero. This chaining is dead.
- **Zero→10 rescue** (step 0 read as 10): exhaustive result is a
  single 92-cycle attracting all starts (max transient 18), so
  36/51/52 distinct positions are attainable along it. But after the
  first step the grey digits no longer participate — the cycle is a
  property of the whole grid's digit pattern, not of the grey map —
  and the 0→10 convention, start point, and output alphabet are all
  invented. Not evidence for grey-map chaining.

## Candidates / hits

- Candidates generated: **0** (no variant is specified tightly enough
  by the hints to nominate one; no WIF-shaped string produced).
- Oracle checks: none. **Hits: 0.**

## Verdict

Chaining or repeating the grey map **by itself** does not work:
digit-as-index iteration collapses to period-≤3 attractors and kills
the second half of the `O` positions; every offset/step repair still
ends in 2–4 small attractors; digit-class chaining is not even a
function (and class 8 is missing); plain repetition contradicts the
mask's repeat distance 25; true position-feedback is absorbed by zero
digits from every start. The only non-collapsing walks either repeat
the digits as steps from an arbitrary start or stop using the grey
digits after step one. Length 36/51/52 is reachable arithmetically,
but only by repeating near-constant material — the map as stated
carries too little state to extend itself.

## Next

- Chaining needs **new state per pass**: e.g. change the pool between
  passes (mirror image, another colour class, rows vs columns) so
  pass 2 selects from different material, rather than iterating the
  same function on the same 20 positions.
- Or state must include position (a walk), with an author-grounded
  rule for zero steps and a defined start — otherwise the walk is
  underdetermined.
- Investigate the period-25 signal (mask token distance = pairs per
  row) against the 20-digit map: 20 grey digits + 5 token characters,
  or a 25-wide selection the grey digits index into, fits the mask
  geometry better than 20-block repetition.
- Any future chained candidate must first fix, from hint evidence:
  base pool, coverage of indices 10–19 / digit 8, zero handling, and
  output unit (char vs pair, given the 51-char parity problem).
