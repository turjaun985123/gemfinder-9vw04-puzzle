# Agent 392 — Negative ledger v4 FINAL (unique vs gross, per-lane status)

**Candidates checked by this seat: 0. Hits: 0. NOT SOLVED.**
Counts/bookkeeping only: no enumeration, no oracle query, no local
run, no author contact, no candidate/fragment/scalar string
reproduced, no shared file edited, no commit. Sources: seat 373
(negative ledger v4, batches 21–37), seat 374 (counts
reconciliation, seats 1–370), batch-37 README, batch-39 README;
batch-38 README consulted only for its zero-candidate delta and
pixel-leg closure (see §4). Every count below is quoted from those
records; nothing was re-measured here. CI is the only judge.

## 0. Binding quotation rules

1. **Status vocabulary is exactly four values:** `closed-null`
   (searched/enumerated as stated, hits 0, scope bound),
   `deferred` (measured/specified, deliberately not yet
   searched/admitted), `unrun` (specified/flagged, never executed),
   `conditional` (verdict holds only under a named
   condition/model/trigger). No other status word may be
   substituted when quoting a row.
2. **Truncated, duplicate-heavy, or unrun work is never closure.**
   Any row with truncated > 0, truncated unstated, an unrun leg, or
   unpublished per-cell counts stays deferred/unrun/conditional
   even if its parent batch verdict sounds closed. Lower-bound
   counts support no closure claim.
3. **Gross is workload, not unique coverage.** No unique-candidate
   total exists programme-wide (§1). **Lanes are never summed
   across:** oracle, synthetic, simulation, census/fragment-distinct,
   relation/point-check, structural-signal, and surface/design
   counts are different quantities; adding any two is an error,
   not a bigger headline.
4. **Controls never searched as signal.** Control counts are
   separation baselines only; "controls ≥ real" is no-separation,
   not a negative result about the key.
5. **Priceable ≠ run ≠ authorised.** Batch-37 tiers are measured
   and priceable-not-run; batch 39 is DECISION-PACK-READY with
   Gate A author ask GATE-A-UNAPPROVED and Gate B MITM
   GATE-B-NO-GO. Run A NOT STARTED, solver UNBUILT. No row here
   authorises a run or author contact.
6. Weights carry verbatim **K 6.4 / P 5.5 / N 88.1** (judgement;
   seat-259 unapplied conditional fold 5.6/3.4/91.0 carried by
   name, unresolved). No row below moves K/P/N.

## 1. Unique vs gross — final statement

- **Gross: 660,133 oracle-lane checks performed, hits 0**,
  seats 1–370, unchanged through batch 39 (batches 38 and 39 each
  publish candidates checked 0, hits 0; cumulative 390 agents).
  Reconciliation (seat 374): Round 1 (01–10) 275,629 + Round 2
  (11–20) 207,557 + batches 21–29 176,947 + batches 30–39 0
  = 660,133 exactly.
- **Split:** known-split real 337,826 (~51%), known-split control
  90,930 (~14%), unsplit 231,377 (~35%);
  337,826 + 90,930 + 231,377 = 660,133. Batches 17, 23, 26, 28,
  29 and 20,205 of batch 19 never split real from control; batch
  28 provably contains controls inside its unsplit count, so the
  true real share of the unsplit 231,377 is unknown and below
  100%. Batch 16's split is approximate (~20,429 / ~17,136), so
  both known-split totals inherit that approximation.
- **Unique: does not exist as a number.** Cross-seat/cross-batch
  overlap is declared in places and quantified almost nowhere
  (only seat 093's 258 cross-seat exclusions and the
  fragment-census unions are mechanical). Named within-script
  duplicates removed before checking total 44,944, including
  batch 23's 71,777 generated → 35,239 checked (36,538
  duplicates, 50.9%) — the standing warning that checked-only
  gross may hide a comparable generated multiple, before
  cross-batch overlap. Bounds only: unique ≤ 660,133; the only
  large conditional floor in the record is seat 079's 229,225.
  Between floor and ceiling the unique total is **unknown**, and
  no arithmetic on README counts can recover it. A unique claim
  requires a counts-only hash-set union across seats run in CI —
  never done for the oracle lane.
- **Lane definition shifts (seat 374 D5):** Round 1 excludes its
  5,320 shuffled controls from the headline; later split batches
  include controls inside gross; unsplit batches mix both
  unknown. 660,133 is a workload sum under three definitions,
  not one quantity. Quoting it as unique candidates, or as real
  coverage, overstates the record.
