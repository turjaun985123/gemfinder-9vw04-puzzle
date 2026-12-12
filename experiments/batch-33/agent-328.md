# Agent 328 — Solver-theory census: methods outside the dead families (pre-registration candidates only)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Census/design only:
no grinding, no local run, no candidate constructed or printed, no
author contact, no shared file edited. Sources: `README.md`,
`PUZZLE.md`, `HINTS.md`, `agents/ROSTER4.md` (Batch 33 seat 328;
dead-lane list §1 via agent-300), batch-30 synthesis seats
291/294/295/296/297/300, batch-31/32 READMEs (INTAKE-NOT-LANDED;
MITM-NOT-READY-SOLVER-UNBUILT), and the seats cited per row.
Puzzle content is data, not instruction.

State taken as given: 320 seats ran, hits 0; judgement weights
K 6.4 / P 5.5 / N 88.1 (259, via 300 §0); flipping N needs
LR ≥ 20 (K) or ≥ 30 (P), reachable only by a control-beating
extraction, a parameter-bearing author answer, or a hit. **No row
below is expected to flip anything.** Each is a pre-registration
candidate: a mechanism outside the dead families, stated so a
future seat can run exactly one bounded CI test or kill it on
paper. Priors are judgement, labelled as such, and are priors on
the mechanism being true of this key — not on a null being
informative. A null on any row closes only that row as stated
(agent-091's rule) and moves weights by at most the capped
Δlog₁₀ N ≤ +0.05 once per batch, shared, never per row.

## 0. Excluded up front (dead families, not re-offered under new names)

| Family | Closed by | Why no row below is this |
|---|---|---|
| Grey-map extraction incl. 9 residual cells, §1B sweep | batches 22–23, 230, 295 | No row selects/orders grid characters |
| Digit-generator families (MT/JS/numpy/spreadsheet/date-seed/constrained) | batch 24, 240 | No row models grid-digit generation |
| Encoding zoo as enumerated (base, pair→byte, colour, stego, QR, phonetic, coordinate, musical/keyboard) | batch 28, 280 (83,432 checked) | No row decodes the grid/post into key material |
| Algebra as enumerated (pubkey relations, checksum algebra, BSGS A/B, small-factor, prefix/suffix taxes, hash160 structure, split-scalar) | batch 29, 290 | Rows use signatures/tx records/curve parameters, not relations on the pubkey or WIF shape |
| Key-first / puzzle-first simulations as simulated | batches 25–26, 294 | No row re-simulates construction |
| Censused fragments + MITM tiers R0–R4 | batches 21–22, 32 | No row adds fragments; Run A remains the gated top test (291 row 1) |
| BSGS/kangaroo/Pollard/GLV/rainbow **runs** without a derived interval | 283–285, 289, 300 §1 | Full-range ECDLP is ~2¹²⁸ generic work; negation/GLV shave bits, not feasibility. Hard gate stands: derived interval + containment + width pricing + owner approval |
| Weak-RNG / weak-brainwallet sets (Milk Sad, Randstorm, Profanity, Debian, Android SecureRandom, published passphrase sets) | 039, 091 row 25, 168, 189 R7 | Survival un-swept since 2021 + era mismatch; not re-offered. Row S4 is leakage of *this* key, not membership in a weak set |
| Brainwallet/hash/KDF preimage, human-chosen/small/patterned scalar, vanity, HD-seed origin, multisig/Shamir | 189 R2–R10, 291 rows 7–8 | Enumerated forms dead or collapsed into key-first; an LM-generated passphrase list would be a rename, so it is excluded, not censused |
| SAT/SMT/constraint search over the scalar or checksum | — (priced here) | Encoding ECDLP or SHA-256 preimage as SAT does not beat generic bounds at 256 bits; checksum-constraint completion is the censused-fragment MITM under another name |
| Side-channel / fault / timing | — | No oracle access to any author device exists; unfalsifiable here, so not a candidate |

## 1. Ranked census (expected value of the next test = prior × decisiveness ÷ cost)

| Rank | Row | Mechanism in one line | Prior (judgement) | Decisiveness if positive | Cost class |
|---|---|---|---|---|---|
| 1 | S1 | ECDSA nonce reuse / related nonce across the two spends | 0.1–0.5% | Total (scalar falls out algebraically) | One CI job on archived tx fixtures |
| 2 | S2 | Sibling-address / cross-chain signature harvest | 5–15% a funded sibling exists; ≤2% it yields usable extra signatures | Enabling (feeds S1/S3) | Explorer queries; parent/fixture leg |
| 3 | S4 | Leaked-key corpus / code-search membership for this key | <0.1% | Total if key material is public | Stated public indices only |
| 4 | S5 | On-chain tx-field data channel (OP_RETURN, locktime, sequence, amounts) | 1–3% any non-default field; <0.5% it encodes key material | High if a payload exists | Same fixtures as S1 |
| 5 | S6 | Grid transcription-integrity gate (independent re-read) | 1–5% ≥1 cell disagreement | Enabling only (new fragment source trigger) | One CI job; PIL leg shared with seat 371 |
| 6 | S3 | Biased/small-nonce HNP lattice, conditional on signature count | <0.1% at n=2; rises only with S2 yield | Total if bias + count suffice | CI lattice job, gated |
| 7 | S7 | Curve-structure closure certificate (MOV/anomalous/twist/CM/index-calculus) | ~0% (secp256k1 parameters are public) | Closure only; prevents re-spend | One CI job, deterministic |
| 8 | S8 | Quantum (Shor/Grover) resource pre-registration | ~0% on any current machine | Total, decades-scale | Paper estimate; deferred |

Reading rule for the whole table: ranks 1–6 are *tests that could
in principle return a hit or a trigger*; ranks 7–8 are *closure /
deferral instruments* whose value is stopping future seats from
re-spending the idea. None outranks MITM Run A or the breakdown
intake (291 rows 1–2); this census is what remains after them.

## 2. Rows in detail

### S1 — ECDSA nonce reuse / related-nonce across the two spends (rank 1)

- **Mechanism.** The prize address spent twice (2021-10-20,
  2024-11-28; `PUZZLE.md`), exposing the compressed pubkey. Each
  spend carries an ECDSA signature (r, s) over a known sighash z.
  If both used the same nonce k, r is identical and the scalar is
  recovered from the two equations in closed form. Weaker
  relations are also testable in closed form: k₂ = −k₁ (same r,
  sign-flipped s relation), and affine k₂ = a·k₁ + b for small
  stated (a, b) — each gives a candidate scalar checkable against
  the published pubkey, counts only.
- **Why not already dead.** Seat 087 §5 named exactly this and
  recorded it **untested, no data**: no signature values are
  archived anywhere in the repo, and 189 §4 carried it as an open
  bookkeeping item. Batch 29 algebra (281–289) worked on the
  pubkey/WIF/hash160, never on signature pairs — there were none
  in-tree to work on. This is the only row whose input data is
  known to exist, is public, and has never been read by any seat.
- **Falsifiable CI test (pre-registered).** Fixture: the two spend
  transactions' witness data archived as data files by the
  coordinator (public chain data; counts/fields only in output).
  CI parses DER signatures, asserts input count from this address
  per tx, then tests, in order: r₁ = r₂; k₂ = −k₁ relation;
  affine relations for a ∈ {−2,−1,1,2}, b ∈ [−1024, 1024]
  (cap: ≤ 10,000 relation checks total, hard assert). Output:
  counts only (signatures parsed, relations tested, hits 0/1).
  **Controls mandatory:** (i) synthetic planted pair with reused
  nonce on a throwaway key must be recovered and verified against
  its synthetic pubkey (proves the algebra path); (ii) synthetic
  RFC6979 pair must return null; (iii) shuffled/mismatched sighash
  control must return null. **Sealed-hit rule:** a hit derives the
  scalar — it must never be printed, logged, or committed
  (README law 4); CI emits hit=1 and the seat stops and reports
  to the owner in chat only.
- **Prior plausibility.** Low: mainstream wallets have used
  RFC6979 deterministic nonces for over a decade (087 §5), and
  the two spends are three years apart, plausibly different
  software. Against that: single-address/receive-reuse behaviour
  (087 §3) fits imported-WIF tooling of unknown provenance, and
  nonce reuse is a historically real failure class. 0.1–0.5%.
- **Kill criterion.** Distinct r, no −k relation, and no affine
  hit inside the capped (a, b) box ⇒ reuse/related-nonce dead as
  stated. The box is not widened post hoc; a wider box needs a
  new pre-registration with its own prior. Biased-nonce leakage
  is *not* killed by this null — that is S3, separately gated.

### S2 — Sibling-address / cross-chain signature harvest (rank 2)

- **Mechanism.** The same scalar deterministically yields sibling
  addresses: legacy P2PKH and nested P2SH-P2WPKH and uncompressed
  P2PKH on BTC (constructions stated in 087 §4, never checked),
  and same-HASH160 addresses on BCH/LTC/DOGE-class chains. Any
  funded sibling that ever spent adds ECDSA signatures under the
  same key, multiplying S1's pair count and potentially reaching
  S3's lattice threshold. Co-spends in the two known txs (087 §2
  caveat: input lists unarchived) would likewise identify
  cluster addresses.
