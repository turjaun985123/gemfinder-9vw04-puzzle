# Agent 595 — Grey/fragment verdict v6 (demoted state + tier states, triggers only)

**Candidates checked by this seat: 0. Hits: 0. NOT SOLVED.**
Counts/bookkeeping only: no enumeration, no oracle query, no local
build/test/grind, no author contact, no fragment/scalar/key string
reproduced, no shared file edited, no commit. CI is the only judge
for any count not already CI-recorded. Sources:
`experiments/batch-53/README.md`, `experiments/batch-59/README.md`,
with the v5 predecessor state carried from
`experiments/batch-50/agent-495.md`. Programme state as briefed:
HEAD ae6186f, cumulative 510 agents, hits 0, NOT SOLVED, weights
**K 6.4 / P 5.5 / N 88.1** verbatim, LR = 1, no movement from
this seat. This verdict authorises nothing.

## Verdict headline

**GREY-DEMOTED-WEAK/NEAR-DEAD +
FRAGMENT-TIERS-PRICEABLE-WITH-UNSET-CELLS — triggers/gates only,
no run, no ask, no spend authorised.**

Batch 59 closed as DECISION-PACK-READY / ALL GATES CLOSED by
absence of owner lines, not by evidence (CI 48937156791 GREEN).
Batch 53 closed as PRICEABLE-WITH-UNSET-CELLS (CI 48936831325
GREEN), and batch 59 seat 588 carried its UNSET/deferred state
unchanged: nothing upgraded. V6 therefore changes no grey or tier
state; it restates v5 with the batch-53 recoveries/UNSET cells and
the batch-59 gate closures folded in.

## Grey-map state (demoted, unchanged)

- **Author-asserted, not corroborated:** the grey-map reading rests
  on author assertion; no independent corroboration on record, and
  batch 59 leaves Gate A (author ask) UNAPPROVED with A1–A5 all
  absent, so no author-sourced parameter has landed.
- **Enumeration-exhausted as scoped:** the grey residual 9 cells are
  `closed-null` as enumerated (35,239 oracle unsplit checked,
  generated 71,777, duplicates 36,538 removed pre-check; v5 seat
  495 via seat 437). That closure covers exactly those nine cells
  as enumerated — nothing wider, and it is not a kill of every
  conceivable grey reading.
- **Never control-beating:** at every measured anchor the real count
  failed to beat controls (fragment anchors real 169 vs controls
  202/254/267/228; R3 real 479 vs controls 388/393/477/476, not
  control-beating). Batch 53 recovered controls for R1/R1b-union/
  R4/R5 as two labelled constructions (never pooled, no single
  quadruple exists): real like-for-like inside/below controls, not
  control-beating. "Controls ≥ real" is no-separation, quoted as
  such, never as signal.
- **Demoted weak/near-dead:** on author-asserted + exhausted +
  never-control-beating, grey-map stays demoted to weak/near-dead.
  It is not formally dead (an author-supplied parameter could in
  principle revive it — see triggers), and it earns no further
  enumeration, extraction variant, or spend on current evidence.
  Elapsed batches 51–59 and re-quotation are not evidence and do
  not revive, further demote, or kill it.

## Revival triggers (the only routes back; none fired)

Grey-map revives **only** on one of:

1. **Author axis value + control-beating corroboration:** an
   author-sourced axis/parameter value (not inferred, not swept)
   **and** a corroborating extraction under that value that beats
   its controls. Either half alone does not revive. Gate A is
   UNAPPROVED (batch 59), so the first half cannot currently land.
2. **Pre-registered control-beating extraction:** an extraction
   specified and frozen before any oracle contact, with controls
   mandatory, that in fact beats controls. Post-hoc variants,
   re-enumerations of exhausted cells, priceability of a tier, and
   batch-53 count recoveries are non-triggers.

No trigger has fired. Until one does, grey stays demoted and every
grey-adjacent row stays at its recorded status.

## Fragment tier states (one line each; batch-53 fill, batch-59 gates)

- Run A (R0 L36): PRICEABLE-ONLY, frozen F=169, tier12=66, distinct=1586, p=2..9 ungated, NOT STARTED, solver UNBUILT, Gate B1 ABSENT/NO-GO and B2 ABSENT (batch 59); R0 subset gate-passers UNSET, so union gate counts (144 real rows, gate_truncated=0) must not budget tail p=10/11.
- R1 L37–40: PRICEABLE-ONLY, F_unique 348/346/338/336 (L37→L40), gross F_clean recovered L40–37 371/338/346/348 (seat-361 cells, truncated=0 in that lane); controls recovered as labelled constructions, real inside/below controls; not run.
- R1b novel L36: PRICEABLE-ONLY only with definition label — 311 under the seat-361 row definition (union 471 − R0-overlap 160) vs 484 under the seat-363 wider family set, unreconciled; novel-controls and novel-subset gate UNSET, so no like-for-like control or subset-tail statement is quotable; not run.
- R2 L41–44: CLOSED empty-by-supply, F_unique=0 measured (supply closure, not a search null); R2 post-control rows UNSET — do not invert either.
- R3 L35: DEFERRED-BUDGET/BAND-CUT, F_unique=479 not control-beating (controls 388/393/477/476), deferred 465 frozen≤32 / 363 frozen≤35 / 452 tiled≤32 / 261 tiled≤35, searched 0, deferred ≠ closed; composition unpublished (365 partition governs rank/cut, 361 accounting governs tier novel/multiplicity) — Run C scope blocker, admitted-subset gate UNSET.
- R4 L34: DEFERRED, F_unique=490, qualifiers ≥143 floor (never an expect value), deferred qualifiers ≥142 frozen / ≥140 tiled, total deferred 489/487 under a hypothetical capped run; qualifier-subset gate UNSET; searched 0.
- R5 L33–29: DEFERRED-DEFAULT/NO-LANE, gross 499/517/522/543/558 and F_unique 499/508/522/543/558 (L33→L29), controls recovered labelled; R5-L29 subsumption split UNSET; searched 0.
- R6: UNSET all cells (never censused), EXCLUDED, no price — must not be quoted as 0, interpolated from R5, or admitted by silence; deferred = F_unique = UNSET.
- H1 hash lane: CLOSED as run, hits 0; per-cell counts recovered (new_real_total=2, L40 only; controls new=2 each; direct_offered=10; truncated 0).
- H2 hash lane: UNSET/unrun, decision-gated, owner line ABSENT (batch 59); no H2 price or null exists until a gate decision and a run.
- Tail: p=10 / p=11 owner lines ABSENT, batches 55–57 GATE-CLOSED-SKIP, prerequisites (A+R1 verdict + measured rate) both absent; p≥12 DEAD at family scale, not deferred, not re-spent.

