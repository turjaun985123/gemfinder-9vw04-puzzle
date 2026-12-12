# Agent 369 — Deferred-row ledger: deferred ≠ closed, per-row counts (pre-registration)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Ledger-format seat only: no local run, no search, no candidate,
fragment, or scalar constructed or oracle-checked, no author
contact, no shared-file edit, no commit from this seat. Counts,
lengths, placements, tiers, and family labels only — no fragment
strings. This file **pre-registers the ledger format before the
sibling counts exist**, so seats 361–368 and the seat-370 synthesis
fill it mechanically instead of inventing a format around whatever
numbers land.

Sources read: `agents/ROSTER4.md` batch-37 seat list (361–370),
agent-220 (tiers R0–R6/R1b, pricing §1, input contract §2,
placement sets §3, ranked list §4, decision rules D1–D8 §5,
sequencing/reading rules §6), agent-319 (Run C R3/R4 pricing,
deferred-remainder reading rules §4, prerequisites §5, owner
decision form §6), batch-36 README (cumulative 360 agents,
candidates 0, hits 0, NOT SOLVED).

**Sibling status:** `experiments/batch-37/` was empty when this
seat started; some sibling files landed while it was being
written and were deliberately not read, so the format below is
fixed independently of their contents. Therefore **every count
cell in the templates below is `TBD`, and no sibling count is
quoted, estimated, interpolated, or assumed anywhere in this
file.** The only concrete counts cited are already-published
record: R0/Run A frozen at `L = 36`, `F = 169`, `p = 2..9`
(agent-220 §4). Agent-319's scenario landmarks (e.g. R3 subset
cap 116 frozen / 218 tiled at exponent ≤ 35; "subset 116, defer
84" at a hypothetical `F_unique = 200`) are **pricing arithmetic,
not census counts, and must never be copied into a ledger cell**
(§7, anti-example).

## Verdict up front

1. **Deferred is a live state, not a soft closure.** A deferred
   unique fragment is exactly as live after any neighbouring run
   as before it (agent-319 §4). It leaves the ledger only by
   being searched to completion, closed without search under a
   named rule (D1/D3/D6), or excluded under a named rule (R6,
   controls) — never by a synthesis sentence, a null in another
   tier, the passage of batches, or being omitted from a table.
2. **Every deferred row carries three things or it is not a
   ledger row:** a measured count (or `TBD`), a reason code (§2),
   and a named reopening trigger (§5). A row with a count but no
   trigger is a dead end disguised as bookkeeping; a row with a
   trigger but no count is a promise disguised as a result.
3. **`0`, `TBD`, and `NA` are three different values** (§3).
   Measured zero, not-yet-measured, and structurally
   not-applicable must never be collapsed into each other or into
   a blank. Most silent closure fraud in a ledger of this kind is
   a `TBD` that quietly became a `0`.

## 1. State taxonomy: what "deferred" is, and what it is not

Each (row, placement-class) cell sits in exactly one primary
state at any ledger snapshot. Flags (truncated, D4, multiplicity)
overlay states; they are not states.

