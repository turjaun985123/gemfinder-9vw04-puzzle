# Agent 043 — Shanks as square-root / factorisation clue instead of BSGS?

**Candidates checked: 0. Hits: 0. NOT SOLVED.**

## Hypothesis

The Daniel Shanks meme (`assets/shanks.jpg`, 2025-01-06, "THE FACE YOU
MAKE WHEN PPL OVERLOOK THE OBVIOUS") might point not at baby-step
giant-step (BSGS) but at another Shanks result:

1. **Tonelli–Shanks** — modular square roots mod a prime.
2. **Shanks' square forms factorisation (SQUFOF)** — factoring an
   integer via binary quadratic forms.
3. **Infrastructure** — Shanks' infrastructure of a real quadratic
   field / class group (reduced forms, distances, giant steps along
   the principal cycle), also used for class-number and
   discrete-log-type problems there.
4. **Literal square root** — some number in the post is a perfect
   square and its root is (or yields) the key; or the generic
   square-root time/memory tradeoff that BSGS and rainbow tables
   share.

For any of these to be the intended reading, it must attach to a
concrete object in the puzzle — the 21x50 grid, the token `9vw04`, or
the exposed compressed pubkey
`039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b`
— and produce a route to the private key that BSGS does not.

## Method

Desk analysis only, per seat scope: `PUZZLE.md`, `HINTS.md`, the
`assets/shanks.jpg` image itself, and the batch-01 to batch-04 README
syntheses. For each candidate Shanks result I asked: (a) what input
object does the algorithm need, (b) does the post supply one
canonically, (c) would running it move toward the private key at all,
and (d) does it fit the surrounding hints (mirror, rainbow table,
"just your Brian", "overlook the obvious") better than BSGS does?
No candidates were generated or checked; no builds or tests run.

## Evidence

### Against every alternative: the author already named BSGS

- 2025-01-13, one week after the meme: "another hit was a imagine of
  Daniel shanks the creator of 'baby step giant step' and trust me
  that's very important here" (`HINTS.md`). This is an explicit,
  author-supplied disambiguation of exactly the image in question.
  Any alternative reading must explain why the author would name BSGS
  if he meant Tonelli–Shanks or SQUFOF. Deliberate misspelling is
  documented ("the spelling is incorrect on purpose", 2025-01-13;
  batch-02: the misspellings are one-edit puns flagging the hints),
  but nothing suggests the *named algorithm* is the misdirection.
- The meme caption fits the neighbouring hints without extra
  machinery: "the small thing everybody has overlooked so far"
  (2025-01-05, the day before the meme) and "you just aren't looking
  hard enough" (2025-01-01). "OVERLOOK THE OBVIOUS" most plainly
  repeats that theme; the chalkboard fragments behind Shanks in the
  stock photo carry no readable puzzle parameters.
- Batch-04 concluded the rainbow-table hint is formally dead as a
  literal lookup and survives as a time–memory tradeoff gesture "with
  BSGS as operative half". BSGS + rainbow table are both
  square-root-class TMTO methods, so the two repeated hints already
  unify under "square root" without importing a second Shanks
  theorem.

### Tonelli–Shanks: no residue to root, and the one natural root is trivial

- The only modular square root canonically present is recovering the
  pubkey's y-coordinate from its x-coordinate on secp256k1. That
  gives the full public point, not the private key, and the `03`
  prefix already fixes the sign of y. Worse for the hypothesis,
  secp256k1's field prime satisfies p ≡ 3 (mod 4), the degenerate
  case where the root is a single exponentiation
  (a^((p+1)/4)) and Tonelli–Shanks proper is unnecessary. A puzzle
  hinting at Tonelli–Shanks would not choose a curve where the
  algorithm collapses.
- A Tonelli–Shanks route to the key would need a published residue R
  with k² ≡ R (mod n) for the private scalar k, so that the two
  roots ±k could be oracle-checked against the pubkey. No such R is
  identified in the post: batch-01 found the letter layer is a fixed
  26-cycle with no per-position information and colour is a pure
  function of letter, leaving only the structured digit stream, with
  no agreed encoding of it as a residue mod n. The mirror hint
  (2025-01-04) superficially matches the ± root pair, but it predates
  the meme and attaches to "every word", not to a residue.
- The token's framing digits are squares (`9` = 3², `04` = 2², and
  `0` is a square too). This is post hoc pattern-matching of exactly
  the kind batch-02 rejected for token-as-number readings (base36
  value dead, no clean relations); it supplies no residue and no
  modulus.

