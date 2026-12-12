# Agent 220 — Batch 22 synthesis: ranked fragment list design for MITM (counts only)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Design/synthesis only. No fragment, candidate, or scalar was
constructed, regenerated, or oracle-checked in this seat; no local
search or solver run. This file contains **counts, lengths,
placements, and family labels only — no fragment strings**.

Sources read: `agents/ROSTER3.md` batch-22 seat list (211–220),
agent-196 (census design, sizing function, prerequisites),
agent-210 (batch-21 synthesis: design READY, real run NO-GO until
gates, frozen owner-PC command spec), batch-21 README (10/10 ran,
CI run `48925898510` GREEN after one red, real candidates 0,
hits 0), and batch-21 agents 203/204/205/207 for baby-table
pricing, the residue-factor correction, the attainability audit,
and the performance model.

**Sibling status at writing:** all seats 211–219 landed during
this seat. The landed census seats are scripts/designs whose counts
exist only when batch-22 CI runs them — none claims a measured
`F_clean` yet — so this synthesis is a **conditional design**:
the ranked list, pricing, and decision rules are fixed now, and
the coordinator fills in the CI counts mechanically (§2). No
unmeasured sibling count is quoted, estimated, or assumed below.
Any cell whose count is missing stays unranked, never
interpolated. Two sibling pricings are incorporated where they
sharpen this design: agent-218 (direct enumeration beats MITM
engineering at `L ≥ 42`; §4 R2) and agent-217 (24–28 dead at any
`F ≥ 1`; its wider-budget frontier of 31–36 chars is noted at
R5 — this seat's bands are owner-session bands, stricter than
the programme `2^45` line).

## Verdict up front

1. **The frozen batch-21 run goes first and is not mutated.**
   Grand union, length 36, `F = 169`, placements `p = 2..9`,
   giant steps `2^31.514` (agent-210 §1/§4). Batch-22 expansion
   must not delay it, resize it, or change its `--expect-*`
   counts; expansion is a separate declared run (Run B/C, §6)
   with its own counts. A hit in Run A stops everything.
2. **Expansion upward in length is nearly free; downward is a
   cliff.** At a baby table of `2^26` entries (2 GiB hash,
   agent-203), a length-37 union of even 10,000 unique clean
   fragments costs giant exponent ≈29.4 — cheaper than Run A.
   Length 35 is the last affordable union length (small `F`
   only); length 34 admits only a handful of top-ranked
   fragments; length ≤33 is not a union lane at any plausible
   census count, and 24–28 (seat 217) is excluded outright.
   The ranking in §4 is built on that frontier, not on length
   preference.
3. **Controls never enter the search list** (agents 190/196/210).
   Their only role in ranking is a bounded reordering signal
   inside a cost tier (§5, rule D4). A clean-count excess is
   never reported as signal, and a clean-count deficit never
   removes a family with `F > 0`.

## 1. Pricing model (the function every ranked row is costed by)

For a fragment of length `L` at placement `p` in the 52-char
compressed WIF, free-checksum superset measure (agents 190/204):

```
log2 M(L)        ≈ 256 − 5.858·L          (L=36 → 45.113 ✓)
giant exponent G  = log2 F_unique + log2 P_eff + log2 M(L) − b
baby builds       = P_eff · 2^b  insertions   (one build per placement)
total exponent    = logsumexp(log2 P_eff + b,  G)
```

- `F_unique` is the **deduplicated** Base58-clean count for the
  row (seat 219), never the gross count. Gross counts price
  nothing.
- `P_eff` is the number of placements actually searched for the
  row after attainability gating (§3), not `53 − L`.
- `b` = baby-table log2 size, chosen per row to minimise the
  total, capped at `b ≤ 26` (2 GiB open-addressing hash,
  agent-203; owner PC ≈6.7 GiB usable) and at the useful cap
  `2^b ≤ M/R` (agent-204). For `L ≥ 38` the optimum `b` is far
  below 24 — do not build a `2^24` table to search a `2^27`
  measure. For `L ≤ 35`, `b = 26` binds and `G` is the verdict.
- Residue factor `R = 2^max(0,p−12)` does **not** raise the
  optimum cost (agent-204 correction: ≈`2·sqrt(M)` at every
  scalar-zone placement); it survives as `F·R` giant-stream
  seeds, which must be counted in the run record for any
  `p > 12` row. Seat 216 owns the per-family placement pricing;
  if 216 contradicts this model, 216's measured pricing replaces
  the formula and rows are re-costed before ranking — the tier
  boundaries in §4 do not move without a declared decision.
- Budget bands, fixed now: total exponent **≤32** = same-session
  (Run-A class); **32–35** = deliberate long session, owner
  approval + benchmark projection required (agent-210 §3 bench
  gate); **>35** = no union run — subset by rank until ≤35 or
  defer. The benchmark-measured giant-step rate, not this model,
  converts exponent to hours on the day.

