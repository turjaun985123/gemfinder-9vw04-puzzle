# Agent 218 — Longer fragments 37–44: attainability, cost, direct-oracle vs MITM crossover

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
No local run; arithmetic verifier `tools/ci/check_218_long.py`
(100 placements, counts/exponents only, no candidates — CI is the
judge). Sources read: agent 190 (MITM pricing `≈2·sqrt(M·R)`,
interior-36 lane), agent 205 (placement table, ungated middle,
checksum-tail dual gate, `O(R)` precheck), agent 196 (36-char
census sizing; seat 127 declares 40-char extracts, no longer
length is censused).

## Verdict up front

Lengthening the fragment from 36 to 37–44 chars buys exactly
`5.858` bits of measure per char and halves-plus the MITM cost
exponent per char (`−2.929` bits/char), but it **shrinks the
ungated interior window to nothing**: interior placements
`p=2..45−L` number 7 at `L=37`, 1 at `L=43`, and **0 at `L=44`**.
Every other placement is attainability-gated (prefix 0.255% /
14.79%, checksum tail ≈0.39%–3.85%), exactly as agent 205 found
for `L=36`, with gate fractions independent of `L` at fixed
placement type. The gate is a filter on *claimed* extracts, not a
cost for a *true* fragment, and it is decidable in `O(R)`
arithmetic before any search — so all 100 placements of
`L=37..44` remain cheap to test, worst case `2^42.630` ops
(`L=37` suffix, generic truncated MITM).

**Direct-oracle vs MITM crossover (op count):** enumerating the
matching scalars and oracle-checking each costs `≈2^μ_s`; MITM
costs `≈2^(1+μ_s/2)`. Direct wins iff `μ_s < 2`, i.e. scalar-part
length `L_s ≥ 44` — which occurs at exactly one placement in this
range, `L=44, p=1` (2 candidates). Everywhere else MITM wins on
ops, but only by `2.08×` at `L=43` interior and `15.7×` at
`L=42`, where both sides are trivial (<1,000 ops) and direct
enumeration is the better engineering choice: no baby table, no
x-only parity/relation hole (seats 179/190/196), `O(1)` memory.
For a union of `F` fragments the crossover is `F·2^μ_s < 4κ²`
(`κ` = MITM-entry cost / direct-candidate cost); guessing extra
chars to lengthen a fragment moves neither side (below).

## 1. Geometry, generalised from 190/205

Compressed WIF `X = C0 + k·2^40 + chk`, chars 0–44
scalar-determined, 45 mixed, 46–51 checksum-owned. Fragment
length `L ∈ 37..44` at placement `p ∈ 0..52−L` (100 placements
total), end `e = p+L−1`, trailing chars `s = 52−p−L`, scalar part
`L_s = min(L, 45−p)`, claimed tail `t = L − L_s`, residue classes
`R = 2^max(0,p−12)` (190 §1). Average true matches per random
clean string `μ = 256 − 5.857981·L`; searched free-`chk` superset
measure `μ_s = 256 − 5.857981·L_s`; MITM cost exponent
`1 + ½(μ_s + log2 R)`, table `≈2^((μ_s−log2 R)/2)` entries.
Three regimes, as in 205, with `L`-dependent boundaries:

- **Prefix** `p=0,1`: one interval, conditional width exponent
  `5.857981·s − 40`; gate = fraction of strings whose value falls
  in the attainable leading range, `2^296/58^(52−p)` — independent
  of `L`: **0.255%** at `p=0`, **14.79%** at `p=1`.
- **Interior** `p=2..45−L` (`e≤44`, `s≥7`, `R=1`): 205 §2's proof
  carries verbatim (full aligned block exists for `p≥2`; shrunk
  width `(58^s−2^32)/2^40 > 2` for `s≥7`), so **every Base58-clean
  string is attainable, proven**, for `L=37..43`. At `L=44` the
  window is empty: no placement is both `p≥2` and `e≤44`.