| State | Meaning | Canonical source |
|---|---|---|
| `UNRUN-FROZEN` | Declared, priced, gated, not yet run; not cut, not declined | R0/Run A (220 §4/§6) |
| `ADMITTED-UNSEARCHED` | In a declared run scope, run not yet completed | Run B/C rows pre-run (220 §6, 319 §5) |
| `DEFERRED-BUDGET` | Priced and ranked, cut by the exponent/hour band; remainder unsearched | R3 remainder, D7 cuts (220 §4 R3, §5 D7; 319 §3) |
| `DEFERRED-INADMISSIBLE` | Measured, but fails its tier's admission gate; unsearched | R4 fragments without multiplicity ≥ 2 or D4 flag (220 §4 R4; 319 §4) |
| `DEFERRED-DEFAULT` | No union/subset lane exists at current bands; held with counts | R5 `L = 29–33` (220 §4 R5) |
| `DEFERRED-DECISION` | Tier/row formally deferred or declined by owner decision, counts recorded | Tier sequencing (220 §4), Run C decline (319 §6) |
| `DEFERRED-GATE-EXCLUDED` | Gate-passers measured but excluded from the declared run scope by declaration | Prefix/tail passers not declared in (220 §3, D7; 319 §1/§5.6) |
| `UNRANKED` | A required input field is missing; row cannot be priced or ranked | 220 §2 input contract |
| `CLOSED-NO-SEARCH` | Closed with certainty without searching, rule named per count | D1 `F_clean = 0`; D3 gate failure; D6 duplicate/subsumption/R0 removal |
| `CLOSED-SEARCHED-NULL` | Searched to completion (`completed = planned`), null | 220 §6, 319 §4 reading rules |
| `EMPTY-AS-RESULT` | Tier admitted zero fragments on measured evidence; zero spend | R4 with 0 qualifiers (220 §4 R4; 319 §3) |
| `EXCLUDED` | Never enters any search list, by design | R6 `L = 24–28`, `L ≤ 23`, token (220 §4 R6); controls (220 §4) |

Boundary rules that the taxonomy exists to enforce:

- **`EMPTY-AS-RESULT` ≠ tier closed.** R4 admitting 0 qualifiers
  closes nothing at `L = 34`: the non-qualifying fragments remain
  on the ledger as `DEFERRED-INADMISSIBLE` with their count. The
  empty tier is the result; the deferred row is the residue.
  Both lines appear, or the ledger is lying by omission.
- **`EXCLUDED` ≠ deferred.** R6 and controls have no reopening
  trigger inside the census programme (220 §4 R6: `L ≤ 23` and
  the token "are not reopened by any census outcome"; controls
  are denominators, never searched). Listing them as deferred
  would manufacture future work the design already refused.
- **`UNRANKED` ≠ deferred.** A deferred row was priced and cut;
  an unranked row was never priced because a field is missing
  (220 §2: "The coordinator does not estimate it"). Unranked rows
  block closure claims for their row; deferred rows block
  closure claims for their fragments. Different blocks, different
  unblocking evidence (§5).
- **`UNRUN-FROZEN` ≠ deferred.** R0's `F = 169` is not a deferred
  remainder and must never be merged into Run B/C deferred
  totals (220 §4 R0, §6; seat 370: "Run A counts unchanged").
  If Run A is ever formally deferred by owner decision, that is
  a new `DEFERRED-DECISION` line with its own date and wording —
  not a relabelling of the frozen line.
- **Truncation is a flag on any state** (D2): `truncated > 0`
  makes every count in the row a lower bound, including the
  deferred count. A truncated deferred row can only grow on
  re-census; its closure scope is void until `truncated = 0`.

## 2. Reason codes (one per deferred row, mandatory)

| Code | Applies to | Rule cited in ledger |
|---|---|---|
| `BAND-CUT` | Rank-ordered subset filled the ≤ 35 (or owner hour) band | 220 §1 bands, D7; 319 §3/§6 |
| `NO-ADMISSION` | R4 qualifier test failed (multiplicity and D4 both absent) | 220 §4 R4, D4/D5 |
| `NO-LANE` | Length priced dead as union/subset at current bands | 220 §4 R5 |
| `OWNER-DEFER` / `OWNER-DECLINE` | Formal tier deferral or Run C decline, wording recorded | 220 §4; 319 §6 |
| `SCOPE-EXCLUDED` | Gate-passers outside the declared placement scope | 220 §3, D7; 319 §5.6 |
| `PREREQ-OPEN` | Run prerequisites unmet (bench, solver proof, prior run) | 319 §5; 220 §6 |
| `FIELD-MISSING` | (Unranked, not deferred) named missing field | 220 §2 |
| `TRUNCATED` | (Flag) counts are lower bounds | D2 |

A deferred row without a reason code, or with a code whose rule
does not apply to its tier (e.g. `NO-ADMISSION` on R3, which has
no admission gate), fails ledger validation (§6).

## 3. Per-row counts template

### 3.1 Cell-value semantics (binding on whoever fills this in)