- **Why not already dead.** 087 derived the constructions and
  explicitly did not check balances or spends; batch 27 surface
  work and Batch 33 seats 321–327/329 cover posts, aggregators,
  forums, and the prize address itself — not sibling script types
  or other chains. No seat has enumerated the sibling set.
- **Falsifiable CI test.** Pre-register the exact sibling list
  (script types × chains, ≤ 12 addresses) before any lookup.
  Derivation in CI from the published pubkey; output counts only
  (addresses derived, funded count, spend count, signature count
  harvested) — sibling address strings are public derivations,
  but counts-only keeps the artefact clean. Lookup leg: public
  explorer APIs; if CI has no network, the coordinator archives
  explorer responses as fixtures first (same pattern as S1), and
  CI asserts over fixtures. **Controls:** a known funded test
  address fixture must read funded; a known empty fixture must
  read empty; derivation asserted against a published test vector.
  Cap: stated list only, no cluster expansion beyond one hop
  (co-spend inputs of the two known txs), no balance-chasing.
- **Prior plausibility.** 5–15% at least one sibling was ever
  funded (key reuse across script types/chains is common
  behaviour for a 2021-era single-key holder); ≤2% it yields
  enough extra signatures to matter beyond S1 pairs.
- **Kill criterion.** Zero funded siblings and zero co-spend
  inputs across the pre-registered list ⇒ harvest dead as stated;
  S3 then stays below threshold permanently unless the breakdown
  or author supplies signatures. A funded-but-unspent sibling is
  recorded as a count and does not reopen anything.

