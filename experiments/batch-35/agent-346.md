# Agent 346 — Batch 35 — Rainbow-table utility formalisation

Date: 2026-12-12. Puzzle: GemfinderOfX `9vw04`, 0.0202076 BTC.
Read: `HINTS.md` (rainbow records), `PUZZLE.md`, `agents/ROSTER4.md`
batch 35, seats 161/162/167/169/170 (batch 17), 193/306/335
(demotion carried; hint-media provenance). Script:
`tools/ci/check_346_rainbow.py` (pure stdlib, arithmetic/counts only,
no candidate constructed/hashed/checked). **Not run locally — CI is
the judge; numbers below are closed-form derivations the script
re-derives, unverified until CI prints them.**
Laws honoured: no local runs, no grinding/lookup runs, counts only,
no author contact, no shared-file edits, no commit.

**Candidates checked: 0. Hits: 0. NOT SOLVED.**

## 1. What "utility" would have to mean (the formal object)

The author asserted utility without naming it: "the main thing is
utility of the repeated hints '🌈'" (2026-11-24), "Rainbow table my
friend 😊" (2026-12-08), gradient table + `#` plate (2026-11-24,
`assets/table.jpg`), textbook H/R1–R3 chain diagram (2026-12-08,
`assets/chains.jpg`), against the early negation "I don't really
like rainbows" (2024-12-22, repeated 2025-01-04/13). Seat 170
demoted rainbow to **vocabulary-only** after batch-17 CI closed
all-zero (53,247 oracle-checked, hits 0); seats 193/306 carry that
verdict unchanged. This seat does not re-open lanes. It formalises
the *only* question left: under what specification would a rainbow
table have utility here at all, and what would falsify each
specification?

A rainbow table is not a hint-shaped object; it is a tuple. Utility
exists only if **every** slot is filled from a sourced parameter:

```
U = (X, F, y*, {R_i}, m, t, E, online, verify)
X      candidate/keyspace the secret was drawn from, |X| = N
F      function chains iterate, F : X -> Y
y*     published target value, y* = F(x*) for the secret x*
R_i    reduction functions R_i : Y -> X, one per column i=1..t
m, t   chain count, chain length (columns)
E      stored endpoints {(start_j, end_j)}, j=1..m
online reduce y* from each column, walk to an endpoint in E,
       replay that chain, verify the predecessor against the oracle
```

Three necessary conditions, each independently checkable:

1. **Lookup input exists.** Online phase starts from `y*`. No `y*`,
   no lookup, at any table size (seat 170 §2).
2. **Endpoints exist or are buildable at a profit.** `E` is either
   supplied (in an artefact / pre-existing table) or built by the
   solver at precompute cost `mt` chain steps.
3. **Dominance.** Building must beat the alternatives for *this*
   target count: direct enumeration (`N` worst, `N/2` average, zero
   storage, P=1), BSGS/kangaroo (`~sqrt(W)` EC ops, only with a
   sourced interval/fragment), or fragment MITM. A table that costs
   more than enumerating `X` has negative utility however correctly
   it is built.

Condition 3 is where single-target rainbow tables die in general,
before any puzzle specifics (§3). The surviving utility shapes are
exactly those where the table cost is **sunk** (someone else built
it, or the grid already is it) or the direction is **reversed**
(author planted a chain forward; solver replays, never looks up).

## 2. What exactly would be looked up? (target inventory)

Everything published, classified as a candidate `y*`:

| Published value | As `y* = F(x*)` for | Lookup definable? |
|---|---|---|
| Compressed pubkey `039d7ce8…3475b` (PUZZLE.md) | `F = EC∘H`, `x` = passphrase/frame, `H` = brainwallet-style hash | Yes, generic TMTO only (class R2): chains must pay one EC multiplication per step; `R_i` reduces pubkey bytes back into `X` |
| P2WPKH address / its HASH160(pubkey) payload | `F = HASH160∘EC∘H` | Yes, same R2 with cheaper-to-state `y*`; step cost unchanged (EC inside `F`). Note for the record: a hash *value* is published, but it is a hash of the pubkey, not of the candidate — it does not revive literal password lookup (R1), because reducing it requires inverting EC+HASH160 jointly, which is R2's chain function, not a password hash |
| Scalar `d` itself (= `SHA256(passphrase)` under brainwallet shape) | `F = SHA256`, `X` = passphrase space | **No — `d` is the secret.** This is the textbook rainbow input and it is exactly what is not published. R1 cannot start |
| WIF string / mask frame `******9vw04…9vw04` | — | No: frame is a shape constraint on `x*`, not an image of it under any `F` |
| Grid (1,050 chars, 525 letter–digit pairs) | `E` itself? | Only as supplied endpoints (R5); capacity-bounded in §4 |
| `#` plate / gradient table image | — | No values: seat 169 census = one `#`, one plate, zero digits/letters/parameters; seat 335: `table.jpg` provenance open (~0.5 stock), `chains.jpg` stock textbook (~0.85). A pun supplies the *symbol* for hash, no `F`, `X`, `m`, or `t` |
| H/R1–R3 diagram labels | `t = 3`? | Generic textbook slots (170/306/335). Literal `t=3` priced in §4 anyway, so the reading is closed arithmetically, not by assertion |

