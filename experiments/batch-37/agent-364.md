# Agent 364 — R2 (L41–44 gate-passers) final pricing + direct-enumeration crossover

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Pricing/census-scope
only: no local run, no real fragment/candidate/scalar constructed,
gate-tested, or oracle-checked, no author contact, no shared-file
edit, no commit from this seat. Counts, lengths, placements and
exponents only — **no fragment strings**. Checker:
`tools/ci/check_364_r2.py` — pure stdlib, deterministic,
synthetic/arithmetic/supply-scope only, hard cap 20,000 checks
(≈11.3k asserted in-script), CI-pending.

Sources: agent-220 (R2 tier definition, D3/D6/D7, budget bands),
agent-313 (tail-gate classification, width-1 rectangle, S-priced
pipeline, S=0 accounting), agent-218 (L37–44 attainability, gate
fractions, direct-vs-MITM crossover, practical-direct rule),
agent-312 (negation-tiling conditional pricing), agent-318 (Run B
pack: R2 supply question left open for batch 37), census scripts
211/213/214/215/228 (supply lengths).

## Verdict up front

1. **R2 is finalised empty-by-supply: admitted supply F_in = 0 at
   every L = 41–44, so real gate survivors S = 0 and planned work
   is 0.** Every census family that could feed R2 caps its lengths
   at 40 — grey/scan/mirror/post-text censuses are
   `LENGTHS = range(29, 41)` (211/213/214/215) and the exact-declared
   grey slice is L37–40 (228); seat 127's declared 40-char extracts
   remain the longest declared supply (218 §4, 318 §2.1). No declared
   L41–44 config exists on record, and deriving 41–44-char prefixes
   of longer extracts would invent configs (196/218 rule). This
   answers 318's open R2-supply question with a measured zero, not
   an UNSET: Run B's R2 `--expect-*` tuple is **0 / 0 / 0**
   (supply / gate-passers / planned units), explicitly.
2. **Empty-by-supply closes nothing.** S = 0 here is not a D3 gate
   kill (no extract was gate-tested, because none was admitted) and
   not a completed null over any fragment set. It records that the
   tier has no admitted rows. Undeclared longer extracts are
   neither admitted nor closed; a future declared L41–44 config (or
   a parameter-bearing author answer supplying one) reopens R2 at
   the prices below without redesign.
3. **If supply ever arrives, R2 is cheap and direct-first.** At
   S = 1 every R2 placement prices at frozen optimum-b MITM
   exponent ≤ 28.912 (same-session band ≤ 32), direct enumeration
   is the engineering route wherever `x = log2 S + mu_cond ≤ 24`,
   and direct wins on raw ops at exactly one placement (L44, p=1).
   Tiling saves at most 0.5 bits of total exponent at optimum baby
   size and nothing where direct is chosen or the baby build
   dominates — it never changes the R2 route decision.

## 1. Placement geometry (313 classification, L41–44)

