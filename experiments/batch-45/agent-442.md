# Agent 442 — R4 qualifiers refresh: 143 D4-flagged lower bound, multiplicity route 0, empty-as-result discipline

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Refresh/pricing seat only: no local build, test, census, or grind;
no candidate, fragment, scalar, or passphrase constructed, checked,
or printed; no author contact; no shared-file edit; no commit from
this seat. This seat writes only this file. Counts and labels below
are the published record, refreshed — nothing is re-measured here.

Sources read: `experiments/batch-37/README.md` (tier table finalised,
CI 48933814407 GREEN), `experiments/batch-37/agent-366.md` (R4
admission design, pre-registered before counts existed),
`experiments/batch-37/agent-361.md` (tier table; R4 row UNSET at
writing, filled by that CI), `experiments/batch-37/agent-369.md`
(deferred ledger format), `experiments/batch-44/README.md` plus
seats 437/438/440 for the carried state and discrepancy list.
Programme state at launch: HEAD a878fe4, cumulative 440 agents,
weights K 6.4 / P 5.5 / N 88.1, unchanged by this seat.

## Verdict up front

1. **R4 (L=34) stands at F_unique = 490, qualifiers = 143 as a
   lower bound** (`R4_VERDICT=QUALIFIERS_LOWER_BOUND`), every
   qualifier admitted by one route only: the D4 control-excess flag
   on the `post_text_token` family row. The other admission route —
   multiplicity ≥ 2 across independent families — measured **0**.
   143 is a floor, not an exact count, and the lower-bound caveat
   travels with every quotation (batch-44 seat 437).
2. **R4 is not empty, so empty-as-result was not invoked.** That
   discipline was pre-registered for the zero-qualifier outcome
   (seat 366); the measured outcome is the opposite branch —
   qualifiers exist, in bulk, from a single row-level signal. R4
   therefore carries a real deferred residue, not a zero-cost
   empty tier (§3, §4).
3. **No run is authorised.** R4 is priceable only. Admission into
   any future run needs the owner decision and gates in §5; this
   refresh grants none of them, and the band caps (1 frozen /
   3 tiled) mean even a future Run C touches at most 3 of the
   ≥143 qualifiers, deferring the rest with counts stated.

## 1. The refreshed counts, exactly as published

| Quantity | Value | Source |
|---|---|---|
| R4 length | L = 34 | seats 361/366 |
| F_unique (real, deduplicated) | **490** | batch-37 README, CI 48933814407 GREEN |
| Qualifiers | **143, lower bound** | batch-37 README; `QUALIFIERS_LOWER_BOUND` |
| Qualifier route | D4-flagged `post_text_token` family only | batch-37 README |
| Multiplicity ≥ 2 route | **0** | batch-37 README |
| Truncation | truncated = 0 (census, all seats 361–368) | batch-37 README header |
| Band cap, total exponent ≤ 35 | frozen admits **1**, tiled admits **3** | seat 366 §3 (pricing arithmetic) |
| Candidates checked / hits | 0 / 0 | every source above |

Two labels in that table sit in visible tension, and this refresh
does not resolve them by fiat: the batch-37 README reports
truncated = 0 everywhere, yet the R4 verdict label is
`QUALIFIERS_LOWER_BOUND`, which in seat 366's pre-registration was
the label for a cap-bound count whose exact value may not be
quoted. Whichever mechanism produced the label, the published
discipline since batch 37 has been uniform (seats 373, 382, 392,
395, 437): **143 is quoted as a lower bound, never upgraded to an
exact qualifier count, and never used as an `--expect-*` value.**
Reconciling the label against the truncated = 0 census — an
artefact stating the exact qualifier count, or a correction of
the verdict label — is a prerequisite for any future run (§5),
not something a refresh seat may paper over.

Arithmetic on the published counts only (no new measurement):

- Non-qualifying remainder = 490 − qualifiers, i.e. **≤ 347**
  (exactly 347 iff qualifiers are exactly 143). These are
  `DEFERRED-INADMISSIBLE` in seat 369's taxonomy: measured, fail
  both admission routes, unsearched, live.
