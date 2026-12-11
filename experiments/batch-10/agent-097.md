# Agent 097 — Negative-results ledger: ruled-out space census

Final batch, seat 097/100. Source: `experiments/batch-01..09/README.md`
only (coordinator syntheses + Batch 08 CI counts recorded there).
No new enumeration was performed by this seat.

## Hypothesis

The nine closed batches can be consolidated into one auditable ledger
in which every killed family is labelled by *how* it died — proof,
exhaustion of a stated enumeration, control comparison, or
author-statement contradiction — with its exact bounds, so that no
family is re-run and no bounded negative is later quoted as a general
impossibility.

## Method

1. Extracted every verdict from the Batch 01–09 READMEs and sorted
   them into: (A) structural/proof kills, (B) token/prose kills,
   (C) rainbow/BSGS kills, (D) grey-map mechanism kills,
   (E) CI-exhausted enumerations (Batch 08, the only batch that
   oracle-checked candidates), (F) meta/adversarial closures, and
   (G) explicitly *not* ruled out.
2. Reconciled candidate arithmetic against the Batch 08 README totals
   (259,274 oracle-checked + 5,320 shuffled control + 14,869 HASH160
   checks; hits 0). Batches 01–07 and 09 each checked 0 candidates.
3. Where a README gives no numeric bound, the bound is recorded as
   "qualitative / as stated" rather than inventing one. "Dead" below
   always means dead *within the stated mechanism or enumeration*,
   unless marked **proof**.

## Evidence

### A. Structural / proof kills (Batch 01, 05, 07, 09)

| Family | Evidence | Exact bound |
|---|---|---|
| Letter layer as information channel | One fixed 26-cycle `TUVWYZROBMJKHLXQNPACDEFGIS`, contiguous across row breaks, not an alphabet rotation; letters carry no information beyond phase | Whole grid: 21×50 = 1,050 cells, 525 pairs, zero uncertain chars |
| Colour as independent channel | Colour is a pure function of letter: white/pink default 445 pairs, blue M+G 40, lavender N 20, grey O 20; zero extra bits | 525/525 pairs |
| Colour/spectrum ordering | Pink non-spectral, white/grey achromatic, colour = f(letter) (Batch 04) | All 4 colour classes |
| Image metadata / stego | No EXIF/LSB/appended stego in distributed (re-encoded) assets; 21×50 is deliberate (thin line = source-element border) | Distributed assets only — original file not covered |
| Digit stream as simple generator | No deterministic step/LCG/recurrence fits; best 15–18% = overfit chance. Fingerprint: no equal digits at lags 1, 2, 3 (0 vs ~52 expected each), steps dominated by ±3/±4, step 0 absent, +1 nearly absent (6 vs −1: 28), P pairs only with digits {0,1,6,7,8} (P8 ×7, p≈0.00023), W2 ×7, marginals near-uniform (chi2 4.96, df 9), mod-10 phase 2 zero-heavy | All 525 digit positions |
| Literal reading of the puzzle statement (**proof**) | No WIF contains `0`, none is 36 chars, uppercase grid does not directly yield lowercase `v,w`, BSGS/rainbow are not no-software; ≥1 statement must be non-literal (081). Catalogue 082: 15 entries = 6 provably false/impossible + 5 declared misspelling/negation device + 4 hedged/unfalsifiable; only meta-statements survive literal reading | 15 catalogued statements |
| Grey digits as Caesar/shift instructions | Killed by the 2026-12-11 author hint: grey numbers are a MAP (selection + order), not shifts (Batch 05, commit 00d8d7f) | All shift readings |
| Pubkey shortcut | Generic full-order point, random-looking mid-field x, odd y, no vanity/token/grey signature beyond chance; no interval/subgroup shortcut (088) | Single published point |

### B. Token and prose kills (Batches 02–03, 09)

