# Agent 437 — Negative ledger v5 (per-lane, S1 closed update)

**Candidates checked by this seat: 0. Hits: 0. NOT SOLVED.**
Counts/bookkeeping only: no enumeration, no oracle query, no local
run, no author contact, no candidate/fragment/scalar string
reproduced, no shared file edited, no commit. Sources: seat 392
(negative ledger v4 FINAL, through batch 39), batch-40 README,
batch-41 README, batch-42 README, batch-43 README. Every count
below is quoted from those records; nothing was re-measured here.
CI is the only judge.

## 0. Binding quotation rules (carried from v4, unchanged)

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
   not a bigger headline. This v5 update adds no cross-lane total
   and no within-lane total beyond totals already published in its
   sources.
4. **Controls never searched as signal.** Control counts are
   separation baselines only; "controls ≥ real" is no-separation,
   not a negative result about the key. Synthetic/control relation
   counts in §3 are baselines/proofs in their own lane, never
   added to real relation counts or to oracle gross.
5. **Priceable ≠ run ≠ authorised.** Batch-37 tiers remain
   measured and priceable-not-run; Gate A author ask remains
   GATE-A-UNAPPROVED and Gate B MITM remains GATE-B-NO-GO
   (batch-40 verdict SYNTHESIS-V4 / GATE-A-UNAPPROVED /
   GATE-B-NO-GO). Run A NOT STARTED, solver UNBUILT. No row here
   authorises a run or author contact.
6. Weights carry verbatim **K 6.4 / P 5.5 / N 88.1** (judgement;
   seat-259 unapplied conditional fold 5.6/3.4/91.0 carried by
   name, unresolved). Batches 40, 41, 42 and 43 each record no
   weight movement. No row below moves K/P/N.

## 1. Unique vs gross — v5 statement

- **Gross: 660,133 oracle-lane checks performed, hits 0**,
  seats 1–370, **unchanged through batch 43** (cumulative 430
  agents). Delta since v4 is zero in every intervening batch:
  batch 40 candidates checked 0, hits 0 (CI 48934716409 GREEN);
  batch 41 candidates checked 0, hits 0 (CI 48934857451 GREEN);
  batch 42 candidates 0, hits 0 (CI 48935028346 GREEN first
  push); batch 43 candidates checked 0, hits 0
  (CI 48935256475 GREEN). The S1 work in batch 42 is
  relation-lane, not oracle-lane (§3), so it does not move this
  gross by any amount.
- **Split (as published in v4):** known-split real 337,826
  (~51%), known-split control 90,930 (~14%), unsplit 231,377
  (~35%). Batches 17, 23, 26, 28, 29 and 20,205 of batch 19
  never split real from control; batch 28 provably contains
  controls inside its unsplit count, so the true real share of
  the unsplit 231,377 is unknown and below 100%. Batch 16's
  split is approximate (~20,429 / ~17,136), so both known-split
  totals inherit that approximation.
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
  never done for the oracle lane. Nothing in batches 40–43
  changes this.
- **Lane definition shifts (seat 374 D5, via v4):** Round 1
  excludes its 5,320 shuffled controls from the headline; later
  split batches include controls inside gross; unsplit batches
  mix both unknown. 660,133 is a workload sum under three
  definitions, not one quantity. Quoting it as unique
  candidates, or as real coverage, overstates the record.
- **Discrepancies carried, not smoothed (seat 374 D1–D7, via
  v4):** D1 batch-29 headline ~39,930 vs seat-breakdown 38,930
  — exact 1,000 gap, 808 point checks inside/outside unstated;
  the cumulative uses 38,930 and the batch-29 README correction
  is still owed. D2 seat 074 checked 486 > generated 460,
  controls inside a line counted in the Round-1 "real"
  headline. D3 batch-26 ≤328 offers vs 324 checked, ≤4 gap
  unexplained. D4 batch-16 approximate split (above). D5
  lane-definition shift (above). D6 truncation refrain
  lane-false (§4). D7 overlap unquantified — the permanent
  unique-total blocker. Batches 40–43 publish no correction to
  D1–D7.

## 2. Per-lane ledger (status + scope; lanes never summed)

