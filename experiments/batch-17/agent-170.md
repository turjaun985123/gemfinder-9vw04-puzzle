# Agent 170 — Rainbow synthesis: metaphor vs mechanism verdict v2

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
Synthesis only: no script, no candidate constructed or printed, no
local run, no grind. Sources: `README.md`, `PUZZLE.md`, `HINTS.md`
(rainbow records), `agents/ROSTER2.md` (batch 17 = seats 161–170),
agents 091/098/099/100, and the batch-14/15/16 syntheses
(agents 140/150/160 + batch READMEs).

**Batch-17 status at write time, stated plainly:** seats 161–169 run
in parallel with this seat. Checked before finalizing (twice, no
waiting): the directory was first empty; by the second check seats
161–165, 168, 169 had landed (166/167 not yet; a
`check_167_rainbow.py` script was present without its seat file).
All seven landed seats are checked 0 / hits 0, CI pending, and agree
with the verdict below — 161: literal table mechanism-dead, only a
constructive H→R walk is testable; 162: for a single target a table
is always worse than enumerating the space directly, planted-chain
generation not killed but empty; 163: colour-order readable by
hits only; 165: iterated hashing prior weak, no reduction step;
164: grey-only reading weak as stated, lanes exhaustive under cap;
168: corpora coverage argument strengthened, brainwallet-as-lookup
dead; 169: `#` plate re-analysis finds exactly one `#`, no numbers,
no parameters. No batch-17 CI result is claimed here; §5
pre-registers how it must be read, fixed before any of it exists.
Programme state per coordinator context: 160/200 seats, hits 0;
grey-map extraction function still unknown and never control-beating
(agent-099); mask-middle demoted to weak (agent-140, batch-14 CI
real 9,304 / controls 36,848, hits 0); digit generator unidentified
and provenance-only (agent-150); mirror demoted to imagery-only
(agent-160 reading).

**Headline verdict v2: metaphor, not mechanism — with one live
residue.** "Rainbow" is the author's most-repeated hint theme and
his least-specified: eight records over two years name it, confirm
it, picture it, and finally say it outright, without ever supplying
a single parameter a rainbow table needs (hash, candidate space,
reduction functions, chain/table size, or a target hash to look up).
A literal table is not merely infeasible, it cannot start: there is
no published hash value to reduce. What survives is rainbow as
*vocabulary* — for a hashed-preimage completion step and/or, via the
early negation, for "ignore the colours, use the grey" — and both of
those are already ingredients of the grey-map hypothesis, not a
separate mechanism. Batch 17 is therefore a closure batch for
rainbow-as-mechanism, and §5 fixes in advance what would have to
happen for it to be anything else. The demotion target differs from
mirror's: not imagery-only, but **vocabulary-only** (§5.4), because
the late records ("main thing", "Rainbow table my friend", chain
diagram) assert a hash/search step more directly than the mirror
image ever asserted an operation.

## 1. Chronology and weight of the rainbow records

| Date | Record | Form | Parameters supplied |
|---|---|---|---|
| 2024-12-22 | "I don't really like rainbows." | negation, day after post | none |
| 2025-01-04 | "I don't like rainbows. Everything else is in the post" | negation + containment | none |
| 2025-01-13 | "I don't like rainbows is a hit" [hint]; Shanks/BSGS "very important" | author confirms it *is* a hint | none |
| 2026-11-16 | Rainbow-over-clouds GIF; confirmed "Yes" it is a hint | affirmation by image | none |
| 2026-11-24 | Rainbow gradient table + plate marked `#` (`assets/table.jpg`) | visual pun | `#` unexplained |
| 2026-11-24 | "a little bit of understanding with math would be helpful (ai can do it…) but the main thing is utility of the repeated hints '🌈'" | ranking: rainbow first | none |
| 2026-12-08 | "Rainbow table my friend 😊" | direct naming | none |
| 2026-12-08 | Textbook chain diagram H, R1–R3 (`assets/chains.jpg`), no text | stock mechanism picture | generic H/R only |
| 2026-12-11 | Grey numbers are a map, not shifts (mirror image) | *not rainbow* — the specificity benchmark | pool still open, but operation named |

Weight, stated as counts not vibes:

