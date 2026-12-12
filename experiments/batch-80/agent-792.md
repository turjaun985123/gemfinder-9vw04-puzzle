# Agent 792 — Negative ledger v8 FINAL (unique vs gross, per-lane, never summed)

**Candidates checked by this seat: 0. Hits: 0. NOT SOLVED.**
Counts/bookkeeping only: no enumeration, no mechanism, no lookup,
no oracle query, no detector run, no local run/build/test/grind,
no author contact, no candidate/fragment/scalar/key string
reproduced, no shared file edited, no commit. Sources read this
seat: agents/ROSTER8.md header and batch lines, seat 692
(negative ledger v7 final, through batch 69), and the batch-71,
72, 73 and 74 READMEs (batch 70 README head for the v7 close and
seat-699 CI-id note; batches 75-79 GATE-CLOSED-SKIP as recorded
in ROSTER8 and the batch-74 README gate audit). Every count below
is quoted from those records; nothing was re-measured here. CI is
the only judge. State at writing: HEAD 9005ad6, CI 48939200696
GREEN (coordinator-supplied), cumulative 630 agents ran through
batch 74. This seat is the v8 final: it folds batches 71-74 and
the skipped batches 75-79 into seat 692 and supersedes it for
quotation. It authorises no run, no lookup, no detector execution,
no publication, and no author contact.

## 0. Binding quotation rules (carried from v7 final, unchanged)

1. **Status vocabulary is exactly four values:** `closed-null`,
   `deferred`, `unrun`, `conditional` (definitions as seat 492
   §0.1, via 592/692). Batch verdict words (CONTROLS-DESIGN-READY,
   CONTROLS-OPEN-CARRIED, POST-READY-DRAFT, SKELETONS-READY,
   PROTOCOL-READY, SURFACE-INCONCLUSIVE, GATE-CLOSED-SKIP,
   DECISION-PACK-READY, T2-PAPER-KILLED,
   PRICEABLE-WITH-UNSET-CELLS, REFRESH-COMPLETE) are batch labels,
   not row statuses; each row maps to one of the four. Design-ready
   / draft-ready / skeletons-ready / protocol-ready are readiness
   states of paper artefacts, never executions and never nulls.
2. **Truncated, duplicate-heavy, or unrun work is never closure.**
   Lower-bound counts support no closure claim. UNSET cells are
   named, never zero-filled (§6). A skipped batch is likewise
   never closure (§3): GATE-CLOSED-SKIP records that a gate stayed
   closed, not that anything was searched.
3. **Gross is workload, not unique coverage.** No
   unique-candidate total exists programme-wide (§1). **Lanes are
   never summed across:** oracle, synthetic, simulation,
   census/fragment-distinct, relation/point-check, hash-lane,
   structural-signal, surface/design, detector, and
   pre-registration/fixture/skeleton counts are different
   quantities; adding any two is an error, not a bigger headline.
   This final adds no cross-lane total and no within-lane total
   beyond totals already published in its sources. In particular
   the design artefacts of batches 71-74 (fixtures named, draft
   text, skeleton templates, detector definitions) enter no
   candidate total of any lane.
4. **Controls never searched as signal.** Control counts are
   separation baselines only, never added to real counts or to
   oracle gross. Named-but-unrun control fixtures (batch 71) are
   not observations: 0 observed remains 0 observed.
5. **Priceable ≠ adoptable ≠ adopted ≠ run ≠ authorised; and now
   also design-ready ≠ executed, draft-ready ≠ approved ≠ posted,
   skeleton-ready ≠ instantiated, protocol-ready ≠ detector-run.**
   All gates remain closed by absence of owner/adoption/
   coordinator lines, not by evidence: Gate A author ask
   UNAPPROVED and breakdown-post publication CLOSED (batch 72
   draft only), Gate B1 solver build ABSENT (solver UNBUILT),
   Gate B2 MITM run ABSENT (G8/G9/G11 OPEN), H2 / tail p=10 /
   p=11 / Run C owner lines all ABSENT, T1/T3 and S2/S5/S4 drafts
   frozen/adoptable but unadopted (batch 75 skipped for want of
   any state change), control C coordinator line and B-route
   ruling both ABSENT (batch 76 skipped), no landed parameter to
   instantiate any batch-73 skeleton. No row here authorises a
   run, a lookup, a publication, or author contact.
6. Weights carry verbatim **K 6.4 / P 5.5 / N 88.1** (judgement;
   seat-259 unapplied conditional fold 5.6/3.4/91.0 carried by
   name, unresolved; LR = 1 batches 70-74, and skipped batches
   75-79 move nothing). No batch 70-79 records weight movement.
   No row below moves K/P/N.

## 1. Unique vs gross — v8 final statement

- **Gross: 660,133 oracle-lane checks performed, hits 0**,
  seats 1-370, **workload only, unchanged through batch 74**
  (cumulative 630 agents ran). Decomposition as published and
  CI-reconciled (seats 374/438, via 592/692): 275,629 + 207,557 +
  176,947 = 660,133, **+ 0 oracle candidates in every batch
  30-74**. The zero delta is batch-by-batch on record:
  batches 30-59 zero (seat 592 §1, CI ids there), 60 zero
  (CI 48937363531 GREEN), 61 GATE-CLOSED-SKIP (seats 601-610
  uncounted, not runs), 62 zero (CI 48937579302 GREEN),
  63 GATE-CLOSED-SKIP (621-630 uncounted; T1/T3 late-run
  eligible only), 64-69 zero (candidates 0 / hits 0 in each
  batch README; CI ids supplied to seat 699 and recorded in the
  batch-70 README: 64 `48937766027`, 65 `48937913958`,
  66 `48938069442`, 68 `48938227679`, 69 `48938348415` — the
  v7-owed in-tree recording is thereby discharged for those
  batches; 67 GATE-CLOSED-SKIP, 661-670 uncounted), 70 zero
  (synthesis v7, cumulative 590), 71 zero (cumulative 600),
  72 zero (610), 73 zero (620), 74 zero (630; HEAD 9005ad6,
  CI 48939200696 GREEN coordinator-supplied — CI ids for
  batches 71-73 are not recorded in the READMEs read here and
  are owed to seat 799's reproducibility pass; none is invented
  here). **Batches 75-79 did not run** (GATE-CLOSED-SKIP,
  seats 741-790 uncounted, §3): they contribute no candidates
  because they contribute no seats, which is a different fact
  from a run batch checking 0 and must be quoted as such.
  **Batches 30-74 therefore contribute exactly zero oracle
  candidates**; the gross has not moved since batch 29 and no
  batch since has checked a candidate.