- `0` — **measured zero** in a landed sibling artefact / CI
  output. The only value that may support an `EMPTY-AS-RESULT`
  or D1 closure line.
- `TBD` — **not yet measured / sibling not landed.** Blocks any
  verdict sentence that would need the number. Never summed,
  never averaged, never treated as 0 in an identity (§4).
- `NA` — **structurally not applicable** (e.g. searched count for
  controls; gate-pass count for an ungated placement class).
  Excluded from identities by declaration, not by silence.
- Blank / `—` / `?` — **forbidden.** Ambiguity between the three
  values above is exactly the failure this ledger exists to
  prevent.
- Estimated, projected, scenario, or "expected" numbers —
  **forbidden in count cells** (seat 361: "no estimated cells").
  Pricing exponents are arithmetic and labelled as such; counts
  are measurements or `TBD`.

### 3.2 Row identity (one row per family × length × placement-class)

Placement-class ∈ {ungated interior, prefix gate `p ∈ {0,1}`,
checksum-tail gate} per agent-220 §3. Gate classes are separate
rows because they are priced separately and can be deferred
separately (`SCOPE-EXCLUDED`); folding them into the ungated row
would hide exactly the deferral this ledger tracks.

| Field | Value |
|---|---|
| Row id | `TBD` (format: `R<tier>-<family>-L<length>-<placement-class>`) |
| Tier / run | `TBD` (R1 / R1b / R2 / R3 / R4 / R5 / R6 / control; Run B / Run C / none) |
| Family | `TBD` (grey / post-text+token-frame / scan-semantics / mirror-dihedral / hash-lane per seat 367 / control M/G/N/shuffled) |
| Length `L` | `TBD` |
| Declared placement set | `TBD` (exact set, e.g. `p = 2..10`; never "interior" alone) |
| Source seat(s) | `TBD` (361–368; §3.4 map) |
| Source CI run | `TBD` |
| State (§1) + reason code (§2) | `TBD` |
| Reopening trigger (§5) | `TBD` (named trigger id, not free text alone) |

### 3.3 Counts block (per row; all cells start `TBD`)

| Count | Definition / rule |
|---|---|
| distinct generated | census input size (220 §2) |
| distinct censused | actually processed; generated − censused must be explained |
| `truncated` | D2 flag count; `> 0` ⇒ all counts below are lower bounds |
| `F_clean` (row, gross) | distinct Base58-clean in this row before cross-row dedupe |
| duplicate excess vs other rows | D6; this row's share, method named (seat 362/363) |
| subsumption-removed | longer fragments closed by a shorter null at `p + d`, pairs counted (D6) |
| R0-closed-removed | R1b only: already closed by R0 null, same unique fragment (D6) |
| `F_unique` (row) | deduplicated count that prices the row (220 §1: gross prices nothing) |
| control distinct + control `F_clean` | same length, denominators mandatory or no D4 flag (D4) |
| D4-flagged count | upper tail < 0.001 after Bonferroni, or `0` measured, or `TBD` |
| multiplicity histogram | counts at multiplicity 1 / 2 / ≥ 3, independence as seat 362/365/366 defines it (D5) |
| gate-pass / gate-fail (gate rows) | per placement class; pass is never signal (D3) |
| `P_eff` declared / `P_eff` searched | placements in declared scope / actually completed |
| admitted | unique fragments admitted to the declared run scope |
| searched (unique, all declared placements) | completed only; planned ≠ searched |
| partially searched (unique) | searched at a proper subset of declared placements — **not closed** |
| **deferred (unique)** | **the headline count of this ledger** |
| closed-no-search, by rule | D1 / D3 / D6 sub-counts, never one blended number |
| total exponent (arithmetic) | 220 §1 model, solver variant named (frozen / tiled-if-adopted, 319 §1) |
| rank cut position | R3/D7 rows: last admitted rank + ranking keys used (family prior, multiplicity, control excess) |

Two counting units, both mandatory, never interchanged:

