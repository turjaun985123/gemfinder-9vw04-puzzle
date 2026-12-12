# Agent 217 — Shorter fragments 24–28: MITM cost frontier, feasible F/runtime, census expectation

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Arithmetic verifier only: `tools/ci/check_217_frontier.py`
(cap 20,000 arithmetic checks, counts/exponents only, no candidates,
not run locally — CI is the judge).
Sources read: agent 190 (fragmentation-tax correction, interior-36
lane), agent 196 (Base58-clean census design + union sizing),
agent 204 (residue factor `R` is stream count, not op factor;
cost `≈2·sqrt(M)` at every scalar-zone placement), agent 205
(placement/attainability audit), batch-20 README (measured census:
tier12 `F=66/746`, grand `F=169/1586`, controls equal or higher).

## Verdict up front

**No 24–28-char fragment is MITM-feasible at any `F ≥ 1`, any
placement count `P ≥ 1`, any baby table that fits in memory, or any
runtime budget up to the programme's `2^45` run-cost line — and the
expected census makes it worse, not better.** The frontier is
memory-bound before it is time-bound: the ops-optimal table for a
single 28-char fragment is `2^45.988` entries (≈2.2 PB at seat 196's
32 B/entry), and capping the table at a generous `2^30` entries
(32 GiB) pushes giant steps to `2^61.977` *per fragment per
placement*. Larger `F` never rescues feasibility: it amortises the
baby build (per-fragment cost falls) while total cost rises —
`∝ sqrt(F)` at the optimum, `∝ F` under a capped table. A census of
24–28-char windows of the declared extracts is expected to return
`F` in the hundreds (clean rate ≈15–22% per fixed window, fitted
below), i.e. exactly the regime where the union is most expensive.
Shorter fragments are what partial mechanisms might supply
(middle-20 + repaired token = 25 chars is the canonical shape), but
MITM cannot cash them; the practical length frontier under named
budgets is **31–36 chars**, never 24–28 (§3).

## 1. Pricing recap (190 + 204 + 205, specialised to L = 24–28)

Scalar-zone fragment, length `L`, placement `p` with `2 ≤ p`,
`e = p+L−1 ≤ 44`: measure `M ≈ 2^(256−5.857981·L)`, attainability
ungated beyond Base58-cleanliness (205 §2 constructive proof;
`P = 44−L` such placements: 16 at `L=28` up to 20 at `L=24`).
Union MITM over `F` fragments × `P` placements, baby table `m`
entries rebuilt per placement (offsets depend on `p`), per 204:

```
total ≈ P·m  +  P·F·M/m  +  F·P·R seeds        (m ≤ M/R)
optimum m = sqrt(F·M),  total ≈ 2·P·sqrt(F·M),  table sqrt(F·M)
```

`R = 2^max(0,p−12)` (≤256 here) is not an op factor (204) and the
seed term is negligible against every giant count below. Prefix
(`p=0,1`) and checksum-tail (`p>45−L`) placements do not beat this:
average measure is the same `M`, gated (205 §§1,3), and tail
truncation only shortens the scalar part further.

| L | log2 M | optimum ops, F=1,P=1 | optimum table | table @32 B/entry | giant/fragment/placement, m=2^24 | m=2^27 | m=2^30 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 28 | 91.977 | 2^46.988 | 2^45.988 | ≈2.2 PB | 2^67.977 | 2^64.977 | 2^61.977 |
| 27 | 97.835 | 2^49.917 | 2^48.917 | ≈17 PB | 2^73.835 | 2^70.835 | 2^67.835 |
| 26 | 103.692 | 2^52.846 | 2^51.846 | ≈129 PB | 2^79.692 | 2^76.692 | 2^73.692 |
| 25 | 109.550 | 2^55.775 | 2^54.775 | ≈1.0 EB | 2^85.550 | 2^82.550 | 2^79.550 |
| 24 | 115.408 | 2^58.704 | 2^57.704 | ≈7.5 EB | 2^91.408 | 2^88.408 | 2^85.408 |

Each char removed multiplies `M` by 58, optimum ops by `sqrt(58)
≈ 7.62`, and capped-table giant steps by the full 58. Anchors:
`L=29` optimum `2^44.059` (204's `L ≥ 29` at `≤2^45` ops — but
behind a `2^43.059`-entry table, so that threshold is ops-only);
`L=36` optimum `2^23.556`, table `2^22.556` (190/196, the live lane).

## 2. The frontier: feasible F is zero

Giant-dominated regime (every capped case above), budget `B` ops:

```
F_max ≈ B·m / (P·M),    log2 F_max = log2 B + log2 m − log2 P − log2 M
```

- Best case in scope (`L=28, m=2^30, B=2^45, P=1`):
  `log2 F_max = 45+30−91.977 = −16.977`, i.e. `F_max ≈ 7.7e-6`.
  Not one fragment at one placement fits — short by ~17 bits of
  budget×table product.
- Stretched (`B=2^50`, `m=2^33` = 256 GiB table): `log2 F_max =
  −8.977`. Still two orders of magnitude below one fragment.
- Unconstrained memory: feasibility needs `B ≥ 2·P·sqrt(F·M)`.
  `F=P=1, L=28` needs `B ≥ 2^46.988` *and* the PB-scale table;
  `L=24` needs `2^58.704`. There is no `(B, m)` point with
  `m ≤ 2^33` and `B ≤ 2^50` on the feasible side for any `L ≤ 28`.
