# Agent 158 — Mirror + colour classes: special-pair census

**Status: NOT SOLVED. Candidates checked: 0 locally, hits 0. CI
pending; no CI result is claimed here.** Seat 158/200, batch 16
(mirror mechanisms). Programme context from the coordinator:
150/200 seats done, hits 0. Batch-16 seats run in parallel; nothing
about their results is claimed here.

Script: `tools/ci/check_158_mirror.py` (stdlib + `tools/ci/harness.py`,
not run locally; workspace law). It prints counts/statistics/hits
only — never an extract, candidate, scalar or key. On a hit the
harness prints counters plus a bare `HIT` and the script exits 2
without naming the family or candidate.

## Hypothesis

Two author hints are combined: "sometimes you just need to look in
the mirror" (2025-01-04) and the 2026-12-11 grey-map hint ("Those
grey numbers … tell you which characters to take, and in what
order"). Colour is a pure function of the letter — default
white/pink 445 pairs, blue M+G 40 (20+20), lavender N 20, grey O 20,
of 525 pairs (21×25) — so the special pairs are exactly the
M/G/N/O positions. Hypothesis: mirror partners of special pairs, or
colour-class orderings of those partners, carry the extraction
(grey map applied at mirror partners), and/or the digit placement is
aligned to special-pair mirror partners. Null: partner relations are
what letter-cycle arithmetic plus unaligned digits already force
(§2), and no pre-registered extraction lane hits.

## 1. Pre-registered method

