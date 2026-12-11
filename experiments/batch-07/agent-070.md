# Agent 070 — Repeated `9vwo4` in map outputs: which families can, and the filter

**Candidates checked: 0. Hits: 0. NOT SOLVED.** No oracle check, build,
or test was run in this seat; this is structural classification +
null arithmetic + a pre-registered filter for a CI batch-08 seat.
Inputs: `PUZZLE.md`, agent 017 (token-twice maths), agent 060
(stage/gates/multiplicity scheme, core N=155,520, extended
N=3,763,200, family cap total 18,000), `data/grid.txt`
(21×50, alternating letter/digit, letters in one fixed 26-cycle).

## Hypothesis

"Token twice" is only a usable filter if it is split by extraction
family. The repaired token `9vwo4` (agent 017/060: literal `9vw04`
has probability exactly 0 in a WIF, `0` ∉ Base58) has type signature
**D L L L D** (digit, letter, letter, letter, digit). Most raw grid
extractions cannot produce that signature at all; the families that
can have a per-window null probability ~370× larger than the
uniform-Base58 figure, which makes one occurrence chance-level at
core sweep size while two *independent* occurrences remain decisive.
A second copy produced by tiling/mirroring/repeating the first is
not a second occurrence evidentially and must be downgraded.

## Method

1. Classify each extraction family by the type sequence it can emit
   (D = digit slot, L = letter slot) and by its value constraints
   (letter cycle, selector correlation, multiset). A family **can**
   contain `9vwo4` twice only if: length ≥ 10; the signature
   `DLLLD` is realisable at ≥ 2 non-overlapping windows; every token
   char is in the emitted alphabet after the *pre-declared* repair;
   and the values `9,v,w,o,4` are jointly realisable at both windows
   under the family's constraints.
2. Null per family, conditioned on the realised type sequence
   (which is fixed by the mechanism, before values are looked at):
   - `W_e` = number of windows whose type signature is `DLLLD`
     (eligible windows); `Q` = number of non-overlapping eligible
     window pairs (token chars are all distinct, so overlapping
     occurrences are impossible; `Q ≤ C(W_e,2)`, with equality when
     eligible windows are spaced ≥ 5 apart, and `Q = 946` when all
     48 starts of a 52-char string are eligible).
   - Type-constrained window (values uniform digit 1/10, letter
     1/26, case folded): `p_w = (1/10)(1/26)^3(1/10)
     = 1/1,757,600 = 5.69e-7` (20.75 bits).
   - Expected T1 occurrences per candidate `λ1 = W_e · p_w`;
     P(T2) ≤ `Q · p_w^2` (union bound; triple correction negligible).
   - Uniform-Base58 window (hash/scalar-encoded lane):
     `p_w = 58^-5 = 1.52e-9`; agent 017's exact T1/T2 figures.
   - Literal-form window `9VW04` before `0->o` repair (signature
     `DLLDD`): `p_w = (1/10)(1/26)^2(1/10)(1/10) = 1.48e-6`
     (19.37 bits) — *easier* than the letter-`o` form, because a
     digit `0` (1/10) is likelier than a letter `O` (1/26).
3. Decisiveness per agent 060: quote net bits
   `= emergence_bits − log2(N_variants_tried)`, equivalently expected
   false count `E = N · P`. This seat's thresholds: **decisive**
   `E < 0.01` (net > 6.6 bits), **suggestive** `0.01 ≤ E < 1`,
   **chance** `E ≥ 1`. `N` counts every variant actually generated
   across all families, repairs, case schemes, and token forms
   searched (union bound: sum the `E`s); controls are labelled and
   reported separately, per agent 060 §7.

## Evidence

### 1. Which families can contain `9vwo4` twice