So the lookup question has a sharp answer: **the only definable
lookup is R2 (generic TMTO against the pubkey), and the textbook
lookup the hint names (R1) has no input.** Every other class below
either avoids lookup (R0/R4/R5) or outsources the table (R3).

## 3. Table size vs keyspace arithmetic (the dominance bound)

Merge-corrected single-table coverage (Oechslin; seat 162, re-derived
in the CI script): with `x = mt/N`,

```
P(success) = 1 - (1 + x/2)^-2,   x = 2*((1-P)^-0.5 - 1)
P=0.50 -> mt = 0.83N    P=0.90 -> mt = 4.32N    P=0.99 -> mt = 18.0N
```

Storage `= m` chains × ≥16 B optimistic (packed start+endpoint
indices; literal strings cost more). Online `≈ t(t+1)/2` steps
(try each column) plus false-alarm rewalks. Direct enumeration of
the same `X`: `N/2` average steps, P=1, no storage.

Consequences, stated as utility pricing:

- **Solver-built table, one target: strictly dominated.** At P=0.99
  precompute is `18N` = 36× direct-average cost, for a 1% failure
  chance direct enumeration does not have. Even 10 independent
  tables (`mt ≈ 5.18N` total, seat 162) cost >10× direct average.
  Lengthening `t` trades storage for quadratic online cost and never
  touches `mt`. There is no `(m,t)` point with positive utility.
- **Amortisation break-even:** a built table pays only across
  `k` targets with `k·N/2 > mt + k·t²/2`, i.e. `k > 36` targets at
  P=0.99 single-table (online term only raises `k`). This puzzle has
  exactly one target. Utility therefore requires the table to
  pre-exist (R3), be already in the post (R5), or not be a lookup
  table at all (R0/R4).
- **Variant multiplicity multiplies precompute.** `X`, `F` (hash
  choice, encoding), and `{R_i}` must all be guessed exactly before
  building; each wrong variant's table is worthless (seat 167).
  With `V` live variants, effective precompute is `V·mt` for the
  same P, or P divides by `V` for one table. No rainbow record
  sources any of `X/F/R_i`, so `V` is large and unpriced-by-hint —
  the arithmetic above at `V=1` is already the flattering bound.

Keyspaces on offer, with the P=0.99, `t=1000` storage point
(script-re-derived; `m = 0.018N` chains):

| `X` | bits | Solver-built table verdict |
|---|---:|---|
| Extract/rule family (155,520; seat 162) | 17.3 | Buildable, pointless: direct is 36× cheaper; largely CI-exhausted |
| Lowercase-8 passphrase | 37.6 | Buildable in principle, dominated; no `y*` for R1, EC-step cost for R2 |
| Head-6 Base58 (middle known) | 35.2 | Direct-trivial; table utility zero |
| Mask middle-20, digits | 66.4 | `m≈1.8e18` chains, `≈2.9e19` B at 16 B/chain; precompute `18e20` steps. Dead |
| Mask middle-20, uppercase-26 | 94.0 | Dead by ~28 orders past digits row |
| Mask middle-20, alnum-36 / Base58 | 103.4 / 117.2 | Dead; also past programme scale rule (run ≤2^90, refuse >2^110; seats 091/099) for direct, worse for table |
| Head-6+middle-20 Base58 | 152.3 | Dead |
| Token-twice residual / scalar space | ~197 / ~256 | Dead; BSGS also dead without interval/fragment (seat 162) |

## 4. Endpoints: could the post already contain `E`? (R5 capacity)

If the grid *is* the table (cost sunk, dominance condition waived),
utility is bounded by how many `(start, end)` pairs 1,050 characters
can encode. Raw upper bound, structure ignored (flatters R5):
`1050·log2(36) ≈ 5,428` bits. An endpoint pair over `X` needs
`2·log2(N)` bits:

| `X` | bits/pair | max chains in grid | coverage at literal `t=3` |
|---|---:|---:|---:|
| Middle-20 digits (66.4 bits) | 133 | ≤40 | `mt/N ≈ 1.2e-18`, P≈0 |
| Middle-20 uppercase (94.0 bits) | 188 | ≤28 | P≈0 |
| Middle-20 Base58 (117.2 bits) | 234 | ≤23 | P≈0 |

