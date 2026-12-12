# Agent 649 — Tier-table v7: gross vs unique, deferred + triggers, UNSET named (Batch 65)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Ledger/template only: no search, census, local build/test/run,
author contact, shared-file edit, or commit. This file is the
seat's only write. Counts/labels only; no fragment/key material.
No run is authorised by this table.

Sources read: agent-369 (ledger format: states §1, reason codes
§2, cell semantics §3, identities §4, reopening triggers §5,
null boundaries §6, validation §7), agent-588 (UNSET/deferred
carry audit, CARRY-UNCHANGED, PRICEABLE-WITH-UNSET-CELLS),
agent-529 (tier-table v6), batch-53 README (coordinator
reconciliation: seats 522–528 recoveries superseding v6 UNSETs
in part). Batch-65 siblings 641–648 deliberately **not read**:
every cell they could change is a named coordinator-fill slot
(§6), carried value shown, never assumed upgraded. Weights
K 6.4 / P 5.5 / N 88.1 verbatim (588); this seat is LR = 1.

**Verdict carried, not re-decided: PRICEABLE-WITH-UNSET-CELLS**
(588, restating Batch 53). v7 = v6 gross-vs-unique table updated
with the Batch 53 recoveries 588 confirmed, deferred rows in
369 format with reopening triggers, and every remaining UNSET
cell named with its pricing impact. Coordinator fills §6 from
641–648 artefacts (or records CARRY-UNCHANGED per slot); seat
650 synthesis quotes only the filled version.

## 0. Quoting rules (369, binding on the filled v7)

1. **F_unique prices; gross prices nothing.** Gross never summed
   as unique; lanes/tiers never summed across (369 §4.3–4.5).
   Per-row F_unique does not sum to a union where families
   overlap; no programme unique total exists (D7 total
   UNRECOVERABLE, 588 §1).
2. **`0` / `UNSET` (=369 `TBD`) / `NA` are three values** (369
   §3.1). Measured zero ≠ not-yet-measured ≠ not-applicable.
   Blank/`—`/`?`/estimate/scenario number in a count cell is
   forbidden. UNSET ≠ 0, ≠ closed, ≠ searched.
3. **Deferred ≠ closed ≠ unranked ≠ empty ≠ excluded** (369 §1).
   Every deferred row carries count + reason code (369 §2) +
   named reopening trigger (369 §5) or it is not a ledger row.
4. **Truncated > 0 or unstated ⇒ lower bound, no closure**
   (369 D2). "truncated = 0" is quotable only lane-qualified:
   seat-361 census lane; **lane-false for seat 366** (capped,
   truncated = 8790, union 426 is a lower bound, 588 §5);
   batch-24/26 oracle lanes unstated = UNSET, not 0.
5. **Controls never searched** (`NA` in searched/deferred,
   369 §4.6); control counts are D4 denominators only, and the
   two labelled constructions (588) are never pooled.
6. **A trigger alone spends nothing** (369 §5): reopening =
   trigger evidence **plus** declared decision (scope, counts,
   band/hour cap, solver variant). Non-triggers, every row:
   null in another tier/run; gate pass (D3); control excess
   alone outside R4 admission (D4); single-family multiplicity
   (D5); theme/weight movement; elapsed batches; re-quotation;
   omission from a table.
7. **Run A/B/C are separate ledgers**, never one summed ledger
   (369 §4.5). Run A unchanged: L = 36, F = 169, p = 2..9,
   UNRUN-FROZEN — not a deferred remainder, never merged into
   Run B/C deferred totals.

## 1. Tier table v7 — gross vs unique (carried values)

Gross = distinct F_clean before cross-row dedupe (seat-361
cells, truncated = 0 in that lane, recovered Batch 53/522,
confirmed 588). `derived` = arithmetic on published counts,
labelled, never quoted as measured. `fill:` = §6 slot.