42 placements total. Prefix `p = 0,1` (2 per length); ungated
`p = 2..45−L` (L41: 3, L42: 2, L43: 1, L44: 0 — 220's frontier);
checksum tail `p = 46−L..52−L` (7 per length). Every R2 tail
placement has `p ≤ 11`, so the residue factor `R = 2^max(0,p−12)`
is **1 throughout R2**: the 313 gate returns at most one class
trivially, gate cost is O(1) per fragment, and no `F·R` seed
accounting arises (contrast R1's L37 tail). The tail gate must
still never be applied to ungated placements (313 §1: applying one
there is a bug that voids the null), and prefix placements keep
their separate gate.

Gate fractions (218, controls pass at the same rates; a pass is
never signal): prefix p=0 **0.255%**, p=1 **14.79%**; tail t=1
(s=6) **3.85%**, t=2 **0.451%**, t≥3 **≈0.391%** (checksum floor);
ungated **100%** by construction. Budget is always from actual
survivors S, never from `F·g` (313 §3).

## 2. Final pricing (per survivor, then by S)

Conditional measure `mu_cond` = log2 matching scalars per survivor:

```
prefix:   mu = 5.858·s − 40            (s = 52 − p − L)
ungated:  mu = 256 − 5.858·L
tail:     mu = 296 − (52 − p)·5.858   (216/313 width-1 rectangle, R=1)
x         = log2 S + mu                (S = actual survivors)
direct    = x                          (enumerate + full-WIF filter)
frozen MITM, optimum b (220) = 1 + x/2,  baby b = x/2 ≤ 26
tiled MITM total ∈ [0.5 + x/2, 1 + x/2]  (289 counting bound; 312)
frozen Run-A baby m = 2^24: total = logsumexp(24, x − 24)
```

The tail formula supersedes 218's generic truncated superset:
at the suffixes it is 0.502 bits cheaper (e.g. L44 p=2:
mu = 3.101, optimum MITM 2.551, vs 218 generic 4.107 / 3.053;
L41 suffix p=11: mu = 55.823, optimum 28.912 vs 218's 29.414).
218's prefix/ungated figures stand unchanged. Representative rows
at S = 1 (full 42-row table is printed by the checker):

| L | placement | class | gate | mu | direct | frozen-opt | tiled ≥ | frozen m=2^24 |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 41 | p=2..4 | ungated | 100% | 15.823 | 15.823 | 8.911 | 8.411 | ≈24.0 |
| 41 | p=1 | prefix | 14.79% | 18.580 | 18.580 | 10.290 | 9.790 | ≈24.0 |
| 41 | p=5 (t=1) | tail | 3.85% | 20.675 | 20.675 | 11.338 | 10.838 | ≈24.0 |
| 41 | p=11 suffix | tail | 0.391% | 55.823 | 55.823 | 28.912 | 28.412 | 31.823 |
| 42 | p=2..3 | ungated | 100% | 9.965 | 9.965 | 5.982 | 5.482 | ≈24.0 |
| 42 | p=10 suffix | tail | 0.391% | 49.965 | 49.965 | 25.983 | 25.483 | 25.965 |
| 43 | p=2 | ungated | 100% | 4.107 | 4.107 | 3.053 | 2.553 | ≈24.0 |
| 43 | p=9 suffix | tail | 0.391% | 44.107 | 44.107 | 23.054 | 22.554 | ≈24.0 |
| 44 | p=1 | prefix | 14.79% | 1.006 | **1.006** | 1.503 | 1.003 | ≈24.0 |
| 44 | p=0 | prefix | 0.255% | 6.864 | 6.864 | 4.432 | 3.932 | ≈24.0 |
| 44 | p=2 (t=1) | tail | 3.85% | 3.101 | 3.101 | 2.551 | 2.051 | ≈24.0 |
| 44 | p=8 suffix | tail | 0.391% | 38.249 | 38.249 | 20.125 | 19.625 | ≈24.0 |

Reading, both specs:

- **Frozen optimum-b (220 pricing)** is the Run B price: baby size
  is chosen per (L,p) group, capped b ≤ 26. Every R2 placement at
  S = 1 is same-session (≤ 28.912 < 32). Band-32 headroom:
  `S ≤ 2^(62−mu)` — e.g. L41 suffix admits S ≤ 72 before leaving
  the same-session band; all other placements admit thousands+.
- **Frozen m = 2^24 (210 as written)** is the wrong tool for R2:
  the baby build (≈2^24 per placement) dominates everywhere except
  the two deepest tails (L41 p=11, L42 p=10), paying ~2^24 to
  search measures as small as 2^1.006. It is priced here only so
  the record shows why Run B must not inherit Run A's baby size
  for R2 groups (220 §1 already forbids this).
- **Tiled (312, conditional)** at optimum b saves at most 0.5 bits
  of total exponent (giant side halved, baby unchanged); at
  m = 2^24 it saves up to ~1 bit of giant exponent only where the
  giant side dominates (x ≳ 48.6: L41 p=11, marginally L42 p=10),
  and its exact centre count must come from solver accounting,
  never the blended exponent (312 §1). Tiling adoption remains the
  declared 312/320 decision; R2 pricing is valid under either
  outcome and the route rules in §3 do not flip.

## 3. Direct-enumeration crossover (final rule)

With `x = log2 S + mu_cond` and per-op constant ratio
`κ = MITM-entry cost / direct-candidate cost` (unmeasured, 218):

- **Ops crossover:** direct `2^x` beats frozen MITM `2^(1+x/2)`
  iff **x < 2**; beats even ideal tiled MITM `2^(0.5+x/2)` iff
  **x < 1**. At S = 1 the only x < 2 placement in R2 is
  **L44, p=1** (x = 1.006, ≈2 candidates — direct-oracle outright,
  218/220). With constants, direct wins iff `S·2^mu < 4κ²` frozen
  (`< 2κ²` ideal-tiled); no conclusion rests on a chosen κ.
- **Practical crossover (the operative rule, 218 §3):** wherever
  **x ≤ 24**, enumerate directly — a ≤16M-add streaming job, O(1)
  memory, no baby table, no x-only parity/relation hole, trivially
  resumable — whatever the exponent comparison says. Survivor
  headroom `S_practical = floor(2^(24−mu))`: L41 ungated ≈290,
  L42 ungated ≈16,800, L43 ungated ≈973k, L44 p=1 ≈8.4M,
  L44 t=1 ≈1.97M, tail p=5 (any L) ≈10; placements with mu > 24
  (deep tails, L41 p=0) have no practical-direct headroom even at
  S = 1 and go MITM if they ever have survivors.
- **Above x = 24:** MITM at optimum b (tiled iff the 312 decision
  adopted it and its gates are green, else frozen), survivors
  priced by actual S, baby built only if S ≥ 1 (313 §3), full-WIF
  filter on collisions, `RELATION_HIT` classification preserved
  on MITM rows; direct rows have no parity hole.
- **Guessing/truncating chars moves nothing** (218 §3): extending
  by guessed chars leaves both costs invariant and worsens the
  gate; truncating a declared longer extract to 40/36 to fit an
  existing tier raises cost for no benefit. A declared L41–44
  extract is tested at its declared length and placements.
- Order inside Run B is unchanged (220/318): R2 after R1/R1b
  because exactness prior falls with length, not because of cost;
  large gate-pass counts would not promote it. D6 subsumption
  applies if supply arrives: a shorter fragment's null at p closes
  a containing longer fragment at p+d, never the converse.

## 4. Gate survivor counts (what the checker measures)

Real R2 survivors: **S = 0 at all 42 placements**, by empty supply
(§Verdict 1) — planned units 0, baby builds 0, gate tests on real
extracts 0. Synthetic control survivors (checker, CI-pending):
300 uniform random clean values at each of the 36 gated placements
(10,800 gate tests), aggregate pass counts asserted against the
218 fractions — prefix p=0 ≈3/1200, p=1 ≈177/1200, tail t=1
≈46/1200, t=2 ≈5/1200, t≥3 ≈23/6000 (expected values; the CI
artefact prints actual per-placement counts) — plus 200 planted
synthetic fragments (prefix p=1 and suffix tail, L41–44) that must
all pass. These are control rates proving the gate arithmetic at
R2 lengths; they are not R2 supply, not signal, and no synthetic
value is printed. A checker failure falsifies the supply-scope
reading, classification, pricing identities, or gate rates — it
cannot be a puzzle result (no oracle contact).

## 5. Run B accounting consequence

R2 enters the 318 assertion tuple as measured zeros:
`R2 supply = 0, R2 gate-passer union = 0, R2 planned units = 0,
controls searched = 0`. Run B therefore neither waits for R2 nor
spends session time on it; its verdict sentence must quote R2 as
**empty-by-supply (no declared L41–44 config admitted)**, never as
searched, gate-killed, or closed. Deferred-row ledger (seat 369):
R2 is not a deferred row either — there is no admitted remainder;
it is an empty tier with a named reopening trigger (declared
L41–44 supply), priced above so reopening needs no new design.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED.

## Next step (exact)

Coordinator: (1) wire `check_364_r2.py` into batch-37 CI, counts
only, and record its aggregate survivor counts + 42-row pricing
table as the R2 artefact; (2) seat 370 synthesis carries R2 as
**empty-by-supply, S = 0, planned 0, reopening trigger = declared
L41–44 config**, with Run A counts unchanged and Run B's R2 tuple
frozen at zeros; (3) no R2 session time is requested from the
owner. If declared L41–44 supply ever lands, gate first (313),
price by actual S (§2), route by x ≤ 24 direct / x > 24 MITM (§3),
and declare it as its own run — never append it silently to a
frozen Run B tuple.
