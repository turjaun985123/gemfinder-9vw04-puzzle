# Agent 318 — Run B session pack: R1/R1b/R2 counts, own census assertion, sequencing after Run A

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Design/pack only:
no search, no local run, no candidate/fragment/scalar constructed
or oracle-checked, no author contact, no shared-file edit, no
commit from this seat. Counts, lengths, placements and family
labels only — **no fragment strings**.

Assignment: `agents/ROSTER4.md` seat 318 (batch 32, MITM Run A/B
readiness + owner session pack). Sources read: agent-210 (frozen
Run A spec §3/§4, reading rules §6), agent-220 (tiers R0–R6,
decision rules D1–D8, Run B definition §6), agents 211–215/218/219
(census families, L37–44 attainability, dedupe), agent-228 (exact-
declared L37–40 grey slice + measured-gate design), agent-295
(grey/fragment verdict v3: expansion tiers still unpriced on
measured unique counts), batch-21/22/23 READMEs (CI verdicts and
anchors). Sibling seats 311–317/319/320 were not landed in
`experiments/batch-32/` at writing; nothing from them is quoted
or assumed — where their verdicts change this pack, the dependency
is named as a gate, not filled in.

## Verdict up front

1. **Run B is defined but not yet launchable as a priced session.**
   Run B = **R1 + R1b + R2** (agent-220 §6), one declared expansion
   run with its **own** census assertion, never merged into Run A's
   counts or verdict. But the measured, deduplicated
   `F_unique` per (family, length) row that agent-220 §2 required
   is **not in the record this seat can cite**: batch-22 README
   publishes the anchors (F = 169 real vs controls 202/254/267/228)
   and two bookkeeping facts — seat-211 expansion **truncated at
   cap**, dedupe duplicate excess in the real F (**161**) — and
   agent-295 §1 states the consequence plainly: R1/R1b/R2 remain
   "ranked by design, not yet priced on measured unique counts".
   Therefore every Run B `--expect-*` value below is **UNSET, not
   zero**. Unset ≠ 0: a row with measured `F_unique = 0` is closed
   (D1); a row with no measured count is unranked and unsearchable
   until the coordinator fills it from CI artefacts (batch 37,
   seats 361–370, is the rostered finalisation). No count in this
   pack is estimated or interpolated.
2. **Sequencing is already decided and this pack does not move it**
   (agent-220 §6): Run A (R0) first, unmutated; Run B after Run A
   completes, in the same owner session only under the conditions
   in §4 below, otherwise a following session; Run C (R3/R4) only
   on a separate owner decision after Run B's verdict (seat 319
   prices that decision; it is not part of this pack). A hit or
   relation hit in Run A cancels Run B outright.
3. **What this pack freezes** is everything except the numbers:
   tier definitions and execution order (§1), the exact count
   table the coordinator must fill and the pricing/band rules
   applied to it mechanically (§2), Run B's own census-assertion
   tuple, preflight, exit codes and report-back fields (§3), and
   the sequencing decision tree (§4). Once §2 is filled from CI
   and §3's tuple is frozen in the repo, Run B needs no further
   design — only the owner-session gates.

## 1. Tier definitions and execution order (agent-220 §4, agent-228 amendment)

Execution order inside Run B: **R1 → R1b → R2**. A tier starts only
if the previous tier completed or was formally deferred under D7
(cut from the bottom of rank order, searched/deferred counts
recorded, deferred ≠ closed). Execution grouping is by `(L, p)`:
one baby build serves every family row at that length and
placement; family order decides admission under a budget cut, it
does not create per-family baby builds. Within a row, motivated
placements first (centred `p ≈ (52−L)/2`; mask-aligned where a
family declares one), then remaining ungated placements — order
inside a row is interruption insurance only; a closure claim
requires the whole declared set completed.