| Family | Evidence | Exact bound |
|---|---|---|
| Literal token `9vw04` in grid/address/WIF | Parity, charset, substring searches all negative; fragments at chance. Only `0` breaks Base58; `9,v,w,4` valid | All three containers |
| Token as standalone solve (**proof**, information bound) | Substring twice anywhere P = 2.2e-15 (48.7 bits); each char exactly twice P = 9.4e-5 (13.4 bits); token alone leaves ≥197 bits — marker/filter only | Whole WIF space |
| Mask 36 = 6+5+20+5 as coordinates | Token starts at distance 25, second flush right; right-flush onto 52-char WIF lands in checksum zone (worst); mask is illustrative. Unique mirror-pair layout 11+5+20+5+11 is post hoc, unproven | 36- and 52-char layouts |
| Mirror token readings | All Base58-invalid: `0` is mirror-invariant; mirror must apply to whole grid / reading direction | All token mirror forms |
| Token as number | Base36 value 16604356, no clean relations | As stated |
| Bech32-charset containment | Contains all 5 token chars but 55% base rate — weak, not evidence | — |
| Prose letter-code channels | Acrostics, first/last letters, word lengths, every-Nth word/letter (permutation null: 82% of shuffles beat the real post), mirror/reversed prose, emoji/punctuation/capitalisation inventories — all dead with controls. 52-word count = WIF length is tokenisation-fragile, weak | Whole post text |
| Misspelling wrong-letters as code | Exactly 3 distinct misspellings (Brian, hit ×2, imagine), all one-edit real-word puns flagging brain/rainbow/Shanks hints; wrong letters encode nothing | Full hint corpus as archived (27 HINTS.md rows vs 26 source files; 2025-01-13 "He's close" has no source file) |
| BINGO GIF hidden content | Reaction affirming the lowercase contradiction is deliberate; no readable card numbers, no hidden frames | The GIF as distributed |
| Handle / bio as clue | Handle was `IrrationalLibs` through Jan 2025 hint window; `GemfinderOfX` only after 13-month silence, by 2026-02-13; rename is post-puzzle rebranding; {G,M,N,O} overlap encodes nothing (085, closing 028) | Account history to 2026-02-13 |
| Status ID as seed (**proof**) | Snowflake-decodes to 2024-12-21 04:05:37.921 UTC, assigned at posting, cannot be author seed; date echoes post hoc | The one status ID |
| "Close" solver-method mining | Public discussion does not disclose what "close" solvers did; remarks are unaccompanied author assertions. Only concrete public method: canalqb non-rainbow-colour → hex → demonstrative WIF, self-labelled example/fictitious (083). Reddit not found, Bitcointalk not found, YouTube exactly one verified video (KryoTutorias, metadata unverified, HTTP 429) (084) | Public sources searched in Batches 03/09 |

### C. Rainbow-table and BSGS kills (Batches 04–05, 07)

| Family | Evidence | Exact bound |
|---|---|---|
| Literal rainbow-table lookup (**proof**) | No target hash value is published (only pubkey/address); hashes held have public plaintexts, hashes with secret plaintexts have no exposed value; author named no H/charset/length; table over WIF space needs ~2^197 coverage — author-built table ruled out | Whole WIF space |
| Rainbow hint images as parameters | chains.jpg = unmodified stock Wikipedia diagram; table.jpg = purpose-made render (rainbow-gradient table + plate, '#' = hash pun); no parameters in either. "I don't like rainbows" = ironic-negation pointer *to* rainbow tables (declared a hint 2025-01-13), not avoidance | Both images |
| Published weak-brainwallet membership | Un-swept since 2021 ⇒ not in published weak brainwallet sets (Milk Sad etc.) — survival argument, not enumeration | Published sets as of Batch 04 |
| BSGS/kangaroo now (**proof** of infeasibility as-is) | Feasible only as last step: residual ≤2^64 classic BSGS (RAM), ≤2^80 kangaroo; needs ~176–192 bits of scalar constraint, token gives 48.7; no interval published or derived. Pre-registered rule: W ≤2^90 run, >2^110 don't | Residual-width thresholds as stated |
| Alternative "Shanks" (Tonelli/SQUFOF/class group) | Dead; author disambiguated BSGS himself | — |
| Grid digits as BSGS endpoints | Intervals tiny-anchored or infeasibly wide | All digit-derived intervals tried |
| Union-BSGS over token placements | Infeasible (~2^99.7 best case). Placement maths (Batch 07): 36-char fragment feasible only as prefix (union-BSGS 2^27.9), 40-char feasible at any scalar-zone placement, 20-char dead everywhere. WIF bookkeeping: K = bottom 44.07% of scalars; chars 46–51 checksum-owned | 20/36/40-char fragments, all placements |
| privatekeys.pw as range source | Summary record, explicitly NOT a range; endorsement = orientation/oracle workflow, evidence *against* assumed-interval BSGS | That page |

### D. Grey-map mechanism kills (Batches 06–07, qualitative stage)

All nine direct mechanisms tested in Batch 06; none produces
WIF-shaped output or token fragments above isolated 2-char noise.
Batch 07 controls: grey is **not special** under these mechanisms —
M/G/N score same/better, grey token bigrams 0 — so any future claim
must beat the control range through the identical pipeline.

