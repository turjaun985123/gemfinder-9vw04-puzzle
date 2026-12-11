# Agent 091 — Rank all batch 1–9 hypotheses by evidence

## Hypothesis

The hypotheses from batches 01–09 can be ranked by discriminating
evidence — author statements, structural fit, control-beating results,
and oracle exhaustion — into **live** (author-supported or structurally
forced, testable, not exhausted), **weak** (coherent but post hoc,
untested, or non-discriminating), and **dead** (impossible as stated,
control-null, or exhausted over its stated enumeration). A dead verdict
on an enumerated family kills that enumeration, not every conceivable
variant of the family.

## Method

Read `experiments/batch-01/README.md` through
`experiments/batch-09/README.md` only (coordinator syntheses, including
batch-08 CI results). No candidates generated, no local runs, no keys.
Ranking criteria, in order: (1) explicit author statement, especially
the 2026-12-11 grey-map hint; (2) exact structural/arithmetic fit;
(3) survival against controls (M/G/N, shuffled, permutation nulls);
(4) oracle exhaustion in batch-08 CI (259,274 oracle-checked,
+5,320 shuffled control, +14,869 HASH160 checks, hits 0, NOT SOLVED).
Within a status tier, rows are ordered by strength of evidence.

## Evidence

Baseline facts the ranking rests on: grid is an exact deliberate 21×50;
letters are one fixed 26-cycle carrying no information beyond phase;
colour is a pure function of letter (525/525, zero extra bits) with
special set {G,M,N,O} unexplained; digits are structured (no equal
digits at lags 1–3, ±3/±4 steps, +1 nearly absent, P-arc
{0,1,6,7,8}) yet no tested generator reproduces the fingerprint;
`9vw04` cannot literally occur in a Base58 WIF (`0` invalid); the
author's latest hint says grey numbers are a map (selection + order),
not shifts; at least one author statement must be non-literal
(batch 09, seats 081–082), and the misspelling/negation device is
deliberate. Batch-08 CI exhausted the pre-registered brainwallet,
hash, trivial-scalar, grey-map A–D, pair-collapse/take-d/preimage-36,
colour, letter-position, date/small-scalar, and HASH160 families —
all hits 0.

## Ranked table (all batch 1–9 hypotheses)

