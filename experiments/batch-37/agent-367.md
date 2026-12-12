# Agent 367 — Complementary hash lanes (228) integrated into tier pricing

**Status: NOT SOLVED. Candidates checked by this seat's author: 0.
Hits: 0.** Arithmetic/design only. Script:
`tools/ci/check_367_hash.py`, pure stdlib, counts only — it
constructs no string, fragment, candidate or scalar and runs no
oracle; not run locally, CI is the judge, coordinator wires it.
Sources read: agent-228 (exact-declared L37–40 grey census, gates,
complementary hash lanes), agent-220 (ranked tiers R0–R6, pricing
model §1, decision rules D1–D8), `agents/ROSTER4.md` batch 37,
batch-23 README (CI verdict for seat 228's script), and
`tools/ci/check_228_grey.py` + `harness.py` lane semantics.

## Verdict up front

1. **The complementary hash lanes are a separate row beside the
   fragment tiers, never a term inside them.** A fragment row
   prices the hypothesis "this string occurs contiguously in the
   52-char WIF at placement `p`" (cost function of `F_unique`,
   `P_eff`, `M(L)`, agent-220 §1). A hash lane prices the disjoint
   hypothesis "`sha256(s)` (or `sha256d(s)`) is the scalar"
   (brainwallet-style preimage). Same strings, different candidate
   scalars, different closure scope. Adding hash counts into
   `F_unique`, `P_eff` or the giant exponent `G` would be pure
   double-count; omitting the row from the ledger would understate
   coverage. The correct integration is one extra ledger row —
   call it **H1** — priced in checks, sequenced before the MITM
   tier of the same slice, with its own null scope.
2. **H1 is already run and sunk.** Seat 228's script ran in
   batch-23 CI `48926512066` GREEN, hits 0, relation_hits 0,
   harness truncated 0 across the batch's 9 scripts. Its marginal
   cost to Run B/C is therefore **zero**, and it neither shrinks
   nor is shrunk by any fragment tier: a hash null closes no
   fragment placement, and a future R1 fragment null will close no
   hash lane. What remains for batch 37 is bookkeeping: H1's
   per-cell counts were never published (batch-23 README carries
   only the 9-script aggregate), so seat 361's final table must
   either recover seat 228's `declared_lanes`/`direct_offered`
   rows from the CI log or carry H1 as "run, null as enumerated,
   per-cell counts unpublished" — never estimated (agent-220 §2).
3. **Hash coverage is wider than fragment coverage on the same
   census.** Fragment rows price only the Base58-clean subset
   `F_clean`; hash lanes apply to **all** `D` distinct admitted
   strings, including the `D − F_clean` strings containing
   non-Base58 characters that are dead as fragments but live as
   hash preimages. Conversely the hash row inherits none of the
   fragment machinery: no placements, no attainability gates, no
   subsumption, no baby table. Gate failure, prefix-domination
   (D6) and even `F_clean = 0` (D1) close fragment cells while
   leaving the hash cell of the same strings untouched.
4. **Cost is trivial and length-independent.** At most 2 new
   checks per distinct string, hard-capped at 20,000 checks
   (exponent 14.288) for the whole row — below every budget band
   in agent-220 §1 (≤32 same-session) by more than 17 exponent
   points, and below even one fragment-placement's direct
   completion measure at L40 (`2^21.681`). Length orders the row
   only for cap priority (40→37, real first), not for price.

## 1. What the lanes add, exactly

Scope as run by seat 228: exact-declared-length (L = 37–40) grey
extracts from the cross (101–120), scan (121–129) and mask
(131–136/139) declaring seats, deduplicated per (source, length),
real plus M/G/N/shuffled controls on the identical pipeline. For
each distinct admitted string, the script oracle-checked each of
`sha256`, `sha256d` **only where the declaring seats had not
already applied that lane to that exact string**. Strings offered
only through the literal-WIF lane gained both hash checks — the
WIF lane is a no-op below 51 chars, so those strings had never
been hash-checked at declared length at all; that `no_hash`
population is the genuinely new coverage. Strings already offered
through both hash lanes gained nothing and are counted as such.

What this does **not** cover, and must not be quoted as covering:

- **Mirror/dihedral (214) and post-text/token-frame (215) rows**
  of R1 — explicitly excluded from seat 228's partition. Their
  complementary hash lanes are an unrun row (H2 below), priced by
  the same formula.
- **Prefix-derived L37–39 strings** (seat 211 tier B): a prefix's
  hash is a different candidate from the longer string's hash, so
  exact-declared coverage does not extend to them.