| Mechanism | Verdict | Bound / note |
|---|---|---|
| Row-index (051) | Dead — edge strip only, zero token bigrams | 20 grey digits |
| Offset-from-O (052) | Weak — d=0 self-selects O0, letters forced | 20 grey digits |
| Permutation sort (053) | Not a true permutation (8 absent, ties); two-digit chunks distinct → clean 10-permutation, only tie-free parsing; outputs gibberish | 10 chunks |
| Coordinates (054) | Invalid / confined / mod-rescued; nothing token-like | As stated |
| Variable skip walk (055) | Unsupported, conflicts fixed-interval hint; grey sum is 72 (not 57); Base58-clean rate = chance | Sum 72 |
| Mirror doubling (056) | Length coincidence; mirror fixes order (forward vs reverse `41309229341357691201`), not count; mask middle run = exactly 20 = one face | 20→40 chars |
| Cycle selection (057) | Mostly dead; cycle[d−1] Base58-clean with WV once — intermediate layer at best | 26-cycle |
| Colour sequences (058) | Underdetermined; index leaves dead half (later CI-exhausted, §E seat 077) | — |
| Chaining (059) | Collapses (attractors, zero absorbing) | — |
| Grey map on post/address/token (Batch 07) | Dead | All three targets |
| Colour→case | Dead: lowercase only {g,m,n,o} or uppercase only {G,M,N,O} | 4 special letters |
| Pair-collapse (qualitative) | Token structurally unreachable in grey-20/special-80; all-525 zero token trigrams (later CI-exhausted, §E seat 075) | 20 / 80 / 525 pairs |
| 52-from-20 direct construction | 52 never emerges naturally from 20 grey digits; principled lengths 10/20/36/40/72/80; literal grey map = fragment/intermediate. Only principled 20→52 route is scalar/hash encoding (0 evidence) | Lengths as listed |
| Scoring space (060) | Core parameter space 155,520 tuples; pre-registered CI design ≤20,000 checks, grey must beat N/M/G + shuffled controls, multiplicity correction required. Token filter correction (Batch 07): type-constrained p_w is 370× uniform; T1 is chance at core sweep, T2-independent remains decisive | 155,520 tuples; ≤20k CI cap |

### E. CI-exhausted enumerations (Batch 08 — the only oracle checks)

CI run 48821741868 (commit fccc737): seats 071–078 passed, hits 0;
079 failed its Jacobian self-test (extra factor of z; fixed), 080
skipped. Final CI run 48824235205 (commit 3fe98fe): **GREEN**, all
steps passed, hits 0. Scripts print counts/hits only, never a
candidate. Batch-08 steps were then removed from the push workflow so
later pushes do not re-run the 12-minute sweep; scripts remain in
`tools/ci/`.

| Seat | Family | Generated / registered | Oracle-checked (unique) | Hits |
|---|---|---:|---:|---:|
| 071 | Brainwallet text passphrases (agents 032+049 lists) | 1,343 | 852 | 0 |
| 072 | Hash constructions (agent 033) | 232 | 232 | 0 |
| 073 | Trivial scalars (agent 048) | 2,270 | 2,095 | 0 |
| 074 | Grey-map mechanisms A–D (agent 066) + M/G/N controls | 460 generated, literal_valid 0 | 486 checked (as printed by CI) | 0 |
| 075 | Grey-map v2: pair-collapse windows / take-d truncations / 36-char preimage shapes | 15,806 (pair_collapse 5,472 gate_pass 0; take_d 1,118 gate_pass 0; preimage36 9,216) | 9,216 (preimage36 EC-checked; gate-failed 6,590 never reached oracle) | 0 |
| 076 | Digit-generator simulation vs fingerprint | — | 0 (no oracle candidates; every simulated generator leaves ~24–31 fingerprint metrics in the extreme tail — no tested label-symmetric/constrained sampler reproduces +1 suppression, P-arc, lag equality) | 0 |
| 077 | Colour-sequence joint maps | cap 20,000 | 5,320 real (+5,320 shuffled control, also hits 0; total 10,640) | 0 |
| 078 | Letter-position / A1Z26 stream decodings | 16,524 generated, x_only 0 | 11,848 | 0 |
| 079 | Date/time/ID/obvious/affixed scalars + small range [1, 200000] | 29,225 unique in named families | 229,225 (= 29,225 + 200,000 small range) | 0 |
| 080 | Address HASH160 relations / partial-prefix test | 19,751 generated | 14,869 HASH160 checks (not oracle); best prefix 2 bytes / 4 nibbles = chance; relation_hits 0; sanity HASH160(pubkey)==witness true | 0 |

#### Total candidates by category

| Category | Seats | Oracle-checked | Share of 259,274 |
|---|---|---:|---:|
| Brainwallet passphrases + hash constructions | 071, 072 | 1,084 | 0.42% |
| Trivial + date/time/ID/obvious + small scalars [1, 200000] | 073, 079 | 231,320 | 89.22% |
| Grey-map mechanisms (A–D + 36-char preimage shapes) | 074, 075 | 9,702 | 3.74% |
| Colour-sequence joint maps | 077 | 5,320 | 2.05% |
| Letter-position / A1Z26 decodings | 078 | 11,848 | 4.57% |
| **Oracle-checked total** | 071–079 excl. 076 | **259,274** | 100% |
| Shuffled control (non-oracle) | 077 | 5,320 | — |
| HASH160 relation checks (non-oracle) | 080 | 14,869 | — |
| Gate-failed, never oracle-checked | 075 | 6,590 generated | — |
| Generator simulation | 076 | 0 | — |

