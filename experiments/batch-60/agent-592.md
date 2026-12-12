# Agent 592 — Negative ledger v6 FINAL (unique vs gross, per-lane, never summed)

**Candidates checked by this seat: 0. Hits: 0. NOT SOLVED.**
Counts/bookkeeping only: no enumeration, no oracle query, no local
run/build/test/grind, no author contact, no candidate/fragment/
scalar/key string reproduced, no shared file edited, no commit.
Sources read this seat: batch-50 README + seat 492 (negative
ledger v5 final, through batch 45), batch-51/52/54 READMEs,
batch-53 README (seats 521-530), batch-59 README (seats 581-590,
cumulative 510, HEAD ae6186f, CI 48937156791 GREEN). Every count
below is quoted from those records; nothing was re-measured here.
CI is the only judge. This seat is the v6 final: it folds batches
50-54 and 59 (55-58 GATE-CLOSED-SKIP) into seat 492 and
supersedes it for quotation. It authorises no run and no author
contact.

## 0. Binding quotation rules (carried from v5 final, unchanged)

1. **Status vocabulary is exactly four values:** `closed-null`,
   `deferred`, `unrun`, `conditional` (definitions as seat 492
   §0.1). Batch verdict words (INTAKE-NOT-LANDED,
   CONTROLS-OPEN-CARRIED, PRICEABLE-WITH-UNSET-CELLS,
   SURFACE-INCONCLUSIVE, DECISION-PACK-READY, GATE-CLOSED-SKIP)
   are batch labels, not row statuses; each row maps to one of
   the four.
2. **Truncated, duplicate-heavy, or unrun work is never closure.**
   Lower-bound counts support no closure claim. UNSET cells are
   named, never zero-filled (§6).
3. **Gross is workload, not unique coverage.** No
   unique-candidate total exists programme-wide (§1). **Lanes
   are never summed across:** oracle, synthetic, simulation,
   census/fragment-distinct, relation/point-check, hash-lane,
   structural-signal, and surface/design counts are different
   quantities; adding any two is an error, not a bigger
   headline. This final adds no cross-lane total and no
   within-lane total beyond totals already published in its
   sources.
4. **Controls never searched as signal.** Control counts are
   separation baselines only, never added to real counts or to
   oracle gross.
5. **Priceable ≠ run ≠ authorised.** All gates remain closed by
   absence of owner lines, not by evidence (batch 59): Gate A
   author ask UNAPPROVED, Gate B1 solver build ABSENT/NO-GO
   (solver UNBUILT), Gate B2 session ABSENT, H2 / tail p=10 /
   p=11 / Run C owner lines all ABSENT. No row here authorises
   a run or author contact.
6. Weights carry verbatim **K 6.4 / P 5.5 / N 88.1** (judgement;
   seat-259 unapplied conditional fold 5.6/3.4/91.0 carried by
   name, unresolved; LR=1 batches 51/54/59). No batch 50-59
   records weight movement. No row below moves K/P/N.

## 1. Unique vs gross — v6 final statement

- **Gross: 660,133 oracle-lane checks performed, hits 0**,
  seats 1-370, **workload only, unchanged through batch 59**
  (cumulative 510 agents). Decomposition as published and
  CI-reconciled (seats 374/438, via 492): 275,629 + 207,557 +
  176,947 = 660,133, **+ 0 oracle candidates in every batch
  30-59**. The zero delta is batch-by-batch on record:
  batches 30-43 zero (seat 438 reconciliation), 44-45 zero
  (CI 48935520090 / 48935921385 GREEN), 46-49 GATE-CLOSED-SKIP
  (seats 451-490 uncounted, not runs), 50 zero
  (CI 48936155522 GREEN), 51 zero (48936338223), 52 zero
  (48936555994), 53 zero (48936831325), 54 zero (48937017476),
  55-58 GATE-CLOSED-SKIP (seats 541-580 uncounted, not runs),
  59 zero (48937156791). **Batches 30-59 therefore contribute
  exactly zero oracle candidates**; the gross has not moved
  since batch 29 and no batch since has checked a candidate.
- **Split (as published, unchanged):** known-split real
  337,826 (~51%), known-split control 90,930 (~14%), unsplit
  231,377 (~35%). Batches 17, 23, 26, 28, 29 and 20,205 of
  batch 19 never split real from control; batch 28 provably
  contains controls inside its unsplit count, so the true real
  share of the unsplit 231,377 is unknown and below 100%.
  Batch 16's split is approximate (~20,429 / ~17,136), so both
  known-split totals inherit that approximation.
