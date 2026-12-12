# Agent 361 — Final ranked tier table from measured census counts (seat-220 step 2)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Census/design only:
no search, no local run, no candidate/fragment/scalar constructed
or oracle-checked, no author contact, no shared-file edit, no
commit from this seat. Counts, lengths, placements and family
labels only — **no fragment strings**. Script:
`tools/ci/check_361_tiers.py` (pure stdlib plus this repo's own
census modules; counts only; not run locally — CI is the judge,
coordinator wires it).

Assignment: `agents/ROSTER4.md` batch 37, seat 361. Sources read:
agent-220 (tier design R0–R6, pricing §1, input contract §2,
placement sets §3, decision rules D1–D8, Run B/C sequencing §6),
batch-22 README + agents/scripts 211–215/219 (census families,
controls, dedupe), agent-228 (exact-declared L37–40, measured
gates), agent-318 (Run B pack: counts UNSET, §2.2 fill table),
agent-319 (Run C pricing: `F_unique` L35/L34 unpublished).

## Verdict up front

1. **On the published record, exactly one tier row is priced on a
   measured deduplicated count: R0.** Every Run B/C row
   (R1/R1b/R2/R3/R4, and the deferred R5 counts) is **UNSET** in
   the table in §2 — not zero, not estimated, not interpolated.
   Batch-22 CI (`48926232343` GREEN) reproduced the L36 anchors
   and recorded two bookkeeping facts (seat-211 expansion
   truncated at its 20,000 cap; dedupe duplicate excess in real
   F = 161), but no per-(family, length) `F_unique`, overlap,
   multiplicity, or gate-passer table was published from it.
   Agents 318/319 state the same gap; this seat does not fill it
   by arithmetic.
2. **This seat's deliverable is the fill mechanism plus the final
   table shape.** `check_361_tiers.py` re-runs the census in CI
   as one deduplicated accounting — disjoint family partitions,
   controls alongside, novel/overlap/multiplicity/D4/gate counts,
   mechanical pricing per agent-220 §1 — and prints every cell
   of the §2 table as a counts-only row. On CI green the
   coordinator transcribes those rows verbatim; until then the
   correct programme state is unchanged: **R0 frozen, Run B/C
   ranked by design, unpriced on measured counts, not
   launchable.**
3. **Two accounting corrections are baked into the script** so
   the filled table cannot double-count: scan-semantics
   (seat 213) is a sub-derivation of the grey partition, printed
   as a non-additive sub-row and excluded from novel/multiplicity
   accounting (D5 independence); post-text controls keep their
   own labels (`post_shuffled`/`post_word_shuffled`, seat 215's
   pool shuffles) instead of being pooled into the M/G/N/shuffled
   denominators, which are a different construction. A
   grey+mirror-only union row is printed for like-for-like
   real-vs-control comparison at union level.

## 1. Measured anchors (the only census counts quotable today)

| Quantity | Value | Source |
|---|---|---|
| R0 grand union, L36, real | distinct 1586, tier-1+2 F = 66, grand F = 169, truncated 0 | agent-210 §3/§4; seat 219 anchors; batch-22 CI `48926232343` GREEN reproduced F = 169 |
| R0 control grand F, L36 (never searched) | M 202 / G 254 / N 267 / shuffled 228 | batch-22 README; agent-318 §2.1 |
| Seat-211 expansion (L29–40, tiers A+B) | truncated at 20,000 cap → its row counts are lower bounds, closure scope void (D2) | batch-22 README; agent-220 D2 |
| Dedupe duplicate excess, real F (L36 census) | 161 → gross counts price nothing; only `F_unique` prices | batch-22 README; agents 219/220 |
| Batch-23 residual aggregate | generated 71,777, checked 35,239, duplicates 36,538, truncated 0, hits 0; per-cell R1b yield not published | batch-23 README via agent-318 §2.1 |

Nothing else about tier size is measured in the citable record.
In particular there is no published `F_unique` at any length
other than 36, no measured gate-passer count for the expansion
families (agent-228's script computes the grey exact slice in
CI, but its rows are not in the batch-23 README), and no R2
supply census (no declared L41–44 configs on record; seat 127's
40-char extracts are the longest declared supply, agent-218).

## 2. Final ranked tier table (execution order, agent-220 §4)

`P_eff` is ungated placement count `p = 2..45−L` (geometry,
agent-220 §3); gated prefix/tail placements append per measured
gate-passer count. `F_max` columns are pricing arithmetic from
agent-220 §1's frontier (`b = 26`), **not census counts** — they
say how large a measured `F_unique` may be before the band
breaks, nothing about how large it is. A cell reading UNSET has
no measured deduplicated count and stays unranked/unsearchable
until the script's CI rows fill it (agent-220 §2: a row missing
a field is unranked, never interpolated). UNSET ≠ 0: measured
`F_unique = 0` would close the row (D1); UNSET closes nothing.

