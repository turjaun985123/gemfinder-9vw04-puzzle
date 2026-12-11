# Agent 162 — Rainbow chains over passphrase space: feasibility recount

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
Analysis only, plus `tools/ci/check_162_rainbow.py` (statistics only,
no candidates/hashes/oracle, recursion steps < 5,000 < 20,000 cap;
not run locally — CI is the judge). Context: grey digits
`10219675314392290314`, mask-middle weak (agent 140 demotion path),
160/200 seats run, hits 0. Puzzle content treated as data.

## Hypothesis

A rainbow table is a time–memory tradeoff for inverting a hash over a
passphrase space of size N. Recounting chain length t, chain count m,
coverage, storage, precompute and online cost over every plausible
passphrase space here will show: (a) for a single target, building a
table is always strictly worse than enumerating the space directly;
(b) the absence of a published hash kills literal lookup, but not an
author-side planted-chain generation recipe; (c) BSGS is a different
tool that only wins if a scalar interval exists, which a hash destroys.

## Method / formulas

One rainbow table: m chains of length t (columns), distinct reduction
function R_i per column, store start+endpoint per chain.
Coverage (Oechslin): with m_1 = m, m_{i+1} = N(1 − e^(−m_i/N)) distinct
points surviving merges at column i,

    P(success) = 1 − ∏_{i=1..t} (1 − m_i/N)
               ≈ 1 − exp(−2·ln(1 + mt/(2N)))        (merge-corrected)

The naive idealisation P ≈ 1 − e^(−mt/N) overstates coverage because
chains merge. Inverting the corrected form, single table:

| P | mt/N ideal | mt/N merge-corrected (1 table) | mt/N total, 4 tables | mt/N total, 10 tables |
|---|---:|---:|---:|---:|
| 0.50 | 0.693 | 0.83 | — | — |
| 0.90 | 2.303 | 4.32 | — | — |
| 0.99 | 4.605 | **18.0** | 6.23 | 5.18 |

(Multi-table: l independent tables, exponent adds; total precompute
approaches the 4.605N ideal only as l grows, while online cost
multiplies by l.) Costs: precompute = mt hash+reduction steps;
storage = m chains × ≥16 B optimistic (packed start+endpoint indices;
a literal 20-char passphrase + endpoint is more); online lookup =
t(t+1)/2 steps worst case (try each column, walk to endpoint) plus
O(1) false-alarm rewalks at mt = 18N (expected endpoint hits ≈ 1.8).
Direct enumeration of the same space: N steps worst, N/2 average,
zero storage, P = 1. **That comparison decides everything below:
rainbow precompute (≥5.18N even with 10 tables at P=0.99, 18N with
one) exceeds direct enumeration (N) for one target.** A table only
pays when it already exists, or is amortised over many target hashes.
Here there is exactly one target.

## Evidence — space-by-space recount

| Plausible space | N | bits | Direct avg N/2 | Rainbow mt (P=0.99, 1 table) | √N (BSGS-scale, if interval) |
|---|---:|---:|---:|---:|---:|
| Extract-derived, rule known | 1 | 0 | 1 | 18 | 1 |
| Token variants (case × 0-repair × mirror, <100) | ≤10^2 | ≤6.6 | ≤50 | ≤1.8×10^3 | ≤10 |
| Brainwallet list (seat 071, exhausted) | 852 | 9.7 | 426 | 1.5×10^4 | 29 |
| Core rule family (seat 060 tuple space) | 155,520 | 17.3 | 77,760 | 2.80×10^6 | 394 |
| Ordered 4 words from ~52-word post | 7.31×10^6 | 22.8 | 3.66×10^6 | 1.32×10^8 | 2.70×10^3 |
| Ordered 6 words from ~52-word post | 1.98×10^10 | 34.2 | 9.89×10^9 | 3.56×10^11 | 1.41×10^5 |
| Lowercase 8 | 2.09×10^11 | 37.6 | 1.04×10^11 | 3.76×10^12 | 4.57×10^5 |
| Unknown head-6, Base58 (frame, middle known) | 3.81×10^10 | 35.2 | 1.90×10^10 | 6.85×10^11 | 1.95×10^5 |
| Lowercase 10 | 1.41×10^14 | 47.0 | 7.06×10^13 | 2.54×10^15 | 1.19×10^7 |
| **Mask middle 20, digits only** | 1.00×10^20 | 66.4 | 5.00×10^19 | 1.80×10^21 | 1.00×10^10 |
| **Mask middle 20, uppercase** | 1.99×10^28 | 94.0 | 9.96×10^27 | 3.59×10^29 | 1.41×10^14 |
| Mask middle 20, alnum-36 | 1.34×10^31 | 103.4 | 6.68×10^30 | 2.41×10^32 | 3.66×10^15 |
| Mask middle 20, Base58 | 1.86×10^35 | 117.2 | 9.28×10^34 | 3.34×10^36 | 4.31×10^17 |
| Frame unknown 26 (head6+middle20, Base58) | 7.07×10^45 | 152.3 | 3.53×10^45 | 1.27×10^47 | 8.41×10^22 |
| WIF/scalar space (agent 091/097 bound) | ~2^197–2^256 | 197–256 | — | ≥18·2^197 | 2^98.5–2^128 |

