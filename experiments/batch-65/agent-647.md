# Agent 647 — Deferred R3/R4 states re-asserted (Batch 65, ROSTER7)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Re-assertion seat only: reading and arithmetic on published counts.
No search, no census, no local build/test, no candidate/fragment/
scalar constructed or oracle-checked, no author contact, no
shared-file edit, no commit. This file is the seat's only write.
Counts/hits only; no key material. **Priceable only: no run is
authorised** — not Run A/B/C, not any R3/R4 subset. Weights
K 6.4 / P 5.5 / N 88.1 verbatim; this seat is LR = 1.

Sources read: agent-588 (Batch 59 UNSET/deferred carry audit, the
immediate predecessor), agent-528 (Batch 53 R3/R4 re-assertion),
and the R3/R4 origin seats — agent-220 (tiers, D7 budget-overflow
rule), agent-319 (Run C R3/R4 pricing and deferred-remainder
reading rules), agent-365 (R3 admission/deferred), agent-366 (R4
admission/qualifiers), agent-369 (deferred-row ledger format),
agent-361 (tier table) — plus the batch-37, batch-53, batch-60,
batch-62 and batch-64 READMEs checked for a superseding artefact.
HEAD re-asserted `4c26da8`; cumulative 540 before this batch,
hits 0. **No artefact since agent-588 searches, closes, shrinks,
or re-measures any R3/R4 deferred row**: batch 60 carried
"deferred not closed searched 0" (seat 595), batch 62 was the
T2 paper-kill, batch 64 controls/provenance. Elapsed batches and
re-quotation are not sources.

**Re-asserted headline, unchanged: deferred is not closed,
searched is 0, and R4 qualifiers 143 is a floor, never an expect
value.**

## 1. Origin of the states (why "deferred" is a live state)

- Agent-220 D7: a tier pricing above its band is cut from the
  bottom of rank order, searched/deferred counts recorded per
  row, deferred reported as deferred — never placements silently
  cut to fit.
- Agent-319: R3 remainder is "deferred, not closed", count
  recorded; a subset null is explicitly partial, deferred
  fragments exactly as live after the run as before, their count
  in the verdict's first sentence. R4 admits only multiplicity
  ≥ 2 across independent families (D5) or a D4 control-excess
  flag; zero qualifiers would have been empty-as-result.
- Agent-365: deferred ≠ closed and deferred ≠ truncated.
  Deferred = admitted-to-census clean fragments above the band
  cap, unsearched; a subset null closes exactly the admitted
  fragments × p = 2..10, no wider.
- Agent-366: eligible-but-not-selected R4 qualifiers are deferred
  with count recorded, never closed; empty may only be declared
  at truncated = 0, and qualifiers found under a binding cap are
  a lower bound (`QUALIFIERS_LOWER_BOUND`).
- Agent-369: deferred is a live state, not a soft closure. A
  deferred fragment leaves the ledger only by being searched to
  completion, closed without search under a named rule
  (D1/D3/D6), or excluded under a named rule — never by a
  synthesis sentence, a null in another tier, elapsed batches,
  or omission from a table. `0`, `TBD`/UNSET and `NA` are three
  different values; estimated or "expected" numbers are forbidden
  in count cells.

None of those origin rules has been superseded, and none of the
ledger exits they name has occurred for R3/R4.

## 2. R3 (L = 35) — deferred rows re-asserted

F_unique = 479 (batch-37 census, CI 48933814407; seat-361 lane
truncated = 0, so 479 is a measured count, not a lower bound).
Controls 388/393/477/476 in published sequence — real is not
control-beating. Four band variants, four different scopes:

| Row | Cap F | Admitted (unsearched) | Deferred | Status |
|---|---:|---:|---:|---|
| R3 frozen ≤32 | 14 | 14 | **465** | Deferred, unsearched |
| R3 frozen ≤35 | 116 | 116 | **363** | Deferred, unsearched |
| R3 tiled ≤32 | 27 | 27 | **452** | Deferred, unsearched |
| R3 tiled ≤35 | 218 | 218 | **261** | Deferred, unsearched |