- **Unique fragments** — the closure unit. A fragment is closed
  only when searched at *all* declared placements (or closed by
  D1/D3/D6). Partially searched fragments count as deferred for
  their unsearched placements and appear in both the
  partially-searched line and the pair count below.
- **Fragment×placement pairs** — the work/claim unit.
  `declared pairs = searched pairs + deferred pairs +
  gate-closed pairs`. A motivated-placement-only run (319 §3)
  defers the remaining pairs by declaration; quoting its null
  without the deferred-pair count overstates the closure by
  exactly that factor.

### 3.4 Sibling map: who supplies what (no counts assumed)

| Seat | Ledger input it owns | Rows affected |
|---|---|---|
| 361 | Final ranked tier table, measured cells only | all tiers; row identity + exponents |
| 362 | R1 dedupe, overlap/subsumption accounting (D6) | R1 duplicate/subsumption lines |
| 363 | R1b dedupe vs R0 | R1b R0-closed-removed line |
| 364 | R2 gate-passer pricing, direct-enumeration crossover | R2 gate rows; searched-unit note if direct enumeration replaces MITM |
| 365 | R3 admission at measured `F_unique`, deferred count | R3 admitted/deferred split, rank cut |
| 366 | R4 admission routes or empty-as-result | R4 admitted vs `DEFERRED-INADMISSIBLE` split |
| 367 | Complementary hash lanes in tier pricing | any hash-lane rows; if a lane is priced out, its row is deferred with reason code, not dropped |
| 368 | Tail-attainability gates `p = 10..16` final pricing | tail-gate rows, `SCOPE-EXCLUDED` candidates |
| 370 | Synthesis: gross-vs-unique, Run A unchanged | reconciliation against §4 identities |

If a sibling lands without a field this template requires, the
cell stays `TBD`, the row is `UNRANKED`/`FIELD-MISSING` for that
field, and seat 370 names the gap. The gap is never back-filled
from agent-319 scenarios, agent-220 frontier tables, or another
row's ratio.

## 4. Accounting identities (mechanically checkable)

A filled ledger is valid only if all of these hold with measured
values; any identity containing `TBD` is *pending*, not passed.

1. **Row partition:** `F_unique = searched-all + partially
   searched + deferred-unsearched + closed-no-search`, with the
   four buckets mutually exclusive per fragment. (Gate-failed-at-
   every-placement fragments sit in closed-no-search/D3;
   gate-failed at some placements only reduce that fragment's
   declared pair count.)
2. **Pair partition:** `declared pairs = searched pairs +
   deferred pairs + gate-closed pairs`, per row and summed over
   rows (pairs, unlike unique fragments, do sum across rows of
   disjoint placement classes).
