# Agent 133 — Each-char-twice filter on middle/frame candidates

Status: NOT SOLVED. Candidates checked in this seat: 0 (script
written, not run locally — CI is the judge). Hits: 0 pending CI.
Script: `tools/ci/check_133_mask.py`, hard cap 20,000 oracle checks
(real + controls), counts/hits only. Inputs: agent 017 (token-twice
maths, uniform Base58), agent 070 (type-constrained correction),
agent 130 (batch-14 middle sources pre-registered), ROSTER2 seat 133.

## Hypothesis

"All 5 of these numbers and letters appear 2 times in the private
key example" (2025-01-02, mask `******9vw04********************9vw04`)
is a usable filter on batch-14 middle candidates — but only after
saying *where* the twice-count applies and pricing it under the
type-constrained null of the mechanism that produced the middle,
not agent 017's uniform-Base58 price.

## The level disambiguation (the main result)

The filter has two non-equivalent readings, and they exclude each
other:

1. **Middle level:** each token char exactly twice inside the
   20-char middle alone.
2. **Frame level:** each token char exactly twice inside the whole
   36-char frame `head6 + 9vw04 + middle20 + 9vw04`. The two token
   copies already supply each char twice, so frame-exactly-twice is
   **equivalent to head+middle containing zero token chars** (the
   script asserts this equivalence per candidate in CI), and
   frame-at-least-twice is **vacuous** — true by construction for
   every candidate, evidence for nothing, never counted as a pass.

A middle passing reading 1 pushes every frame count to ≥ 4, so it
fails reading 2; a middle passing reading 2 (zero token chars)
fails reading 1. No candidate can pass both, and reporting a pass
without naming the level is meaningless. Seat 137 (token-twice in
output vs preimage) should inherit this split.

