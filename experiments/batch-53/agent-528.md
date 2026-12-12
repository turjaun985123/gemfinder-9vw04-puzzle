# Agent 528 — R3/R4 deferred states re-asserted (Batch 53, ROSTER6)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Re-assertion seat only: reading and arithmetic on published counts.
No local build/test/grind/census, no candidate/fragment/scalar/
passphrase constructed, printed, or oracle-checked, no author
contact, no shared-file edit, no commit from this seat.
**Priceable only: this seat authorises no run** — not Run A/B/C,
not any R3/R4 subset.

Sources read: `experiments/batch-45/agent-441.md` (R3 deferred
ledger), `agent-442.md` (R4 qualifiers), `agent-447.md` (Run C
decision pricing). Programme state carried per brief: HEAD 02a3747,
cumulative 480, hits 0, NOT SOLVED. Nothing in those sources, as
re-asserted here, is re-measured; counts below are the published
batch-37 census counts (CI 48933814407 GREEN, truncated=0 as
published for the census) carried through batch 45.

## Deferred headline

**Deferred is not closed, searched is 0, and R4 qualifiers 143 is
a floor, never an expect value.** R3 deferred: 465 frozen ≤32 /
363 frozen ≤35 / 452 tiled ≤32 / 261 tiled ≤35 (bands named, see
§1). R4: F_unique=490, qualifiers ≥143, band cap admits 1 frozen /
3 tiled, total deferred under a hypothetical capped run 489 frozen /
487 tiled. No subset null, neighbouring null, elapsed batch, or
re-quotation since batch 37/45 closes, demotes, discounts, or
searches any of these fragments.

## 1. R3 (L=35) — band splits re-asserted

F_unique=479 (real, deduped, truncated=0 as published), controls
388/393/477/476 in published sequence — **real is not
control-beating** (479 vs 477/476 is parity, not separation; a
clean-count excess is never signal). Ungated placements p=2..10
(P_eff=9) in the pricing model; gate placements (prefix p∈{0,1},
checksum-tail) are separate rows, not in these counts, and must be
declared in or out of any future scope — silently adding them
changes the claim.

| Band variant | Cap F | Admitted | Deferred | Status |
|---|---:|---:|---:|---|
| frozen ≤32 | 14 | 14 | **465** | published split |
| frozen ≤35 | 116 | 116 | 363 | cap published; split arithmetic 479−116 |
| tiled ≤32 | 27 | 27 | 452 | cap published; split arithmetic 479−27 |
| tiled ≤35 | 218 | 218 | **261** | published split |

Each row sums to 479. Reading warning (agent-447): **"465 frozen /
261 tiled" are different bands, not the same scope at two prices**
— 465 is frozen ≤32, 261 is tiled ≤35. Tiling at fixed band
roughly doubles admitted (14→27, 116→218); it never makes the
whole 479 fit ≤35. Whole-union R3 is a 2^37.04-class frozen
commitment requiring an explicit cap raise, not a rounding of
"long session". Tiled splits are conditional prices only, usable
iff negation tiling is re-frozen **and** re-proven (−0.91 bits
condition) and declared before any build; until then the operative
carried pair is frozen, and no hybrid frozen/tiled scope is
permitted.

State per row: admitted subset is at most `ADMITTED-UNSEARCHED`
inside a declared future scope — today nothing is in a live run
scope; remainder is `DEFERRED-BUDGET`, reason `BAND-CUT`.
**Searched 0, partially searched 0, closed-no-search 0** for every
variant. Accounting: admitted-unsearched + deferred = 479, with
searched=0. Deferred-pair arithmetic if a subset ever ran at all 9
ungated placements: 465×9=4,185 (frozen ≤32) or 261×9=2,349
(tiled ≤35) — arithmetic on published counts, labelled as such.

Rank order for any cut (pre-registered, literal): (1) family prior
grey > post_token > scan > mirror; (2) multiplicity across
independent families, descending; (3) D4 control-excess flag of the
best family as tiebreak inside the tier, not a tier jump;
(4) first-seen generation order. Deferred ≠ truncated: at
truncated=0, 479 is a measured count, not a lower bound — contrast
R4 qualifiers in §2.

Composition caveat carried unresolved (agent-441 §2): scan treated
as non-additive sub-row inside grey (3 independence paths) vs scan
as its own disjoint family (multiplicity across 4 families). Both
keep the same union, so 479 and the admitted/deferred **counts**
are unaffected; the **composition** above any cut depends on which
partition the CI script implemented, and composition rows were not
published. This seat picks neither side. Before any Run C scope is
declared, the coordinator must state which partition produced the
cut and publish admitted/deferred composition by family and
multiplicity, or the subset is priced but not identified.