Length frontier at `b = 26`, ungated placements only (§3),
`F_unique = 100` shown as a scale reference (not a prediction):

| L | log2 M | ungated p | P | G at F=100 | F_max for G≤32 | reading |
|---:|---:|---|---:|---:|---:|---|
| 29 | 86.12 | 2..16 | 15 | 70.7 | <1 | dead as union |
| 30 | 80.26 | 2..15 | 14 | 64.7 | <1 | dead as union |
| 31 | 74.40 | 2..14 | 13 | 58.8 | <1 | dead as union |
| 32 | 68.55 | 2..13 | 12 | 52.8 | <1 | dead as union |
| 33 | 62.69 | 2..12 | 11 | 46.8 | <1 | dead as union |
| 34 | 56.83 | 2..11 | 10 | 40.8 | ≈0.2 (≈1.6 at G≤35) | top fragments only |
| 35 | 50.97 | 2..10 | 9 | 34.8 | ≈15 (≈116 at G≤35) | small union / subset |
| 36 | 45.11 | 2..9 | 8 | 28.8 | ≈947 | Run A already frozen |
| 37 | 39.26 | 2..8 | 7 | 22.7 | ≈63k | nearly free |
| 38 | 33.40 | 2..7 | 6 | 16.6 | ≈4.2M | free |
| 39 | 27.54 | 2..6 | 5 | 10.5 | huge | free |
| 40 | 21.68 | 2..5 | 4 | 4.3 | huge | free |
| 41 | 15.82 | 2..4 | 3 | <0 | huge | gate-bound, not cost-bound |
| 42 | 9.96 | 2..3 | 2 | <0 | huge | gate-bound |
| 43 | 4.11 | 2..2 | 1 | <0 | huge | gate-bound |
| 44 | −1.75 | none | 0 | — | — | every placement gated |

Each char below 36 multiplies the giant side by ≈58 at fixed
baby size; each char above 36 divides it by ≈58. That asymmetry
is the whole design.

## 2. Input contract: what seats 211–219 must supply

One row per (family, length). Families: grey (211), controls
M/G/N/shuffled (212, ranking input only), scan-semantics (213),
mirror/dihedral (214), post-text + token-frame (215). Per row,
counts only:

| Field | Source seat | Why it is required |
|---|---|---|
| distinct generated, distinct censused, `truncated` | 211/213/214/215 | truncation voids closure scope (D2) |
| `F_clean` (distinct Base58-clean) | 211/213/214/215 | sizes the row before dedupe |
| control distinct + `F_clean` per control, same lengths | 212 | D4 reordering baseline; denominators mandatory |
| gate-pass counts per gated placement `p ∈ {0,1} ∪ tail` | 216/218 | `P_eff` and per-placement `F` (§3) |
| placement pricing per family, `p = 0..16` | 216 | confirms/replaces §1 model |
| cost frontier 24–28 | 217 | confirms exclusion (R6) |
| attainability + cost 37–44 | 218 | R1/R2 gate counts |
| `F_unique`, overlap matrix, multiplicity histogram, subsumption pairs (counts) | 219 | the only `F` that prices; D5/D6 |

A row missing any field is **unranked**, listed as such with the
missing field named. The coordinator does not estimate it.

## 3. Placement sets per length

Generalising agent-205 (proved for `L = 36`; 216/218 to confirm
per length — if they find a different boundary, theirs wins and
rows are re-priced):

- **Ungated interior:** `p = 2 .. 45−L` (fragment ends inside
  the scalar zone). Every Base58-clean fragment is attainable;
  no gate. This is the default searched set.
- **Prefix gate:** `p = 0, 1`. Attainability-gated (agent-205:
  ≈0.255% / ≈14.79% pass at `L = 36`). Gate-test first — a
  failure is a certain kill of that placement at zero search
  cost; a pass is not signal. Search gate-passers only, priced
  with their own per-placement count.
- **Checksum-tail gate:** `p = 46−L .. 52−L` (fragment reaches
  into chars 45–51). Hard attainability gate (≈0.39%–6.25%
  pass at `L = 36`, agent-205 §3), `O(R)` fractional-part
  pre-check, conditional cost above the §1 formula. Same rule:
  gate first, search passers only, price separately. The
  suffix placement `p = 52−L` additionally has the agent-173
  arithmetic-progression route; 216 prices which route a
  gate-passing suffix row takes.
- **Motivated placements first within a row** (centred
  `p ≈ (52−L)/2`; mask-aligned where a family declares one),
  then the remaining ungated placements. Order inside a row is
  interruption insurance only — a closure claim requires the
  whole declared set completed (agent-210 §6).
- Execution grouping is by `(L, p)`: one baby build serves every
  family row at that length and placement. Family order (§4)
  decides which rows enter a group when a budget band forces a
  subset; it does not create per-family baby builds.