- **Split (as published, unchanged):** known-split real
  337,826 (~51%), known-split control 90,930 (~14%), unsplit
  231,377 (~35%). Batches 17, 23, 26, 28, 29 and 20,205 of
  batch 19 never split real from control; batch 28 provably
  contains controls inside its unsplit count, so the true
  real share of the unsplit 231,377 is unknown and below
  100%. Batch 16's split is approximate (~20,429 / ~17,136),
  so both known-split totals inherit that approximation.
  Batches 71-74, being design/paper with candidates 0, add
  nothing to any split component; their named fixtures,
  questions, skeleton fields and detector definitions are not
  real or control candidates in any proportion.
- **Unique: does not exist as a number.** Cross-seat/
  cross-batch overlap is declared in places and quantified
  almost nowhere (only seat 093's 258 cross-seat exclusions
  and the fragment-census unions are mechanical). Named
  within-script duplicates removed before checking total
  44,944, including batch 23's 71,777 generated → 35,239
  checked (36,538 duplicates, 50.9%). Bounds only: unique
  ≤ 660,133; the only large conditional floor in the record
  is seat 079's 229,225. Between floor and ceiling the unique
  total is **unknown**, and no arithmetic on README counts
  can recover it (D7). A unique claim requires a counts-only
  hash-set union across seats run in CI — never done for the
  oracle lane. Nothing in batches 70-79 changes this; no
  dedupe union was run, and design-artefact counts (e.g.
  batch-71 fixture names, batch-73 skeleton fields, batch-74
  detector census of 5) are not oracle candidates and enter
  no total.
- **Lane definition shifts (seat 374 D5, via v6/v7):** Round 1
  excludes its 5,320 shuffled controls from the headline;
  later split batches include controls inside gross; unsplit
  batches mix both unknown. 660,133 is a workload sum under
  three definitions, not one quantity. Quoting it as unique
  candidates, or as real coverage, overstates the record.
- **Discrepancies carried, not smoothed:** **D1 corrected**
  (batch 44 seat 436), **D9 fixed** (batch 44). **D2-D8 and
  D10 carried named and unresolved** (batch 52 seat 519;
  batches 70-79 publish no correction): D2 seat 074 checked
  486 > generated 460, controls inside a line counted in the
  Round-1 "real" headline; D3 batch-26 ≤328 offers vs 324
  checked, ≤4 gap unexplained; D4 batch-16 approximate split
  (above); D5 lane-definition shift (above); D6 truncation
  refrain lane-false (§4, with the seat-366 correction); D7
  overlap unquantified — the permanent unique-total blocker;
  D8 and D10 as named in seat 438's reconciliation, carried
  without restatement here. Seat-259 fold and token-fork
  convention rulings remain owed. One paperwork discrepancy
  added by batch 72, carried named: PUZZLE.md says "all 26
  posts" vs 29 counted HINTS rows — the draft uses 29, the
  fix is owed and was not made in batch 72; it touches no
  candidate count.

## 2. Per-lane ledger (status + scope; lanes never summed)

Oracle rows are the only candidate checks. All rows hits 0,
relation_hits 0 wherever reported. Counts in non-oracle lanes
are stated in their own units and must not be added to
660,133 or to each other. Rows unchanged since seat 692 are
carried with their v7-final status and scope; rows changed by
batches 71-74 or by the 75-79 skips are marked **[v8 update]**;
the one wholly new row (batch-73 skeletons / batch-74 detector
protocol as design lanes) is marked **[v8 new]**.