Priceable ≠ run ≠ authorised for every row above. Removal splits
are recovered only under the seat-361 row definition (dedupe R1
35/0/0/0, R1b 47 + R0-overlap 160, subsumption conditional and
never netted); R0/R2/R5-L29 subsumption and control splits remain
UNSET. "Truncated=0 everywhere" is lane-false for seat 366
(capped, truncated=8790, union 426 a lower bound) and is quotable
only excluding 366, with the lane qualification travelling with
every reuse.

## Remaining UNSET / deferred (batch 53, carried unchanged by batch 59)

UNSET ≠ 0, ≠ closed, ≠ searched; deferred ≠ closed, searched = 0.
None of these cells is zero-filled, estimated, or upgraded here:

- R6 all cells — excluded, no price.
- R0/R1b-novel subset gate-passers, R3 admitted-subset gate, R4
  qualifier-subset gate, per-family gate cells — block subset and
  per-family tail pricing.
- R1b novel-controls + 311-vs-484 definition reconciliation —
  block unlabelled R1b quoting and any R1b-novel control claim.
- R3 composition evidence (365 rows unpublished) — blocks Run C
  scope declaration; owed: transcription from batch-37 CI log
  48933814407 or a counts-only CI re-run.
- D7 unique total, seat-211 uncapped cells — unrecoverable from
  the record; no total quoted, capped figures stay lower bounds.
- H2 cells — unrun, decision-gated.
- Batch-24/26 truncated caution groups — lane truncated=0 must not
  be asserted there until transcribed row by row.

Deferred rows stand exactly as ledgered in the tier lines above
(R3 465/363/452/261 by named band; R4 ≥143 floor with ≥142/≥140
deferred qualifiers and 489/487 capped totals; R5 all deferred;
R6 deferred UNSET). No subset null, neighbouring null, elapsed
batch, or re-quotation closes, demotes, or discounts any of them.

## Mirror residual + skip-N (trigger-gated, unchanged)

- **Mirror duplication / asymmetry channel:** `unrun`, mirror
  parameter NOT-FIRED, mirror image unarchived (batch 59 provenance
  carry: mirror PNG still open). Revival needs a sourced mirror
  parameter plus the archived mirror image; neither exists.
- **Skip-N test:** `deferred`, oracle cap 0, gate CLOSED, no
  author-sourced N. Trigger: an author-sourced N or a declared
  trigger; no N sweep meanwhile.
- Both rows' gate-closed skip is their correct terminal state until
  a trigger fires; it is not a deferred debt to be repaid by
  re-running them untriggered. Batch 59 counts 80 skipped seats
  (batches 46–49, 55–58), all late-run eligible-conditional, none
  eligible now.

## What would change this verdict (triggers only; none present)

1. A fired grey revival trigger (§ above) — author axis value with
   control-beating corroboration, or a pre-registered
   control-beating extraction.
2. An owner line moving exactly one gate (batch 59 draft): Gate A
   author ask, Gate B1 solver build, Gate B2 session, or H2 / tail
   p=10 / p=11 / Run C — each moves one gate only; B1 does not open
   B2, and no line authorises a run by itself beyond its gate.
3. A ruling reconciling R1b 311 vs 484, or a printed R1b
   novel-control overlap term.
4. Seat-365 row transcription from CI 48933814407 or a counts-only
   CI re-run publishing R3 composition (unblocks Run C scope
   declaration only).
5. Subset/per-family gate rows from a source that prints them; an
   authorised R6 census; row-by-row batch-24/26 truncated
   transcription.

Until one lands, v6 stands: grey demoted weak/near-dead, tiers
priceable-with-UNSET-cells, deferred unsearched, R1b label-only,
Run C scope blocked, truncated blanket excluding 366.

## What this verdict does not do

It authorises no run (Run A/B/C, H2, tail, mirror, skip-N), no
solver build, no author contact or ask (Gate A UNAPPROVED), no
weight movement (K 6.4 / P 5.5 / N 88.1, LR = 1), and no revival
or formal kill of grey-map beyond the demotion and triggers above.
Lanes are not summed here; no unique-candidate programme total is
quoted (D7 UNSET).

## Candidates checked / Hits

This seat: checked **0**, hits **0**, NOT SOLVED.

## Next step

None authorised by this seat. Coordinator: quote grey only as
demoted weak/near-dead with its two revival triggers, quote tiers
only with the one-line states above (R1b always definition-labelled,
R4 143 always as a floor, UNSET cells always named), and keep
mirror/skip-N trigger-gated. Any future movement requires a fired
trigger or a separate owner gate ruling, counted in its own batch.