- **Unique: does not exist as a number.** Cross-seat/cross-batch
  overlap is declared in places and quantified almost nowhere
  (only seat 093's 258 cross-seat exclusions and the
  fragment-census unions are mechanical). Named within-script
  duplicates removed before checking total 44,944, including
  batch 23's 71,777 generated → 35,239 checked (36,538
  duplicates, 50.9%). Bounds only: unique ≤ 660,133; the only
  large conditional floor in the record is seat 079's 229,225.
  Between floor and ceiling the unique total is **unknown**,
  and no arithmetic on README counts can recover it (D7, §1
  below). A unique claim requires a counts-only hash-set union
  across seats run in CI — never done for the oracle lane;
  batch 52 (seat 519) restates D7 needs exactly that authorised
  CI hash union. Nothing in batches 50-59 changes this.
- **Lane definition shifts (seat 374 D5, via v5):** Round 1
  excludes its 5,320 shuffled controls from the headline; later
  split batches include controls inside gross; unsplit batches
  mix both unknown. 660,133 is a workload sum under three
  definitions, not one quantity. Quoting it as unique
  candidates, or as real coverage, overstates the record.
- **Discrepancies carried, not smoothed:** **D1 corrected**
  (batch 44 seat 436), **D9 fixed** (batch 44). **D2-D8 and
  D10 carried named and unresolved** (batch 52 seat 519: none
  corrected; D10 coordinator-closable, D7 needs authorised CI
  hash union; seat-259 fold + token-fork convention rulings
  owed): D2 seat 074 checked 486 > generated 460, controls
  inside a line counted in the Round-1 "real" headline; D3
  batch-26 ≤328 offers vs 324 checked, ≤4 gap unexplained; D4
  batch-16 approximate split (above); D5 lane-definition shift
  (above); D6 truncation refrain lane-false (§4, now with the
  seat-366 correction); D7 overlap unquantified — the permanent
  unique-total blocker; D8 and D10 as named in seat 438's
  reconciliation, carried without restatement here. Batches
  50-59 publish no correction to D2-D8/D10.

## 2. Per-lane ledger (status + scope; lanes never summed)

Oracle rows are the only candidate checks. All rows hits 0,
relation_hits 0 wherever reported. Counts in non-oracle lanes
are stated in their own units and must not be added to 660,133
or to each other. Rows unchanged since seat 492 are carried
with their v5-final status and scope; rows changed by batches
50-59 are marked **[v6 update]**.

