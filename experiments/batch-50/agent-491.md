# Agent 491 — Ranking v5: next actions (batch verdicts + named triggers only)

**Candidates checked 0, hits 0, NOT SOLVED.** Counts only; no
fragments/scalars/keys. No author contact. No local runs. No commit.
This ranking authorises nothing: every gate below stays as the
verdicts left it.

Sources: batch-40 README + agent-391 (ranking v4), batch-41..45
READMEs, agents/ROSTER5.md (batches 46–49 GATE-CLOSED-SKIP). No new
evidence. Weights **K 6.4 / P 5.5 / N 88.1** verbatim in every
verdict read; no named trigger fired that moves them, so Δ=0/0/0.
The seat-259 discrepancy carried in batch 40 is not resolved by
batches 41–45 and is carried again, unnamed movement: none.

## 1. What changed since v4

| Batch | Verdict | Effect on ranking |
|---|---|---|
| 41 | INTAKE-NOT-LANDED; HINTS 29 rows; prize UNMOVED 2026-12-12 | Rank 1 trigger still not fired; absence LR=1 |
| 42 | S1-CLOSED (real relations 8,196, hits 0, controls pass) | v4 rank 4 exits the ranking entirely |
| 43 | SURFACE-INCONCLUSIVE; prize UNMOVED | No surface action promoted; unrun legs stay parent legs |
| 44 | MAINTENANCE-CARRIED; permanent census/relation/inventory gates landed; exit-code item CLOSED (G8 = 0/2/3/4/5); gross 660,133, no unique total | One named MITM friction (exit codes) removed; gate negative controls still OPEN |
| 45 | PRICEABLE-WITH-UNSET-CELLS; tiers repriced; H1 counts recovered; H2 designed; R2 CLOSED empty-by-supply | MITM scope options repriced; H2 enters as a new gated entry; no run authorised |
| 46–49 | GATE-CLOSED-SKIP (ROSTER5): B1 build, B2 run, mirror/skip-N, Gate A ask; seats 451–490 not counted | All four flip-capable slots formally skipped, may run late only if their gate/trigger opens |

Cumulative 450 agents. Gross oracle-lane workload unchanged
660,133; lanes never summed; no unique total exists (44/45).

## 2. Ranking rule and flip-path labels

Same net-EV rule as v4: decisive/routing value discounted by cost,
gate friction, and whether the named trigger has fired. Labels:

- **DIRECT** — execution itself can produce a hit; only an owner
  decision gate stands in front of it.
- **CONDITIONAL** — flip needs content/a parameter/a prior result
  first, plus (where v4 priced it) a corroborating test; the action
  alone cannot flip weights.
- **LEDGER** — records or closes scope; no flip path.
- **NONE** — no flip path and no ledger closure claimed.

## 3. Ranked next actions

| Rank | Action | Flip path | Named trigger / gate | State |
|---|---|---|---|---|
| 1 | Breakdown intake (bounded) | CONDITIONAL | Breakdown lands with a parameter | INTAKE-NOT-LANDED (41/45) |
| 2 | Author ask, bundle-of-3 | CONDITIONAL | Owner approval lines A1–A5 | Gate A UNAPPROVED; batch 49 GATE-CLOSED-SKIP |
| 3 | MITM A+R1 (build, then run) | DIRECT | Owner Gate B1 commission, then B2 session approval | Gate B NO-GO; batches 46/47 GATE-CLOSED-SKIP; solver UNBUILT, NOT STARTED |
| 4 | H2 hash lane (designed, capped) | DIRECT | Owner execution decision; Phase-0 census before oracle contact | PRICEABLE-ONLY (45); no checker written, not run |
| 5 | Mirror residual | CONDITIONAL | Sourced mirror parameter | NOT FIRED; batch 48 GATE-CLOSED-SKIP |
| 6 | Skip-N test | CONDITIONAL | Author-sourced N | NOT FIRED, gate CLOSED (41); batch 48 GATE-CLOSED-SKIP |

### Rank 1 — Breakdown intake (bounded) — CONDITIONAL