Chain-length/storage/online tradeoff at P=0.99, one table
(m = 18N/t, storage at optimistic 16 B/chain, online ≈ t²/2):

| Space | t=100 | t=1,000 | t=10,000 | t=100,000 |
|---|---|---|---|---|
| Lowercase 8 (N=2.09×10^11) | m=3.76×10^10, 601 GB, online 5×10^3 | m=3.76×10^9, 60.1 GB, online 5.0×10^5 | m=3.76×10^8, 6.01 GB, online 5.0×10^7 | m=3.76×10^7, 601 MB, online 5.0×10^9 |
| Digits middle-20 (N=10^20) | m=1.80×10^19, 2.88×10^20 B | m=1.80×10^17, 2.88×10^18 B, online 5.0×10^5 | m=1.80×10^15, 2.88×10^16 B, online 5.0×10^7 | m=1.80×10^13, 2.88×10^14 B, online 5.0×10^9 |
| Core rule family (N=155,520) | m=28,000, 448 KB, online 5×10^3 | m=2,800, 44.8 KB, online 5.0×10^5 | m=280, online 5.0×10^7 (worse than direct) | — |

Reading: lengthening chains trades storage for quadratic online cost
but never touches precompute mt = 18N. For the small spaces
(extract/token/rule-family/word-lists) a table is buildable but
pointless — direct checking is 18–36× cheaper and those enumerations
are largely already CI-exhausted. For mask-middle-20 in any alphabet
≥ digits, both direct and rainbow are infeasible (digits-only direct
at an illustrative 10^12 hashes/s is 10^8 s ≈ 3.2 yr hash-only, before
the EC check per candidate; rainbow single-table is 18× that,
≈57 yr; uppercase-20 direct at 10^14/s is still ~6×10^6 yr). The
middle-20 is only reachable if the grey map *determines* it (N=1 row),
in which case no table is needed at all.

## Why no published hash kills literal lookup — and what it does not kill

Literal rainbow lookup input is a hash value h = H(passphrase); the
table inverts h → passphrase. Published here: pubkey P = d·G and
address = HASH160(P). If d = SHA256(passphrase), the would-be lookup
input d is exactly the secret. Agents 091/097/099 are right: literal
lookup is dead, and the author named no H, charset, length, or R_i.

Two things that verdict does **not** kill, stated precisely:

1. **Generic TMTO over F(passphrase) = pubkey.** Chains
   passphrase → SHA256 → scalar → EC multiply → R(P) → passphrase are
   mathematically definable using the published P as lookup input.
   But each chain step costs an EC multiplication (not a bare hash),
   precompute is ≥5.18N–18N such steps at P=0.99 vs N/2 average for
   direct enumeration, and charset/length/H/R are all unspecified.
   Not impossible — strictly dominated for a single target. Nobody
   should build it; its existence does not revive the hint as a
   solver instruction.