**Mirror transforms** (pair coordinates r∈0..20, c∈0..24):
`flip_cols` (r, 24−c), left–right, 21 fixed pairs; `flip_rows`
(20−r, c), top–bottom, 25 fixed pairs; `rot180` (20−r, 24−c),
1 fixed pair, identical to flat-index reversal i→524−i. Identity is
used only as a baseline for colour-class orderings. No transpose /
rot90 (grid is 21×25; that is seat 153's D4 territory).

**Census** (per transform, directed, fixed points excluded and
reported separately): unordered special–special / special–default /
default–default mirror pairs; per source class M, G, N, O and
all-special: partner-colour counts, partner-letter counts,
same-letter and same-colour counts, digit equality, digit sum = 9,
mean |digit difference|, mean source/partner digit, and the
partner-minus-source digit difference mod 10 distribution.
Analytic position-permutation expectations are printed alongside.

**Symmetry statistics vs permutation nulls** (CI simulation, fixed
seeds): metrics per transform = special–special, same-colour,
same-letter, grey–grey, blue–blue directed counts, plus digit
equality, digit sum 9, and mean |digit difference| over special
sources. Two nulls, 4,000 replicates each:

- *Position permutation* (seed 158001): letter labels shuffled over
  fixed positions (class counts preserved), digits fixed. Tests
  positional coincidence against random placement.
- *Digit permutation* (seed 158002): digits shuffled, letters and
  positions fixed; only the three digit metrics are scored (the
  positional metrics are identical to real by construction). Tests
  whether digit placement is aligned to mirror partners given the
  true special positions.

Percentile = fraction of replicates ≤ real; `***` at ≤0.005 or
≥0.995, descriptive and uncorrected across 3 transforms × metrics.

**Extraction lanes** (extracts built in memory, never printed;
representations = partner letters / partner digits / partner pairs):

- **A. Partner sequences:** per transform × group (O, blue, special,
  default = real; M, G, N = controls) × source order fwd/rev ×
  3 representations = 126 extracts.
- **B. Digit-ordered partner sequences:** source positions stably
  sorted by their own digit, ascending/descending; grey real,
  M/G/N controls, plus one shuffled-O ordering control
  (seed 20261211) = 81 extracts.
- **C. Grey map at mirror partners:** canonical cursor semantics
  (advance by v+base mod pool, take) over the pool of mirror
  partners of special positions (80) and of grey positions (20);
  map = grey digits (real) or M/G/N/shuffled-grey digits (controls,
  shuffled seed 20261211); base 0/1 × listed/sorted ×
  take letter/digit/pair × 3 transforms = 360 extracts.
- **D. Colour-class orderings:** every permutation of (M, G, N, O)
  and of (blue, N, O) with blue merged, partner sequences under
  each mirror plus identity, within-class fwd/rev, 3
  representations = 720 extracts (real).
- **E. Partner-digit map:** digits sitting at mirror partners of
  grey positions used as the map sequence over the full grid-pair
  pool and the special-pair pool; controls = partner digits of
  M/G/N positions and shuffled grey digits; base/order/take as in
  C = 360 extracts.

**Encodings:** E1 sha256(extract), E2 sha256(36-char mask frame:
first 6 of extract tiled + `9vw04` + extract tiled/truncated to 20
+ `9vw04`), E3 sha256(sha256(extract)) — ROSTER2 canonical lanes,
via the harness (dedupe across families; duplicates counted).

**Budget (asserted in script before checking):** 1,647 extracts
(954 real, 693 control) × 3 encodings = 4,941 planned oracle
offers; 8,000 null replicates; **combined 12,941 ≤ cap 20,000,
truncated must print 0** (asserted after the grind). Checked will
be less than offers where extracts duplicate across lanes (§2
predicts some exact duplication). Controls are separate families,
never merged into real totals.

**Overlap audit:** the all-grid mirrored pool is deliberately
omitted (seat 151 mirrored reading / 153 D4 pools); no mirror
doubling (152), no skip cipher (157), no reduction chains (163).
This seat's distinct objects are the special-position census, the
partner pools, and colour-class orderings of partners.

## 2. Analytic evidence (algebra, asserted in script)

The letter at flat index i is phase i mod 26 of the cycle
`TUVWYZROBMJKHLXQNPACDEFGIS`; special phases are O=7, M=9, N=16,
G=23. Mirror partner phases are therefore forced, not free:

- **rot180:** partner index 524−i, partner phase ≡ 4 − phase
  (mod 26). Hence **every grey O partner is G and every G partner
  is O** (7↔23), every M partner is E (9→21), every N partner is
  X (16→14). The script asserts these partner-letter counts
  (20 each) before anything else; a failure means transcription
  drift, not a discovery. Consequences, all forced: rot180
  special–special directed count = 40/80 (the O↔G traffic),
  same-colour = same-letter = grey–grey = blue–blue = 0, and the
  O partner sequence under rot180 is exactly the G pairs in
  reverse row-major order (likewise M→E reversed, N→X reversed).
  So the rot180 grey lane *collapses* to the blue G class read
  backwards — it contains no information beyond the G class plus
  reversal, and duplicates against control-G reversed extracts are
  expected in the harness counters.
- **flip_cols:** partner phase ≡ 24 − c − r vs source phase
  ≡ c − r (mod 26); partner letter depends on row and column, no
  single forced partner class.
- **flip_rows:** partner phase − source phase ≡ 6 + 2r (mod 26);
  partner letter depends on row only.

**Reading rule registered in advance:** because special positions
are an arithmetic progression mod 26, the position-permutation
null is a straw baseline for positional metrics — an extreme
percentile there (rot180 special–special is guaranteed extreme:
analytic expectation ≈12.0 directed vs the forced 40) is letter-
cycle arithmetic, **not** evidence of author design. The only
census evidence that could point at design is in the *digits*:
digit equality / sum-9 / |difference| at special mirror partners
scored against the digit-permutation null, which holds the forced
geometry fixed. Even there, 9 transform×metric tests are run, so a
single `***` flag is weak; a coherent cluster (same direction,
more than one transform, grey sources in particular) is the bar
for a follow-up seat. Oracle lanes are decided by hits only.

## 3. Pending CI (values not claimed here)

The script prints: the full census per transform and source class;
analytic position-null expectations; real vs both nulls
(mean/sd/percentile) for every metric; planned extracts/offers/
replicates vs cap; per-family harness counters
(generated/invalid/duplicates/truncated/checked/hits) with real
and control families separate; and `truncated=0 hits=0` on
exhaustion, or a bare `HIT` with exit 2.

Prediction registered in advance: position-null positional metrics
sit in the extreme tail for rot180 by construction (§2) and are
uninterpretable as design evidence; digit metrics under the
digit-permutation null are the informative census output. If they
are null-typical and no lane hits, mirror + colour classes close
as an extraction mechanism within these pre-registered lanes, and
seat 160 should rank the mirror operation that "beats controls"
as: none — rot180's apparent special–special symmetry is forced
arithmetic whose grey lane is just the G class reversed. If a
digit-metric cluster is extreme, the follow-up is a digit-alignment
seat on the implicated transform/class, not a wider extraction
grind. A control-family hit would invalidate the pipeline reading
and must be reported as such, not as a solve path.

## 4. Verdict so far

Analytically, the headline mirror+colour fact (grey O mirrors onto
blue G under 180° rotation) is real but forced by
524 ≡ 4 (mod 26) and the O/G phase sum, and its extraction content
duplicates the G class reversed. The genuinely open questions this
seat puts to CI are the flip-transform partner census, digit
alignment at special mirror partners vs the digit-permutation
null, and the 954 real extraction lanes (partner sequences,
digit-ordered partners, grey map at mirror partners, all
colour-class orderings, partner-digit map) under E1–E3 against
693 M/G/N/shuffled control extracts. **NOT SOLVED, hits 0, CI
pending.**
