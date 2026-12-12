# Agent 526 — R6 recovery attempt + R2 empty-by-supply re-assertion (ROSTER6, Batch 53)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Artefact/CI-log
recovery and bookkeeping only: no enumeration, no oracle query,
no local build/test/grind, no author contact, no
candidate/fragment/scalar string reproduced, no shared file
edited, no commit. Sources read: batch-45/agent-448.md,
batch-37/agent-361.md, batch-37/agent-364.md, batch-37 README,
batch-45 README, and `tools/ci/check_361_tiers.py` (read only,
not run). Counts/hits only. CI is the only judge.

## 1. R6 (L24–28): F_unique and truncated carried UNSET — not recoverable

Recovery was attempted from the published record and the census
script itself; there is nothing to recover, by construction:

- **361 §2** (pre-CI table): R6 L24–28 = "UNSET, not censused by
  this script", excluded outright (seat 217); "no census outcome
  reopens it".
- **`check_361_tiers.py` as committed**: every family length set
  starts at L29 (`grey_exact` 29–44, `grey_prefix`/`post_token`/
  `mirror_dihedral` 29–40). No L24–28 cell is ever generated,
  censused, or truncated-counted. The script's only R6 output is
  a hardcoded line: `tier_row tier=R6 lengths=24..28
  F_unique=UNSET note=excluded_seat217_no_census_in_this_script`.
  Therefore the batch-37 CI log (48933814407 GREEN) cannot
  contain an R6 F_unique or truncated value — the programme that
  produced it never computed one. Fetching that log would only
  re-read the hardcoded UNSET line.
- **Batch-37 README** (post-CI verdict, TIER-TABLE-FINALISED):
  publishes measured F_unique for R1/R1b/R2/R3/R4/R5 and R0
  anchors; no R6 count of any kind. Its "truncated=0 everywhere"
  is scoped to "seats 361–368 census" — R6 was not in that census.
- **448 §1–§2** carries R6 F_unique=UNSET, truncated=UNSET,
  gross=UNSET, controls=UNSET, admitted=0, deferred = F_unique
  (UNSET), status deferred/excluded; pre-registered checker line
  `check_448_tiers: R6 F_unique=UNSET truncated=UNSET`.
  One wording correction to 448's table cell: "(recorded in
  census rows, not quoted in sources)" overstates the record —
  per the script above, no R6 census rows exist. The UNSET state
  itself is correct and is carried unchanged; only that
  parenthetical should not be quoted.

**Carried state (verbatim, unchanged): R6 L24–28 F_unique=UNSET,
truncated=UNSET, gross=UNSET, controls=UNSET, admitted=0,
deferred = F_unique (UNSET), EXCLUDED (seat 217).** UNSET ≠ 0:
R6 is not measured-empty, not closed, and not searched. Filling
these cells would require a new CI census over L24–28 supply —
new work requiring its own decision, since exclusion means no
census outcome reopens the tier (361) and it is memory-bound
infeasible at any F≥1 (448 §2, via 437). This seat authorises
no such census.

## 2. R2 (L41–44): closed empty-by-supply, re-asserted

- **364 verdict**: admitted supply F_in = 0 at every L41–44;
  every census family caps at L40 (211/213/214/215
  `LENGTHS = range(29, 41)`, exact-declared slice L37–40 in 228;
  seat 127's 40-char extracts are the longest declared supply).
  Real gate survivors S = 0 at all 42 placements, planned work
  0, baby builds 0, gate tests on real extracts 0. Run B R2
  `--expect-*` tuple frozen at 0 / 0 / 0 (supply / gate-passers /
  planned units).
- **Batch-37 README** confirms post-CI: "R2 L41-44=0
  empty-by-supply confirmed", truncated=0 in the 361–368 census.
- **448 §1/§3** re-asserts per length L41/L42/L43/L44: gross 0
  by supply, F_unique=0, truncated=0 measured, admitted=0,
  deferred=0, status closed-null (supply); controls UNSET
  (never searched, D4 baseline only — no control count is needed
  to close an empty tier). Batch-45 README: "R2 L41-44: CLOSED
  empty-by-supply, F_unique=0 measured (448)".

**Re-asserted state: R2 CLOSED empty-by-supply, F_unique=0
measured (not UNSET), truncated=0, S=0, planned=0.** Scope of
"closed" is exactly 364's: an empty tier with no admitted rows.
It is not a D3 gate kill, not a completed null over any fragment
set, and closes nothing about undeclared longer extracts.
Reopening trigger stands: a future declared L41–44 config (or a
parameter-bearing author answer supplying one) reopens R2 at
364's finalised prices (direct-first, x ≤ 24 direct / x > 24
MITM, same-session at S=1) as its own declared run — never
appended silently to a frozen Run B tuple. R2 is not a deferred
row: there is no admitted remainder.

## 3. Contrast that must not be blurred

R2 F_unique=0 is a **measured zero** (supply census ran, supply
was empty) and closes the tier. R6 F_unique=UNSET is **no
measurement at all** (excluded before census) and closes
nothing. Quoting R6 as 0, or R2 as UNSET, would each invert the
record. Truncated likewise: R2 truncated=0 measured; R6
truncated UNSET (the lane-qualified "truncated=0" of batch 37
covers seats 361–368 census rows only, 448 rule 3).

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. This seat searched
nothing, ran nothing locally, contacted nobody, edited no shared
file, and committed nothing.

## Next step

Coordinator: carry R6 F_unique/truncated as UNSET (excluded,
seat 217) and R2 as CLOSED empty-by-supply (F_unique=0 measured)
into the batch-53 verdict; do not quote 448's "recorded in
census rows" parenthetical for R6. No CI step is needed for this
seat — both states are already asserted by the batch-37/45
record; any future R6 census or R2 reopening needs its own
declared decision. No run is authorised by this re-assertion.
