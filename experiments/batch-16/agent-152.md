# Agent 152 — Mirror doubling of grey picks

Status: NOT SOLVED. Candidates checked: 0 at write time (CI-only;
no local run). Hits: 0. Script: `tools/ci/check_152_mirror.py`.
Cumulative context at assignment: 150/200 seats, hits 0.

## Claim under test

The 2026-12-11 mirror image shows the grid identical on both
faces, with the grey digits as a map ("which characters to take,
and in what order"); the 2025-01-04 hint says to look in the
mirror. This seat tests the doubling reading: a grey extraction
X (20 chars) is combined with its mirror image R = reverse(X) —
concatenated, interleaved, or half-palindromically completed —
and the resulting string is hashed, or a 20-char middle derived
from it is placed in the 36-char mask frame
`******9vw04<20>9vw04`.

Honest prior, stated before any run: weak. Identical faces are
at least as consistent with an identity reading (seat 154's
question) as with doubling; doubling is an added operation no
hint states. Batch 14 demoted mask-middle to weak (agent-140
§5 applied; batch-14 README: real 9,304, controls 36,848,
hits 0), so the frame lane here is secondary. The primary lane
is the direct hash of the doubled/interleaved string.

## What mirror doubling adds beyond spent lanes

- Prior mirror work only reversed a whole extract: M1 in the
  batches 11–12 cursor cube and batch-13 scan lanes hashed
  reverse(X) and framed reverse(X) as an E2 middle. Bare X and
  bare R, direct and framed, are therefore spent — this seat
  does not generate bare X/R at all, and excludes any frame
  middle equal to a base X or R, counting the exclusions
  (`middles_excluded_spent`) instead of re-offering them.
- New here: strings that mix X and R — X+R, R+X (exact
  palindromes), block interleavings at block sizes 1/2/5/10 in
  both orders, length-20 interleaving prefixes, and four
  half-palindrome completions — hashed directly
  (sha256/sha256d), plus mask frames whose middle is an
  interleaving prefix, a half-palindrome, or the even/odd-
  position subsequence of a length-40 form. None of those
  strings was constructed by the M0/M1 lanes or by batch 14's
  identity middles (agent-130 §4 froze middles to identity
  form; transforms/reversal were seat 135's passphrase lanes
  over the frame, not over doubled extracts).
- Residual overlap that cannot be excluded by construction
  (e.g. a doubled string coinciding with some other seat's
  passphrase) is not claimed away; within-seat duplicates are
  deduped and counted, and harness scalar duplicates are
  reported as duplicates, never as new checks.

## Pre-registered grid (fixed before running)

Base extracts, 18 per family, each exactly 20 chars, identity
form, agent-130 §4 numbering: scan cont-fwd / restart-per-
anchor / cont-back take letter (items 1/2/3); per-anchor offset
+(d+1) / +(d−1) take letter (items 5/6); two-digit chunk as
absolute pair index take pair (item 12); cursor-advance digit
granularity (item 13): pools grid-letters (525) /
post-text-alnum (267) / alphabet-cycle
`TUVWYZROBMJKHLXQNPACDEFGIS` (26) × base 0/1 ×
take-order/sorted-order = 12.

Mirror forms per base X, 16 total, lengths 20/40 only:

| Length | Forms |
|---|---|
| 40 | X+R, R+X (even palindrome completions); block interleavings of X/R at block 1/2/5/10, X-first and R-first (8) |
| 20 | first 20 of block-1 interleavings, X-first and R-first (2); half-palindromes X[:10]+rev(X[:10]), rev(X[:10])+X[:10], X[10:]+rev(X[10:]), rev(X[10:])+X[10:] (4) |

Odd palindrome completions (39 chars) are outside the seat's
length-20/40 scope and are not added.

Lanes: sha256 and sha256d of each unique form; mask frame
`middle[:6] + 9vw04 + middle + 9vw04` under sha256 and
sha256d, where middle variants are the form itself (length 20)
or first-20 / last-20 / even-position / odd-position chars
(length 40), minus spent X/R middles (excluded and counted).
Literal-WIF gate: no form (20/40) or frame (36) is 51/52
chars, so gate evaluations = 0 by construction, asserted and
printed in CI rather than assumed.

Controls, identical pipeline, counts separate, never merged:
M, G, N digit/anchor sequences and shuffled grey
(`random.Random(20261211)` shuffle of
`10219675314392290314`, O anchors).

## Accounting bound

Per family: forms generated 18 × 16 = 288, direct offers
≤ 576; middle instances ≤ 18 × (6 + 10 × 4) = 828, frame
offers ≤ 1,656; total offers ≤ 2,232 per family, ≤ 11,160
over the 5 families, under the hard cap of 20,000 oracle
checks. Truncated = 0 by construction (the offer bound is
below the cap; duplicates/invalid scalars do not consume it).
Exact unique-form / unique-middle counts are data-dependent
(dedupe) and will be read from CI output, not asserted here.

## Candidates checked

0 at write time. CI will report per-family generated /
duplicates / checked / hits; counts and hits only, never
candidate strings or keys. On a hit the harness prints bare
`HIT` and stops; the candidate is reproduced privately from
the deterministic generation order recorded in the script
docstring, never from CI output.

## Hits

0. Puzzle remains NOT SOLVED pending this seat's CI run.

## Verdict (pre-registered reading)

- Hit > 0: solved by exactly that base/form/lane; report
  counts only, no key, wait for the owner.
- Hits 0, controls 0: mirror doubling over these 18 base
  extractions, in these 16 forms and lanes, is dead as
  enumerated. It does not kill doubling over other extractions
  (match-count scan middles, agent-130 §3 item 1, remain
  untested in every form), other block structures, or the
  identity reading of the mirror image. Given batch 14's
  demotion, a null here should not be rescued by widening
  block sizes, transforms, or frame variants post hoc.
- No control separation is expected or measurable short of a
  hit: every family runs the identical grid, so a null is a
  null for grey and controls alike.

## Next

Coordinator: wire `check_152_mirror.py` into batch-16 CI,
report real/control checked counts, duplicates, excluded-spent
middles, truncated (expected 0), and hits against the bound
above; record the verdict per the pre-registered reading.
