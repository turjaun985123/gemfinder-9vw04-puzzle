# Agent 192 — Negative census v2 + candidate ledger reconciliation

Seat 192/200, batch 20 (synthesis v2). Sources: agent-097 (Round 1
census), batch READMEs 11–19 (CI counts), agents/ROSTER2.md, plus
declared-overlap notes in seats 140/153/155/157/190 where a README
count needed its scope. No enumeration by this seat.

## Hypothesis

Round 2's nine batches can be reconciled into one ledger in which
every count is labelled real / control / relation / synthetic /
statistics, gross vs deduped-where-known, so that no gross sum is
ever quoted as unique coverage and no bounded negative is quoted as
a general impossibility. "Dead" below always means dead *within the
stated enumeration or argument*, unless marked **proof**.

## Method

1. Took gross per-batch counts from the coordinator ledger / batch
   READMEs as given; did arithmetic only on those published counts.
2. Classified each count by lane. Where a README does not split
   real vs control, recorded "unsplit" rather than estimating.
3. Sorted every mechanism family touched in Round 2 into dead /
   demoted / not covered, with seat citations and kill scope.
4. Flagged double-counts and overclaims in the READMEs themselves (§4).

## 1. Reconciled ledger

### Round 1 baseline (for reference, not re-derived)

275,629 oracle-checked, hits 0 = 259,274 (agent-097, batches 01–09
census; CI-exhausted in batch 08) + 3,984 (seat 092) + 12,371
(seat 093), per batch-10 README, CI run 48826705859. Plus 5,320
shuffled control and 14,869 HASH160 relation checks, counted
separately there. Quoting agent-097's 259,274 as "the Round 1
total" undercounts by 16,355 (batch 10 landed after 097 wrote).

### Round 2 gross, by batch and lane

| Batch | Real oracle | Control oracle | Unsplit (real+ctrl) | Relations | Synthetic / stats | CI run |
|---|---:|---:|---:|---:|---:|---|
| 11 cross-product I (101–110) | 334 | 1,208 | — | — | — | 48828011337 GREEN |
| 12 cross-product II (111–120) | 270 | 990 | — | — | — | 48828320151 GREEN |
| 13 scan semantics (121–130) | 6,035 | 23,464 | — | — | — | 48828781664 GREEN |
| 14 mask-middle (131–140) | 9,304 | 36,848 | — | — | — | 48829504424 GREEN |
| 15 digit generator (141–150) | 0 | 0 | — | — | simulation only | 48830548471 GREEN |
| 16 mirror (151–160) | ~20,429 | ~17,136 | total 37,565 exact | — | seat 159 NOT_RUN | 48831647112 GREEN (after RED 48831452877) |
| 17 rainbow (161–170) | unknown | unknown | 53,247 | — | 162/167/169 stats | 48832907757 GREEN (after RED 48832495488) |
| 18 Shanks/BSGS (171–180) | 6,855 (171: 824; 175: 6,031) | — (none declared) | — | 34,783 (178: 15,283; 179: 19,500) | 172/173/174/176 census | 48833726343 GREEN |
| 19 adversarial (181–190) | 7,488 (181) | 3,744 (181) | 20,205 (182: 355; 183: 9,701; 184: 10,149) | — | 190: 141 synthetic; 188: 0 | **not in README** (see §4) |
| **Round 2 gross** | **50,715 known-split** | **83,390 known-split** | **73,452 unsplit** | **34,783** | **141 synthetic** | hits 0, truncated 0 throughout |