## 4. The ranked list (execution order)

Tiers are searched in order; a tier starts only if the previous
tier completed or was formally deferred under §5. Within a tier:
family prior **grey > post-text/token-frame > scan-semantics >
mirror/dihedral** (grey is the hinted surface; token-frames are
declared constructions; scan-semantics adds a reading choice;
mirror/dihedral adds a transformation on top of a reading
choice), then length as stated, then the §5 tie-breakers
(multiplicity, control excess). Family prior is an ordering
under interruption, not a probability claim, and is overridden
by cost whenever tiers would otherwise mix budget bands.

- **R0 — Frozen Run A.** `L = 36`, grand union `F = 169`,
  `p = 2..9`, exactly agent-210 §4. Not re-ranked, not merged
  with batch-22 rows, even if 211 recounts an overlapping set.
  Overlap between R0 and later rows is handled by D6 after R0's
  verdict, not by editing R0.
- **R1 — New length 37–40, all real families, ungated
  placements.** Order `L = 40, 39, 38, 37` (cheapest first;
  if the budget covers the tier, order is moot), family prior
  within length. Expected total exponent far below 32 at any
  plausible census count; if a row's measured `F_unique` pushes
  the tier above 32, that row alone drops to the 32–35 rule —
  the rest of R1 does not wait for it. Gate-passing prefix/tail
  placements for these lengths append to R1 at their own priced
  counts (216/218), after the ungated set.
- **R2 — Length 41–44, gate-passers only.** Cost is trivial;
  attainability is the filter. `L = 44` has no ungated
  placement — every row is gate-first. A row with zero
  gate-passers at every placement is closed for those extracts
  with no search (D3). Per agent-218, at `L ≥ 42` direct
  enumeration of matching scalars (full-WIF filter, no baby
  table, no x-only relation hole) is the better engineering
  choice even where MITM wins on raw ops; `L = 44, p = 1` is
  direct-oracle outright. R2 runs after R1 only because
  exactness prior falls with length; if 218's CI counts show
  large gate-pass numbers, R2 does not jump R1 — it is still
  cheap, so both fit.
- **R3 — Length 35, subset by rank.** Whole-row union only if
  measured `F_unique` (all families combined, deduped) prices
  ≤35 at `b = 26` (roughly `F_unique ≤ 116` at 9 placements);
  otherwise take fragments in rank order (family prior,
  multiplicity, control excess) until the 35 band fills, and
  record the cut count. The unsearched remainder is **deferred,
  not closed**, and is reported with its count.
- **R4 — Length 34, top fragments only.** At most a handful
  (band arithmetic: ≈1–2 fragments at G≤35 across 10
  placements; more only if placements are restricted to a
  declared motivated subset, stated in the run record).
  Admission requires multiplicity ≥2 across independent families
  (D5) or a D4 control-excess flag — a lone length-34 fragment
  with neither does not spend a long session. If no fragment
  qualifies, R4 is empty and that is a result, not a gap.
- **R5 — Length 29–33: no union, no subset.** Priced dead in
  §1 at any census count ≥1 for a full placement set. The only
  exception is a single fragment at a single declared motivated
  placement with multiplicity ≥3, priced and approved as its
  own declared decision — never smuggled into R3/R4 counts.
  Default: deferred with counts recorded. (Agent-217's
  practical frontier of 31–36 chars assumes budgets up to the
  programme `2^45` line and tables far beyond owner-PC RAM;
  under this seat's session bands and `b ≤ 26` cap, 29–33 does
  not enter. If the owner ever approves a `2^45`-class budget,
  R5 is the first tier re-priced, starting at `L = 33`.)
- **R6 — Length 24–28 (seat 217): excluded.** Single-fragment
  optimum at `L = 28` is already ≈`2^46.99`, above the
  programme `2^45` run line (agent-204), before multiplicity.
  217's frontier is recorded; no row enters the list. Length
  ≤23 and the token remain dead (agents 173/190/204) and are
  not reopened by any census outcome.

Controls (212) appear in no tier. Length-36 rows from batch-22
families that are **not** in R0's grand union (new families
213–215 may produce some) form **R1b**, immediately after R1:
same pricing as R0 per fragment, own `--expect-*` counts,
searched at `p = 2..9`. They do not retroactively join R0.

## 5. Decision rules from census outcomes (pre-registered)

- **D1 — `F_clean = 0` for a row:** that exact extract form at
  that length is closed; row removed. Says nothing about the
  family at other lengths or the underlying hypothesis
  (agent-196 reading, generalised).
- **D2 — `truncated > 0` anywhere in a row:** all counts for
  that row are lower bounds. The row may be priced and searched
  as admitted, but no closure claim may quote it until the
  census is re-run split or with a raised cap and `truncated
  = 0`. Ranking uses admitted counts; the truncation count is
  printed beside the row.
