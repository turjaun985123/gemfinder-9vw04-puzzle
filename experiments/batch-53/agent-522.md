# Agent 522 — Gross F_clean recovery R1/R3/R4/R5/R6 (ROSTER6, Batch 53)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Bookkeeping /
artefact recovery only: no enumeration, no oracle query, no local
build/test/grind, no author contact, no candidate/fragment/scalar
string reproduced, no shared file edited, no commit.

## 1. Sources and method

- `experiments/batch-45/agent-448.md` §1–§2: gross F_clean for
  R1 L40–37, R3 L35, R4 L34, R5 L33–29, R6 L24–28 was **UNSET**
  in the published record; filling it "requires the CI census
  rows (361 script output) or a new CI census — not arithmetic
  on this table" (448 §2, Next step). UNSET ≠ 0; never
  zero-filled or estimated (448 rule 2).
- `experiments/batch-37/README.md`: names the census run —
  **CI 48933814407 GREEN** first push, seats 361–368 census all
  pass, truncated=0 everywhere; measured F_unique R1
  336/338/346/348, R3 479, R4 490, R5 499..558.
- `tools/ci/check_361_tiers.py` (read only): prints per
  (family, source, length) `cell … F_clean=… truncated=…` rows
  for families grey_exact / grey_prefix / post_token /
  mirror_dihedral, lengths 29–44 (family-dependent), plus
  `union … F_unique=…` and `novel …` rows. Scan-semantics is a
  non-additive sub-row inside grey and is **excluded** here.
  R6 L24–28 has no census supply in this script; it prints
  `tier_row tier=R6 lengths=24..28 F_unique=UNSET
  note=excluded_seat217_no_census_in_this_script`.
- Batch-37 seat definitions: gross F_clean = distinct
  Base58-clean count for a (family, length) row before
  cross-row dedupe (agent-370 §2.1; agent-369 §3.3), and the
  gross→unique bridge is `Σ F_clean over rows − duplicate
  excess − subsumption-removed − R0-closed-removed =
  F_unique union` (agent-369 §4 identity 3). Per tier/length
  gross below is therefore Σ over the four real-source family
  cells at that length — arithmetic on recovered measured
  cells, labelled as such. Controls are excluded (never
  searched, D4 baseline only). Gross prices nothing; F_unique
  prices (448 rule 1).
- CI log recovery (read-only, run id named in repo):
  `gh run view 48933814407` → status completed, conclusion
  success, headSha `0a3009c8c99025cfa5a42694608deabd2bdc6de6`,
  workflow `verify`; `gh run view 48933814407 --log`, step
  "Batch37 seat 361" (`python tools/ci/check_361_tiers.py`).
  That step printed `total census_objects_admitted=279588
  cap=10000000 truncated=0 oracle_checked=0 hits=0`,
  `anchors r0=ok real_F=169 controls_F=202,254,267,228`, and
  `final truncated=0 … oracle_checked=0 hits=0`. Every cell
  quoted below had `truncated=0` and
  distinct_generated = distinct_censused.

## 2. Recovered gross F_clean, per tier/length (real source)

Family order: grey_exact / grey_prefix / post_token /
mirror_dihedral. F_unique is the same step's `union` row,
cross-checked against batch-37 README / agent-448 §1 (exact
match at every length). Duplicates removed = gross − F_unique
(cross-row dedupe excess only; no subsumption/R0 term applies
to these rows in the 361 accounting).

| Tier | L | grey_exact | grey_prefix | post_token | mirror_dihedral | **Gross F_clean (Σ cells)** | F_unique | Gross − F_unique | State |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| R1 | 40 | 122 | 93 | 127 | 29 | **371** | 336 | 35 | recovered |
| R1 | 39 | 0 | 181 | 128 | 29 | **338** | 338 | 0 | recovered |
| R1 | 38 | 0 | 187 | 130 | 29 | **346** | 346 | 0 | recovered |
| R1 | 37 | 0 | 187 | 132 | 29 | **348** | 348 | 0 | recovered |
| R3 | 35 | 0 | 310 | 139 | 30 | **479** | 479 | 0 | recovered |
| R4 | 34 | 0 | 316 | 143 | 31 | **490** | 490 | 0 | recovered |
| R5 | 33 | 0 | 319 | 148 | 32 | **499** | 499 | 0 | recovered |
| R5 | 32 | 10 | 323 | 152 | 32 | **517** | 508 | 9 | recovered |
| R5 | 31 | 0 | 330 | 160 | 32 | **522** | 522 | 0 | recovered |
| R5 | 30 | 0 | 343 | 167 | 33 | **543** | 543 | 0 | recovered |
| R5 | 29 | 0 | 352 | 172 | 34 | **558** | 558 | 0 | recovered |