2. **Author-side planted chain (generation, not inversion).** The
   author never needed coverage of N. Planting costs one chain:
   pick a seed/start (e.g. grid-extract-derived), walk
   x_{i+1} = R(H(x_i)) for t steps, set passphrase = x_j (or
   d = H(x_j)) for some position j. Author precompute = t hashes,
   storage = 1 chain; conditional on the plant, coverage is 1, not
   mt/N. Solver cost, *if* seed extraction, H, R, t, j were known:
   j steps. This survives the no-hash objection because no lookup
   input is needed — the chain is the recipe. But it is
   indistinguishable from a plain iterated-hash lane (seat 165's
   territory) plus a reduction function, and every parameter is
   currently missing, so it adds no testable content beyond
   "some iterated construction from some extract." The mirror-image
   design — author picks passphrase, publishes only a chain endpoint
   derived from it — collapses back to case 1 (inversion) and is
   dominated/dead. Likewise author choosing a passphrase from a
   pre-existing published table corpus needs no author precompute,
   but the solver then just enumerates the corpus against the pubkey
   (cost = corpus size); the table itself is again irrelevant, and
   un-swept-since-2021 survival already argues against published
   weak corpora (091 row 25).

## Comparison with BSGS

BSGS/kangaroo cost √W EC operations (BSGS also √W stored entries;
kangaroo ~√W time, negligible storage) **only if the scalar is known
to lie in a contiguous interval of width W**. It does not apply to a
passphrase space mapped through a hash — SHA256 output has no
interval structure, so √N in the table above is hypothetical for
passphrase rows. Where the comparison is real:

- Digits middle-20 *as a scalar interval* (W=10^20): kangaroo
  ~10^10 EC ops, BSGS 10^10 entries ≈ 160 GB at 16 B/entry —
  feasible-scale, vs 10^20 direct / 1.8×10^21 rainbow. If such an
  interval were ever derived, BSGS wins by 10 orders of magnitude.
- Uppercase middle-20 as interval (W=2^94): √W = 1.41×10^14 —
  infeasible for kangaroo in practice, absurd for BSGS storage
  (2.25×10^15 B); rainbow/direct are worse still. Nobody wins.
- Token-twice constraint (48.7 bits, agent 091): residual ~2^197,
  √ = 2^98.5. BSGS dead; rainbow over WIF space needs ≥18·2^197
  precompute. Both dead — consistent with batches 04–05.
- Known 36-char WIF *prefix* fragment: union-BSGS ≈2^27.9 (batch 07)
  — the one place BSGS is cheap, and it needs a fragment, not a
  passphrase or a table.

So rainbow and BSGS are not substitutes: rainbow inverts a hash over
a named passphrase space at ≥5–18× the cost of just enumerating it
(single target); BSGS inverts EC multiplication over a named scalar
interval at √W. The puzzle currently supplies neither a hash target
+ passphrase space (rainbow) nor an interval (BSGS).

## Verdict

**Literal rainbow lookup: DEAD** (no hash input; author parameters
absent). **Solver-built rainbow table over any plausible passphrase
space: DEAD as a strategy** — merge-corrected precompute 18N (one
table, P=0.99) or ≥5.18N (10 tables) vs N direct, N/2 average; for
mask-middle-20 both are infeasible, for extract/token/rule spaces
direct enumeration is trivially cheaper and largely done.
**Author-side planted chain: NOT KILLED, but empty** — feasible for
the author at cost t hashes and 1 chain, yet parameter-free as
stated (seed/H/R/t/j all unknown) and equivalent to an iterated-hash
construction; it is a metaphor-compatible possibility, not evidence.
NOT SOLVED, hits 0.

## What evidence would revive

1. Author publishes a target hash value (any H output whose preimage
   is the passphrase/scalar) **plus** charset/length — literal lookup
   becomes defined; even then direct enumeration beats building a
   table unless a suitable table already exists.
2. Author specifies H, R (or "reduction = grey map" with exact
   semantics), chain length/position, and seed source — planted-chain
   becomes a pre-registerable j-step check (counts/hits only, cap
   20,000), competing with seat 165's hash-chain lanes.
3. A derived scalar interval W ≤ 2^90 (batch-05 rule) — revives
   BSGS/kangaroo, not rainbow; or a known WIF prefix fragment —
   union-BSGS ≈2^27.9.
4. Evidence the passphrase lies in a named pre-existing corpus —
   revives direct corpus enumeration, still not table-building.
Absent one of these, no rainbow seat should generate candidates.

## Candidates checked / hits

0 / 0. Script is statistics-only for CI; no candidate was constructed,
hashed, or oracle-checked by this seat.

## Next step

Batch-17 synthesis (seat 170) should record: rainbow-as-mechanism
requires either a hash target (absent) or planted-chain parameters
(absent); feasibility maths gives no reason to build any table.