| Lane | Seats | Count (own lane only) | Status | Scope / reopening trigger |
|---|---|---:|---|---|
| Oracle checks, Rounds 1-2 + batches 23/24/26/28/29 | 1-590 | 660,133 gross oracle-lane checks (§1 split); batches 30-59 delta 0 each **[v6 update: through batch 59, cumulative 510]** | conditional | Workload only; unique unknown, unsplit 231,377, D2-D8/D10 apply (D1 corrected, D9 fixed). Never quote as coverage |
| Grey residual 9 cells | 221-230 | 35,239 oracle unsplit; generated 71,777, duplicates 36,538 | closed-null | Scope = those nine cells as enumerated; reopen only on author axis value or G2-passing separation; batch 51 grey trigger NOT FIRED, revival bar = sourced axis parameter + control-beating corroboration **[v6 update]** |
| Digit generator round 2 | 231-240 | 19,022 oracle (real 11,482 / control 7,540); sims in sim lane below | conditional | Generator CLOSED provenance-only (batch 50 seat 494: Δ=0 each batch 41-45); truncated not stated, so oracle sub-lane may not be quoted truncated=0; batch 51 generator trigger NOT FIRED **[v6 update]** |
| Puzzle-first construction | 251-260 | 324 oracle unsplit; ≤328 offers, ≤4 gap (D3) | conditional | Truncated not stated; gap must be explained before exact quotation |
| Encoding zoo round 2 | 271-278 | 83,432 oracle unsplit incl. seat-274 zero; structural 6,300 signals in structural lane | closed-null | ENC-NULL-AS-ENUMERATED, always with the pixel-leg history (§5); seat-272 controls inside the 83,432, share unstated |
| Algebraic lanes | 281-288 | 38,930 oracle unsplit (headline corrected seat 436); 808 point checks in relation lane; synthetic 31,164 in synthetic lane | conditional | ALG-CONDITIONAL-ONLY, no interval derived; D1 correction landed |
| MITM solver design + synthetic proofs | 201-210, 311-320 | 0 real; synthetic 70,231 (batch 21) and 35,009 (batch 32), synthetic lane | conditional | Design/readiness only; solver UNBUILT, G8/G9/G11 OPEN (batch 59); reopening = built solver + CI synthetic gates + owner approval (Gate B1 ABSENT/NO-GO, B2 ABSENT) **[v6 update]** |
| BSGS / kangaroo / GLV / rainbow / negation tiling | 283-285, 289 | 0 real interval search; synthetic 4,014 and 4,518, synthetic lane | conditional | Containment fails; cost reductions are not runs; batch 51: rainbow vocabulary-only, BSGS no interval **[v6 update]** |
| Key-first / puzzle-first simulation | 241-260 | 0 oracle (key-first); sims ~140k approximate units, sim lane | conditional | K-STRAINED / P-STRAINED as simulated; not key-space closure |
| Digit-generator simulation | 231-240 | ~99k streams, 457,376 stream-prefix, 20,000 seed prefixes, sim lane (listed, not summed) | conditional | Approximate, mixed units, incommensurable with oracle counts |
| Fragment census / measured tiers | 211-220, 361-370, 441-450, 521-530 | 0 oracle; F_unique fragment-distinct counts (§6), census lane; batch-53 verdict PRICEABLE-WITH-UNSET-CELLS, most 448 UNSET cells recovered by transcription from batch-37 CI log 48933814407 **[v6 update]** | deferred | Priceable-not-run, remaining UNSET cells named (§6); fragment-distinct ≠ oracle-checked candidates; batch 59: UNSET/deferred CARRY-UNCHANGED from batch 53, nothing upgraded **[v6 update]** |
| Relation / point checks (pre-S1) | 08, 18, 29 | 14,869 and 34,783 relations; 808 point checks; relation lane (listed, not summed) | conditional | Excluded from gross by design; 808 confirmed separate lane (seat 436, D1 corrected) |
| S1 nonce-reuse affine box | 411-420, 428 | 8,196 real_relations_tested, hits 0, relation lane | closed-null | S1-CLOSED scope = affine nonce box as pre-registered (batch 42). Outside-box is a separate row below |
| S1 outside-box / S2 / S3 + new solver-theory candidates | 328, 371, 428, 536 | 0 (ranking only, seat 428; batch 54 seat 536: no S-row executed batches 44-53, three new pre-registration candidates none run/authorised — T1 non-HASH160 identity reuse, T2 replaced/mempool-archived spend versions, T3 signed-message harvest) **[v6 update]** | unrun | Outside-box/S2/S3/T1/T2/T3 remain unlicensed; ranking authorises nothing; separate authorisation per candidate |
| Census + relation permanent gates | 434, 439, 514 | 0; gates landed in CI batch 44; batch 52 seat 514 floors re-asserted assets 6/6, sources 55/55, experiments 517/474; verdict GATES-LANDED / CONTROLS-OPEN **[v6 update]** | conditional | Gates landed ≠ gates proven: item OPEN until negative controls observed; green CI is not proof (seats 434, 514) |
| Gate negative controls A/B/C | 434, 511-513, 587 | 0 run; batch 52 seats 511-513 protocols written (A scratch-branch, B B1/B2 separate scratch runs + fake-marker public-repo risk flagged for coordinator ruling, C one-token relation-branch break), none executed; batch 59 seat 587: CONTROLS-OPEN-CARRIED unchanged, A/B/C unrun (5 scratch runs, B-route ruling owed) **[v6 update]** | unrun | Negative controls not run; gate items stay OPEN; a green CI without them does not close the gate item |
| Exit-code table | 209, 210, 317, 320, 435 | 0; ruling-210 table + 209's 5 applied, check_317 wired permanently, proof green in CI | closed-null | Item CLOSED (decision/proof closure, not a search null); G11 separate and not closed by this row |
| Artefact inventory | 378, 439 | 0 violations; inventory_gate PASS in CI | closed-null | Item CLOSED; its negative-control proof is the 434/511-513 row above |
| Counts reconciliation 1-430 | 438, 519 | gross 660,133 decomposed §1; split 337,826 / 90,930 / 231,377; batch 52 seat 519: D2-D8/D10 carried, none corrected **[v6 update]** | closed-null | Closed as reconciliation only; discrepancies D2-D8/D10 carried named, unique total none (D7) |
| Structural signals | 275 | 6,300 signals, structural lane | closed-null | Correctly outside batch 28's 83,432; never added to oracle gross |
| Artefact provenance / tool fingerprint | 331-340 | 0 (provenance census) | closed-null | Provenance ceiling below flip bars; pixel sub-leg history in §5; T1-NOT-FIRED |
| Mirror PNG archive | 431, 493, 515, 587 | 0; still missing, sources 28/29 .md, 26/29 .png, fully landed 26/29; batch 52 seat 515 STILL-MISSING/OPEN, batch 59 seat 587 open **[v6 update]** | unrun | Item OPEN; parent live-browser download of the original image owed; mirror lane below stays unrun meanwhile |
| Promise copy / HINTS provenance | 432, 433, 493, 516-518, 587 | rows .md 28/29, .png 26/29, fully landed 26/29, partial 2/29, neither 1/29 (seat 518); row-12 gloss 0 .md / 0 .png, provisional GLOSS-ONLY marking applied to HINTS.md batch 52 (seat 517); promise screenshot absent (seat 516) **[v6 update]** | conditional | Items PARTIAL/OPEN; not citable as sourced; 6 open legs + duplicate Shanks re-send carried (seat 518); duplicate Shanks 1876302952450883586 named batch 54 (seat 537) |
| Hint-contradiction formalisation | 341-350, 403, 501 | 0 (formalisation); 29 rows, theme LR=1; batch 51 seat 501 dedupe 0/0/0 vs HINTS 29 rows, no HINTS.md update **[v6 update]** | closed-null | HINT-NULL-AS-ENUMERATED, theme LR=1; no lane authorised |
| Construction-direction discriminators | 351-360, 394, 407, 494 | 0 (analysis); batch 50 seat 494 GENERATOR-CLOSED provenance-only + DIR-N-SUBDIVIDED, Δ=0 batches 41-45 **[v6 update]** | conditional | DIR-N-SUBDIVIDED; repartition inside N, not new evidence; closeness LR=1 |
| Public surface, indexed + Bitcointalk legs | 261-270, 323-325, 422-427, 531-535 | 0 (surface census); batch 54 delta since batch 43 = 0 on every reachable public surface; Dec 11/12 posts still unindexed (lag ≥~1.5d); Bitcointalk A/B/E 0/0/0 **[v6 update]** | closed-null | Indexed surface null only; overall verdict SURFACE-INCONCLUSIVE, SURFACE-NULL forbidden; trigger-only re-census |
| Public surface, X replies leg | 321, 422-423, 531 | 0; REPLIES-NOT-RUN unchanged batch 54; parent live-browser leg restated (seat-321 28 URLs, read-only) **[v6 update]** | unrun | Parent live-browser capture/classification owed; surface must not close as checked without it |
| Public surface, video metadata leg | 322, 424, 532 | 0; video delta 0, metadata HTTP 429 again batch 54, 6th seat blocked **[v6 update]** | unrun | Index negative is not metadata null; close claims LR=1 |
| Public surface, Reddit leg | 325, 426, 534 | 0 (census); Reddit/Bitcointalk A/B/E 0/0/0; index blind to Reddit, controls rerun LR~1; parent Reddit-native leg unrun **[v6 update]** | deferred | Reddit index-blind caveat load-bearing; needs a route with passing controls |
| Surface gap ledger | 429, 537 | batch 54 seat 537: 7 named legs with owner/close trigger (X replies, mirror PNG, promise screenshot, row12, video 429, Reddit-native, duplicate Shanks) + gated rows carried, none dropped **[v6 update]** | conditional | Gap rows remain named; no row may be silently closed by the indexed null |
| Prize state | 268, 329, 401-402, 421, 440, 449-450, 502 | 0; UNMOVED 2026-12-12T05:27Z batch 51 seat 502: 2,020,760 sats, 2 UTXOs, 4 confirmed txs, mempool 0, both explorers identical; batch 59 watch ledger: prize unmoved (batch-51 record) **[v6 update]** | closed-null | Funds move / mempool spend ends current ranking; sealed-hit protocol applies |
| Breakdown-post intake | 301-310, 327, 383, 401-402, 449, 493, 501, 586 | 0; INTAKE-NOT-LANDED on public index, re-checked batches 41, 45, 51 (8 searches + 2 aggregator fetches, no breakdown/new post); batch 59 seat 586 trigger-only recheck, no calendar rounds **[v6 update]** | unrun | Scores verbatim against seat-293 rubric if/when it lands; theme content LR=1; no reopening trigger fired |
| Author-ask / decision pack | 291-300, 381-390, 398, 449, 498, 581-590 | 0; batch 59 DECISION-PACK-READY / ALL GATES CLOSED by absence of owner lines, not evidence; copy-paste one-line approve/decline/defer per gate drafted (seat 589), draft only **[v6 update]** | deferred | Owner ruling per gate separately; no contact made or authorised; one line moves one gate |
| Mirror duplication / asymmetry channel | 345, 408, 431, 449, 508 | 0; specified ≤360 offers, not run; mirror parameter NOT-FIRED, PNG unarchived; batch 51 seat 508 mirror-parameter trigger NOT FIRED **[v6 update]** | unrun | Trigger-gated authorisation + archived mirror image owed; no basis to run meanwhile |
| Skip-N trigger-gated test | 348, 406, 449, 507 | 0; frozen 56 real + 224 control extracts as published, oracle cap 0; batch 51 seat 507 skip-N trigger NOT FIRED, sourced-N definition frozen **[v6 update]** | deferred | Author-sourced N or declared trigger; no N sweep meanwhile |
| Token / grey / generator triggers | 505, 506, 508 | 0; batch 51: grey trigger NOT FIRED (505), token trigger NOT FIRED, parameter-vs-theme defined, token-fork booking convention still owed (506), mirror/generator triggers NOT FIRED (508) **[v6 update]** | conditional | Trigger definitions frozen; theme LR=1; no pre-emptive batch sized (seat 509) |
| Skipped gate batches 46-49 + 55-58 | 449, 500, 540, 585 | 0 seats counted; 80 seats uncounted total (451-490, 541-580), all late-run eligible-conditional, none eligible now; every flip path sits in a skipped batch (seat 585) **[v6 update]** | conditional | GATE-CLOSED-SKIP is a skip, not a run and not a null; a gate opening or breakdown landing re-licenses its batch by name only (46 B1, 47 B2, 48 trigger, 49 Gate A; 55-57 H2/p/Run C, 58 trigger) |