| # | Hypothesis | Evidence for | Evidence against | Status | What would revive |
|---|---|---|---|---|---|
| 1 | Grey digits are a map: selection + order (mechanism unspecified) | Explicit author hint 2026-12-11; converges with early pillars (mirror, overlooked small thing, containment); most testable lead (086) | All 9 direct mechanisms (batch 06) and A–D + controls in CI (074: 486 checked, literal_valid 0) failed; grey not special vs M/G/N controls; 52 never emerges from 20 digits | live (narrowed) | A pre-registered mechanism beating M/G/N + shuffled controls through an identical pipeline |
| 2 | `9vwo4` (0→o) repair; token chars each appear twice — as a filter, not a solve | Only one-glyph Base58-valid fix; ranked #1 independently by 011 and 020; explains lowercase token, BINGO reply, grey O pairs, deliberate misspellings; author re-attached spelling note vs the Base58-0 objection | Token alone leaves ≥197 bits (substring-twice 48.7 bits, each-twice 13.4 bits); type-constrained correction makes T1 chance at core sweep (370× uniform) | live (as filter) | A candidate family where the filter discriminates above the corrected chance rate |
| 3 | 20 grey picks = mask middle 20 → 36-char preimage/passphrase hashed to WIF | Mask middle run is exactly 20 = one face; 20-digit→20-char→mask-middle is cleanest structural fit (090); 36-char fragment feasible as prefix (union-BSGS 2^27.9) | Batch-08 preimage-36 shapes: 9,216 EC-checked, hits 0; pair-collapse gate_pass 0; scalar/hash encoding route has 0 direct evidence | live (narrowed) | A principled, pre-registered 36-char construction outside the 075 enumeration passing hard gates |
| 4 | Grid-extracted passphrase → SHA256 (brainwallet hybrid) | Brian/rainbow/hit vocabulary is coherent; rainbow tables crack hashed passwords; author declared rainbow a hint (2025-01-13) | Literal mechanism incoherent (no hash target, BSGS needs an interval a hash scalar cannot supply); 852 unique listed passphrases + 232 hash constructions CI-checked, hits 0 | live (extraction-defined only) | A passphrase derived by a stated extraction rule, not a wordlist, pre-registered before checking |
| 5 | Digit stream is a generated low-discrepancy sequence encoding the scalar | Decisively structured: 0 equal digits at lags 1–3 (~52 expected each), step 0 absent, +1 suppressed (6 vs −1:28), P-arc p~0.00023, near-uniform marginals | No deterministic step/LCG/recurrence fits (best 15–18% = overfit); simulation (076): no tested label-symmetric/constrained sampler reproduces the fingerprint (~24–31 metrics in extreme tail) | live (structure unexplained) | A generator reproducing the full fingerprint, then a stated digit→scalar encoding |
| 6 | Grid-bounded scalar + BSGS/kangaroo as last step | Author named Shanks/BSGS himself; feasible as last step at residual ≤2^64 (BSGS) / ≤2^80 (kangaroo) | Needs ~176–192 bits of scalar constraint; token gives 48.7; no interval published or derived; pubkey is generic full-order, no subgroup shortcut (088) | live (conditional only) | Derivation of ≥~176 bits of contiguous scalar constraint; pre-registered rule: width ≤2^90 run, >2^110 don't |
| 7 | Special set {G,M,N,O} has a joint explanation | Colour marks exactly these four letters (blue M+G 40, lavender N 20, grey O 20); grey-O link to token repair | Colour is a pure function of letter — zero extra bits; grey not special under batch-06 mechanisms (M/G/N score same/better); handle overlap closed as rename coincidence (085) | weak | A joint rule for all four letters that predicts something checkable beyond the colouring itself |
| 8 | Mirror applies to whole grid / reading direction | Early author pillar; grey-map hint converges with mirror; mask middle 20 = one face | Mirror token readings all Base58-invalid (0 mirror-invariant); mirror doubling is a length coincidence fixing order, not count; unique 11+5+20+5+11 layout is post hoc | weak | A mirrored reading producing token fragments or gate-passing output above controls |
| 9 | Fixed skip N extraction (N=20/25/21/26) | Arithmetic fits: 1050/20→52 chars, 1050/25=42, 525/25=21 | Prose every-Nth dead under permutation null; variable-skip walk unsupported and conflicts with fixed-interval hint; parameters chosen post hoc | weak | Pre-registered N + offset + direction beating shuffled controls in CI |
| 10 | Grey two-digit chunks = clean 10-permutation, order-only over a set defined elsewhere | Only tie-free parsing of grey digits; chunks are distinct | Not a true permutation in single digits (8 absent, ties); outputs gibberish; the ordered set is undefined | weak | Naming the external set it orders, with output passing hard gates |
| 11 | Cycle selection `cycle[d-1]` as intermediate layer | Base58-clean output with WV once | Mostly dead in batch 06; single 2-char fragment is isolated noise level | weak | Repeated token fragments or a stated second stage consuming its output |
| 12 | Offset-from-O / per-O skip-d-take-next variants | Grey O pairs point at O/0; author map semantics fit selection | d=0 self-selects O0, letters forced; tested variants in 074/075 produced nothing gate-passing | weak | A variant outside the 074/075 enumerations, pre-registered, beating controls |
| 13 | Uncompressed WIF (51 chars, '5') as target | Cannot be excluded on current evidence (batch 07) | No positive evidence; compressed form is the default assumption elsewhere | weak | Any construction whose length/prefix fits 51/'5' better than 52/'K'/'L'; carry both targets meanwhile |
| 14 | "Really close" = correct ingredients, one misapplied step (grey role the locus) | Author corrected shift→map two days after "so so close"; escalating specificity fits metered solvable-puzzle behaviour (089) | Rhetoric cannot be excluded for any single remark; public discussion discloses no solver method (083) | weak | Disclosure of what a "close" solver actually did |
| 15 | canalqb non-rainbow-colour → hex → WIF | Only concrete public method found (083) | Self-labelled example/fictitious by its author | weak | Author endorsement or a non-demonstrative worked instance |
| 16 | Mask 36 = 6+5+20+5 as coordinates | Exact decomposition; token starts at distance 25, second flush right | Right-flush onto 52-char WIF lands in checksum zone (worst); mask judged illustrative, not coordinates | dead | — (only a new author statement tying mask to positions) |
| 17 | Letters carry per-position information / alphabet rotation | Letter layer is prominent in the grid | One fixed 26-cycle contiguous across row breaks; no information beyond phase; scaffold only (003) | dead | — |
| 18 | Colour as independent channel / spectrum order / colour→case | Four colours present; rainbow hints invite colour reading | Colour = function of letter (525/525); pink non-spectral, white/grey achromatic; colour→case yields only {g,m,n,o} or {G,M,N,O}; 5,320 colour-map candidates + equal shuffled control, hits 0 | dead | — |
| 19 | Image metadata / stego (EXIF, LSB, appended data, crop continuation) | Image is the primary artefact | Deliberate 21×50 (thin line = source border); distributed assets re-encoded, no stego found (009, 010) | dead | Original un-re-encoded asset surfacing |
| 20 | Literal `9vw04` in grid/address/WIF; token as number; Bech32 charset | Token is the puzzle's headline | Parity/charset/substring searches all negative, fragments at chance; base36 value has no clean relations; Bech32 containment is 55% base rate | dead | — |
| 21 | BINGO GIF encodes card numbers / hidden frames | Author posted it affirming the lowercase contradiction | No readable numbers, no hidden frames; reaction only | dead | — |
| 22 | Misspelling wrong letters encode data; handle {G,M,N,O}; status-ID/date seeds | Exactly 3 distinct misspellings, all one-edit puns; handle overlap noted | Wrong letters encode nothing — puns flag brain/rainbow/Shanks only; rename is post-puzzle rebranding (085); snowflake ID assigned at posting, cannot be author seed | dead | Dating evidence placing `GemfinderOfX` before the puzzle |
| 23 | Prose channels: acrostics, first/last letters, word lengths, every-Nth, reversed prose, emoji/punctuation/capitalisation codes | "Every word is a clue" | All dead with controls; 82% of shuffles beat the real post; 52-word count is tokenisation-fragile | dead | — |
| 24 | Literal rainbow-table lookup / author-built table | Author named rainbow tables; table.jpg is a purpose-made hash-on-rainbow-table pun | No target hash published; author named no H/charset/length; WIF-space table needs ~2^197 coverage; chains.jpg is unmodified stock diagram | dead | Publication of a target hash value |
| 25 | Published weak-brainwallet sets contain the key | Brainwallet vocabulary | Un-swept since 2021 — survival argues against Milk Sad etc.; listed passphrases CI-exhausted (071) | dead | — |
| 26 | Alternative Shanks (Tonelli/SQUFOF/class group) | "Shanks" is ambiguous in isolation | Author disambiguated BSGS himself | dead | — |
| 27 | Grid digits as BSGS endpoints; union-BSGS over token intervals | Digits and token are the numeric material available | Intervals tiny-anchored or infeasibly wide; union-BSGS ~2^99.7 best case; privatekeys.pw page is explicitly not a range | dead | A derived interval meeting the batch-05 width rule |
| 28 | Grey digits as Caesar/shift instructions | Original reading of the grey numbers | Killed directly by the author's 2026-12-11 map hint | dead | Author retraction of the map hint |
| 29 | Direct grey-map mechanisms: row-index, coordinates, variable skip, chaining, colour sequences, map on post/address/token, pair-collapse token | Each is a concrete map semantics | Row-index edge-strip only, zero token bigrams; coordinates invalid/confined; chaining collapses (attractors, zero absorbing); map on non-grid targets dead; token structurally unreachable in grey-20/special-80; all-525 zero token trigrams | dead | A mechanism outside batch-06/07 space (see row 1) |
| 30 | Enumerated CI families: brainwallet lists (032+049), hash constructions (033), trivial scalars (048), dates/small scalars [1,200000], HASH160 relations, letter-position/A1Z26 streams, colour joint maps | Pre-registered, principled candidate lists | Batch-08 CI green (run 48824235205): 852 + 232 + 2,095 + 229,225 + 14,869 HASH160 + 11,848 + 5,320 checked respectively, all hits 0; best HASH160 prefix 2 bytes = chance | dead (as enumerated) | A construction demonstrably outside each stated enumeration |
| 31 | Pubkey/wallet-history shortcut (vanity, subgroup, interval, HD/change leak) | Pubkey and chain history are public | Generic full-order point, random-looking x, no token/grey signature beyond chance (088); lone deliberately-kept single key, inferred self-change, leaks nothing usable (087) | dead | New on-chain activity from the address |
| 32 | "Close" solvers' methods recoverable from Reddit/Bitcointalk/YouTube | Author repeatedly says solvers were close | Reddit/Bitcointalk not found; exactly one verified YouTube video, metadata unverified; real community is gated (bitcoinpuzzles.io alliance) | dead | Access to the gated discussion or a solver's own write-up |
| 33 | Puzzle solvable exactly as literally stated | Author presents it as solvable | Impossible: no WIF contains `0`, none is 36 chars, uppercase grid does not directly yield lowercase `v,w`, BSGS/rainbow are not no-software; 6 of 15 catalogued statements provably false/impossible (081–082) | dead | — (solvability as intended remains unproven, burden on extraction) |