- **Repetition is real.** Rainbow occupies 8 of the 28 `HINTS.md`
  rows agent-098 scored — more than mirror (2), skip cipher (1), or
  any other single theme — spanning 2024-12-22 to 2026-12-08, in
  both hint bursts. Agent-098 scored the rainbow rows only
  Partial (+0.5 each) against the grey-map hypothesis, precisely
  because each needed the dual-meaning reading below; the one
  ranking statement (2026-11-24, "the main thing is … 🌈") scored
  Neutral because it demotes the grey map. Repetition establishes
  *salience in the author's mind*. It does not establish a mechanism.
- **Specificity is zero, and the contrast is the evidence.** The
  grey-map hint needed one sentence to name an operation (selection
  + order) and kill a rival (shifts). Eight rainbow records name no
  object, no hash, no space, no stage. The escalation is in
  *explicitness of naming* (negation → confirmation → GIF → pun →
  "main thing" → "rainbow table" → textbook diagram), never in
  *operational content*. That pattern fits an author who believes
  naming the concept is the hint — i.e. the concept is a pointer to
  a kind of step (hash/preimage/search), not a buildable artefact —
  or an author whose mechanism is the wordplay itself. It does not
  fit a literal table the solver is expected to construct, because
  every construction parameter is missing and the author, who
  corrected shift→map when solvers erred, has never corrected any
  rainbow parameter.
- **The negation-to-affirmation arc needs one reading, not two.**
  "I don't like rainbows" (×3, 2024–25) vs "the main thing is 🌈"
  and "Rainbow table my friend" (2026). Three resolutions:
  (a) *Dual meaning* (agent-098): colours disliked, table used.
  Coherent, but the colour half then does no work — colour is a
  pure function of letter (525/525, zero extra bits, agent-091
  row 18), so "disliking" it selects nothing.
  (b) *Negation as selection*: "don't like rainbows" = ignore the
  coloured pairs, use the grey (achromatic) ones. This is the only
  reading where the early wording does mechanical work, and it
  converges exactly with the 2026-12-11 grey-map sentence — grey
  `O` pairs are the non-rainbow cells. Under (b) the late
  affirmations are the same hint restated positively: the grey
  extraction feeds a hash/search completion ("rainbow table").
  (c) *Reactive drift*: hints react to solver theories
  (agents 085/089 via 100) and emphasis shifted over two years.
  Possible, unfalsifiable, and if true the early records carry no
  mechanism weight at all.
  Reading (b) is adopted as the live residue; (a) is retained only
  as the vocabulary reading; (c) is why repetition alone cannot
  promote any rainbow lane above its controls.
- **Stock imagery carries no parameters.** `chains.jpg` is an
  unmodified textbook diagram (agent-091 row 24); H/R1–R3 in it are
  the generic labels every such diagram carries, not author-chosen
  values. `table.jpg` is a purpose-made pun (hash-on-rainbow-table,
  `#` plate) — the `#` is the one unexplained specific in the whole
  theme, which is why seat 169 exists; until it yields a parameter,
  it is evidence of wordplay, not of a table.

## 2. Why a literal rainbow table cannot start (not just "too big")

A rainbow table inverts a hash: chains alternate H (hash) and R_i
(reduction back into candidate space); lookup starts from a *target
hash value*, reduces it, and walks to a chain endpoint. The puzzle
publishes no target hash. What is published is an EC public key and
its HASH160-based address; under the brainwallet shape the scalar
would be sha256(passphrase), but that hash value is exactly what we
do not have — we have its image under scalar multiplication, which
no reduction function consumes. So there is nothing to reduce, no
endpoint to match, and no lookup to perform, at any table size.
Agent-091 row 24 / agent-099 already record literal lookup as dead;
v2 adds the reason it cannot be revived by scale arguments
(seats 162/167): feasibility recounts over passphrase or mask space
answer "could a table cover this space?" when the blocking question
is "what hash value would we look up?" — and the answer is none.
A table over scalar→pubkey/address space instead needs ~2^256
coverage (agent-091: WIF-space table ~2^197), against the
programme's standing scale rule (run ≤2^90, refuse >2^110,
agents 091/099). Either way: dead by construction, not by
enumeration. Revival requires publication of a target hash value —
an author act, not a solver search.

The same starvation applies to rainbow as generic TMTO/search
completion of a fragment: search needs a bounded space, and the
only bounded spaces on offer are mask-middle (weak, agent-140;
unconstrained middle 2^94–2^119 by alphabet) and token constraints
(48.7 bits against a ≥176-bit requirement, agent-099). "Grind"
(2026-02-13) names effort, not a space.