- **Changed since v4:** re-checked and still not landed (41:
  no breakdown, no new author post on public index, promise and
  grey-map posts still unindexed, lag ≥~1.5d; promised window not
  yet open at the 2026-12-12 check). HINTS unchanged at 29 rows;
  theme LR=1 (41/403). Prize re-verified UNMOVED (41/43).
- **Trigger:** landing in a reachable surface carrying a parameter.
  Theme-only content is LR=1 and routes to rank 2; it closes no
  lane and moves no weight.
- **Gate:** passive, bounded wait as in v4 — not an open-ended
  calendar re-census. Continued non-landing is a schedule fact,
  LR=1, Δ=0.

### Rank 2 — Author ask, bundle-of-3 — CONDITIONAL

- **Changed since v4:** nothing material. No approval lines A1–A5
  on record; batch 49 recorded GATE-CLOSED-SKIP, seats 481–490 not
  counted, may run late only if Gate A opens (ROSTER5, 45/449).
- **Trigger:** owner approval on A1–A5 after the bounded breakdown
  gate. **No contact made or authorised by this ranking.**
- **Flip honesty:** routing value only. Per v4 pricing carried
  unchanged, no answer class overturns N alone; a parameter answer
  still needs a corroborating test. Silence = LR=1, park, Δ=0.

### Rank 3 — MITM A+R1 — DIRECT

- **Changed since v4:** tiers repriced on measured counts (45):
  Run A frozen L36 F=169, tier12=66, distinct=1,586, p=2..9
  ungated, PRICEABLE-ONLY, solver UNBUILT, Gate B NO-GO (443
  field-by-field unchanged); R1 L37–40 F_unique 348/346/338/336,
  whole tier ~2^27.9, cheaper than Run A; Option 2 A+R1 ~+8.0%
  over A. R2 L41–44 is now CLOSED empty-by-supply (F_unique=0
  measured, 448) — a remainder that no longer needs pricing.
  Exit-code friction closed (44/435: G8 reads 0/2/3/4/5, wired in
  CI); no verdict in 41–45 closes G9/G11, so they carry as v4
  left them. Batches 46 (B1) and 47 (B2) GATE-CLOSED-SKIP.
- **Priced scope options, not separate ranks:** R1b novel L36
  = 311, ~2^30.9; A+R1+R1b ~1.61× Option 2 (443). Tail p=10
  ADMISSIBLE priced row (expected 2^28.667 at F=169), not inside
  frozen Run A — admissible is not approved (446). Tail p=11
  DECLARED-DECISION only, owner must name p=11 explicitly; p≥12
  DEAD at family scale, triggers T1/T2/T3 named, not re-spent
  (446). Run C PRICEABLE-ONLY: only band-fitting purchase is an
  R3 subset; whole R3 ~46× Run A, R4 qualifiers ~889× Run A;
  sequencing is build → A+R1 verdict → measured-rate re-pricing
  (447). R3/R4/R5 remain DEFERRED (searched 0; 143 R4 qualifiers
  is a floor, never an expect value), deferred ≠ closed (441/442).
  UNSET cells named in 448 stay UNSET, none zero-filled.
- **Trigger/gate:** owner B1 commission first, B2 session approval
  after; sequencing as v4 (build parallel with ranks 1–2, run
  after the ask window). A completed null closes only the declared
  extracts/tiers searched; it moves no weight beyond scope.

### Rank 4 — H2 hash lane — DIRECT (new since v4)

- **Changed since v4:** H1 is CLOSED as run, hits 0, and its
  per-cell counts are RECOVERED (444, from CI log):
  new_real_total=2 (L40 only), controls new=2 each,
  direct_offered=10, truncated 0 — superseding the unpublished
  carry. That recovery is ledger closure, not separation; Δ=0.
  H2 is PRICEABLE-ONLY by design (445): MIRROR/POST/PREFIX cells,
  caps 20,000 real + 20,000 control + 100,000 enum, controls
  mandatory, Phase-0 census before oracle contact; execution
  decision-gated, not run, no checker written.
- **Why rank 4:** it takes the slot S1 vacated but not S1's EV.
  It sits above ranks 5–6 only on gate friction: it needs an owner
  decision, whereas mirror/skip-N need an external sourced
  parameter that does not exist on record. No yield prior is
  claimed for H2 from these verdicts.