| Lane | Seats | Count (own lane only) | Status | Scope / reopening trigger |
|---|---|---:|---|---|
| Oracle checks, Rounds 1-2 + batches 23/24/26/28/29 | 1-790 | 660,133 gross oracle-lane checks (§1 split); batches 30-74 delta 0 each, batches 75-79 not run **[v8 update: through batch 74, cumulative 630]** | conditional | Workload only; unique unknown, unsplit 231,377, D2-D8/D10 apply (D1 corrected, D9 fixed). Never quote as coverage |
| Grey residual 9 cells | 221-230 | 35,239 oracle unsplit; generated 71,777, duplicates 36,538 | closed-null | Scope = those nine cells as enumerated; reopen only on author axis value or G2-passing separation; grey trigger NOT FIRED batches 51/60, revival bar = sourced axis parameter + control-beating corroboration; batch-73 rainbow skeleton explicitly re-routes colour readings here, instantiating nothing **[v8 update]** |
| Digit generator round 2 | 231-240 | 19,022 oracle (real 11,482 / control 7,540); sims in sim lane below | conditional | Generator CLOSED provenance-only (batch 50 seat 494; batch 60 seat 594 Δ=0); truncated not stated, so oracle sub-lane may not be quoted truncated=0; generator trigger NOT FIRED |
| Puzzle-first construction | 251-260 | 324 oracle unsplit; ≤328 offers, ≤4 gap (D3) | conditional | Truncated not stated; gap must be explained before exact quotation |
| Encoding zoo round 2 | 271-278 | 83,432 oracle unsplit incl. seat-274 zero; structural 6,300 signals in structural lane | closed-null | ENC-NULL-AS-ENUMERATED, always with the pixel-leg history (§5); seat-272 controls inside the 83,432, share unstated |
| Algebraic lanes | 281-288 | 38,930 oracle unsplit (headline corrected seat 436); 808 point checks in relation lane; synthetic 31,164 in synthetic lane | conditional | ALG-CONDITIONAL-ONLY, no interval derived; D1 correction landed |
| MITM solver design + synthetic proofs | 201-210, 311-320 | 0 real; synthetic 70,231 (batch 21) and 35,009 (batch 32), synthetic lane | conditional | Design/readiness only; solver UNBUILT, G8/G9/G11 OPEN (batch 68); reopening = built solver + CI synthetic gates + owner approval (Gate B1/B2 ABSENT); batch-73 seat 725: Gate B1 commissions the MITM solver, not a generic solver — a BSGS parameter opens no gate and a B1 line does not cover a BSGS variant **[v8 update]** |
| BSGS / kangaroo / GLV / rainbow / negation tiling | 283-285, 289, 724-725 | 0 real interval search; synthetic 4,014 and 4,518, synthetic lane; batch-73 skeletons design-only, 0 instantiated **[v8 update]** | conditional | Containment fails; cost reductions are not runs; rainbow vocabulary-only and NOT PRICEABLE TODAY (chain/reduction parameters required; single-target rainbow ≈ direct enumeration, dominance check pre-committed); BSGS no interval, fields F1-F10 empty = formalisation only |
| Key-first / puzzle-first simulation | 241-260 | 0 oracle (key-first); sims ~140k approximate units, sim lane | conditional | K-STRAINED / P-STRAINED as simulated; not key-space closure |
| Digit-generator simulation | 231-240 | ~99k streams, 457,376 stream-prefix, 20,000 seed prefixes, sim lane (listed, not summed) | conditional | Approximate, mixed units, incommensurable with oracle counts |
| Fragment census / measured tiers | 211-220, 361-370, 441-450, 521-530, 641-650 | 0 oracle; F_unique fragment-distinct counts (§6), census lane; batch-65 PRICEABLE-WITH-UNSET-CELLS carry-unchanged; batch 78 GATE-CLOSED-SKIP — no new artefacts touching UNSET cells since batch 65/64, carry-unchanged stands, 0 cells recovered **[v8 update]** | deferred | Priceable-not-run, remaining UNSET cells named (§6); fragment-distinct ≠ oracle-checked candidates; nothing upgraded without source; a skip recovers no cell |
| Relation / point checks (pre-S1) | 08, 18, 29 | 14,869 and 34,783 relations; 808 point checks; relation lane (listed, not summed) | conditional | Excluded from gross by design; 808 confirmed separate lane (seat 436, D1 corrected) |
| S1 nonce-reuse affine box | 411-420, 428 | 8,196 real_relations_tested, hits 0, relation lane | closed-null | S1-CLOSED scope = affine nonce box as pre-registered (batch 42). Outside-box is a separate row below |
| S1 outside-box / S2 / S3 / S4 / S5 / S6 / S7 / S8 | 328, 371, 428, 651-660 | 0 executed; ranking S2 > S5 > S4 > S6 > S3 (gated, signature count n=2) > S7 > S8 verbatim; batch 66 REFRESH-COMPLETE adoptable as drafted, none adopted; batch 67 GATE-CLOSED-SKIP; batch 75 GATE-CLOSED-SKIP — no adoption line, late run, or archive-drift report since batch 66/68, drafts stand, staleness audit not run **[v8 update]** | unrun | Adoptable ≠ adopted ≠ run; separate adoption line per row; S3 re-entry only on count event; no bias estimate from two signatures; staleness revalidation owed before any late execution (ROSTER8 rule), not discharged by the skip |
| Solver-theory T2 (replaced/mempool-archived spend versions) | 536, 611-614, 620 | 0 lookups; step-0 in-tree fixtures only: RBF-signalling inputs 0/2, spends 0/2, fixture lane | closed-null | T2 PAPER-KILLED as pre-registered (batch 62 seat 613, frozen rule seat 612); caveat load-bearing: non-signalling is not proof no replaced version existed (full-RBF/direct-to-miner); archive draft moot-archived, revival needs new material + fresh pre-registration, never a post-hoc re-read |
| Solver-theory T1 / T3 (identity reuse / signed-message harvest) | 536, 611, 615-619 | 0 lookups; drafts frozen (T1 ≤6 lookups, T3 cap 178≤200 inspected), controls/sealed-hit/stop rules frozen, adoption one-lines drafted, none adopted; batches 63 and 75 GATE-CLOSED-SKIP **[v8 update]** | unrun | Unlicensed until an adoption line names the row; control failure = UNRUN not null; null with controls passing kills the row as stated |
| Census + relation permanent gates | 434, 439, 514, 631, 701-710 | 0; gates landed in CI batch 44; floors assets 6/6, sources 55/55, experiments 517/474 (seat 514); batch 64 CONTROLS-OPEN-CARRIED; batch 71 CONTROLS-DESIGN-READY, 0/5 runs observed, tree consistent with never-run **[v8 update]** | conditional | Gates landed ≠ gates proven: item OPEN until negative controls observed; green CI is not proof (seats 434, 514); design-ready is not observed |
| Gate negative controls A/B/C | 434, 511-513, 587, 631-634, 701-710 | 0 run, 0 observed per control; batch 71: C EXECUTION-READY coordinator-only (fixtures named, pass = observed failing in CI with correct attribution, green plant = gate defect); A DESIGN-FROZEN (seat-514 closure bar adopted on paper, decoupling from B-route recommended, not ruled); B NOT EXECUTION-READY (four owner one-lines refreshed, 0 ruling lines landed, silence selects none); run-book ready, tier named before first push; batch 76 GATE-CLOSED-SKIP — no coordinator line for C, no B-route ruling **[v8 update]** | unrun | Negative controls not run; gate items stay OPEN; a green CI without them does not close the gate item; scratch runs never read as passes; execution is a readiness flip only, never a puzzle flip |
| Exit-code table | 209, 210, 317, 320, 435 | 0; ruling-210 table + 209's 5 applied, check_317 wired permanently, proof green in CI | closed-null | Item CLOSED (decision/proof closure, not a search null); G11 separate and not closed by this row |
| Artefact inventory | 378, 439 | 0 violations; inventory_gate PASS in CI | closed-null | Item CLOSED; its negative-control proof is the 434/511-513 row above |
| Counts reconciliation 1-430 | 438, 519 | gross 660,133 decomposed §1; split 337,826 / 90,930 / 231,377; D2-D8/D10 carried, none corrected through batch 74 **[v8 update]** | closed-null | Closed as reconciliation only; discrepancies D2-D8/D10 carried named, unique total none (D7) |
| Structural signals | 275 | 6,300 signals, structural lane | closed-null | Correctly outside batch 28's 83,432; never added to oracle gross |
| Artefact provenance / tool fingerprint | 331-340 | 0 (provenance census) | closed-null | Provenance ceiling below flip bars; pixel sub-leg history in §5; T1-NOT-FIRED |
| Mirror PNG archive | 431, 493, 515, 587, 635, 639, 734, 739 | 0; still missing, sources 28/29 .md, 26/29 .png, fully landed 26/29; STILL-MISSING/OPEN, not citable as sourced, seat-159 pixel check still NOT_RUN; batch 74 parent-leg protocol bundles it into the 74→75 boundary request, outcome not landed **[v8 update]** | unrun | Item OPEN; close = parent/owner image bytes or dated unreachable record; mirror lane below stays unrun meanwhile; a protocol request is not a landing |
| Promise copy / HINTS provenance | 432, 433, 493, 516-518, 587, 636-639, 712, 734 | rows .md 28/29, .png 26/29, fully landed 26/29, partial 2/29, neither 1/29; row-12 GLOSS-ONLY (provisional)/OPEN; promise screenshot PARTIAL/OPEN; 14 open legs named batch 64, none closed, none dropped; batch 72 flags PUZZLE.md 26-vs-29 paperwork fix owed; batch 74 bundles promise/row-12 into parent-leg request, outcomes not landed **[v8 update]** | conditional | Items PARTIAL/OPEN; not citable as sourced; duplicate-Shanks disposition remains the cheapest named close (coordinator disposition, no browser) |
| Hint-contradiction formalisation | 341-350, 403, 501, 593, 711-713, 726 | 0 (formalisation); 29 rows, theme LR=1; breakdown INTAKE-NOT-LANDED; batch 72 draft names all four contradictions honestly, batch 73 token/mask skeleton names contradiction 1/2/4 closure conditions individually (3 routed to siblings), blank template proposes never grants **[v8 update]** | closed-null | HINT-NULL-AS-ENUMERATED, theme LR=1; no lane authorised; naming a closure condition closes no contradiction |
| Construction-direction discriminators | 351-360, 394, 407, 494, 594 | 0 (analysis); GENERATOR-CLOSED provenance-only + DIR-N-SUBDIVIDED, Δ=0 batches 41-45 and batch 60 | conditional | DIR-N-SUBDIVIDED; repartition inside N, not new evidence; closeness LR=1 |
| Public surface, indexed + Bitcointalk legs | 261-270, 323-325, 422-427, 531-535, 685, 731-740 | 0 (surface census); delta since batch 43 = 0 on every reachable public surface; batch 69 no sweep, no trigger fired; batch 74 PROTOCOL-READY design only — no detector run, no sweep, detector runs/firings 0, all silence to date unmonitored **[v8 update]** | closed-null | Indexed surface null only; overall verdict SURFACE-INCONCLUSIVE, SURFACE-NULL forbidden; trigger-only re-census; protocol-ready adds no surface observation |
| Public surface, X replies leg | 321, 422-423, 531, 682, 731, 734 | 0 viewed; LEG-CARRIED-UNRUN; batch 74 detector D3 owner-blocked (REPLIES-NOT-RUN, 0 viewed), parent-leg request bundled at 74→75 boundary, outcome not landed **[v8 update]** | unrun | Parent live-browser capture/classification owed; surface must not close as checked without it |
| Public surface, video metadata leg | 322, 424, 532, 683, 731, 738 | 0; metadata HTTP 429 not lifted, UNRUN not null; batch 74 detector D4 instrument-blocked UNRUN, default no detector seat **[v8 update]** | unrun | Index negative is not metadata null; close claims LR=1; UNRUN delta field blank, never 0 (seat 738) |
| Public surface, Reddit leg | 325, 426, 534, 684, 731 | 0 (census); index blind to Reddit, LR ~1; parent Reddit-native leg unrun; batch 74 detector D5 trigger-blocked, index-blind **[v8 update]** | deferred | Reddit index-blind caveat load-bearing; needs a route with passing controls |
| Surface gap ledger | 429, 537, 638, 681, 689, 731-740 | 7 named seat-537 legs with owner/close trigger; 0/7 unblocked, ALL-CARRIED-NAMED, none closed since 537, none re-swept; batch 74 monitored-silence format entering state: 5 detectors, 0 runs, 0 firings, 0 monitored-silent **[v8 update]** | conditional | Gap rows remain named; no row may be silently closed by the indexed null or by detector silence; monitored silence requires a completed delta-0 run with scope/time/capability |
| Prize state | 268, 329, 401-402, 421, 440, 449-450, 502, 686, 714, 731-732, 739 | 0; UNMOVED as last measured 2026-12-12T05:27Z batch 51 seat 502: 2,020,760 sats, 2 UTXOs, 4 confirmed txs, mempool 0, both explorers identical; boundary rechecks since batch 61 = 0; batch 74 detector D1 OVERDUE — only detector whose launch condition is already met, protocol frozen (two independent explorers, field-by-field agreement, disagreement = SUSPECTED never averaged, search-index route retired), parent fetch flagged not performed; batch 72 makes recheck a pre-posting prerequisite **[v8 update]** | conditional | Closed only as of the batch-51 measurement; staleness is named, not smoothed — only a fresh two-source UNMOVED discharges the recheck owed since seat 686; funds move / mempool spend ends current ranking, sealed-hit protocol applies |
| Breakdown-post intake | 301-310, 327, 383, 401-402, 449, 493, 501, 586, 687, 711-720, 733 | 0; INTAKE-NOT-LANDED carried; batch 61 GATE-CLOSED-SKIP; detector 0 firings / 0 runs since batch 54, silence unmonitored; batch 72 POST-READY-DRAFT (nothing published, intake design pointed at hypothetical replies); batch 74 detector D2 timing-blocked — no run before ~2026-12-16, silence first meaningful ~2026-12-22 narrow / ~2026-12-27 loose under named reading; batch 77 GATE-CLOSED-SKIP — batch 61 not run late, no new material landed **[v8 update]** | unrun | Scores verbatim against seat-293 rubric if/when it lands; theme content LR=1; detector silence is "no detector fired", never evidence of absence; a draft post is not intake and elicits nothing while unpublished |
| Author-ask / breakdown-post draft / decision pack | 291-300, 381-390, 398, 449, 498, 581-590, 671-680, 711-720 | 0; batch 68 DECISION-PACK-READY, all gates closed by absence of owner/adoption lines; batch 72 draft-ready with owner one-lines (approve exact frozen text / edit / decline / defer), default fallback UNDECIDED-ARCHIVED, publication ≠ A1-A5, residual risks must be accepted explicitly in the Gate A line; batch 79 GATE-CLOSED-SKIP — no state change since batch 68 per seat-781 list, batch 68 pack stands into batch 80 seat 798 **[v8 update]** | deferred | Owner ruling per gate separately; no contact made or authorised, nothing published; one line moves one gate; draft-ready ≠ approved ≠ posted, silence selects nothing |
| Mechanism skeletons for landed parameters | 721-730 | 0 parameters landed, 0 skeletons instantiated; five slot shapes defined (mirror, skip-N, rainbow, BSGS, token/mask), templates ready as paper, dead-lane screen PASS-WITH-BOUNDARIES, cost tabled with no hours until measured rate **[v8 new]** | unrun | Instantiation requires a landed parameter (quoted + slot-valued + new + authenticated, seat 538) plus its own authorisation line; partials formalise only (LR ≤2), complete spec LR ≤10 below flip bars 20/30; one slot → one skeleton → one bounded batch; skeleton counts enter no candidate lane |
| Boundary-detector protocol | 731-740 | 5 detectors defined (D1 prize, D2 breakdown/index, D3 parent X leg, D4 video, D5 Reddit); 0 runs, 0 firings, 0 monitored-silent; cost cap ≤4 execution seats/round, ≤1 per boundary; escalation fail-closed to trigger-audit/stop-and-report, never directly to a mechanism **[v8 new]** | unrun | PROTOCOL-READY as protocol only; designing a detector runs nothing; silence to date unmonitored; no delta opens any gate; detector counts enter no candidate lane |
| Mirror duplication / asymmetry channel | 345, 408, 431, 449, 508, 722 | 0; specified ≤360 offers, not run; mirror parameter NOT-FIRED, PNG unarchived; batch 73 mirror skeleton READY as the pre-registration inside late-run batch 48 (48 before 58), not a parallel batch; flagged gap: batch 48 roster names no execution seat **[v8 update]** | unrun | Trigger-gated authorisation + archived mirror image owed; precedence to late-run batch 48 stands; skeleton-ready instantiates nothing |
| Skip-N trigger-gated test | 348, 406, 449, 507, 723 | 0; frozen 56 real + 224 control extracts as published, oracle cap 0; skip-N trigger NOT FIRED; batch 73 skeleton ready unfilled, tuple-level dedupe gate fail-closed, authorisation line still required **[v8 update]** | deferred | Author-sourced N or declared trigger; no N sweep meanwhile; precedence to late-run batch 48 stands |
| Token / grey / generator triggers | 505, 506, 508, 721, 726 | 0; grey/token/mirror/generator triggers all NOT FIRED (batch 51); token-fork booking convention still owed (seat 506); batch 73 slot census NONE LANDED, token/mask sub-slots author-quote-only, shape-derived values barred **[v8 update]** | conditional | Trigger definitions frozen; theme LR=1; no pre-emptive batch sized; an invented token slot fails the dead-lane screen |
| Skipped gate batches 46-49, 55-58, 61, 63, 67, 75-79 | 449, 500, 540, 585, 676, 740 | 0 seats counted; 16 gated batches, 160 seats uncounted (451-490, 541-580, 601-610, 621-630, 661-670, 741-790), late-run queue empty at batch-74 close, cumulative 630 **[v8 update]** | conditional | GATE-CLOSED-SKIP is a skip, not a run and not a null; a gate opening re-licenses its batch by name only, late runs keep original seat numbers and pre-empt at the next batch boundary (ROSTER7/ROSTER8 precedence rules, incl. 63-before-67 co-adoption and staleness revalidation if 63/67 run in Round 9+) |

