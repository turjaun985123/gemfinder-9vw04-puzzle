# Agent 183 — Adversarial: grey-map hint as misdirection, strongest non-grey mechanism

Status: NOT SOLVED. Candidates checked locally: **0** (CI only, per law).
Script: `tools/ci/check_183_adv.py`, cap 20,000, pre-registered
14,760 offers, counts/hits only. Hits: **0 pending CI**.
Context: 180/200 seats, hits 0; grey has never beaten M/G/N/shuffled
controls in any pipeline (agent-160 §2, agent-170, agent-180).

## Hypothesis (adversarial premise)

The 2026-12-11 sentence — "Those grey numbers aren't shift
instructions — they're a map" — is misdirection, and the real
selection/order driver is a non-grey mechanism: a colour class
(blue `M`/`G`, lavender `N`), the letter cycle, the whole digit
stream, the post text, or the token. Prior, stated honestly: low.
The grey sentence is the author's latest and most specific hint, a
correction (shift → map) of exactly the kind a metered puzzle makes
(agent-091 row 1, agent-099); misdirection requires the most
specific statement to be the false one. But the author also says
"the spelling is incorrect on purpose", "not taking things at face
value", and at least one catalogued statement must be non-literal
(agent-091 baseline, agent-097 §A), so the premise is not absurd.
And grey's perfect record of *not* beating controls is what this
premise predicts. It is equally what "grey is real, mechanism
unknown" predicts — the nulls alone do not discriminate. What
discriminates is whether a non-grey mechanism can be stated that
is (a) stronger on the hint record and (b) not already exhausted.

## The best case, ranked

1. **Lavender `N` (strongest single rival).** `N` is, with `O`, one
   of only two uniquely coloured letters (20 pairs each; `M`/`G`
   share blue, agent-007). The 2026-03-01 hint says "Every **N**th
   character … fixed interval skip cipher" — the letter `N` is in
   the hint text itself, and `N` = 14th letter gives 1050/14 = 75
   exactly (agent-007 link 1). The `N` digit sequence has the
   oddest skew of the special classes (no 0, no 7, mean 5.9;
   agent-062). If the author wanted solvers staring at grey while
   the map was lavender, every ingredient is already in the post.
2. **Blue `M`+`G` combined (40 anchors).** The only shared colour,
   hence the only class whose *combined* interleaved digit stream
   (40 digits) has never been a map driver: batches 11–18 ran `M`
   and `G` separately, as controls. A 40-char extract is also the
   shortest fragment that is BSGS-feasible at any placement
   (agent-097 §C, agent-180 §2), so blue-40 is the one non-grey
   source whose natural output length matches a known completion
   route. Why `M` pairs with `G` remains unexplained (agent-006,
   agent-091 row 7) — under this premise, that pairing *is* the
   mechanism, not decoration.
3. **Non-grey special `M`+`G`+`N` (60 anchors)** and special-80:
   "ignore the grey, take everything else coloured" — the exact
   inverse of seat 164's grey-only reading of "I don't like
   rainbows". Weaker: no hint names the union, and 60/80-char
   extracts overshoot every target length, so the encoding must
   hash (E1/E3) rather than complete.
4. **Whole digit stream.** Its structure is real and unexplained
   (no equal digits at lags 1–3, +1 suppressed 6 vs −1 28, P-arc;
   agent-091 row 5), and batch 15 identified no generator. But a
   stream is not a mechanism: every stated encoding of it has been
   checked (census below), and generator ID would not recover the
   key absent a seed=key link (batch-15 README).
5. **Token `9vwo4`.** Live as a *filter* only (agent-091 row 2);
   it supplies 13.4–48.7 bits and cannot be the mechanism
   (agent-097 §B, agent-137, agent-177).
6. **Letter cycle / post text.** Dead as channels, by proof and by
   controls respectively (census below). The cycle is scaffold;
   the prose is vocabulary.

## Why misdirection alone revives nothing — the control trap

