# Agent 219 — Fragment dedupe/overlap across census groups: distinct vs gross, overlap matrices (counts only)

Seat 219, batch 22. Sources: agent-192 (ledger: cross-seat overlap
declared but unquantified, no unique total may be quoted),
agent-196 + `tools/ci/check_196_synth.py` (the reconstructable
36-char census and its measured CI counts, batch-20 README).
Script: `tools/ci/check_219_dedupe.py`, cap 20,000 distinct census
objects, counts only, no string printed, not run locally — CI is
the judge, coordinator wires it. Oracle-checked: 0. Hits: 0.

## Question

Seat 196 measured distinct census objects and distinct
Base58-clean fragments `F` (real: tier 1 624/50, tier 2 122/16,
tier-1+2 headline 746/66, grand union 1586/169, truncated 0), but
discarded multiplicity: how many gross offers stand behind those
distinct counts, which subsources actually contribute novel
fragments, and where the overlaps sit (batch-13 extracts vs
batch-14 frames, tier vs tier, real vs controls, seat vs seat).
Without that, any per-seat `F` sum quoted downstream silently
re-imports the double-counting agent-192 flagged in the oracle
ledger, one level down.

## Design

**Objects.** Exactly seat 196's census objects, reconstructed by
reusing its own machinery, not re-derived: tier 1 = batch-13 seats
121–129 declared 36-char extracts, captured by running each seat's
`main()` with seat 196's capture stub (same E2 literal-frame
classification rule); tier 2 = batch-14 canonical repaired frames
`middle[:6]+9vwo4+middle+9vwo4` over seats 131–136/139 middles via
seat 196's adapters; tier 3 = seat 132 head-rule and seat 134
placement extensions. The one deliberate difference from seat 196:
per-object offer multiplicity is kept (seat 196 kept only distinct
sets plus offer totals), which is what makes gross-vs-distinct
measurable. Sources real / control_M / control_G / control_N /
control_shuffled are never merged.

**Identity.** The 36-char string itself. At fixed length 36,
distinct Base58 strings are distinct fragment values, so distinct
clean count is exactly the union-MITM fragment count `F`, and a
duplicate clean offer adds no search measure at any placement.
Dedupe at string level is therefore the complete dedupe for the
fragment lane; placement multiplicity (8) is separate and
unaffected.

**Reported, counts only:**

1. Per subsource (18: 9 batch-13 seats, 7 batch-14 canonical
   seats, 2 tier-3 extensions) × source: gross offers, distinct
   generated, distinct admitted under the cap, gross clean offers,
   distinct `F_clean`, dropped middles, and novel distinct /
   novel `F_clean` contribution in declared subsource order
   (novel sums are asserted to equal the grand-union distinct /
   `F` per source).
2. Tier unions (1, 2, 3, 1+2, grand) per source, and tier × tier
   overlap matrices per source, for distinct and for `F_clean`.
3. Source × source overlap matrices (tier-1+2 and grand, distinct
   and `F_clean`): the real-vs-control attribution check, reported
   as a matrix, never pooled into a merged total.
4. Full subsource × subsource overlap matrix for the real source
   (distinct and `F_clean`); the batch-13 rows × batch-14 columns
   block is the cross-batch fragment overlap, diagonal = subsource
   distinct.
5. Grand-union gross vs distinct per source (all objects and
   clean subset): gross offers over admitted objects, distinct,
   duplicate excess = gross − distinct, and the multiplicity
   histogram (distinct objects offered 1 / 2 / 3 / 4 / 5+ times,
   summed across subsources within a source).
6. E2 literal frames per source: gross, distinct, `F_clean`
   (0 by construction — literal token contains `0`), and
   string-level overlap with the admitted census, so the exclusion
   is measured rather than assumed disjoint.

**Cap.** 20,000 distinct objects total (real + controls), admitted
in seat 196's pre-declared order (tier, source, subsource,
first-seen generation order); beyond-cap distinct objects are
counted as `truncated` and printed, and every distinct/overlap
figure is over admitted objects, with generated counts alongside.

**Regression anchors.** After printing all counts, the script
asserts seat 196's measured real figures (624/50, 122/16, 746/66,
1586/169) and `truncated = 0`. A red CI here means reconstruction
drifted from seat 196; the printed counts are the evidence to
diagnose from, not a new result.

## Scope boundary (what this does not measure)

Overlap is only defined where a common census object exists.
Agent-192's declared oracle-lane overlaps (seat 153's 900 offers
vs seat 151, seat 155 vs seat 134, seat 157 vs seat 074, batch 14
repeating batches 11–13 canonical frames as hashed candidates,
seat 131 seeded with seat 092 scalars) are overlaps of derived
scalars under named lanes — a different object type, with lane
choice part of the identity — and Round 1 candidates are not
36-char census objects at all. This script measures none of that,
and no unique-candidate total for the oracle ledger may be
inferred from it; agent-192's "gross checks performed, unique
unknown" stands for those lanes. What it closes is the same
question inside the fragment census, where identity is exact.

## Pre-registered reading, fixed before any count exists

- Already implied by seat 196's arithmetic and now verified
  directly, not by subtraction: real tier-1 ∩ tier-2 overlap should
  be 0 distinct and 0 clean (624+122=746, 50+16=66). A nonzero
  matrix entry with anchors still green is impossible; a nonzero
  entry with anchors red means reconstruction drift, full stop.
- `duplicate_excess > 0` (expected, magnitude unknown) quantifies
  how much any per-seat or per-tier gross/`F` sum overstates the
  MITM input; the only quotable fragment counts remain distinct
  `F` per scope (66 headline / 169 grand, real). Gross figures are
  workload, exactly as in agent-192's ledger discipline.
- A subsource with `novel_F_clean = 0` adds no fragment to the
  union search; its value is closure of its declared configs only.
  Novel contribution is order-dependent by construction (declared
  order), so it ranks marginal contribution in that order, not
  intrinsic worth; the subsource matrix is the order-free record.
- Real ∩ control clean overlap > 0 would not invalidate any real
  fragment (the MITM is a direct search, seat 196's reading) and
  must not be subtracted from `F`; it is attribution context only,
  the same status controls have throughout the programme.
- `truncated > 0` would demote every distinct/overlap figure to
  "admitted subset only" and break the anchor assertions; expected
  0 at seat 196's measured scale, printed either way.
- Nothing here is signal about the key: dedupe arithmetic over
  declared extracts, oracle-checked 0, hits 0 by construction.

## Candidates checked / Hits

Oracle-checked: **0**. Census objects: counted by the script in CI
under the 20,000 cap, `truncated` printed. Hits: **0**.

## Next step

Coordinator: wire `check_219_dedupe.py` into batch-22 CI and report
the gross-vs-distinct lines, novel-`F_clean` per subsource, the
tier and source matrices, and the anchor verdict verbatim. Then
quote fragment counts only as distinct `F` (66 / 169 real); any
future census extension (e.g. 40-char extracts) should report
novel-`F` against this census's admitted set before its fragments
are added to a union run, so the union never pays twice for the
same string.
