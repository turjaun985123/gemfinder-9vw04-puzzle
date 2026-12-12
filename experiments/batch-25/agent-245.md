# Agent 245 — Colour-assignment simulation (why M/G blue, N lavender, O grey?)

**Oracle candidates checked: 0. Hits: 0. NOT SOLVED.**
No key candidate is constructed in this seat. The CI script
`tools/ci/check_245_retro.py` generates colour assignments only
(selection sets, categorical features, full modular colourings, and
simulated partitions), prints family names and integer counts only,
and is capped at 20,000 generated assignments (planned ≤ 16,115;
the script asserts the cap and prints the actual total). **Not run
locally** (workspace law); all CI numbers below are pending
coordinator run. Counts labelled "hand" are exact combinatorics or
direct inspection of the public letters, re-asserted where the script
can do so against `data/grid.txt` (525 letters, period-26 cycle,
each special letter occurring 20 times).

## Verdict up front

1. **No tested hypothesis explains both halves** — which four letters
   are special *and* why they carry those colours — with any prior
   plausibility. The best-fitting composite is fitted, not sourced:
   selection = an alphabet run-3 plus an isolated extra
   (`MNO` + `G`, equivalently the phone-keypad group `MNO` + `G`),
   colour = alphabet position mod 3. It reproduces the observed
   partition exactly, but both ingredients were read off the answer,
   and §3 prices that post-hoc selection.
2. **Rainbow order is structurally dead as a full colouring.** A
   cyclic/banded rainbow colouring of 26 letters gives every colour
   class 3–4 letters at period 7, and in general cannot give class
   sizes 2/1/1 below period 14 — at which point it is no longer a
   rainbow. The palette itself (white/pink/blue/lavender/grey) is a
   pastel gradient, not a spectrum: no red, orange, yellow or green
   appears anywhere. CI enumerates consecutive-residue
   blue/lavender/grey colourings at every period 3–26 in four orders
   to close the general modular version.
3. **Base58 / WIF char classes explain at most `O`.** `O` is
   Base58-excluded and grey — consistent with grey marking the
   zero-lookalike (and with the 2026-12-11 hint that the grey numbers
   are a map). But `I` is equally Base58-excluded and is default,
   while `G`, `M`, `N` are all ordinary Base58/bech32 uppercase
   letters split across blue/blue/lavender. No Base58 segment,
   membership class or index residue with a colour-count rationale
   separates `M` from `N` while joining `G` to `M` (hand table, §2;
   CI checks index mod 2–13, where mod 5 is an exact but
   rationale-free fit — see the feature-mining warning in §3).
4. **Keyboard geometry fails the same way.** `M`/`N` are adjacent
   bottom-row right-hand letters with different colours; `G` is a
   left-hand home-row letter sharing `M`'s colour; `O` is top-row.
   Row, column, hand and finger classes all put the blue pair in
   different classes or merge differently-coloured letters. The one
   keyboard-adjacent structure that fits is the keypad group `MNO`
   — which is just the alphabet run again, since every keypad group
   is an alphabet interval.
5. **Against agent 239's two-block cycle, the colours look
   unremarkable.** `G` is the only special letter in the
   alphabetical block; `M`, `N`, `O` are all in the scrambled block,
   the blue pair straddles the blocks, and lavender/grey both sit in
   the scrambled block. Under a uniform random 22/2/1/1 partition
   that exact block pattern has probability 18,480/179,400 ≈ 10.3%
   (hand), and ≥3 of 4 specials landing in the 12-letter scrambled
   block has probability 3,575/14,950 ≈ 23.9% (hand). Neither needs
   a construction story; both follow automatically once the special
   set is `GMNO`, so they are not independent evidence for anything.
6. **Most parsimonious reading:** a manual/arbitrary highlight —
   `O` grey because the grey digits are functional (the map hint),
   `M`/`G` blue and `N` lavender as secondary marks or decoys in a
   pastel palette — with the alphabet-mod-3 colour phase either a
   deliberate cycling of three colours along the alphabet or a
   1-in-12 coincidence. Nothing here licenses using blue/lavender
   as key material beyond what earlier colour seats already tested.

## 1. Observed assignment (hand; script-asserted where possible)

Partition of the 26 letters: blue `{G,M}`, lavender `{N}`, grey
`{O}`, default the other 22 (white letter + pink digit; PUZZLE.md).
Each special letter occurs 20 times in the 525-letter grid
(525 = 20×26 + 5, the five extras being `T,U,V,W,Y`), so each
special colour carries exactly 20 letter–digit pairs.

| Letter | Colour | Alpha pos | Pos mod 3 | Cycle pos | 239 block | Keypad | QWERTY | Base58 |
|---|---|---:|---:|---:|---|---|---|---|
| G | blue | 7 | 1 | 24 | alphabetical | 4 (GHI) | home, left | in |
| M | blue | 13 | 1 | 10 | scrambled | 6 (MNO) | bottom, right | in |
| N | lavender | 14 | 2 | 17 | scrambled | 6 (MNO) | bottom, right | in |
| O | grey | 15 | 0 | 8 | scrambled | 6 (MNO) | top, right | **excluded** |