## 3. What batches 71-79 changed (the v7-final → v8 delta)

Batch 70 (seats 691-700) ran 10/10, candidates 0, hits 0,
SYNTHESIS-V7, cumulative 590; it contains seat 692, the v7
final this seat supersedes, and seat 699's recording of the
batch 64-69 CI ids (§1). No count moved there either.

- **Batch 71 (701-710) ran 10/10, candidates 0, hits 0,
  verdict CONTROLS-DESIGN-READY / CONTROLS-OPEN-CARRIED**
  (cumulative 600). Design/paper only: no control run, no
  branch, no lookup, no oracle. Control C execution-ready
  coordinator-only (0 observed); A design-frozen with
  closure-bar and decoupling recommendations on paper
  (0 observed); B not execution-ready, blocker is the
  B-route ruling, 0 ruling lines landed (0 observed).
  Semantics, CI wiring (zero workflow change), rollback/
  abort, run-book and owner one-lines all frozen as drafts.
  Execution sat in batch 76; nothing authorised it.
- **Batch 72 (711-720) ran 10/10, candidates 0, hits 0,
  verdict POST-READY-DRAFT, publication gate (Gate A)
  CLOSED** (cumulative 610). Draft/design only: nothing
  published, no author contact. One priced purpose
  (eliciting a parameter; LR ceilings ≤2 partial / ≤10
  complete below flip bars 20/30); draft text v1 counts/
  facts only, contradictions named; parameter questions,
  venue/timing options, reply-intake design, risk review,
  bounded cost, owner one-lines, fallback annex
  (default UNDECIDED-ARCHIVED). PUZZLE.md 26-vs-29
  paperwork fix owed. Draft-ready ≠ approved ≠ posted.
