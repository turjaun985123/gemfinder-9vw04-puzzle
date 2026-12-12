# Agent 216 — Placement pricing p=0..16: corrected cost (204) × gates (205), F=66/169/1000

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Arithmetic only; verifier `tools/ci/check_216_price.py` (cap 500
arithmetic checks, counts only, not run locally — CI is the judge).
Sources read: agent 201 (rectangle MITM, baby `m=2^24` shared per
placement), agent 204 (corrected cost), agent 205 (placement table,
prefix/tail gates), agent 210 (`F=66` headline / `F=169` grand census,
8-placement totals). `F=1000` is a hypothetical scaling column, not a
census count. No extraction was generated, gate-tested, or searched.

## Pricing rules combined

For a claimed 36-char extract at placement `p`, let `g` be the
attainability-gate pass fraction (205), `M_cond` the searched
free-checksum-superset measure **per gate-passing fragment**, and
`E = g·M_cond` the expected searched measure per claimed fragment.
Seat 204's corrected cost, with `S` survivors actually searched and
baby size `m`, is

```
total ≈ m + S·M_cond/m + F·R seeds,   R = 2^max(0,p-12),
```

with no `(p-12)/2`-bit surcharge: `R` enters only as stream/seed
count and the saturation cap on `m`. Two regimes are priced:

- **Capped (production, 201/210):** `m = 2^24` shared across all
  fragments at one placement (rebuilt per placement). Expected giant
  exponent `log2 F + log2 E − 24` — exact in expectation, since the
  giant side is linear in the survivor count. The baby build adds
  `2^24` once per placement (≤0.16 bit on any total below; build it
  only after the gate leaves ≥1 survivor) and `F·R` seeds are ≥10
  bits below the giant side in every row.
- **Optimum (memory-unbounded lower bound):** `m = sqrt(S·M_cond)`,
  total `2·sqrt(S·M_cond)`, feasible iff `R ≤ sqrt(M_cond/S)` (204) —
  verified for every row/`F` in the script; `R` never binds. The
  table plugs in `S = F·g` (expected survivors), so it is a planning
  approximation only when `F·g ≫ 1`; the baby table it requires is
  `2^(optimum−1)` entries, which is what makes the tail rows
  infeasible despite their op counts. Per actual survivor the
  conditional optimum is `1 + ½·log2 M_cond` (add `½·log2 S` for
  `S` survivors); per-survivor capped giant is `log2 M_cond − 24`.

Gate/`M_cond` by zone (205, with one derived sharpening):

- `p=0,1` prefix gate (`g ≈ 0.255% / 14.79%`); a passer searches one
  interval, `log2 M_cond = 53.728 / 47.870`.
- `p=2..9` ungated (`g = 100%`, proven attainable, 205 §2);
  `log2 M_cond = 45.113` at every placement.
- `p=10..16` tail gate `g ≈ R·W′`, `W′ = (58^(16-p)+2^32−1)/2^40
  < 0.039`, decidable in `O(R)` arithmetic before any search. A
  passer need not search 205's truncated superset
  (`log2 M_s = 50.971 … 86.119`): the full-fragment superset is
  populated in at most one residue class (width `W′` below the
  `1/R` class spacing), where each of the `B/R` intervals contains
  exactly one scalar, so `log2 M_cond = log2 B − log2 R`
  (`49.965 … 81.113`), a width-1 rectangle. Against 205's quoted
  single-fragment cost this saves `0.503 + log2 R` bits of optimum
  exponent (0.503 truncation width, `log2 R` from 204 + restriction);
  at `p=16`, `2^46.059 → 2^41.557`, reproducing the suffix-AP figure
  205 quotes from seat 173. The full-WIF checksum/fragment filter on
  collisions is unchanged.

A **true** fragment passes its gate with probability 1, so its cost
is the conditional column, not the expected one; the expected
columns price a family of *claimed* extracts (controls pass at the
same rate — a gate pass is not signal, 205 §4). Actual survivor
count `S` is known exactly after the free gate test, before any
baby build or giant step is committed.

## Table (exponents are log2; giant/optimum per single placement)