Oracle rows are the only candidate checks. All rows hits 0,
relation_hits 0 wherever reported. Counts in non-oracle lanes
are stated in their own units and must not be added to 660,133
or to each other. Rows unchanged since v4 are carried with
their v4 status and scope; rows changed by batches 40–43 are
marked **[v5 update]**.

| Lane | Seats | Count (own lane only) | Status | Scope / reopening trigger |
|---|---|---:|---|---|
| Oracle checks, Rounds 1–2 + batches 23/24/26/28/29 | 1–430 | 660,133 gross oracle-lane checks (§1 split); batches 40–43 delta 0 each **[v5 update: through batch 43]** | conditional | Workload only; unique unknown, unsplit 231,377, D1–D7 apply. Never quote as coverage |
| Grey residual 9 cells | 221–230 | 35,239 oracle unsplit; generated 71,777, duplicates 36,538 | closed-null | Scope = those nine cells as enumerated; reopen only on author axis value or G2-passing separation |
| Digit generator round 2 | 231–240 | 19,022 oracle (real 11,482 / control 7,540); sims in sim lane below | conditional | Generator CLOSED provenance-only; truncated not stated, so oracle sub-lane may not be quoted truncated=0 |
| Puzzle-first construction | 251–260 | 324 oracle unsplit; ≤328 offers, ≤4 gap | conditional | Truncated not stated; gap must be explained before exact quotation |
| Encoding zoo round 2 | 271–278 | 83,432 oracle unsplit incl. seat-274 zero; structural 6,300 signals in structural lane | closed-null | ENC-NULL-AS-ENUMERATED, always with the pixel-leg history (§5); seat-272 controls inside the 83,432, share unstated |
| Algebraic lanes | 281–288 | 38,930 oracle unsplit (seat breakdown); 808 point checks in relation lane; synthetic 31,164 in synthetic lane | conditional | ALG-CONDITIONAL-ONLY, no interval derived; D1 headline correction owed |
| MITM solver design + synthetic proofs | 201–210, 311–320 | 0 real; synthetic 70,231 (batch 21) and 35,009 (batch 32), synthetic lane | conditional | Design/readiness only; verdict MITM-NOT-READY-SOLVER-UNBUILT; reopening = built solver + CI synthetic gates + owner approval |
| BSGS / kangaroo / GLV / rainbow / negation tiling | 283–285, 289 | 0 real interval search; synthetic 4,014 and 4,518, synthetic lane | conditional | Containment fails; cost reductions are not runs; adoption only via batch-32 seat-312 conditions |
| Key-first / puzzle-first simulation | 241–260 | 0 oracle (key-first); sims ~140k approximate units, sim lane | conditional | K-STRAINED / P-STRAINED as simulated; not key-space closure |
| Digit-generator simulation | 231–240 | ~99k streams, 457,376 stream-prefix, 20,000 seed prefixes, sim lane (listed, not summed) | conditional | Approximate, mixed units, incommensurable with oracle counts |
| Fragment census / measured tiers | 211–220, 361–370 | 0 oracle; F_unique fragment-distinct counts (§6), census lane | deferred | Priceable-not-run; see §6 for per-tier status. Fragment-distinct ≠ oracle-checked candidates |
| Relation / point checks (pre-S1) | 08, 18, 29 | 14,869 and 34,783 relations; 808 point checks; relation lane (listed, not summed) | conditional | Excluded from gross by design; 808 inside/outside batch-29 headline unstated (D1) |
| S1 nonce-reuse affine box **[v5 update]** | 411–420, 428 | 8,196 real_relations_tested, hits 0, relation lane; see §3 for fixture/control counts in their own lanes | closed-null | S1-CLOSED scope = affine nonce box a in {-2,-1,1,2}, b in [-1024,1024] on real signatures, as pre-registered. Outside-box is a separate row below, not covered by this closure |
| S1 outside-box / S2 / S3 and other solver-theory candidates **[v5 update]** | 328, 371, 428 | 0 (ranking only: S2 sibling > S5 tx-field > S4 leaked-key > S6 transcription > S3 HNP gated > S7 > S8, seat 428) | unrun | Outside-box/S2/S3 remain unlicensed (batch-42 verdict); ranking authorises nothing; separate authorisation per candidate |
| Relation-blindness permanent gate **[v5 update]** | 418 | 0; legacy 12 blind families re-run waived with reason | conditional | Permanent gate required, not waived — OPEN, coordinator shared edit owed; waiver of the legacy re-run is not gate closure |
| Structural signals | 275 | 6,300 signals, structural lane | closed-null | Correctly outside batch 28's 83,432; never added to oracle gross |
| Artefact provenance / tool fingerprint | 331–340 | 0 (provenance census) | closed-null | Provenance ceiling below flip bars; pixel sub-leg history in §5; T1-NOT-FIRED |
| Hint-contradiction formalisation | 341–350, 403 | 0 (formalisation); batch-41 taxonomy dry-run 29 rows / 36 statements, theme LR=1 PASS **[v5 update]** | closed-null | HINT-NULL-AS-ENUMERATED, theme LR=1; HINTS unchanged at 29 rows; no lane authorised |
| Construction-direction discriminators | 351–360, 394, 407 | 0 (analysis) | conditional | DIR-N-SUBDIVIDED; repartition inside N, not new evidence; batch-41 construction watch no-trigger, closeness LR=1 |
| Public surface, indexed + Bitcointalk legs | 261–270, 323–325, 422–423, 425–427 | 0 (surface census); author posts 0 new indexed, aggregator views +18 only **[v5 update]** | closed-null | Indexed surface null only; overall verdict SURFACE-INCONCLUSIVE (batch 43), SURFACE-NULL forbidden; trigger-only re-census |
| Public surface, X replies leg | 321, 422–423 | 0; REPLIES-NOT-RUN unchanged **[v5 update]** | unrun | Parent live-browser capture/classification owed; surface must not close as checked without it |
| Public surface, video metadata leg | 322, 424 | 0; video delta 0, metadata HTTP 429, 5th seat blocked **[v5 update]** | unrun | Index negative is not metadata null; close claims LR=1 |
| Public surface, Reddit leg | 325, 426 | 0 (census); Reddit/Bitcointalk A/B/E 0/0/0 **[v5 update]** | deferred | Index blind to reddit.com, positive controls fail; Reddit index-blind caveat load-bearing; needs a route with passing controls |
| Surface gap ledger **[v5 update]** | 429 | unindexed 6 / gated 5 / unreachable 4 rows, none dropped (listed, not summed) | conditional | Gap rows remain named; no row may be silently closed by the indexed null |
| Prize state | 268, 329, 401–402, 421 | 0; UNMOVED 2026-12-12 05:10 UTC, two explorers: 2,020,760 sats, 2 UTXOs, 4 txs, mempool 0 **[v5 update]** | closed-null | Funds move / mempool spend ends current ranking; sealed-hit protocol applies |
| Breakdown-post intake | 301–310, 327, 383, 401–402 | 0; INTAKE-NOT-LANDED on public index, re-checked batch 41 **[v5 update]** | unrun | Scores verbatim against seat-293 rubric if/when it lands; theme content LR=1; promised window not yet open at batch-41 check |
| Author-ask / decision pack | 291–300, 381–390, 398 | 0; DECISION-PACK-READY, Gate A UNAPPROVED, Gate B NO-GO | deferred | Owner ruling per gate separately; no contact made or authorised; one line moves one gate |
| Mirror duplication / asymmetry channel | 345, 408 | 0; specified ≤360 offers, not run; mirror parameter NOT-FIRED, PNG unarchived **[v5 update]** | unrun | Trigger-gated authorisation + archived mirror image owed; batch-48 mirror leg no basis (seat 408) |
| Skip-N trigger-gated test | 348, 406 | 0; frozen 56 real + 224 control extracts as published, oracle cap 0; skip-N gate CLOSED, no author-sourced N **[v5 update]** | deferred | Author-sourced N or declared trigger; no N sweep meanwhile; batch-48 skip leg unlicensed (seat 406) |