Each row sums to 479. "465 frozen / 261 tiled" are different
bands, not one scope at two prices. Tiled rows are conditional
prices only (negation tiling re-frozen **and** re-proven, declared
before any build); the operative carried pair is frozen, and no
hybrid frozen/tiled scope is permitted. Whole-union R3 was never
inside any band and still is not.

State per row: remainder `DEFERRED-BUDGET`, reason `BAND-CUT`;
admitted subset at most `ADMITTED-UNSEARCHED` inside a declared
future scope — today nothing is in a live run scope.
**Searched 0, partially searched 0, closed-no-search 0** for every
variant; admitted-unsearched + deferred = 479. Gate placements
(prefix p ∈ {0,1}, checksum-tail) are separate rows, not in these
counts; the R3 admitted-subset gate cells remain UNSET (seats
525/588), so no subset tail price is quotable. Subsumption is not
netted; longer-fragment (Run A/B) nulls close nothing at L35.

Composition blocker carried (seats 527/588 §4): definition
settled — seat-365 four-family partition governs R3
rank/cut/composition, seat-361 three-path accounting governs
tier-table novel/multiplicity, R3 multiplicity including scan is
a rank tiebreak, not D5 corroboration — but the composition is
unpublished and the partition effect unquantifiable from the
record. This remains a **Run C scope blocker**: no Run C scope
may be declared while it stands, and any Run C brief must carry
the blocker in the same sentence as the admitted/deferred counts.
Still owed: (a) transcription of the 365 rows from CI
48933814407, or (b) a counts-only CI re-run. Neither exists at
HEAD; naming the blocker does not cure it.

## 3. R4 (L = 34) — 143 is a floor, never an expect value

F_unique = 490 (seat-361 lane, truncated = 0). Qualifiers
**≥ 143**, verdict label `QUALIFIERS_LOWER_BOUND`, every qualifier
admitted by one route only: the D4 control-excess flag on the
`post_text_token` family row. Multiplicity ≥ 2 across independent
families measured **0** — a measured zero, not UNSET. A D4 flag
promotes a row, not a fragment; nothing ranks the ≥143 against
each other (multiplicity uniformly 1). Empty-as-result was not
invoked and does not apply: it was pre-registered for
qualifiers = 0, and the measured outcome is the opposite branch.
R4 must not be retroactively treated as "effectively empty", and
D4/D5 admission must not be loosened post hoc to manufacture a
different qualifier set.

| Quantity | Value |
|---|---|
| F_unique | 490 |
| Qualifiers | **≥143 — a floor (lower bound)** |
| Multiplicity ≥2 route | 0 (measured) |
| Band cap ≤35 total exponent | frozen admits 1, tiled admits 3 |
| Deferred qualifiers beyond cap | ≥142 frozen / ≥140 tiled (`DEFERRED-BUDGET`, `BAND-CUT`) |
| Non-qualifying remainder | ≤347 (`DEFERRED-INADMISSIBLE`; exactly 347 iff qualifiers are exactly 143) |
| Total deferred, hypothetical capped run | 489 frozen (490−1) / 487 tiled (490−3) — capped-run accounting only, no run authorised |
| Searched / closed | searched 0, closed-no-search 0 |

The split between the two deferred classes moves with the true
qualifier count; the capped-run total does not. The R4
qualifier-subset gate cells remain UNSET (seats 525/588).

**Why 143 is a floor and can never be an expect value:**

- The qualifier count comes from the seat-366 lane, which was
  capped: truncated = 8790, its union 426 a lower bound (seat
  524, carried in agent-588 §5). "Truncated = 0 everywhere" is
  lane-false for seat 366 and quotable only excluding it; the
  seat-361 census cells carry truncated = 0 in their own lane,
  and that qualification must travel with every reuse. The
  floor is therefore grounded, not a label tension to be
  resolved by repetition: 143 is the count found under the cap,
  and the true qualifier count may be higher.