## 3. What batches 50-59 changed (the v5-final → v6 delta)

- **Batch 50 (seats 491-500) ran 10/10, candidates 0, hits 0,
  CI 48936155522 GREEN, verdict SYNTHESIS-V5 /
  GATE-A-UNAPPROVED / GATE-B-NO-GO** (cumulative 460; batches
  46-49 GATE-CLOSED-SKIP). Seat 492 is the v5 final this seat
  supersedes. Ranking v5 (491), hints 29 rows (493), generator
  Δ=0 (494), grey GREY-DEMOTED-WEAK/NEAR-DEAD (495), MITM NOT
  READY solver UNBUILT G9/G11 open (496), gaps U0-U5 none
  collapsed (497), decision pack v5 (498), reproducibility
  REPRODUCIBLE-WITH-NAMED-GAPS (499), Round 6 roster seats
  501-600 (500). No count moved.
- **Batch 51 (501-510) ran 10/10, candidates 0, hits 0,
  CI 48936338223 GREEN, INTAKE-NOT-LANDED** (cumulative 470).
  Breakdown/author material absent on public index (lag
  ≥~1.5d), prize UNMOVED 2026-12-12T05:27Z, grey/token/
  rainbow/skip-N/mirror/generator triggers all NOT FIRED,
  routing fail-closed. Parent leg: live-browser author
  top-level + replies. No count moved.