- **Flip honesty:** DIRECT only if the decision gate opens and
  the capped, controlled design is executed as pre-registered.
  The design alone flips nothing; a null closes only its cells.

### Rank 5 — Mirror residual — CONDITIONAL

- **Changed since v4:** trigger still not fired (41/408: mirror
  parameter NOT-FIRED; 45/449: no reopening trigger for any
  deferred row). Batch 48 GATE-CLOSED-SKIP. Mirror PNG still
  missing (44/431: item OPEN, parent live-browser leg); landing
  the image is provenance, not a parameter.
- **Trigger:** a sourced mirror parameter (breakdown content,
  author answer, or provenance). Until then: specified, not run,
  not authorised; controls and control-beating gate mandatory if
  it ever fires. Null would close only the lane as specified.

### Rank 6 — Skip-N test — CONDITIONAL

- **Changed since v4:** skip-N gate CLOSED, no author-sourced N
  (41/406); batch 48 GATE-CLOSED-SKIP; no trigger fired (449).
- **Trigger:** sourced N via rank 1 or 2 content. No N sweep is
  licensed. Carried v4 rule: if a sourced N fires, skip-N
  re-ranks above mirror; until then it stays last. A null closes
  only tested N values; the unsourced residual survives it.

## 4. Exited and unranked

- **S1 fixtures — exited, CLOSED (LEDGER closure).** Fixtures
  fetched 2/2 cross-explorer, integrity-checked, affine nonce box
  null on real signatures: real_relations_tested 8,196, hits 0,
  controls pass, CI-pinned (42). No weight movement either way.
  Outside-box/S2/S3 remain unlicensed (42). Seat 428's
  solver-theory order (S2 > S5 > S4 > S6 > S3 gated > S7 > S8, 43)
  is noted but **not promoted to a ranked action**: the verdict
  names no trigger, gate, or price for those lanes, and this
  ranking invents none.
- **Gate negative controls — LEDGER, OPEN.** Permanent census,
  relation (behavioural + static), and inventory gates landed and
  CI-green (44), but negative controls A/B/C not run; items stay
  OPEN until observed (44/434). No flip path.
- **Provenance parent legs — LEDGER/NONE.** Mirror PNG (431),
  promise screenshot (432, copy PARTIAL from HINTS row 29,
  coordinator-record provenance), HINTS row12 source (433) remain
  OPEN parent live-browser legs; rows fully landed 26/29. None is
  citable as sourced until landed; none flips anything alone.
- **Public surface — TRIGGER-WATCH, NONE as ranked.** Repeat
  verdict SURFACE-INCONCLUSIVE (43): indexed surface null, X
  replies / video metadata (429-blocked, UNRUN not null) / Reddit
  legs unrun. Calendar re-census stays unranked per v4; only new
  parameter-bearing material pre-empts, via rank 1's trigger.
- **Dead/deferred, not re-spent:** tail p≥12 DEAD (446); R2
  CLOSED empty (448); grey/tool/generator lanes unchanged from
  v4 (41/404/408: no new statement, T1-NOT-FIRED/CLOSED); R3/R4/R5
  DEFERRED with triggers audited, none fired (449).

## 5. Verdict

**RANKING-V5: breakdown intake (bounded, CONDITIONAL) > author ask
bundle-of-3 (CONDITIONAL, Gate A UNAPPROVED) > MITM A+R1 (DIRECT,
Gate B NO-GO) > H2 hash lane (DIRECT, decision-gated design) >
mirror residual (CONDITIONAL, no sourced parameter) > skip-N
(CONDITIONAL, no sourced N).** Versus v4: S1 closed and exited,
H2 entered at rank 4, MITM tiers repriced with R2 closed and
exit-code friction removed, breakdown still INTAKE-NOT-LANDED,
batches 46–49 GATE-CLOSED-SKIP. No trigger named above has fired.
Weights K 6.4 / P 5.5 / N 88.1 unchanged, Δ=0/0/0 — no weight
movement without a named trigger, and none fired. This ranking
authorises nothing. Candidates 0, hits 0, NOT SOLVED.
