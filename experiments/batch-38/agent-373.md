# Agent 373 — Negative ledger v4 (batches 21–37, synthesis 291–300 + 370)

**Candidates checked by this seat: 0. Hits: 0. NOT SOLVED.**
Ledger/bookkeeping only: no enumeration, no local run, no oracle
query, no author contact, no shared file edited, no commit.
Sources read by assignment: batch READMEs 21–37 and synthesis
seats 291–300 (batch 30) and 370 (batch 37). Counts below are
quoted from those records only; nothing was re-measured here.
CI is the only judge for every count cited; a count not in a
CI-green record is recorded as unpublished/unrun, never as zero.

## 0. Rules of this ledger (binding on quotation)

1. **Status vocabulary is exactly four values:**
   `closed-null` (searched/enumerated as stated, hits 0, scope
   bound), `deferred` (measured or specified, deliberately not
   searched/admitted yet), `unrun` (specified or flagged, never
   executed), `conditional` (verdict holds only under a named
   condition/model/trigger). No other status word may be
   substituted when quoting a row.
2. **Truncated, duplicate-heavy, or unrun work is never closure.**
   A row with `truncated > 0`, truncated unstated, an unrun leg,
   or unpublished per-cell counts is listed as
   deferred/unrun/conditional as applicable, even if its parent
   batch verdict sounds closed. Lower-bound counts support no
   closure claim (seat 370 §1/§2.1).
3. **Gross is workload, not unique coverage.** No
   unique-candidate total exists programme-wide (seat 292):
   cross-seat/cross-batch overlap is unmeasured, and batches
   23/26/28/29 do not split real from control. Synthetic,
   simulation, census, structural, and point-check counts are
   never added to an oracle headline.
4. **Controls never searched, never signal.** Control counts are
   baselines for separation only. "Controls ≥ real" is recorded
   as no-separation, not as a negative result about the key.
5. **Priceable ≠ run ≠ authorised.** Batch-37 tier rows are
   measured and priceable-not-run (seat 370 §5:
   TIER-TABLE-FINALISED authorises no run, builds no solver,
   moves no weight). Run A remains NOT STARTED, solver UNBUILT,
   run NO-GO (batch-32 verdict MITM-NOT-READY-SOLVER-UNBUILT).
6. Weights carry verbatim **K 6.4 / P 5.5 / N 88.1** (judgement,
   seats 249/259), with the seat-259 discrepancy (unapplied
   conditional fold 5.6/3.4/91.0) carried by name unresolved
   (batches 34/36/37 READMEs). No row below moves K/P/N.

## 1. Per-lane ledger v4

Candidates-checked column states the lane type in parentheses;
only "oracle" rows are candidate checks. All rows hits 0,
relation_hits 0 wherever reported.

