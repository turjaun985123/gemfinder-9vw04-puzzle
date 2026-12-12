# Agent 444 — Hash lane H1 per-cell counts recovered from CI log

**Status: NOT SOLVED. Candidates checked by this seat: 0. Hits: 0.**
Counts only; no string, fragment, scalar, key or passphrase is
printed. No lane was re-run, no checker was executed locally, and
no count below is estimated. Priceable only; this seat authorises
no run. Weights unchanged (K 6.4 / P 5.5 / N 88.1).

Sources read: `experiments/batch-37/agent-367.md` (H1 definition,
accounting identities, ledger fields),
`experiments/batch-37/README.md`,
`experiments/batch-23/README.md` (seat 228 complementary hash
lanes; CI run id), `experiments/batch-44/README.md`
(gate-trust limit), plus an in-repo search for
`declared_lanes` / `direct_offered` / H1 per-cell mentions across
`experiments/`, and the read-only CI log of the run named in-repo.

## Verdict up front

**RECOVERED — no longer unpublished.** H1 per-cell counts were
never published in any batch README or seat file in-repo: batch-23
README carries only the 9-script aggregate (generated 71,777 /
checked 35,239 / duplicates 36,538 / truncated 0 / hits 0 /
relation_hits 0), batch-37 README and agent-367 record
"per-cell counts unpublished — recover from CI log or carry
unpublished, no estimates", and seats 373, 392, 395 and 397 repeat
the unpublished carry. No numeric `declared_lanes` or
`direct_offered` row exists in any seat file; the only in-repo
occurrences of those names are the print statements in
`tools/ci/check_228_grey.py` and prose references to them.

The recovery leg seat 367 named was available and was used:
batch-23 README names CI run **48926512066** (GREEN first push).
Its log survives and was read read-only via `gh run view
48926512066 --log` (run conclusion success, workflow `verify`).
Seat 228's `union`, `declared_lanes` and direct-lane harness rows
are transcribed below exactly as printed. The H1 ledger line may
therefore be carried in the full per-cell form of agent-367 §5,
not the one-row unpublished fallback.

Headline result: the complementary hash lane was almost entirely
already covered by the declaring seats. `no_hash = 0` in every
cell, real and control. The only new coverage in the whole row
was **2 real checks** (L40, sha256 lane), exponent `log2(2) = 1`,
already run and sunk in batch 23, hits 0, marginal cost 0.

## Recovered per-cell counts (real source)

`D` = distinct_censused from the `union` rows; `new` by the
agent-367 §2 identity `new = 2D − n_sha256 − n_sha256d`,
cross-checked against `new = D − both_hash + no_hash`. Both forms
agree in every cell. `truncated_census = 0` in every cell.

| L | D | F_clean | hash_only = D−F_clean | n_sha256 | n_sha256d | wif | other | both_hash | no_hash | new |
|---|---|---|---|---|---|---|---|---|---|---|
| 40 | 712 | 122 | 590 | 710 | 712 | 0 | 8 | 710 | 0 | **2** |
| 39 | 192 | 0 | 192 | 192 | 192 | 0 | 0 | 192 | 0 | 0 |
| 38 | 40 | 0 | 40 | 40 | 40 | 0 | 0 | 40 | 0 | 0 |
| 37 | 48 | 0 | 48 | 48 | 48 | 0 | 0 | 48 | 0 | 0 |

Real totals: D = 992, `new_real_total = 2`, exponent 1. The
direct-lane harness row for the real cell reads
`family=direct_real_L40_sha256 generated=2 invalid=0 duplicates=0
truncated=0 checked=2 hits=0 relation_hits=0` — i.e. both offered
checks were actually checked, none truncated, null as enumerated.
There are no direct-lane rows for real L39/L38/L37, consistent
with `new = 0` there (every admitted string already had both hash
lanes declared).

Reading of the lane mix, stated as counts only: at L40 exactly 2
of 712 admitted real strings lacked the sha256 lane while all 712
had sha256d; at L37–39 every admitted string already had both
lanes. The `no_hash` population seat 367 identified as the
potentially new coverage is measured **zero** — the wif-only
population does not exist in this census (`wif = 0` everywhere),
so H1's genuinely new coverage is the 2 single-lane completions
above, not a bulk row. Per agent-367 §2, how those 2 checks split
between clean and non-clean strings remains
`new_checks_clean_split=unknown_from_aggregates`; it is not split
proportionally here.

## Recovered per-cell counts (controls, attribution only)

Controls never enter the search list and are excluded from H1's
price and coverage claim (agent-367 §2); they are transcribed
because seat 373 flagged the per-cell control split as
unpublished. Same identities, both forms agree, truncated 0
everywhere.