Batch-16 real includes mirror-skip 14,070 (68.9% of its real lane)
and match-count scan 216 (seat 157, agent-130's top untested cell).
Batch-17 unsplit breaks down by seat: 161: 14,253; 163: 10,872;
164: 4,513; 165: 18,064; 166: 5,545 (sums to 53,247 exactly).
Batch-19 analysis seats 185/186/187/189 checked 0 by design.

### What can and cannot be summed — plainly

- **Gross oracle-lane offers, Round 2: 207,557** (= 50,715 +
  83,390 + 73,452). This is a count of CI checks performed, *not*
  unique candidates, *not* coverage of any defined space.
- **Controls are not coverage.** 83,390 known-split checks (plus an
  unknown share of the 73,452 unsplit) ran M/G/N/shuffled drivers
  through identical pipelines. Their hits-0 is evidence about
  grey-specificity, not about the key. Any "candidates checked"
  headline that includes them overstates real coverage by at least
  1.6×.
- **Relations are not oracle candidates.** Batch 18's 34,783
  relation checks (178/179) test point-arithmetic relations, a
  different predicate from "is this scalar the key". Adding them to
  an oracle total (→ 242,340) is a category error.
- **Synthetic/statistics are not candidates.** Seat 190's 141 are
  synthetic verifier cases; batch 15's simulation metrics and seats
  162/167/169/172–174/176 census arithmetic checked 0 candidates.
- **Deduped-where-known:** within each CI script the harness dedupes
  scalars (duplicates counted, not rechecked), so per-seat "checked"
  is post-dedupe *within that script only*. Batches 11–12 partition
  the 960-combo cross-product exactly once by construction
  (ROSTER2 pre-registration), so their 604 real / 2,198 control
  checked are deduped at the *combination* level; scalar collisions
  across slices were not measured. Everywhere else, cross-seat and
  cross-batch overlap is declared qualitatively (batch 14 repeats
  batches 11–13 E2 canonical frames on some middles; seat 131 seeds
  its seen-set with seat 092 frame scalars; seat 153 declares 900
  `_overlap` offers against seat 151; seat 155 declares overlap with
  seat 134; seat 157 declares overlap with seat 074 family A) but
  **not quantified in the READMEs**, so no unique-candidate total
  for Round 2 exists and none may be quoted.
- **Round 1 + Round 2 may not be summed as unique either.**
  275,629 + 50,715 = 326,344 is "known-split real oracle checks
  performed across both rounds", with unmeasured overlap between
  rounds (e.g. seat 131 vs 092, seat 157 vs 074) and with batch
  17/19 real shares unknown. It is a workload figure, not coverage.
- Truncated 0 in every batch that reports it: no cap silently ate
  candidates. Per-seat caps (≤20,000) held; the largest single seat
  is 179 at 19,500 relation checks, then 165 at 18,064 unsplit.

## 2. Negative census v2 — dead / demoted families

Kill scope key: **proof** = argument closes the family in general;
**enumerated** = only the stated forms are exhausted; **demoted** =
all-zero CI under a pre-registered reading rule, revival needs new
evidence, not more seats of the same kind.

### Grey-map extraction (batches 11–13, 16–17, 19)

| Family | Verdict | Scope / citation |
|---|---|---|
| Cursor-advance cross-product: pool 5 × base 2 × granularity 2 × order 2 × transform 4 × mirror 2 × encoding 3 | Dead | Enumerated: all 960 combos exactly once (101–120); real 604, controls 2,198, hits 0. Closes *this* semantics (advance v+base mod pool, take), not grey-map in general |
| Next-matching-digit scan variants (fwd/back/restart, take letter/pair/digit/next-after, skip-d±1, no-wrap/wrap-once, bucket-sort, per-O local window, chunk-as-index/coordinate/offset, anchor/token/mirror starts) | Dead | Enumerated forms only (121–129; real 6,035, controls 23,464). Seat 130's ranked remainder (match-count scan) was then run in seat 157: 216 real, hits 0 — that cell is now also enumerated-dead |
| Grey never beats controls | Demoting evidence | In every pipeline (097 §D; 160; 183's control trap: M/G/N drivers already oracle-checked as controls through every grey pipeline, hits 0). No grey-specific signal has ever been observed; any future claim must beat the control range through the identical pipeline |
| Combined blue-40 / non-grey-60 drivers, special-letter skip strides 7/13/14 (grey-as-misdirection) | Dead | Enumerated (183: 9,701 checked unsplit, hits 0) |
| Cycle template-fill + token splice + hash (fresh-eyes, mask unknowns 26 = cycle) | Dead | Enumerated (181: real 7,488, shuffled controls 3,744, hits 0) |

### Mask-middle / preimage (batch 14, seat 140 synthesis)

| Family | Verdict | Scope / citation |
|---|---|---|
| Literal 36-char WIF containing `9vw04` | **Proof-dead** (140 claim 1; 097 §A) | WIF is 51/52 chars, Base58 excludes `0`. Any live form needs repair (`9vwo4`) or preimage reading — added assumptions, not readings |
| 20-char middle in 36-char frame [head6][token][middle20][token]: hash lanes, head rules × token 9vw04/9vwo4, frame lengths 36/40/51/52, passphrase forms, hex/base58/base36/base62 decoding lanes | Dead as enumerated; family **demoted to weak** (140) | 131–136, 139: real 9,304, controls 36,848, hits 0; middle sources pre-registered by 130 (exact-20 or declared first-20, never tiled). Does not close middles from unregistered extraction rules |
| Each-char-twice / token-twice as designable filter | Weak | Type-constrained chance accounting (133, 137): T1 is chance at core sweep scale; only T2-independent remains decisive (097 §D). Filter maths, not a kill of the repaired-token hypothesis |

### Digit generator (batch 15, seat 150 synthesis)

All tested classes dead **as sole mechanism** (analytic + CI
simulation, 0 oracle candidates by design): rejection sampler
(label-permutation symmetry forces uniform nonzero steps, 142);
memoryless step kernel (forces ~69 lag-2 repeats vs 0 observed,
143); shuffle-bag at block sizes 10/20/25/26/50 (144);
letter-arc system beyond P alone (145); raw human/keyboard typing
(+1 sign wrong, 146); plain PRNG extraction (P(lag ban) ~10⁻⁸¹,
147); Kronecker/Beatty/low-discrepancy pure forms (148);
ciphertext/fixed-width payload shape (149). Generator **not
identified**; residual is a conjunction (asymmetry + hard lag bans
+ gap clock + per-digit tilt + phase effects); composite
PRNG + asymmetric postprocess fits but is underdetermined (150).
Scope: these are fingerprint arguments over the 525-digit stream,
not candidate exhaustion; and per 150, identifying the generator
would add zero key-recovery bits absent an evidenced seed=key link.

### Mirror (batch 16, seat 160 synthesis)

**Demoted to imagery-only** under 160's pre-registered rule
(all-zero CI: total 37,565, hits 0). Enumerated-dead forms:
row/column/both-reversed grid readings (151), mirror doubling of
grey picks + interleavings in mask frame (152), dihedral D4 pools
(153, novel half), palindromic / 11+5+20+5+11 layout (155 —
strict mirror predicts reversed second token, contradicting the
mask; mask is translational), reversed post/token/address pools
(156), mirror + fixed-N skip incl. match-count scan (157),
mirror + colour classes (158; rot180 forces every grey O partner
= G, phase arithmetic). Proof-dead already in Round 1 and not
revived: token/glyph mirroring (`0` mirror-invariant), Atbash
cycle. **Not tested:** seat 159 pixel diff — the 2026-12-11 mirror
image is not in the repo; NOT_RUN. "Identical faces" remains a
transcription-level claim, and batch-16 green CI must not be read
as "diffed, identical".

### Rainbow (batch 17, seat 170 synthesis)

**Demoted to vocabulary-only** (all-zero CI: 53,247 unsplit, hits
0). Literal lookup **proof-dead** already in Round 1 (no target
hash published; 097 §C) and re-closed: single-target table strictly
dominated by direct enumeration (162: mt/N = 18 at P = 0.99),
DP-TMTO dead on form/cost/dominance (167), brainwallet corpora
floor guessing rank > ~4×10¹² (168). Enumerated-dead constructive
forms: reduction-function-as-grey-map H→R chains (161),
colour-order-as-reduction-order (163), grey-only non-rainbow
extraction (164), iterated sha256 2..1000 on best extracts (165:
18,064 unsplit), grey-digits-as-index-table (166). `#` plate is a
parameter-free pun (169, pixel census). Revival conditions are
exhaustive per 170: a named hash, plaintext space, and endpoint
table — none exists.

### Shanks / BSGS (batch 18, seats 173/177/180, corrected by 190)

**Demoted to pointer-only; NO-GO** (180): no interval, missing
~117 bits against the best constraint. Tonelli-Shanks and
SQUFOF/class-group readings dead (171: 824 oracle checks; 172 —
author disambiguated BSGS himself). Meme image parameter-free
(176). Two-level baby/giant-step map semantics enumerated-dead
(175: 6,031). Relation hunts negative (178: 15,283; 179: 19,500;
x-only gain √2, GLV no interval gain). Kangaroo arithmetic stands
(174: ≤2⁹⁰ trivial, 2¹⁰⁰ GO if interval evidenced, ≥2¹¹⁰ negative
EV) but is conditional on an interval nobody has derived.
**Correction that reopens a lane:** seat 190 showed the
fragmentation tax (050/067/096/173 onward, quoted in 138/180) was
wrong — splitting the interval index too, a 36-char fragment at
centred placement costs ~2^23.556 union MITM, not ~2^38.249, with
no attainability gate beyond Base58-cleanliness (~2–6%).
"Feasible only as prefix" is false; seat 138's census tested only
the prefix gate. Quote 173+190 on fragments, not 180 (batch-18
README already carries this note). 20-char fragment still dead at
every placement; token/preimage verdicts unchanged.

### Adversarial / provenance (batch 19)

| Family | Verdict | Scope / citation |
|---|---|---|
| Non-expert author pipeline, KDF/import lanes (Electrum, BIP39→BIP32, PBKDF2, scrypt, Base64, WarpWallet-style) | Dead as enumerated | 182: 355 checked unsplit, hits 0. Ranked P1 brainwallet-passphrase / P2 retrofitted-wallet null both survive as *models*; only these lanes are exhausted |
| Token-free grey-extract → hash, standard-KDF tail | Dead as enumerated | 184: 10,149 checked unsplit, hits 0; canonical forms were already dead before the tail |
| Community close-call progress since Round 1 | None found | 185: prize UNSOLVED re-verified, chronicles stale, agent-100 reopen trigger not fired. Absence-of-evidence scope: public sources searched |
| No-software by-hand pipeline | Gap proven, pipeline not constructed | 187: obstruction is exactly the extraction rule; two coherent models remain (brainwallet-origin frame+hash; known-WIF retrofit reversible grid) |
| Grid pixel channel | Closed | 188: two programmatic stages, monospace/cell renderer (advance 22.25px, residual SD 0.50px), colour = f(letter class) exactly, columns are wrap artefact; 0 candidates. Scope: distributed assets, as in 097 §A |
| Author-behaviour / key-generation models | Unresolved, not kills | 186: flawed-but-fixed ~50% / no fixed solution ~30% / expert metering ~20%; 189: key-first random WIF best fit, structured brainwallet live second; fork = did `9vw04` predate the grid or come from the key? |

Round 1 proof-kills (097 §A–C) all stand unreversed: literal
token-in-WIF, token-only solve (≥197 bits remain), literal rainbow
lookup, BSGS-without-interval, status-ID seed, grey-as-shift
(author hint), letter/colour channels carry no independent
information. Seat 190 red-teamed Round 1 and found exactly one
wrong kill — the fragmentation tax above — and verified seat 179's
harness parity hole still open.

## 3. Explicitly NOT covered (residual space)

1. **The grey-map extraction function itself.** Pool, per-digit
   semantics, and output encoding remain unknown (099, un-narrowed
   by Round 2). Every dead form above is one named semantics;
   unregistered semantics — non-grid target, per-digit count/take
   variants outside 121–129, order-only over a set defined
   elsewhere, traversal orders beyond dihedral (column-major,
   serpentine; 130 §3) — are untouched. Grey has never beaten
   controls, so there is also no positive signal to aim at.
2. **The reopened 36-char fragment lane (190).** Base58-clean
   census of all batch-13 36-char extracts + batch-14 mask frames
   at all placements, then owner-PC union MITM (~2^23.556 at
   centred placement) — proposed, not run. This is the only lane
   Round 2 *opened* rather than closed. Never in CI (a hit would
   publish the key).
3. **Brainwallet passphrase in general.** Only enumerated lists and
   KDF lanes are dead (071/072 Round 1; 182/184 Round 2). A
   grid-extracted passphrase under an unregistered extraction, or
   `9vwo4`/each-char-twice as a *filter* on some future candidate
   stream, remains live-but-unaimed.
4. **BSGS/kangaroo as finisher.** Valid the moment an evidenced
   interval ≤ ~2¹⁰⁰ appears (174/180); the missing ~117 bits are
   the whole problem. Grid-bounded-scalar + BSGS hybrid (097 §G)
   still unenumerated.
5. **Digit generator identity.** Composite PRNG + asymmetric
   postprocess is underdetermined (150); seed=key/payload link has
   zero evidence either way. Provenance-only unless that link is
   evidenced.
6. **The 2026-12-11 mirror image.** Not archived; seat 159 pixel
   diff NOT_RUN. Identical-blocks claim unverified at pixel level.
7. **Special set {G,M,N,O} joint explanation** (097 §G): still
   open; lavender-N "Nth-link" plausible, unproven.
8. **Uncompressed WIF (51 chars, '5')** cannot be excluded; both
   targets must be carried (097 §G).
9. **Author-side unknowns no enumeration can close:** flawed-but-
   fixed vs no-fixed-solution vs expert metering (186); key-first
   vs puzzle-first generation (189). Best discriminator remains a
   worked grey-map mini-example on dummy material from the author
   (186) — i.e. agent-100's ask-author path, trigger not fired by
   any public source (185).
10. **Seat 179 harness parity hole** (x-match parity audit flag),
    verified still open by 190: relation-lane negatives from 179
    carry that caveat until fixed.

## 4. Double-counts and overclaims flagged in batch READMEs

1. **Batch 17 README mislabels its total.** "Oracle checked 53247"
   includes controls (coordinator ledger: total incl. controls;
   seats 161/163/164/165/166). Real share is not stated anywhere in
   the README, so batch 17's real coverage is unknown from the
   record. Correct label: 53,247 gross oracle-lane checks, unsplit.
2. **Batch 19 README has no CI verdict.** It ends "Status before
   CI: NOT SOLVED, hits 0 pending CI verdict" — no run id, no
   counts. The counts in §1 for 181–184/190 come from the
   coordinator ledger, not the README; seat 199's reproducibility
   audit cannot trace batch 19 from the README alone. Pre-registered
   caps quoted there (≤11,232; ≤390; 14,760; ≤18,836 offers) are
   caps, not checked counts, and must not be summed as coverage.
3. **Batch 16 real/control split is approximate** (~20,429 /
   ~17,136) while the total 37,565 is exact; and whether seat 153's
   declared 900 `_overlap` offers are inside the 37,565 is not
   stated — seat 153 explicitly warns they "must not double-count
   in batch totals", so up to 900 of the gross may be re-checks of
   seat 151 cells. Unresolved from the README.
4. **Batch 16 green ≠ mirror image verified.** Seat 159 NOT_RUN
   (image missing) inside a GREEN batch; the README does flag this
   correctly — flagged here so the census does not launder it.
5. **Batch 14 gross is not unique coverage** — README declares the
   overlaps itself (canonical-frame repeats of batches 11–13 E2;
   seat 131 seen-set seeded with seat 092). Correctly declared;
   consequence is that 9,304 real cannot be added to batches 11–13
   real as new coverage.
6. **Batch 18 relations must not merge with oracle counts**
   (34,783 relations vs 6,855 oracle). README keeps them separate;
   any programme total that adds them overclaims. Also seat 174's
   disclosed local-arithmetic deviation (no EC/candidates, CI
   re-verifies) is recorded in the README — a law deviation,
   disclosed, not hidden.
7. **Batch 13/14 control ratios** (23,464 : 6,035 and 36,848 :
   9,304, ~3.9×) mean headline batch totals are ~80% controls.
   READMEs split them correctly; quoting batch totals without the
   split overclaims real coverage ~4.9×.
8. **Round 1 seat-074 ambiguity inherited:** agent-097 §E lists 074
   as 486 "oracle-checked (unique)" while seat 140 describes the
   same 486 as "incl. controls" (and 486 > 460 generated supports
   140). Up to ~half of that one line may be controls inside the
   275,629 Round 1 headline. Immaterial to the verdict, material
   to quoting 275,629 as pure real coverage.
9. **Fragment-pricing overclaim, already corrected in-record:**
   batch-18 README/180 quoted pre-190 fragment costs; README now
   carries the correction note. Anyone citing 180 alone re-imports
   the wrong kill.

No other README count failed arithmetic: batch-17 seat breakdown
sums exactly; batches 11+12 real/control sum to 604/2,198 as seat
140 states; Round 1 259,274 + 3,984 + 12,371 = 275,629 exactly.

## Candidates checked (this seat)

0. Census and arithmetic on published counts only; no enumeration,
no local run, no oracle query.

## Hits

0 (Round 2 gross: 207,557 oracle-lane checks incl. controls and
unsplit, + 34,783 relation checks, + 141 synthetic; hits 0,
truncated 0, NOT SOLVED).

## Verdict

Round 2 performed 50,715 known-split real oracle checks, 83,390
known-split control checks, and 73,452 unsplit oracle-lane checks
(batches 17 and 19 seats 182–184), plus 34,783 relation checks and
141 synthetic verifier cases — all hits 0, truncated 0 — and no
unique-candidate total exists because cross-seat overlap is
declared but unquantified. By enumeration it killed the full
960-combo cursor-advance cross-product, the named scan semantics
121–129 plus match-count (157), the pre-registered mask-middle
frame family (demoted weak, 140), every tested digit-generator
class as sole mechanism (150), mirror operations as enumerated
(demoted imagery-only, 160, pixel diff NOT_RUN), rainbow
constructive forms (demoted vocabulary-only, 170), Tonelli/SQUFOF
and two-level Shanks forms (BSGS demoted pointer-only, NO-GO,
180), and the adversarial KDF/token-free/grey-free tails
(182–184). Grey has still never beaten M/G/N/shuffled controls in
any pipeline. The one lane Round 2 opened is seat 190's corrected
36-char fragment pricing (~2^23.556 centred union MITM, census +
owner-PC run proposed, not executed). Everything else residual is
the same single unknown as Round 1 — the grey-map extraction
function — plus author-side model uncertainty (186/189) that no
enumeration can close.

## Next step

Seats 191/193–200 should quote §1's lane-split gross figures, never
a summed unique total; seat 199 should trace batch 19's missing CI
run id and batch 17's real/control split from CI logs, and resolve
whether seat 153's 900 overlap offers sit inside batch 16's 37,565.
Any post-200 work starts from §3 only: the 190 fragment census +
owner-PC MITM, or the ask-author mini-example (186/100) — re-running
any §2 enumeration is wasted seats.