| Rank | Tier / L | `F_unique` (real) | Controls F (M/G/N/shuffled) | `P_eff` ungated | Gate passers | Band rule |
|---:|---|---|---|---:|---|---|
| 0 | R0, L36, frozen Run A | **169 measured** (distinct 1586, truncated 0) | **202 / 254 / 267 / 228 measured** | 8 (`p=2..9`) | not in frozen spec | frozen spec verbatim (agent-210 §4); not re-priced here |
| 1 | R1, L40 | UNSET | UNSET | 4 | UNSET per `p` | `F_max` for G≤32 huge; same-session at any plausible count |
| 2 | R1, L39 | UNSET | UNSET | 5 | UNSET per `p` | `F_max` huge |
| 3 | R1, L38 | UNSET | UNSET | 6 | UNSET per `p` | `F_max` ≈4.2M |
| 4 | R1, L37 | UNSET | UNSET | 7 | UNSET per `p` | `F_max` ≈63k; a row over band drops alone to 32–35 rule |
| 5 | R1b, L36 new families minus R0 | UNSET (union L36 and R0-overlap-removed both UNSET) | UNSET | 8 | UNSET per `p`, on the minus-R0 set | Run-A-class per fragment; own `--expect-*`, never joins R0 |
| 6 | R2, L41 gate-passers + ungated | UNSET (exact-declared supply only) | UNSET | 3 | UNSET per `p` | cost trivial; attainability is the filter |
| 7 | R2, L42 | UNSET | UNSET | 2 | UNSET per `p` | direct enumeration preferred at L≥42 (agent-218) |
| 8 | R2, L43 | UNSET | UNSET | 1 | UNSET per `p` | direct preferred |
| 9 | R2, L44 | UNSET | UNSET | 0 (every placement gated) | UNSET per `p` | gate-first; zero passers everywhere = closed, no search (D3) |
| 10 | R3, L35 subset | UNSET | UNSET | 9 | UNSET (union, before subset cut) | whole union iff G≤35 (`F_unique` ≲116 at `b=26`); else rank subset, remainder deferred with count |
| 11 | R4, L34 admitted only | UNSET; qualifier count (multiplicity ≥2 or D4 flag) UNSET | UNSET | 10 | UNSET (union, before admission) | ≈1 fragment at G≤35, `b=26`, frozen spec; zero qualifiers = empty tier, a result |
| — | R5, L33–29 | UNSET per length | UNSET | 11–15 | UNSET | deferred, no union/subset; single-fragment exception only at multiplicity ≥3 with its own declared decision |
| — | R6, L24–28 | UNSET, not censused by this script | — | — | — | excluded outright (seat 217); no census outcome reopens it |

Family rows behind each union row (grey exact-declared, grey
prefix-derived, post-text/token-frame, mirror/dihedral; scan as
non-additive sub-row) are likewise UNSET per (family, length)
today, including `distinct_generated`, `distinct_censused`,
`F_clean`, `truncated`, novel `F_unique`, pairwise overlap,
multiplicity histogram, and D4 flag. Mirror/post declared
supply ends at L40: their L41–44 supply is **0 by construction
(empty-by-supply)**, printed as such by the script — that is a
measured property of the declared sets, distinct from UNSET.
Grey prefix-derived L41–44 is **not admitted** (R2 is
exact-declared supply only, agent-228 discipline); those cells
are absent, not zero. Controls appear in no tier and are never
searched; their only ranking role is the D4 within-tier
reordering flag and one R4 admission route.

## 3. How the script fills every UNSET cell (CI, counts only)

`tools/ci/check_361_tiers.py`, pure stdlib plus repo census
modules reused for reconstruction (no re-derived semantics, no
oracle contact):

- **Generation partitions** (novel-contribution order = family
  prior, agent-220 §4, with exact before prefix per agent-228):
  `grey_exact` (seat-211 tier A, cross/scan/mask capture,
  L29–44 — L41–44 extends seat 211's range so R2 supply is
  measured from the same declared configs, exact length only);
  `grey_prefix` (seat-211 tier B prefixes, L29–40);
  `post_token` (seat-215 windows + repaired frames via its own
  pool builders; literal frames excluded, never clean);
  `mirror_dihedral` (seat-214 streams via its own
  grid/transform code). Scan-semantics printed as
  `subrow …_nonadditive`, inside grey, never independent.
- **Controls alongside, never merged:** M/G/N/shuffled on the
  identical grey/mirror pipeline; `post_shuffled` /
  `post_word_shuffled` under their own labels. Every `cell` row
  prints real and each control: distinct generated/censused,
  `F_clean`, `truncated`, per family × length, empty cells
  included. `union` + `union_grey_mirror_only` + `novel` rows
  give deduplicated `F_unique` per length and source; `overlap`
  rows give pairwise family intersections (real);
  `multiplicity` rows histogram over the three independent
  paths (grey, post, mirror); `d4` rows give the control-excess
  test per (family, length) with denominators, expected-F
  baseline statistic (a D4 denominator, **not** a census count
  and never a tier cell), Poisson tail, Bonferroni threshold
  across tested cells, flag.
