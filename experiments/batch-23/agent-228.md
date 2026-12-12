# Agent 228 — Residual cell 8: fragment encoding, L37–40 at declared length

**Status: NOT SOLVED. Candidates oracle-checked: 0 by this seat's
author; direct-lane checks exist only when CI runs the script.
Hits: 0.** Script: `tools/ci/check_228_grey.py`, cap 20,000 census
objects and 20,000 direct oracle checks, counts only, no fragment
or candidate printed, not run locally — CI is the judge,
coordinator wires it. Sources read: agent-195 §1A cell 8 + §3
(fragment encoding of already-tested extracts is the highest-value
residual cell), batch-21 README (MITM synthetic proven, real
candidates 0, Run A frozen), batch-22 README (census expansion
closed green, seat-211 expansion truncated at cap, dedupe excess
measured), agent-220 (ranked tiers R0–R6, decision rules D1–D8),
agents 211/212/218 for census scope, controls, and L37–44
attainability/cost.

## Verdict up front

1. **Declared length is the discipline this seat adds.** Seat 211
   censused lengths 29–40 in two tiers and truncated at its cap;
   its tier-B rows are prefixes of longer extracts read at
   undeclared lengths. This seat censuses only strings the
   declaring seats actually offered at exactly L = 37, 38, 39, 40
   (cross 101–120, scan 121–129, mask 131–136/139 — seat 211's
   grey partition), real plus M/G/N/shuffled controls on the
   identical pipeline. Declared lengths concentrate at 32/36/40
   (agent 211), so the exact-declared L37–39 rows may be empty or
   near-empty while L40 carries the supply (seat 127's declared
   40-char extracts, agent 218). That emptiness, if CI prints it,
   is the result: it demotes every prefix-derived L37–39 row
   below exact-declared L40 in R1, and a prefix of an exact L40
   extract is dominated outright (D6 — searching the L40 string
   at p closes its L37–39 prefixes at p; the script counts this
   subsumption per source/length).
2. **Direct oracle lanes: complementary hash lanes only.**
   Direct completion enumeration of a fragment is infeasible
   under the 20,000 cap at every length here — cheapest case
   L40 interior is 2^21.681 candidates per fragment-placement
   (agent 218), already above the cap exponent 14.29 before any
   multiplicity — so it is priced in the ranking rows, not run.
   What is feasible, and was not uniformly done before, is
   hash-checking each exact L37–40 extract at its declared
   length through the lane the declaring seats did not apply:
   capture now records declared lanes per offer, and the script
   oracle-checks sha256/sha256d exactly where that lane is absent
   for that exact string (real first, length 40→37, then
   controls; harness dedupe and RELATION_HIT reporting apply).
   Strings offered only through the literal-WIF lane at L37–40
   were never hash-checked at declared length at all — the WIF
   lane is a no-op below 51 chars — and the `declared_lanes`
   rows count how many such strings exist per source/length
   (`no_hash`), alongside `both_hash` strings that contribute no
   new direct check. No lane is re-run under a renamed axis.
3. **Gated placements are now measured, not just priced.**
   Agents 205/218 priced prefix/tail gates; nobody counted
   gate-passers among actual extracts. For every admitted
   Base58-clean string the script exact-tests all 9 gated
   placements per length (prefix p=0,1; checksum tail
   p=46−L..52−L) in integer arithmetic over the free-checksum
   superset X = C0 + k·2^40 + chk. Gate failure is a certain
   kill of that (fragment, placement) for free (D3); gate pass
   only sizes the R1 gated-append row. Interior placements
   (7/6/5/4 at L37/38/39/40) are attainable for every clean
   string by proof and counted as such. The gate function is
   self-tested in-script against a synthetic WIF fragment at
   every gated placement and against brute-force existence in a
   small analogue geometry, before any real string is tested.

## Pre-registered reading, fixed before any count exists

