# Agent 204 — Giant-step engine + residue-class factor R: R is real geometry, not an op-count factor

**Status: NOT SOLVED. Candidates checked: 0. Hits: 0.**
Synthetic/reduced verifier only: `tools/ci/check_204_giant.py`
(cap 20,000 synthetic checks, counts only, no keys/candidates,
not run locally — CI is the judge). Sources read:
`experiments/batch-19/agent-190.md` (fragmentation-tax correction,
residue factor `R = 2^max(0,p-12)`), `experiments/batch-18/agent-173.md`
(fragment pricing / suffix AP), `tools/ci/check_190_adv.py`,
`tools/ci/harness.py`, ROSTER3 batch 21.

## Verdict up front

Agent 190's geometry is exact and stands: at scalar-zone placement
`p > 12` the interval starts split into `R = 2^(p-12)` residue
classes, each an exact arithmetic progression. Its cost formula
`≈2·sqrt(M·R)` does **not** stand as the optimum — it is the
per-class-balanced sub-family (baby table `sqrt(M/R)`, giant side
`sqrt(M/R)` per class). The baby table is shared across classes and
may be enlarged past `sqrt(M/R)` up to the per-class rectangle size
`M/R`; total giant steps over all classes are then `≈M/m` for baby
size `m`, independent of `R`. The optimum is therefore

```
≈2·sqrt(M) group ops, table ≈sqrt(M) entries, for every scalar-zone p,
```

provided `R ≤ sqrt(M)` — which holds at every scalar-zone placement
(§3). `R` survives only as: `R` giant streams/seeds per fragment,
the cap `m ≤ M/R` on useful baby size, per-stream ceiling overhead,
and the class step `D_R = R·D`. For `p ≤ 12` (`R = 1`) nothing
changes: the headline interior-36 cost `2^23.556` and seat 190/196
union sizing are untouched. For `p > 12` prices improve by
`(p-12)/2` bits over seat 190 (e.g. 20-char latest placement
`2^76.920 → 2^70.420`, the same as optimally-placed early 20 —
placement invariance is fully restored; still infeasible, as are
all 20-char/token routes).

## 1. Residue-class factor: exact statement

Compressed WIF `X = C0 + k·2^40 + chk`, `C0 = 0x80·2^296 + 2^32`
(seats 173/190). A known fragment of length `L` at placement `p`,
end `e = p+L-1 ≤ 44`, trailing chars `s = 52-p-L ≥ 7`, value `r`,
gives (free-`chk` superset, true checksum filters afterwards) a
union of intervals with starts `ceil(α + iD)`,
`D = 58^(52-p)/2^40`, width `W' = (58^s + 2^32 - 1)/2^40`,
measure `M ≈ 2^(256-5.858L)`.

- `58^(52-p) = 2^(52-p)·29^(52-p)`, so `D = 29^(52-p)·2^(12-p)`:
  denominator exactly `R = 2^max(0,p-12)` in lowest terms. For
  `p > 12`, `D_R := R·D = 29^(52-p)` is **odd**, so fractional parts
  of `α+iD` cycle through all `R` classes with no proper sub-period;
  for `p ≤ 12`, `D` is integral and there is one class.
- Within class `c` (`i ≡ c mod R`) starts are the exact AP
  `a_c + i'·D_R` and every interval has the same integer count;
  across classes the count varies by at most 1 (it is
  `ceil(x+W')-ceil(x)`). Each class is thus a rectangle
  `{a_c + i'·D_R + j : i' < B_c, j < W}` up to that ±1 (use
  `B_c`, `W` = per-class maxima; the excess is a filtered superset),
  after shifting `a_c` to the first interval intersecting `[1,n)`.
- `D_R > W` throughout the scalar zone, so baby offsets below are
  distinct integers; intervals within a class are disjoint.

The verifier checks the denominator/`D_R` identities for
`p = 0..40`, full class censuses at `R = 16` (`L=20,p=16`) and
`R = 256` (`L=12,p=20`) — count constant within class, AP step
exact, cross-class variation ≤ 1 — and sampled classes at
`R = 8192` (`L=20,p=25`), all from a synthetic scalar that is
never printed.

## 2. Giant-step engine specification

Per placement `p` (baby table depends on `p` only), per fragment
`f` and class `c` (giant stream), with split
`i' = i0 + u·i1`, `j = j0 + v·j1`, `u ≤ B_c`, `v ≤ W`, `m = u·v`:

- **Baby side (shared over all `f`, `c` at this `p`):** offsets
  `b = i0·D_R + j0`, stored x-only → list of `(i0,j0)` (offset 0 is
  infinity, its own key). Built incrementally in `j0`-inner order:
  `+G` within a row, one wrap step `+(D_R-(v-1))·G` between rows —
  one group add per entry, step points precomputed once. Table
  construction/memory/IO pricing is seat 203's; this seat fixes
  only the lookup interface (x → baby offset list).
- **Giant side (streamed):** residual `Q = P - g·G`,
  `g = a_{f,c} + u·i1·D_R + v·j1`, enumerated `j1`-inner:
  `Q -= v·G` within a row, one wrap step
  `Q -= (u·D_R - v·(J1-1))·G` between rows (`J1 = ceil(W/v)`),
  one group add + one x-only lookup per step. Stream seed
  `Q0 = P - a_{f,c}·G` costs one scalar multiplication per
  `(f,c)` pair — `F·R` seeds, negligible iff `M/m ≫ R` (true in
  every regime priced in §3; stated, not assumed silently).
  Engine state is exactly `(f, c, i1, j1, Q)`; checkpoint/resume
  protocol is seat 209's.