- Runtime, for scale only: at an illustrative aggregate
  `2^23` ops/s (order-consistent with seat 196's "2^31.827 =
  hours" / batch-21's minutes-class grand-union estimate), the
  *table-free* optimum for one 28-char fragment is `2^23.988` s
  ≈ 194 days; `L=27` ≈ 4.0 years, `L=24` ≈ 1,800 years — and
  these ignore that random-access lookup in a PB table would
  collapse the rate long before. With `m=2^27` (4 GiB) the
  `L=28` giant side alone is `2^64.977` steps ≈ 10^5 years at
  that rate. Runtime is not the binding constraint; memory is,
  and both fail.

So the answer to "at what F/runtime feasible" is: **none in
24–28**. Feasibility first appears at `L=29` only in the
ops-only accounting, and at `L=31–36` once table size is priced
(§3). Any future claim that a 24–28-char extract is "runnable"
must name which term above it defeats (a non-MITM algorithm, a
containment argument shrinking `M`, or additional known chars —
each added known char divides capped giant steps by 58).

## 3. Minimum feasible length under named scenarios

Giant-dominated: feasible iff `log2 M ≤ log2 m + log2 B − log2(F·P)`,
i.e. `L ≥ (256 − capacity)/5.857981`.

| Scenario | m | budget B | F | P | L_min |
|---|---:|---:|---:|---:|---:|
| Seat-196 design (as run for 36) | 2^24 | 2^32 | 66 | 8 | **36** |
| Big table, day–week budget | 2^27 | 2^40 | 100 | 16 | **35** |
| Server table, programme ceiling | 2^30 | 2^45 | 100 | 16 | **33** |
| Server table, ceiling, single fragment/placement | 2^30 | 2^45 | 1 | 1 | **31** |
| Unconstrained memory, ceiling (204) | sqrt(M) | 2^45 | 1 | 1 | **29** (table 2^43.059) |

The 24–28 band sits 3–7 chars (≈18–41 bits of measure) below
even the most generous row. Note the asymmetry the other way:
the live 36-char lane has 5 chars of headroom over the
single-fragment server row, which is why its union at `F=169`
still sizes to `2^31.514` giant steps (batch-20 README).

## 4. Census expectation for 24–28-char windows

Measured 36-char clean rates (batch-20 README): tier12 `66/746 =
8.85%`, grand `169/1586 = 10.66%`, controls equal or higher.
For a fixed length-`L` window of the same extracts:

- **Hard floor:** clean-36 ⇒ every window clean, so
  `P(clean window) ≥ 8.85%` (tier12) with no model at all.
- **Iid fit (illustrative):** per-char clean probability
  `q = rate36^(1/36) ≈ 0.935` (tier12) / `0.940` (grand) gives
  `P(clean 28) ≈ 15.2% / 17.5%`, `P(clean 24) ≈ 19.8% / 22.4%`.
  Bad chars (`0 O I l`) are transform-concentrated, not iid, so
  treat these as order-of-magnitude, bracketed by the floor.
- **Expected F:** fixed window over the tier12 set: `F_28 ≈ 113`,
  `F_24 ≈ 148`; grand set: `≈278 / ≈355`. All-windows offers
  multiply by `37−L` (9 at `L=28`, 13 at `L=24`): ≈1,000–1,900
  clean offers tier12 before dedupe (distinct ≤ offers; dedupe
  collisions at these lengths are second-order). Controls are
  expected equal or higher, by the 36-char pattern — a clean
  shorter fragment is even less signal than a clean 36.

Reading rules, fixed now: a 24–28 census returning `F > 0` (the
overwhelming expectation) sizes **no** run — §2 shows every such
union is infeasible, and larger `F` is strictly worse. The only
informative census outcome would be `F = 0` for a *new* mechanism
supplying only 24–28 chars, which kills that mechanism by
charset alone, for free, with no MITM. Conversely, if a mechanism
ever supplies a *specific* 24–28-char string with a containment
argument (not a census family), the correct move is not MITM on
it but extending it: +3 known chars reaches the server-table
row, +8 reaches the live 36 lane.

## 5. What this does not change

Interior-36 union MITM (190 §2 / 196 §3, sized `2^30.157` tier12 /
`2^31.514` grand, gated on solver proof + relation reporting)
remains the only fragment lane with a feasible `(F, P, m, B)`
point. 20-char fragments and the token remain dead (190/204:
`≥2^70.420`). Suffix AP pricing (173) and the tail gate (205)
are untouched. No extraction is known true at any length; this
seat prices a band, it does not supply fuel.

## Candidates checked / Hits

0 / 0. No extraction was generated, windowed, gate-tested, or
oracle-checked; the verifier is pure arithmetic over the
exponents and the published census counts.

## Next step

Coordinator: (1) do not commission a 24–28 census as a search
prelude — expected `F` in the hundreds, feasible `F` is zero;
commission one only as a charset kill-test for a named new
mechanism, with the `F=0`-kills / `F>0`-inert reading above.
(2) Quote the length frontier as 31–36 (table-priced), not
204's ops-only 29, whenever table memory is part of the claim.
(3) Any partial-extraction mechanism landing in 24–28 chars
should be pushed to extend (+3/+8 chars) rather than searched.
