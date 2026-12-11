# Agent 163 — Colour-order = reduction order (spectrum sequencing as R1–R3)

**Status: NOT SOLVED. Candidates checked: 0 locally, hits 0. CI
pending; no CI result is claimed here.** Seat 163/200, batch 17
(rainbow-table metaphor reinterpretations). Programme context from the
coordinator: 160/200 seats done, hits 0. Batch-17 seats run in
parallel; nothing about their results is claimed here.

Script: `tools/ci/check_163_rainbow.py` (stdlib +
`tools/ci/harness.py`, not run locally; workspace law). It prints
counts/statistics/hits only — never an extract, candidate, scalar or
key. On a hit the harness prints counters plus a bare `HIT` and the
script exits 2 without naming the family or candidate.

## Hypothesis

The author's rainbow hints culminate in a textbook rainbow-table
chain diagram (H, R1–R3, 2026-12-08) and "Rainbow table my friend"
(2026-12-08), alongside "I don't like rainbows" (2024-12-22,
2025-01-04) and the 2026-12-11 grey-map hint ("Those grey numbers
aren't shift instructions — they're a map. They tell you which
characters to take, and in what order"). In a rainbow table the
reduction functions R1, R2, R3 differ per column; that is the only
place an *ordering* enters the metaphor. Hypothesis: the reduction
order is the colour-class order. Colour is a pure function of the
letter (agent 158): default white/pink 445 pairs, blue M+G 40
(20+20), lavender N 20, grey O 20, of 525 pairs — so ordering the
classes is ordering letter-sets, and a chained reduction is a cursor
extraction whose active pool switches class each round. Null: class
order is presentation only, no pre-registered lane below hits, and
the spectrum orders do no better than the permutation controls
(they cannot "do better" short of a hit — see reading rule).

## 1. Pre-registered method (bounded, fixed before any run)

**Classes and pools.** Four classes — grey (O, 20), lavender (N, 20),
blue (M+G merged in row-major order, 40), default (all other letters,
445). Each class pool is its pairs in row-major grid order. Blue is
*not* split into M-block/G-block in this seat (limitation, §4);
agent 158 already covered M/G/N/O block orderings of special
partners under mirrors.

**Orders: real vs permutation controls.** Spectrum cycle
S = (grey, lavender, blue, default): achromatic first, then
violet/lavender, then blue, then the pink/white default — increasing
wavelength with grey at the achromatic end (the "don't like
rainbows" colour first). **Real orders** = the 8 dihedral orders of
S: its 4 rotations and the 4 rotations of its reverse (a reduction
cycle may start at any class and run either way round the spectrum).
The other **16 permutations are controls**, identical pipeline,
separate families, never merged into real totals. For chained
R1–R3, an ordered triple of 3 distinct classes (one class omitted,
as R1–R3 has three reductions for four classes): **real triples** =
the 8 contiguous length-3 segments of S or its reverse; the other
16 ordered triples are controls.

**Families** (extracts in memory only; representations =
letters / digits / pairs throughout):

- **A. Class-block:** class pools concatenated in the given order,
  within-class forward/reverse. 24 orders × 2 × 3 = 144 extracts
  (48 real, 96 permutation-control). This is the full grid re-sorted
  by colour class — distinct from agent 158's special-only,
  mirror-partner orderings.
- **B. Grey map over class-ordered pool:** canonical cursor
  semantics (advance by v+base mod pool, take; ROSTER2) over the
  525-pair concatenation in class order. Map = grey digits
  `10219675314392290314` (real) or M/G/N/shuffled-grey digits
  (controls, shuffled seed 20261211); base 0/1 × listed/sorted map ×
  3 representations. 24 × 5 × 12 = 1,440 extracts (96 real,
  192 permutation-control, 1,152 map-control).
- **C. Chained R1–R3, block form:** map digits split 7/7/6 across
  the three rounds; each round's cursor runs inside that round's
  class pool only, so the reduction function changes per round.
  Cursor reset per round or carried (reduced mod the new pool size);
  base 0/1; maps as in B. 24 triples × 5 × 2 × 2 × 3 = 1,440
  extracts (96 / 192 / 1,152 as in B).
- **D. Chained R1–R3, interleaved form:** step i takes from
  triple[i mod 3]'s pool, so the reduction changes every step;
  single carried cursor or one cursor per class; base 0/1; maps as
  in B. 1,440 extracts (96 / 192 / 1,152).

**Encodings:** E1 sha256(extract), E2 sha256(36-char mask frame:
first 6 of extract tiled + `9vw04` + extract tiled/truncated to 20
+ `9vw04`), E3 sha256(sha256(extract)) — ROSTER2 canonical lanes,
via the harness (dedupe across families; duplicates counted).

**Budget (asserted in script before checking):** 4,464 extracts
(336 real, 672 permutation-control, 3,456 map-control) × 3 encodings
= **13,392 planned oracle offers ≤ cap 20,000, truncated must print
0** (asserted after the grind). Checked will be less than offers
where extracts duplicate (§2 predicts duplication in B).

**Overlap audit:** no mirror (batch 16), no iterated-hash chain on a
fixed extract (seat 165), no reduction-as-grey-map formalisation
without colour classes (seat 161), no grey-only exhaustive lanes
(seat 164). This seat's distinct objects are the 4-class orders
including default, the class-ordered pool under the grey map, and
pool-switching R1–R3 chains.

## 2. Analytic evidence (asserted/printed by the script)

- **Colour adds no information beyond the letter.** Colour =
  f(letter), so a class order is exactly an ordering of the
  letter-sets {O}, {N}, {M,G}, {other 22 letters}. Any hit here
  would equally be a letter-set-ordering hit; the rainbow reading
  is a motivation for the order set, not extra entropy. The default
  class is heterogeneous (22 letters, 445 pairs), so "default" as
  one reduction step is the coarsest move in the design.
- **Cursor-reach bound (family B).** The cursor starts at 0 and only
  advances, by v+base per step, so after 20 steps it sits at
  sum(map) + 20·base unless it wrapped. Grey digits sum to 72, so
  the cursor index never exceeds 92 (base 1) in a 525 pool: **no
  wrap, and only the first 93 positions of the class-ordered pool
  can ever be taken.** Consequences, all forced: any class placed
  after a 93+ prefix is unreachable (default-first orders — 6 of
  24 — take *only* default pairs); permutations sharing the same
  reachable prefix produce identical or near-identical extracts, so
  duplicate counts in B are expected and are not evidence; and the
  effective hypothesis in B is mostly about which small class comes
  first, not the full 4-class order. The script prints each map's
  digit sum, reach bound, and the distribution of reachable-class
  counts over the 24 orders. (Control maps have their own sums,
  likewise asserted < 525, so the same no-wrap logic applies.)
- **Small pools wrap, default does not (families C/D).** In grey /
  lavender pools (20) and blue (40) the cursor wraps freely, so
  chained rounds genuinely cycle their class; a default round
  (445) only ever samples its first ~dozen positions per chunk.
  A chain whose spectrum segment omits default (grey–lavender–blue
  and rotations) is therefore the only fully-cycling chain — which
  is also the literal "don't like rainbows / grey-first" reading.
- **Reading rule registered in advance:** oracle lanes are decided
  by hits only. With 336 real extracts against 4,128 control
  extracts, a real-family hit with no control hit would support
  the spectrum-order reading; a control-family hit (permutation or
  M/G/N/shuffled map) would invalidate that reading and must be
  reported as such, not as a solve path. Duplicate/truncation
  counters are pipeline diagnostics, not signal. No partial-credit
  metric (near-miss, prefix match) is defined or will be invented
  after the fact.

## 3. Pending CI (values not claimed here)

The script prints: class sizes and order/triple counts; per-map
cursor-reach bounds and reachable-class distribution; planned
extracts by category (real / permutation-control / map-control),
planned offers vs cap; per-family harness counters
(generated/invalid/duplicates/truncated/checked/hits) with real and
both control kinds separate; and `truncated=0 hits=0` on exhaustion,
or a bare `HIT` with exit 2.

Prediction registered in advance: family B shows heavy duplication
across permutations sharing a reachable prefix (§2), and no lane
hits — colour order as reduction order then closes within these
pre-registered lanes, leaving the rainbow metaphor to seats
161/164–170 to place as mechanism or misdirection. If a real-family
lane hits, stop and report per law; do not widen the order set
post hoc.

## 4. Verdict so far

Analytically, the colour classes give exactly four orderable blocks
and the spectrum cycle gives a principled 8-of-24 real order set,
but the grey map's small digit sum (72) means the class-ordered-pool
lane can only ever reach its first 93 positions — the full
permutation is mostly untestable there, and only the chained
R1–R3 lanes (C/D) exercise every class in sequence. Those chains,
plus the class-block and pool lanes, are what CI will decide:
4,464 extracts, 13,392 planned offers, cap 20,000. Limitations:
blue not split M/G; chain chunk split fixed at 7/7/6 (block) and
step-mod-3 (interleaved); sorted-map variant only in B; no
hash-feedback chain (output digits of one round do not become the
next round's map — that is seat 161/165 territory). **NOT SOLVED,
hits 0, CI pending.**