| Tier / L | Gross F_clean | F_unique (real) | Removal split | Truncated | State (369 §1) |
|---|---:|---:|---|---|---|
| R0 L36 Run A frozen | 330 derived (169+161) | **169** | dedupe excess 161 | 0 measured (361 lane) | `UNRUN-FROZEN`, searched 0 |
| R1 L40 | 371 | **336** | dedupe 35 | 0 (361 lane) | admitted-unsearched, deferred 0 |
| R1 L39 | 338 | **338** | dedupe 0 | 0 (361 lane) | admitted-unsearched, deferred 0 |
| R1 L38 | 346 | **346** | dedupe 0 | 0 (361 lane) | admitted-unsearched, deferred 0 |
| R1 L37 | 348 | **348** | dedupe 0 | 0 (361 lane) | admitted-unsearched, deferred 0 |
| R1b L36 novel | union 471† | **311** novel† | dedupe 47 + R0-overlap 160 | 0 (361 lane) | admitted-unsearched, deferred 0 |
| R2 L41–44 | 0 by supply | **0 measured** | subsumption split UNSET | 0 measured | `CLOSED-NO-SEARCH`/empty-by-supply |
| R3 L35 | 479 | **479** | — (gross = unique) | 0 (361 lane) | `DEFERRED-BUDGET` (§2) |
| R4 L34 | 490 | **490** | — (gross = unique) | 0 (361 lane); 366 lane 8790‡ | `DEFERRED-INADMISSIBLE` (§2) |
| R5 L33 | 499 | **499** | dedupe 0 derived | 0 blanket¶ | `DEFERRED-DEFAULT` |
| R5 L32 | 517 | **508** | dedupe 9 derived | 0 blanket¶ | `DEFERRED-DEFAULT` |
| R5 L31 | 522 | **522** | dedupe 0 derived | 0 blanket¶ | `DEFERRED-DEFAULT` |
| R5 L30 | 543 | **543** | dedupe 0 derived | 0 blanket¶ | `DEFERRED-DEFAULT` |
| R5 L29 | 558 | **558** | dedupe 0 derived | 0 blanket¶; subsumption UNSET | `DEFERRED-DEFAULT` |
| R6 L24–28 | **UNSET** | **UNSET** | UNSET | **UNSET** (never censused) | `EXCLUDED`, deferred = F_unique = UNSET |
| Hash H1 | per-cell UNSET | UNSET | UNSET | UNSET | closed-searched-null (sunk), counts `FIELD-MISSING` |
| Hash H2 | UNSET | UNSET | UNSET | UNSET | `DEFERRED-DECISION`, unrun |

† R1b label-or-don't-quote (588 §2): **311** = seat-361 row
definition (471 − 160; equiv. 518 − 47 − 160), quotable only
with that label. **484** = seat-363 wider family set
(662 − 18 − 160), a different set, not a correction; the two
are unreconciled, never averaged. 363-construction controls
quotable only inside that construction. Coordinator slot:
`fill:R1b-ruling` (§6, seat 642).
‡ Seat-366 qualifier lane capped: truncated = 8790, union 426
lower bound (588 §5). The 361-lane R4 cells above stay
quotable lane-qualified; the qualification travels with reuse.
¶ R5 truncated = 0 is the batch-37 blanket (via 529), not
per-length published cells; quote as measured-blanket.

Identities checkable on carried values (369 §4): 471−160=311;
371−35=336; R3/R4 gross = unique; admitted + deferred =
F_unique per §2 band. Gross→unique bridge (369 §4.3) still
cannot be completed programme-wide: subsumption splits
(R0/R2/R5-L29, controls) UNSET and subsumption is conditional,
never netted (588 §1); D7 unique total UNRECOVERABLE. No
row-sum total is quoted anywhere in v7.

Recovered but not re-printed here (coordinator transcribes
verbatim from source, §6): controls R1/R1b-union/R4/R5 as two
labelled constructions (seat 524); gate-passers at union level,
144 real rows, gate_truncated = 0 (seat 525). This seat does
not invent their cell values from the summaries.

## 2. Deferred rows + reopening triggers (369 format)

Searched = 0 on every row. Admitted figures marked `derived`
are F_unique − deferred arithmetic. The four R3 rows are
different bands, not one scope at four prices (588 §3); never
summed. R4 inequalities stay inequalities: qualifiers ≥143 is
a **floor, never an expect value**.

