# Agent 281 — Pubkey relation hunt round 2

**Status: NOT SOLVED. Candidates checked locally: 0. Hits: 0
(cumulative, unchanged). Checker written, NOT run locally
(workspace law); counts below are the pre-registered
CI-pending bound.**
Checker: `tools/ci/check_281_alg.py` — stdlib +
`tools/ci/harness.py`, deterministic, counts/hits only, hard
cap 20,000, planned generated bound 15,272 asserted in-script.

Programme state at seat start: 280 agents ran (batches 21–28
read: MITM solver ready but real run NO-GO, fragment census
frozen at F=169, grey residual 9/9 cells null, digit generator
closed provenance-only, key-first and puzzle-first both
strained with null leading, public surface null, encoding zoo
null as enumerated), hits 0, NOT SOLVED, grey never beat
M/G/N/shuffled controls. This seat is algebraic closure, not
a new lead.

## Hypothesis

The private scalar `d` (target `T = d·G`, published compressed
pubkey `039d7ce8…3475b`, public) was *built* by arithmetic an
author might plausibly do, rather than being a bare hash of one
string: a function of the pubkey coordinates themselves, a
polynomial/rational function of one grid-derived scalar, a
small-coefficient combination of two or three grid-derived
scalars, or a small combination of named hash-to-curve points.
A hit is proof (full point equality, or x-only = relation hit
= negated key via the harness); a miss closes exactly the
enumeration below, nothing more.

Prior is low and stated plainly: no author hint mentions
coordinate arithmetic, polynomials, or point combinations
("a little bit of understanding with math" is generic, and the
Shanks/rainbow hints were demoted to pointer/vocabulary in
batches 17–18); most families here are scalar candidates in
relation clothing (see Evidence); and the construction-direction
syntheses (seats 249/259) put ~83–88% weight on the null. The
seat's value is finite closure of the unspent relation shapes
at low cost.

## Method (pre-registered; caps fixed before any CI run)

Already spent, **not re-offered**: seat 178 (15,283 checks,
hits 0) — `T∓P` in a 45-point small set, `k·P=T` / `P=k·T` for
small `k`, `s·T` in small set, `s²·G=T`, pairwise `s_i±s_j`,
`a·G+b·H` for 8 hash-to-curve `H` at small `a,b`, `a+b·s0`;
seat 179 (19,500 relations, hits 0) — GLV orbit `{±λᵏ}` for
small `s` and small offsets; seat 171 — square roots of pubkey
/hash material mod `p` and `n`. This seat offers only what
those did not:

Scalar sources (deterministic order): 35 real strings = head
(token, token-upper, mask example, prize address, compressed
pubkey hex, grey digits, grey reversed), O/grey digits20 and
pairs40, streams (letters, digits, full grid, column-major
chars, digits reversed), 21 grid rows. Core scalar per string
= SHA-256 BE mod `n`.

| Family | Construction | Generated (bound) |
|---|---|---:|
| `coord` | 48 transforms `f(x,y)` of `T` itself (`±x, ±y, x±y, xy, x/y, y/x, x², y², x³, y³, 1/x, 1/y, (x±y)², x²±y², 2x, 2y, x/2, y/2` mod `n`; byte-reversed, half-swapped, xor-of-halves; `x⊕y`; `(x+y) mod 2²⁵⁶`; rotations of `x`,`y` by 1/8/32/64/128; decimal- and hex-digit reversals), same 48 on 8 control points (`k·G`, k=1,2,3,5, and M/G/N/shuffled-O digits20 core points) | 432 |
| `poly_*` | 24 polynomial/rational transforms per core scalar (`s³, s⁴, s²±s, s³±s, (s±1)², 2s², s²/2, s²±1, 1/s, −1/s, 1/s±1, s±1/s, 1/s², (2s+1)/(s+1), (s+1)/(2s+1), (3s+1)/(s+2), (s+2)/(3s+1), (2s−1)/(s−1)`, mod `n`) × 35 real + 35 byte-shuffled + 8 colour-control scalars | 1,872 |
| `two_*` | `a·s_i + b·s_j`, i<j over first 16 core scalars, a,b ∈ {−3,−2,−1,1,2,3} excluding \|a\|=\|b\|=1 (seat 178 pairwise) | 3,840 real + 3,840 shuffled |
| `three_*` | patterns `(1,1,1)` and the three one-minus placements, i<j<k over first 16 core scalars | 2,240 real + 2,240 shuffled |
| `h_real` / `h_control` | Hash-to-curve points (try-and-increment, even y) for 8 real labels (O digits/pairs, letters, digits, full grid, token+grey, mask+token, address+token) and 8 control labels (M/G/N/shuffled-O digits/pairs); per set `±k·H`, k ∈ {2..10,20,26,36,50}, and pair patterns `(1,1),(1,−1),(−1,1),(2,1),(1,2),(2,−1),(−1,2)` | 404 + 404 |
| **Total** | | **15,272 ≤ cap 20,000** |