| Lane | Seats | Candidates checked | Truncated | Controls result | Status | Reopening trigger |
|---|---|---:|---|---|---|---|
| MITM solver design + synthetic proofs (baby/giant, interval audit, planted recovery, negative control, checkpoint spec) | 201–210 | 0 real (synthetic 70,231) | n/a (synthetic) | Negative-control deterministic nulls; no real extract searched | conditional | Compiled solver + CI synthetic e2e/negative-control green + owner session approval (seats 296/320 gates); design READY alone never reopens as a search |
| Fragment census expansion L29–44 design, mirror/dihedral, post-text/token-frame, placement pricing | 211–220 | 0 (census/pricing only) | **Yes — seat 211 expansion capped** (census lane) | Anchors F=169 real vs controls 202/254/267/228: controls equal/higher, no separation | deferred | Re-census of the capped expansion split/raised-cap with truncated=0; until then its counts are lower bounds, not closure (superseded in part by batch-37 measured tiers, §2) |
| Fragment dedupe inside census (gross vs distinct) | 219 (in 211–220) | 0 (census) | Not stated for this seat | Duplicate excess real F 161, denominator not in README — no duplicate rate derivable | conditional | Published denominator + counts-only hash-set union in CI; duplicate excess alone prices nothing |
| Grey residual 9 cells (pool-restricted, seek-order, source-sequence, traversal, before-match, word-level, chunk coordinate, L37–40 census/hash, hybrid state) | 221–230 | 35,239 oracle, unsplit real/control; generated 71,777, **duplicates 36,538 (50.9%)** | 0 | No real/control split in README; overlap exclusions vs seats 092/153 declared, excluded count unpublished | closed-null | Author-supplied axis value, or a G2-passing separation / sourced parameter promoting one named cell (seats 293/295); more enumeration in the same nine cells is maintenance, not reopening |
| Digit generator round 2 (Python MT, JS Math.random, numpy, spreadsheet, date/time seeds, small seeds 0–999×20, constrained models) | 231–240 | 19,022 oracle (real 11,482 / control 7,540, seat 236); sims ~99k streams + 457,376 stream-prefix + 20,000 seed prefixes (not candidates) | **Not stated** | Only batch in 21–29 with exact real/control split; no full match in sims | conditional | Breakdown/new author post naming tool, seed, generation order or format; or a mechanism predicting an unused observable (two-block letter cycle 239, pair-unit layout 235) before checking (seat 294). Generator CLOSED provenance-only; oracle sub-lane may not be quoted truncated=0 |
| Key-first retrofit simulation | 241–250 | 0 oracle (sims ~140k, approximate units) | n/a (simulation) | Weights K10.2/P6.5/N83.4 judgement at that point; fingerprint from filler, not key | conditional | Derived interval, control-beating fragment extraction, or author material fixing construction order (seat 294); K-STRAINED as simulated is not a key-space closure |
| Puzzle-first construction (passphrase, skip-native, brainwallet slice, fingerprint mixture, manual, token construction, old wallet) | 251–260 | 324 oracle, unsplit; seat 253 slice ≤328 offers — **4-offer gap unexplained** | **Not stated** | No split published; old-wallet LR≈10.5 is judgement, not coverage | conditional | Same three triggers as key-first row; P-STRAINED as simulated, D-BOTH-STRAINED, null leads. Generated-vs-checked gap must be explained before any exact quotation |
| Public surface, indexed leg (aggregators, alliance, close claims, author first-puzzle) | 261–270, 323–324 | 0 (surface census) | n/a | Aggregators lag repo; alliance 76 members gated, no delta; close claims LR≈1 unreconstructible | closed-null | Named operational item, claimed solve with reconstructible method, or prize movement; no calendar re-census (batch-33 recommendation: trigger-only) |
| Public surface, X replies leg | 261–270 flag; 321 (28 status URLs P0 9/P1 8/P2 11 + profile tabs) | 0 | n/a | X replies unindexed; positive-control status is the parent live-browser leg, not this record | unrun | Parent live-browser capture/classification of the seat-321 target list, or explicit owner deferral; surface must not close as checked without it (batch 33: SURFACE-INCONCLUSIVE) |
| Public surface, video metadata leg (KryoTutorias) | 261–270; 322 | 0 (index leg: 11 queries EN+PT, no new video/transcript) | n/a | Metadata HTTP 429 again (4th seat); index negative is not metadata null | unrun | Successful metadata fetch (429 cleared) via parent leg; until then recorded UNRUN, never null |
| Public surface, Reddit leg | 325 | 0 (census) | n/a | Index effectively blind to reddit.com — positive controls fail, so four Reddit censuses are not independent; Bitcointalk negative stronger (controls return real threads) | deferred | A search route with passing positive controls for reddit.com; Bitcointalk sub-leg stands closed-null as enumerated |
| Prize state | 268; 329 | 0 (two explorers) | n/a | UNMOVED 2026-12-12, 2,020,760 sats, 2 UTXOs, mempool 0, both explorers identical | closed-null | Funds move / mempool spend — ends current ranking, sealed-hit protocol applies |
| Encoding zoo round 2 (base conversions, pair→byte, colour stream, QR/barcode, phonetic, coordinate, musical/keyboard) | 271–273, 275–278 | 83,432 oracle unsplit incl. seat-274 zero (271:16,529 272:15,170 273:15,448 275:9,301 276:13,592 277:13,257 278:135); structural 6,300 signals (275) outside oracle count | 0 | Seat 272 runs M/G/N controls inside the 83,432, share unstated; colour period-26 zero conditional entropy (273); QR/barcode structurally dead | closed-null | Named new encoding family outside the enumerated set, or author parameter naming an encoding; ENC-NULL-AS-ENUMERATED must always carry the next row's caveat |
| Stego residuals, pixel leg | 274 | **0 — PIL_MISSING** | n/a (never ran) | No pixel control result exists | unrun | PIL-available CI rerun of the pixel leg (cf. seats 159/299 degraded-green pattern); batch-28 GREEN does not cover this leg |
| Algebraic lanes (pubkey relations, checksum algebra, small-factor, hash160, prefix/suffix taxes) | 281–282, 286–288 | 38,930 oracle by seat breakdown (281:13,521 284:11,263 286:13,721 288:425), unsplit; +808 point checks (relation lane); synthetic 31,164 | 0 | No controls declared; real share unstated. **README headline ~39,930 does not reconcile — exact 1,000 gap, 808 inside/outside unstated (seat 292 §3.1); this ledger uses 38,930** | conditional | Derived interval (revives BSGS/kangaroo/rainbow with a target) or author parameter; ALG-CONDITIONAL-ONLY, no interval derived. Coordinator correction of batch-29 headline from CI logs still owed |
| BSGS A/B containment, kangaroo plan | 283–285 | 0 real interval search (synthetic 4,014 in 283) | 0 (synthetic) | BSGS B metadata >86-bit shortfall; containment fails | conditional | Containment certificate / real published interval passing the seat-347 gate; metaphor-only and tools-expected readings (0.75 combined) license no run |
| Negation tiling / GLV / rainbow / two-fragment meets | 289 | 0 (synthetic 4,518) | 0 (synthetic) | Giant 2^31.514 → ~2^30.6 is a cost reduction, not a run; GLV/kangaroo/rainbow closed for this shape | conditional | Adoption only via batch-32 seat-312 conditions (320 adoption + 314/315 re-proof + 317 re-verified + centre total ≤2^30.75); rainbow remains vocabulary, not a shortcut |
| Synthesis v3 + owner decisions A (author ask) / B (MITM Run A) / C (breakdown watch) | 291–300 | 0 (synthesis/design) | n/a | Ranking v3: fragment MITM #1 test-EV, grey weak/near-dead; gaps U0–U5 none collapsed; reproducible-with-gaps (mirror PNG + PIL legs missing, seat 299) | deferred | Owner ruling on each decision separately (approve/decline on the record, seat 298); no author contact and no run authorised by synthesis. Mirror-image archive + seat-159 rerun is a parent archival leg |
| Breakdown-post intake | 301–310; 327 | 0 | n/a | INTAKE-NOT-LANDED on public index, LR=1 schedule fact; aggregator/index lag ≥~1.5 days quantified | unrun | Breakdown actually lands: score verbatim against seat-293 rubric / seat-303 routing; theme/closeness content LR=1, parameters only trigger a bounded batch |
| MITM Run A/B readiness re-evidence + owner session pack | 311–320 | 0 real (synthetic CI 35,009 = 313:13,529 314:16,184 315:5,242 317:54) | 0 (synthetic) | Tiled negative control 315: wrong-only union triple-zero, completed == planned; overshoot surfaces as verified_out | unrun | Solver built + benchmark gate (bench unit = planned-total unit, owner session window declared) + checkpoint/sealed-hit integration + owner approval. Verdict MITM-NOT-READY-SOLVER-UNBUILT; Run B `--expect-*` were UNSET, not zero, before batch 37 |
| Artefact provenance / tool fingerprint (font, JPEG, palette, geometry, hint media, typography, letter cycle, colour assignment) | 331–340 | 0 (provenance census; check scripts CI-green) | n/a | Provenance ceiling m≤2, below LR 20/30 flip bars; JPEG fingerprint is X/archive pipeline's (~30:1), author-tool LR=1; no named font face >≈1/3 | closed-null | Seat-240 trigger (i): a G-layer named generator only — renderer/encoder provenance is its explicit non-trigger. T1-NOT-FIRED; generator stays CLOSED provenance-only |
| Provenance pixel leg | 333 | **0 — PIL_MISSING in stock CI** | n/a (never ran) | No conclusion depends on it, per README | unrun | PIL-available CI rerun; palette row above is closed only at the non-pixel level |
| Hint-contradiction formalisation (mask arithmetic, 0/lowercase vs Base58, BINGO, spelling, mirror classes, rainbow utility, BSGS-vs-Brian, skip-N sourcing) | 341–350 | 0 (formalisation; check scripts CI-green) | n/a | Repair-uniqueness control: 22.5% of shape controls share profile, uniqueness LR≈1; every mask class yields zero MITM fragments from mask alone | closed-null | Parameter-bearing author content separating a named class; HINT-NULL-AS-ENUMERATED, theme LR=1 throughout, no lane authorised by batch 35 |
| Mirror duplication X+X / 40-pick continuation residual | 345 | 0 (specified ≤360 offers with M/G/N/shuffled controls) | n/a (not run) | Controls specified, not executed; asymmetry channel NOT_RUN (2026-12-11 image unarchived) | unrun | Trigger-gated authorisation of the specified lane + archived image for the asymmetry channel; prior weak, identity/imagery prior 0.70 |
| Skip-N trigger-gated test | 348 | 0 (frozen: 56 real + 224 control extracts, oracle cap 0) | n/a (not authorised) | No N author-sourced; 14 hint-derived candidates priced, 25% residual unsourced | deferred | Author-sourced N or declared trigger; no N sweep meanwhile |
| Construction-direction discriminators (old-wallet timeline, token-predates, flawed-vs-metering, cadence, self-change, first-puzzle prior, close-call pattern, sensitivity) | 351–360 | 0 (discriminator analysis; 354/358 check scripts CI-green) | n/a | Token-predates positive controls fail (sensitivity 0.05–0.30), absence weak, Δ=0; no statement-type observable reaches N's flip price (bars 20/30) | conditional | Control-beating corroborating test or hit only; DIR-N-SUBDIVIDED, flawed favoured over metering ≈3:1 inside N (repartition, not new evidence). HINTS header "26 posts/31 records" stale vs 29 rows — flagged, correction owed |
| Solver-theory census candidates (ECDSA nonce reuse, sibling-address harvest, leaked-key corpus, tx-field inventory, transcription gate, HNP lattice, curve certificate, quantum) | 328 | 0 (pre-registration design) | n/a | #1 S1 nonce reuse named untested by seat 087 §5, prior 0.1–0.5%, decisive if positive | unrun | Separate authorisation per candidate; none outranks MITM Run A or breakdown intake. Quantum item deferred by design |