- **Checksum tail** `p=46−L..52−L` (`t=1..7`, `s=6..0`): superset
  width `W′ = (58^s+2^32−1)/2^40 < 0.039`, AP interval count
  constant within each residue class (205 §3), so attainability
  is bimodal with gate `g ≈ R·W′`: `t=1` (`s=6`) **3.85%**,
  `t=2` (`s=5`) **0.451%**, `t≥3` the checksum floor **≈0.391%**,
  multiplied by `R` where `p>12` (only `L=37, t≥5`; `L=38, t≥6`;
  `L=39, t=7`; max gate 3.125% at the `L=37` suffix). `O(R)`
  fractional-part precheck decides the gate exactly; empty ⇒
  placement dead with certainty, no search.

**True attainability ≈ gate, not Poisson(μ).** Matches cluster:
conditional on the gate passing, the expected true-match count is
`μ/g`, which is `≥7.7` at every gated placement in this range
(minimum at `L=44, t=1`: `2^−1.751/0.0385`) and astronomically
larger elsewhere, over a superset of `≥447` conditional scalars
whose checksum chars act as pseudorandom filter bits. So a gated
placement is attainable with probability `≈g` (not
`1−exp(−2^μ)`, which at `L=44` would wrongly say 25.7% for the
tail), and conditional on passing it is attainable essentially
for certain. Interior `L≤43` is 100% by construction; `L=44`
attainability is 14.79% (`p=1`), 3.85% (`p=2`), ≈0.39% (`p≥4`),
0.255% (`p=0`) — a 44-char claim is usually a claim about no key
at all, and the `O(R)` precheck says so for free.

## 2. Cost table (exponents are log2 group ops; gate = attainability)

| L | μ (avg true) | interior p | interior MITM / direct | p=0 cond. MITM (gate .255%) | p=1 cond. MITM (gate 14.79%) | first tail t=1 MITM (gate 3.85%) | suffix MITM (gate) |
|---:|---:|---|---:|---:|---:|---:|---:|
| 37 | 39.255 | 2–8 | 20.627 / 39.255 | 24.935 | 22.006 | 23.556 | 42.630 (3.125%) |
| 38 | 33.397 | 2–7 | 17.698 / 33.397 | 22.006 | 19.077 | 20.627 | 39.201 (1.563%) |
| 39 | 27.539 | 2–6 | 14.769 / 27.539 | 19.077 | 16.148 | 17.698 | 35.772 (0.781%) |
| 40 | 21.681 | 2–5 | 11.840 / 21.681 | 16.148 | 13.219 | 14.769 | 32.343 (0.391%) |
| 41 | 15.823 | 2–4 | 8.911 / 15.823 | 13.219 | 10.290 | 11.840 | 29.414 (0.391%) |
| 42 | 9.965 | 2–3 | 5.982 / 9.965 | 10.290 | 7.361 | 8.911 | 26.485 (0.391%) |
| 43 | 4.107 | 2 | 3.053 / 4.107 | 7.361 | 4.432 | 5.982 | 23.556 (0.391%) |
| 44 | −1.751 | — | — | 4.432 | **1.503 (direct 1.006 wins)** | 3.053 | 20.627 (0.391%) |

Reading: each step right into the tail adds `≈2.929` bits
(`+0.5` more when `R` doubles), each extra fragment char removes
`2.929` bits at fixed regime. The whole `L=37..44` space is at or
below the programme's `2^45` run-cost line at every placement —
cheaper than `L=36` everywhere (205: worst `2^46.059`). Suffix
figures are the generic truncated MITM; seat 173's AP route only
lowers the suffix column (by 4.5 bits at `L=36`) and does not
affect any crossover below. Conditional prefix costs are paid
only on gate pass; unconditional expected cost is gate ×
conditional, with the precheck itself `O(R)`.

## 3. Direct oracle vs MITM: where each wins

Direct = enumerate the free-`chk` superset scalars (interval
starts are an AP; one group op per interval step and per
candidate, `O(2^μ_s)` total, `O(1)` memory), reconstruct each
full WIF, filter tail chars, oracle-check the pubkey. The scalar
is known exactly, so there is no x-only parity ambiguity.
MITM = 190's rectangle split, `2·sqrt(F·2^μ_s·R)` ops for a union
of `F` fragments at one placement with shared baby table
`sqrt(F·2^μ_s/R)` entries (optimised `m`), vs direct `F·2^μ_s`.