- **Batch 73 (721-730) ran 10/10, candidates 0, hits 0,
  verdict SKELETONS-READY, none instantiated**
  (cumulative 620). No parameter has landed; no mechanism/
  lookup/oracle/build run. Five slot skeletons ready as
  templates (mirror inside late-run 48, skip-N unfilled,
  rainbow not priceable today, BSGS uninstantiated,
  token/mask author-quote-only), shared instantiation
  rules, dead-lane screen PASS-WITH-BOUNDARIES, cost
  table with no hours. Batch-48 execution-seat gap flagged.
- **Batch 74 (731-740) ran 10/10, candidates 0, hits 0,
  verdict PROTOCOL-READY, SURFACE-INCONCLUSIVE stands,
  SURFACE-NULL still forbidden** (cumulative 630;
  HEAD 9005ad6, CI 48939200696 GREEN coordinator-supplied).
  Design/paper only: no detector run, no sweep. Five
  detectors censused (D1 prize OVERDUE and launch-ready,
  D2 timing-blocked, D3 owner-blocked, D4 instrument-
  blocked, D5 trigger-blocked); prize/breakdown/parent-leg
  protocols, escalation table, monitored-silence format
  (entering state 0 runs / 0 firings / 0 monitored-silent),
  cost cap, failure modes (UNRUN ≠ null), boundary
  checklist. Parent-leg requests due at the 74→75 boundary
  (prize two-source recheck; bundled X/mirror/promise/
  row-12) — flagged, not performed, outcomes not landed.