Source for every cell value above: CI 48933814407 log, step
"Batch37 seat 361", `cell family=<family> source=real
length=<L> tier=<tier> … F_clean=<value> truncated=0` rows
(identically repeated in that step's `novel family=<family>
source=real length=<L> F_clean=<value> …` rows).

Reconciliation of the two non-zero excesses, same log step:
`overlap length=40 family_a=grey_exact family_b=grey_prefix
intersection_F=35`, all other L40 family pairs
intersection_F=0 → 371 − 35 = 336 = F_unique.
`overlap length=32 family_a=grey_exact family_b=grey_prefix
intersection_F=9`, all other L32 pairs 0 → 517 − 9 = 508 =
F_unique. At every other length above gross = F_unique, i.e.
measured zero cross-family clean overlap in this census —
a measured result, not an assumption. (The step's
`multiplicity … hist_1_2_3=<F_unique>,0,0 ge2=0` rows are
consistent: multiplicity counts independent paths, grey
exact+prefix being one path, so the L40/L32 exact∩prefix
excess does not appear there.)

Notes on measured zeros inside the table: grey_exact
F_clean=0 at L39–37, L35–33, L31–29 is a measured cell result
with truncated=0 (distinct_generated > 0 at L39–37; = 0 at
L35–33 and L31–29 in this census), not UNSET and not a
zero-fill. R5 per-length F_unique recovered here
(499/508/522/543/558) also pins the per-length values behind
448's published range 499..558; quoting them remains
subject to the usual lane qualification.

## 3. Carried UNSET (not recovered, not zero)

| Tier | L | Gross F_clean | F_unique | Truncated | State |
|---|---:|---|---|---|---|
| R6 | 28 | UNSET | UNSET | UNSET | carried UNSET |
| R6 | 27 | UNSET | UNSET | UNSET | carried UNSET |
| R6 | 26 | UNSET | UNSET | UNSET | carried UNSET |
| R6 | 25 | UNSET | UNSET | UNSET | carried UNSET |
| R6 | 24 | UNSET | UNSET | UNSET | carried UNSET |

Why: the 361 census script's declared lengths start at 29;
R6 L24–28 was excluded outright (seat 217 via 361/448) and
not censused, and no other artefact read for this seat
publishes a measured R6 gross cell. The CI log itself prints
R6 F_unique=UNSET (quoted in §1). No value is estimated,
interpolated from R5, or zero-filled; UNSET closes nothing
and R6 remains deferred/excluded exactly as in agent-448
§1–§3. Filling R6 would require a new declared CI census,
which this seat does not authorise or run.

## 4. What this changes and does not change

- Supersedes only the gross-F_clean UNSET cells for
  R1 L40–37, R3 L35, R4 L34, R5 L33–29 in agent-448 §1–§2,
  now recovered measured values with source above. All other
  448 UNSET cells (controls F, gate-passer counts, removal
  splits beyond the dedupe excess shown, hash-lane per-cell
  counts, R6) are untouched by this seat.
- No pricing change: gross prices nothing; F_unique,
  truncated=0 (lane-qualified to the batch-37 census),
  admitted/deferred counts, and Run A (NOT STARTED, solver
  UNBUILT, NO-GO, L=36, F=169) are unchanged. No run is
  authorised; weights move by nothing. Deferred rows
  (R3/R4/R5/R6) remain deferred, not closed.
- This seat's recovery is a transcription of a GREEN CI
  artefact; it is not itself CI-verified. If the coordinator
  wants it machine-asserted, that is a separate counts-only
  CI check against the values in §2–§3 — not run locally here.

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. This seat searched
nothing, ran nothing locally, contacted nobody, edited no
shared file, and committed nothing. Only file written:
`experiments/batch-53/agent-522.md`.

## Next step

Coordinator: carry §2 gross values (R1 371/338/346/348,
R3 479, R4 490, R5 499/517/522/543/558) as recovered from
CI 48933814407 seat-361 cells, and R6 L24–28 gross/F_unique/
truncated as UNSET carried. No other tier state changes.