The decisive fact against a naive version of this premise: **the
non-grey single-letter drivers have already been oracle-checked,
as controls, through the identical pipelines built for grey.**
Batches 11–14 alone ran M/G/N + shuffled controls at
1,208 + 990 + 23,464 + 36,848 checks against ~15,943 real, hits
0/0 (batch READMEs 11–14); batch 16 (37,565 checked) and batch 17
(53,247 oracle-checked) likewise, hits 0. Agent-062 found blue and
lavender controls scoring *same or better* than grey under batch-06
mechanisms — and still no hit. So if `N` (or `M`, or `G`) were the
real driver under any semantics in the cross-product (batches
11–12, 960 combos), scan semantics (batch 13), mask-middle frames
(batch 14), mirror variants (batch 16) or rainbow lanes (batch 17),
the control lane would have produced the hit and stopped the line.
It did not. Misdirection therefore only helps if the real
mechanism lives in a cell the control design never touched. There
are exactly two such cells with a hint behind them, and this seat
tests both; everything else is census-covered below.

## Unspent lanes tested (pre-registered, cap 20,000)

**Family A — combined-class drivers (8,640 offers).** Sources:
`real_blue40` (`M`+`G`, 40 anchors interleaved), `real_nongrey60`
(`M`+`G`+`N`, 60). Semantics are the established map readings, so
the *source* is the only new variable: cursor-advance over pools
{all 525, special 80, default 445} × base {0,1} × start {0, first
anchor} × take {letter, digit, pair} (36 extracts); offset from
anchor sign × base {−1,0,+1} × take (18); next-matching-digit scan
forward/backward × take (6). 60 extracts/source × shapings T1–T4 ×
mirror × encodings E1 `sha256`, E2 mask-frame `sha256`, E3
`sha256d` (canonical batches 11–14 semantics). Direct anchor
streams are deliberately excluded — seat 093 already hashed the
blue and blue+lavender class streams as passphrases.
Controls, identical pipeline, separate families: matched-length
default-colour anchor sets (`A`+`B` = 40, `A`+`B`+`C` = 60) and
shuffled-digit copies of both real drivers (seed 20261211).

**Family B — special-letter skip strides (6,120 offers).** The
skip-cipher hint's interval named by alphabet position: `G`=7,
`M`=13, `N`=14 (real), `O`=15 (grey comparator). Seat 093's skip
family ran strides 20, 21, 25, 26, 22, 27 only; seat 075's
strides {2,3,5,7,11,13,21,25,26,50} were pair-collapse windows,
a different semantics. Here: 6 sources (whole grid, letters,
digits, swapped pairs, column-major, reversed whole) × every
offset × shapings {identity, lowercase, reversed,
lowercase+reversed} × {E1, E3}, plus identity with the four token
affixes seat 093 used, E1. Controls: neighbour strides 8, 12, 16,
which name no special letter — same pipeline, so a stride-14
signal must beat its own neighbours, not just exist.

Total offers 8,640 + 6,120 = **14,760 < 20,000 cap**, asserted
in-script; `truncated` must be 0. No shaped string is 51/52 chars
(A lengths 40/60/80/120; B lengths from 1050/525 over the listed
strides, none 46–52 even affixed), so no literal-WIF lane is
offered — seat 134 covers that gate. Script asserts grid shape,
the 26-cycle, anchor census (40/60/40/60, grey 20, lavender 20),
pool sizes, shuffle-as-permutation, and the offer arithmetic
before checking. Counts/hits only; a hit is the harness's bare
`HIT` + exit 2, in any family — a control-family hit is a pipeline
bug or a different puzzle, stop and report (agent-160 §5 rule).

## Negative census — everything else non-grey is covered