3. **Gross→unique bridge (seat 370's headline):** `Σ F_clean
   over rows − duplicate excess − subsumption-removed −
   R0-closed-removed = F_unique union`. Per-row `F_unique`
   values **do not sum** to the union when families overlap;
   the ledger carries both per-row and union lines plus the
   overlap excess, and any total that sums rows without the
   bridge is invalid.
4. **Deferred union ≤ Σ deferred rows**, equality only if the
   deferred sets are disjoint across families — which must be
   shown by the dedupe artefact (362/363/365), not asserted.
5. **Run separation:** Run A (`F = 169`), Run B, and Run C counts
   are three ledgers sharing a format, never one summed ledger
   (220 §6: expansion "must not be merged into Run A's counts or
   verdict"). A combined "programme deferred" figure, if quoted
   at all, is quoted as a labelled sum of the three union lines
   with overlaps between runs removed by D6 accounting.
6. **Controls never enter searched/deferred/admitted cells**
   (`NA`, not `0`): their counts appear only as D4 denominators.
7. **Truncated rows:** identities may balance arithmetically
   while remaining lower bounds; the ledger prints `truncated`
   beside every such row and the verdict sentence carries the
   lower-bound qualifier (D2).

## 5. What reopens a deferred row (and what does not)

Reopening = moving a row (or a counted subset of its fragments)
from a `DEFERRED-*` state to `ADMITTED-UNSEARCHED` under a new
declared scope. It requires the named trigger evidence **plus** a
declared decision recording scope, counts, band/hour cap, and
solver variant — the trigger alone spends nothing.

| Deferred state | Reopening triggers (any one, with decision) |
|---|---|
| `DEFERRED-BUDGET` (R3 remainder, D7 cuts) | Owner raises band/hour cap (319 §6 form); negation tiling re-frozen **and** re-proven, repricing the cap (319 §1/§3 — arithmetic landmark only until adopted); measured cheaper solver/rate at the bench gate; declared placement restriction (narrows the claim, deferred pairs recorded); new fragment source repricing the row (below) |
| `DEFERRED-INADMISSIBLE` (R4 non-qualifiers) | New independent-family multiplicity ≥ 2 (D5) or D4 flag with denominators, on measured artefacts; owner explicitly waives admission per fragment at its priced cost (319 §3: R4 is judged one fragment at a time). Tiling alone does **not** reopen: it raises the cap, not the admission |
| `DEFERRED-DEFAULT` (R5 `L = 29–33`) | Single fragment at a single declared motivated placement with multiplicity ≥ 3, as its own declared decision (220 §4 R5); owner approves a `2^45`-class budget, re-pricing from `L = 33` first (220 §4 R5) |
| `DEFERRED-DECISION` | New owner decision naming tier, measured counts, hour/RSS caps, bench projection, tiling on/off (319 §5–§6). Silence, elapsed time, and batch count are not decisions |
| `DEFERRED-GATE-EXCLUDED` | Declaration, before the run, including gate-passers at their own priced counts (220 §3, D7; 319 §5.6). Post-hoc inclusion after a null is a new run, not an amendment |
| `UNRANKED` (adjacent, not deferred) | The named missing field supplied as a measured CI artefact; `truncated = 0` re-census where D2 applies. An estimate never unblocks a row |
| Any deferred row | **New fragment source** — parameter-bearing author answer, breakdown yield, or bar-passing separation (agent-319 §4; ROSTER4 pre-emption rule). This creates *new rows* priced on their own counts; it does not retroactively admit old deferred fragments unless the new evidence names them (e.g. supplies their multiplicity or placement) |

**Non-triggers** (recorded so they cannot be argued later): a
null in another tier or run; a gate pass (D3: expected, not
signal); control excess alone outside R4 admission (D4 reorders
within a tier, funds nothing); multiplicity inside one family
(D5: dedupe noise); theme-level author statements or weight
movement in K/P/N; a sibling's scenario table; the row having
been deferred "long enough."

**Closure without reopening** is also a ledger exit, recorded
with its rule: a shorter fragment's searched null closing a
longer deferred fragment at `p + d` via a recorded subsumption
pair (D6 — closure flows short→long only); gate failure on
re-test with corrected attainability (D3/D8); D1 on a re-census
that measures `F_clean = 0` for the exact extract/length. Each
such exit reduces the deferred count by a named sub-count, never
by editing the original deferred line.

**Versioning:** this file is ledger v0 (format only). The first
filled ledger is v1, sourced cell-by-cell to seats 361–368/370
and their CI runs. Post-run updates are v2, v3, … — append-only:
prior deferred counts remain visible with the delta line that
moved them (searched / closed-by-rule / still deferred).
Silently rewriting a deferred count is the one unforgivable
ledger operation; a corrected count carries its correction as a
new line citing the artefact that supersedes the old one
(including D2 re-census supersession).

## 6. Null-meaning boundaries (what a verdict may and may not say)

Binding on seat 370 and on any Run B/C verdict that quotes this
ledger (agent-220 §6, agent-319 §4, restated as ledger law):

- A completed null closes **exactly** the searched unique
  fragments at **exactly** the searched placements, quoted with
  searched **and** deferred counts. For a subset run, the
  deferred count appears in the verdict's first sentence
  (319 §4) — a subset null reported without it is a misreport,
  however accurate the searched count is.
- A null does **not** close, demote, or discount: deferred
  fragments (exactly as live as before); partially searched
  fragments at their unsearched placements; prefix/tail
  placements not declared and searched; other lengths, families,
  or extract forms; the grey-map hypothesis itself; preimage/
  hash-input forms; undeclared configs.
- **Direction matters:** Run A/B nulls close nothing at
  `L = 35/34` (the longer-fragment null does not close shorter
  fragments, D6 converse false) — that residue is precisely the
  R3/R4 deferred ledger. An R3/R4 null retroactively shrinks
  only *recorded* subsumption pairs in deferred longer rows.
- D1 (`F_clean = 0`) closes that exact extract form at that
  length only — not the family, not the hypothesis (220 D1).
- D3 gate failure closes that (fragment, placement) with
  certainty and free; a row gated-and-failed at every placement
  is `CLOSED-NO-SEARCH` with zero search — the strongest cheap
  verdict, and the only deferred-adjacent state that needs no
  session to resolve.
- `EMPTY-AS-RESULT` (R4, 0 qualifiers) says "no fragment earned
  a session," never "`L = 34` is closed." The
  `DEFERRED-INADMISSIBLE` count rides beside it in every quote.
- Incomplete / aborted / census-mismatch runs produce **no
  verdict** (220 §6): searched counts from such a run are
  provisional bookkeeping, fragments stay in their pre-run
  states, and `--expect-*` counts are never adjusted on the
  owner PC to make a run start.
- A hit or relation hit in any run stops everything under the
  sealed-hit protocol (token + counts only; key never printed,
  committed, or logged); the ledger then records the stopping
  state of every row as-is, deferred rows included, without
  retroactive tidying.

## 7. Validation checklist for the coordinator / seat 370

Before any filled ledger is quoted:

1. Every row has identity (§3.2), state, reason code (§2), and
   reopening trigger (§5); every count cell is a measured value,
   `TBD`, or `NA` — no blanks, no estimates, no scenario numbers.
   *Anti-example:* agent-319's "defer 84 / defer 384" rows are
   hypothetical-`F_unique` arithmetic; a ledger containing 84 or
   384 as an R3 deferred count without a seat-365 artefact
   measuring it fails validation on sight.
2. Identities §4.1–§4.3 balance on measured values or are
   explicitly marked pending on named `TBD` cells; union lines
   are not row sums.
3. Run A line reads `F = 169`, `p = 2..9`, unchanged, in its own
   ledger section; no Run B/C count has been merged into it.
4. R4 shows both lines if empty: `EMPTY-AS-RESULT` admitted `0`
   **and** `DEFERRED-INADMISSIBLE` count (or `TBD`).
5. R5 rows are `DEFERRED-DEFAULT` with counts; R6/control rows
   are `EXCLUDED` with `NA` searched/deferred cells — the two
   are not interchanged.
6. Every `truncated > 0` row prints its truncation count and
   lower-bound qualifier; no closure sentence quotes it.
7. Any verdict sentence quoting a subset null carries the
   deferred count in its first sentence (§6).
8. Ledger version, source seats, and CI run ids are recorded;
   corrections are delta lines, not edits (§5 versioning).

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. Cumulative programme
state cited: 360 agents (batch-36 README, CI GREEN); no batch-37
sibling count is quoted in this seat, all ledger count cells
`TBD` by design. This seat moves no K/P/N weight, prices
no tier, and admits no fragment — it fixes the format in which
deferred rows must be reported so that "deferred" can never be
read, summed, or synthesised as "closed."

## Next step (exact)

Coordinator/seat 370: (1) collect seats 361–368; (2) fill one
§3 row per (family, length, placement-class) verbatim from
sibling artefacts — measured values, `TBD` where a field is
missing (row `UNRANKED`, field named), `NA` only where §3.1
allows; (3) run the §7 checklist, including the §4 identities
and the Run-A-unchanged line; (4) publish the filled ledger as
v1 alongside the seat-370 gross-vs-unique synthesis, with every
deferred row's reason code and reopening trigger visible. Until
v1 exists, the correct programme statement is: **deferred-row
format pre-registered; deferred counts not yet measured; nothing
deferred is closed, and nothing unmeasured is zero.**