## 3. S1 closed update (the v4 → v5 change)

- **v4 status:** solver-theory census candidates (nonce reuse
  S1 et al.), seats 328/371 — `unrun`; S1 fixtures missing
  (FIXTURES_MISSING), fixture spec owed (fetch outside CI);
  same-k sub-case already closed by seat 268. §5 of v4 listed
  "S1 nonce-reuse full check: unrun for lack of fixtures".
- **Batch 42 (seats 411–420) ran 10/10, candidates 0, hits 0,
  CI 48935028346 GREEN first push.** Verdict **S1-CLOSED**.
  Published counts, each in its own lane, none summed with any
  other lane or with oracle gross:
  - Fixtures (surface/data lane): raw tx hex 2/2 fetched from
    two independent explorers 2026-12-12 05:12 UTC,
    cross-explorer agreement 2/2, fixture file written
    (seat 412); fixture spec freeze v1 with forbidden
    key/scalar fields and sealed-hit rules (seat 411).
  - Integrity (checker lane): 52 checks wired before the nonce
    check (seat 413).
  - Relation lane (real): **real_relations_tested 8,196,
    hits 0, no RELATION_HIT**, CI log pinned lines asserted by
    wrapper: FIXTURES_OK=1, CONTROLS_416_PASS=1. Scope is
    exactly the affine nonce box a in {-2,-1,1,2},
    b in [-1024,1024] on real signatures. Seat 414 re-asserted
    the same-k/neg-k closed form (degenerate gap in the
    seat-371 box walk closed); seat 415 froze the residual
    list at 8,194 box-minus-414 with no expansion; seat 419's
    pre-CI ledger read closed 2, still-open 8,194. Those
    component counts are quoted as published; the only
    real-relation total quoted is the CI-pinned 8,196.
  - Synthetic/control lane: seat 416 controls checker —
    24 negative pairs null, 5 positive pairs fire, 237,684
    relations synthetic; seat 414 controls 8; seat 415 controls
    49,164 design. Synthetic/control counts are proofs and
    baselines only (rule 4), never added to the 8,196 or to
    660,133.
  - Wiring (seat 417): the checker exits 0 missing/null/hit
    alike, so closure rests on the coordinator wrapper
    asserting the pinned CI lines, with a hit going red — not
    on the checker's exit code alone.