- An `--expect-*` value is an exact census assertion. A lower
  bound cannot support one: freezing 143 as an expect value
  would assert qualifiers = 143 exactly, which the record does
  not establish, and would make any honest re-census that finds
  more qualifiers fail — or tempt adjusting the expect count on
  the owner PC to make a run start, which is forbidden
  (agents 319/365/369). The same bar covers every corollary:
  deferred qualifiers ≥142/≥140, non-qualifiers ≤347, qualifier
  share ≥143/490 ≈ 29% stay inequalities, never exact, never
  expect values, and no exact closure fraction may be computed
  from them.
- 143 is likewise never upgraded to an exact count by
  re-quotation across batches 37 → 45 → 53 → 59 → 65. Each
  re-assertion, this one included, carries the inequality; it
  adds no measurement.

## 4. Reading rules, re-asserted

- A future subset null closes exactly the admitted fragments at
  exactly the searched placements (R3 p = 2..10; R4 p = 2..11),
  with the deferred count for the declared variant in the
  verdict's first sentence. A subset null reported without it is
  a misreport.
- A null elsewhere — Run A, Run B tiers, the other of R3/R4,
  hash lanes — closes, demotes, and discounts nothing here.
  Longer-fragment nulls do not close shorter fragments; that
  residue is precisely this deferred ledger.
- Non-triggers, unchanged: a neighbouring null, a gate pass
  (D3: expected, not signal), control excess alone outside R4
  admission, within-family multiplicity, theme-level author
  statements or K/P/N movement, elapsed batches, silence.
  Deferring Run C indefinitely is a legitimate
  `DEFERRED-DECISION`/`OWNER-DEFER` state with counts recorded,
  not a gap.
- Controls are denominators, never searched/admitted/deferred;
  their cells are `NA`, not 0. R5 remains deferred/excluded as
  carried; R6 deferred remains UNSET (= F_unique, never
  censused), excluded, not 0 (agent-588 §§1/3).
- R3/R4 deferred must not be merged into Run A counts (R0 frozen
  L36 F = 169, p = 2..9, NOT STARTED as carried) or summed into
  a programme-wide "total deferred" without the gross→unique
  bridge and overlap accounting. No such total is quoted here,
  because none is licensed by the record (D7 unique total
  remains UNRECOVERABLE, seats 521/588).
- An incomplete, aborted, or census-mismatched run produces no
  verdict; searched counts from one are provisional bookkeeping.

## 5. What would change this carry (none present at HEAD `4c26da8`)

1. An artefact stating the exact R4 qualifier count (uncapped
   counts-only CI enumeration of the seat-366 lane, or row
   transcription that settles it), with route split
   (multiplicity 0 / D4 count) and per-class deferred counts.
   Only then could an R4 `--expect-*` even be discussed — and
   it would freeze the exact count, never 143.
2. Seat-365 row transcription from CI 48933814407 or a
   counts-only CI re-run publishing R3 composition (unblocks
   Run C scope declaration only; authorises no run by itself).
3. R3 admitted-subset / R4 qualifier-subset gate rows from a
   source that prints them.
4. A declared, owner-approved run scope (sequencing, solver
   proof, benchmark, band variant, placements in/out, caps) —
   a decision, not a seat action; or a recorded closure exit
   under D1/D3/D6 with named sub-counts.
5. A genuinely new fragment source supplying measured
   multiplicity ≥ 2 or a D4 flag with denominators (reopening
   trigger for the ≤347; tiling alone is not one — it raises
   the cap, not the admission).

Until one of those lands, the carry is exactly as re-asserted
above, identical to agent-588 §3 and agent-528: **deferred is
not closed; searched 0; R3 deferred 465 frozen ≤32 / 363 frozen
≤35 / 452 tiled ≤32 / 261 tiled ≤35; R4 qualifiers ≥143, a
floor, never an expect value; deferred qualifiers ≥142 frozen /
≥140 tiled; capped-run total deferred 489/487; Run C scope
blocked on R3 composition; priceable only; no run authorised.**

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