## 3. Readings ranked: dead, weak, live

"Dead as enumerated" means the stated enumeration, not the idea in
all forms (agent-091's rule). Batch-17 seat numbers in brackets.

**Dead — do not re-run in new clothing:**

1. **Literal rainbow-table lookup / author-built table.** §2.
   No target hash; author named no H/charset/length (091/099).
2. **Published brainwallet / rainbow corpora contain the key**
   [168]. Un-swept since 2021 argues against published weak sets;
   852 listed passphrases + 232 hash constructions CI-exhausted,
   hits 0 (091 rows 25/30). Seat 168 is a coverage-argument update,
   valuable as a kill, not a lead.
3. **Colour as channel: spectrum order, colour→case, colour
   sequencing** [163, in its colour-information form]. Colour =
   function of letter, zero extra bits; pink is non-spectral,
   white/grey achromatic; 5,320 colour-map candidates + equal
   shuffled control, hits 0 (091 row 18). Colour-order as R1–R3
   inherits this: the order is a permutation of a zero-bit
   attribute, so it can only be tested as an ordering convention
   against shuffled orders (§5.2(g)), never as information.
4. **H/R1–R3 chain parameters read off the stock diagram** [161,
   in its literal form]. Generic labels, no values (§1).
5. **Rainbow/BSGS/TMTO completion without a derived bounded
   space** [162/167, as execution]. Paper cost models only;
   §2 and the ≤2^90 / >2^110 rule bind their conclusions.
6. **Wordlist brainwallet as the rainbow mechanism.** Enumerated
   lists closed (091 row 4/30); survives only extraction-defined,
   i.e. as grey-map output hashed — which is the grey hypothesis,
   not a rainbow one.

**Weak — coherent, post hoc, or a relabelling; batch 17 may close
them, nothing short of §5.1/§5.2 may promote them:**

7. **Iterated hashing of extracts** [165]: sha256 iterated
   2..1000 on best extracts. Hash avalanche means there is no
   graded metric — every iteration count is one more enumerated
   point, exactly as mirror permutation was (agent-160 §2).
   The count axis is invented apparatus: no record suggests any
   count, and "chains" in a stock diagram do not specify one.
   A hit would be decisive; a null kills the enumerated counts;
   no near-signal is possible in principle.
8. **Reduction function = grey map** [161, formalisation form]:
   R maps a hash/output back to a candidate; grey digits
   selecting/ordering characters is reduction-*shaped*. True and
   empty unless it yields a lane distinct from batches 11–14:
   relabelling the grey map "R" adds zero bits and its nulls are
   already recorded (~16k real vs ~63k control checks, hits 0/0,
   via agent-160). Live only if the formalisation *predicts* a
   specific iteration (extract → hash → grey-reduce → re-extract)
   declared before CI — and then it is that lane, not the
   formalisation, that is tested.
9. **Rainbow table as index/lookup table for grey digits in the
   grid** [166]: "table" = the grid as a lookup structure, grey
   digits as indices. This is the grey map restated in table
   vocabulary; distinct only where its lookup semantics differ
   from cursor-advance (batches 11–12), scan semantics (batch 13),
   and match-count (batch 16 seat 157). Overlap must be declared,
   not double-counted as new coverage.
10. **TMTO with distinguished points over mask-frame space**
    [167] and **chain feasibility over passphrase space** [162]:
    paper seats. Their conclusions are bounded by §2 (no target
    hash) and by mask-middle's weakness (agent-140): a cost model
    for searching a weak shape is not evidence for the shape.
11. **Plate `#` as hidden parameter** [169]: lowest prior,
    highest specificity — and already closed at analysis level:
    seat 169 (landed before finalizing) confirms exactly one `#`,
    one plate, no numbers, no parameters; a directional pun, not a
    data container. `#` reads as "hash" the symbol — generic
    vocabulary again. Only a glyph-level, enumerated finding
    against that reading (§5.3) could reopen it.

**Live residue — the only rainbow content that survives v2:**

12. **Negation-as-selection + hash completion vocabulary**
    [164, and the framing of 161/165/166]: "I don't like
    rainbows" selects the grey, non-rainbow cells; "rainbow
    table" / "main thing 🌈" asserts the extracted material is
    completed by hashing/search rather than being the WIF
    directly. This is live *as part of the grey-map hypothesis*
    (agent-098 rows 2/6/11/16/20/24/25, all Partial for exactly
    this reason; agent-099 hypothesis 1) — it is not an
    independent mechanism and it inherits grey's standing:
    author-asserted, mechanism unknown, never control-beating.
    Seat 164's non-rainbow extraction lanes are therefore grey
    lanes and must be read against M/G/N/shuffled controls like
    every grey lane before them. If they separate, the credit
    belongs to grey extraction; rainbow contributed the pointer.
    Seat 164 itself rates the literal grey-only reading weakest of
    the rainbow readings (no grey mention until 2026-12-11; later
    endorsements cut against avoidance) — accepted: rank 12 claims
    only that negation+affirmation together point at grey-then-hash,
    not that the 2024 phrase alone instructed grey extraction, and
    164's exhaustive lanes close the literal form either way.

No reading above rank 12 has both a hint hook and an untested cell
that is not a relabelling. Ranks 7–11 are closure work — legitimate,
provided closure is recorded as closure (§5.4).

## 4. The exact remaining rainbow gap

Parallel to agent-099's grey-map gap, agent-150's fingerprint gap,
and agent-160's mirror gap:

> **Rainbow gap:** the author has invoked rainbows eight times and
> never specified (a) the object — colours to avoid, a table to
> build/use, a hash step, or search in general; (b) any parameter —
> hash function, candidate/passphrase space, reduction rule, chain
> or table size; (c) the target — no hash value is published for a
> lookup to start from; or (d) the stage — before selection
> (grey-only), after extraction (hash the extract), or instead of
> extraction (search a space). The early records negate what the
> late records call "the main thing", and the one concrete
> depiction with parameters (H, R1–R3) is stock. Meanwhile the
> substrate rainbow would complete — grey-map extraction — is
> itself unspecified and has never beaten controls, so rainbow
> variants multiply an unidentified function by a hash or a search
> space and inherit its null.

Concretely, the gap is not "we haven't tried the right table
variant" — lookup is impossible without a target hash (§2), corpora
and colour channels are enumerated dead, and hash-iteration counts
are unbounded invention. The gap is that **no evidence distinguishes
vocabulary (rank 12) from mechanism (ranks 7–11)**, and the only
observations that could — a hit, §5.2-grade separation, a
parameter-bearing finding in the `#` plate, or an author statement
naming object+parameter — have not occurred. Batch 17 can shrink
the enumerated space; it cannot manufacture the distinguishing
observation. If it closes all-zero, the gap resolves by demotion
(§5.4), not by another variant sweep.

## 5. Pre-registered reading rules for batch-17 CI

Fixed now, before batch-17 CI exists. Controls = the four standard
ones through the identical pipeline: **M, G, N digit sequences and
fixed-seed shuffled grey (seed 20261211)**, counts reported
separately, never merged into real totals (ROSTER2 law). Per-seat
caps as rostered (≤20,000 where stated); exceeding a cap = stop and
report, not silently raise it.

1. **Hit is the only decisive outcome.** A real-lane candidate
   whose compressed pubkey and P2WPKH address match the target,
   oracle-verified in CI, solves the puzzle by that seat's exact
   construction — reading, semantics, and encoding together.
   Report counts only, never the candidate/key. A hit in a
   *control* lane is a pipeline bug; stop and report. No gate
   pass, filter pass, census pattern, feasibility recount, or
   readable extract is a solve or "close".
2. **Near-signal (separation) threshold.** Hash-output lanes
   (165, and any lane whose only metric is hit/no-hit) **cannot**
   produce near-signal: 0 vs 0 separates nothing, and avalanche
   output has no graded score. Separation is available only to
   pre-declared graded metrics on *pre-hash* material (gate/filter
   pass, token fragment, readability, colour-order score), and
   counts as signal worth exactly one pre-registered follow-up
   seat — not a revival, not a grind — only if **all** hold:
   (a) metric and lane declared in the seat file before CI;
   (b) real rate exceeds **each** of the four controls
   individually, not just their pool;
   (c) exact one-sided binomial/Poisson tail against the pooled
   control rate (or the seat's stated type-constrained chance
   model, per agent-140's seat-133 rule) gives p < 0.001 after
   Bonferroni correction over **all** declared metric×lane cells
   in the batch — iteration counts (165), colour permutations
   (163), chain parameters (161/162), and lookup variants (166)
   are cells in that denominator, so the best-looking count/order
   after the fact is multiplicity, not signal;
   (d) absolute excess ≥ 5 events and rate ratio ≥ 3× pooled
   control (if pooled control is 0: real ≥ 10 events with
   expected < 1 under the chance model);
   (e) excess survives dedupe to unique extracts, and lanes that
   overlap batches 11–14/16 enumerations (161/164/166 relabels,
   §3 ranks 8/9/12) count only their *new* cells;
   (f) for a *rainbow-specific* claim, the interaction contrast
   is positive: the rainbow lane separates from its controls by
   more than the same extract in the plain lane (single hash,
   shuffled colour order, un-iterated reduction) separates from
   its controls, in the same pipeline. "Grey beats controls in a
   rainbow-labelled lane" without (f) is grey signal, credited
   to rank 12, not rainbow mechanism.
   Anything failing any clause is chance: recorded as null, no
   follow-up, no threshold renegotiation after seeing counts.
3. **Paper/analysis-seat readings.** Seats 162/167 (feasibility,
   TMTO cost) and 168 (corpora coverage): a mechanism is
   *feasible-in-principle* only if it names space, hash, and
   reduction/lookup target and lands at ≤2^90 work/storage with
   stated success probability; >2^110 is dead; between is
   undecided and stops for an owner ruling (agents 091/099 rule).
   A recount that omits the target-hash problem (§2) must be read
   as answering the coverage question only, however favourable
   its numbers. Seat 169: a hidden parameter counts only if
   glyph-level, enumerated cell by cell, and shown absent from
   the stock/pun source; `#` alone, JPEG artefacts, and
   composition choices do not count. Seat 163 census patterns
   count only against a stated shuffled-order null, corrected
   for patterns examined.
4. **All-zero outcome → demotion to vocabulary-only.** If
   batch-17 CI closes with hits 0 in every real and control lane
   and no metric clears rule 2, then **rainbow demotes from
   mechanism to vocabulary**: it records that the author points
   at grey (non-rainbow) selection and at a hash/search
   completion step, and nothing more specific. Consequences,
   binding on batches 18–20 unless rule 5 fires: no further
   rainbow-variant seats (no new iteration counts, colour orders,
   chain formalisations, or table readings); agent-091 row 24
   (literal lookup, dead) and row 4 (brainwallet,
   extraction-defined only) stand unchanged; synthesis seats
   191/196 record rainbow as closed by impossibility (§2) +
   enumeration + parameter-free repetition, with the §4 gap
   stated as resolved-by-demotion; the rank-12 residue remains
   available as *framing* inside grey-map seats (hash encoding
   E1/E3, grey-only selection), because there it is part of that
   hypothesis's spec, not a rainbow claim. Note the asymmetry
   with mirror: mirror demoted to imagery-only because its
   depiction showed identity; rainbow demotes only to
   vocabulary-only because its late records assert a completion
   step — but vocabulary is not a mechanism and earns no seats.
5. **Revival conditions (exhaustive).** Rainbow-as-mechanism
   revives only on: a rule-1 hit in any later pre-registered lane
   that includes a rainbow step; a rule-2 separation in a lane
   declared before its CI; publication by the author of a target
   hash value or any table parameter (hash, space, reduction,
   chain size); a rule-3 parameter finding in the `#` plate that
   yields a specifiable lane; or a new author statement naming
   object+stage (§4(a)/(d)). "We haven't tried variant X"
   (another count, order, or formalisation) is explicitly not a
   revival condition.
6. **What remains if all-zero.** Demoting rainbow changes nothing
   else's standing. The programme's open items are exactly:
   (i) the grey-map extraction function (agent-099) — still the
   single blocking unknown, still never control-beating, now
   carrying the rank-12 residue as its only rainbow inheritance;
   (ii) mask-middle in weak form (agent-140): revival only via a
   match-count-supplied middle framed once, or a sourced head-6;
   (iii) generator identity as provenance only (agent-150);
   (iv) mirror as imagery-only (agent-160);
   (v) Shanks/BSGS reinterpretations (batch 18), which inherit
   the same burden — a derived bounded space or demotion — and
   must not borrow rainbow's "search" vocabulary as if it were
   an interval; (vi) the author-question pack (agent-100), now
   including the rainbow question in §6. Absent (vi) or a hit,
   the honest end-state is agent-100's: ask, park, grind only
   after narrowing.

## 6. Exact author question (rainbow)

Extends agent-100's pack (its Q5/Q10 touched rainbow only in
passing). One primary question, multiple-choice so a one-letter
answer is usable; do not ask for the key, any part of it, or a
worked example with real characters. Copy-paste ready:

> One question about the rainbow hints, so I stop guessing what
> they point at. When you say "rainbow table" / 🌈 is the main
> thing, which of these do you mean? (A) A real rainbow table I
> should build or use — if so, what hash is it for, and what kind
> of thing (and how long) is being looked up? (B) The characters
> from the grey map still have to be hashed to reach the WIF —
> "rainbow table" is pointing at that hashing step. (C) "I don't
> like rainbows" means ignore the coloured pairs and only use the
> grey ones. (D) It just means searching/grinding in general.
> More than one letter is fine.

Reserve follow-ups, only if he engages, one per reply:

> If (A): is there a hash value published somewhere that I should
> be looking up, or do I get it from the post/grid? And does the
> `#` on the plate in your rainbow-table picture mean something
> specific, or is it just the hash symbol?

> If (B): is it hashed once, or repeatedly (like a chain)? If
> repeatedly, roughly how many times — or is the number itself
> in the puzzle?

> Where does the rainbow step sit: before the grey map, after it,
> or is it describing the grey map itself?

Reading of answers, pre-committed: (A) with a hash/space/target
revives mechanism under §5.5 and converts batch 18+ into one
bounded, pre-registered enumeration; (B) confirms vocabulary-only
and pins the encoding axis of agent-099's gap; (C) confirms the
rank-12 residue and closes the negation question; (D), a riddle,
or no reply leaves §5.4 demotion standing and reprices any further
rainbow seat to zero. Any answer is information; none requires
him to reveal key material.

## Candidates checked

0. No candidate was constructed, checked, or printed in this seat.

## Hits

0. Puzzle remains NOT SOLVED; seats 161–165/168/169 had landed
(checked 0, hits 0, CI pending) and 166/167 had not when
`experiments/batch-17/` was last checked before finalizing;
batch-17 CI not yet in existence.

## Verdict

Rainbow is the author's loudest hint and his emptiest mechanism.
Eight records over two years escalate from "I don't like rainbows"
to "Rainbow table my friend" plus a textbook chain diagram, without
supplying one parameter — and a literal table cannot even start,
because no target hash is published to look up (§2). Literal
lookup, published corpora, and colour channels are dead; iterated
hashing, reduction formalisations, index-table readings, TMTO cost
models, and the `#` plate are weak closure work whose nulls are
mostly already recorded under grey-map labels. The sole live
residue is vocabulary: negation selecting the grey cells, "rainbow
table" asserting a hash/search completion — already part of the
grey-map hypothesis and inheriting its never-control-beating
standing. The exact gap is unspecified object/parameter/target/
stage against parameter-free repetition (§4). Batch-17 CI is to be
read only through §5: hit decisive; separation only at the stated
four-control, Bonferroni-corrected, interaction-contrast threshold
(hash lanes can produce none); all-zero demotes rainbow to
vocabulary-only and leaves grey-map extraction, weak mask-middle,
provenance-only generator, imagery-only mirror, batch-18 Shanks,
and the author questions as the whole remaining programme.

## Next

1. Coordinator: integrate seats 161–169 when they land, run
   batch-17 CI once, and publish per-seat real/control counts,
   hits, declared metric×lane cell counts (the §5.2(c) denominator),
   and the §5 outcome (hit / rule-2 separation / all-zero
   demotion) in the batch-17 README — applying §5 verbatim, not
   renegotiated. Declare overlaps with batches 11–14/16 lanes so
   relabelled cells are not double-counted as new coverage.
2. If all-zero: carry rainbow = vocabulary-only into batches
   18–20 and synthesis seats 191/196; spend no further seat on
   rainbow variants absent a §5.5 revival condition; batch 18
   must derive its own bounded space and may not cite rainbow
   "search" as one.
3. Add the §6 question to the author pack (agent-100) as the
   rainbow item; it is the cheapest observation that can
   distinguish vocabulary from mechanism, and the only one that
   can supply the target hash §2 shows is missing.