- **R1 — new length 37–40, all real families, ungated placements**
  `p = 2..45−L` (P = 7/6/5/4 at L = 37/38/39/40; every Base58-clean
  fragment attainable, agent-218). Order L = 40, 39, 38, 37
  (cheapest first), family prior within length:
  grey > post-text/token-frame > scan-semantics > mirror/dihedral
  (ordering under interruption, not a probability claim; overridden
  by cost whenever tiers would mix budget bands). Grey slice
  re-ordered by declared status per agent-228: exact-declared L40
  grey first, then exact-declared L39/38/37, then prefix-derived
  L37–39 rows (seat-211 tier B) **minus any prefix subsumed by an
  exact longer string** (D6: searching the longer at `p` and
  nulling closes the shorter at the offset placement; the converse
  is false). Gate-passing prefix (`p = 0,1`) and checksum-tail
  (`p = 46−L..52−L`) placements append to R1 **after** the ungated
  set, priced by their own measured gate-passer counts per
  `(L, p)` (agents 216/218/228) — never by expected pass rates
  where a measured count exists, and a gated placement with zero
  passers is closed for those extracts with no search (D3).
- **R1b — new length-36 families not in R0.** L36 rows from
  batch-22/23 families (scan 213, mirror/dihedral 214,
  post-text/token-frame 215, and any batch-23 yield routed through
  dedupe per agent-230/295) that are **not** in R0's grand union.
  Searched at `p = 2..9`, same per-fragment pricing as R0, own
  `--expect-*` counts. They never join R0 retroactively. Rows
  already closed by Run A's null (same unique fragment, L36,
  `p = 2..9`) are removed from R1b with the removed count recorded
  (D6) — this removal can only be finalised **after** Run A's
  verdict, which is one reason R1b cannot be frozen into Run A's
  session spec.
- **R2 — length 41–44, gate-passers only.** Cost is trivial;
  attainability is the filter. Ungated placements exist only at
  L41 (`p = 2..4`), L42 (`p = 2..3`), L43 (`p = 2`); L44 has none —
  every L44 row is gate-first (agent-218: gate 14.79% at `p = 1`,
  3.85% at `p = 2`, ≈0.39% tail floor, 0.255% at `p = 0`). A row
  with zero gate-passers at every placement is closed for those
  extracts with no search (D3) — the strongest cheap verdict in
  the pack. Route per agent-218: at `L ≥ 42` direct enumeration
  of matching scalars (full-WIF filter, no baby table, no x-only
  relation hole) is the better engineering choice even where MITM
  wins on raw ops; `L = 44, p = 1` is direct-oracle outright
  (≈2 candidates). R2 runs last not because it is expensive — it
  is the cheapest tier — but because exactness prior falls with
  length (agent-220 §4); it does not jump R1/R1b if gate-pass
  counts turn out large, since all three fit one session at any
  plausible census count (§2 bands).

Controls (M/G/N/shuffled, seat 212) appear in **no** tier. Their
only role is the D4 reordering signal inside a cost tier
(Poisson/binomial upper tail < 0.001 after Bonferroni across all
(family, length) cells; denominators mandatory; no flag demotes
or removes an `F > 0` row) and one of the two R4 admission routes
— R4 is Run C, out of scope here. Multiplicity ≥2 across
independent families promotes within tier (D5); identical unique
fragments are searched once, at the highest tier any of their
rows reached (D6).

## 2. Counts: what is known, what is UNSET, and the pricing applied when filled

### 2.1 Known anchors (the only measured counts this pack may quote)

| Quantity | Value | Source |
|---|---|---|
| R0 grand union (Run A, for overlap accounting only) | distinct 1586, tier-1+2 F = 66, grand F = 169, truncated 0 | agent-210 §3/§4; batch-22 CI `48926232343` GREEN reproduced F = 169 |
| Control grand F (attribution baseline, never searched) | M202 / G254 / N267 / shuffled228 | batch-22 README; agent-295 §1 |
| Seat-211 expansion (L29–40, tiers A+B) | **truncated at 20,000 cap** → all its row counts are lower bounds, closure scope void (D2) | batch-22 README; agent-220 D2 |
| Dedupe duplicate excess, real F | 161 → gross counts price nothing; only `F_unique` prices | batch-22 README; agents 219/220 |
| Batch-23 residual aggregate | generated 71,777, checked 35,239, duplicates 36,538, truncated 0, hits 0 (9 cells null as enumerated; per-cell R1b yield not published) | batch-23 README, CI `48926512066` GREEN |