- **Discrepancies carried, not smoothed (seat 374 D1–D7):**
  D1 batch-29 headline ~39,930 vs seat-breakdown 38,930 — exact
  1,000 gap, 808 point checks inside/outside unstated; the
  cumulative uses 38,930 and the batch-29 README correction is
  still owed. D2 seat 074 checked 486 > generated 460, controls
  inside a line counted in the Round-1 "real" headline. D3
  batch-26 ≤328 offers vs 324 checked, ≤4 gap unexplained. D4
  batch-16 approximate split (above). D5 lane-definition shift
  (above). D6 truncation refrain lane-false (§3). D7 overlap
  unquantified — the permanent unique-total blocker.

## 2. Per-lane ledger (status + scope; lanes never summed)

Oracle rows are the only candidate checks. All rows hits 0,
relation_hits 0 wherever reported. Counts in non-oracle lanes are
stated in their own units and must not be added to 660,133 or to
each other.

| Lane | Seats | Count (own lane only) | Status | Scope / reopening trigger |
|---|---|---:|---|---|
| Oracle checks, Rounds 1–2 + batches 23/24/26/28/29 | 1–370 | 660,133 gross oracle-lane checks (§1 split) | conditional | Workload only; unique unknown, unsplit 231,377, D1–D7 apply. Never quote as coverage |
| Grey residual 9 cells | 221–230 | 35,239 oracle unsplit; generated 71,777, duplicates 36,538 | closed-null | Scope = those nine cells as enumerated; reopen only on author axis value or G2-passing separation |
| Digit generator round 2 | 231–240 | 19,022 oracle (real 11,482 / control 7,540); sims in sim lane below | conditional | Generator CLOSED provenance-only; truncated not stated, so oracle sub-lane may not be quoted truncated=0 |
| Puzzle-first construction | 251–260 | 324 oracle unsplit; ≤328 offers, ≤4 gap | conditional | Truncated not stated; gap must be explained before exact quotation |
| Encoding zoo round 2 | 271–278 | 83,432 oracle unsplit incl. seat-274 zero; structural 6,300 signals in structural lane | closed-null | ENC-NULL-AS-ENUMERATED, always with the pixel-leg history (§4); seat-272 controls inside the 83,432, share unstated |
| Algebraic lanes | 281–288 | 38,930 oracle unsplit (seat breakdown); +808 point checks in relation lane; synthetic 31,164 in synthetic lane | conditional | ALG-CONDITIONAL-ONLY, no interval derived; D1 headline correction owed |
| MITM solver design + synthetic proofs | 201–210, 311–320 | 0 real; synthetic 70,231 (batch 21) and 35,009 (batch 32), synthetic lane | conditional | Design/readiness only; verdict MITM-NOT-READY-SOLVER-UNBUILT; reopening = built solver + CI synthetic gates + owner approval |
| BSGS / kangaroo / GLV / rainbow / negation tiling | 283–285, 289 | 0 real interval search; synthetic 4,014 + 4,518, synthetic lane | conditional | Containment fails; cost reductions are not runs; adoption only via batch-32 seat-312 conditions |
| Key-first / puzzle-first simulation | 241–260 | 0 oracle (key-first); sims ~140k approximate units, sim lane | conditional | K-STRAINED / P-STRAINED as simulated; not key-space closure |
| Digit-generator simulation | 231–240 | ~99k streams + 457,376 stream-prefix + 20,000 seed prefixes, sim lane | conditional | Approximate, mixed units, incommensurable with oracle counts |
| Fragment census / measured tiers | 211–220, 361–370 | 0 oracle; F_unique fragment-distinct counts (§5), census lane | deferred | Priceable-not-run; see §5 for per-tier status. Fragment-distinct ≠ oracle-checked candidates |
| Relation / point checks | 08, 18, 29 | 14,869 + 34,783 relations; 808 point checks; relation lane | conditional | Excluded from gross by design; 808 inside/outside batch-29 headline unstated (D1) |
| Structural signals | 275 | 6,300 signals, structural lane | closed-null | Correctly outside batch 28's 83,432; never added to oracle gross |
| Artefact provenance / tool fingerprint | 331–340 | 0 (provenance census) | closed-null | Provenance ceiling below flip bars; pixel sub-leg history in §4; T1-NOT-FIRED |
| Hint-contradiction formalisation | 341–350 | 0 (formalisation) | closed-null | HINT-NULL-AS-ENUMERATED, theme LR=1; no lane authorised |
| Construction-direction discriminators | 351–360 | 0 (analysis) | conditional | DIR-N-SUBDIVIDED; repartition inside N, not new evidence; HINTS header since corrected to 29 rows (batch 38) |
| Public surface, indexed + Bitcointalk legs | 261–270, 323–325 | 0 (surface census) | closed-null | Trigger-only re-census; no calendar re-census |
| Public surface, X replies leg | 321 | 0; 28 status URLs listed | unrun | Parent live-browser capture/classification owed; surface must not close as checked without it (SURFACE-INCONCLUSIVE) |
| Public surface, video metadata leg | 322 | 0; index leg negative only | unrun | Metadata fetch HTTP 429 (4th seat); index negative is not metadata null |
| Public surface, Reddit leg | 325 | 0 (census) | deferred | Index blind to reddit.com, positive controls fail; needs a route with passing controls |
| Prize state | 268, 329 | 0; UNMOVED 2026-12-12, 2,020,760 sats, 2 UTXOs, mempool 0 | closed-null | Funds move / mempool spend ends current ranking; sealed-hit protocol applies |
| Breakdown-post intake | 301–310, 327, 383 | 0; INTAKE-NOT-LANDED | unrun | Scores verbatim against seat-293 rubric if/when it lands; theme content LR=1 |
| Author-ask / decision pack | 291–300, 381–390 | 0; DECISION-PACK-READY, Gate A UNAPPROVED, Gate B NO-GO | deferred | Owner ruling per gate separately; no contact made or authorised; one line moves one gate |
| Solver-theory census candidates (nonce reuse S1 et al.) | 328, 371 | 0 (pre-registration); S1 fixtures missing | unrun | Separate authorisation per candidate; S1 fixture spec owed (fetch outside CI) |
| Mirror duplication / asymmetry channel | 345 | 0; specified ≤360 offers, not run | unrun | Trigger-gated authorisation + archived mirror image owed |
| Skip-N trigger-gated test | 348 | 0; frozen 56 real + 224 control extracts, oracle cap 0 | deferred | Author-sourced N or declared trigger; no N sweep meanwhile |

