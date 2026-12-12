# Agent 221 — Pool-restricted continuous next-matching: coloured / non-coloured / same-colour pools

Status: NOT SOLVED. Candidates checked locally: **0** (CI only, per law).
Expected in CI: **1,920 real encoding offers** (+ up to 640 literal-WIF
gate evaluations) and the identical pipeline through 4 controls.
Hits: **0 pending CI**. Verdict: **inconclusive pending CI**.

## Hypothesis

Agent 195 §1A residual cell 1, ranked first among plausible-author
grey cells and never run: the next-matching scan restricted to a
colour-defined pool. "Look only at the coloured ones" is exactly the
kind of restriction the grey sentence ("which characters to take, and
in what order", 2026-12-11) invites, and no prior seat touched it:
first-match scans (074, 121, 123) and match-count scans (157) ran
only in the all-525-pairs pool, controls included; seat 127's
colour-class cell was per-anchor window indexing, a different state
model with no continuous pointer. This seat changes only the pool
axis and holds the scan semantics to the continuous-forward forms
already pre-registered, so a `real`-only hit identifies the pool
restriction, and controls distinguish a grey-specific mechanism from
a generic restricted-pool artefact.

## Method

`tools/ci/check_221_grey.py`, pure stdlib,
`harness.Harness(cap=20000)`, exit via `harness.run(...)` (bare
`HIT` / `RELATION_HIT` and exit 2 on any hit, direct or negated-key
relation; no candidate or key is ever printed or recorded). Not run
locally; CI is the judge. Counts/hits only in output.

Colour is a pure function of letter (agent 008 / seat 127): M/G blue,
N lavender, O grey, every other letter white (default/non-coloured).
Pools, reading order within each pool (sizes asserted in-script):

- **coloured** — 80 pairs, letters M/G/N/O (blue+lavender+grey).
- **noncoloured_white** — 445 pairs, all other letters.
- **blue** — 40 pairs, letters M/G.
- **lavender** — 20 pairs, letter N.
- **grey** — 20 pairs, letter O.

The same-colour-class cell is the grey pool for `real` and
`control_shuffled`, the blue pool for `control_M`/`control_G`, and
the lavender pool for `control_N`; every class pool runs for every
source so controls stay symmetric, and the white class is the
non-coloured pool itself, not duplicated under a second name.

Semantics (continuous forward only; restart/backward belong to other
seats and are not varied), pointer starts at pool index 0, the 20
source digits cycle:

- **first_match** — take the next pool pair whose digit equals the
  sought digit `d`.
- **match_count_first** — take the `d`-th matching pair; `d=0` reads
  as the first match.
- **match_count_tenth** — take the `d`-th matching pair; `d=0` reads
  as the tenth match.
- **match_count_nopick** — take the `d`-th matching pair; `d=0`
  makes no pick (source digit skipped, cycling continues).

**Wrap rules, stated in full:** the pointer wraps modulo the pool
length; match-count counting wraps around the pool repeatedly
(multiple laps allowed) until the target-th match is reached; the
pointer resumes immediately after the picked pair, modulo pool
length; the source digit sequence cycles. If a sought digit does not
occur anywhere in the pool (possible only for mismatched source/pool
pairings, e.g. a control digit absent from a 20-pair class pool),
that source digit is skipped with no pick and counted in
`absent_skips`; a 10,000 source-step guard bounds every extract, and
a cell exceeding it is counted `invalid_extracts` and offered nothing
(expected 0). Take unit: **letter / pair** (digit-take excluded by
construction — the matched digit is the sought digit). Degeneracies
stated, not hidden: letter-take from the lavender or grey pool is a
constant string and from blue is M/G only; pair-take from a
single-letter pool is that letter alternating with the sought digits.
Harness dedupe counts these; they are not a signal.

Lengths 20/36/40/51/52 are prefixes of the 52-char extract (52 letter
picks, or 26 pair picks). Shaping is seat 123's canonical scan cross:
T1 identity; T2 lowercase; T3 lowercase + `0->o`; T4 `O->0` first,
then swapcase; M0 as extracted, M1 reversed. Encodings as briefed
for this seat (no sha256d lane): `sha256(extract)` at every length;
`sha256(mask-frame)` once per shaped length-20 extract (head6 +
`9vw04` + middle20 + `9vw04` = 36 chars, head/middle tiled from the
shaped length-20 extract — frames from longer lengths would be
identical and are not re-offered); literal-WIF gate at lengths 51/52
via `harness.literal_wif_scalar`, gate-failed counted, gate-passed
offered through the harness `wif` lane.

Controls, identical pipeline, counts reported separately and never
merged: `control_M` / `control_G` / `control_N` (that letter's 20
pair digits, reading order, as the sought-digit sequence) and
`control_shuffled` (`random.Random(20261211).shuffle` of the grey
digit list, asserted a permutation). Grey digits asserted against
`10219675314392290314`; each source asserted 20 digits; pool sizes
asserted 80/445/40/20/20. Deterministic generation order: family
`real`, `control_M`, `control_G`, `control_N`, `control_shuffled`;
within a family pool coloured, noncoloured_white, blue, lavender,
grey; then semantics first_match, match_count_first,
match_count_tenth, match_count_nopick; then take letter, pair; then
length 20/36/40/51/52 × transform T1–T4 × mirror M0/M1; per shaped
string literal gate (51/52 only), then sha256, then mask-frame
(length 20 only) — a hit is reproducible privately from the printed
counters alone. Hard cap 20,000 oracle checks (real+controls),
harness-enforced.

## Evidence

- Mechanism prior: agent 195 §1A cell 1 (ranked first, "never run";
  controls never touched the restricted pools), building on agent
  130 §3 item 3. Colour classes and sizes from seat 127
  (`check_127_scan.py`: white 445, blue 40, lavender 20, grey 20,
  special/coloured 80); scan conventions from seats 123 (first-match,
  T1–T4 × M0/M1, mask-frame) and 157 (match-count, three zero rules,
  letter/pair take, literal gate at 51/52).
- Coverage boundary: no overlap with the all-pairs scans (074/121/
  123/157) — the pool itself differs, so no exclusion list is needed;
  no overlap with seat 127 — absolute index into a window per anchor,
  no continuous pointer, no match predicate. The all-525 pool is
  deliberately not regenerated.
- Expected CI accounting per family (asserted in-script, in terms of
  valid extracts): 5 pools × 4 semantics × 2 takes = 40 base
  extracts; per extract 5 lengths × 4 transforms × 2 mirrors = 40
  sha256 offers + 8 mask-frame offers = 48 encoding offers, and
  2 lengths × 4 × 2 = 16 literal gate evaluations. Per family 1,920
  encoding offers + 640 literal evaluations; five families 9,600 +
  3,200, so even if every literal gate passed, total offers 12,800
  ≤ cap 20,000 and `truncated` must be 0. `duplicates` are expected
  (constant/degenerate class-pool extracts, T1=T2 on digit-free
  shaping, etc.) and are not a signal; the signal is only `hits` in
  `real` vs controls. `absent_skips` and `invalid_extracts` are
  printed per family so the absent-digit rule's footprint is visible
  rather than assumed.
- No local evidence is claimed: the script was written, not run.
  Syntax, assertions and counts are unverified until CI.

## Candidates checked

0 locally. Expected pending CI: 1,920 real encoding offers + up to
640 literal-WIF offers (gate-passed subset; 640 gate evaluations),
and the same 1,920 + 640 through each of control_M/G/N/shuffled
(cap 20,000).

## Hits

0 pending CI.

## Verdict

Inconclusive pending CI. A `real`-only hit (direct or
`RELATION_HIT`) solves the puzzle and identifies the pool restriction
plus semantics/take cell by generation order; a control hit would
demote it to a generic restricted-pool artefact. Hits 0 everywhere
kills exactly this cell — continuous-forward first-match and
match-count (all three zero rules) in the coloured, non-coloured and
single-colour-class pools, letter/pair take, lengths 20/36/40/51/52,
T1–T4 × M0/M1, sha256 + mask-frame + literal-WIF — and closes agent
195 §1A cell 1 as enumerated. It says nothing about restart/backward
restricted scans, other start offsets, or the remaining §1A cells.

## Next step

Coordinator wires `check_221_grey.py` into CI with the other batch-23
seats (one push per batch), reports per-family counts (extracts,
invalid_extracts, absent_skips, encoding offers, literal gate
evals/failed/passed, duplicates, truncated, checked, hits,
relation_hits) and the CI verdict verbatim, plus the cumulative
tally. On any hit: stop, report the bare token only, never record
the key.