- **Single fragment, equal per-op constants:** direct wins iff
  `μ_s < 2` ⟺ `L_s ≥ 44`. In `L=37..44` that is only `L=44, p=1`
  (direct `2^1.006` ≈ 2 candidates vs MITM `2^1.503`). At `L=43`
  interior MITM's op advantage is `2^(4.107/2−1) = 2.08×`; at
  `L=42`, `15.7×`; at `L=40`, `≈915×`. The crossover length is
  therefore **44 scalar chars**, one char past the longest
  ungated fragment — direct enumeration never wins on ops inside
  the ungated window.
- **With constants:** if a MITM table entry (insert/lookup,
  memory traffic) costs `κ×` a direct candidate (incremental EC
  add + compare), direct wins iff `F·2^μ_s < 4κ²`. `κ` is not
  measured in this programme; illustratively `κ=4` moves the
  single-fragment crossover to `μ_s < 6` (`L=43` interior and
  `L=44` first tail go direct), `κ=16` to `μ_s < 10` (`L=42`
  interior too). The verifier prints these thresholds; no
  conclusion rests on a chosen `κ`.
- **Practical rule:** when `F·2^μ_s ≤ 2^24` direct enumeration is
  a ≤16M-add streaming job and should simply be run directly,
  whatever the exponent comparison says — no table build, no
  relation-reporting prerequisite, trivially resumable. That
  covers single fragments at `L≥40` interior, unions up to
  `F≈5` at `L=40`, `F≈290` at `L=41`, `F≈16,800` at `L=42`
  (interior). Above that, MITM with shared baby table per
  placement, sized as in 196 §3 with `M = 2^μ_s`.
- **Guessing chars manufactures nothing.** Extending a fragment
  by `g` guessed chars sends `F → 58^g·F` and `μ_s → μ_s − 5.858g`:
  direct cost `F·2^μ_s` and MITM cost `2·sqrt(F·2^μ_s)` are both
  invariant, while the attainability gate and Base58-clean rate
  only worsen. A longer fragment helps only if the extraction
  actually supplies the extra true chars. Conversely truncating a
  true 40-char extract to 36 (196's census length) raises MITM
  cost by `2^11.716` for no benefit — if a length is declared,
  test it at its declared length and placements.

## 4. What this changes and what it does not

- If any mechanism declares 37–43-char extracts, interior
  placements are ungated and cost `2^3.053`–`2^20.627` MITM
  (direct at the short end per §3) — strictly easier than the
  36-char lane, and a census in the style of 196 (Base58-clean
  `F` per length, counts only) sizes it identically. Seat 127's
  declared 40-char extracts are the one such supply already on
  record; 37–39 and 41–44 have no declared configs, and deriving
  them by truncating/extending 36/40-char extracts would invent
  configs (196 §1's rule) or guess chars (§3, no gain).
- `L=44` is a different animal: no ungated placement, attainability
  ≤14.79% and usually ≈0.39%, but gate precheck is free and
  conditional search is `≤2^20.627`. A claimed 44-char fragment is
  testable in milliseconds of arithmetic in the common case
  (gate fail = certain kill), which makes it a cheap claim-killer
  rather than a search lane.
- Nothing here manufactures an extraction, and a gate pass at any
  length is not signal (controls pass at the same rates). Only a
  direct/MITM collision surviving the full-WIF + pubkey filter is
  decisive; MITM runs still need seat-179 relation reporting,
  direct runs do not.

## Candidates checked / Hits

0 / 0. No extraction was generated, placed, gate-tested, or
oracle-checked; the verifier is pure placement arithmetic over
the 100 `(L,p)` pairs.

## Next step

Coordinator: (1) if a 40-char census is run (seat 127 supply),
size it by §2–§3 (`L=40` interior MITM `2^11.840`, direct for
`F≤5`, ungated `p=2..5`) rather than truncating to 36; (2) treat
any future 44-char claim as gate-precheck-first, direct-oracle
second; (3) quote attainability for `L≥37` from §1 (gate ≈ true
attainability, interior window `p=2..45−L`, empty at 44), not
from Poisson(μ).