| Family | Can T1? | Can T2? | Why |
|---|---|---|---|
| Raw alternating stream: contiguous read, reverse, pair-take (`LD LD…`), reversed-pair-take (`DL DL…`), colour-selected pairs, fixed skip cipher (any N: even N = one type only, odd N = alternating) | **No** | No | Max same-type run = 1; signature needs `LLL`. Case-fold and `0/O->o` repair do not change slot types. |
| Mirror-append of an alternating fragment | No | No | Junction creates at most a run of 2. Mirror also reverses a token to `4owv9`, not a second copy. |
| Letters-only, contiguous in grid cycle | No (full token) | No | No digits. Even the trigram `vwo` is impossible: cycle order is `…U V W Y…` and `…R O B…`, so `VW` is followed by `Y` forward and `V` is followed by `U` in reverse; `W`,`O` are never adjacent. |
| Digits-only | No | No | No letters. |
| Letters-only / digits-only, map-selected (grey indices pick non-contiguous cells) | Trigram/digit-pair only | Trigram twice: yes | Selection breaks cycle adjacency, so `vwo` can be picked; full token still needs digits from elsewhere (= interleave). Trigram-twice is weak evidence (§2). |
| Deinterleaved blocks, one boundary (`L…L D…D` or `D…D L…L`) | **No** | No | `DLLLD` needs two type boundaries (D→L and L→D); one boundary gives at most `LLLDD`/`DDLLL` windows. |
| Alternating blocks `D…D L…L D…D` (e.g. row digits / row letters / next row digits) | Yes, boundary windows only | Only if ≥ 2 such block triples | Eligible windows are pinned to block edges: last digit = `9`, first 3 letters = `vwo`, first digit of next block = `4`. `W_e` = number of block triples (often 1 ⇒ T2 impossible). |
| Fixed interleave template (period p) | Iff cyclic type sequence contains `DLLLD` | Yes if ≥ 2 eligible windows fit | `LLLD`, `DLLL`, `LLLDD`, `DLLDD`(literal form) qualify; `LD`, `LLD`, `DDL`, `LLDD` do not (for `9vwo4`). Eligible windows are spaced by the period, so `Q = C(W_e,2)`; e.g. period-5 `DLLLD` in 52 chars gives `W_e ≈ 10`. |
| Variable interleave / variable-skip walk / spatial walk / coordinate picks / map picks with per-pick type choice | Yes | Yes | Type is set by step parity / column parity / pick choice; `DLLLD` needs step parities odd,even,even,odd (variable skip) or equivalent. `W_e` must be counted from the realised type sequence *before* values are inspected. |
| Pair-collapse, selector type (emit letter or digit of each pair, choice by colour/digit/parity rule) | Iff selector can emit `D L L L D` | Yes, same condition twice | **Value–selector correlation can forbid or boost the token**: e.g. "emit digit iff digit even" makes leading `9` impossible; "emit digit iff digit ∈ {9,4}" inflates `p_w`. Conditional `p_w` must be computed per selector, not assumed 1/10·1/26. |
| Pair-collapse, arithmetic (pair → one Base58 char, e.g. `(letter·10+digit) mod 58`) | Yes | Yes | Near-uniform Base58 null: preimage counts 5/260 vs 4/260 give `p_w = (5/260)^2(4/260)^3 = 1.35e-9` for this token under that mapping, vs `58^-5 = 1.52e-9`. Recompute preimages for the actual mapping. |
| Sort of a selected multiset (single block) | **No** | No | Sorted order is digits-then-letters (or reverse); `DLLLD` returns to a digit after letters. Tiling a sorted block does not fix the letter order (`ovw`, not `vwo`). |
| Arbitrary permutation (map order) of a selected multiset | Yes | Yes, iff multiset holds each of `9,v,w,o,4` ≥ 2× | Necessary condition is exactly agent 017's C≥ event on the source multiset. A permutation rule chosen *because* it places the token is construction, scored 0 (agent 060 §4). |
| Case-mapped variants | Case alone: no | No | Grid has no lowercase; folding `V,W,O -> v,w,o` changes no slot type, so alternation still forbids the token. Case only matters combined with an interleave/selector family. A selective case scheme (lowercase only some letters/positions) can forbid the token if `v`, `w`, or `o` is outside the lowercase set; a case pattern chosen post hoc to match is repair-shopping — each case scheme is a counted variant. If case were a free random bit per letter, `p_w = (1/10)(1/52)^3(1/10) = 7.11e-8`. |
| Hash / scalar lane (stage `S`/`H`, WIF encoded from scalar) | Yes | Yes | Uniform-Base58 null (agent 017). Refinement: in a valid compressed WIF start 0 is `K`/`L`, so eligible starts are 1–47 (`Q = 903` not 946); tables below keep agent 017's convention, a < 5% difference. |
| Tiling / repeating a fragment that contains the token once; chained map re-picking the same cells | Yes | **Apparent only** | Second copy is deterministic given the first: P(T2) = P(token in fragment), not `p_w^2`. Downgrade to T1-fragment evidence; flag `token_tiled`. Same for any two occurrences sharing source cells or linked by mirror/repeat construction. |

Two cross-cutting rules:

- **Form union.** Searching both `9vwo4` (letter-`o`, `DLLLD`) and
  `9VW04`→repair (digit-`0`, `DLLDD`) searches two events with
  different `p_w` and different qualifying templates (`LLDD`-type
  templates qualify for neither; `DLLDD` qualifies only for the
  literal form). Pre-declare the form(s); if both, sum expected
  counts. Picking the form after seeing the output doubles the
  effective `N` silently.
- **Provenance.** Two occurrences count as T2-independent
  (**T2-ind**) only if their source cells / derivation inputs are
  disjoint and not linked by tiling, mirroring, repetition, or a
  shared selection. Otherwise the event is T1 (or T1-fragment) for
  scoring, however many copies are printed.