| Row | F_unique | Admitted | Deferred (unique) | State / reason | Reopening trigger (any one, + declared decision) |
|---|---:|---:|---:|---|---|
| R3 frozen ≤32 | 479 | 14 derived | **465** | `DEFERRED-BUDGET` / `BAND-CUT` | owner raises band/hour cap; negation tiling re-frozen **and** re-proven repricing cap; measured cheaper solver/rate at bench gate; declared placement restriction (deferred pairs recorded); new source naming these fragments |
| R3 frozen ≤35 | 479 | 116 derived | **363** | `DEFERRED-BUDGET` / `BAND-CUT` | same as above |
| R3 tiled ≤32 | 479 | 27 derived | **452** | `DEFERRED-BUDGET` / `BAND-CUT` | same as above |
| R3 tiled ≤35 | 479 | 218 derived | **261** | `DEFERRED-BUDGET` / `BAND-CUT` | same as above |
| R4 qualifiers (floor) | 490 | ≥143 qualify, unsearched | deferred qualifiers **≥142 frozen / ≥140 tiled** | admitted-unsearched subset, capped | cap raise / tiling re-proven (as R3) admits more qualifiers; admission itself needs no reopening |
| R4 non-qualifiers | 490 | 0 | **≤347 derived** (490 − ≥143) | `DEFERRED-INADMISSIBLE` / `NO-ADMISSION` | new independent-family multiplicity ≥2 (D5) or D4 flag with denominators, measured, for named fragments; owner per-fragment waiver at priced cost. Tiling alone does **not** reopen |
| R4 total, hypothetical capped run | 490 | 1 frozen / 3 tiled derived | **489 frozen / 487 tiled** | capped-run accounting only | n/a — no run authorised; row exists so a capped null can never be quoted without its deferred count (369 §6) |
| R5 L33–29, per length | 499/508/522/543/558 | 0 | **= F_unique per length** | `DEFERRED-DEFAULT` / `NO-LANE` | single fragment, single declared motivated placement, multiplicity ≥3, own declared decision; or owner 2^45-class budget, re-pricing from L33 first |
| R6 L24–28 | UNSET | 0 | **UNSET** (= F_unique) | `EXCLUDED` / — (not deferred) | none inside census programme; no trigger manufactured (369 §1) |
| H2 gaps | UNSET | 0 | unrun, UNSET | `DEFERRED-DECISION` / `OWNER-DEFER` | owner decision naming cells, measured counts/caps, controls, budget, after pre-registered design/pricing; or new source defining H2 cells |
| Tail gate p=11 | gate-passers subset UNSET | 0 | subset UNSET | `DEFERRED-GATE-EXCLUDED` / `SCOPE-EXCLUDED` | pre-run declaration including p=11 passers at own priced counts; post-hoc inclusion = new run |
| Tail gate p≥12 | — | 0 | none | dead at family scale, not deferred | none named; single-fragment new-source declaration would be a new row |
| R0 / R1 / R1b | 169 / 336–348 / 311† | all | 0 | `UNRUN-FROZEN` / admitted-unsearched | n/a — unrun, not deferred; execution needs its own gate/decision |
| R2 L41–44 | 0 | 0 | 0 | closed empty-by-supply, measured zero | n/a — zero-by-supply is a result for those lengths only; post-control rows stay UNSET (§3) |
| Controls | denominators only | `NA` | `NA` | `EXCLUDED` | none; never searched (369 §4.6) |

Closure-without-reopening exits (369 §5), recorded as delta
lines if they ever occur, never by editing the deferred line:
shorter fragment's searched null closing a longer deferred
fragment via recorded subsumption pair (short→long only);
D3 gate failure on re-test; D1 re-census measuring
F_clean = 0 for the exact extract/length. None has occurred
on the sources read; searched = 0 throughout.

Null boundaries (369 §6, binding): a subset null states its
deferred count in its first sentence; a null closes exactly
the searched fragments at exactly the searched placements;
longer-fragment nulls close nothing at shorter lengths;
`EMPTY-AS-RESULT` never means a length is closed; incomplete
runs produce no verdict.

**R3 composition blocker (carried, 588 §4):** definition
settled (seat-365 four-family partition governs R3
rank/cut/composition; seat-361 three-path accounting governs
tier-table novel/multiplicity; scan multiplicity is a rank
tiebreak, not D5 corroboration) but composition unpublished,
partition effect unquantifiable. **No Run C scope may be
declared while it stands**; any Run C brief carries the
blocker in the same sentence as admitted/deferred counts.
Owed: (a) seat-365 row transcription from CI 48933814407 or
(b) counts-only CI re-run. Slot: `fill:R3-composition` (§6,
seat 643).

## 3. UNSET cells, named, with pricing impact (from 588 §1)

None upgraded, zero-filled, estimated, or closed by this seat.
Filling any cell requires its named source: transcription from
batch-37 CI log 48933814407 where rows exist, or a newly
authorised counts-only CI enumeration where they do not.