Arithmetic check: 852+232+2,095+486+9,216+5,320+11,848 = 30,049
(first run) and 30,049 + 229,225 = 259,274 (final). The census is
dominated by the small-scalar sweep: excluding seat 079's 200,000
range, all mechanism-driven families together total 59,274 checks.

### F. Meta / adversarial closures (Batch 09)

| Question | Closure |
|---|---|
| Solvability as literally stated | Impossible (§A); as intended, unproven — burden on extraction (081) |
| Wallet history as leak | Lone deliberately-kept single key; second receive (tx3) missing from PUZZLE.md; 2024 trim to just above 0.02 BTC; inferred self-change both spends (single-address, not default HD); leaks nothing usable yet (087) |
| Timing as solvability proof | Two dense bursts (13 records/23 days launch; 13/25 days late 2026) + 2-post revival, 396- and 260-day silences; 23-day spend→post gap + trim = deliberate preparation around a 2021 key; metered-puzzle behaviour, but timing alone cannot prove solvability (089) |
| "Really close" locus | Most plausible near-miss = correct ingredients, one misapplied step, grey digits' role (shift vs map, selection vs order, digit vs pair) the likeliest locus; 20-digit → 20-char → mask-middle length match is cleanest structural fit; rhetoric cannot be excluded for any single remark (090) |

### G. Explicitly NOT ruled out (residual space)

Recording these prevents the ledger from being read as a proof of
unsolvability:

- `9vwo4` (0→lowercase o, the only one-glyph Base58-valid repair;
  ranked #1 independently by agents 011 and 020) and each-char-twice
  as candidate *filters*; brainwallet-passphrase hypothesis in
  general; ASCII-bytes-in-scalar reading (Batch 02 carried forward).
  Only the 852+232 enumerated instances in §E are exhausted.
- Hybrid mechanisms: (1) grid-extracted passphrase → SHA256;
  (2) grid-bounded scalar + BSGS (Batch 03). Neither is enumerated
  beyond §E's lists.
- Grey map with a non-grid target, per-digit count/take semantics,
  or order-only over a set defined elsewhere (Batch 06 open items);
  strongest shape remains 36-char preimage/passphrase hashed to WIF
  (mask middle 20 = grey picks; Batch 07). Only seats 074/075/077
  enumerations are exhausted, under the 155,520-tuple core space and
  ≤20k CI cap of seat 060's design.
- Skip parameters N=20 (1050/20 → 52), N=25 (1050/25=42, 525/25=21),
  N=21, N=26 — strongest numerically, but must be pre-registered
  before use (Batch 03).
- The special set {G,M,N,O} still needs a joint explanation
  (Batch 01); lavender N "Nth-link" plausible, unproven; blue M/G
  marker signal only.
- Uncompressed WIF (51 chars, '5') cannot be excluded; both targets
  must be carried (Batch 07).
- Digit generator: shuffle-bag / rejection / low-discrepancy flavour
  inferred, exact generator unidentified (§A, seat 076).

## Candidates checked (this seat)

0. This seat performed no enumeration, no local run, and no oracle
query; it is a census of Batches 01–09 only.

## Hits

0 (cumulative programme: 259,274 oracle-checked + 5,320 control +
14,869 HASH160, hits 0, NOT SOLVED).

## Verdict

Ninety seats have killed, by proof, every literal reading (token with
`0`, 36-char WIF, literal rainbow lookup, token-only and
BSGS-without-interval solves, status-ID seed); by control comparison,
every prose letter-code and every Batch 06 grey-map mechanism as a
grey-specific channel; and by CI exhaustion, exactly 259,274
enumerated candidates across brainwallet/hash (1,084), trivial/date/
small-scalar (231,320), grey-map (9,702), colour (5,320) and
position-decoding (11,848) families, plus 5,320 shuffled-control and
14,869 HASH160 checks. Nothing in §E may be re-run as if new, and
nothing in §G is killed by §E: the surviving space is a
pre-registered grey-map extraction (most plausibly 20 picks →
36-char preimage/passphrase → hash) or an equivalent mechanism that
beats M/G/N and shuffled controls through an identical pipeline and
supplies the ≥~176 bits of constraint BSGS would need. Absent such a
mechanism or new author information, the puzzle is unsolved and, as
literally stated, unsolvable.

## Next step

Seats 098–100 (final synthesis) should cite this ledger rather than
re-deriving negatives, and any post-100 work should start only from
§G with a pre-registered mechanism, stated enumeration bound, and
control pipeline fixed *before* checking — re-running any §E family
or re-arguing any §A–§D kill without new evidence is wasted seats.