| Source | L | D | F_clean | n_sha256 | n_sha256d | wif | other | both_hash | no_hash | new |
|---|---|---|---|---|---|---|---|---|---|---|
| control_M | 40 | 710 | 133 | 708 | 710 | 0 | 8 | 708 | 0 | 2 |
| control_M | 39 | 192 | 0 | 192 | 192 | 0 | 0 | 192 | 0 | 0 |
| control_M | 38 | 40 | 0 | 40 | 40 | 0 | 0 | 40 | 0 | 0 |
| control_M | 37 | 48 | 0 | 48 | 48 | 0 | 0 | 48 | 0 | 0 |
| control_G | 40 | 674 | 100 | 672 | 674 | 0 | 6 | 672 | 0 | 2 |
| control_G | 39 | 192 | 0 | 192 | 192 | 0 | 0 | 192 | 0 | 0 |
| control_G | 38 | 40 | 0 | 40 | 40 | 0 | 0 | 40 | 0 | 0 |
| control_G | 37 | 48 | 0 | 48 | 48 | 0 | 0 | 48 | 0 | 0 |
| control_N | 40 | 680 | 154 | 678 | 680 | 0 | 6 | 678 | 0 | 2 |
| control_N | 39 | 192 | 0 | 192 | 192 | 0 | 0 | 192 | 0 | 0 |
| control_N | 38 | 40 | 0 | 40 | 40 | 0 | 0 | 40 | 0 | 0 |
| control_N | 37 | 48 | 0 | 48 | 48 | 0 | 0 | 48 | 0 | 0 |
| control_shuffled | 40 | 708 | 134 | 706 | 708 | 0 | 8 | 706 | 0 | 2 |
| control_shuffled | 39 | 192 | 0 | 192 | 192 | 0 | 0 | 192 | 0 | 0 |
| control_shuffled | 38 | 40 | 0 | 40 | 40 | 0 | 0 | 40 | 0 | 0 |
| control_shuffled | 37 | 48 | 0 | 48 | 48 | 0 | 0 | 48 | 0 | 0 |

Each control source likewise produced exactly one direct-lane
row, `direct_<source>_L40_sha256`, generated 2 / checked 2 /
duplicates 0 / truncated 0 / hits 0 / relation_hits 0. The
script total `direct_offered=10 direct_cap=20000` reconciles
exactly: 2 real + 4 × 2 controls = 10, far under both the census
cap and the direct cap, so no truncation question arises for H1
as run (agent-367 §4 completeness condition met:
`new_real_total = 2 ≤ 20,000` and `truncated_census = 0` per
cell).

## Ledger form now carried for H1

Per agent-367 §5, with the honesty flags updated by this
recovery:

- H1: family = grey exact-declared, L = 37–40, separate ledger
  row beside the fragment tiers, never a term inside them.
- Per-length real rows as tabled above; row total
  `new_real_total = 2`, exponent 1, tier = H1 (pre-R1, already
  run batch-23 CI 48926512066, null as enumerated, truncated 0,
  marginal cost 0).
- `per_cell_counts_published = 1` as of this seat (recovered from
  the CI log named in batch-23 README; previously 0 in every
  in-repo README/seat file through batch 44).
- `unique_coverage ≤ offered` still applies: "complementary" is
  defined against the captured declaring partition (seats
  101–139) only, so programme-global unique coverage of the 2
  real checks is ≤ 2, with equality unmeasured (agent-367 §1).
  Within seat 228's own run, duplicates = 0 for the real direct
  row.
- Gross-vs-unique (seat 370 form): gross direct offers = 10
  (2 real + 8 control attribution); unique real coverage ≤ 2.
  Controls appear in gross only.
- H1 null closes exactly: complementary sha256/sha256d of
  admitted exact-declared L37–40 grey strings, as enumerated —
  which in the event was 2 sha256 completions at L40 and nothing
  else, the rest already declared. It demotes neither the grey
  hypothesis, nor fragment encodings of the same strings, nor
  hash encodings at other lengths, families or lanes. H2
  (mirror/post-text + prefix-derived complementary lanes) remains
  proposed and unrun; its null must not be merged with H1's, and
  nothing here prices or authorises it beyond agent-367's
  formula.

## Gate-trust limit (batch 44)

Batch-44 README records the census + relation gates as
seat-complete but item OPEN: negative controls A/B/C were not
run, gate items stay open per seat 434 §4, and "gate negative
controls outstanding (CI-dependent pricing states the limit)".
Where that limit applies here: these counts are a direct
transcription of a historical CI log, cross-checked only by the
§2 arithmetic identities and the `direct_offered = 10`
reconciliation — they are not certified by the batch-44
census/relation gates, and any future CI wiring that re-derives
or re-checks H1 figures (e.g. feeding these rows to
`check_367_hash.py`) inherits the outstanding-negative-controls
limit until those controls are observed. The recovery itself
needed no gate and ran no checker.

## Candidates checked / Hits

Checked by this seat: **0**. Hits: **0**. NOT SOLVED. The 2 real
H1 checks are batch-23 spend, counted there, not re-counted here.

## Next step

Coordinator: carry H1 in the final tier table in the per-cell
form above (`per_cell_counts_published = 1`, `new_real_total =
2`, exponent 1, marginal cost 0, `unique_coverage ≤ offered`);
retire the "per-cell counts unpublished" carry in seats
367/373/392/395/397 by reference to this seat rather than editing
those files. No re-run of the lane is needed or authorised; H2
remains a separate declared-seat decision.
