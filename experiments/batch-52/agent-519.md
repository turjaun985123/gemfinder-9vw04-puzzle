# Seat 519 — Count discrepancies D2–D8/D10: disposition audit

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Bookkeeping audit
only, on published counts: seat 438 (D-list, seats 1–430), seat 437
(negative ledger v5), batch-45 README, batch-50 README (with seats
492/494/497 as quoted there), and batch-51 README for currency
(cumulative 470, candidates 0). No enumeration, no oracle query, no
local build/test/grind, no shared file edited, no commit from this
seat. **Nothing below is resolved by this seat** — each item is
classified as corrected, carried named, or ruling/evidence owed,
exactly as the record stands.

## Headline

Of the original ten discrepancies: **D1 corrected** (seat 436,
batch 44: batch-29 headline 38,930, 808 point checks separate lane)
and **D9 fixed** (root README stale count, batch 44) — both outside
this seat's scope, confirmed closed so they are not re-carried.
**D2–D8 and D10: none corrected, all eight carried named** through
batch 45 ("Discrepancies D2-D8/D10 carried, D1 corrected") and
batch 50 (seat 492: "D2-D8 and D10 are carried named and
unresolved… Batches 44-45 publish no correction to D2-D8/D10");
batch 51 publishes no correction either. Only **one** of the eight
(D10) is closable by coordinator bookkeeping alone. Two further
items sometimes conflated with this list — the seat-259 weights
fold and the token-fork booking convention — are **separate**,
not D-items, and both need an explicit ruling (§3).

Gross context, unchanged: 660,133 gross oracle-lane checks
(337,826 known-split real incl. D2/D4 caveats, 90,930 known-split
control, 231,377 unsplit), no unique total (D7), hits 0.

## 1. Per-discrepancy disposition

| ID | Discrepancy (as named, seat 438) | Current disposition | Closable by |
|---|---|---|---|
| D2 | Seat 074 checked 486 > generated 460; controls disputed inside a line counted in Round-1 "real" | **Carried named, uncorrected.** 437/492 repeat verbatim; quoting 275,629 / 337,826 as pure real remains barred | Evidence recovery (source/CI-log recount), not bookkeeping, not owner ruling |
| D3 | Batch 26 ≤328 offers vs 324 checked, ≤4 gap unexplained | **Carried named, uncorrected.** Row stays `conditional`; exact quotation barred until gap explained (437/492) | Evidence recovery (source recount), not bookkeeping |
| D4 | Batch-16 split approximate (~20,429 / ~17,136); known-split totals inherit ~ | **Carried named, uncorrected.** Both known-split totals quoted with approximation (437/492) | Evidence recovery (exact split recount); bookkeeping can only keep the ~ |
| D5 | Lane-definition shifts: Round 1 excludes 5,320 shuffled controls from headline; later split batches include controls in gross; unsplit batches mix unknown; batches 38–43 add zero-oracle + relation-lane presentation | **Carried named; heterogeneity permanent.** 660,133 is a workload sum under shifting definitions, not one quantity (438, 437) | Coordinator bookkeeping **convention** (quoting rule) dispositions it; no ruling can make the sum one quantity |
| D6 | Truncation refrain lane-false: truncated not stated (≠0) for batches 24/26 oracle lanes; seat-211 census expansion capped (lower bounds) | **Carried named, uncorrected.** Those rows stay `conditional`; truncated=0 quotable only lane-qualified (batch-37 census, CI 48933814407) (437 §4, 492) | Evidence recovery, or permanent conditional carry; bookkeeping must not retro-set 0 |
| D7 | Cross-seat/cross-batch overlap unquantified (only seat 093's 258 exclusions + fragment unions mechanical); unique total unknown, bounds ≤660,133, conditional floor 229,225 (seat 079) | **Carried named, frozen.** Zero oracle checks since seat 370, so no new overlap information; permanent unique-total blocker (438, 437, 492) | Authorised counts-only CI hash-set union across seats — a computation, not bookkeeping and not a ruling |
| D8 | Relation-lane evidence tiers differ: seats 371 (24,588) + 416 (237,684) control relations CI-asserted/pinned; seats 414 (8) + 415 (49,164) design counts only; gross 311,444 = designed-plus-asserted pair×cell workload, unique cells 8,196/pair | **Carried named, uncorrected.** Batch-42 pinned lines cover real box + seat 416 only; 414/415 exact-count CI execution unevidenced in README (438 §3/§5) | Bookkeeping dispositions quoting (tiers separately, never unique, never into gross); evidence tier itself closes only via CI-log check |
| D10 | Cumulative-count phrase missing in batch 08/09/10 READMEs (only three); census unaffected (430/430 exact at batch 44) | **Carried named, cosmetic.** Exception list explicit in seat 438's script, not silent | **Coordinator bookkeeping alone** — add phrase or record explicit exception in a shared edit; no owner ruling owed |

## 2. What "carried named" obliges, per class

- **Evidence-owed (D2, D3, D4, D6, D8-tier):** the coordinator
  cannot close these by editing prose. Each needs a maintenance
  seat recovering the original count from source records or CI
  logs (the seat-444 H1 recovery in batch 45 is the precedent
  that this sometimes works). Until then the caveat travels with
  every quotation: D2/D4 inside the split totals, D3 as ≤/gap,
  D6 as truncated-unstated, D8 as tier-separated. If recovery
  proves impossible, *then* an owner ruling is owed — accept
  permanent caveat vs restate the headline — but that ruling is
  not yet owed and must not be pre-empted by smoothing.
- **Convention-dispositioned (D5, D8-quoting):** closable as
  bookkeeping only in the sense that the quoting rules already
  in seat 438 §6 / seat 437 §0 fully contain them. The underlying
  facts (three lane definitions; two evidence tiers) do not
  disappear; dropping the D-labels without keeping the rules
  would be silent resolution and is barred.
- **Computation-owed (D7):** no ruling, edit, or further ledger
  batch can produce a unique total. Only the counts-only
  hash-set union in CI seat 374/438 named can retire D7, and
  authorising that run is a coordinator/owner scheduling
  decision, separate from this audit.
- **Bookkeeping-closable (D10):** the sole item the coordinator
  can close unilaterally, in a shared-file edit this seat is
  barred from making. Recommended, lowest priority; census is
  already exact without it.

No item in D2–D8/D10 currently requires an owner ruling *to
remain carried*; rulings become owed only at the decision points
named above (failed evidence recovery, D7 run authorisation).

## 3. Separate items — not D-discrepancies, do not fold in

- **Seat-259 weights fold:** operative K 6.4 / P 5.5 / N 88.1;
  seat 259's unapplied P-STRAINED conditional fold would give
  5.6 / 3.4 / 91.0 (Δ −0.8/−2.1/+2.9). Carried by name,
  unresolved (437 §0.6; 492; 494: "Any correction must be its
  own bookkeeping line, applied to the baseline before — not
  inside — any future evidence delta"). This is a judgement
  baseline decision: **explicit ruling owed** (apply, retire, or
  carry permanently) before any future evidence delta is booked
  against it. It is not a count discrepancy and closing D-items
  does not touch it, or vice versa.
- **Token-fork booking convention:** "booking-convention ruling
  owed before booking any token-fork answer" (497); still owed
  at batch 51 (seat 506: "token-fork booking convention still
  owed", trigger NOT FIRED). **Owner/coordinator ruling owed**
  before any token-fork author answer can be booked; not a
  count discrepancy, and no D-item closure substitutes for it.

## Candidates checked / Hits

This seat: checked **0**, hits **0**. Programme cumulative 470
(batch 51), gross 660,133 oracle-lane workload, no unique total,
NOT SOLVED.

## Verdict

D1 corrected, D9 fixed; **D2–D8/D10 all carried named, none
corrected, none silently resolved here.** Disposition split:
D10 coordinator-bookkeeping-closable; D5 and D8-quoting
contained by existing quoting conventions; D2/D3/D4/D6 and the
D8 evidence tier await source/CI-log recovery (owner ruling
only if recovery fails); D7 awaits an authorised CI hash-set
union and blocks any unique total meanwhile. Seat-259 fold and
token-fork convention stand separate, each with its own ruling
owed. Coordinator next actions, in order: (1) optional D10
shared edit; (2) schedule evidence-recovery maintenance for
D2/D3/D4/D6/D8-tier or explicitly accept permanent carry;
(3) rule on seat-259 baseline and token-fork convention before
either is needed; (4) keep D-labels attached to every quotation
until each item's named closer actually happens.