Two exact patterns are visible in this table, and they are the whole
puzzle of this seat:

- **Selection:** `M,N,O` are three alphabet-consecutive letters
  (also one keypad group), each a *different* colour, plus isolated
  `G` six positions before `M`.
- **Colour phase:** alphabet position mod 3 (equivalently mod 6)
  assigns `G,M` the same residue and `N`, `O` the other two — i.e.
  blue/lavender/grey is exactly the residue partition of the special
  set. In alphabet order the specials read blue, blue, lavender,
  grey; in cycle order grey (`O`), blue (`M`), lavender (`N`), blue
  (`G`) — scattered, with no two specials cycle-adjacent.

Null sizes (hand, printed exactly by CI): labelled partitions of
sizes 22/2/1/1 number C(26,2)·24·23 = **179,400**; special 4-sets
number C(26,4) = **14,950**.

## 2. Hypothesis families and evidence

CI enumerates each family below and prints `generated`, exact-match
counts, max overlap/matches, and the two-block metrics
(`scrambled_ge3`, `contains_run3`, `block_pattern`). Hand results
are stated where inspection settles them; everything else is a
decision rule in §4, not a claim.

### Selection: which four letters?

Six orders (alphabet, 239 cycle, QWERTY, Base58-uppercase completed
with `IO`, bech32 completed, English frequency), each with:
cyclic interval-4 sets (26), cyclic interval-3+extra sets (≤598
before dedup), arithmetic-progression-4 sets (≤650), and modular
residue sets mod 3–13 (88). Plus a categorical family: keypad
group+extra (184), keypad groups, QWERTY rows/columns/hands/fingers,
Base58/bech32 membership and exclusion sets, rainbow initials
`ROYGBIV`, colour-name initials, vowels, roman numerals, one-letter
element symbols, compressed-WIF first letters `KL`, token letters
`VW`.

| Hypothesis | Hand evidence |
|---|---|
| Alphabet interval-4 | Best overlap 3/4 (`LMNO` or `MNOP`); no interval is `{G,M,N,O}` |
| Alphabet interval-3 + extra | **Exact, uniquely**: `MNO`+`G` is the only representation; 572 distinct cyclic sets in the family, 506 of them linear run-3 + isolated extra |
| Keypad group + extra | **Exact**: `MNO`+`G`; family 184 sets — but every keypad group is an alphabet interval, so this is a sub-family of the row above, not independent support. Why the extra is `G` (start of group `GHI`? first letter of the author name?) is unexplained by the family |
| Interval/AP/mod in cycle, QWERTY, Base58, bech32, frequency orders | No three specials are consecutive in any of these orders (max interval-4 overlap 2, frequency/bech32 1 — hand); AP-4 and residue-set exactness is for CI to print, with family sizes as the penalty |
| Rainbow initials `ROYGBIV` | Overlap 2/4 (`G`,`O`), size 7; `M`,`N` are not rainbow initials |
| Base58-excluded `{I,O}` | Overlap 1/4 (`O`); `I` default kills pure exclusion |
| Base58/bech32-included | Overlap 3/4 (`G`,`M`,`N`) at sizes 24/23 — vacuous |
| Keyboard row/hand/finger | Bottom row overlap 2 (`M`,`N`), right hand 3 (`M`,`N`,`O`, size 11), home row 1 (`G`); no class is the special set |
| WIF classes (`KL` first char, token `VW`) | Overlap 0/4 |

### Colour given the set: what feature partitions {{G,M},{N},{O}}?

CI tests ~86 categorical features: position mod 2–13 in five orders,
Base58 index mod 2–13 (`O`/`I` as sentinel categories), keypad
digit, QWERTY row/column/hand/finger, Scrabble score, Morse length,
NATO-word length, Base58/bech32 membership, vowel, prime alphabet
position, two-block membership. A feature is "exact" if `G` and `M`
share a value that neither `N` nor `O` takes, with `N` ≠ `O`.

Hand-verified exact features include alphabet pos mod 3 and mod 6 —
and also Base58-completed pos mod 5, Base58 index mod 5, frequency
pos mod 7, QWERTY pos mod 11, and NATO-word length
(`GOLF`/`MIKE` both 4, `NOVEMBER` 8, `OSCAR` 5). That list is the warning: with 86
features, exact fits are cheap, and only mod 3 has a rationale
(three special colours, cycled along the alphabet; a run-3 then
automatically holds one of each colour and the extra letter
duplicates one). Mod 5/7/11 explain nothing and predict nothing.
Hand failures: keypad digit (`M`=`N`=`O`=6, three colours), QWERTY
row/hand/finger (blue pair split), Scrabble (`N`=`O`=1), Base58 and
bech32 membership (`G`=`M`=`N`, only `O` separated — the one
feature that does single out grey), vowel (only `O`), prime
position (`G`,`M` prime but `N`,`O` both composite), two-block
membership (`M`=`N`=`O` scrambled).

### Full colourings: rainbow / modular