Controls (mandatory, identical pipeline, counts separate,
never merged): byte-shuffled core scalars (32-byte BE form
shuffled under `random.Random(281281+index)`) for poly/two/
three; M/G/N/shuffled-O colour strings (shuffled-O = standing
`Random(20261211)` shuffle of the grey digits) for poly,
coord control points, and H labels. The oracle is exact, so
a control hit would be a real hit (same target) or a checker
bug, never a solution to dilute; controls exist to catch
pipeline asymmetry and keep any extraction claim honest.

Anchors asserted in-script from `data/` before any candidate:
grid shape 21×50, 525 pairs, O/M/G/N digit strings (seats
006/008/053), `data/puzzle.json` pubkey/address/token/mask
against the harness target. Synthetic self-test (harness EC
parity, target decompression/order/negation, planted
two-scalar and H-pair shapes, transform counts) runs before
the grind. Output is family counters + bare
`HIT`/`RELATION_HIT` only; no candidate, scalar, point,
extract or key is ever printed. The H family is counted by
full affine equality in-script; scalar families go through
the harness (x-only match = `RELATION_HIT` = negated key =
solve after one negation).

## Evidence

- **Round 1 already took the plausible shapes.** Seat 178's
  null (15,283 checks) kills small offsets, small multiples,
  `s²`, pairwise sums/differences, and small `a·G+b·H`; seat
  179's null kills the GLV/negation orbit at small `s`. What
  remains here is deliberately the residue: coefficients
  2–3 on two scalars, three-term sums, degree ≥3 / rational
  functions, coordinate functions, and H–H combinations.
  Each added free parameter (choice of pair/triple, transform,
  label) is a choice no hint supplies.
- **Honest reduction.** `coord`, `poly`, `two`, `three` are
  scalar candidates (`d = f(x,y)`, `d = poly(s)`,
  `d = a·s_i+b·s_j`, `d = ±s_i±s_j±s_k`); point form buys
  nothing there. Only `h_*` is irreducibly point-level (H's
  discrete log is unknown), and an H hit would prove a
  relation, not by itself yield `d` — it would need private
  follow-up before anyone calls it a solve.
- **Coordinate lanes are construction claims, not attacks.**
  `y` is public decompression of the published pubkey (seat
  171); `d = f(x,y)` for any `f` above would mean the author
  chose the key from its own pubkey coordinates, for which
  there is zero evidence. They are offered once, gated by
  control points, for closure.
- **False-hit probability is negligible:** ~15,272 checks at
  ~2⁻²⁵⁶ each (x-only ~2⁻²⁵⁵), so a CI hit needs no control
  comparison to be decisive and a CI miss is a clean closure
  of this enumeration only. Dedupe across families can only
  reduce `checked` below the 15,272 generated bound;
  `truncated` must print 0 or the bound reasoning is wrong.
- **Exclusions are named, not hidden:** coefficients beyond
  ±3, four-plus-term combinations, core scalars past the
  first 16 for two/three (cap), hash lanes other than SHA-256
  for core scalars (seat 178 spent eight lanes on its source
  set; re-running them here would multiply the bound ~8× for
  no new shape), BIP32/Taproot-style tweaks (a different
  construction story; seat 288/289 territory if wanted), and
  any lane needing a salt or second rule. Relations say
  nothing about where `d` sits in `[1,n)` — no BSGS interval
  conclusion may be drawn either way (seats 178/180).

## Candidates checked

0 locally (checker not run, per law). CI-pending: ≤15,272
generated offers under the 20,000 hard cap (14,464 scalar
family + 808 H point checks), real + controls,
dedupe/invalid/truncated counted by the harness for scalar
families and asserted exact (404/set) for H. Relation hits
are counted separately by the harness and are a solve if
they fire.

## Hits

**0.** NOT SOLVED. Cumulative programme hits remain 0.

## Verdict

Prepared, unverified. If CI prints hits 0 / relation_hits 0
with truncated 0, the pubkey-relation lane is closed as
enumerated across both rounds: no small-offset/multiple/
pairwise/`a+b·s0`/`a·G+b·H` relation (178), no GLV-orbit
small relation (179), and no coordinate-function, polynomial/
rational, two-scalar coefficient-2–3, three-term, or H–H
combination relation (281) over the stated sources, against
byte-shuffled and M/G/N/shuffled controls. That would leave
relation hunting with no unspent author-plausible shape,
consistent with the null-leads state after 280 agents. If CI
fires, the bare token plus the deterministic family order in
the script header reproduces the candidate privately;
nothing is printed or committed, and an H-family hit is a
structural relation to investigate, not a solve, until a key
verifies against `tools/verify.py`.

## Next

Parent/coordinator: run `tools/ci/check_281_alg.py` in CI and
record the printed counters in the batch-29 README. Seat 290's
algebra verdict should cite 178+179+281 jointly as
relation-null-as-enumerated on a null; reopen only with a
named shape outside the exclusion list (e.g. a tweak-derivation
story with author evidence, or coefficients/terms justified by
a new hint) under a fresh pre-registered cap — widening
coefficients or core size without one would be grinding, not
closure. No author contact; no shared-file edits by this seat.
