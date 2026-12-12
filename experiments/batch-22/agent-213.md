# Agent 213 — Census: scan-semantics extracts (batch-13 families) as fragments, lengths 29–40

**Status: NOT SOLVED. Candidates oracle-checked: 0. Hits: 0**
(no oracle contact in this seat; census objects are counted
separately by the script). Script: `tools/ci/check_213_census.py`,
cap 20,000 distinct census objects, counts only, no string printed,
not run locally — CI is the judge, coordinator wires it. Sources
read: `agents/ROSTER3.md` (batch 22 roster), batch-13 README
(seats 121–129 scan semantics, CI green, real 6,035 / controls
23,464 / hits 0), agent 196 (Base58-clean census method and the
interior-fragment gate), agent 195 (grey verdict: fragment lane is
the encoding-free residual test; controls are attribution, not a
gate).

## What this seat does

Agent 196 censused batch-13 extracts at exactly length 36.
Batch 22 expands the fragment census across lengths; this seat is
the scan-semantics slice: every batch-13 family, lengths 29–40,
reporting `F_clean(L)` = distinct Base58-clean fragments of length
`L`, per seat, per source, and unioned over seats. For an interior
WIF fragment Base58-cleanliness is the only gate (seat 190 via
agent 196), so `F_clean(L)` is the input that sizes a later MITM at
that length (seat 216 prices placements; this seat only counts).
Controls (M, G, N, shuffled) are included through the identical
pipeline and never merged with real.

**Pre-registered reading, fixed before any count exists:**

- `F_clean(L) > 0` is **not signal**: clean passers are expected in
  real and controls alike (charset pass a few percent per config at
  length 36, agent 196; shorter lengths pass more often, longer
  less). It only sizes a search.
- `F_clean(L) = 0` with `truncated = 0` **closes** prefix-derived
  scan fragments of length `L` from the declared batch-13 families
  (scope limits below). With `truncated > 0` it closes nothing:
  censused counts are lower bounds.
- Lengths are **nested, not independent**: a clean length-`L`
  prefix has clean shorter prefixes, and per base only the longest
  clean length is needed for a search (a shorter-prefix search is a
  superset at higher cost). The script therefore also prints a
  max-clean-length histogram over union maximal bases; synthesis
  (seat 220) should rank by that, not by summing `F_clean` over
  lengths.
- A later MITM hit on any censused fragment is decisive regardless
  of controls; a null closes exactly the censused set at the
  placements searched, nothing wider (agent 196 §4 prerequisites —
  solver proof and relation-hit reporting — still apply before any
  owner-PC run).

## Reconstruction and derivation

No re-derivation: the script runs each seat script 121–129's own
`main()` with its harness class replaced by a capture stub (agent
196's method), so the exact declared configs, transforms, mirrors
and source constructions generate the strings and nothing is
oracle-checked. Families captured:

| Seat | Scan family |
|---|---|
| 121 | Next-matching, continuous forward, take letter |
| 122 | Next-matching, continuous backward + restart-per-anchor |
| 123 | Next-matching, take pair / digit / next-letter-after-match |
| 124 | Skip-k-then-take across pools, continuous cursor |
| 125 | Next-matching, no-wrap / wrap-once + length census |
| 126 | Bucket/order over special pairs |
| 127 | Per-anchor local window (row / 26-cycle / colour class) |
| 128 | Two-digit chunk (absolute index / row+col / offset) |
| 129 | Scan starting points (anchors, token positions, mirror starts) |

Derivation, stated plainly — this is a **prefix-expansion census**
of the declared families, not a claim that every length 29–40 was
a declared config:

- Per seat and source, distinct captured extracts of length ≥ 29
  are reduced to **maximal bases**: a captured string that is a
  strict prefix of another from the same seat/source is subsumed
  (nested declared lengths such as 20/36/40 are prefixes of the 52
  extract, so they must not multiply-count).
- Each maximal base contributes its **prefixes of every length
  29–40 it reaches**. A base shorter than 40 contributes only up
  to its own length; no continuation is invented.
- Consequences, owned: prefixes of mirrored captures are
  reverse-of-suffix forms (included, since the mirror form was
  declared, but they are not the mirror of the length-`L` extract);
  length-dependent constructions are represented only through
  prefixes of what was actually offered. Seat 128 declares only
  10/20-char extracts, so it contributes zero bases by
  construction, not omission; seat 127 reaches length 40 through
  its 40-char extracts (agent 196).
- A captured 36-char string offered only via the sha256 lane with
  the literal token in both frame slots is that seat's E2 mask
  frame, not a direct extract: counted separately
  (`e2_literal_frames_distinct`, `e2_F_clean` asserted 0 — the
  literal token is never Base58) and excluded. Mask/post-text
  frames are seat 215's slice, not this one. Scalar offers are
  counted and ignored.

## Cap, admission, output

Cap 20,000 distinct census objects on the **union** over seats
(per source and length; the same fragment from two seats is one
object). Admission order pre-declared: length 40 down to 29
(longer fragments are the cheaper MITM inputs), within a length
round-robin over real/M/G/N/shuffled so controls are not starved,
within a source first-seen (seat 121–129 generation) order.
Objects beyond the cap are `truncated`, printed per source/length;
any cell with `truncated > 0` reports a lower bound only.

Output, counts only throughout: per seat/source capture counts
(offers, distinct extracts, maximal bases, E2 frames); per
seat/source/length distinct generated/censused and `F_clean`;
union per source/length with `truncated`, clean rate, and
`log2_measure = 256 − L·log2(58)` as sizing context; union totals
per source; max-clean-length histogram per source over union
maximal bases; grand total admitted/truncated with
`oracle_checked=0`.

## Candidates checked / Hits

Oracle-checked: **0**. Census objects: counted by the script in CI
under the 20,000 cap, `truncated` printed. Hits: **0** (no oracle
contact; nothing here can hit).

## Next step

Coordinator: wire `check_213_census.py` into batch-22 CI and
report the union `F_clean(L)` table per source, `truncated`, the
max-clean-length histograms, and the CI verdict verbatim. Seat 216
prices placements from these counts; seat 219 dedupes against the
other census slices (211 grey, 212 controls, 214 mirror/dihedral,
215 post-text/token-frame) before seat 220 ranks fragments for
MITM. Do not quote any `F_clean > 0` as separation from controls —
per agent 195, this lane's power is the direct search it sizes,
not a statistic.