CI: blue/lavender/grey as three consecutive residues mod p
(p = 3–26, both directions) in alphabet, cycle, QWERTY and
Base58-completed orders — 696 colourings per order. Hand: exact is
impossible in alphabet order at any period (`G`/`M` share a residue
only when p divides 6, where classes have 4–5 letters, not 2/1/1),
and period 7 (the only rainbow period) gives class sizes 4,4,4,4,4,
3,3 in every order. `size_pattern_211` in the CI output counts how
many colourings even reach sizes 2/1/1 (only p ≥ 14); `exact`
should be 0 everywhere, and §4 says what a nonzero would mean.

### Simulations (CI, fixed seeds)

| Simulation | Trials | What it prices |
|---|---:|---|
| Uniform random 22/2/1/1 partition | 2,000 | Null: run-3 in the special set (hand p = 529/14,950 ≈ 3.5%), ≥3 in scrambled block (23.9%), both, the observed block pattern (10.3%), matches ≥24 |
| Interval-3 + isolated extra, colour = alpha mod 3 | 1,000 | The fitted composite: exact with hand p = 1/506 per trial (≈2 hits expected in 1,000) — it *can* generate the answer, by construction |
| Keypad group + extra, random colouring | 1,000 | Hand p(exact) = 1/(184·12) ≈ 0.045% |
| 3 from scrambled + 1 from alphabetical block, random colouring | 1,000 | Hand p(exact) = 1/(3,080·12) ≈ 0.0027% — the two-block split alone explains almost nothing |

## 3. Pricing the post-hoc fit

The composite "run-3 + extra, coloured mod 3" looks striking until
its family size is charged. Uniform over the cyclic interval-3+extra
family (572 sets) × 12 colour assignments = 6,864 partitions, the
observed partition has probability 1/6,864 against 1/179,400 under
the uniform null — a Bayes factor of only ~26 for that family, before
charging for having chosen this family (and the mod-3 feature, and
the residue→colour mapping) after seeing the answer, out of the
dozens of families/features in §2. The keypad sub-family (184×12 =
2,208 partitions) gives a factor of ~81, but "keypad group" was
noticed *because* `MNO` is one; the same set is simultaneously an
alphabet run, and `G` remains an unexplained extra under both
readings. Separately: P(special set contains a run-3 + isolated
extra) = 506/14,950 ≈ 3.4% and P(colouring matches the mod-3
residue partition | set) = 1/12 ≈ 8.3% under random colouring —
unusual, not damning, and exactly the kind of joint pattern a
manual highlight can produce by accident or by a private aesthetic
rule (cycle three pastel colours along the alphabet for the letters
you mark).

## 4. Decision rules for the coordinator

- **`rainbow_mod_* exact ≥ 1`** would be a genuine surprise against
  the hand argument; reproduce it from the family parameters before
  believing it (period ≥ 14 would make it a modular colouring, not
  a rainbow, whatever the family name).
- **Selection `exact_set ≥ 1`** is expected only in
  `interval3_extra_alpha` and `categorical_sets` (the keypad
  representation of the same set). An exact in any other order's
  AP/mod/interval family is a new fitted family of the printed size
  — quote it with its `generated` count, never as provenance.
- **Feature exactness** is expected for at least the seven hand-listed
  features. The count `exact_special_partition` over ~86 features is
  the multiple-comparisons denominator for the mod-3 story; do not
  quote mod 3 without it.
- **Simulation reading:** compare `run3`, `scrambled_ge3`,
  `run3_and_scrambled_ge3` and `block_pattern` rates in
  `sim_random_partition` against the hand probabilities in §2
  (agreement validates the simulator, nothing more), and the fitted
  family's exact rate against 1/506. No simulation outcome here can
  promote the fitted composite to a construction claim; that would
  need a sourced reason for `G` or for marking `MNO`.
- No outcome of this seat changes any digit-stream verdict: the
  colour partition is fixed public data either way. Its only
  downstream value is negative — blue/lavender have no demonstrated
  assignment rule, so proposals that treat them as encoding a
  Base58/keyboard/rainbow class start from a refuted premise, while
  grey `O` remains the one colour with both a semantic story
  (Base58-excluded zero-lookalike) and the author's map hint.

## 5. What remains open

1. **Why `G`?** First letter of the author name / "Gemfinder",
   start of keypad group `GHI`, 7th letter, prime position — all
   post-hoc, none tested here beyond family membership. A sourced
   hint naming any of these would reprice §3 immediately.
2. **Why mark `MNO` at all?** If the grey `O` digits are the map,
   `M`/`N` may be decoys, a second/third map, or simply the
   neighbours the author coloured to make `O` less obvious — the
   run-3 shape is consistent with camouflage as well as with
   encoding, and this seat cannot separate those.
3. Colour values themselves (exact RGB of blue/lavender/grey/pink)
   are not in `data/grid.txt` and were not tested; a palette-level
   rule (e.g. hue steps) would need pixel data and is a different
   seat.

## Candidates / hits

Oracle candidates checked: 0. Assignments generated in CI: ≤ 16,115
planned under the 20,000 cap (actual count printed by CI). Hits: 0.
Puzzle NOT SOLVED. CI verdict pending coordinator.