| p | R | gate g | log2 M_cond | log2 E | capped giant F=66 | F=169 | F=1000 | optimum F=66 | F=169 | F=1000 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 0.255% | 53.728 | 45.113 | 27.157 | 28.514 | 31.079 | 26.579 | 27.257 | 28.540 |
| 1 | 1 | 14.79% | 47.870 | 45.113 | 27.157 | 28.514 | 31.079 | 26.579 | 27.257 | 28.540 |
| 2 | 1 | 100% | 45.113 | 45.113 | 27.157 | 28.514 | 31.079 | 26.579 | 27.257 | 28.540 |
| 3 | 1 | 100% | 45.113 | 45.113 | 27.157 | 28.514 | 31.079 | 26.579 | 27.257 | 28.540 |
| 4 | 1 | 100% | 45.113 | 45.113 | 27.157 | 28.514 | 31.079 | 26.579 | 27.257 | 28.540 |
| 5 | 1 | 100% | 45.113 | 45.113 | 27.157 | 28.514 | 31.079 | 26.579 | 27.257 | 28.540 |
| 6 | 1 | 100% | 45.113 | 45.113 | 27.157 | 28.514 | 31.079 | 26.579 | 27.257 | 28.540 |
| 7 | 1 | 100% | 45.113 | 45.113 | 27.157 | 28.514 | 31.079 | 26.579 | 27.257 | 28.540 |
| 8 | 1 | 100% | 45.113 | 45.113 | 27.157 | 28.514 | 31.079 | 26.579 | 27.257 | 28.540 |
| 9 | 1 | 100% | 45.113 | 45.113 | 27.157 | 28.514 | 31.079 | 26.579 | 27.257 | 28.540 |
| 10 | 1 | 3.85% | 49.965 | 45.266 | 27.310 | 28.667 | 31.232 | 26.656 | 27.334 | 28.616 |
| 11 | 1 | 0.450% | 55.823 | 48.030 | 30.074 | 31.431 | 33.996 | 28.037 | 28.716 | 29.998 |
| 12 | 1 | 0.392% | 61.681 | 53.685 | 35.729 | 37.086 | 39.651 | 30.865 | 31.543 | 32.826 |
| 13 | 2 | 0.781% | 66.539 | 59.539 | 41.583 | 42.940 | 45.505 | 33.792 | 34.470 | 35.753 |
| 14 | 4 | 1.563% | 71.397 | 65.397 | 47.441 | 48.798 | 51.363 | 36.721 | 37.399 | 38.682 |
| 15 | 8 | 3.125% | 76.255 | 71.255 | 53.299 | 54.656 | 57.221 | 39.650 | 40.328 | 41.611 |
| 16 | 16 | 6.250% | 81.113 | 77.113 | 59.157 | 60.514 | 63.079 | 42.579 | 43.257 | 44.540 |

Cross-checks: interior `F=169` capped giant `2^28.514` per placement
× 8 placements = `2^31.514`, agent 210's grand total; `F` scaling is
`+1.357` bits capped / `+0.678` optimum from 66→169 and `+2.565` /
`+1.282` from 169→1000, at every placement. Summing placements is a
separate decision: the 8 interior placements add exactly 3 bits to
the capped giant; any tail placement `p≥12` included in a sweep
dominates the whole sweep's expected cost by itself.

## Reading

- **`p=2..9` remains the only uniformly cheap lane**: identical
  price at all eight placements, no gate, conditional = expected.
  Even `F=1000` is `2^31.079` capped giant per placement; the
  optimum's `2^27.540`-entry baby (F=1000) exceeds the `2^24` cap,
  so capped pricing, not the optimum, is the production number
  (201/210 memory envelope).
- **`p=0,1,10` are free to test, interior-priced in expectation**:
  `log2 E ≈ 45.113–45.266`, so a claimed family costs the same
  expected giant as the interior — but the cost is concentrated:
  most fragments die at the gate for `O(R)`, and each survivor costs
  capped giant `2^29.728 / 2^23.870 / 2^25.965` respectively
  (single-survivor optimum `2^27.864 / 2^24.935 / 2^25.983`). Budget
  by actual survivors after gating, never by the expectation: at
  `F=66, p=0` the expected survivor count is 0.17, yet one passer
  is a `2^29.728`-giant commitment.
- **`p=11` is the last tail placement in session range**: expected
  capped giant `2^30.074–33.996` for `F=66–1000`, per-survivor
  `2^31.823` — comparable to the whole 8-placement interior grand
  run, for a placement with no independent motivation.
- **`p≥12` is dead at family scale under both regimes**: expected
  capped giant `≥2^35.729` (F=66) rising ~5.86 bits per step to
  `2^59.157` at `p=16`; the optimum op counts (`2^30.865–44.540`)
  require baby tables of `2^29.865–43.540` entries, far past any
  owner-PC memory. The cause is not `R` (204 removed that) but the
  checksum floor: once `58^s < 2^32` (`p≥11`) the free-checksum
  superset stops shrinking, so `log2 E` climbs from 48.030 to
  77.113 while the true matching measure stays `2^45.113` — the
  search pays for checksum alignments the filter then discards.
  204's correction and the gate restriction together recover at
  most 4.503 optimum bits (at `p=16`); they do not reopen the tail.
- Nothing here supplies or validates a fragment: gate pass rates
  apply to controls equally, and only a collision surviving the
  full-WIF/pubkey filter (with `RELATION_HIT` classification, 201)
  is decisive.

## Candidates checked / Hits

0 / 0. Pricing arithmetic only; no candidate, fragment, or scalar
was constructed or oracle-checked.

## Next step

Coordinator: quote this table (not 205's pre-204 costs) for any
placement beyond `p=2..9`; attach the `O(R)` gate test before
sizing any `p=0,1` or `p≥10` lane, and budget from actual survivors.
The interior grand run (210) is unchanged and remains the cheapest
decisive test; `p=0,1,10` gate tests on the censused family are
nearly free and could be declared as a follow-on, with search
committed only per actual survivor at the conditional prices above.