| UNSET cell / group | Pricing / quoting impact |
|---|---|
| R6 all cells (gross, F_unique, truncated, controls, distinct; deferred = F_unique) | No price; never quoted as 0 or interpolated from R5. Slot `fill:R6` (seat 646) |
| R0 subset gate-passers; R1b novel-subset gate-passers | Blocks subset tail pricing; union counts must not budget Run A p = 10/11 |
| R3 admitted-subset gate; R4 qualifier-subset gate | Blocks subset tail pricing for any R3/R4 subset scope |
| Per-family gate cells | Blocks per-family tail pricing; no family-level gate claim quotable |
| R1b novel-controls (overlap term unprinted) | Blocks like-for-like control statement for R1b novel subset; subtraction would invent a count |
| R2 post-control rows (post_shuffled / post_word_shuffled, L41–44) | R2 tier stays measured-zero; post-control rows UNSET — do not invert either |
| R0 / R2 / R5-L29 subsumption splits; control removal splits | Subsumption conditional, never netted; no split quotable for these rows |
| D7 unique total | UNRECOVERABLE; no D7 total quoted or reconstructed by summation |
| Seat-211 uncapped cells | UNRECOVERABLE; capped figures stay lower bounds |
| H2 cells | Unrun, decision-gated; no H2 price/null until gate decision + run |
| Batch-24 / batch-26 oracle-lane truncated | Caution groups; lane truncated = 0 not assertable until row-by-row transcription. Slot `fill:truncated-24-26` (seat 644) |
| Control cell values R1/R1b-union/R4/R5; gate-passer union rows | Recovered (524/525) but values not in sources read here; coordinator transcribes verbatim, two constructions unpooled. Slot `fill:controls-gates` (seat 645) |
| Session prices / measured rate | Carried verbatim from prior pricing; refreshed only if a measured rate landed. Slot `fill:repricing` (seat 648) — no hours invented |

## 4. What would change this carry (588 §6, none asserted here)

1. Ruling reconciling R1b 311 vs 484, or printed R1b
   novel-control overlap term. → `fill:R1b-ruling`
2. Seat-365 transcription / counts-only re-run publishing R3
   composition (unblocks Run C scope declaration only;
   authorises no run). → `fill:R3-composition`
3. Subset/per-family gate rows from a source that prints them.
4. Authorised R6 census, H2 gate decision + run, or seat-211
   uncapped enumeration — each a decision, not a seat action.
5. Row-by-row transcription settling batch-24/26 truncated.
6. Any new artefact since Batch 53/588 upgrading a cell —
   named with source, or CARRY-UNCHANGED recorded (seat 641).

## 5. Validation checklist for the coordinator (369 §7, adapted)

- [ ] Every §6 slot filled from a named artefact/CI run, or
      explicitly CARRY-UNCHANGED; no slot silently dropped.
- [ ] No count cell blank, estimated, or scenario-sourced;
      `0`/`UNSET`/`NA` kept distinct; R4 ≥/≤ preserved.
- [ ] Identities §1–§2 balance or are marked pending on named
      UNSET cells; no row-sum/union total quoted; R3 bands and
      R4 capped rows never summed across alternatives.
- [ ] Run A line unchanged (L = 36, F = 169, p = 2..9), own
      ledger; nothing merged into it.
- [ ] R1b quoted only with definition label until ruled;
      controls unpooled, 363-controls inside 363 construction.
- [ ] truncated = 0 lane-qualified everywhere; seat-366
      exception (8790, union 426 lower bound) printed with any
      blanket claim; batch-24/26 unstated ≠ 0.
- [ ] R3 composition blocker sentence present wherever R3
      admitted/deferred counts are quoted for Run C.
- [ ] Corrections are delta lines citing the superseding
      artefact, never edits to carried counts (369 §5
      versioning: this is v7; filled v7 is append-only).

## 6. Coordinator-fill slots (template — fill or CARRY-UNCHANGED)

| Slot | Seat | Carried value if unfilled |
|---|---|---|
| `fill:new-artefacts` | 641 | CARRY-UNCHANGED from 588; nothing upgraded without source |
| `fill:R1b-ruling` | 642 | 311 (361-def, labelled) vs 484 (363 set), unreconciled |
| `fill:R3-composition` | 643 | Run C scope blocker stands; composition unpublished |
| `fill:truncated-366+24-26` | 644 | 366: truncated = 8790, union 426 lower bound; 24/26 UNSET |
| `fill:controls-gates` | 645 | Recovered at 524/525; transcribe verbatim or UNSET per cell |
| `fill:R6` | 646 | R6 all UNSET, EXCLUDED; R2 F_unique = 0 measured |
| `fill:deferred-R3-R4` | 647 | §2 counts verbatim; deferred ≠ closed, searched 0, ≥143 floor |
| `fill:repricing` | 648 | Prices carried verbatim; refresh only on measured rate |

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. Searched = 0 on every
tier row; deferred rows unsearched and undiscounted; UNSET
cells named, none zero-filled. This seat moves no weight,
prices no new tier, admits no fragment, authorises no run.

## Next step (exact)

Coordinator: fill §6 slots from seats 641–648 artefacts (or
record CARRY-UNCHANGED per slot), run §5 checklist, then seat
650 synthesis quotes filled v7 — tier states one line each,
PRICEABLE-WITH-UNSET-CELLS unless every §3 cell is sourced,
authorising no run. Until filled, the correct statement is
588's: **PRICEABLE-WITH-UNSET-CELLS, deferred unsearched,
R1b label-only, Run C scope blocked, truncated blanket
excluding seat 366.**
