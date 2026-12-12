# Seat 294 — Generator / construction verdict v3

Scope: synthesis of batch READMEs 21–29 only. No local runs, no oracle
checks, no author contact. This seat adds no candidates and no hits;
it adjudicates what batches 21–29 did to the generator question and to
the two construction hypotheses.

Definitions, as used in batches 25–26:

- **K** — key-first: a real key/WIF existed first and the puzzle was
  retrofitted around it.
- **P** — puzzle-first: the puzzle material was constructed first and
  the key derived from it.
- **N** — null/neither as simulated: flawed, metered, unknown, or some
  other mechanism not captured by the K/P simulations.

## Verdict

1. **Generator: CLOSED as a search lane, provenance-only if reopened.**
   Batch 24 (seats 231–240) rejected all simple RNG, spreadsheet, and
   constrained models as the sole mechanism, and seat 240 already set
   the default to CLOSED. Nothing in batches 25–29 identifies a
   generator, a seed, or a tool. The two structural findings point
   away from a naive generator story rather than toward one: the
   letter cycle is a two-block decomposition, "not shuffle-shaped"
   (239), and the image layout is a pair-unit machine with no spacing
   code (235). A generator claim now needs an external datum — e.g.
   the author's promised breakdown naming a tool, order of operations,
   or seed format — not another variant sweep.
2. **Construction: D-BOTH-STRAINED stands.** K was strained as
   simulated in batch 25, P was strained as simulated in batch 26,
   and batches 27–29 rescue neither. The null still leads by a wide
   margin.
3. **Weights: no material change from batch 26.** Batch 25 judged
   K10.2 / P6.5 / N83.4; batch 26 judged K6.4 / P5.5 / N88.1.
   Batches 27–29 tested escape routes around K/P, not K/P themselves,
   and every escape came back null or conditional (below). That is
   weak evidence for N at most — we falsified our own enumerations,
   not the author's mechanism — so v3 keeps approximately
   **K ≈ 6, P ≈ 5–6, N ≈ 88–89** as judgement, explicitly not a
   measured posterior. Inventing a more precise update would be
   false precision; there is no likelihood ratio in batches 27–29
   that applies to K vs P vs N directly.

## Why K stays strained (batch 25, unrepaired since)

- The embedding fingerprint comes from filler, not the key (241), so
  the most visible structure is not evidence of key-first embedding.
- Token-twice grinding is infeasible and the mask is schematic (242):
  a literal key-first reading of the `9vw04` example does not survive
  costing.
- WIF-cycle retrofit is dead by I/O membership; only a manual A-skip
  variant survives, narrowly (248).
- Colour (MNO+G) is post-hoc (245) and dimensions are
  coincidence/crop-compatible (246); tweak families fail (247).
- The one pro-K datum remains the old wallet, LR ≈ 10.5 (258) — a
  pre-existing funded address fits K better than P. It is already
  priced into the K ≈ 6 weight; batches 27–29 add nothing to it
  (prize simply unmoved, 268).

## Why P stays strained (batch 26, unrepaired since)

- Passphrase expansion offers no prediction (251); skip-native
  construction is strained, with the digit-pair seam scan negative
  in effect (252).
- The fingerprint mixture bound is LR ≤ 2 vs null (254): the grid's
  statistics cannot distinguish P from N, so P gets no fingerprint
  support.
- Manual construction is rejected as the sole mechanism (255), and
  token construction, while it beats grinding, has a strained
  timeline (257).
- Hints strain P weakly; metering is indistinguishable (256). Batch
  27's judgement that a flawed first puzzle is favoured ~3:1 over
  deliberate metering pushes that residual toward the flawed branch
  of N, not toward P.

## What batches 27–29 changed — and did not

- **Batch 27 (public surface): SURFACE-NULL in the index.** No new
  operational item, close claims LR ≈ 1 and unreconstructible,
  self-change confirmed. This removes "someone already published the
  mechanism" as a live possibility and adds no construction evidence.
  The one genuinely new fact is forward-looking: an author breakdown
  promised "next week" (also noted in batch 28). That is the single
  most likely source of a generator/construction datum, and it is
  external, not searchable.
- **Batch 28 (encoding zoo round 2): ENC-NULL-AS-ENUMERATED.**
  83,432 checked, hits 0. Base conversions, pair→byte, colour stream
  (period-26, zero conditional entropy), stego residuals, QR/barcode
  (structurally dead), phonetic, coordinate, musical/keyboard — all
  null as enumerated. An encoding layer that would have made P
  mechanically clean, or K's retrofit legible, is not in this zoo.
  Colour > coordinate > base > pair remains only a ranking of dead
  lanes (279), not a lead.
- **Batch 29 (algebraic lanes): ALG-CONDITIONAL-ONLY, no interval.**
  BSGS containment fails (283), metadata is >86 bits short (284),
  kangaroo is only a conditional plan (285), checksum algebra owns
  no digit (282), hash160 is inert beyond the pubkey (288). The
  negation-tiling MITM improvement (289) is real but still ~2^30.6
  giant steps with no interval to apply it to. Algebra therefore
  cannot currently substitute for knowing the construction: without
  an interval derived from the puzzle, BSGS/rainbow hints remain
  unanchored, which is itself mild evidence for N (hints as flavour
  or flaw) over a clean K or P design.
- **Batches 21–23 (MITM + census + grey residual)** are orthogonal:
  they price and prepare a fragment search (design READY, real run
  NO-GO pending CI gates, 210; tiers R0/R1 and rules D1–D8, 220) and
  close the 9 grey-residual cells as enumerated (batch 23, 35,239
  checked, hits 0). They neither support nor undermine a generator
  story; they are the remaining *operational* path if a fragment
  assumption is ever granted, not evidence about construction.

## Standing contradictions still favour N

The unresolved face-value contradictions — `9vw04` "appears as is in
the WIF" vs Base58 excluding `0`; 36-char mask vs 51/52-char WIF;
"no software, just your Brian" vs BSGS/rainbow/"Grind"; grid without
lowercase vs lowercase token — are exactly what N predicts (flawed
or not-at-face-value first puzzle) and what clean K or P designs
must explain away one by one. Batches 21–29 explained away none of
them; batch 25 showed the mask is schematic (242) and batch 29
showed the BSGS hint has no interval to bite on (283–285).

## Reopen / stop rules

Reopen the generator lane only on:

- the author's breakdown (or any new author post) naming a tool,
  seed, generation order, or format; or
- a candidate mechanism that *predicts* an observable not used to
  fit it (e.g. the two-block letter decomposition 239 or the
  pair-unit layout 235) before checking it against the grid.

Reopen K or P only on:

- a derived interval (would revive 285/289 and give BSGS/rainbow a
  target), or
- a fragment extraction that survives matched controls (batch 22
  controls beat the real extract; batch 23 residual is null), or
- author material that fixes construction order (key-first vs
  puzzle-first) directly.

Until then: no further generator-variant sweeps, no further K/P
simulation rounds without a new observable to predict, and no weight
updates from null results in lanes that were never K/P evidence.
Effort belongs to (a) waiting on / reading the author's breakdown,
(b) the gated fragment-MITM decision from batches 21–22, and
(c) lanes that can produce an interval or a controlled fragment —
the only findings that would move K/P/N materially.

## Bottom line

Generator CLOSED (provenance-only). Construction D-BOTH-STRAINED,
null leads at roughly K ≈ 6 / P ≈ 5–6 / N ≈ 88–89 (judgement,
unchanged in substance from batch 26). Batches 27–29 closed escape
routes; they did not open a construction. NOT SOLVED, hits 0
throughout batches 21–29.