- **Batch 52 (511-520) ran 10/10, candidates 0, hits 0,
  CI 48936555994 GREEN, CONTROLS-OPEN-CARRIED** (cumulative
  480). Gate negative controls A/B/C protocols written, none
  executed, items STILL-OPEN; gates GATES-LANDED /
  CONTROLS-OPEN; mirror PNG STILL-MISSING, promise
  PARTIAL/OPEN, row12 provisional GLOSS-ONLY marking applied;
  D2-D8/D10 carried, none corrected. No count moved.
- **Batch 53 (521-530) ran 10/10, candidates 0, hits 0,
  CI 48936831325 GREEN, PRICEABLE-WITH-UNSET-CELLS**
  (cumulative 490). The one material ledger change since v5:
  most seat-448 UNSET cells **recovered by transcription**
  from the batch-37 CI log 48933814407 (§6) — gross F_clean,
  removal splits, controls, gate-passers at union level —
  with remaining UNSET cells enumerated and none zero-filled,
  plus the seat-366 truncated correction (§4). Recovery is
  transcription of an existing CI record, not a new search:
  candidates checked stays 0, gross unchanged. R6 UNSET
  declared not recoverable; R3 composition definition settled,
  evidence still owed. No run authorised.
- **Batch 54 (531-540) ran 10/10, candidates 0, hits 0,
  CI 48937017476 GREEN, SURFACE-INCONCLUSIVE** (cumulative
  500). Surface delta since batch 43 = 0 on every reachable
  leg; X replies REPLIES-NOT-RUN, video metadata HTTP 429
  (6th seat), Reddit index-blind; solver-theory T1/T2/T3
  pre-registration candidates named, none run; routing NO
  TRIGGER FIRED. No count moved.
- **Batches 55-58 GATE-CLOSED-SKIP** (seats 541-580 uncounted,
  late-run eligible): no owner H2/p/Run-C lines, no A+R1
  verdict, no named trigger. With 46-49, skipped seats total
  80 uncounted (seat 585). A skipped batch is not a null
  result and closes no row.
