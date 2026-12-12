# Agent 289 — Algebraic MITM variants (split-scalar): negation tiling halves the giant side; every other split is bounded or non-tiling

**Candidates checked: 0 real. Hits: 0. NOT SOLVED** (280 agents ran
before batch 29, hits 0; MITM fragment design ready per batch 21,
grand union F = 169 clean 36-char extracts, placements p = 2..9,
measure M ≈ 2^45.113 per fragment-placement, seats 201/204/210).
Script: `tools/ci/check_289_alg.py`, pure stdlib, synthetic only,
cap 20,000 synthetic checks, counts/hits only, not run locally —
CI is the judge. No author contact, no shared-file edits.

## Verdict up front

One variant genuinely beats the seat-201/204 rectangle tiling, and
it is already half-built into it: **negation-symmetric tiling**.
The x-only baby lookup matches Q = ±b·G, so one giant centre c
covers **both** c+B and c−B; seats 201/204 tile only the + branch
and treat the − branch as a free relation check. Pairing blocks
diagonally through one centre (§1) covers the same rectangle with
≈½ the giant centres at the same baby size: giant side
2^31.514 → ≈2^30.5–30.6 group ops over the whole F = 169 ×
8-placement union at baby m = 2^24, and the memory-optimum total
2^30.257 → 2^29.757 (a √2 saving, baby m* = 2^25.76). Everything
else in the split-scalar zoo is either ruled out by a counting
bound (§2), fails to tile the rectangle (§3: GLV endomorphism,
index splits, lattice/HNP, checksum algebra), or trades memory
for time the wrong way for this run (§4: kangaroo/DP, rainbow/
Hellman, Schroeppel–Shamir/Wagner, two-fragment meets). No variant
changes the fuel problem: no fragment is known true, and a null
from the amended solver closes exactly the same declared union,
just at half the giant cost.

## 1. Negation-symmetric (diagonal-pair) tiling — the improvement

Rectangle per fragment-placement (seats 190/201/204):
S = a + {iD + j : i < B, j < W}, BW ≈ M = 2^45.113, D > W.
Choose block sizes U ≤ B, V ≤ W and the **inclusive-grid** baby set

```
B_baby = {i0·D + j0 : 0 ≤ i0 ≤ U, 0 ≤ j0 ≤ V},   |B_baby| = (U+1)(V+1) ≈ m
```

stored x-only, shared over all F fragments at the placement
exactly as in seat 201. Giant centres (in (i, j) coordinates)
pair a south-west block with the diagonally adjacent north-east
block through one centre:

- main centres c = ((2s+1)U, (β+1)V): the minus branch c − B_baby
  covers i ∈ [2sU, (2s+1)U], j ∈ [βV, (β+1)V] ⊇ SW block (2s, β);
  the plus branch c + B_baby covers i ∈ [(2s+1)U, (2s+2)U],
  j ∈ [(β+1)V, (β+2)V] ⊇ NE block (2s+1, β+1). The inclusive
  baby boundary (i0 = U, j0 = V rows, costing the (1+1/U)(1+1/V)
  baby factor) is exactly what makes the reflected block land on
  the grid instead of shifted by one row/column — with the
  seat-201 half-open baby set the minus branch misses the SW
  block's left column and bottom row, and covering those lines
  with extra centres costs back the whole saving.
- top-row even blocks: centre ((2s+1)U, CV) (C = W/V block rows),
  minus branch only; bottom-row odd blocks: centre ((2s+1)U, 0),
  plus branch only.

Centre count = (A/2)(C−1) + A/2 + A/2 = (A/2)(C+1) for A = B/U
block columns, vs AC blocks unpaired: ratio **½(1 + 1/C)**, plus
O(1/A) edge terms when A or C is odd/small (partial blocks are
included whole and filtered, as in seat 201). Reconstruction is
unchanged in form — x-match gives k = a + c ± b, both signs
range-checked against the rectangle (offset o = iD + j, j < W,
i < B; D > W makes the representation unique) and full-WIF
filtered — with one protocol change: **the minus branch is now
in-rectangle for half the blocks**, so "minus ⇒ relation hit"
(seats 201/202 wording) must become "verified and in-rectangle ⇒
HIT; verified and out-of-rectangle ⇒ RELATION_HIT", decided by
the range check, not the sign. Nothing is discarded either way.

**Pricing** (F = 169, 8 placements, M = 2^45.113; script leg E
asserts the exponents):

| Regime | Seat 201/204 | Negation tiling |
|---|---:|---:|
| Giant, baby m = 2^24, all placements | 2^31.514 | 2^30.514 × edge factor |
| Total at memory optimum | 2^30.257 (m* = 2^26.26) | **2^29.757** (m* = 2^25.76) |