## Top-5 live hypotheses with exact next test

1. **Grey-map mechanism (row 1).** Pre-register one bounded sweep of
   mechanisms *outside* the batch-06 nine and 074 A–D: next-matching-digit
   scan variants over {scan direction: forward/backward} × {take:
   letter / pair / digit} × {wrap: stop at end / wrap once} × {target
   length: 20 / 36 / 52}, run identically on grey, M, G, N, and a
   shuffled-digit control in CI (cap ≤20,000 oracle checks, counts/hits
   only). Live only if grey produces gate-passing output (length +
   Base58 + pre-declared token filter) at a rate above the control range;
   otherwise the mechanism space narrows again by exhaustion.
2. **`9vwo4` / each-char-twice filter (row 2).** Apply both filters,
   with the batch-07 type-constrained chance correction, as a scoring
   stage to the output of test 1 (not as a standalone search).
   Pre-declare: T2-independent occurrence is decisive, T1 is chance at
   core-sweep scale. Revives only if filter pass rate beats the corrected
   null; a pass at chance rate demotes the filter to weak.
3. **36-char preimage/passphrase shape (row 3).** Enumerate in CI only
   constructions not in 075's 9,216: grey-20 picks embedded in the mask
   frame (6+5+20+5) with the two 5-char slots and 6-char slot filled by
   stated rules (token `9vwo4` variants, cycle letters at grey positions),
   hashed with the 033 hash set. Hard gates before oracle check: exact
   36 chars, Base58-clean. Any hit stops the programme; zero hits closes
   the mask-frame shape.