Everything else about R1/R1b/R2 size is **UNSET** in the citable
record: no per-(family, L) `F_unique`, no overlap/subsumption
matrix totals, no measured gate-passer counts per `(L, p)` for
the expansion families (agent-228's script computes the grey
exact slice in CI, but its `union`/`gate`/`ranking` rows are not
recorded in the batch-23 README), and no R2 supply census at all
(no declared L41–44 configs exist on record; seat 127's declared
40-char extracts are the longest declared supply, agent-218 §4 —
R2 rows therefore start empty-by-supply unless a family in
211–215/228 actually offered L41–44 strings, which the filled
table must state explicitly rather than assume).

### 2.2 The table the coordinator fills (one row per family × length)

Families: grey exact-declared (228), grey prefix-derived
(211 tier B), scan-semantics (213), mirror/dihedral (214),
post-text + token-frame (215); R1b adds the L36 rows of the same
families plus any deduped batch-23 yield. Per row, counts only:

| Field | Why it is required |
|---|---|
| distinct generated, distinct censused, `truncated` | truncation voids closure scope (D2); a truncated row is priced as admitted but never quoted as closed |
| `F_clean` (distinct Base58-clean) | sizes the row before dedupe |
| `F_unique` after cross-family dedupe + subsumption removal + R0-overlap removal (R1b) | **the only F that prices** (agent-220 §1); family rows report novel contribution so tier totals are unions, not sums of gross |
| multiplicity histogram (counts) + D4 control-excess flag | within-tier promotion only (D4/D5) |
| gate-pass counts per gated placement `p ∈ {0,1} ∪ tail`, per `(L, p)` | `P_eff` and per-placement priced count (§1 appends; all of R2) |
| `P_eff`, baby log2 `b`, giant/direct exponent, budget band | mechanical pricing, §2.3 |
| searched / deferred counts | filled at run time; deferred recorded, never silently dropped (D7) |

A row missing any field is **unranked**, listed as such with the
missing field named. The coordinator does not estimate it
(agent-220 §2). If seat-211 truncation still bites any R1 row,
that row's census is re-run split or with a raised cap in CI
until `truncated = 0` before any closure claim may quote it;
searching the admitted subset first is allowed only if the run
record declares the lower-bound scope in those words.

### 2.3 Pricing and budget bands (fixed now, applied mechanically)

Per agent-220 §1, for a row of length `L` (free-checksum superset
measure, agents 190/204):

```
log2 M(L)        ≈ 256 − 5.858·L          (L=36 → 45.113)
giant exponent G  = log2 F_unique + log2 P_eff + log2 M(L) − b
baby builds       = P_eff · 2^b  insertions   (one build per placement)
total exponent    = logsumexp(log2 P_eff + b,  G)
```

`b` chosen per `(L, p)` group to minimise the total, capped at
`b ≤ 26` (2 GiB hash; owner PC ≈6.7 GiB usable) and at the useful
cap `2^b ≤ M/R`; for `L ≥ 38` the optimum `b` is far below 24 —
do not build a large table to search a small measure. Residue
factor `R = 2^max(0,p−12)` does not raise optimum cost
(agent-204) but survives as `F·R` giant-stream seeds, counted in
the run record for any gated `p > 12` row (R1 L37 tail, R2 tail
rows). Direct-route rows (R2 `L ≥ 42`, `L = 44, p = 1`) price as
`F_unique · 2^μ_s` candidate checks instead (agent-218 §3) and
report planned/completed candidate counts, not giant steps.

Budget bands, fixed by agent-220 §1: total exponent **≤32** =
same-session (Run-A class); **32–35** = deliberate long session,
owner approval + benchmark projection required; **>35** = no
union run — subset by rank until ≤35 or defer (D7). Scale
reference from agent-220's frontier table (`b = 26`, ungated
placements, `F_max` for `G ≤ 32`): L37 ≈63k, L38 ≈4.2M,
L39/L40 huge, L36 ≈947 — i.e. R1 is cheaper than Run A at any
plausible census count and R1b is Run-A-class per fragment, so
the realistic failure mode is not cost but **unfilled counts**.
If a single row's measured `F_unique` pushes its tier above 32,
that row alone drops to the 32–35 rule; the rest of the tier
does not wait for it.

Two sibling dependencies change price, not counts, and must be
settled before the tuple in §3 is frozen — silence means the
frozen agent-210/220 spec stands (agent-300 batch-32 entry gate):
seat 312 (negation-tiling repricing, agent-289: giant side
≈1.88× cheaper at same baby size; counts and null scope
unchanged) and seat 313 (checksum/tail gate integration,
agents 282/205). Whichever solver spec seats 311–317 evidence as
CI-green is the spec Run B runs; this pack does not pre-adopt
either change.