- **Batches 75-79 GATE-CLOSED-SKIP, honestly:** all five
  gated, every gate closed on the record at batch-74 close
  (batch-74 README gate audit; ROSTER8 batch lines),
  seats 741-790 uncounted, late-run eligible, cumulative
  stays 630 until batch 80. 75 T/S staleness: no adoption
  line/late run/drift since batch 66/68, drafts stand,
  audit not run. 76 controls execution: no coordinator
  line for C, no B-route ruling; normal-integration
  approval does not cover planted-failure scratch pushes,
  fail-closed. 77 second-wave intake: batch 61 not run
  late, no new material landed. 78 UNSET/provenance: no
  new artefacts touching UNSET cells since batch 65/64,
  carry-unchanged stands. 79 decision-pack refresh: no
  state change since batch 68, batch 68 pack stands.
  A skipped batch is not a null result, closes no row,
  recovers no cell, discharges no staleness audit, and
  its silence is not evidence about its subject matter —
  only about its gate.

Net v8 delta: four design artefacts advanced to ready-as-
paper (controls design, breakdown-post draft, mechanism
skeletons, detector protocol), five more gated batches
skipped (16 batches / 160 seats uncounted programme-wide),
batch 64-69 CI ids recorded in-tree via seat 699, one
paperwork discrepancy named (26 vs 29), and every count,
status, and scope otherwise carried unchanged. No row
closed, no row opened, no candidate checked, no detector
run, nothing published, no parameter landed. Gross, split,
unique-unknown, and weights are byte-identical to seat 692.

## 4. Truncated — explicit (carried, batch-65 re-assertion)

- **Seat 211 fragment-census expansion was capped** (census
  lane; no candidate eaten). Its counts are lower bounds, not
  closure; superseded in part by batch-37 measured tiers (§6).
  Any "truncated 0 throughout" claim must be lane-qualified
  and name this cap. Seat-211 uncapped remains UNRECOVERABLE.
- **Seat 366 correction** (batch 53 seat 524, re-asserted
  batch 65 seat 644): "truncated=0 everywhere" is lane-false
  for seat 366 — capped, **truncated=8790, union 426 is a
  lower bound**. The batch-37 census truncated=0 claim
  (seats 361-368, CI 48933814407) is quotable only excluding
  seat 366. Lower-bound counts support no closure.
- **Truncated not stated** (not 0) for the oracle lanes of
  batches 24 and 26. Those rows are conditional above and may
  not be quoted truncated=0.
- **R5 truncated blanket-0, not per-cell**; **R6 truncated
  UNSET and not recoverable** (never censused). Neither may
  be quoted as per-cell truncated=0.
- **H1 truncated 0** recovered per-cell (seat 444, batch 45).
- **Duplicate-heavy is not truncated and not closure:** batch
  23 removed 36,538 duplicates before checking; checked
  counts are post-dedupe inside each script only.
- Batches 60 and 62 CI GREEN (48937363531, 48937579302),
  batches 64-69 CI ids as recorded via seat 699 (§1),
  batch 74 CI 48939200696 GREEN coordinator-supplied, all
  candidates 0; batches 71-73 CI ids not recorded in the
  READMEs read here (owed to seat 799). These greens cover
  their own legs only, not the unrun legs in §5, not the
  gate negative controls, and not the skipped batches
  75-79, which have no run to be green.

## 5. Unrun — explicit (never null, never closed)

- X replies leg: unrun, 0 viewed, detector D3 owner-blocked
  batch 74, parent live-browser leg owed (seat-321 28 URLs).
- Video metadata leg: unrun, HTTP 429 not lifted, detector
  D4 instrument-blocked; index negative ≠ metadata null.
- Reddit-native leg: unrun, index-blindness carried, LR ~1,
  detector D5 trigger-blocked.
- Breakdown intake: unrun, INTAKE-NOT-LANDED carried;
  batches 61 and 77 GATE-CLOSED-SKIP; detector D2
  timing-blocked (no run before ~2026-12-16), 0 firings /
  0 runs since batch 54, silence unmonitored, trigger-only
  recheck, no calendar rounds. Breakdown-post publication:
  unrun, draft only (batch 72), Gate A line absent.
- Prize two-source explorer recheck: unrun since batch 51
  measurement; boundary rechecks since batch 61 = 0;
  detector D1 OVERDUE with protocol frozen batch 74, parent
  fetch flagged not performed. UNMOVED-as-last-measured only.
- MITM Run A/B/C: unrun — NOT STARTED, solver UNBUILT,
  Gate B1/B2 ABSENT, G8/G9/G11 OPEN (batch 68). Run A+R1
  Option 2 ~+8% over A, priceable only, no hours until a
  measured rate lands.
- Hash-lane H2: unrun, designed and capped only (seat 445);
  owner line ABSENT, batch 55 GATE-CLOSED-SKIP. H1 closed as
  run with counts recovered (seat 444).
- Tail gate p=10 / p=11: unrun, owner lines ABSENT, batches
  56-57 GATE-CLOSED-SKIP; p≥12 closed-null at family scale
  (DEAD; note tail triggers T1/T2/T3 in older records are
  distinct from solver-theory T1/T2/T3, §2). Prerequisites
  A+R1 verdict + measured rate both absent.
- Run C: unrun, owner line ABSENT; R3 composition evidence
  blocks scope declaration (§6).
- Mirror duplication lane and asymmetry channel: unrun;
  mirror image unarchived; mirror parameter NOT-FIRED;
  skeleton ready inside late-run 48, none instantiated.
  Likewise skip-N, rainbow, BSGS and token/mask skeletons:
  uninstantiated, no parameter landed (batch 73).
- Gate negative controls A/B/C: unrun through batch 74
  (design-ready batch 71, 0 observed each; B-route ruling
  owed, A decoupling/bar ruling owed, C awaiting coordinator
  line + execution); batch 76 GATE-CLOSED-SKIP; gate items
  OPEN.
- S1 outside-box / S2 / S3 / S4 / S5 / S6 / S7 / S8 and
  solver-theory T1/T3: unrun and unadopted (S1 in-box
  closed-null batch 42; T2 paper-killed batch 62, §2).
  Batches 63, 67 and 75 GATE-CLOSED-SKIP for want of
  adoption lines / state change; T/S staleness audit itself
  unrun.