- **R0/R1b:** R0 reconstructed as seat 219 and asserted against
  the §1 anchors (real 1586/169; controls 202/254/267/228) —
  anchor failure in CI means reconstruction drift, stop, do not
  quote the table. `r1b` row prints union L36, R0-overlap
  removed, and minus-R0 `F_unique`; R1b gate rows are computed
  on the minus-R0 set, never on the union still containing R0.
- **Gates:** seat-228's exact integer gate over the
  free-checksum superset, per gated placement
  `p ∈ {0,1} ∪ 46−L..52−L`, union per source/length plus the
  R1b set. Gate failure closes that placement free (D3); pass
  sizes the append row and is never signal. R3/R4 gate rows are
  labelled union-before-subset; the admitted subset's gate count
  belongs to seats 365/366's cut.
- **Subsumption:** summary counts of longer clean fragments
  containing a shorter clean fragment at any offset, per length
  pair (D6 dominated-longer direction), pair-check cap stated.
  Detailed overlap/subsumption accounting remains seat 362's.
- **Pricing:** `tier_row` per §2 row in execution order,
  agent-220 §1 formula, baby `b` minimised under `b ≤ 26`,
  giant/total exponent and band printed; `r3_subset` /
  `r4_subset` rows print admitted count, band-cap count at
  G≤35/`b=26`, searched/deferred arithmetic (deferred ≠ closed,
  D7). The R0 `tier_row` is the pricing model at `b ≤ 26`, not
  a re-freeze of Run A's spec. R4 admitted set = multiplicity
  ≥2 ∪ D4-flagged-cell fragments, counted in `r4_admission`.
- **Caps, stated in the script:** 10,000,000 distinct census
  objects admitted (real before controls, family rank order,
  tier length order, first-seen inside a cell; only clean sets
  retained, so memory is bounded by clean sets plus one
  transient cell); 500,000 gate evaluations; 20,000,000
  subsumption pair checks. Anything beyond a cap prints
  `truncated`/`UNSET` per affected row — a truncated row is a
  lower bound with closure scope void (D2), a truncated gate
  row is UNSET, never partial-as-complete. No string, candidate,
  scalar or key is printed or put in an assertion message.

Reading rules on the filled table are agent-220 D1–D8 unchanged:
`F_clean = 0` closes that exact extract form at that length
only; truncation voids closure quotation until re-run split at
`truncated = 0`; D4 flag promotes within tier and admits to R4,
no flag demotes nothing; multiplicity ≥2 independent paths
promotes, ≥3 is the R5 exception gate; identical fragments
searched once at the highest tier reached, short-null closes
subsumed longer at the offset placement, never the converse;
budget overflow cuts from the bottom of rank order with
searched/deferred counts recorded; sibling pricing contradiction
(seats 362–368) wins over this table's model rows and is
recorded as a declared re-pricing, not drift.

## 4. What this seat does not do

It does not price Run B or Run C today (agents 318/319 remain
the session packs; their `--expect-*` values stay UNSET until
the CI fill), does not admit any R3 subset or R4 fragment
(seats 365/366), does not finalise R1 dedupe/subsumption
(seat 362), R1b-vs-R0 detail (363), R2 crossover (364),
hash-lane integration (367), tail-gate pricing (368), or the
deferred ledger (369) — it supplies the one measured table
those seats refine, and seat 370 synthesises gross-vs-unique
with Run A counts unchanged. It moves no judgement weight:
a census count, clean excess, or gate pass is sizing, not
signal, at every length, exactly as pre-registered since
agent-196.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. The only
measured tier count in this file is R0 (F = 169 real;
202/254/267/228 controls); every other tier cell is UNSET
pending batch-37 CI.

## Next step (exact)

Coordinator: (1) wire `tools/ci/check_361_tiers.py` into
batch-37 CI with seats 362–370's scripts, counts-only artefacts;
(2) on green, fill §2 verbatim from `cell`/`union`/`novel`/
`gate`/`tier_row` rows — no estimated cells, truncated rows
quoted as lower bounds, gate-truncated rows left UNSET;
(3) if the R0 anchors assert red, stop: reconstruction drifted,
the table is not quotable until reconciled; (4) hand the filled
table to seats 362–370 for tier refinement and to the Run B/C
packs (agents 318/319) for `--expect-*` freezing. Owner runs
nothing from this seat: Run A stays frozen and first, Run B
after it, Run C only on its separate decision with measured
counts in hand.