- **Batch 59 (581-590) ran 10/10, candidates 0, hits 0,
  CI 48937156791 GREEN, DECISION-PACK-READY / ALL GATES
  CLOSED** by absence of owner lines (cumulative 510). Gate
  table audited one line per gate; watch ledger trigger-only;
  provenance/controls CONTROLS-OPEN-CARRIED unchanged;
  UNSET/deferred CARRY-UNCHANGED from batch 53, nothing
  upgraded (seat 588). Authorises nothing. No count moved.

## 4. Truncated — explicit (carried, batch-53 update)

- **Seat 211 fragment-census expansion was capped** (census
  lane; no candidate eaten). Its counts are lower bounds, not
  closure; superseded in part by batch-37 measured tiers (§6).
  Any "truncated 0 throughout" claim must be lane-qualified
  and name this cap. Batch 53 seat 521: seat-211 uncapped
  remains UNRECOVERABLE.
- **Seat 366 correction [v6 update]** (batch 53 seat 524,
  restated batch 59 seat 588): "truncated=0 everywhere" is
  lane-false for seat 366 — capped, **truncated=8790, union
  426 is a lower bound**. The batch-37 census truncated=0
  claim (seats 361-368, CI 48933814407) is quotable only
  excluding seat 366. Lower-bound counts support no closure.
- **Truncated not stated** (not 0) for the oracle lanes of
  batches 24 and 26. Those rows are conditional above and may
  not be quoted truncated=0.
- **R5 truncated blanket-0, not per-cell**; **R6 truncated
  UNSET and not recoverable** (batch 53 seat 526: R6 never
  censused, script lengths start L29). Neither may be quoted
  as per-cell truncated=0.
- **H1 truncated 0** recovered per-cell (seat 444, batch 45).
- **Duplicate-heavy is not truncated and not closure:** batch
  23 removed 36,538 duplicates before checking; checked counts
  are post-dedupe inside each script only.
- Batches 50-54 and 59 CI GREEN (48936155522, 48936338223,
  48936555994, 48936831325, 48937017476, 48937156791), all
  candidates 0 — these greens cover their own legs only, not
  the unrun legs in §5 and not the gate negative controls.

## 5. Unrun — explicit (never null, never closed)

- X replies leg: unrun, REPLIES-NOT-RUN through batch 54,
  parent live-browser leg owed (seat-321 28 URLs).
- Video metadata leg: unrun, HTTP 429 batch 54 (6th seat
  blocked); index negative ≠ metadata null.
- Breakdown intake: unrun, INTAKE-NOT-LANDED batches 51/59;
  trigger-only recheck, no calendar rounds (seat 586).
- MITM Run A/B/C: unrun — NOT STARTED, solver UNBUILT,
  Gate B1 ABSENT/NO-GO, B2 ABSENT, G8/G9/G11 OPEN (batch 59).
  Run A+R1 Option 2 ~+8% over A, priceable only, no hours
  until G9 (seat 583).
- Hash-lane H2: unrun, designed and capped only (seat 445);
  owner line ABSENT, batch 55 GATE-CLOSED-SKIP. H1 closed as
  run with counts recovered (seat 444).
- Tail gate p=10 / p=11: unrun, owner lines ABSENT, batches
  56-57 GATE-CLOSED-SKIP; p≥12 closed-null at family scale
  (DEAD, triggers T1/T2/T3 named — note these tail triggers
  are distinct from batch-54 solver-theory T1/T2/T3, §2).
  Prerequisites A+R1 verdict + measured rate both absent
  (seat 584).
- Run C: unrun, owner line ABSENT; R3 composition evidence
  blocks scope declaration (§6).
- Mirror duplication lane and asymmetry channel: unrun;
  mirror image unarchived; mirror parameter NOT-FIRED;
  trigger NOT FIRED batch 51.
- Gate negative controls A/B/C: unrun through batch 59
  (protocols batch 52, B-route ruling owed); gate items OPEN.
- S1 outside-box / S2 / S3 / solver-theory T1/T2/T3: unrun
  and unlicensed (S1 in-box closed-null, batch 42; §2).
- Provenance parent legs: mirror PNG download, promise
  screenshot, HINTS row-12 source (provisional GLOSS-ONLY
  marking applied batch 52, item still OPEN), duplicate
  Shanks re-send: unrun/open.
- Batches 46-49 and 55-58: GATE-CLOSED-SKIP, seats uncounted
  — skips, not runs and not nulls (§3).
- **Pixel legs (carried):** seats 274/333 pixel legs were
  PIL_MISSING / checked 0 in their batches, correctly
  ledgered unrun there; batch 38 seat 371 re-ran the pixel
  leg in CI with pinned Pillow: NULL, batch-28 PIL caveat
  closed. Quoting either status without the other is an error.

