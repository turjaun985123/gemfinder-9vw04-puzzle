# Batch 37 — Fragment tiers Run B/C finalisation (seats 361–370)

**Status: 10/10 seats ran. Cumulative 370 agents. Candidates checked 0, hits 0, NOT SOLVED. CI pending (measured census counts come from CI log).**

Verdict: pending CI counts — **TIER-TABLE-PARTIAL-UNRANKED-ROWS** expected unless all census scripts green with truncated=0, in which case measured F_unique fills Run B/C cells verbatim. Run A unchanged: NOT STARTED, solver UNBUILT, NO-GO, L=36 F=169 tier12=66 distinct=1586 truncated=0 p=2..9 ungated. No run authorised; weights unchanged.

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

CI: pending — seats 361–368 scripts wired as temporary steps; measured counts to be recorded verbatim in verdict commit.
