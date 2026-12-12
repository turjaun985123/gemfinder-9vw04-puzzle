# Batch 45 — Deferred tiers + hash/tail pricing closure (seats 441-450)

Actual 10/10 ran (cumulative 450). Candidates checked 0, hits 0,
NOT SOLVED. Verdict (seat 450 template):
**PRICEABLE-WITH-UNSET-CELLS** — priceable only, authorises no
run. Weights K 6.4 / P 5.5 / N 88.1 verbatim, no movement.
Gross oracle-lane workload unchanged 660,133, no unique total.
CI: 48935921385 GREEN (permanent gates + seat-448 tier
script PASS). Temporary 448 step removed in verdict commit.

## Tier states, one line each (seat 450 fill)

- Run A: PRICEABLE-ONLY, frozen L36 F=169 tier12=66
  distinct=1586 p=2..9 ungated, NOT STARTED, solver UNBUILT,
  Gate B NO-GO (443 field-by-field unchanged).
- R1 L37-40: PRICEABLE-ONLY, F_unique 348/346/338/336,
  whole tier ~2^27.9, cheaper than Run A (443).
- R1b novel L36: PRICEABLE-ONLY, 311 (union 471 - overlap
  160), 2^30.9; Option 2 A+R1 ~+8.0% over A, A+R1+R1b
  ~1.61x Option 2 (443).
- R2 L41-44: CLOSED empty-by-supply, F_unique=0 measured (448).
- R3 L35: DEFERRED-BUDGET/BAND-CUT, F_unique=479 not
  control-beating (controls 388/393/477/476), frozen 14
  admitted/465 deferred, tiled 218/261; deferred not closed,
  searched 0 (441). Composition of admitted subset unpublished
  (361 vs 365 scan-family tension) — settle before Run C scope.
- R4 L34: DEFERRED, F_unique=490, qualifiers 143 lower bound
  (D4 post_text_token only, multiplicity route 0), non-
  qualifiers <=347 DEFERRED-INADMISSIBLE; empty-as-result did
  not fire; 143 is a floor, never an expect value (442).
- R5 L33-29: DEFERRED-DEFAULT/NO-LANE, F_unique 499..558,
  truncated blanket-0 not per-cell (448/449).
- H1 hash lane: CLOSED as run (hits 0); per-cell counts
  RECOVERED by 444 from CI 48926512066 log — new_real_total=2
  (L40 only), controls new=2 each, direct_offered=10, truncated
  0. Supersedes 448/449 unpublished carry (written in parallel).
- H2 hash lane: PRICEABLE-ONLY design (445): MIRROR/POST/PREFIX
  cells, caps 20,000 real + 20,000 control + 100,000 enum,
  controls mandatory, Phase-0 census before oracle contact;
  execution decision-gated, not run, no checker written.
- Tail p=10: ADMISSIBLE priced row, expected 2^28.667 at
  F=169, not inside frozen Run A, admissible is not approved
  (446).
- Tail p=11: DECLARED-DECISION only, owner explicit naming
  p=11; one passer ~1.24x Run A; no evidence on record (446).
- Tail p>=12: DEAD at family scale, not deferred, not
  re-spent; triggers T1/T2/T3 named (446).
- Run C: PRICEABLE-ONLY decision brief (447): only band-
  fitting purchase is an R3 subset; whole R3 ~46x Run A, R4
  qualifiers ~889x Run A; sequencing build, A+R1 verdict,
  measured-rate re-pricing; NOT authorised today.

## UNSET cells (448, named, none zero-filled)

Gross F_clean for R1/R3/R4/R5/R6, removal-class splits,
controls for R1/R1b/R2/R4/R5/R6, gate-passers per placement,
R6 F_unique and truncated. Truncated=0 holds lane-qualified
(batch-37 census, CI 48933814407). Tier script
tools/ci/check_448_tiers.py wired temporarily, removed in
verdict commit. Discrepancies D2-D8/D10 carried, D1 corrected.

## Triggers and gates (449)

No reopening trigger fired for any deferred row. Breakdown
INTAKE-NOT-LANDED, Gate A UNAPPROVED, Gate B NO-GO. Batch 46
(Gate B1 solver build) and 47 (Gate B2 run) decision-gated,
48 trigger-gated (mirror/skip-N no sourced parameter), 49
Gate A: reached with gates closed they are GATE-CLOSED-SKIP,
seats not counted. Next ledger batch is 50 synthesis unless a
gate opens or breakdown lands.