- **Reconstruction:** an x-match `Q = ±b·G` gives two scalars,
  exact `k = g+b` and relation `k = g-b` (negated-key collision is
  a solve and must be reported bare, seats 179/202 — never
  discarded, never printed). Exact reconstructions are range-checked
  (`i0+u·i1 < B_c`, `j0+v·j1 < W`; ceiling excess and free-`chk` /
  wrap-mod-`n` spurious matches die here), then full-WIF
  fragment+checksum+parity filtered. The true key, if its fragment
  is in the declared union, has an in-range decomposition
  (`i0 = i' mod u`, `j0 = j mod v`) and cannot be filtered out.
- **Null meaning:** exhausting all `F·R` streams is a null for
  exactly the declared fragments at exactly the declared
  placements — nothing wider. Wrong-fragment negative control is
  seat 208's; ops/sec classes are seat 207's (x-normalisation per
  step, e.g. block batch inversion, is a per-step constant there,
  not a group-op count here).

## 3. Cost: where R does and does not enter

Giant steps per class `= ceil(B_c/u)·ceil(W/v) ≈ (M/R)/m`; over
`R` classes and `F` fragments, with one shared baby build:

```
total ≈ m  +  F·M/m  +  F·R seeds        (m ≤ M/R)
```

- **Capped baby** (`m = 2^24`, seat 190/196 union design):
  giant `= F·M/2^24`, independent of `R` whenever `2^24 ≤ M/R`.
  Seat 190's step-3 sizing was already of this form; it is now
  justified for `p > 12` too, not only `p = 2..9`.
- **Optimum:** `m = sqrt(F·M)` gives `≈2·sqrt(F·M)`, feasible iff
  `sqrt(F·M) ≤ M/R`, i.e. `R ≤ sqrt(M/F)`. Single fragment:
  `R ≤ sqrt(M)` at every scalar-zone placement — worst case
  `p = 45-L` gives `log2 R = max(0,33-L)` against
  `½log2 M = 128-2.929L`, a margin of ≥ 95 bits. So `R` never
  binds the optimum in the scalar zone; it binds only if baby
  memory is capped above `M/R`, where useful baby saturates at
  `M/R` and giant floors at `F·R` (one step per stream).
- **Factorisation:** any `m ≤ M/R` is realisable up to ceilings
  (`u = min(B_c, m)`, `v = ceil(m/u) ≤ W`); choose `(u,v)` near
  the rectangle's aspect to minimise ceiling waste. Ceiling
  overhead is `O(R·(B_c/u + W/v))` worst-case and is the only
  place `R` can re-enter the count at small `M/m`.

| Fragment | Seat 190 `1+½(log2 M+log2 R)` | Corrected `1+½log2 M` |
|---|---:|---:|
| 36 @ `p=8` (headline) | 2^23.556 | **2^23.556** (unchanged) |
| 29 @ latest `p=16` | 2^46.060 | **2^44.059** |
| 20 @ centred `p=16` | 2^72.420 | **2^70.420** |
| 20 @ latest `p=25` | 2^76.920 | **2^70.420** |
| token 5 @ `p=31` | 2^123.855 | **2^114.355** |

Thresholds restated: scalar-zone fragment at run cost `≤2^45` ops
iff `M ≤ 2^88`, i.e. `L ≥ 29` chars at **any** scalar-zone
placement (seat 190's `+(p-12)/5.858` late-placement surcharge is
removed). What does not flip: 20-char anything (≥2^70.420, table
≥2^69.420 — dead), token routes (dead), suffix AP pricing
(seat 173, different structure, untouched), prefix attainability
gate (untouched), and every extraction null — no fragment is
known true; this seat prices the engine, it does not supply fuel.

## 4. Synthetic verification (reduced, counts only)

`tools/ci/check_204_giant.py`, cap 20,000, not run locally:

1. **Arithmetic:** the §3 table exponents, `R ≤ sqrt(M)` per case
   and at latest placement for all `L = 1..44`.
2. **Residue geometry:** §1 identities and class censuses above.
3. **Reduced engine:** `R=8` classes × rectangle `B_c=64`, `W=36`
   (`M=18,432`), baby `u=16, v=8, m=128` — deliberately past the
   per-class balance `sqrt(M/R)=48`. Baby built and giant streams
   stepped incrementally exactly as §2 (wrap steps included),
   every baby point and giant residual verified against direct
   multiplication, x-only lookup, both-sign reconstruction.
   Asserts: planted synthetic scalar recovered in-range,
   giant steps `= 8·4·5 = 160 ≈ M/m = 144` (excess = `j`-ceiling
   only), total `288 < 432` per-class-balanced comparator.
   Prints counts only (`baby_entries`, `giant_steps`, `x_matches`,
   `recovered`, `relation_matches`, total vs cap, `hits=0`).

This proves the decomposition, stepping arithmetic and `R`-free
giant count at reduced size. It does not prove compiled-solver
throughput, table IO, or any real fragment — seats 203/206/207.

## Candidates checked / Hits

0 / 0. No extraction was generated, placed, gate-tested, or
oracle-checked; the synthetic scalar exists only inside the
verifier and is never printed.

## Next step

Coordinator: supersede seat 190's cost formula with §3 (geometry
and `p ≤ 12` numbers unchanged; quote 173 + 190 + this seat on
fragment pricing). Seats 201/203/207/210: size baby/giant from
`m + F·M/m + F·R` with the `m ≤ M/R` saturation rule, and budget
`F·R` stream seeds explicitly for any `p > 12` placement. No
owner-PC run is justified by this seat alone — it removes a
spurious `(p-12)/2`-bit surcharge from the engine that seats
196/201–210 are assembling; fuel still comes only from a
gate-passing declared fragment.