| Non-grey mechanism | Covered by | Bound / verdict |
|---|---|---|
| `M`, `G`, `N` single-letter map drivers (all semantics) | batches 11–14, 16, 17 controls; agent-062 | 62,510 control checks in batches 11–14 alone, hits 0; controls score ≥ grey, no hit |
| Colour-class streams as passphrases (blue, lavender, grey, special, pairs, complements, label/name streams) | seat 093 | 12,371 checked, hits 0 |
| Colour-sequence joint maps `M`/`G`/`N`/`O` into each other/grid | seat 077 | 5,320 real + 5,320 shuffled, hits 0 |
| Colour order / spectrum / colour→case | agent-091 rows 18, agent-064, agent-097 §A | dead: colour = f(letter), 525/525, zero extra bits; case yields only {g,m,n,o} |
| Letter cycle as information channel | agent-091 row 17, agent-097 §A | dead (proof): one fixed 26-cycle, phase only |
| Letter-position / A1Z26 stream decodings | seat 078 | 11,848 checked, hits 0 |
| Whole-grid / row / column / digit strings, post phrases, token affixes | seat 071 (+072 hash constructions) | 852 + 232 checked, hits 0 |
| Skip strides 20/21/25/26 (+22/27), mirror/dihedral/snake readings | seat 093 | in the 12,371 above, hits 0 |
| Digit stream as BSGS endpoints / scalar intervals (incl. `M`+`G` 40-digit, special 80-digit) | agent-047, agent-091 row 27, agent-180 | intervals tiny-anchored or infeasibly wide; NO-GO |
| Digit generator identification | batch 15 (seats 141–150) | no tested class reproduces fingerprint; ID alone recovers nothing |
| Post-text letter codes (acrostic, every-Nth, word lengths, mirror prose) | agent-097 §B, agent-091 row 23 | dead with controls; 82% of shuffles beat the real post |
| Token literal / as number / Bech32 containment | agent-097 §B, agent-091 rows 2/20 | dead; `9vwo4` survives as filter only |
| Mask 36 as coordinates; mirror token readings | agent-097 §B | dead; `0` is mirror-invariant and Base58-invalid |
| Special-80 / grey-20 pair-collapse token reachability | agent-065, seat 075 | token structurally unreachable; gate_pass 0 |

Residual not covered by this census or this seat, stated plainly:
a combined-class driver under semantics outside family A's three
(e.g. two-digit chunks over blue-40, bucket/order over blue pairs
à la seat 126), and any mechanism whose pool/semantics pair was
never in the batches 11–14 design at all. Those need their own
pre-registration; they are not evidence for the premise.

## Reading rules (fixed before CI)

- A hit in `real_blue40`, `real_nongrey60`, or `skip_real_*` with
  controls clean: the misdirection premise is vindicated in that
  cell; stop, owner-only identification per law, never print the
  candidate.
- Hits 0 everywhere (expected): combined-class drivers under the
  three established semantics and special-letter skip strides are
  exhausted as enumerated. Combined with the census, every
  non-grey mechanism anyone has stated is then either dead by
  proof/controls or exhausted in CI — and the grey sentence,
  misdirection or not, remains the only author statement naming
  an operation (agent-170 §1 specificity benchmark). The premise
  demotes to: possible, mechanism-free, no remaining stated cell.
- Gate/metric separation is not claimed either way: this seat's
  only signal is `hits`, per the programme's counts/hits law.

## Candidates checked

0 locally. Expected in CI: 14,760 offers (8,640 family A across
2 real + 4 control families; 6,120 family B across 3 real +
1 grey-comparator + 3 control stride families), checked ≤ offers
after dedupe, truncated 0 by arithmetic.

## Hits

0 pending CI. Puzzle remains NOT SOLVED (180/200, hits 0).

## Verdict

The strongest non-grey case is lavender `N` (unique colour, named
in the skip hint, skewed digits), then combined blue-40 (the only
class never run as a driver, natural 40-char output). But the
control design has already oracle-checked every single-letter
non-grey driver through every grey pipeline, hits 0 — so
misdirection, if true, must hide in a cell controls never touched.
This seat closes the two hint-backed such cells (combined-class
drivers; `G`/`M`/`N` skip strides) under matched controls inside
the cap, and the census above shows the rest of the non-grey space
— colour streams/maps/case, letter cycle, whole digit stream,
post text, token — is already dead or exhausted with citations.
Pending CI, the premise is coherent, low-prior, and now testable
exactly where it could still be true.

## Next step

Coordinator wires `check_183_adv.py` into batch-19 CI (one push
per batch), reports per-family counts and hits verbatim. If hits
0, record the misdirection premise as demoted per the reading
rules and do not re-run these cells under renamed axes; the
remaining author question gains a clause — "is the grey sentence
itself the misdirection, and if so which colour class is the
map?" — alongside agent-100's five.