Even granting `m=525` (one chain per grid pair, endpoints encoded
for free — impossible, but bounding) and literal `t=3` from R1–R3:
`mt=1,575`, giving P≈1.0% against the smallest priced space
(rule family, N=155,520) and P≈0 against every mask/passphrase
space above. Raising `t` is not free either: online cost `t²/2`
and the author would have had to compute `mt` steps to plant `E`;
at `m=525`, P=0.99 against digits-middle needs `t≈3.4e18` author
steps. **R5 is capacity-dead for every `X` large enough to need a
table, and unnecessary for every `X` small enough to fit.** The
grid's letter–digit pairs are also the wrong shape for endpoints:
colour is a function of letter (zero extra bits, seat 170 §3.3),
and no pair structure separates start from end.

## 5. Reduction-function sources (where could `{R_i}` come from?)

`R_i : Y -> X` must be specified exactly; "a reduction function"
is a family, not a function. Every source the record offers:

| Source | What it would define | Sourced? | Status |
|---|---|---|---|
| Textbook arbitrary `R_i` (truncate/mod-`N`/charset-map, column-salted) | Any `R_i`; solver-invented | No — diagram shows generic slots | Multiplicity `V` unbounded; a hit would be luck over variants, a null closes nothing. Not a lane |
| Grey digits (20-digit `O`-pair sequence; 2026-12-11 "map… which characters to take, and in what order") | `R` = grey-select/order applied to hash output (seat 161's R1/R2/R3 formalisations) | Partially: operation named for grid extraction, never for hash reduction; postdates rainbow records by ~2 years | Enumerated all-zero in batch 17 (161 lanes + controls). Relabelling grey extraction "R" adds zero bits (170 rank 8) |
| Colour order / 5 pair colours / gradient spectrum | Column order or `R_i` selection by colour | No: colour = f(letter), pink non-spectral, gradient continuous with no bands (169) | Zero-bit attribute; orderings are conventions testable only vs shuffled controls (170 §5.2(g)); enumerated dead (163) |
| Grid alphabet (A–Z + digits) as `R` output charset | `X` = grid-charset strings | Charset sourced, length/space not | Defines `X` only; `F`, `y*`, `m`, `t` still missing |
| Token/mask frame as `R` output template | `X` = framed strings, middle-20 unknown | Frame sourced as example, middle charset not | §3 rows: dominated/dead |
| `#` plate | `F` = "hash" (symbol only) | Symbol sourced, function not | Seat 169: parameter-free pun. Names the slot, fills nothing |
| Mirror / skip-cipher cross-hints | `R` = reversal / stride selection | Named for other stages, never as reduction | Cross-hint borrowing; each already demoted/unsourced in its own line (160/170); compounding two unsourced slots multiplies `V`, does not source `R_i` |

Net: **no reduction source in the record specifies an `R_i`.** The
grey-digit source is the only one with an operation attached, and
its enumerated form is already null.

## 6. Formal classes, priors, feasibility, falsifiers

Priors are judgement probabilities over "what the author means by
rainbow utility", conditional on the records in §1, summing to 1.
They are *not* direction weights (K 6.4 / P 5.5 / N 88.1 unchanged;
this seat moves nothing) and not frequencies. Feasibility =
P(solver success | class true, programme-scale resources, current
record). Expected utility ≈ prior × feasibility.

| Class | Lookup / direction | Prior | Feasibility | Falsifier / revival |
|---|---|---:|---|---|
| **R0 Vocabulary** — negation selects grey cells; "rainbow table" asserts a hash/search completion step inside grey-map extraction (170 rank 12) | None; pointer | 0.68 | n/a (no mechanism to run; inherits grey-map standing: author-asserted, never control-beating) | Author names object+parameter (170 §5.5); or a pre-registered rainbow-step lane hits/separates under §7 controls |
| **R4 Author-planted forward chain** — author walked `x_{i+1}=R(H(x_i))` from a post-derived seed; secret is an iterate | Reversed: replay, no lookup, no endpoints | 0.10 | Low: seed/`H`/`R`/depth/position all unsourced; enumerated cells (161/165) null; indistinguishable from iterated hashing | Hit in a declared chain lane; author states seed/depth class. Nulls close only enumerated cells, never the class — which is why it earns no further seats without a sourced parameter |
| **R5 Grid-as-table / index lookup** — grid is `E` or the lookup structure, grey digits are indices | Lookup into supplied artefact | 0.08 | ~0 as endpoint table (§4 capacity); as index structure it is grey-map restated (170 rank 9), overlap must not double-count | Endpoint-pair structure demonstrated in grid against shuffled control; or grey lane separation credited to grey, not rainbow (170 §5.2(f) interaction contrast) |
| **R3 Pre-existing published table/corpus** — utility is amortisation over someone else's precompute | Lookup in external table | 0.04 | ~0: published tables invert a named hash over a named space; our `y*` for that hash (scalar) is unpublished, so lookup cannot start; enumerating the corpus against the pubkey is corpus search, table irrelevant, and un-swept-since-2021 argues against published weak sets (162/168) | Author names the table/hash/space; or corpus hit under oracle (would solve, credited to corpus lane) |
| **R2 Generic TMTO vs pubkey** — `F=EC∘H`, `y*`=pubkey/HASH160, solver-built chains | Lookup definable (§2) | 0.04 | ~0: strictly dominated single-target (§3), EC cost per step, `V` variants unsourced, mask-scale `X` infeasible at any `(m,t)` | Sourced bounded `X` (≤~2^40) + named `F/R_i` would make it *buildable* — still dominated by direct enumeration, so revival as intended mechanism additionally needs author statement that a table (not enumeration) is meant |
| **R8 DP/Hellman variants** — distinguished points etc. (seat 167) | Lookup definable, better online exponent | 0.03 | ~0: precompute still `Θ(N)`; constants/online exponent change, dominance does not (167 §3) | Same as R2 |
| **R6 Colour-order reduction** — spectrum/colour sequence defines `{R_i}` order | Lookup or chain, colour-salted | 0.02 | ~0: zero-bit attribute, continuous gradient, no band count (169); enumerated null (163) | Colour-order lane separating from shuffled-order controls at 170 §5.2 threshold — none has |
| **R1 Literal password rainbow table** — textbook lookup of `H(passphrase)` | Lookup, input missing | 0.01 | 0 exactly: `y*` unpublished (§2); cannot start at any table size | Author publishes a target hash value + space. Nothing solver-side can revive it |

Sensitivity: the verdict does not depend on the prior split among
R1–R8. Every mechanism class has feasibility ≈0 on the current
record for a *structural* reason (missing `y*`, dominance, capacity,
or zero-bit source), not a probabilistic one. Moving all R0 mass to
any single mechanism class still yields expected utility ≈0 until
its falsifier/revival condition fires. That is the formal content
of "vocabulary-only": not "rainbow is unlikely", but "no filled
tuple `U` exists on this record".

## 7. Controls and multiplicity (binding on any future lane)

Batch-35 design default: controls mandatory. If a revival condition
ever declares a rainbow lane, it inherits seat 170 §5 verbatim:
M/G/N digit sequences + fixed-seed shuffled grey through the
identical pipeline, counts separate, never merged; hit decisive;
separation only at p<0.001 Bonferroni-corrected over **all**
declared cells — where a cell is now formally a tuple
`(X, F, R_i-source, m, t, seed)` choice, so shopping over reduction
sources in §5 or `(m,t)` points in §3 inflates the denominator;
rainbow-specific credit requires the interaction contrast (rainbow
lane beats its controls by more than the plain lane beats its
controls), else credit belongs to grey extraction (R0/R5), not to
rainbow mechanism. Hash-output lanes can produce no near-signal
(avalanche); 0-vs-0 separates nothing.

## 8. Verdict

Rainbow "utility" formalises to a tuple `U=(X,F,y*,{R_i},m,t,E,…)`
that the record nowhere fills: the textbook lookup input is the
secret itself (R1 impossible), the one definable lookup is strictly
dominated for a single target at every `(m,t)` (R2/R8, precompute
`18N` at P=0.99 vs `N/2` direct, break-even `k>36` targets vs our
one), the grid cannot encode endpoints for any space that needs
them (R5 capacity: ≤40 chains vs `N≥10^20`), no reduction source
specifies an `R_i` (grey-digit form enumerated null; colour is
zero-bit; `#` and R1–R3 are generic slots), and external tables
cannot be looked up without the unpublished hash (R3). What
survives is R0 vocabulary (prior 0.68) plus R4 planted-chain as an
unfalsifiable-by-null residue (0.10) that earns no seats without a
sourced parameter. **Vocabulary-only demotion (170) stands,
now with the utility tuple and dominance/capacity bounds stated;
no rainbow lane is authorised by this seat, and revival conditions
are exactly the falsifiers in §6.** Direction weights unchanged
(K 6.4 / P 5.5 / N 88.1); seat 349/350 own any batch-level update.

## Candidates checked / Hits

0 / 0. NOT SOLVED. No candidate, hash, endpoint, or key material
was constructed, looked up, or printed; arithmetic/design only.
Script `tools/ci/check_346_rainbow.py` re-derives §3–§4 numbers in
CI (unverified until CI prints them; not run locally).
