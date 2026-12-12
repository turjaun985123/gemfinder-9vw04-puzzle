# Batch 37 — Fragment tiers Run B/C finalisation (seats 361–370)

**Status: 10/10 seats ran. Cumulative 370 agents. Candidates checked 0, hits 0, NOT SOLVED. CI 48933814407 GREEN first push (seats 361-368 census all pass, truncated=0 everywhere).**

Verdict: **TIER-TABLE-FINALISED** (measured, truncated=0) — Run B/C now priceable, no run authorised. Measured F_unique: R1 L40=336 (total 2^18.0), L39=338 (2^21.3), L38=346 (2^24.5), L37=348 (2^27.7) — R1 whole tier cheaper than Run A; R1b novel L36=311 (2^30.9, union 471 minus R0 overlap 160); R2 L41-44=0 empty-by-supply confirmed; R3 L35=479 (controls 388/393/477/476, real not control-beating), admission frozen<=32: 14 admitted/465 deferred, tiled<=35: 218/261; R4 L34=490, qualifiers=143 via D4-flagged post_text_token family (multiplicity>=2 route 0), R4_VERDICT=QUALIFIERS_LOWER_BOUND; R5 L33-29=499..558. Anchors reproduced real 169 controls 202/254/267/228. Run A unchanged: NOT STARTED, solver UNBUILT, NO-GO, L=36 F=169 tier12=66 distinct=1586 truncated=0 p=2..9 ungated. No run authorised; weights unchanged.

- 361 ranked tier table: only R0 priced on published measured count; all Run B/C cells UNSET until CI census fills them, no estimated cells. `check_361_tiers.py` caps 10M census / 500k gate / 20M subsumption, counts only.
- 362 R1 L37–40 dedupe/subsumption: union F_unique(L), novel-F, overlap matrices, multiplicity 6 families/3 independence groups, R1-vs-R0 subsumption placement pairs. Cap 200,000. Counts CI-pending.
- 363 R1b new L36 families: 11 families deduped vs R0, renamed vs genuinely-new pre-registered (scan_exact novel must be 0), union novel = R1b F_unique. Cap 100,000. Counts CI-pending.
- 364 R2 L41–44: **empty-by-supply** — all families cap at L40, admitted supply 0, survivors 0, planned 0 measured zero not UNSET; pricing/crossover finalised for any future declared supply.
- 365 R3 L35: deduped F_unique measurement design, rank order family>multiplicity>D4; exact band floors corrected: frozen ≤32 F≤14 (not 15), ≤35 F≤116, tiled 27/218. Counts CI-pending, deferred explicit.
- 366 R4 L34: admission multiplicity≥2 independent families or D4 control-excess; empty-as-result pre-registered (zero qualifiers truncated=0 = EMPTY_AS_RESULT zero cost); frozen admits 1, tiled 3. Counts CI-pending.
- 367 hash lanes: separate ledger row H1 beside tiers, already run sunk (batch-23 CI green hits 0), per-cell counts unpublished — recover from CI log or carry unpublished, no estimates; H2 gaps proposed unrun.
- 368 tail gates p=10..16: p=10 admissible, p=11 declared-decision only, p≥12 dead at family scale confirmed three ways (expected giant 2^35.7→2^60.5, passers guaranteed bulk).
- 369 deferred ledger format (pre-registered): deferred≠closed≠unranked≠empty; reason codes, accounting identities, reopening triggers/non-triggers, subset null must carry deferred count first sentence.
- 370 synthesis design (pre-registered): gross-vs-unique template, Run A unchanged assertion + checklist, verdict precedence, finalised table = priceable only, authorises no run.

CI: 48933814407 GREEN; temporary steps removed in verdict commit.