## 6. Deferred / priceable tiers — explicit (measured, not searched, not empty)

Batch-37 tiers as re-priced batch 45 and UNSET-recovered
batch 53, all candidates checked 0, controls never searched,
anchors real 169 vs controls 202/254/267/228. Deferred ≠
closed ≠ unranked ≠ empty; admitted + deferred = F_unique
wherever a cut exists. Batch 59 seat 588: CARRY-UNCHANGED
from batch 53, nothing upgraded. **Recovered batch 53**
(transcription from CI log 48933814407, seats 522-525):
gross F_clean R1 L40-37 371/338/346/348, R3 479, R4 490,
R5 L33-29 499/517/522/543/558 (F_unique 499/508/522/543/558),
truncated=0 on those cells; removal splits under seat-361 row
definition (dedupe R1 35/0/0/0, R1b 47 + R0-overlap 160,
subsumption conditional never netted); controls R1/R1b-union/
R4/R5 as two labelled constructions, never pooled, real
inside/below controls, not control-beating; gate-passers at
union level, all gated placements L29-44 (144 real rows,
gate_truncated=0) — union counts must not budget Run A
p=10/11. **Remaining UNSET (named, none zero-filled):** R6
all cells (excluded, no price; not recoverable, seat 526),
R0/R1b-novel subset + R3 admitted / R4 qualifier subset +
per-family gate cells (block subset tail pricing), R1b
novel-controls + 311-vs-484 definition reconciliation
(seat 523: seat-363 wider family set gives R1b novel 484 vs
adopted 361-definition 311; quote R1b split only with
definition label until ruled), R3 composition evidence
(seat 527: definition settled — 365 four-family partition
governs R3 rank/cut/composition, 361 three-path accounting
governs tier novel/multiplicity, R3 multiplicity is rank
tiebreak not D5 corroboration — but composition unpublished,
partition effect unquantifiable; owed: transcription of 365
rows from CI 48933814407 or counts-only CI re-run; blocks
Run C scope declaration), D7 unique total, seat-211 uncapped,
H2 cells (unrun, decision-gated), R0/R2/R5-L29 subsumption,
control splits, R2 post rows.

| Tier | F_unique (census lane) | Status | Deferred / admission detail |
|---|---:|---|---|
| R0 frozen Run A (L36, p=2..9) | 169 admitted, 0 searched; tier12=66, distinct=1586 | unrun | PRICEABLE-ONLY, NOT STARTED, solver UNBUILT, Gate B NO-GO; a completed null would close exactly the 169 extracts at p=2..9, nothing wider |
| R1 L40 / L39 / L38 / L37 | 336 / 338 / 346 / 348; gross F_clean 371/338/346/348 recovered batch 53 | unrun | PRICEABLE-ONLY; Run A verdict + separate Run B approval required; controls recovered as labelled constructions (seat 524), never pooled |
| R1b novel L36 families | 311 novel under 361-definition (union 471 − R0 overlap 160); 484 under seat-363 wider set — definition label mandatory | unrun | PRICEABLE-ONLY; Option 2 A+R1 ~+8.0% over A; novel-controls UNSET; overlap removals shrink R1b, never R0 |
| R2 L41-44 | 0 admitted supply, 0 survivors, 0 planned; F_unique=0 measured; L41-44 CLOSED empty-by-supply re-asserted batch 53 (seat 526) | closed-null | Supply closure, measured zero, not UNSET; not a search null |
| R3 L35 | 479 (gross F_clean 479 recovered); controls 388/393/477/476, real not control-beating | deferred | DEFERRED-BUDGET/BAND-CUT: frozen ≤32: 14 admitted / **465 deferred**; frozen ≤35: 363 deferred; tiled ≤32: 452 deferred; tiled ≤35: 218 admitted / **261 deferred** (seat 528); searched 0. Composition evidence unpublished — Run C scope blocker. Any subset null must state the deferred count in its first sentence |
| R4 L34 | 490 (gross F_clean 490 recovered); qualifiers ≥143 floor, never expect | deferred | Deferred qualifiers ≥142/≥140, total deferred 489/487 capped (seat 528); non-qualifiers DEFERRED-INADMISSIBLE; empty-as-result did not fire |
| R5 L29-33 | F_unique 499/508/522/543/558 by length (recovered batch 53) | deferred | DEFERRED-DEFAULT/NO-LANE; truncated blanket-0 not per-cell; single-fragment exception only (multiplicity ≥3, one motivated placement, own decision); no union, no subset |
| R6 L24-28 | F_unique UNSET, not recoverable (never censused) | deferred | Memory-bound infeasible at any F≥1 (seat 217); excluded ≠ searched-null; truncated UNSET; no price |
| H1 hash lane | new_real_total=2 (L40 only), controls new=2 each, direct_offered=10, truncated 0 (seat 444) | closed-null | CLOSED as run inside batch 23's 35,239, hits 0; hash-lane counts never added to gross |
| H2 hash lane | 0 run; caps 20,000 real + 20,000 control + 100,000 enum (seat 445) | unrun | PRICEABLE-ONLY design, controls mandatory, Phase-0 census before oracle contact; owner line ABSENT batch 59, no checker written |
| Tail p=10 / p=11 / p≥12 | expected 2^28.667 at F=169 (p=10); one passer ~1.24x Run A (p=11) | unrun / conditional / closed-null | p=10 admissible priced, not in frozen Run A, not approved; p=11 owner must explicitly name p=11; p≥12 DEAD at family scale. Owner lines ABSENT batch 59 |
| Run C | whole R3 ~46x Run A, R4 qualifiers ~889x Run A (seat 447) | unrun | PRICEABLE-ONLY; only band-fitting purchase is an R3 subset; sequencing build, A+R1 verdict, measured-rate re-pricing; R3 composition evidence blocks scope declaration; NOT authorised |