- Provenance parent legs: mirror PNG download, promise
  screenshot, HINTS row-12 source (GLOSS-ONLY provisional,
  item OPEN), duplicate-Shanks disposition: unrun/open,
  14 open legs named batch 64, bundled request at the
  74→75 boundary with outcomes not landed.
- Detector execution generally: 0 runs, 0 firings,
  0 monitored-silent (batch 74 entering state); protocol-
  ready is not a run and silence remains unmonitored.
- Batches 46-49, 55-58, 61, 63, 67, 75-79:
  GATE-CLOSED-SKIP, 160 seats uncounted — skips, not runs
  and not nulls (§3).
- **Pixel legs (carried):** seats 274/333 pixel legs were
  PIL_MISSING / checked 0 in their batches, correctly
  ledgered unrun there; batch 38 seat 371 re-ran the pixel
  leg in CI with pinned Pillow: NULL, batch-28 PIL caveat
  closed. Seat-159 pixel check still NOT_RUN (batch 64).
  Quoting any one status without the others is an error.

## 6. Deferred / priceable tiers — explicit (measured, not searched, not empty)

Batch-37 tiers as re-priced batch 45, UNSET-recovered batch
53, carried unchanged batch 65 (0 new artefacts, 0 cells
recovered), and carried unchanged again by the batch-78
GATE-CLOSED-SKIP (no new artefacts touching UNSET cells
since batch 65/64; the skip itself recovers nothing), all
candidates checked 0, controls never searched, anchors real
169 vs controls 202/254/267/228. Deferred ≠ closed ≠
unranked ≠ empty; admitted + deferred = F_unique wherever a
cut exists. **Recovered batch 53** (transcription from CI log
48933814407, seats 522-525): gross F_clean R1 L40-37
371/338/346/348, R3 479, R4 490, R5 L33-29
499/517/522/543/558 (F_unique 499/508/522/543/558),
truncated=0 on those cells; removal splits under seat-361
row definition (dedupe R1 35/0/0/0, R1b 47 + R0-overlap 160,
subsumption conditional never netted); controls R1/
R1b-union/R4/R5 as two labelled constructions, never pooled,
real inside/below controls, not control-beating;
gate-passers at union level, all gated placements L29-44
(144 real rows, gate_truncated=0) — union counts must not
budget Run A p=10/11. **Remaining UNSET (named, none
zero-filled, batch 65/78 carry-unchanged):** R6 all cells
(excluded, no price; not recoverable), R0/R1b-novel subset +
R3 admitted / R4 qualifier subset + per-family gate cells
(block subset tail pricing), R1b novel-controls + 311-vs-484
definition reconciliation (seat 363 wider family set gives
R1b novel 484 vs adopted 361-definition 311; quote R1b split
only with definition label until ruled — batch 65 seat 642:
gap is definition, settlement = coordinator/owner ruling),
R3 composition evidence (definition settled — 365
four-family partition governs R3 rank/cut/composition, 361
three-path accounting governs tier novel/multiplicity, R3
multiplicity is rank tiebreak not D5 corroboration — but
composition unpublished, partition effect unquantifiable;
owed: transcription of 365 rows from CI 48933814407 or
counts-only CI re-run; blocks Run C scope declaration,
batch 65 seat 643), D7 unique total, seat-211 uncapped, H2
cells (unrun, decision-gated), R0/R2/R5-L29 subsumption,
control splits, R2 post rows.

| Tier | F_unique (census lane) | Status | Deferred / admission detail |
|---|---:|---|---|
| R0 frozen Run A (L36, p=2..9) | 169 admitted, 0 searched; tier12=66, distinct=1586 | unrun | PRICEABLE-ONLY, NOT STARTED, solver UNBUILT, Gate B ABSENT; a completed null would close exactly the 169 extracts at p=2..9, nothing wider |
| R1 L40 / L39 / L38 / L37 | 336 / 338 / 346 / 348; gross F_clean 371/338/346/348 recovered batch 53 | unrun | PRICEABLE-ONLY; Run A verdict + separate Run B approval required; controls recovered as labelled constructions (seat 524), never pooled |
| R1b novel L36 families | 311 novel under 361-definition (union 471 − R0 overlap 160); 484 under seat-363 wider set — definition label mandatory | unrun | PRICEABLE-ONLY; Option 2 A+R1 ~+8.0% over A; novel-controls UNSET; overlap removals shrink R1b, never R0 |
| R2 L41-44 | 0 admitted supply, 0 survivors, 0 planned; F_unique=0 measured; L41-44 CLOSED empty-by-supply re-asserted batches 53/65 | closed-null | Supply closure, measured zero, not UNSET; not a search null |
| R3 L35 | 479 (gross F_clean 479 recovered); controls 388/393/477/476, real not control-beating | deferred | DEFERRED-BUDGET/BAND-CUT: frozen ≤32: 14 admitted / **465 deferred**; frozen ≤35: 363 deferred; tiled ≤32: 452 deferred; tiled ≤35: 218 admitted / **261 deferred** (seat 528); searched 0. Composition evidence unpublished — Run C scope blocker. Any subset null must state the deferred count in its first sentence |
| R4 L34 | 490 (gross F_clean 490 recovered); qualifiers ≥143 floor, never expect | deferred | Deferred qualifiers ≥142/≥140, total deferred 489/487 capped (seat 528); non-qualifiers DEFERRED-INADMISSIBLE; empty-as-result did not fire; batch 65: ≥143 is a floor, never an expect value |
| R5 L29-33 | F_unique 499/508/522/543/558 by length (recovered batch 53) | deferred | DEFERRED-DEFAULT/NO-LANE; truncated blanket-0 not per-cell; single-fragment exception only (multiplicity ≥3, one motivated placement, own decision); no union, no subset |
| R6 L24-28 | F_unique UNSET, not recoverable (never censused) | deferred | Memory-bound infeasible at any F≥1 (seat 217); excluded ≠ searched-null; truncated UNSET; no price |
| H1 hash lane | new_real_total=2 (L40 only), controls new=2 each, direct_offered=10, truncated 0 (seat 444) | closed-null | CLOSED as run inside batch 23's 35,239, hits 0; hash-lane counts never added to gross |
| H2 hash lane | 0 run; caps 20,000 real + 20,000 control + 100,000 enum (seat 445) | unrun | PRICEABLE-ONLY design, controls mandatory, Phase-0 census before oracle contact; owner line ABSENT batch 68, no checker written |
| Tail p=10 / p=11 / p≥12 | expected 2^28.667 at F=169 (p=10); one passer ~1.24x Run A (p=11) | unrun / conditional / closed-null | p=10 admissible priced, not in frozen Run A, not approved; p=11 owner must explicitly name p=11; p≥12 DEAD at family scale. Owner lines ABSENT batch 68 |
| Run C | whole R3 ~46x Run A, R4 qualifiers ~889x Run A (seat 447) | unrun | PRICEABLE-ONLY; only band-fitting purchase is an R3 subset; sequencing build, A+R1 verdict, measured-rate re-pricing; R3 composition evidence blocks scope declaration; NOT authorised |