Subsumption is not netted in these counts (pre-netting admission
counts). Direction matters: an R3 null would close longer fragments
containing a searched L35 fragment at the offset via recorded
pairs; Run A/B (longer-fragment) nulls close nothing at L35. The
deferred count shrinks only by searched fragments, recorded
closures with named sub-counts, or a re-census supersession line —
never by editing the 465/261 line.

## 2. R4 (L=34) — 143 is a floor, never an expect value

F_unique=490. Qualifiers **≥143**, verdict label
`QUALIFIERS_LOWER_BOUND`, every qualifier admitted by one route
only: the D4 control-excess flag on the `post_text_token` family
row. Multiplicity ≥2 across independent families measured **0** —
a measured zero, not UNSET/TBD. There is therefore no
corroboration-across-independent-paths evidence at L=34, and a D4
flag promotes a **row**, not a fragment: nothing ranks the ≥143
against each other beyond family prior/multiplicity tiebreaks
(multiplicity uniformly 1).

| Quantity | Value |
|---|---|
| F_unique | 490 |
| Qualifiers | **143, lower bound (floor)** |
| Multiplicity ≥2 route | 0 |
| Band cap ≤35 total exponent | frozen admits 1, tiled admits 3 |
| Qualifiers beyond cap | ≥142 frozen / ≥140 tiled (`DEFERRED-BUDGET`, `BAND-CUT`) |
| Non-qualifying remainder | ≤347 (`DEFERRED-INADMISSIBLE`; exactly 347 iff qualifiers are exactly 143) |
| Total deferred, hypothetical capped run | 489 frozen (490−1) / 487 tiled (490−3) |
| Searched / closed | searched 0, closed-no-search 0 |

The split between the two deferred classes moves with the true
qualifier count; the total deferred under a capped run does not.
Qualifier share ≥143/490 ≈29% of the tier from one family row is
the structural fact: the opposite of a selective admission gate,
at ≈2^34.15 giant steps per fragment frozen — fragments bought
one at a time (1–3 at band cap, 0.7–2.1% of the qualifier floor)
on row-level evidence only. All-qualifier scope is
2^41.31-class frozen, ~79× the ≤35 long-session band; it is not a
session and must never be bundled with R3 under one band claim
(R3 frozen ≤35 + R4 frozen cap ≈2^35.64, over a single ≤35 band).

**Empty-as-result was not invoked and does not apply.** It was
pre-registered for qualifiers=0 at truncated=0 (`EMPTY_AS_RESULT`,
zero session cost, R4 empty tier ≠ L=34 closed). Measured outcome
is the opposite branch (≥143). Nobody may retroactively treat R4
as "effectively empty" because its evidence is row-level, and
nobody may loosen D4/D5 admission post hoc to manufacture a
different qualifier set; changing correction scope or the
multiplicity definition is a new declared decision, not a
reinterpretation. Zero on the multiplicity route demotes/closes
nothing; a future measured multiplicity ≥2 from a genuinely new
fragment source is a named reopening trigger for the ≤347. Tiling
alone is not: it raises the cap, not the admission.

### QUALIFIERS_LOWER_BOUND vs truncated=0 tension — unresolved

The two published labels sit in visible tension and this seat does
not resolve them by fiat (agents 442 §1, 447 §1): batch-37 reports
truncated=0 everywhere, yet the R4 verdict is
`QUALIFIERS_LOWER_BOUND` — in pre-registration, the label for a
cap-bound count whose exact value may not be quoted, with
empty-as-result declarable only at truncated=0 and a zero under a
binding cap being `INDETERMINATE_TRUNCATED`, never empty.

Discipline that follows, uniform since batch 37 and re-asserted:

- **143 is quoted as a lower bound / floor, never upgraded to an
  exact qualifier count by repetition.**
- **143 is never an `--expect-*` value.** A lower-bound denominator
  cannot support an exact closure fraction or a census assertion;
  `--expect-*` counts are never adjusted on the owner PC to make a
  run start.
- Corollaries stay inequalities: deferred qualifiers ≥142/≥140,
  non-qualifiers ≤347 (an upper bound, not exact), qualifier share
  ≥29%. Quoting any of these as exact silently assumes qualifiers
  =143 exactly, which the label forbids.
- Reconciliation is a prerequisite, not a refresh-seat edit: an
  artefact stating the exact qualifier count, or a correction of
  the verdict label, with route split (multiplicity 0 / D4 ≥143)
  and per-class deferred counts, must exist before any R4 scope,
  closure fraction, or `--expect-*` is frozen. Until then the
  tension is carried named, exactly as here.
- "Truncated=0" is always quoted lane-specifically (batch-37 census
  statement); it does not by itself convert 143 into an exact
  count, and 143-as-floor does not retroactively truncate the 490.

## 3. Deferred is not closed — reading rules