- `F_clean > 0` at any length, gate passes at any placement, and
  clean-rate differences real-vs-controls are **not signal**
  (agents 195 §2, 196, 211, 212): the charset gate and the
  attainability gate pass in controls at the same rates by
  construction. Controls here are attribution and a D4
  reordering baseline only; they never enter the search list.
- `F_clean = 0` for real at a length with `truncated = 0` closes
  that exact-declared cell only (D1): no declared grey extract of
  that length can be an interior WIF fragment. It says nothing
  about prefix-derived lengths, mirror/post-text families
  (214/215, unchanged), other lengths, or hash/KDF encodings —
  a fragment null never demotes the grey sentence itself
  (agent 195 §3).
- `truncated > 0` in any cell voids closure scope for that cell
  (D2); counts are lower bounds and the cell must be re-run
  split before any closure claim. Admission order (real,
  L40→37, then controls) means truncation, if it bites, bites
  controls and shorter lengths first.
- A direct-lane hit or relation hit is decisive and stops the
  programme under the sealed protocol (agent 210 §6): bare
  token plus counters only, key never printed. A direct-lane
  null closes exactly the complementary-lane checks performed,
  quoted with the harness counters, nothing wider.

## MITM input ranking update (agent 220, amended only here)

- **R0 unchanged.** Frozen Run A (L36, F=169, p=2..9) is not
  resized, merged, or delayed by anything in this seat.
- **R1 grey slice re-ordered by declared status:** exact-declared
  L40 grey first, then exact-declared L39/38/37 grey (each priced
  by its measured `F_clean` in the script's `ranking` rows:
  giant exponent at b=26 and balanced total per agent 220 §1 —
  at L40 even F=10,000 prices below Run A), then the
  prefix-derived L37–39 rows from seat 211 tier B, minus any
  prefix subsumed by an exact longer string (counted here).
  Mirror/post-text/scan-family rows keep agent 220's family
  prior within length; this seat changes only the grey
  declared-vs-derived ordering, which is a prior correction,
  not a probability claim.
- **Gated appends are priced by measured gate-passers**, per
  (length, placement), from this script's `gate` rows for the
  grey exact slice — replacing expected-pass-rate estimates for
  that slice. A gated placement with zero passers is closed for
  these extracts with no search (D3).
- **Direct completion stays out of CI.** Single-fragment L40
  direct enumeration (2^21.681 per placement) remains an
  owner-PC option only where agent 218's rule favours it
  (F ≤ 5 union at L40); MITM at 2^11.840-class cost is the
  default route for the R1 union. L37–39 direct completion is
  not feasible at any plausible F and is not proposed.
- D4–D8 apply unchanged: control excess reorders within tier
  only, multiplicity promotes, subsumption removes, budget
  overflow cuts from the bottom with deferred counts recorded,
  sibling pricing contradictions win over this seat's formulas.

## Limits

- Capture inherits each declaring seat's own exclusions; a string
  a seat deliberately did not offer is absent. Scope is
  declared-and-offered grey semantics at L37–40, not every
  string those semantics could produce.
- The gate is exact over the free-checksum superset: failure is
  a certain kill, pass means attainable-or-checksum-blocked and
  is resolved only by the MITM/direct search itself.
- Scalar offers from declaring seats are counted and ignored;
  they are not fragment strings.
- No count in this file is measured yet. Every number above is
  either quoted from agents 195/205/211/218/220 or is a formula
  the script evaluates in CI.

## Candidates checked / Hits

Checked by author: **0**. Hits: **0**. NOT SOLVED. CI will report
census counts, complementary-lane harness counters, gate counts,
and ranking rows; a hit there supersedes this file's status line
under the sealed protocol.

## Next step

Coordinator: wire `check_228_grey.py` into batch-23 CI and report
verbatim the `union` rows (real first), any `truncated > 0`,
`declared_lanes` `no_hash` counts, direct-lane harness totals,
`gate`/`subsumption`/`ranking` rows, and the CI verdict. Then
apply the ranking update above mechanically to agent 220's R1
grey slice; Run A proceeds on its own gates regardless.
