# Agent 095 — Rainbow-table verdict / build plan if the space shrinks

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
No local runs, no keys, no other files touched. Analytic seat only.

## Hypothesis

Two claims were tested on paper:

1. **Literal claim:** the author's rainbow-table hints point to an
   existing/author-built rainbow table that can be looked up to recover
   the key.
2. **Conditional claim:** if future extraction work shrinks the
   candidate space to a defined family (fixed hash construction,
   charset, length/template), building a rainbow table over that family
   could beat directly grinding it.

Claim 1 is dead (Batch 04, reconfirmed below). Claim 2 is the subject
of the cost accounting: it turns out to be false for this puzzle at
*every* space size, for a structural reason, with narrow exceptions
that do not currently hold.

## Method

Read `experiments/batch-04/README.md`, `batch-08/README.md`,
`batch-09/README.md`. No candidates generated or checked. TMTO
(time–memory trade-off) accounting done analytically:

- Space size `N`, `m` chains of length `t`, coverage ≈
  `1 − exp(−mt/N)` before merge losses (merges only make it worse;
  `mt ≈ 3N` for ~95% nominal coverage, never 100%).
- Precomputation cost ≈ `mt` chain steps ≈ `3N` steps for high
  coverage — i.e. **more steps than one direct grind of the whole
  space (`N` steps), which additionally guarantees 100% coverage.**
- Rainbow online lookup is `O(t²/2)` steps worst case (restart from
  each chain position), plus false-alarm chain re-walks.
- Crucially, a chain step here is not a bare hash. No hash of the
  secret is published (Batch 04); the only target value is
  `HASH160(compressed_pubkey)` (sanity-verified in Batch 08, seat 080).
  So every chain step, like every direct-grind candidate, costs a
  secp256k1 scalar multiplication + HASH160. The reduction function
  also destroys any sequential-scalar structure that would let a
  direct grind use cheap incremental point addition. Rainbow steps
  are therefore *at least* as expensive per step as grind steps,
  and the table needs ~3× as many of them before lookup even starts.

Planning rates (assumptions, not measured here): 10⁵ EC steps/s/core
CPU, 10⁷ EC steps/s for a GPU rig. Conclusions are rate-independent;
rates only set the calendar scale.

## Evidence

- **Batch 04:** literal lookup formally dead — no target hash value
  published, author named no `H`/charset/length, a table over WIF
  space needs ~2¹⁹⁷ coverage so an author-built table is ruled out;
  `chains.jpg` is unmodified stock Wikipedia art, `table.jpg` is a
  pun render, neither carries parameters; colour/spectrum order in
  the grid is dead. Surviving readings: loose "grind" synonym,
  brainwallet signal, non-expert model, TMTO gesture with BSGS as the
  operative half. Un-swept since 2021 ⇒ not in published weak
  brainwallet sets.
- **Batch 08 (CI, hits 0):** the two families a table would most
  plausibly cover are already being ground directly and cheaply —
  brainwallet list 852 unique checked (071), hash constructions 232
  (072), grey-map families ~9,216 EC-checked (075) plus 486 (074),
  HASH160 relations 14,869 with best prefix at chance (080). Total
  259,274 oracle-checked, hits 0. Nothing found suggests a defined
  `H`/charset/length family large enough to even discuss a table.
- **Batch 09:** literal statements are jointly impossible (081/082);
  pubkey is a generic full-order point with no interval/subgroup
  shortcut, BSGS/kangaroo blocked until ≥~176 bits of contiguous
  scalar constraint exist (088); grey-map is the most testable lead,
  with 20-digit → 20-char → mask-middle the cleanest structural fit
  (086/090). I.e. the space has **not** shrunk yet; any table built
  now would be built over a guessed family.

## Cost table — direct grind vs rainbow, single target