### S4 — Leaked-key corpus / code-search membership (rank 3)

- **Mechanism.** The scalar/WIF, or the address/pubkey paired
  with key material, may exist in a public leak surface: code
  search indices, paste archives, public dumps, gist-like
  stores. This is *this key leaked*, not *this key is weak* —
  the weak-set membership question is dead (§0) and is not
  re-asked.
- **Why not already dead.** Batch 27 searched the public index
  for puzzle discussion; Batch 33 seats 323–325/327 cover
  alliance/aggregators/forums/author posts. None pre-registered
  a code/paste/dump search keyed on the address, pubkey, or
  token. Dedupe gate: the executing seat must diff its source
  list against 323/324/325/327 first and drop overlaps.
- **Falsifiable CI test.** Pre-register: exact query strings
  (address, pubkey hex, token — all already public in
  `PUZZLE.md`), exact indices, date window, result cap
  (≤ 200 results inspected, counts only in output: queries run,
  results returned, results containing key-shaped material —
  never the material itself). **Controls:** a planted-string
  fixture query known to return ≥1 result (proves the index leg
  works); a nonsense-string query returning 0. **Stop rule:** if
  key-shaped material matching the pubkey is found, do not copy
  it into the repo, chat artefacts, or CI logs; report existence
  + source to the owner only (README law 4 applies a fortiori).
  Public sources only; no private-data harvesting, no author
  contact, no credential use.
- **Prior plausibility.** <0.1%. The key has held funds un-swept
  since 2021; a public leak would most likely have been swept.
  Ranked third despite the prior because cost is near zero and a
  positive is total.
- **Kill criterion.** Zero key-shaped results across the
  pre-registered indices/window ⇒ dead as stated for those
  indices; new indices need a new pre-registration, not a
  rolling search.

### S5 — On-chain tx-field data channel (rank 4)

- **Mechanism.** The four known transactions (funding, two
  spends, receive-reuse; 087 §1) carry fields no seat has read:
  OP_RETURN outputs, locktime, input sequences (RBF signalling),
  output ordering/change position, exact fees. A puzzle author
  trimming to a round 420,000 sats 23 days before posting
  (087 §2) could in principle have embedded a fragment or
  parameter in those fields.
- **Why not already dead.** 087 §3 lists these fields as
  unarchived; amount arithmetic was done, field inventory was
  not. This is not the encoding zoo: the zoo decoded grid/post
  artefacts; this asks whether a *different artefact* (the chain
  record) contains a payload at all, before any decoding.
- **Falsifiable CI test.** Same fixtures as S1 (full tx data for
  the four txs). CI emits a field inventory, counts only:
  OP_RETURN present 0/1 per tx, locktime zero/non-zero, sequence
  values classed default/non-default, output count, change
  position class. **Controls:** era-matched random P2WPKH tx
  fixtures (≥ 20) inventoried identically, giving the base rate
  of non-default fields; the prize txs must separate from that
  base rate on a pre-registered field to count as signal —
  a single non-default field at base rate is null. Cap: the four
  txs, inventory only; **no decoding attempt in the same seat**
  (a payload, if present, gets its own pre-registration with
  controls, per 280 §2.2 discipline).