### 2. Expected counts under the null (52-char output unless stated)

Per candidate: type-constrained `W_e=48`: `λ1 = 2.73e-5`,
P(T2) ≤ `3.06e-10` (31.6 bits). Type-constrained period-5 template
`W_e=10, Q=45`: `λ1 = 5.69e-6`, P(T2) ≤ `1.46e-11` (37.6 bits).
Literal form `W_e=48`: `λ1 = 7.10e-5`, P(T2) ≤ `2.07e-9`
(28.9 bits). Uniform Base58: `λ1 = 7.31e-8`, P(T2) = `2.20e-15`
(48.7 bits, agent 017). Letters-only trigram `vwo` (`W_e=50`,
`p_w = 26^-3`): `λ1 = 2.84e-3`, P(twice) ≤ `3.65e-6` (18.1 bits).

Expected false counts across a sweep (`E[T1]` = expected
occurrences, `E[T2]` = expected candidates with ≥ 2):

| Null family | N=18,000 T1 / T2 | N=155,520 (core) T1 / T2 | N=3,763,200 (ext.) T1 / T2 |
|---|---|---|---|
| Uniform Base58 (hash/scalar, pair-arithmetic) | 0.0013 / 4.0e-11 | 0.011 / 3.4e-10 | 0.28 / 8.3e-9 |
| Type-constrained, `W_e=48` (variable interleave/selector) | 0.49 / 5.5e-6 | **4.25** / 4.8e-5 | **103** / 0.0012 |
| Type-constrained, `W_e=10` (period-5 template) | 0.10 / 2.6e-7 | 0.88 / 2.3e-6 | 21 / 5.5e-5 |
| Literal form `9VW04`, `W_e=48` | 1.28 / 3.7e-5 | 11.0 / 3.2e-4 | 267 / 0.0078 |
| Letters-only trigram `vwo` twice | 51 / 0.066 | 442 / 0.57 | 10,700 / 13.7 |

Reading against agent 060's multiplicity accounting:

- **T1 in any type-constrained family is chance at core size**
  (net bits −2.1 at `W_e=48`, +0.2 at `W_e=10`) and meaningless at
  extended size. This is the main correction to a naive reading of
  agent 060's tier table, whose T1 row (23.7 bits, net +6.4) is the
  uniform-Base58 null and applies only to the hash/scalar and
  pair-arithmetic lanes. A single `9vwo4` in a map/interleave output
  promotes nothing.
- **T2-ind is decisive in every family that can produce it**, at
  all three sweep sizes: worst case literal-form `W_e=48` at
  extended size still has `E = 0.0078` (net +7.0 bits);
  type-constrained `W_e=48` has net +14.4 bits at core, +9.8 at
  extended. Break-even sweep sizes: type-constrained `W_e=48` T2
  reaches `E=0.01` only at N ≈ 3.3e7 and `E=1` at N ≈ 3.3e9 —
  far beyond any pre-registered sweep here. T1 break-even
  (`E=1`) is N ≈ 36,600 at `W_e=48`, i.e. inside the core sweep.
- **Trigram-twice (`vwo` ×2, letters-only) is not decisive**:
  `E = 0.57` at core size, 13.7 at extended. It must never be
  reported as "token twice".
- Shorter fragments scale by `W_e`/`Q`, not by length directly:
  e.g. a 20-char type-constrained output (`W_e=16`, `Q=66`) has
  `λ1 = 9.10e-6`, P(T2) ≤ `2.14e-11`; a 36-char mask-length output
  (`W_e=32`, `Q=378`) has P(T2) ≤ `1.22e-10`. T2-ind in a fragment
  is still decisive at core size; T1 still is not
  (`E[T1] = 1.4`–`2.8` at core).
- Caveat on independence: `p_w` assumes digit and letter values
  independent of each other and of the type sequence. In the grid,
  letters are a fixed cycle and digits may correlate with the
  paired letter, colour, or selector state. Where that correlation
  is not modelled analytically, the analytic `E` is a bound to be
  checked against controls (§3, step 5), not a substitute for them.

### 3. Pre-registered filter for CI batch 08

Implement exactly this; amend in writing before generating anything
outside it. Inherits agent 060's caps (≤ 2,000 generated strings per
family, ≤ 18,000 total family outputs; core sweep 155,520
shape-scored; extended 3,763,200 shape-only; oracle cap 20,000).
This filter ranks/prioritises; it does not veto oracle checks
within budget (the token reading may be wrong, agent 060 §7).

1. **Declare per family, before generation:** stage (`L/F/S/H`),
   family from §1 table, token form(s) searched (`9vwo4` and/or
   literal `9VW04`→repair), case scheme, repair scheme, selector /
   interleave template / walk rule, length completion (tiling
   flagged), and the null model (`p_w` derivation, including
   selector-conditional or pair-arithmetic preimage counts).
   Families marked "No" in §1 are excluded from token scoring
   entirely — a claimed token there indicates a bug or an
   undeclared transform, and halts that family's run for review.
