# Agent 643 — R3 composition tension (361 vs 365 scan families)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Artefact-reading
seat only (ROSTER7 Batch 65, LEDGER): no local build/test/grind/
enumeration, no candidate/fragment/scalar constructed or
oracle-checked, no author contact, no shared-file edit, no commit
from this seat. This file is the seat's only write. Counts/hits
only; no key material.

Sources read: `experiments/batch-53/agent-527.md` (primary),
`experiments/batch-59/agent-588.md` §4 (carry audit), the two
artefacts they trace — `experiments/batch-37/agent-361.md`,
`agent-365.md` and batch-37 README (CI 48933814407 GREEN) — plus
`experiments/batch-53/README.md` (coordinator declaration),
`experiments/batch-59/agent-584.md` (Run C / Batch 57 gate), and
a grep of batches 59/60/62/64 for any closing artefact. HEAD
`4c26da8`, cumulative 540 at Batch 64 close, hits 0.

## Verdict: CARRIED as Run C scope blocker for late-run Batch 57

**Settled in definition, still open in evidence — carried
unchanged.** No artefact since seat 527 / seat 588 supplies the
missing composition rows: Batch 60 restates the blocker verbatim
(seats 591/595/596/597/598/599/600), and batches 62 and 64 do not
mention R3 composition at all. Elapsed batches and re-quotation
are not sources (seat 588). Batch 57 (Run C, seats 561–570)
remains GATE-CLOSED-SKIP, late-run eligible only if its gate opens
by name (seat 584); if it ever runs late, this blocker travels
with it and no Run C scope may be declared while it stands.

## Tracing both numbers (361 and 365 are seats, not counts)

The two artefacts do not offer competing R3 admitted subsets.
They are differently-scoped partitions of the same generation
fact — seats 121–129 sit inside seat-211's capture — so the union
is identical either way and **no count moves**:

- **Seat 361 (tier-table accounting): scan is a non-additive
  sub-row of grey.** `grey_exact` already contains the scan group
  (cross/scan/mask capture); scan-semantics is printed as
  `subrow …_nonadditive`, inside grey, never independent, and D5
  multiplicity runs over 3 independent paths (grey, post_token,
  mirror_dihedral). Seat 361 explicitly does not admit any R3
  subset; its `r3_subset` row is count-only, with no rank order
  and no composition. Using 361's partition as a rank order would
  wrongly rank a scan-only fragment inside grey (first) — no
  artefact does this.
- **Seat 365 (R3 admission): scan is a disjoint family.** Grey =
  cross seats 101–120 + mask seats 131–136/139; scan = seats
  121–129 carved out as its own family, captured once, labelled
  scan, never double-counted. Family prior grey > post_token >
  scan > mirror; multiplicity counted across the four families.
  This is the only artefact that ranks fragments and cuts an
  admitted set, and seat 447's Run C brief prices R3 under this
  rank order.

The tension is therefore purely attribution inside the cut: under
365 a fragment produced by both grey (cross/mask) and scan has
multiplicity ≥2 and best-family grey; under 361's accounting that
same fragment is one grey path, multiplicity contribution 1.

Counts unchanged under either partition: R3 L35 `F_unique = 479`,
controls 388/393/477/476 (real not control-beating), frozen ≤32
14 admitted / 465 deferred, tiled ≤35 218 / 261, truncated=0 in
that lane (batch-37 README; carried by seats 441/447/527/588).
Deferred ≠ closed; searched = 0.

## What is already closed, and what is still owed

Seat 527 listed three closing items: (a) transcription, (b)
counts-only CI re-run, (c) coordinator declaration. One of the
three is done and must not be re-owed:

- **(c) DONE.** The Batch 53 README records the declaration
  verbatim: the 365 four-family partition (scan disjoint) governs
  R3 rank/cut/composition; the 361 three-path accounting (scan
  sub-row of grey) governs tier-table novel/multiplicity; R3
  multiplicity including scan is a rank tiebreak, not D5
  independent corroboration. Seat 588 §4 confirms this reading.
  The D5 wording question is therefore reconciled on record, not
  merely inferred.
- **(a)/(b) STILL OWED — either one closes the evidence leg.**
  (a) Transcription of the `check_365_r3.py` rows from batch-37
  CI 48933814407 — `family_row`, overlap matrix, `novel`,
  `multiplicity_hist`, `d4`, and `admission`/`cut`/`sensitivity`
  lines for all four bands (seat 365 §4 list) — into the batch
  record verbatim, confirming `F_unique=479`, truncated=0; or
  (b) if those log rows are not retrievable, one counts-only CI
  re-run of `check_365_r3.py` at a named commit (coordinator
  wires it; this seat runs nothing locally), same transcription,
  any count drift reported as a supersession line, never edited
  into the 479 line. The script still exists in-tree
  (`tools/ci/check_365_r3.py`); its output rows do not.

Until (a) or (b) lands: the admitted subsets (14 / 116 / 27 / 218
by band) are priced but not identified in the published record,
their family/multiplicity composition cannot be quoted, no
`--expect-*` composition counts can be asserted from artefacts
alone, and the partition effect is unquantifiable — the grey∩scan
clean overlap at L35 is unpublished, so claiming "composition
unaffected" would be as unsupported as claiming it changes.

## Consequence for late-run Batch 57 (Run C)

This blocker is one named prerequisite among several, not the
only gate: seat 584 also requires an owner line naming exact
scope (R3-subset and R4 as separate decisions), an A+R1 verdict
on record, and a measured rate (G9 benchmark) — all still absent.
Closing (a)/(b) unblocks Run C *scope declaration* only; it
authorises no run by itself. The only alternative route on record
(seat 584) is a scope that excludes the unsettled part; that
route is not adopted by this seat. Otherwise, any Run C brief —
including a late-run Batch 57 brief — must carry "R3 subset
priced, composition unpublished — scope blocker" in the same
sentence as the admitted/deferred counts (14/465 frozen ≤32,
218/261 tiled ≤35).

None of this touches pricing, deferred counts, or closure-scope
arithmetic (seats 441/447 stand verbatim: a subset null closes
exactly the admitted fragments, with the deferred count in the
first sentence).

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. Counts unchanged:
R3 `F_unique = 479` (controls 388/393/477/476), 14/465 frozen
≤32, 218/261 tiled ≤35, truncated=0 in the 365 lane. No run
authorised by this seat.

## Next step (exact)

Coordinator: obtain evidence (a) or (b) above before any Run C
scope is declared — declaration (c) is already on record in the
Batch 53 README and is not owed again. Until then carry the
blocker beside the 14/465 and 218/261 lines, including in any
late-run Batch 57 material. Owner: no action from this seat.