Case is a third axis, not a detail. Grid middles are uppercase;
counted case-sensitively, `v`/`w`/`o` never occur in them and the
frame filter only excludes the digits `9,0,4` from head+middle.
Counted case-folded (middle lowercased first), uppercase `V/W/O`
count too and the filter is far stronger. The script censuses
both, plus the repaired form `9vwo4` (`0->o`, agents 017/070)
case-folded. All forms are pre-declared here; picking the form
that passes after seeing CI output would silently multiply the
trial count (agent 070's form-union rule).

## Type-constrained chance accounting

Null (agent 070): conditioned on the candidate's realised type
counts — `nL` letter slots, `nD` digit slots, `nL+nD=20` — values
uniform within type (letter 1/26, digit 1/10), case folded. With
`a` letter targets and `b` digit targets — literal `9vw04`:
(a,b)=(2,3); repaired `9vwo4`: (a,b)=(3,2) —

```text
P(exactly twice each in middle) =
    [nL!/(2!^a (nL-2a)!) (1/26)^(2a) ((26-a)/26)^(nL-2a)]
  * [nD!/(2!^b (nD-2b)!) (1/10)^(2b) ((10-b)/10)^(nD-2b)]
P(zero token chars in middle) = ((26-a)/26)^nL * ((10-b)/10)^nD
```

(zero exactly-twice probability when `nL<2a` or `nD<2b`.) The
script sums these per unique middle (duplicates do not inflate
expected counts) and prints expected beside observed, per
mechanism and per family, controls separate.

| Middle type (20 chars) | P(middle exactly-twice, lit) | P(zero token chars, lit) = frame-compatible | P(exactly-twice, rep) | P(zero, rep) |
|---|---|---|---|---|
| Letters-only (20L) | **0** (no digit slots) | (24/26)^20 ≈ 0.202 | **0** | (23/26)^20 ≈ 0.086 |
| Digits-only (20D) | **0** (no letter slots) | (7/10)^20 ≈ 7.98e-4 | **0** | (8/10)^20 ≈ 0.0115 |
| Alternating pairs (10L+10D) | ≈ 7.7e-6 (1 in ~129k, 17.0 bits) | ≈ 0.0127 | ≈ 1.24e-6 (1 in ~808k, 19.6 bits) | ≈ 0.0315 |
| Uniform Base58 (hash lane, for contrast) | ≈ 1.97e-8 | (53/58)^20 ≈ 0.165 | same by symmetry | same |

Corrections this forces on the inherited numbers:

- **Middle-exactly-twice is structurally impossible for most
  admitted middles.** Every letters-only mechanism (scan, offsets,
  cursor grid-letters/alphabet, bucket, anchor-starts — the bulk of
  agent 130's Tier 1) and every digits-only one (cursor
  digit-stream) has probability exactly 0, not agent 017's
  13.37-bit price. Only mixed-type middles (pair-take, chunk,
  char-skip, take-d, post-text cursor) can pass at all. A census
  that pooled all mechanisms would report a meaningless pass rate;
  the script therefore never pools across mechanisms for the
  verdict, only within family totals printed beside per-mechanism
  lines.
- **Where it is possible, it is ~390× likelier than uniform
  Base58** (alternating pairs 7.7e-6 vs 1.97e-8), the same
  type-constrained inflation agent 070 found for substring-twice
  (~370×). Even so, at this seat's scale (≤53 middles/source) the
  expected number of literal middle-exactly-twice passers per
  family is of order 1e-4: one real passer with clean controls
  would be a genuine lead (expected false count ≪ 0.01, agent
  070's decisive band), while one passer also appearing in
  controls at similar rate would indict the null (value–mechanism
  correlation), not promote the candidate.
- **Frame-exactly-twice (zero token chars) is a weak filter for
  letter middles and a strong one for digit/pair middles:**
  ~20% of letters-only middles pass by chance (literal form), so
  a letters-only frame pass is chance-level and promotes nothing;
  ~1.3% of pair middles and ~0.08% of digits-only middles pass,
  so a pass there is suggestive only in aggregate against
  controls. The repaired form reverses the letter/digit asymmetry
  (letter `o` at 1/26 is rarer than digit `0` at 1/10): repaired
  zero is stricter for letters (0.086) and looser for digits
  (0.0115) — form choice changes which mechanisms the filter can
  even see.
- **Head dependence matters (seat 132's axis).** With the
  canonical E2 head (first 6 of the middle), frame-exactly-twice
  is exactly the middle-zero event above. With an independent
  head of the same type, multiply by the head's zero probability
  (e.g. pair-type head+middle: 13L+13D zero-literal ≈ 0.0034 vs
  canonical 0.0127). Middle-zero is necessary under every head
  rule, sufficient only under the canonical/subset head; the
  census reports middle-zero so seat 132 can apply its own head
  factor without re-running.
- Sub-filters are chance-level and must not be upgraded: `v,w`
  each exactly twice in a letters-only middle has P ≈ 0.0177;
  `9,0,4` each exactly twice in a digits-only middle P ≈ 0.0237.
  Either occurring once in this census is expected noise (the
  analogue of agent 070's trigram-twice warning).

## CI census + check design (`check_133_mask.py`)

Middle mechanisms (agent 130 tiers 1–2 subset, identity middle,
exact-20 or declared first-20, no tiling; a take-d concatenation
under 20 chars is dropped and counted, never padded):
next-matching fwd/back/restart/next-letter, per-anchor offsets
`+(d+1)`/`+(d-1)`, char-level skip-`d`, cursor-advance (digit
granularity, base 0/1, take/sorted) over grid-letters /
alphabet-cycle / digit-stream / grid-pairs-first-20 /
post-text-alnum pools, two-digit-chunk offset-from-first-anchor
take-pair, bucket first-appearance (all/coloured) first-20,
take-`d` runs (chars/pairs/row) first-20, next-matching fwd from
each of the 20 anchors as start. ≤53 middles per source × 5
sources (real grey O; controls M/G/N digit sequences with their
own anchors; shuffled grey, seed 20261211, O anchors) = ≤265
middles. Local-window (127) and skip-across-pools (124) middles
are not regenerated here; their type classes (letters-only /
mixed) are already represented, and seats 131/132/139 own the
full admitted list.

Per middle the script censuses, counts only: literal/repaired
case-folded exactly-twice, at-least-twice, and zero-token at
middle level; case-sensitive literal exactly-twice and zero;
generated and unique counts; expected counts from the formulas
above summed over unique middles. Oracle checks: **every**
middle's canonical literal frame and repaired frame under
sha256, regardless of filter outcome (filter ranks, never vetoes
— agent 070; a wrong filter reading must not suppress the only
solve). Folded passers (middle-exactly-twice or zero-token, either
form) additionally get sha256(middle) and sha256d(literal frame).
Offers ≤ 265×4 = 1,060 ≪ cap 20,000; truncated must print 0.
Overlap note: canonical literal-frame sha256 for some mechanisms
was already oracle-checked by earlier seats (092/121–129 E2
lanes); those repeats are harness duplicates only within this
script and are the price of the no-veto rule — the new content
of this seat is the census and the repaired-frame/passer lanes,
not a claim of 1,060 new candidates.

## How to read the CI output (pre-registered)

- `lit_exact`/`rep_exact` ≥ 1 in `real` with 0 in all controls:
  decisive-band lead for that mechanism (expected ~1e-4/family);
  promote that mechanism's frame lanes in seats 131/132/140.
  The same count in controls: null failure, recalibrate, no
  promotion.
- `lit_zero`/`rep_zero` in letters-only mechanisms: compare
  against `exp_*_zero` and controls; agreement = chance, the
  expected outcome. A large excess in real only (≫ expected and
  ≫ controls) would suggest the middle source itself avoids
  token chars — a mechanism property to explain, not yet a solve.
- `case_exact`/`case_zero` are structural diagnostics: for
  uppercase letter middles `case_zero` can pass while folded zero
  fails; that gap measures how much of the filter's strength is
  the case-folding assumption. If the author's "appear 2 times"
  is case-sensitive glyph counting, the folded census overstates
  the filter and seat 137 must say so.
- Any `HIT` line: stop, report hit-exists only, never print the
  candidate (harness law).

## Candidates checked

0 in this seat (no local run). CI will oracle-check ≤1,060 offers
under cap 20,000, real and controls reported separately.

## Hits

0 pending CI. Puzzle remains NOT SOLVED.

## Verdict

The each-char-twice filter survives contact with batch 14 only in
split form. As a middle-level filter it is structurally dead for
the letters-only/digits-only majority of admitted middles and,
where mixed-type middles make it possible, ~390× weaker than the
uniform-Base58 price yet still decisive if it fires once at this
census scale with clean controls. As a frame-level filter it is
an exclusion test (zero token chars in head+middle), weak for
letter middles (~20% chance pass), meaningful only against
controls for pair/digit middles, and vacuous in its
at-least-twice form. The two readings are mutually exclusive, so
batch 14 must state which one any claimed pass used. The CI
census in `check_133_mask.py` measures all of this per mechanism
against type-constrained expected counts and M/G/N/shuffled
controls, with the filter ranking but never vetoing oracle
checks.

## Next

1. Coordinator: wire `check_133_mask.py` into CI with the rest of
   batch 14; report per-family census vs expected, controls
   separate, truncated=0, hits as printed.
2. Seat 137: use the level split (middle-twice ⊥ frame-twice,
   frame-≥2 vacuous) and the case-sensitive vs folded gap in the
   designability analysis; do not re-price with uniform Base58.
3. Seat 140 synthesis: a mechanism with a real-only
   middle-exactly-twice pass is live; zero-token passes alone,
   at chance rate vs controls, close the frame reading for
   letters-only middles.