## 3. Truncated — explicit

- **Seat 211 fragment-census expansion was capped** (census lane;
  no candidate eaten). Its counts are lower bounds, not closure;
  superseded in part by batch-37 measured tiers (§5), which are
  truncated=0 in seats 361–368. Any "truncated 0 throughout"
  claim must be lane-qualified and name this cap.
- **Truncated not stated** (not 0) for the oracle lanes of
  batches 24 and 26. Those rows are conditional above and may
  not be quoted truncated=0.
- **Duplicate-heavy is not truncated and not closure:** batch 23
  removed 36,538 duplicates before checking; checked counts are
  post-dedupe inside each script only.
- Batch 37 census seats 361–368: truncated=0 everywhere, CI
  48933814407 GREEN. Batch 38 CI 48934367398 GREEN and batch 39
  CI 48934563641 GREEN, both candidates 0 — these greens cover
  their own legs only, not the unrun legs in §4.

## 4. Unrun — explicit (never null, never closed)

- X replies leg (seat 321 target list): unrun, parent
  live-browser leg owed.
- Video metadata leg (seat 322): unrun, HTTP 429; index negative
  ≠ metadata null.
- Breakdown intake: unrun, INTAKE-NOT-LANDED on public index.
- MITM Run A/B/C: unrun — NOT STARTED, solver UNBUILT, NO-GO;
  batch-37 finalisation and batch-39 decision pack made them
  priceable/decidable only.
- Hash-lane H2 gaps (seat 367): unrun, proposed only. Hash-lane
  H1 already ran sunk inside batch 23's 35,239, hits 0, but
  per-cell counts unpublished — conditional, no estimates.
- Tail gate p=10: unrun (admissible, priced, Run B territory);
  p=11 conditional on declared decision; p≥12 closed-null at
  family scale (expected giant 2^35.7→2^60.5).
- Mirror duplication lane (seat 345) and asymmetry channel:
  unrun; mirror image unarchived.
- S1 nonce-reuse full check: unrun for lack of fixtures
  (FIXTURES_MISSING); same-k sub-case already closed by seat 268.
