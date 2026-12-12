# Agent 362 — R1 (L37–40) dedupe + overlap/subsumption accounting vs R0

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Census/accounting
only: no fragment, candidate, or scalar was oracle-checked, no
local run, no author contact, no shared-file edit, no commit from
this seat. This file contains counts, lengths, placements, and
family labels only — **no fragment strings**. Script:
`tools/ci/check_362_r1_dedupe.py`, pure stdlib, cap 200,000
distinct census objects, counts only, never prints a fragment;
coordinator wires it into batch-37 CI.

Assignment: `agents/ROSTER4.md` batch 37, seat 362. Sources read:
agent-220 (tiers R0–R6, D6 overlap/subsumption, §2 input contract:
`F_unique`, overlap matrix, multiplicity histogram, subsumption
pairs), batch-22 README (CI `48926232343` GREEN; anchors F = 169
real vs controls 202/254/267/228; seat-211 expansion truncated at
its 20,000 cap; dedupe duplicate excess in real F = 161), agents
211–215/219 + their scripts (family derivations, R0 reconstruction),
agent-228 (exact-declared grey slice; prefix-derived rows demoted
below exact-declared), agent-318 §2 (R1 `F_unique` still UNSET in
the citable record — this seat is part of filling it, from CI
counts only). Sibling 368 had landed at writing; 361/363–367/369/
370 had not (366 script present, no report), and nothing from them
is quoted or assumed.

## Verdict up front

1. **No R1 count is measured yet.** Every R1 number this seat
   exists to produce — `F_unique(L)` for L = 37–40, gross-vs-unique
   excess, family overlap, subsumption vs R0 — exists only when CI
   runs the script. Until then R1 remains, in agent-318's wording,
   ranked by design and UNSET on measured unique counts. Nothing
   below estimates or interpolates a cell.
2. **R0 is untouched and used only as the subsumption baseline.**
   Frozen Run A: L36 grand union, distinct 1586, `F = 169`,
   `p = 2..9` (agents 210/220). The script reconstructs R0 with
   seat 219's own machinery and asserts 1586/169 plus control
   grand F (M202/G254/N267/shuffled228) after printing; a red
   anchor is reconstruction drift, not a new result. Identity
   overlap R1∩R0 is 0 by length (37–40 vs 36); substring
   containment is the only relation, and it is one-directional
   (point 3).