## 2. Batch-37 measured tiers — priceable-not-run

Batch 37 (361–370): 10/10 ran, cumulative 370, candidates 0,
hits 0, CI 48933814407 GREEN first push, **truncated=0
everywhere in seats 361–368**. Verdict TIER-TABLE-FINALISED
(seat 370 §5 vocabulary): Run B/C become priceable sessions for
a future owner decision — **no run authorised, solver still
UNBUILT, weights unchanged**. Anchors reproduced: real 169,
controls 202/254/267/228. Run A unchanged verbatim: NOT
STARTED, L=36, F=169, tier12=66, distinct=1586, truncated=0,
p=2..9 ungated, controls never searched, real candidates 0.

| Lane (tier) | Seats | Candidates checked | Truncated | Controls result | Status | Reopening / run trigger |
|---|---|---:|---|---|---|---|
| R0 frozen Run A (L36 grand union, p=2..9) | 220 freeze; 311–320, 361–370 re-asserted | 0 real (F_unique=169 admitted, 0 searched) | 0 | Controls 202/254/267/228 ≥ real 169, never searched | unrun | Decision B: solver + benchmark + checkpoint integration + owner session approval, exact `--expect-*` 1586/66/169 never adjusted on the owner PC. Completed null would close exactly the 169 extracts at p=2..9, nothing wider |
| R1 L40 | 362, 361 | 0 (F_unique=336 measured, total exponent 2^18.0) | 0 | Per-length control denominators in census record; no D4 flag quoted in README | unrun | Run A completed (hit cancels B; incomplete/mismatch blocks B) + separate Run B approval. Priceable-not-run |
| R1 L39 | 362, 361 | 0 (F_unique=338, 2^21.3) | 0 | As L40 row | unrun | As L40 row; R1 order L40,39,38,37 |
| R1 L38 | 362, 361 | 0 (F_unique=346, 2^24.5) | 0 | As L40 row | unrun | As L40 row |
| R1 L37 | 362, 361 | 0 (F_unique=348, 2^27.7; whole R1 tier cheaper than Run A) | 0 | As L40 row | unrun | As L40 row |
| R1b novel L36 families (11 families deduped vs R0) | 363, 361 | 0 (union 471 − R0 overlap 160 = novel F_unique=311, 2^30.9) | 0 | Renamed-vs-genuinely-new pre-registered (scan_exact novel must be 0) | unrun | Run B approval after Run A verdict, own `--expect-*`; R0-overlap removals shrink R1b, never R0 |
| R2 L41–44 gate-passers | 364, 361 | 0 (admitted supply 0, survivors 0, planned 0 — measured zero, not UNSET) | 0 | All families cap at L40 | closed-null | New declared supply above L40 only; empty-by-supply is a supply closure, not a search null. Pricing/crossover finalised for any future supply |
| R3 L35 subset | 365, 361 | 0 (F_unique=479 measured; frozen band ≤32: 14 admitted / **465 deferred**; tiled ≤35: 218 admitted / **261 deferred**) | 0 | Controls 388/393/477/476 — real 479 not control-beating | deferred | Run C separate owner decision after Run B verdict + benchmark at b=26; subset null must carry deferred count in its first sentence (seat 369), deferred remainder never worded closed |
| R4 L34 admission | 366, 361 | 0 (F_unique=490; qualifiers=143 via D4-flagged post_text_token family, multiplicity≥2 route 0; R4_VERDICT=QUALIFIERS_LOWER_BOUND) | 0 | D4 control-excess is the sole qualifier route; qualifier count is a lower bound, not exact | deferred | Run C decision with admission route per fragment class stated; non-qualifying remainder stays deferred, lower-bound caveat travels with any quotation |
| R5 L29–33 | 361 (exclusion row) | 0 (F_unique 499..558 across L33–29, counts recorded) | 0 | Controls recorded, never searched | deferred | Single-fragment exception only: multiplicity ≥3, single declared motivated placement, own declared decision (seat 370 §0); no union, no subset |
| R6 L24–28 | 217; 361 (exclusion row) | 0 | 0 (census rows in 361) | — | deferred | Own decision against the memory-bound infeasibility result (L24–28 MITM infeasible at any F≥1, seat 217); excluded ≠ searched-null |
| Hash lanes H1 (complementary, ex-228) | 228; 367 | Already run sunk in batch 23 (inside its 35,239), hits 0; **per-cell counts unpublished** | 0 in batch 23 | Per-cell control split unpublished | conditional | Recover per-cell counts from CI log or carry unpublished — no estimates (seat 367). Separate ledger row beside tiers; does not re-price R0 absent declared re-freeze |
| Hash lanes H2 gaps | 367 | 0 (proposed) | n/a (not run) | — | unrun | Declared authorisation with caps + controls denominators before any count exists |
| Tail gates p=10 | 205; 368 | 0 (admissible, priced) | 0 | Gate pass ≠ signal (D3) | unrun | Run B territory only, priced separately with own counts; never applied inside R0 (gating R0 voids its null, seat 313) |
| Tail gate p=11 | 368 | 0 (declared-decision only) | 0 | Gate pass ≠ signal | conditional | Explicit declared decision naming p=11 before any run |
| Tail gates p≥12 | 216; 368 | 0 (expected giant 2^35.7→2^60.5, passers guaranteed bulk) | 0 | Dead at family scale confirmed three ways | closed-null | Family-scale change in supply/pricing model by declared decision (220 D8); individual-fragment exceptions need their own pricing, not this row |