4. **Digit-generator identification (row 5).** Extend the 076 simulation
   with label-*asymmetric* and stateful samplers (e.g. rejection sampling
   with lag-1/2/3 equality bans, ±3/±4-biased step kernels, P-arc as a
   letter-conditioned digit restriction) and score against the full
   fingerprint (+1 suppression, P-arc, lag equality, mod-10 phase).
   Success criterion pre-declared: no fingerprint metric in the extreme
   tail. Only a reproducing generator earns a digit→scalar encoding test.
5. **Grid-bounded scalar + BSGS/kangaroo (row 6).** No search until the
   constraint exists: the exact next test is a derivation audit — state
   a contiguous scalar interval from grid/token material and compute its
   width in bits. Run kangaroo only if width ≤2^90, refuse if >2^110
   (batch-05 rule); between those, report width and stop for an owner
   ruling. Current best (token, 48.7 bits) fails the audit by ~127 bits.

## Candidates / hits

- Candidates checked by this seat: **0**
- Hits: **0**
- Programme total (batch-08 CI): 259,274 oracle-checked
  (+5,320 control, +14,869 HASH160), hits 0.

## Verdict

**NOT SOLVED.** Six hypotheses remain live, all narrowed: the grey map
(author-asserted, mechanism unknown), the `9vwo4` filter, the 36-char
preimage shape, extraction-defined brainwallet, the unexplained digit
structure, and BSGS strictly conditional on a constraint nobody has
derived. Everything literal — token, rainbow lookup, prose codes,
colour channel, enumerated candidate families — is dead, most of it by
CI exhaustion or control nulls rather than argument. The burden is
exactly where batch 09 left it: on extraction.

## Next step

Batch 10 implements tests 1–4 above as pre-registered CI seats
(counts/hits only, never a candidate or key in logs), with test 5 as a
paper derivation audit. If grey again fails to beat its M/G/N and
shuffled controls, demote row 1 to weak and re-rank before any further
candidate generation.