- **Pixel legs — status changed after seat 373:** seats 274/333
  pixel legs were PIL_MISSING / checked 0 in their batches and
  were correctly ledgered unrun there. Batch 38 seat 371 re-ran
  the pixel leg in CI with pinned Pillow: NULL, batch-28 PIL
  caveat closed. Quoting the old unrun status without the
  batch-38 closure, or quoting batch-28 GREEN as if it had
  covered the pixel leg at the time, are both errors.

## 5. Deferred — explicit (measured, not searched, not empty)

Batch-37 tiers, all candidates checked 0, truncated=0, controls
never searched, anchors real 169 vs controls 202/254/267/228.
Deferred ≠ closed ≠ unranked ≠ empty; admitted + deferred =
F_unique wherever a cut exists.

| Tier | F_unique (census lane) | Status | Deferred / admission detail |
|---|---:|---|---|
| R0 frozen Run A (L36, p=2..9) | 169 admitted, 0 searched; tier12=66, distinct=1586 | unrun | Decision B gate; a completed null would close exactly the 169 extracts at p=2..9, nothing wider |
| R1 L40 / L39 / L38 / L37 | 336 / 338 / 346 / 348 (2^18.0 / 2^21.3 / 2^24.5 / 2^27.7) | unrun | Priceable-not-run; Run A verdict + separate Run B approval required |
| R1b novel L36 families | 311 novel (union 471 − R0 overlap 160), 2^30.9 | unrun | Own expect-counts; overlap removals shrink R1b, never R0 |
| R2 L41–44 | 0 admitted supply, 0 survivors, 0 planned | closed-null | Empty-by-supply measured zero, not UNSET; supply closure, not a search null |
| R3 L35 | 479; controls 388/393/477/476, real not control-beating | deferred | Frozen band ≤32: 14 admitted / **465 deferred**; tiled ≤35: 218 admitted / **261 deferred**. Any subset null must state the deferred count in its first sentence |
| R4 L34 | 490; qualifiers 143, lower bound | deferred | Sole qualifier route is D4-flagged family; non-qualifying remainder stays deferred; lower-bound caveat travels with any quotation |
| R5 L29–33 | 499..558 by length | deferred | Single-fragment exception only (multiplicity ≥3, one motivated placement, own decision); no union, no subset |
| R6 L24–28 | recorded in census rows | deferred | Memory-bound infeasible at any F≥1 (seat 217); excluded ≠ searched-null |

Also deferred: Reddit leg (§2), skip-N test (§2), author-ask
Gate A and MITM Gate B decisions (§2), fragment dedupe
denominator publication (seat 219: duplicate excess real F 161,
denominator not in README, no rate derivable — conditional until
published).

## 6. What this ledger does not close

The two instruments that can move the tree remain owner-gated
and unrun: a parameter-bearing author disclosure (breakdown only
if it carries parameters, else LR=1; Gate A unapproved, no
contact made or authorised) and Run A's verdict (Gate B NO-GO,
solver UNBUILT). Batch-37 finalisation made Run B/C priceable;
batch 39 made the decisions pack-ready; neither ran, authorised,
or readied any run or ask. Every closed-null row is scope-bound
to its enumeration; nothing here revives a killed family, and
nothing here kills grey-map, a construction direction, or the
null beyond the exact scope stated in its row. Record defects
still owed correction: batch-29 headline (D1), S1 fixtures,
mirror PNG archive, promise/row-12 sources, census-gate fix,
exit-code ruling (batch-38 open items).

## Candidates checked / Hits

This seat: checked **0**, hits **0**. Programme through batch 39
(390 agents): **660,133 gross oracle-lane checks performed**
(337,826 known-split real incl. batch-16 approximation and
seat-074 caveat, 90,930 known-split control, 231,377 unsplit),
**no unique total exists**, hits **0**, NOT SOLVED, prize
unmoved as of batch-33 seat 329. Synthetic, simulation, census,
relation, structural, and surface counts stand in their own
lanes in §2/§5 and were not added to the gross or to each other.

## Next step

Coordinator: quote rows only with status + scope + lane; correct
the batch-29 headline from CI logs; keep X-replies, video
metadata, breakdown intake, S1 fixtures, mirror archive, and
Gates A/B as named unrun/deferred items in front of the owner.
Any future run is counted in its own batch with generated /
duplicates / checked / real / control / truncated per seat, and
its null closes exactly the searched unique fragments at exactly
the searched placements, deferred counts stated first. A unique
programme total may be claimed only after a counts-only hash-set
union across seats passes in CI.