Deferred-ledger discipline (seat 369, pre-registered):
deferred ≠ closed ≠ unranked ≠ empty; reason codes and
accounting identities apply; every deferred count above traces
to its tier row, and admitted + deferred = F_unique wherever a
cut exists (R3 frozen 14+465=479; R3 tiled 218+261=479).

## 3. Gross reconciliation v4 (workload only)

- Batches 21–29 gross oracle-lane checks: **176,947**
  (11,482 known-split real, 7,540 known-split control,
  157,925 unsplit), hits 0 — seat 292, unchanged.
- Batches 30–37 oracle-lane checks: **0** in every batch README
  (30 synthesis, 31 intake, 32 readiness synthetic 35,009,
  33 surface, 34 provenance, 35 formalisation, 36
  discriminators, 37 census). Synthetic/census/design counts in
  those batches are not candidates and are not added.
- Cumulative programme gross therefore stands at **660,133
  oracle-lane checks performed, hits 0** (seat 292 baseline:
  Round 1 275,629 + Round 2 207,557 + batches 21–29 176,947),
  known-split real 337,826, with 231,377 unsplit on top.
  **This is not unique coverage**; no unique total exists.
- Standing duplicate warning: batch 23 generated 71,777 →
  checked 35,239 after 36,538 duplicates. Any checked-only
  gross may hide a comparable generated multiple, before
  cross-batch overlap.