- **Scope bound:** S1 is `closed-null` only inside the box
  above, as pre-registered (seat 428 confirms "S1 closed as
  pre-registered"). **Outside-box, S2 and S3 remain
  unlicensed** and stay `unrun`; seat 428's ranking
  (S2 > S5 > S4 > S6 > S3 gated > S7 > S8) is a ranking, not
  an authorisation. No weight movement either way
  (K 6.4 / P 5.5 / N 88.1).
- **Open carry from batch 42:** relation-blindness permanent
  gate required, not waived — OPEN, coordinator shared edit
  owed (seat 418); the legacy 12 blind families' re-run was
  waived with reason, which does not close the gate. S1
  fixtures are therefore no longer an owed item; the
  relation-blindness gate edit replaces them on the owed list
  (§7).

## 4. Truncated — explicit (carried from v4)

- **Seat 211 fragment-census expansion was capped** (census
  lane; no candidate eaten). Its counts are lower bounds, not
  closure; superseded in part by batch-37 measured tiers (§6),
  which are truncated=0 in seats 361–368. Any "truncated 0
  throughout" claim must be lane-qualified and name this cap.
- **Truncated not stated** (not 0) for the oracle lanes of
  batches 24 and 26. Those rows are conditional above and may
  not be quoted truncated=0.
- **Duplicate-heavy is not truncated and not closure:** batch
  23 removed 36,538 duplicates before checking; checked counts
  are post-dedupe inside each script only.
- Batch 37 census seats 361–368: truncated=0 everywhere, CI
  48933814407 GREEN. Batches 38–43 CI GREEN (48934367398,
  48934563641, 48934716409, 48934857451, 48935028346,
  48935256475), all candidates 0 — these greens cover their
  own legs only, not the unrun legs in §5.

## 5. Unrun — explicit (never null, never closed)

- X replies leg (seat 321 target list; seats 422–423
  REPLIES-NOT-RUN unchanged): unrun, parent live-browser leg
  owed. Batch 41 likewise flags the parent live-browser X
  top-level+replies leg as unindexed/not covered.
- Video metadata leg (seat 322; seat 424 HTTP 429, 5th seat
  blocked): unrun; index negative ≠ metadata null.
- Breakdown intake: unrun, INTAKE-NOT-LANDED on public index
  (batch-41 re-check; batch-43 author posts 0 new indexed).
- MITM Run A/B/C: unrun — NOT STARTED, solver UNBUILT, NO-GO;
  batch-37 finalisation, batch-39 decision pack and batch-40
  synthesis made them priceable/decidable only. Batch 40:
  Run A NOT STARTED/NO-GO, Run B priceable only, Run C
  do-not-approve.
- Hash-lane H2 gaps (seat 367): unrun, proposed only. Hash-lane
  H1 already ran sunk inside batch 23's 35,239, hits 0, but
  per-cell counts unpublished — conditional, no estimates.
- Tail gate p=10: unrun (admissible, priced, Run B territory);
  p=11 conditional on declared decision; p≥12 closed-null at
  family scale (expected giant 2^35.7→2^60.5).
- Mirror duplication lane (seat 345) and asymmetry channel:
  unrun; mirror image unarchived; mirror parameter NOT-FIRED
  (seat 408).
- ~~S1 nonce-reuse full check: unrun for lack of fixtures~~ —
  **superseded by §3: S1 in-box is closed-null (batch 42);
  S1 outside-box / S2 / S3 remain unrun and unlicensed.**
- **Pixel legs — status changed after seat 373 (carried):**
  seats 274/333 pixel legs were PIL_MISSING / checked 0 in
  their batches and were correctly ledgered unrun there.
  Batch 38 seat 371 re-ran the pixel leg in CI with pinned
  Pillow: NULL, batch-28 PIL caveat closed. Quoting the old
  unrun status without the batch-38 closure, or quoting
  batch-28 GREEN as if it had covered the pixel leg at the
  time, are both errors.

## 6. Deferred — explicit (measured, not searched, not empty)

Batch-37 tiers, all candidates checked 0, truncated=0,
controls never searched, anchors real 169 vs controls
202/254/267/228. Deferred ≠ closed ≠ unranked ≠ empty;
admitted + deferred = F_unique wherever a cut exists.
Batches 40–43 publish no tier change.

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
denominator publication (seat 219: duplicate excess real
F 161, denominator not in README, no rate derivable —
conditional until published).

## 7. What this ledger does not close

The two instruments that can move the tree remain owner-gated
and unrun: a parameter-bearing author disclosure (breakdown
only if it carries parameters, else LR=1; Gate A unapproved,
no contact made or authorised) and Run A's verdict (Gate B
NO-GO, solver UNBUILT). Batch-40 synthesis v4, batch-41
intake re-check, batch-42 S1 closure and batch-43 surface
repeat ran, authorised, or readied no run and no ask beyond
their stated scopes. S1's closure is box-bound and moves no
weight; the indexed-surface null leaves the overall surface
SURFACE-INCONCLUSIVE with its unrun legs named. Every
closed-null row is scope-bound to its enumeration; nothing
here revives a killed family, and nothing here kills grey-map,
a construction direction, or the null beyond the exact scope
stated in its row. Record defects still owed correction:
batch-29 headline (D1), mirror PNG archive, promise/row-12
sources, census-gate fix, exit-code ruling (batch-38 open
items), relation-blindness permanent-gate shared edit
(seat 418). S1 fixtures are struck from the owed list —
fetched and CI-asserted in batch 42.

## Candidates checked / Hits

This seat: checked **0**, hits **0**. Programme through
batch 43 (430 agents): **660,133 gross oracle-lane checks
performed** (337,826 known-split real incl. batch-16
approximation and seat-074 caveat, 90,930 known-split
control, 231,377 unsplit), **no unique total exists**, hits
**0**, NOT SOLVED, prize unmoved as of 2026-12-12 05:10 UTC
(seats 401–402, 421). Synthetic, simulation, census,
relation (including S1's 8,196 real relations tested),
structural, and surface counts stand in their own lanes in
§2/§3/§6 and were not added to the gross or to each other.

## Next step

Coordinator: quote rows only with status + scope + lane;
correct the batch-29 headline from CI logs; keep X-replies,
video metadata, breakdown intake, S1 outside-box/S2/S3
(unlicensed), mirror archive, the relation-blindness
permanent-gate edit, and Gates A/B as named unrun/deferred/
conditional items in front of the owner. Any future run is
counted in its own batch with generated / duplicates /
checked / real / control / truncated per seat, and its null
closes exactly the searched unique fragments at exactly the
searched placements, deferred counts stated first. A unique
programme total may be claimed only after a counts-only
hash-set union across seats passes in CI.