Also deferred: Reddit leg (§2), skip-N test (§2), author-ask
Gate A and MITM Gate B decisions (§2), fragment dedupe
denominator publication (seat 219: duplicate excess real
F 161, denominator not in README, no rate derivable —
conditional until published). Deferred ≠ closed, searched 0
re-asserted batch 53 (seat 528).

## 7. What this ledger does not close

The two instruments that can move the tree remain owner-gated
and unrun: a parameter-bearing author disclosure (breakdown
only if it carries parameters, else LR=1; Gate A UNAPPROVED,
no contact made or authorised) and Run A's verdict (Gate B
NO-GO, solver UNBUILT). Batches 50-59 ran, authorised, or
readied no run and no ask beyond their stated scopes; every
flip path sits in a skipped batch (46-49, 55-58) and every
gate is closed by absence of an owner line, not by evidence
(batch 59). Every closed-null row is scope-bound to its
enumeration; nothing here revives a killed family, and
nothing here kills grey-map, a construction direction, or
the null beyond the exact scope stated in its row. Record
items still owed: gate negative controls A/B/C (protocols
ready, B-route ruling owed), mirror PNG archive, promise
screenshot, HINTS row-12 source or confirmed gloss-only,
remaining UNSET cells (§6), R3 composition evidence, R1b
311-vs-484 definition ruling, discrepancies D2-D8/D10,
seat-259 fold and token-fork convention rulings. Struck from
the owed list since seat 492: most seat-448 UNSET cells
(recovered batch 53 by CI-log transcription). Added since
seat 492: seat-366 truncated correction (batch 53),
solver-theory T1/T2/T3 pre-registration candidates (batch 54,
unrun), row12 provisional GLOSS-ONLY marking (batch 52, item
still open).

## Candidates checked / Hits

This seat: checked **0**, hits **0**. Programme through
batch 59 (510 agents; 80 seats in batches 46-49/55-58
GATE-CLOSED-SKIP uncounted): **660,133 gross oracle-lane
checks performed, workload only** (337,826 known-split real
incl. batch-16 approximation and seat-074 caveat, 90,930
known-split control, 231,377 unsplit), **batches 30-59 zero
oracle candidates**, **no unique total exists**, hits **0**,
NOT SOLVED, prize unmoved as of 2026-12-12T05:27Z (batch-51
record, carried batch 59). Synthetic, simulation, census,
relation (including S1's 8,196 real relations tested),
hash-lane (H1 new_real_total=2), structural, and surface
counts stand in their own lanes in §2/§3/§6 and were not
added to the gross or to each other. **Lanes are never
summed.**

## Next step

Coordinator: quote rows only with status + scope + lane,
remaining UNSET cells attached, R1b only with definition
label, batch-37 truncated=0 only excluding seat 366; run
gate negative controls A/B/C (B-route ruling first) before
calling any landed gate proven; keep X-replies, video
metadata, Reddit-native, breakdown intake, H2 execution,
tail p=10/p=11, Run C, S1 outside-box/S2/S3/T1/T2/T3
(unlicensed), mirror archive, provenance parent legs, and
Gates A/B as named unrun/deferred/conditional items in front
of the owner — one owner line moves one gate (seat 589
drafts); treat batches 46-49/55-58 as late-run
eligible-conditional only. Any future run is counted in its
own batch with generated / duplicates / checked / real /
control / truncated per seat, and its null closes exactly
the searched unique fragments at exactly the searched
placements, deferred counts stated first. A unique programme
total may be claimed only after a counts-only hash-set union
across seats passes in CI.