Also deferred: Reddit leg (§2), skip-N test (§2), author-ask
Gate A, breakdown-post publication, and MITM Gate B decisions
(§2), fragment dedupe denominator publication (seat 219:
duplicate excess real F 161, denominator not in README, no
rate derivable — conditional until published). Deferred ≠
closed, searched 0 re-asserted batches 53/65 and unaltered
by the batch-78 skip.

## 7. What this ledger does not close

The instruments that can move the tree remain owner-gated and
unrun: a parameter-bearing author disclosure (breakdown only
if it carries parameters, else LR=1; Gate A UNAPPROVED, post
draft unpublished, no contact made or authorised), Run A's
verdict (Gate B ABSENT, solver UNBUILT), adoption of the
frozen T1/T3 or adoptable S2/S5/S4 drafts (batches 63/67/75
skipped for want of adoption lines/state change), execution
of the design-ready controls (batch 76 skipped for want of a
coordinator line / B-route ruling), instantiation of any
batch-73 skeleton (no parameter landed), and any detector
run under the batch-74 protocol (0 runs; D1 prize recheck
overdue via parent). Batches 71-74 ran, authorised, or
readied no run, publication, or ask beyond their stated
design scopes; batches 75-79 did not run at all; every flip
path sits in a skipped gated batch (46-49, 55-58, 61, 63,
67, 75-79 — batch 77 being the roster's own trigger-gated
intake) and every gate is closed by absence of an
owner/adoption/coordinator line, not by evidence. Every
closed-null row is scope-bound to its enumeration —
including T2's paper-kill, which closes T2 as
pre-registered and nothing wider; nothing here revives a
killed family, and nothing here kills grey-map, a
construction direction, or the null beyond the exact scope
stated in its row. Record items still owed: gate negative
controls A/B/C execution (design-ready; B-route ruling and
A decoupling/bar ruling owed, C awaiting coordinator line),
mirror PNG archive, promise screenshot, HINTS row-12 source
or confirmed gloss-only, duplicate-Shanks disposition,
remaining UNSET cells (§6), R3 composition evidence, R1b
311-vs-484 definition ruling, discrepancies D2-D8/D10,
seat-259 fold and token-fork convention rulings, PUZZLE.md
26-vs-29 paperwork fix, batch-48 execution-seat naming,
prize two-source recheck (detector D1), batch 71-73 CI ids
in-tree (seat 799). Struck from the owed list since seat
692: batch 64-69 CI ids in-tree (recorded via seat 699).
Added since seat 692: controls/post/skeleton/detector
design artefacts awaiting their separate execution/
publication/instantiation/run lines, and five further
skipped gated batches (75-79) on the late-run queue.

## Candidates checked / Hits

This seat: checked **0**, hits **0**. Programme through
batch 74 (630 agents ran; 160 seats in batches 46-49,
55-58, 61, 63, 67, 75-79 GATE-CLOSED-SKIP uncounted):
**660,133 gross oracle-lane checks performed, workload
only** (337,826 known-split real incl. batch-16
approximation and seat-074 caveat, 90,930 known-split
control, 231,377 unsplit), **batches 30-74 zero oracle
candidates, batches 75-79 not run**, **no unique total
exists**, hits **0**, NOT SOLVED, prize UNMOVED as last
measured 2026-12-12T05:27Z (batch-51 record; two-source
recheck owed, detector D1 overdue batch 74). Weights
K 6.4 / P 5.5 / N 88.1 verbatim, LR = 1. Synthetic,
simulation, census, relation (including S1's 8,196 real
relations tested), hash-lane (H1 new_real_total=2),
structural, surface, detector (5 defined, 0 runs), and
fixture/pre-registration/skeleton/draft counts (including
T2 step-0 0/2 and batch-71's 0 observed per control) stand
in their own lanes in §2/§3/§6 and were not added to the
gross or to each other. **Lanes are never summed.**

## Next step

Coordinator: quote rows only with status + scope + lane,
remaining UNSET cells attached, R1b only with definition
label, batch-37 truncated=0 only excluding seat 366, T2 only
as paper-killed-as-pre-registered with its caveat, design-
ready/draft-ready/skeletons-ready/protocol-ready only as
paper readiness, and GATE-CLOSED-SKIP only as a gate fact,
never as a null; run gate negative controls A/B/C (B-route
and A-decoupling rulings first; C needs only a coordinator
line + execution per the batch-71 run-book) before calling
any landed gate proven; discharge detector D1 (prize
two-source recheck via parent) before quoting the prize as
current or posting anything; keep X-replies, video metadata,
Reddit-native, breakdown intake, breakdown-post publication,
H2 execution, tail p=10/p=11, Run C, S1 outside-box/S2-S8,
T1/T3 (unadopted), skeleton instantiation (no parameter
landed), mirror archive, provenance parent legs, and Gates
A/B as named unrun/deferred/conditional items in front of
the owner — one owner/adoption/coordinator line moves one
gate (batch-68 one-lines, batch-71 seat-709 and batch-72
seat-718 drafts); treat batches 46-49, 55-58, 61, 63, 67,
75-79 as late-run eligible-conditional only, queueing at
batch boundaries per ROSTER8 precedence (staleness
revalidation first seat if 63/67 run in Round 9+). Any
future run is counted in its own batch with generated /
duplicates / checked / real / control / truncated per seat,
and its null closes exactly the searched unique fragments
at exactly the searched placements, deferred counts stated
first. A unique programme total may be claimed only after a
counts-only hash-set union across seats passes in CI.