Edge factor: choose V small (V = 4 where W allows) so C = W/V is
large — p = 8 (W ≈ 116): C = 29, ratio 0.517; p = 2..7: C huge,
ratio ≈ 0.5 (there U is capped by B instead: p = 2, B ≈ 2^3.1,
take U ≈ 8, V ≈ m/8, baby factor 1.125). Only p = 9 (W ≈ 2,
V = 1, C = 2, ratio 0.75) is materially off ½, and it is one of
eight placements: blended giant ≈ 2^30.60 at m = 2^24. Baby
builds (8 × ~1.25 × 2^24 ≈ 2^27.3) remain negligible beside the
giant side. Giant enumeration stays incremental (centre steps
+V in β, wrap step in s; top/bottom rows are two extra streams
per fragment), baby table, batch inversion, truncated-x keys and
checkpointing are untouched from seats 203/204/209. This is a
drop-in amendment to the frozen owner-PC spec (seat 210), not a
new solver: same inputs, same null meaning, half the lookups.

Why this is the ceiling for sign tricks: negation is the only
nontrivial automorphism of secp256k1 that preserves the rectangle
(reflection of an AP grid is an AP grid). §3 shows the GLV
automorphism does not.

## 2. Counting bound: no split-scalar variant beats √M per fragment

Any MITM whose baby set A (shared, |A| ≤ m) and per-fragment
giant sets G_f cover S_f via a_f + G_f + (A ∪ −A) ⊇ S_f needs
|A ∪ −A| · Σ|G_f| ≥ Σ|S_f| up to the negligible boundary overlap
between distinct fragments at one placement (free-checksum
supersets for different fragment values overlap only in a
chk-width boundary layer). Hence Σ|G_f| ≳ FM/(2m) and total
≳ m + FM/(2m) ≥ √(2FM) per placement — negation tiling meets
this bound up to the (1+1/C) edge factor, so **it is optimal
among all cover-by-translates schemes**, not just among rectangle
tilings. Corollaries, each a named variant closed:

- **Radix split** k = x + R·y (any R): S is sparse in [0, n)
  (density M/n), so x/y ranges covering S have product ≫ M
  unless the split is the adapted mixed radix (i, j) itself.
  The rectangle coordinates are the split; there is no better
  linear reparameterisation k = a + u·s + v·t, since coverage
  needs |s-range|·|t-range| ≥ M and cost is the sum.
- **Index split** t = t0 + m·t1 over an enumeration φ(t) = iD + j:
  collision needs φ(t) = φ(t0) + φ(m·t1), false for the nonlinear
  φ. Additivity on the split is exactly the rectangle structure.
- **3+-way splits / representation technique**: grouping four
  components 2+2 is the existing (i0, j0)/(i1, j1) split;
  representation gains need subset-sum density structure S does
  not have, and the bound above caps any grouping at √(2FM).
- **Multi-placement baby sharing**: D_p differs by 58× per step;
  a universal baby set is the disjoint union of the per-placement
  sets (same total build), and union measure Σ|S_f,p| ≈ 2^55.5
  with negligible overlaps, so no cross-placement amortization
  exists beyond the per-placement shared baby already counted.

## 3. Automorphisms and algebra that do not tile

- **GLV endomorphism** ψ(x, y) = (βx, y), ψ(P) = λP: canonical-x
  lookup would match Q = ±λ^e·b·G (e = 0, 1, 2), giving coverage
  a + c + {±λ^e b}. But λ·B_baby (mod n) is a scattered set, not
  a rectangle translate: λ multiplication does not preserve the
  AP grid {iD + j}, and the intersection of λ·B_baby with any
  block-sized translate has expected size m²/n ≈ 0. The counting
  bound's factor-6 hope is therefore unrealisable by tiling;
  script leg D illustrates ψ mapping baby points off the
  small-offset point set. Quotient-space Pollard rho/kangaroo
  (walk on ±ψ equivalence classes, tracked coefficients) is the
  only route that uses GLV, and it loses the two things this run
  relies on: interval/rectangle distance control (λ scrambles
  position in S) and baby sharing across F = 169 fragments
  (each fragment is a separate wild target). Not priced as
  available; a research lane only if the union ever grows to
  where √6 on a single fragment beats sharing, which F = 169
  already forecloses.
- **Small-scalar multiplication** c·P (|c| > 1): x(cP) is not a
  cheap function of x(P) (division polynomials), so per-giant
  cost eats any coverage gain. Negation (c = −1) is the unique
  free case — §1.
- **GLV decomposition of the unknown** k = k1 + λk2,
  |k1|, |k2| ≈ 2^128: the fragment constraint becomes a skewed
  strip in (k1, k2); the pairs satisfying it number M, and §2
  bounds any baby/giant split of them below by √(2FM) shared.
  Decomposition helps scalar multiplication, not this search.
- **Lattice / hidden-number**: a scalar-zone fragment is an
  interval union, not a congruence; even a suffix fragment
  (AP with step ≈ 58^36/2^40) is a single DLP instance in a set
  of size M, generic-cost √M. Lattice attacks need many partial
  samples; there is one key and one pubkey.