## 3. Run B's own census assertion and session spec

Run B asserts its own census, separately from Run A's
`1586/66/169` tuple, in the same flag discipline as agent-210 §4.
Inputs are counts and public parameters only; fragments are
regenerated privately in memory from the declared configs, the
target is read from `data/puzzle.json`, every output line is a
count, a rate, a size, or a verdict token, and checkpoint/report
files live outside the repo. The assertion tuple, frozen in the
repo by the coordinator once §2.2 is filled (placeholders are
UNSET until then — a session must not start with a placeholder):

```
per (tier, family, L, placement-class ∈ {ungated, prefix-gate, tail-gate, direct}):
  distinct_generated, distinct_censused, F_clean, F_unique,
  truncated, gate_passers (gated classes), P_eff,
  planned_giant_steps | planned_direct_candidates
tier totals: R1 F_unique union, R1b F_unique union, R2 gate-passer union
global checks: R1b ∩ R0 removed count; subsumption-removed count;
  duplicate excess; controls searched = 0; truncated total
```

Preflight, in order, all counts-only, mirroring agent-210 §4
steps 1–3 with Run B's tuple substituted:

1. **Census assertion** (`--census-only` shape): regeneration
   reproduces every tuple value exactly, including
   `truncated = 0` for any row whose closure will be claimed.
   Any mismatch aborts before search (exit 3). **Never adjust
   `--expect-*` on the owner PC to make the run start** — a
   mismatch means the regenerated set is not the censused set;
   reconcile generation in CI (agent-210 §6).
2. **Synthetic self-test**: planted synthetic fragments recovered
   at one ungated placement per R1 length class, one R1b L36
   placement, one gated placement (pass and fail legs), and one
   direct-route R2 case; a synthetic wrong-fragment null;
   a synthetic relation collision classified `RELATION_HIT`
   (x-only MITM rows; direct rows have no parity hole but report
   under the same sealed token). Counts only, no real fragments.
3. **Benchmark gate**: measured giant-step rate and peak RSS on
   synthetic data project R1 + R1b + R2 (priced per §2.3 at the
   frozen spec) inside the owner-approved session window and
   under the RSS cap. Seat 316 owns the measurement protocol;
   this pack requires only that the projection use the measured
   rate, not the §2.3 model, and that an over-window projection
   stops for re-planning as a declared decision (subset by rank
   per D7, or split R1b to a following session) — never a silent
   multi-day start.
4. **The run**: tiers in §1 order, grouped by `(L, p)`,
   checkpointed per group (counts/indices only, atomic writes,
   seat-209 protocol as re-verified by seat 317). Resume is the
   same command with `--resume`; completed + resumed step counts
   must sum exactly to planned per group, or that group is
   reported incomplete, never null.

Exit codes, frozen by agent-210 §4 and reused unchanged:
`0` = completed null (**all** declared tiers/groups completed,
completed = planned); `2` = `HIT` or `RELATION_HIT` (bare token,
counts only, stop immediately, sealed-hit protocol: verify
locally against pubkey + derived address, only token + counts
leave the machine, key never printed/committed/logged, hitting
tier/family/fragment not reported); `3` = precondition failure
(census mismatch, self-test failure, RSS cap, checkpoint
inconsistency — no verdict); `4` = interrupted with valid
checkpoint (resumable, no verdict). A run that completes R1 but
defers part of R1b/R2 under D7 is **not** exit 0 for Run B as
declared; it reports per-tier completion with searched/deferred
counts, and the deferred remainder stays open.

Report back to the coordinator, exactly: commit, solver spec
(frozen vs tiling/gate-integrated, per seats 312/313), tier
totals asserted, per-group `P_eff`, baby entries per placement,
planned vs completed giant steps (or direct candidates),
collisions by class (hit/relation/filtered counts), deferred
counts per row, elapsed seconds, peak RSS MiB, exit code, verdict
token. Nothing else leaves the owner PC. Run B's record is filed
separately from Run A's; the two verdicts are never summed into
one closure sentence.

## 4. Sequencing after Run A (decision tree, pre-registered)