- **Other lengths**: R1b (L36), R2 (L41–44), R3 (L35), R4 (L34)
  strings have no complementary-lane row from seat 228. (Their
  declaring seats may have hash-checked some of them originally;
  that is declared coverage, not complementary coverage, and is
  counted in those seats' own ledgers.)
- **Other lanes** (`sha1`, `md5`, `utf8be/le`, `decimal`, `hex`):
  seat 228 counted them as `other` and still offered both hash
  lanes. They are separate hypotheses, priced nowhere here.
- **Programme-global novelty**: "complementary" is defined
  against the captured declaring partition (seats 101–139) only.
  If a seat outside that partition had already hash-checked the
  same string through the same lane, seat 228 re-checked the same
  scalar — real EC work in batch-23's aggregate, zero new
  coverage programme-wide. H1's unique-coverage count is
  therefore **≤** its offered count, with equality only under an
  assumption nobody has measured. The ledger must say so.

## 2. Accounting identities (the no-double-count core)

Per (source, length) cell, over distinct admitted strings `D`,
partition by declared hash lanes: `both_hash = a`,
sha256-only `= b`, sha256d-only `= c`, `no_hash = d`, with
`D = a + b + c + d`, `n_sha256 = a + b`, `n_sha256d = a + c`.
Complementary checks offered:

```
new = b + c + 2d
    = 2D − n_sha256 − n_sha256d
    = D − both_hash + no_hash        (0 ≤ new ≤ 2D)
```

Rules that follow, each a double-count trap if ignored:

- **`wif` and `other` counts never subtract.** Only `n_sha256`
  and `n_sha256d` enter the formula. A cell that is all-`wif`
  has `new = 2D`, not 0.
- **`D`, not gross offers, is the denominator.** Declaring seats
  may offer the same string many times and through different
  lanes; seat 228 unions lanes per (source, string) before
  counting. Gross offer counts price nothing (agent-220 §1, same
  rule as `F_unique`).
- **Lane union is per source, not global.** The same string in
  real and in a control is two census objects but one pair of
  scalars; the harness dedupes by scalar, so the second offer
  lands in `duplicates`, consumes no cap, and adds no coverage.
  Tier pricing charges **real only**; control hash checks are
  attribution spend, excluded from H1's price and from its
  coverage claim (controls never enter the search list,
  agent-220 verdict 3 — seat 228 checking them direct does not
  promote them).
- **Checked ≠ offered.** `checked = offered − duplicates −
  invalid − truncated` in harness counters. Batch-23's aggregate
  (generated 71,777 / checked 35,239 / duplicates 36,538 /
  truncated 0) mixes 9 scripts and all sources; **no H1 number
  may be derived from it** beyond truncated = 0 and hits = 0.
- **Clean/non-clean split of `new` is not derivable** from
  aggregate `declared_lanes` rows, which count over all `D`.
  The overlap population is known (`F_clean` strings are in both
  the fragment row and the hash row; `D − F_clean` are hash-only),
  but how many of the `new` checks fell on clean strings is
  unknown from published artefacts. The script reports this as
  `new_checks_clean_split=unknown_from_aggregates` rather than
  splitting proportionally — a proportional split would be an
  estimated cell.

## 3. Overlap with fragment tiers, itemised

| Interaction | Verdict |
|---|---|
| Same string in R1 fragment row and H1 | Counted once in census `D`; work is disjoint (MITM giant steps vs ≤2 EC checks). Neither null closes the other. |
| Non-clean strings (`D − F_clean`) | Hash-only coverage. `F_clean = 0` (D1) closes the fragment cell, not H1. |
| Gate failure at gated placements (D3) | Kills that (fragment, placement) only. Hash lane unaffected. |
| Subsumption / prefix-domination (D6) | Fragment-only. `hash(prefix) ≠ hash(longer)`; a dominated fragment keeps its full hash row. Removing it from both would lose coverage. |
| R0 (frozen L36 Run A) / R1b | No overlap: H1 is L37–40 grey exact-declared only. Run A counts unchanged, per roster close rule. |
| R1 mirror/post-text rows, prefix-derived rows | Fragment rows exist; hash complement unrun → H2, same pricing, separate ledger line, never merged into H1's null. |
| R2/R3/R4 lengths | No complementary row; if ever added, price per (family, length) by §2 and run before that tier's MITM. |
| Multiplicity across families (D5) | Promotes fragment rows within tier; for hash rows multiplicity is pure dedupe — the same string from two families is one scalar per lane, checked once. |
| Control excess (D4) | Reordering signal for fragment rows only. Hash rows have no control-excess reading; control hash nulls are attribution, not evidence. |

## 4. Cost accounting and cap arithmetic

Two distinct 20,000 caps in seat 228, different units — conflating
them is the main pricing error available here:

- **Census cap**: 20,000 admitted distinct strings, real first,
  L40→37, then controls. Truncation here (`truncated_census > 0`)
  voids closure scope for the affected cell (D2) for **both**
  fragment and hash rows: unadmitted strings were neither
  censused nor hash-checked.
- **Direct cap**: 20,000 EC checks. Offers follow admission
  order, so real L40 is served first and controls last; within
  real, L37 is served last. Worst case `new = 2D`, so:
  - `D_real ≤ 10,000` ⇒ real hash row fits the direct cap
    whatever the lane mix (boundary: 10,000 all-`no_hash` ⇒
    exactly 20,000 checks, exponent 14.288).
  - All-single-lane at full census: `D = 20,000`, `new = 20,000`,
    exactly at cap. All-`both_hash`: `new = 0` — the row is free
    and adds no coverage; both facts belong in the ledger.
  - All-`no_hash` at full census would offer 40,000 and truncate
    20,000 — but admission order means the truncated tail is
    controls/short lengths, and batch-23's harness truncated = 0
    proves this case did not occur as run. The exact completeness
    condition for any future H-row is `new_real_total ≤ 20,000`
    **and** `truncated_census = 0` per cell; the script evaluates
    it cumulatively in L40→37 order.

Integration into agent-220's pricing, mechanically:

- **H1 row**: family = grey exact-declared, L = 37–40,
  `F` column = `D` per length (not `F_clean`), `P_eff` = — (no
  placements), exponent = `log2(new)` ≤ 14.288, tier = H1
  (pre-R1, already run, null as enumerated, marginal cost 0).
  It does not enter `G`, does not change any R-row's `F_unique`,
  and is not cut by D7 budget overflow — it is already spent.
- **H2 row (proposed, unrun)**: mirror/post-text L37–40 +
  prefix-derived L37–39 complementary lanes, priced identically
  once their `declared_lanes` counts exist. Sequencing: before
  Run B's R1 MITM, because ≤2^14.288 decisive checks should never
  wait behind a 2^32-class session; but it needs its own declared
  counts and cap, and its null must not be merged with H1's.
  Whether H2 is worth a CI seat at all is a coordinator call —
  this seat prices it, does not launch it.
- **No other tier changes.** R0–R6 order, bands and decision
  rules stand; D1–D8 apply to fragment rows exactly as written,
  with §3 above as the hash-row reading of D1/D3/D6.

## 5. Ledger fields seat 361/370 must carry for H1

Per length (real source): `D`, `F_clean`, `hash_only = D −
F_clean`, `n_sha256`, `n_sha256d`, `both_hash`, `no_hash`, `new`
(by §2 identity, cross-checked both forms), `truncated_census`,
plus row totals `new_real_total`, exponent, and the two honesty
flags: `per_cell_counts_published = 0` (until CI-log recovery)
and `unique_coverage ≤ offered` (partition-relative novelty, §1).
Gross-vs-unique line for seat 370: gross = declaring-seat offers
+ control offers + re-offers of globally-duplicate scalars;
unique = `new_real_total` at most. Controls appear in gross
only. If the CI log cannot be recovered, the honest H1 line is
one row — "run batch-23 CI 48926512066, null as enumerated,
truncated 0, per-cell counts unpublished" — not four invented
length rows.

## Reading rules

- H1 null closes exactly: complementary `sha256`/`sha256d` of
  admitted exact-declared L37–40 grey strings, as enumerated.
  It demotes neither the grey hypothesis, nor fragment encodings
  of the same strings, nor hash encodings at other lengths,
  families, or lanes.
- A hash hit would have been decisive and stopped the programme
  under the sealed protocol (agent-210 §6); none occurred.
- `no_hash > 0` is a coverage fact, not signal; lane-mix
  differences real-vs-controls carry no reading.

## Candidates checked / Hits

Checked by author: **0**. Hits: **0**. NOT SOLVED. The script
checks no candidate in CI either — it validates identities and
prices counts the coordinator supplies.

## Next step

Coordinator: (1) wire `check_367_hash.py` into batch-37 CI
(no-arg boundary table; self-test asserts the §2 identities and
cap boundaries); (2) recover seat 228's `declared_lanes` +
`direct_offered` rows from CI `48926512066` if the log survives
and feed the real-source rows to the script in L40→37 order for
the priced H1 ledger — if not, carry the one-row unpublished
form in §5; (3) decide H2 (mirror/post-text + prefix-derived
complementary lanes) as its own declared seat or record it
deferred with reason; (4) seat 361 inserts H1 above R1 with
marginal cost 0 and Run A counts untouched.