- **D3 — Gate outcomes:** gate failure closes that
  (fragment, placement) with certainty, free. Gate pass adds
  the fragment to that placement's priced count and is never
  reported as signal (expected pass rates, agent-205). A row
  whose every placement is gated and failed is closed with
  zero search — the strongest cheap verdict in the batch.
- **D4 — Control comparison (reordering only):** expected clean
  count = row distinct × pooled control clean rate at the same
  length (212 denominators required; no denominators, no flag).
  Flag only if the Poisson/binomial upper tail is < 0.001 after
  Bonferroni correction across all (family, length) cells
  tested. A flag promotes the row within its tier (and is one
  of the two R4 admission routes). No flag, or a deficit,
  demotes nothing and removes nothing: `F > 0` rows are searched
  because the search is decisive, not because the census
  separated (agent-196). Control counts are never searched.
- **D5 — Multiplicity (219):** a unique fragment produced by
  ≥2 **independent** families (independence as 219 defines it —
  distinct generation paths, not the same path counted twice)
  promotes within its tier; ≥3 is the R5 exception gate.
  Multiplicity inside one family is dedupe noise and promotes
  nothing.
- **D6 — Overlap and subsumption (219):** identical unique
  fragments are searched once, at the highest tier any of their
  rows reached. If a longer fragment contains a shorter one at
  offset `d`, searching the shorter at `p` and getting a null
  closes the longer at `p+d` — remove it from later tiers with
  the count recorded. The converse is false: a null on the
  longer closes nothing shorter. Hence R1-before-R3 is a
  hit-finding order (cheap first), while closure value flows
  from short to long; if R3/R4 ever run, their nulls
  retroactively shrink R1/R2 remainders, never the reverse.
  Rows already closed by R0's null (same unique fragment,
  `p = 2..9`, `L = 36`) are removed from R1b with counts.
- **D7 — Budget overflow:** if a tier prices above its band,
  cut from the bottom of the tier's rank order, record
  searched/deferred counts per row, and report deferred as
  deferred. Never cut placements silently to fit: a reduced
  placement set is a different claim and must be declared with
  its exact set before the run.
- **D8 — Sibling contradiction:** if 216/217/218 pricing or
  attainability contradicts §1/§3, the sibling measurement
  wins, affected rows are re-priced, and the coordinator
  records the change. Tier order and budget bands change only
  by a new declared decision, not by re-pricing drift.

## 6. Run sequencing and reading rules

- **Run A (R0):** agent-210 §4 verbatim, gated on its §3
  checklist (batch-21 CI is green per README; census assertion,
  self-test, benchmark, and owner approval remain). Exit codes
  and reading rules are agent-210 §4/§6, unchanged.
- **Run B (R1 + R1b + R2):** one declared expansion run, own
  census assertion (`--expect-*` = coordinator-filled unique
  counts per row), same solver, same checkpoint and sealed-hit
  protocol (agent-210 §3/§4), baby size per `(L, p)` group per
  §1. May share the owner session with Run A **after** Run A
  completes; must not be merged into Run A's counts or verdict.
- **Run C (R3, then R4 if admitted):** separate owner decision
  after Run B's verdict, because it is the first tier that can
  consume a long session. R5/R6 have no run.
- **Hit / relation hit in any run:** solved; stop; token +
  counts only leave the machine; key never printed, committed,
  or logged (agent-210 §6). Tier and family of the hitting
  fragment are not reported.
- **Completed null:** closes exactly the searched unique
  fragments at exactly the searched placements — quoted with
  those counts and no wider. It does not demote the grey-map
  hypothesis, preimage forms, deferred rows, or undeclared
  configs.
- **Incomplete / aborted / census mismatch:** no verdict;
  resume or reconcile in CI. Never adjust `--expect-*` on the
  owner PC to make a run start (agent-210 §6).

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. Sibling
counts 211–219 and batch-22 CI verdict are pending coordinator
and are not quoted here.

## Next step (exact)

Coordinator, in order: (1) collect seats 211–219 and wire their
scripts into batch-22 CI (counts only, caps stated, controls
mandatory per 212); (2) on CI green, fill the §2 input table
verbatim from sibling outputs — no estimated cells — and apply
§3–§5 mechanically to produce the final ranked table (family,
`L`, `F_unique`, `P_eff`, total exponent, tier, searched/deferred
counts; no strings); (3) record any D8 re-pricing explicitly;
(4) owner runs Run A per agent-210 §4 once its §3 gates pass,
then Run B in the same or a following session; Run C only on a
separate owner decision with the R3/R4 counts in hand. Until
step (2) exists, the correct programme state is: **R0 frozen and
ready-gated, expansion ranked by design, no batch-22 row yet
priced on measured counts.**