### SQUFOF: no factorable target whose factors would help

- SQUFOF needs a composite integer N whose factors are wanted. The
  puzzle's canonical integers fail on both counts. The secp256k1
  field prime p and group order n are prime — nothing to factor, and
  factoring is not the ECDLP anyway. Factoring the pubkey
  x-coordinate or the address integer, even if feasible, yields
  factors with no known relation to the private scalar.
- The grid digit stream is 525 digits (batch-01: 525 pairs, digit
  layer is the payload candidate). Read as one integer it is far
  beyond SQUFOF's practical reach (a method for tens of digits), and
  there is no canonical reading — row-major vs column-major, with or
  without letters — nor any stated factor-to-key mapping. The token
  as a number is small enough to factor by trial division, making
  SQUFOF pointless there, and batch-02 already closed token-as-number.
- "No software needed, just your Brian and everything in the post"
  (2025-01-09) contradicts large-scale SQUFOF at least as hard as it
  contradicts BSGS, so SQUFOF resolves none of the standing
  contradictions in `PUZZLE.md`. Batch-04's note that the
  author-endorsed privatekeys.pw page is explicitly *not* a range
  likewise gives factorisation no interval or target to work on.

### Infrastructure / class group: no discriminant, no forms

- Infrastructure methods need a discriminant D (equivalently, binary
  quadratic forms (a, b, c) with b² − 4ac = D) and a class-group or
  regulator problem. Nothing in the post supplies D or form triples:
  grid cells are letter–digit pairs on a fixed letter cycle
  (batch-01), the token is five characters, and the pubkey is a curve
  point, not a form. The digit stream's structure (no equal digits at
  lags 1–3, steps dominated by ±3/±4) resembles a generated
  low-discrepancy sequence, not a walk through reduced forms, and no
  seat has produced a discriminant candidate. The mirror hint could
  pun on inverse forms (a, −b, c), but with no forms present this is
  wordplay without an object.
- Shanks' other named results fare no better: the Shanks
  transformation accelerates convergent sequences, and the puzzle
  publishes no series or limit; his class-number / BSGS work in
  quadratic fields again needs a discriminant the post never gives.

### The one surviving sliver: literal small square root

The only alternative reading that fits "just your Brian" and
"overlook the obvious" is a *small* exact square sitting in plain
sight whose root is key material — recognisable by eye, no software.
But no seat has identified such a number: the grid is 21x50 = 1050
cells / 525 pairs (neither square), the mask example is 36 chars
(= 6², but batch-02 showed the mask is illustrative, not coordinates,
and 36 ≠ 51/52-char WIF), and batch-02/03 closed the token-number
and post-number channels. This remains an unfalsified pun, not a
lead with an object attached.

## Verdict

**Dead as the intended reading.** The author explicitly named
baby-step giant-step for this image (2025-01-13), and each rival
Shanks result lacks its required input in the puzzle: Tonelli–Shanks
has no residue (and degenerates on secp256k1, where the only natural
root recovers y, not the key), SQUFOF has no composite target whose
factors would yield the scalar, and infrastructure has no
discriminant or forms. "Square root" survives only as the generic
TMTO flavour BSGS and rainbow tables already share, plus an
objectless small-square pun. The Shanks hint should keep being read
as BSGS, with its real open problem unchanged: batch-02/04's finding
that BSGS needs an interval or structure the post has not yet been
shown to supply.

## Next

- Do not open a Tonelli–Shanks, SQUFOF, or infrastructure workstream
  on current evidence. Reopen only on a concrete trigger from another
  seat: (a) a pre-registered residue R with an independent reason to
  believe k² ≡ R (mod n) — then oracle-check both roots ±k in CI;
  (b) a canonical composite of at most ~80 digits with a stated
  factor-to-key mapping — SQUFOF is still the wrong tool unless
  factors themselves are the payload; (c) a discriminant/form
  encoding derived from the grid by a stated rule.
- If the coordinator wants the small-square pun closed rather than
  carried, pre-register a short fixed list of canonical numbers from
  the post (grid dimensions, mask length, token readings not already
  closed by batch-02) and test exact-square / root-as-candidate in a
  CI seat — no open-ended encoding search, which would only
  manufacture post hoc hits.
- Otherwise, spend Shanks-related effort on the BSGS interval
  problem: what structure in the grid digit stream (batch-01) could
  bound or offset the scalar so that a square-root search is the
  "obvious" finishing step the meme and the 2025-01-13 post claim.

**Candidates checked: 0. Hits: 0.**