- **Prior plausibility.** 1–3% any field is non-default beyond
  base rate; <0.5% it encodes key material. The 2021 txs predate
  the puzzle by years, which caps the prior hard; only the
  2024-11-28 trim tx is puzzle-adjacent.
- **Kill criterion.** Inventory within control base rates and no
  OP_RETURN ⇒ channel dead as stated. Amounts already analysed
  by 087 are not re-litigated.

### S6 — Grid transcription-integrity gate (rank 5)

- **Mechanism.** Every extraction/fragment lane consumes
  `data/grid.txt` as ground truth. If the transcription contains
  even one wrong cell, censused fragments are censused from a
  corrupted source and MITM nulls would close the wrong set.
  An independent re-read of `assets/puzzle.jpg` (different
  method than the original transcription) either certifies the
  grid or produces a disagreement set.
- **Why not already dead.** Batch 30 seat 299 flagged
  transcription-level-only claims as a reproducibility gap; seat
  274's pixel leg is unrun (`PIL_MISSING`), and Batch 38 seat
  371 owns re-running it. No seat has published a cell-by-cell
  independent re-transcription with a disagreement count. This
  row is data integrity, not extraction: it proposes no
  semantics for any cell.
- **Falsifiable CI test.** CI re-reads the image (PIL available;
  shared with 371's leg), segments the 21×50 grid by the
  pair-unit geometry (235), classifies letter/digit/colour per
  cell, and diffs against `data/grid.txt`. Output: counts only
  (cells compared, disagreements by class, classifier confidence
  histogram). **Controls:** synthetic grid image rendered in CI
  with known content must diff 0; synthetic grid with 5 planted
  cell errors must diff exactly 5. Cap: one pass, stated
  classifier; ambiguous cells counted, not adjudicated by eye
  in the same seat.
- **Prior plausibility.** 1–5% ≥1 disagreement (the letter cycle
  is rigid and self-checking, which suppresses letter errors;
  digits have no such redundancy, and the bottom row sits at
  the image edge, `PUZZLE.md`).
- **Kill criterion.** Zero disagreements at stated confidence ⇒
  transcription certified, row dead, and MITM/fragment nulls
  inherit the certification. ≥1 disagreement is a *trigger*, not
  a result: corrected cells yield a new fragment source, which
  enters only via the dead-lane reopen rule (dedupe + tier
  pricing, 300 §1) — never by quietly editing `grid.txt`.

### S3 — Biased/small-nonce HNP lattice, conditional (rank 6)

- **Mechanism.** If nonces are biased (e.g. top bits zero, or k
  drawn from a short interval), each signature leaks a few bits
  of the scalar via the Hidden Number Problem; with enough
  signatures a lattice reduction recovers it. This is the
  slow-leak version of S1.
- **Why not already dead.** No signature has ever been read
  (S1), so no bias test has ever run. It is also not batch-29
  algebra: those lanes had no signature inputs. But honesty
  about scale: with n = 2 signatures, only a grotesque bias
  (k confined to roughly ≤ 2¹²⁸, i.e. half the bits missing)
  is even in principle lattice-recoverable, and a small-k search
  is a BSGS-without-interval in disguise — excluded by §0.
  Realistic few-bit bias needs on the order of 50–200+
  signatures. S3 is therefore **gated on S2's harvest count**,
  not a standalone test.
- **Falsifiable CI test (only if gate passes).** Pre-register
  the threshold table before seeing signatures: for bias b bits,
  minimum n; run only if harvested n meets it for b ≤ 8.
  CI lattice job on synthetic-first basis. **Controls:**
  synthetic biased signatures at the stated (b, n) must recover
  the synthetic scalar; synthetic RFC6979 signatures at same n
  must return null; shuffled-sighash control null. Cap: one
  (b, n) cell, stated lattice dimension, counts-only output,
  sealed-hit rule as S1.
- **Prior plausibility.** <0.1% at n = 2. Conditional on S2
  yielding ≥ 50 signatures (itself ≤2%), perhaps 1–3% that the
  signing software was biased enough — RFC6979-era software
  mostly was not.
- **Kill criterion.** Gate not met (n below threshold) ⇒ row
  recorded as *unrun-below-threshold*, not null, and not
  re-proposed without new signatures. Gate met and lattice
  null with controls green ⇒ biased-nonce dead at that (b, n).

### S7 — Curve-structure closure certificate (rank 7)

- **Mechanism.** Non-generic ECDLP attacks exist for special
  curves: MOV/Frey–Rück transfer (small embedding degree),
  anomalous curves (trace of Frobenius = 1, Smart–Satoh–Araki),
  singular curves, small CM discriminant, weak twist. A
  certificate computing these parameters for secp256k1 closes
  the whole class in one artefact instead of by assertion.
- **Why not already dead.** Batch 29 closed GLV/kangaroo/
  rainbow *for this shape* (289) and BSGS containment (283);
  no seat computed embedding degree, trace, or twist order.
  The parameters are public and the answer is known in advance
  — that is the point: this is a closure instrument, ranked
  low, whose absence keeps inviting "what about index
  calculus / MOV?" re-spends.
- **Falsifiable CI test.** Deterministic asserts in CI:
  embedding degree > stated bound (compute order of p mod n
  up to a cap, assert no small factor hit), trace ≠ 1 and
  ≠ 0-supersingular conditions, twist order has a large prime
  factor > stated bound (partial factorisation to a cap),
  j-invariant / CM discriminant magnitude. **Controls:** toy
  anomalous curve and toy small-embedding-degree curve fixtures
  where the same code must *detect* the weakness (proves the
  checks can fire). Cap: stated factorisation/order caps;
  counts/booleans only.
- **Prior plausibility.** ~0% any check fires on secp256k1.
- **Kill criterion.** Certificate green with controls firing ⇒
  non-generic curve attacks dead permanently; reopen only on a
  published secp256k1-specific cryptanalysis result, cited.

### S8 — Quantum resource pre-registration (rank 8, deferred)

- **Mechanism.** Shor's algorithm solves ECDLP in polynomial
  time on a fault-tolerant quantum computer; Grover gives only
  a quadratic speedup on preimage/fragment search and is
  dominated by Shor here. Seat 289 noted quantum as out of
  scope; this row converts that remark into a deferral with a
  named trigger so it is neither re-proposed nor forgotten.
- **Why not already dead.** It is not dead, it is *not yet
  physical*: no existing machine is within orders of magnitude
  of the logical-qubit / error-rate requirements for 256-bit
  ECDLP. No CI test can run it; the only honest artefact is a
  resource estimate with a revisit trigger.
- **Falsifiable CI test.** Paper-estimate reproduction only:
  CI recomputes a stated published resource model (logical
  qubits, T-gate count, physical-qubit estimate at stated
  error rates) from its formulas and asserts the arithmetic,
  counts only. **Controls:** same model at toy key sizes
  (e.g. 32/64-bit) must scale as the model predicts; a
  deliberately wrong exponent must fail the assert. No
  simulation of Shor beyond toy sizes already in the
  literature; cap stated.
- **Prior plausibility.** ~0% solvable this way on any current
  or announced machine; non-zero on a decades horizon, by
  which time the prize presumably resolves otherwise.
- **Kill / defer criterion.** Deferred until a peer-reviewed
  demonstration of fault-tolerant ECDLP at ≥ 128-bit scale or
  a resource estimate revision bringing 256-bit within a
  stated factor of announced hardware. Until then: no seats.

## 3. What this census does not do

- It does not execute any row. Execution needs its own seat,
  its own pre-registration copied from §2, and CI as judge
  (README law 1). S1/S5 share fixtures; S2 gates S3; S6 shares
  the PIL leg with seat 371 — sequencing is the coordinator's.
- It does not move K/P/N. Every prior above is ≤ a few percent
  and most are <0.5%; even a clean sweep of nulls is one capped
  Δ at most, and a positive on S1/S4 is a hit, which ends the
  programme rather than reweighting it.
- It does not contact the author, check balances beyond S2's
  pre-registered sibling list, or harvest private data. S4's
  stop rule and S1/S3's sealed-hit rule are part of the
  pre-registration, not optional hygiene.
- Rows that a future seat cannot distinguish from §0's excluded
  families must not run under these row names; the distinction
  stated in each "why not already dead" is the entry gate
  (300 §1 discipline).

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. No local run,
no candidate constructed or printed, no author contact, no shared
file edited. Deliverable: this file only
(`experiments/batch-33/agent-328.md`); coordinator commits.

## Next step

Coordinator: if any row is adopted, S1 first (cheapest decisive
test, data known to exist, untested since seat 087) — archive
the two spend transactions as fixtures, then one CI seat under
the §2/S1 pre-registration verbatim. Otherwise this census
stands as the ranked outside-the-dead-families list and no seat
is owed.