- Qualifiers beyond the band cap: **≥ 142** deferred under the
  frozen cap of 1, **≥ 140** under the tiled cap of 3
  (`DEFERRED-BUDGET`, reason `BAND-CUT`). The split between the
  two deferred classes moves with the true qualifier count; the
  total deferred under a hypothetical capped run does not:
  490 − 1 = **489** frozen, 490 − 3 = **487** tiled. Any subset
  null from such a run must carry that deferred count in its
  first sentence (seat 369 §6).
- Qualifier share ≥ 143/490 ≈ 29% of the tier, all from one
  family row — the opposite of a selective admission gate. That
  is the structural fact about R4: at ≈2^34.15 giant steps per
  fragment frozen (seat 366, from agent-319), the owner would be
  buying fragments one at a time from a row-level signal that
  admitted at least 143 of them.

## 2. Multiplicity route 0 — what was tested, what zero means

Seat 366 partitioned generation into five disjoint families —
`cross`, `scan`, `mask`, `mirror_dihedral`, `post_text_token` —
precisely so that no union (e.g. "grey" = cross ∪ scan ∪ mask)
could manufacture multiplicity out of one path. Multiplicity is
the size of the family set per distinct clean fragment;
within-family repetition is dedupe noise and promotes nothing
(D5). The measured result: **no L=34 fragment was produced by
two or more independent families.** Route count 0 is a measured
zero at truncated = 0, not an UNSET and not a TBD (seat 369 §3.1
distinctions).

Consequences, stated plainly:

- There is **no corroboration-across-independent-paths evidence**
  at L=34. Every qualifier rests on the single D4 row flag.
- A D4 flag promotes a **row**, not a fragment (seat 366 §2):
  eligibility = every clean fragment of the flagged family, with
  the band cap and pre-registered rank (family prior, then
  multiplicity descending — here uniformly 1) selecting among
  them. Nothing in the D4 route identifies which of the ≥143
  carries any signal; the flag is a control-excess statement
  about the family row (tail < 0.001 after Bonferroni, primary
  correction tail × 60 over the 5-family × 12-length grid,
  denominators mandatory), pre-registered before counts existed
  so it could not be loosened after seeing a tail.
- Zero on this route demotes and closes nothing (D4/D5): the
  ≤347 non-qualifiers stay deferred-inadmissible, and a future
  measured multiplicity ≥ 2 — e.g. from a genuinely new fragment
  source — is a named reopening trigger for them (seat 369 §5).
  Tiling alone is not: it raises the cap, not the admission.

## 3. Empty-as-result: what it means here, and why it does not apply

Pre-registered in seat 366 (§§ verdict, 5) and seat 369 (§§1, 6)
before any R4 count existed:

- **Had qualifiers measured 0 at truncated = 0**, the verdict
  would have been `EMPTY_AS_RESULT`: R4 an empty tier at zero
  session cost — "a result, not a failure and not a gap"
  (agent-220 §4 via seat 366). Run C pricing would collapse to
  R3-only. It would say nothing against the grey hypothesis,
  close no fragment, and demote nothing; the non-qualifying
  L=34 fragments would remain on the ledger as
  `DEFERRED-INADMISSIBLE` with their count beside the empty line
  in every quote. Empty tier ≠ L=34 closed.
- **Empty may only be declared at truncated = 0.** A zero under a
  binding cap is `INDETERMINATE_TRUNCATED`, never an empty claim;
  qualifiers found under truncation stay valid with their count
  a lower bound. (This is the pre-registered semantics behind
  the label tension noted in §1.)
- **None of that fired.** Qualifiers measured ≥143, so R4 is a
  populated, deferred tier — not empty, not zero-cost, not
  closed. The discipline still binds in two ways: (a) nobody may
  retroactively treat R4 as "effectively empty" because its
  admission evidence is row-level — the tier's state is deferred
  with counts, and only a declared owner decision moves it;
  (b) nobody may loosen D4/D5 admission to manufacture a
  different qualifier set — the gates were fixed before the
  counts, and changing the correction scope or the multiplicity
  definition afterwards is a new declared decision, not a
  reinterpretation (seat 366 §5).