- Record defects carried, not buried: batch-29 headline
  1,000-count gap; seat-211 census cap inside any
  "truncated 0 throughout" claim; truncated unstated in
  batches 24/26; batch-26 324-vs-328 gap; seat-274/333/159
  pixel legs never run in CI; mirror PNG unarchived (seat
  299); HINTS header stale (29 rows); seat-259 weights
  discrepancy; hash-lane H1 per-cell counts unpublished;
  R4 qualifiers a lower bound. Each defect's row above is
  statused so it cannot be quoted as closure.

## 4. What this ledger does not close

The two instruments that can move the tree (seat 297) are both
still owner-gated and unrun: a parameter-bearing author
disclosure (breakdown only if it carries parameters, else
LR=1; Decision A unapproved, no contact made or authorised
here) and Run A's verdict (Decision B unapproved, solver
UNBUILT). Batch-37 finalisation made Run B/C priceable; it did
not run, authorise, or ready any of Run A/B/C. Every
closed-null row above is scope-bound to its enumeration;
nothing here revives a killed family, and nothing here kills
grey-map, a construction direction, or the null beyond the
exact scope stated in its row.

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. Cumulative programme
370 seats through batch 37, gross 660,133 oracle-lane checks
(workload, not unique), prize unmoved as of batch-33 seat 329.
This seat searched nothing, ran nothing locally, contacted
nobody, edited no shared file, and committed nothing.

## Next step

Coordinator: quote rows only with their status and scope;
correct the batch-29 headline and HINTS header from record;
keep X-replies/video/Reddit legs, pixel legs, mirror archive,
and Decisions A/B/C as named unrun/deferred items in front of
the owner. Any future run (A, then B, then C) is counted in its
own batch with generated/duplicates/checked/real/control/
truncated per seat 292 §5, and its null closes exactly the
searched unique fragments at exactly the searched placements,
deferred counts stated first.