| Space `N` | Direct grind (GPU @10⁷/s) | Direct (1 CPU core @10⁵/s) | Rainbow precompute (~3N steps, GPU) | Rainbow storage* | Rainbow online lookup |
|---|---|---|---|---|---|
| 2³² ≈ 4.3×10⁹ | ~7 min | ~12 h | ~21 min | ~3 GB | 8.4×10⁶ EC steps |
| 2⁴⁰ ≈ 1.1×10¹² | ~31 h | ~127 days | ~3.8 days | ~26 GB | 8.4×10⁶ EC steps |
| 2⁴⁸ ≈ 2.8×10¹⁴ | ~326 days | ~89 years | ~2.7 years | ~6.6 TB | 8.4×10⁶ EC steps |
| 2⁵⁶ ≈ 7.2×10¹⁶ | ~228 years | — | ~685 years | ~1.7 PB | 8.4×10⁶ EC steps |

\* At fixed chain length `t = 2¹²`, `m = 3N/t` endpoints, ~32 B/entry
(start+endpoint+index, padded), before sorting/index overhead.
Shorter chains shrink lookup quadratically but grow storage
inversely; longer chains (e.g. `t = 2¹⁶`, storage ÷16) make lookup
2.1×10⁹ EC steps — worse than grinding small spaces outright. There
is no sweet spot: the `t²` lookup with EC-priced steps strangles the
trade-off from both ends.

Reading of the table — **the size question has no answer for one
target.** If `N` is small enough that precomputation is feasible,
direct grind is feasible, ~3× cheaper, and certain. If `N` is too
large to grind, it is also too large to precompute. TMTO never
converts an infeasible single-target search into a feasible one; it
only moves work earlier and multiplies it.

TMTO becomes rational only when at least one exception holds:

1. **Many targets, same `H`/family:** total work `3N + Q·(t²/2)`
   vs `Q·N` direct; break-even at `Q ≳ 3` on step count alone,
   practically `Q ≥ 10–100` once storage, sorting, merge losses and
   <100% per-target coverage are priced in. This puzzle has `Q = 1`.
2. **Table already exists** (sunk cost, exact `H`/charset/length
   match): then lookup-only cost applies, sweet spot roughly
   `N ≈ 2⁴⁰–2⁴⁸`. No such table is known; generic published tables
   (NTLM/MD5 password tables etc.) have the wrong `H` — they invert a
   bare hash, not `HASH160(pubkey(H(passphrase)))` — and Batch 04's
   survival argument already excludes published weak-brainwallet sets.
3. **Precompute before target reveal, hard online deadline:** not
   available; the target has been public since 2024-12-21, so any
   table built now is built *after* reveal, in direct competition
   with grinding.

## Concrete build plan for the top-2 shrunk spaces (conditional, do not build)

Recorded so the option is priced and ready *if* an exception above
ever holds (e.g. the same family must be searched against many
targets). Under current conditions both plans are dominated by
direct grind of the identical family.

### Space A — short brainwallet passphrase