- **Checksum / Hash160 algebra**: chk is SHA256d output, a filter
  on collisions only (already in the full-WIF filter); the
  free-chk superset overestimates M by a factor 1 + 2^32/58^s
  ≤ 1.002 at s ≥ 7. No algebraic constraint to split on. The
  pubkey P is strictly stronger than the address hash.

## 4. Time–memory variants priced and rejected for this run

- **Pollard kangaroo / distinguished points**: O(√M) time, O(1)
  memory per fragment-placement, but no sharing across the
  1,352 fragment-placements: total ≈ 1352 · 2^22.56 ≈ 2^32.96,
  worse than shared-baby BSGS even before negation tiling, with
  worse constants. Memory is not the binding constraint at
  m = 2^24–2^25.76 (seat 203 pricing); if it ever binds, the
  m + FM/(2m) curve is the honest tradeoff.
- **Rainbow / Hellman tables** (the author's repeated hint):
  precomputation covers one function; here the index→point map
  φ_{f,p} differs per fragment-placement, so chains cannot be
  shared, and Hellman tradeoff T·mem² ≈ M² gives online
  T ≈ 2^42 at mem = 2^24 per fragment — worse than BSGS by
  ~2^20. The hint names a tradeoff family, not a shortcut for a
  single target in 1,352 different sets. Shared baby *is* the
  correct amortization for this shape.
- **Schroeppel–Shamir / Wagner k-sum**: these sort numeric sums;
  EC point x-coordinates of sums are not monotone in the
  components, so heap-merge enumeration does not apply to the
  point-collision equation. They would apply to a scalar-side
  equation (two-fragment intersection a1 + … = a2 + …), where
  the meet costs √(M1·M2) — for two 36-char fragments 2^45.113,
  far worse than meeting either set against the singleton {P}
  at √M. The pubkey is the best second set; two-fragment joint
  search never helps while P is known.
- **Batch inversion, sort-merge baby, truncated-x**: constant
  factors on the giant step, already in seats 203/207; negation
  tiling halves the number of steps they apply to. Quantum
  (Shor/Grover) is out of scope: BSGS already sits at the
  classical generic bound §2.

## Evidence — synthetic script (CI will count)

`check_289_alg.py`, cap 20,000, counts only, not run locally:

- **A coverage**: 64×36 rectangle, blocks U×V = 16×9 (4×4 = 16
  blocks), inclusive baby 17×10 = 170, centres (A/2)(C+1) = 10;
  asserts every one of the 2,304 cells is centre ± baby.
- **B EC recovery + negative control**: planted synthetic scalars
  in a minus-branch block, a plus-branch block, top row, bottom
  row, boundary column i = 32 (the column the half-open baby set
  would miss) and the corner (0, 0) are each recovered exactly
  via x-only lookup, both-sign reconstruction, rectangle range
  check and pubkey verification; a decoy offset shifted outside
  coverage recovers nothing for each (deterministic null).
- **D GLV**: β derived in-script as a primitive cube root of
  unity mod p (no transcribed constants), ψ(b·G) on-curve and
  disjoint from the 128-point small-offset set, b = 1..64.
- **E pricing**: M, F, baseline vs negation giant/optimum
  exponents of §1 asserted to 0.01 bits, √2 optimum saving exact.

Estimated ≈3k synthetic checks, under cap (asserted in-script).
Real-target contact is only the guard: a synthetic target equal
to the real pubkey prints bare HIT and exits 2; by construction
it cannot. **Unverified until CI runs it.**

## Candidates checked / Hits

Real candidates checked: **0**. Synthetic checks: **CI will
count** (cap 20,000). Hits: **0**. Controls: synthetic decoy
negative control in leg B; real control extracts are not searched
(seats 190/201/210 ruling stands).

## Verdict

Algebraic MITM variants close as follows: **negation-symmetric
diagonal tiling is a real, drop-in √2-total / 2×-giant
improvement** to the frozen solver and is optimal among
cover-by-translates schemes by the §2 bound; radix/index/3+-way
splits, GLV tiling, GLV decomposition, lattice/HNP and checksum
algebra do not beat or do not tile the rectangle; kangaroo/DP,
rainbow/Hellman and Schroeppel–Shamir/Wagner lose on sharing,
tradeoff direction, or equation type. Nothing here supplies a
true fragment or changes the null's meaning — it halves the cost
of the decisive test the programme already designed.

## Next step

Coordinator: (1) wire `check_289_alg.py` into batch-29 CI and
report counts verbatim; (2) if green, amend the seat-210 owner-PC
spec with §1 (inclusive-grid baby, diagonal centres, sign-vs-
range HIT/RELATION_HIT rule, per-placement V choice, repriced
giant ≈2^30.6 at m = 2^24) before any real run — the amendment
must land in the solver and its synthetic e2e (seat 206 shape)
before the union is spent; (3) seat 290 synthesis: record
GLV/kangaroo/rainbow lanes as closed-for-this-shape per §§3–4,
not as open algebra gaps.