3. **D6 direction, stated exactly because it decides what may be
   removed:** if a longer clean fragment contains a shorter clean
   fragment at offset `d`, a null on the shorter at `p` closes the
   longer at `p−d` — so a completed Run A null closes each R1
   fragment at ungated placements `p` with `p+d ∈ 2..9` for some
   containment offset `d`, and those (fragment, placement) pairs
   may be removed from Run B with the count recorded. The converse
   is false: a null on a longer R1 fragment closes nothing shorter
   (neither R0 nor a shorter R1 length). Prefix-subsumed-by-longer
   counts are therefore reported as domination/prior accounting
   (agent-228's declared-vs-derived ordering), never as closure.

## 1. What the script reconstructs (declared derivations only)

One capture pass over the declaring seats (seat 196/211 method:
each seat's own `main()`, harness replaced by a capture stub,
lanes recorded, nothing oracle-checked), plus seats 214/215's own
generator functions. No new semantics are invented.

| Family | Derivation (source seat) | Gross offers, per source/L |
|---|---|---|
| `grey_exact` | offered at exactly L by cross 101–120, scan 121–129, mask 131–136/139 (211 tier A / 228) | raw captured offers at L, lane repeats included |
| `grey_prefix` | length-L prefixes, L < len, of per-seat distinct captured strings of length 36–64 (211 tier B) | (per-seat distinct base, L) pairs |
| `scan` | maximal-base prefixes, E2 literal frames excluded (213) | (seat, base, L) triples reaching L |
| `mirror` | prefixes of shaped 40-char dihedral streams (214, its own functions) | 252 = 7×9×4, asserted |
| `post_text` | sliding post-pool windows, identity + lower_0o (215 A) | 2×(268−L), asserted |
| `token_frame` | repaired-token frames, 54 word-boundary middles (215 B) | 54, asserted; literal frames excluded, never clean |

Sources: real + control_M/G/N/shuffled on the identical pipeline
for grey/scan/mirror; post controls are pool shuffles — a
different construction — labelled `post_control_shuffled` /
`post_control_word_shuffled` and never pooled with digit-source
controls. Controls are never merged with real, never searched;
they are the D4 attribution baseline and the subsumption-rate
baseline (§2, last item). Cap 200,000 distinct (source, fragment)
objects, admitted real first (L40→37), then digit controls, then
post controls, family order inside a cell following the novel
order below — a binding cap truncates controls and scan/mirror
before real grey/post rows, and `truncated` is printed per source
with generated counts alongside (D2).

## 2. Rows printed (counts only)

- `family_row` per family × source × L: gross offers, gross clean
  offers, distinct generated/censused, `F_clean`, duplicate excess
  (gross − distinct) and clean duplicate excess. Gross prices
  nothing (agent-220 §1); these rows exist so no downstream sum
  re-imports double-counting.
- `union` per source × L: **`F_unique`** (deduplicated clean count
  across all families — the only F that prices R1), gross/gross-
  clean sums, clean duplicate excess vs gross, ungated placement
  count `P = 7/6/5/4` at L = 37/38/39/40 (`p = 2..45−L`,
  agent-220 §3), and fragment×placement pairs `F_unique × P`.
  `union_total` sums F_unique over L37–40 (lengths are disjoint;
  the sum is a workload total, pricing stays per length) with
  generated/censused/truncated per source.
- `novel` per L, real, in agent-220 family-prior order
  (grey_exact, grey_prefix, post_text, token_frame, scan, mirror):
  novel-F per family, cumulative asserted equal to `F_unique`.
  Novel contribution is order-dependent by construction; the
  matrix below is the order-free record.
- `family_matrix` real, distinct and F_clean, per L: pairwise
  family intersections, diagonal = family distinct/F_clean. This
  is the overlap matrix agent-220 §2 required from seat 219's
  successor accounting, now across the R1 families — including
  the expected structural overlaps (scan ⊂ capture-derived grey
  bases; grey_prefix derived from the same captured strings).
- `multiplicity` per L, real clean union: histogram over 1–6
  families **and** over 1–3 independence groups
  ({grey_exact, grey_prefix, scan} capture-derived / {mirror} /
  {post_text, token_frame} post-derived), plus ≥2 counts for
  both. D5 promotion reads the group count: family multiplicity
  alone overstates independence, since grey_prefix/scan are
  re-derivations of captured bases and the two post families
  share one pool.
- `real_control_overlap` per control × L: control `F_unique` and
  same-length identity overlap with real F_clean. Attribution
  context only; never subtracted from real `F_unique` (seat 219
  reading), and a control excess/deficit reorders within tier at
  most (D4) — this seat computes no D4 flag; denominators are in
  the `family_row`/`union` rows for whoever does.
- `subsumption_r1` per (L_short < L_long), real clean union:
  containment pairs by offset, prefix-only (offset 0) pairs,
  distinct long/short fragments involved, and (fragment, ungated
  placement) pairs of the longer length that a complete
  shorter-length null would close vs leave open, with
  fully/partially/untouched fragment counts. Hypothetical
  accounting, labelled as such in the row semantics: no R1 search
  has run, and R1's cheapest-first order (L40→37) means closure
  value flows opposite to execution order (agent-220 D6) — these
  rows quantify what a later shorter-length null would retro-
  actively remove, they do not remove anything now.
- `subsumption_r0` per digit source × L: R1 clean fragments
  containing an R0 clean fragment as substring (offset 0..L−36),
  pairs by offset, prefix pairs, distinct R1 and R0 fragments
  involved (of F = 169 real), and placement pairs a completed
  Run A null would close (`p+d ∈ 2..9`) vs leave open, with
  fully/partially/untouched counts. Controls are run against
  their own R0 control sets as the baseline rate — containment
  at control-like rates is expected arithmetic, not signal.
- `r0` rows + `anchors` line, and the total line with
  `oracle_checked=0 hits=0`.

Containment is decided by substring lookup (≤5 substrings of a
given shorter length per fragment), not pairwise scan; self-tests
on synthetic strings cover containment, placement closure,
multiplicity buckets, and maximal bases before any census object
is touched.

## 3. Pre-registered reading, fixed before any count exists

- **`F_unique(L)` is the R1 pricing input, per length.** Seat 361's
  tier table and seat 370's gross-vs-unique synthesis should quote
  the `union` rows verbatim; per-family `F_clean` sums and gross
  offers must never be summed into a tier size. If a family row
  has `F_clean = 0` at a length with `truncated = 0`, that exact
  extract form at that length is closed (D1) and nothing wider.
- **`truncated > 0` anywhere** demotes every union figure for that
  source to a lower bound and voids closure scope for the
  affected rows (D2); per-family generated counts stay exact. The
  remedy is a split/raised-cap re-run in CI, not estimation. (The
  200,000 cap is 10× seat 211's, which truncated over L29–40 all
  sources; whether L37–40 alone fits is exactly what CI prints.)
- **Subsumption vs R0 removes placements, not fragments, and only
  after a Run A null.** `placement_pairs_closed_by_r0_null` is the
  count Run B may drop from its ungated set if Run A completes
  null; `fragments_fully_closed` may leave the R1 list entirely
  at ungated placements (gated prefix/tail appends are priced by
  their own gate-passer counts, seats 216/218/228/364/368, and
  are not closed by this accounting). Before Run A's verdict,
  nothing is removed: R1 is priced at full `F_unique × P`.
  A containment count of 0 is also a result — R1 then owes R0
  nothing and Run B pricing is independent of Run A's outcome.
- **Within-R1 subsumption does not shrink the R1 list as ordered.**
  L40-first execution is hit-finding order; shorter-length nulls
  closing longer placements only materialise if the shorter
  length is actually searched (e.g. R3/R4 nulls retroactively
  shrinking R1/R2 remainders, D6). Prefix pairs quantify agent-
  228's domination of prefix-derived rows by exact longer strings
  as a prior, not a closure.
- **Multiplicity promotes only across independence groups (D5).**
  `multi_group_ge2` is the promotable count; a fragment in
  grey_exact + grey_prefix + scan is one derivation seen three
  ways. Control overlap and control subsumption rates are
  baselines: real rates at control level are the expected null
  picture (seats 196/211/212) and demote nothing.
- **Nothing here is signal about the key.** Dedupe and containment
  arithmetic over declared extracts; clean passers and containment
  occur in controls by construction. Oracle-checked 0, hits 0.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. All R1 counts
are pending batch-37 CI and are not quoted here.

## Next step (exact)

Coordinator: wire `check_362_r1_dedupe.py` into batch-37 CI
(counts only, cap as declared) and report verbatim: the `union`
rows real-first (`F_unique` per L), any `truncated > 0`,
`novel`/`family_matrix`/`multiplicity` rows, `subsumption_r0`
real rows (closed vs open placement pairs), control rows, and the
anchor verdict. Then seat 361 prices R1 from `F_unique(L)` at
`P = 7/6/5/4` ungated placements (agent-220 §1 bands), seat 370
quotes gross-vs-unique from the `union`/`family_row` excess
columns, and Run B's census assertion takes `F_unique` per length
— reduced by the R0-closed placement pairs only after a completed
Run A null, never before. Run A itself is unchanged by this seat.