Trigger: evidence pins the key to `scalar = SHA256(passphrase)` with
a short alphanumeric passphrase (the Batch 04 brainwallet reading,
after Batch 08's curated lists missed).

- `H_A(p) = HASH160(compressed_pubkey(SHA256(p)))`, target = known
  witness HASH160; reduction `R_i` = column-salted map from 20-byte
  digest to charset indices (standard rainbow column-dependent
  reductions to limit merges).
- Charset/length worked example: `[a-z0-9]`, length 8 ⇒
  `N = 36⁸ ≈ 2.8×10¹²` (≈2⁴¹·⁴). (Length 7: `N ≈ 7.8×10¹⁰`, grind
  ~2 h GPU — table absurd. Length 9: `N ≈ 1.0×10¹⁴`, grind ~118
  days GPU — precompute ~1 year, still dominated.)
- Chains: `t = 2¹²`, `m = 3N/t ≈ 2.1×10⁹` endpoints, ~66 GB stored,
  external sort required; precompute ≈ 8.5×10¹² EC steps ≈ 9.8 days
  GPU for ~95% nominal coverage vs 3.3 days GPU for a certain grind.
  Online lookup 8.4×10⁶ EC steps (~1 s GPU / ~84 s single core)
  plus false alarms.
- Verdict for A: grind it; build the table only if `Q ≥ 10` targets
  share this exact family.

### Space B — masked template string (grey-map / WIF-shaped)

Trigger: grey-map extraction (Batch 09's leading lead) pins all but
`k` characters of a fixed template — e.g. 20-char mask-middle with
13 chars known, or a WIF-shaped template containing `9vw04` with `k`
unknown slots.

- `H_B(c) = HASH160(compressed_pubkey(scalar(c)))` where `scalar(c)`
  is the family's defined decode (Base58Check decode for WIF-shaped,
  or the extraction's defined char→scalar map); same reduction scheme
  as A over the unknown slots only.
- Charset/length worked example: Base58 unknown slots, `k = 7` ⇒
  `N = 58⁷ ≈ 2.2×10¹²` (≈2⁴¹). (`k = 6`: `3.8×10¹⁰`, grind ~1 h GPU.
  `k = 8`: `1.3×10¹⁴`, grind ~148 days GPU.)
- Chains: `t = 2¹²`, `m ≈ 1.6×10⁹`, ~52 GB; precompute ~7.7 days
  GPU at ~95% coverage vs ~2.6 days certain grind; lookup as in A.
- Extra strike against a table here: if the known template includes
  the Base58Check checksum characters and unknowns sit in the
  payload, ~all candidates fail checksum under a cheap double-SHA256
  pre-filter before any EC step — direct grind becomes hash-priced,
  not EC-priced, while rainbow chain steps still pay full EC cost
  (the reduction lands on arbitrary templates, most checksum-invalid,
  with no defined scalar). In that sub-case a table is not merely
  dominated, it is ill-defined without a validity-preserving
  reduction. Note also `N/2³² ≪ 1` expected checksum-valid candidates
  at `k = 7`, so that sub-case would itself falsify the template.
- Verdict for B: grind it (with checksum pre-filter where applicable);
  same `Q ≥ 10` condition for ever building.

## Verdict

- **Literal rainbow table: dead, final.** No `H`/charset/length was
  ever named, no invertible target hash is published, the images
  carry no parameters, an author-built table over the real space is
  astronomically impossible, and published tables have the wrong `H`.
  "Rainbow table" in the hints is a gesture/synonym (grind, brainwallet,
  or TMTO-with-BSGS), not a lookup instruction.
- **Conditional table if the space shrinks: still irrational for this
  puzzle at every `N`.** Single target ⇒ precomputation (~3N EC steps,
  ~95% coverage, tens of GB–TB storage, `t²` EC-priced lookup) is
  strictly dominated by direct grind (N steps, 100% coverage, no
  storage). No candidate-space size changes this; size only decides
  whether *either* approach is feasible (≈ ≤2⁴⁰ comfortable,
  2⁴⁰–2⁴⁸ a GPU/distributed decision, ≥2⁵⁶ neither — more constraint
  needed, cf. Batch 09 seat 088's ≥176-bit bar for BSGS).
- The two priced build plans above stand as the ready option if the
  exception conditions ever materialise (many same-family targets, or
  a pre-existing exact-`H` table surfaces). Until then: **do not build.**

## Next step

Spend effort on shrinking, not on tables: pin the grey-map extraction
(20-digit → 20-char → mask-middle, Batch 09) or a passphrase/template
family to an enumerable definition. The moment a family with
`N ≲ 2⁴⁸` is defined, direct-grind it counts-only in CI/GPU per
Batch 08 discipline; revisit TMTO only on a `Q ≥ 10` same-family
target set or discovery of a pre-existing table whose `H`, charset
and length match exactly — verifying that match before any lookup.