- **Run A hit / relation hit (exit 2):** puzzle solved; Run B is
  cancelled, not postponed. Sealed-hit protocol governs; no
  expansion tier is searched "for completeness".
- **Run A incomplete / census mismatch / self-test or benchmark
  failure (exit 3/4, or completed ≠ planned):** Run B does **not**
  start. It shares Run A's solver, census-regeneration path and
  checkpoint protocol, so an unevidenced Run A leg is an
  unevidenced Run B leg. Fix/reconcile in CI, resume or rerun
  Run A, then re-enter this tree. Partial Run A completion closes
  only the placements/fragments its checkpoint proves, quoted
  with exact counts (agent-210 §6), and R1b overlap removal uses
  only that proven set.
- **Run A completed null (exit 0):** R0's 169 extracts are dead as
  L36 fragments at `p = 2..9`, quoted no wider. Then, in order:
  (a) finalise R1b by removing R0-overlap rows with counts (D6);
  (b) confirm §2.2 is filled and §3's tuple frozen — if not,
  Run B waits for the coordinator/batch-37 fill and Run A is
  **not** delayed or re-run to accommodate it (agent-220 verdict
  1: expansion must not delay, resize, or re-count Run A);
  (c) Run B may share the **same** owner session as Run A only if
  all of: tuple frozen before the session starts (not filled on
  the PC), benchmark projection for Run A + Run B inside the
  approved window, owner approval explicitly naming Run B's
  scope separately from Run A's, and separate checkpoint/report
  files. Otherwise Run B is the next session. Same-session is a
  convenience, never a reason to merge counts, checkpoints, or
  verdicts.
- **Pre-emption:** a parameter-bearing breakdown/author answer or
  a bar-passing separation (batch-31 intake, agent-300 §3) that
  yields a new fragment source routes that source through dedupe
  and §2.3 pricing into the appropriate tier **before** the tuple
  freezes; after freezing, it is a new declared run, never an
  ad-hoc append to Run B. Theme/closeness material changes
  nothing (LR = 1).
- **After Run B:** completed null closes exactly the searched
  unique fragments at exactly the searched placements, per tier,
  quoted with those counts and no wider — it does not demote the
  grey-map hypothesis, preimage forms, deferred rows, or
  undeclared configs (agent-220 §6). Run C (R3 L35 subset, then
  R4 L34 if admitted) is a separate owner decision after Run B's
  verdict, priced by seat 319; nothing in Run B's session
  pre-approves it, and R5/R6 (L≤33) have no run.

## 5. What remains open (named, not papered over)

1. §2.2's measured `F_unique` table — the single blocker to a
   launchable Run B. Fill path: coordinator extracts
   `union`/`gate`/`ranking` rows from batch-22/23 CI artefacts
   (scripts 211–215, 219, 228), re-runs any truncated census
   split in CI, applies dedupe/subsumption/R0-overlap accounting;
   batch 37 (361–370) is rostered to finalise exactly this.
2. R2 supply: whether any declared family offered L41–44 strings
   at all. Empty-by-supply is a valid filled result; assumed
   supply is not.
3. Solver-spec freeze (seats 311–317): CI-green commit,
   RELATION_HIT evidence, tiling (312) and tail-gate (313)
   adopt-or-not, synthetic recovery (314), negative control
   (315), benchmark protocol (316), checkpoint/sealed-hit (317).
4. Owner approval for the Run B session itself, with scope stated
   in advance — separate from Run A approval (§4).

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. No count in
this pack beyond §2.1's cited anchors is measured; every Run B
`--expect-*` value is UNSET until the coordinator fills §2.2 from
CI artefacts.

## Next step (exact)

Coordinator: (1) fill §2.2 verbatim from batch-22/23 CI outputs —
no estimated cells — re-running truncated censuses split in CI
until `truncated = 0` or declaring lower-bound scope per row;
(2) apply §2.3 pricing and D1–D8 mechanically, record
searched/deferred admission per row; (3) freeze §3's assertion
tuple in the repo alongside seats 311–317's gate evidence;
(4) owner runs Run A per its frozen spec, then Run B under §4's
tree — same session only if all four same-session conditions
hold. Seat 320's synthesis should carry Run B's status in one
line: **defined and sequenced, counts UNSET, not launchable
until §2.2 is filled and frozen.**