- A future subset null closes **exactly** the admitted fragments at
  **exactly** the searched placements (R3 p=2..10; R4 p=2..11), and
  the deferred count for the declared variant must appear in the
  verdict's **first sentence**. A subset null reported without it
  is a misreport.
- A null elsewhere — Run A, Run B tiers, the other of R3/R4, hash
  lanes — does not close, demote, or discount either deferred
  remainder. Longer-fragment nulls do not close shorter fragments.
- Non-triggers: a null in another tier/run; a gate pass; control
  excess alone; within-family multiplicity; theme-level author
  statements or K/P/N weight movement; elapsed batches; silence.
  None reopens or closes a deferred fragment. Deferring Run C
  indefinitely is a legitimate `DEFERRED-DECISION`/`OWNER-DEFER`
  state with counts recorded, not a gap.
- Controls are denominators, never searched/admitted/deferred;
  their searched/deferred cells are `NA`, not 0.
- R3/R4 deferred must not be merged into Run A counts (R0 frozen
  L36 F=169, p=2..9, NOT STARTED / solver UNBUILT / NO-GO as
  carried in sources) or summed with other tiers into a
  programme-wide "total deferred" / unique total without the
  gross→unique bridge and overlap accounting. No such total is
  quoted here, because none is licensed by the record.
- An incomplete, aborted, or census-mismatched run produces **no
  verdict**; searched counts from it are provisional.

## 4. Admission prerequisites (none satisfied or granted here)

All of the following, per agents 441 §4 / 442 §5 / 447 §§3–4;
this re-assertion grants none of them and asks the owner nothing:

1. **Sequencing:** Run A completed null, and Run B completed or
   formally deferred tier-by-tier with counts recorded (agent-447:
   A+R1 verdict before Run C is re-priced; a HIT/RELATION_HIT
   cancels everything after it, an incomplete stage blocks the
   next). R3/R4 are Run C territory, put — if ever — as **separate**
   decisions, never bundled under one band claim.
2. **Measured table:** truncated=0 counts already on record for
   479/490; still owed — R3 composition rows + scan-partition
   statement (§1) and R4 label reconciliation with exact,
   artefact-backed qualifier count (§2) before any `--expect-*`.
3. **Solver proven** at L35 and L34 shapes: one compiled solver,
   variant (tiled/untiled) declared **before** build, synthetic
   planted recovery + negative control + checkpoint exact
   accounting + sealed-hit protocol CI-green on the exact checkout
   commit, exit-code table 0/2/3/4/5, every flag honoured or
   rejected loudly. Solver is UNBUILT / Gate B NO-GO as carried;
   no exponent converts to hours until benchmarked.
4. **Tiling adoption** (only if tiled prices are to be used):
   declared pre-build + re-freeze + synthetic re-proof. Until then
   frozen prices are the only quotable ones.
5. **Benchmark gate:** owner-PC benchmark at the declared variant
   (b=26 pricing assumption proven at the bench), window declared
   before benchmarking, projection inside the owner's hour/RSS
   caps, zero swap; FAIL/CONDITIONAL stops for a new declared
   decision, never a silent scope/window change.
6. **Declared scope + owner decision (G11-class), fixed pre-run:**
   band variant, admitted/deferred counts with bands named,
   placements including gate-passers explicitly in or out at their
   own priced counts, rank order, hour/RSS caps, abort/reading
   rules, deferred remainder recorded in the ledger not dropped —
   with the deferred count in the first sentence of the ask, not
   only of the verdict. A whole-R3 (2^37.04-class) or
   all-qualifier R4 (2^41.31-class) scope additionally needs an
   explicit band-cap raise as its own decision. An A+R1 approval
   covers no Run C scope; a fast bench expands nothing.
7. **Sealed-hit protocol** pre-proven synthetic before any real
   fragment is searched; on hit, stop everything, counts-only
   reporting, tier/fragment identity not reported, remaining
   approved scope cancelled not deferred.

Until 1–6 exist, the correct statement remains: **R3/R4 deferred
states re-asserted; deferred ≠ closed; searched 0; R4 qualifiers
143 is a floor, never an expect value; priceable only; no run
authorised.** Weights are unmoved by this seat — census counts, a
row flag, and ledger bookkeeping are sizing, not signal.

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED.

## Next step (exact)

Coordinator: carry the deferred headline verbatim — R3 465/363/
452/261 by named band, R4 qualifiers ≥143 (floor, never
`--expect-*`), searched 0, deferred ≠ closed — and keep the two
named open items open: (a) R3 scan-partition/composition rows,
(b) `QUALIFIERS_LOWER_BOUND` vs truncated=0 reconciliation
artefact. Put no Run C ask until solver build is CI-green, A+R1
has a verdict, and a measured benchmark exists; then R3-subset and
R4 as separate owner decisions or `DEFERRED-DECISION` with counts
recorded. No author contact.