2. **Per candidate, log:** parameter tuple, stage, family, length,
   realised type sequence, `W_e`, `Q`, construction flags
   (`token_inserted`, `token_tiled`, `checksum_constructed`,
   `prefix_forced`), source-cell provenance IDs per output
   position, SHA256(candidate); candidate strings never committed,
   gate-passers masked first/last 4 chars (agent 060 §7).
   `W_e`/`Q` are computed from the type sequence alone, before
   value matching.
3. **Occurrence counting:** count non-overlapping occurrences of
   the declared form(s). Classify the best event as:
   `T2-ind` (≥ 2 occurrences, pairwise disjoint provenance, no
   tiling/mirror/repeat link), `T2-linked` (≥ 2 printed copies but
   linked/shared provenance → score as T1-fragment), `T1`,
   `trigram2` (letters-only `vwo` ×2; never merged with T2), or
   none. Highest tier only; never add tier bits (agent 060 §3).
4. **Scoring:** `E_family = N_generated_family · P(event)` with
   `P` from §2 formulas using the candidate's own `W_e`/`Q`
   (conservatively, the family's maximum `Q` if it varies);
   `E_total` = sum over families, forms, case and repair schemes.
   Report net bits `= −log2(E_total)` for the best event.
   Promotion: `T2-ind` with `E_total < 0.01` = decisive lead,
   oracle-check first; `0.01 ≤ E_total < 1` = suggestive, check
   within budget after decisive; `E_total ≥ 1` = chance, no
   promotion on token evidence. `T1`/`trigram2`/`T2-linked` never
   promote a family on their own at core-or-larger `N`; they only
   order candidates inside the oracle budget.
5. **Controls:** every family also runs agent 060's controls
   (N/M/G digit sequences, grey digits shuffled under a fixed
   recorded seed) *preserving type sequence, `W_e`, length, and
   tiling structure*, plus a letter-stream/digit-stream
   decorrelation control (shuffle one stream against the other) to
   expose grid value correlation. If controls produce T2-ind (or
   T1 at a rate ≫ analytic `λ1`), the analytic null is wrong for
   that family: replace `E` with the control-calibrated rate and
   re-score before any claim. A T2-ind in a control is evidence
   about the null, not a candidate.
6. **Reporting:** per family and total — generated / deduped /
   oracle-checked counts, `W_e`/`Q` ranges, counts per event class
   vs analytic `E` and vs controls, net bits of best event, hits
   0 or hit-boolean only. On a hit: stop, report to owner
   privately, never print/commit the WIF. Truncation at any cap is
   reported explicitly; silent expansion invalidates the
   multiplicity accounting. CI is the only judge; nothing here was
   run locally.

## Candidates checked

0. No candidate was constructed, scored, or oracle-checked in this
seat; §3 is a design for a CI batch-08 seat.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Repeated `9vwo4` is a sharp filter only after three corrections to
the naive reading. (1) Structurally, raw alternating, fixed-skip,
pair-take, single-boundary block, sorted, letters-only-contiguous,
and case-fold-only families **cannot** contain it even once; only
variable interleave/skip/walk/coordinate/map picks, qualifying
fixed templates (`LLLD`-type), selector or arithmetic pair-collapse,
arbitrary permutation of a token-rich multiset, multi-boundary
blocks, and the hash/scalar lane can contain it twice. (2)
Statistically, in type-constrained families one occurrence is
expected ~4 times per core sweep by chance (net −2.1 bits) — the
23.7-bit T1 figure from the uniform-Base58 null does not transfer —
while two independent occurrences remain decisive at every
pre-registered sweep size (worst-case `E = 0.0078`, extended,
literal form). (3) Copies manufactured by tiling/mirroring/
repetition, and letters-only `vwo` twice (`E = 0.57` at core), are
not T2 evidence. With provenance-aware counting and the §3
pre-registration, a T2-ind in batch 08 would be a genuine lead;
anything less is chance until controls say otherwise.

## Next

- CI batch-08 seat: implement §3 exactly as pre-registered
  (family/form/case/repair declaration, `W_e`/`Q` from type
  sequence, provenance-disjoint T2-ind, control-calibrated nulls,
  inherited caps and masked reporting).
- Map-mechanism seats: state which §1 family your mechanism is and
  its `W_e`/`Q`; a mechanism in a "cannot" family needs a declared
  extra stage (interleave, selector, hash) before token evidence
  is even possible — do not report trigram or tiled copies as
  token-twice.
- If batch 08 produces T2-ind with `E_total < 0.01` and clean
  controls, that family is the lead; if controls also produce it,
  the null model for that family is the finding.