## 4. Batch-44 carried discrepancies: do they touch these counts?

Batch 44 closed MAINTENANCE-CARRIED (CI 48935520090 GREEN):
discrepancies D2–D8 and D10 carried named, D1 (batch-29 headline)
corrected by seat 436, D9 (stale root README) fixed. Checked
against the R4 counts (seat 438 §5 list):

- **None of D2–D8/D10 is an R4 census discrepancy.** D2 (seat 074
  checked > generated), D3 (batch-26 offers gap), D4 (batch-16
  approximate split — a discrepancy label, not the D4
  control-excess rule), D5 (oracle-lane definition shifts), D8
  (relation-lane evidence tiers), D10 (missing cumulative
  phrase in batch 08/09/10 READMEs) all concern the gross
  oracle-lane workload (660,133) or cosmetics. The R4 figures
  are census-lane `F_unique` counts, never part of that gross,
  and no unique oracle total exists to contaminate them.
- **D6/D7 touch quoting discipline, not the numbers.** D6
  (truncation refrain lane-false for the oracle lane) is why
  "truncated = 0" must always be quoted lane-specifically — here
  it is the batch-37 census statement, and it coexists with the
  `QUALIFIERS_LOWER_BOUND` label as flagged in §1. D7
  (cross-seat overlap unquantified, frozen) governs oracle-lane
  uniques; R4's 490 is already a deduplicated union count from
  one census, so D7 neither raises nor lowers it — but it does
  forbid summing R4's 490/143 into any programme-wide unique
  total, since no such total exists.
- Seat 437's negative ledger carries R4 exactly as refreshed
  here (490; qualifiers 143, lower bound; deferred; caveat
  travels), and seat 440's Batch-45 scope line assigned this
  seat the same carry-in. No batch-38–44 artefact revises the
  R4 counts; batches 40–43 publish no tier change (seat 437).

## 5. What would admit R4 into a future run — and what has not happened

All of the following, per seats 361/366/369; none is satisfied
or granted by this refresh:

1. **Sequencing:** Run A (R0, L=36, F=169, p=2..9, unchanged:
   NOT STARTED, solver UNBUILT, NO-GO) and Run B nulls first;
   R4 is Run C territory, judged one fragment at a time.
2. **Exact counts:** the `QUALIFIERS_LOWER_BOUND` label
   reconciled against truncated = 0 (§1) so the qualifier count
   quoted to the owner — and any `--expect-*` value — is exact
   and artefact-backed, with route split (multiplicity 0 /
   D4 ≥143) and deferred counts shown per qualifier class
   before any session (seat 366 §5).
3. **Owner declared decision** naming scope, band/hour cap,
   solver variant (frozen cap 1 vs tiled cap 3 — tiling itself
   needs re-freezing and re-proof before it reprices anything),
   rank order, and the deferred remainder (≥142/≥140 qualifiers
   plus ≤347 inadmissible) recorded in the ledger, not dropped.
4. **Benchmark gate:** the b=26 pricing assumption proven at the
   bench before the ≈2^34-class per-fragment cost is spent
   (seat 366 next-step; agent-319 prerequisites via seat 369).
5. **Placement scope declared in advance:** ungated interior
   vs prefix/tail gate-passers priced at their own counts;
   post-hoc inclusion after a null is a new run (seat 369 §5).

Until then the correct programme statement is: **R4 L=34,
F_unique=490, qualifiers ≥143 via the sole D4-flagged
`post_text_token` route, multiplicity route measured 0, tier
deferred (not empty, not closed), priceable only, no run
authorised.** Weights K 6.4 / P 5.5 / N 88.1 unmoved — a census
count and a row flag are sizing, not signal (seat 361 §4).

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED.

## Next step (exact)

Coordinator: carry §1's table and the §5 prerequisites into the
Batch-45 synthesis (seat 450) and Run C decision pricing
(seat 447) verbatim, lower-bound caveat attached; schedule the
label-reconciliation artefact (§1/§5.2) as a named open item
rather than letting 143 harden into an exact count by repetition.
No R4 session, census re-run, or admission change is authorised
by this seat. No author contact.
