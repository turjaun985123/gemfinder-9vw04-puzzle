# Agent 180 — Shanks synthesis: GO/NO-GO checklist v2, exact missing bits

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
Synthesis only: no script, no candidate constructed or printed, no
local run, no grind. Sources: `HINTS.md`, `PUZZLE.md`,
`agents/ROSTER2.md` (batch 18 = seats 171–180), agents 091/098/099/100,
and the batch-14/16/17 syntheses (agents 140/160/170).

**Batch-18 status at write time, stated plainly:** seats 171–179 run
in parallel with this seat. Checked before finalizing (once, no
waiting): `experiments/batch-18/` was empty — no seat file had
landed. Nothing below reports or assumes any seat 171–179 result;
§5 pre-registers how batch-18 CI must be read, fixed before any of
it exists. Programme state per coordinator context: 170/200 seats,
hits 0; grey-map extraction function still unknown and never
control-beating (agent-099); mask-middle demoted to weak (agent-140,
batch-14 CI real 9,304 / controls 36,848, hits 0); mirror demoted to
imagery-only (agent-160 reading); rainbow demoted to
vocabulary-only on all-zero (agent-170 reading; batch-17 CI pending
at its README).

**Headline verdict v2: NO-GO, and the shortfall is exact.** Shanks /
baby-step giant-step is the only hint theme where the author named a
specific algorithm and called it "very important" — and it is the
theme with the largest quantified gap between what the algorithm
needs and what the puzzle has supplied. BSGS/kangaroo need a bounded
set known to contain the scalar, of width at most 2^90 to run at all
under the programme rule (agents 091/099). The best constraint anyone
has derived from the published material — token appearing twice —
is worth 48.7 bits against a ≥176-bit requirement for a comfortable
kangaroo run: **short by ~127 bits** (agent-091). No interval has
been published or derived, the pubkey is a generic full-order point
with no subgroup shortcut (agents 088 via 091/099/100), and every
route that would make BSGS do real work (a known WIF fragment,
agent-099 hypothesis 2) depends on the same unspecified grey-map
extraction that has never beaten controls. Until §3's checklist is
satisfied in full, Shanks is not a step a solver can take; it is a
name for a step whose input does not exist yet. Batch 18 is
therefore a closure/audit batch for Shanks-as-mechanism, and §5
fixes in advance what would have to happen for it to be anything
else. The demotion target on all-zero (§5.4) is **pointer-only**:
"overlook the obvious" plus a conditional finisher that earns no
seats until an interval is derived — parallel to mirror's
imagery-only (agent-160) and rainbow's vocabulary-only (agent-170),
but distinct from both, because BSGS, unlike a rainbow table here,
is a mathematically valid finisher the moment its one missing input
appears.

## 1. Chronology and weight of the Shanks records

Every record in `HINTS.md` that names Shanks or BSGS, plus the
adjacent records that bear on its reading:

| Date | Record | Form | Parameters supplied |
|---|---|---|---|
| 2025-01-05 | "find the small thing everybody has overlooked so far" | overlooked-obvious theme, day before the meme | none |
| 2025-01-06 | Daniel Shanks meme: "THE FACE YOU MAKE WHEN PPL OVERLOOK THE OBVIOUS" (`assets/shanks.jpg`) | image meme; the caption is about overlooking, not about the algorithm | none — no interval, bounds, fragment, or subgroup |
| 2025-01-09 | "Nope just your Brian and everything in the post" (no software needed) | direct tension: BSGS is software | none |
| 2025-01-13 | "…another hit was a imagine of Daniel shanks the creator of 'baby step giant step' and trust me that's very important here" | author disambiguates Shanks = BSGS and ranks it "very important" | algorithm named; still no interval, width, fragment length/placement, or endpoint |
| 2026-02-13 | "The Bitcoin is still there. All the clues are too. Grind" | generic search vocabulary | no space named |
| 2026-11-24 | "a little bit of understanding with math would be helpful (ai can do it if you couldn't) but the main thing is utility of the repeated hints '🌈'" | math endorsed, but explicitly ranked *below* rainbow | none |
| 2026-12-11 | Grey numbers are a map, not shifts (mirror image) | *not Shanks* — the specificity benchmark | pool still open, but operation named |

Weight, stated as counts not vibes:

- **Repetition is low; naming specificity is high; operational
  specificity is zero.** Shanks occupies 2 of the 28 `HINTS.md` rows
  agent-098 scored (rows 9 and 11, both Partial +0.5 against the
  grey-map hypothesis — BSGS fits fragment-completion (F) and has no
  role under preimage-hashing (P)). Rainbow occupies 8 rows
  (agent-170 §1); mirror 2. But where rainbow never named its
  mechanism until 2026-12-08 and never supplied a parameter in eight
  tries, Shanks was disambiguated to a named algorithm within a week
  of the meme. That disambiguation is exactly why agent-091 row 26
  records alternative Shanks readings (Tonelli-Shanks, SQUFOF, class
  group) as **dead**: "Shanks" is ambiguous in isolation, and the
  author resolved the ambiguity himself. Seats 171/172 therefore
  run against a recorded kill; §5.3 states how their outcomes may
  and may not be read.
- **The silence since 2025-01-13 is evidence, of the same kind
  agent-170 used for rainbow.** In the ~23 months after "very
  important", the author issued the skip-cipher hint, the
  rainbow escalation, the `0`-in-WIF insistence, the privatekeys.pw
  pointer, and finally a grey-map correction specific enough to kill
  a rival mechanism (shifts) in one sentence. He never once
  returned to Shanks, never corrected any solver's BSGS parameter,
  and never supplied the one thing BSGS cannot start without — a
  bound. An author who corrects shift→map when solvers err
  (agent-100) and who believed solvers were running BSGS on the
  wrong interval would have had every incentive and opportunity to
  say so. The pattern fits a pointer ("the obvious thing is being
  overlooked; search completes it") better than a buildable step.
  It does not prove the pointer reading — reactive drift
  (agent-170 §1(c)) remains possible — but it caps the weight the
  two early records can carry against the quantified shortfall in
  §2.
- **The meme's own caption points away from the algorithm.** The
  2025-01-06 image says "OVERLOOK THE OBVIOUS", echoing the
  previous day's "small thing everybody has overlooked" — which
  agent-098 row 7 reads as the grey `O` pairs. The 2025-01-13 text
  then attaches the algorithm name to the same image. Two readings
  are therefore both author-sourced: (a) *literal step* — run BSGS
  to complete something; (b) *pointer* — Shanks the man is the
  emblem of the overlooked obvious (the grey cells), and BSGS is
  named because it is what he is known for, or as generic
  search-completion vocabulary alongside "grind" and "rainbow
  table". No record distinguishes (a) from (b); §6's author
  question is designed to. Until then, (a) must earn its keep
  against §3, and (b) is the null hypothesis §5.4 demotes to.
- **The no-software record (2025-01-09) sits between the two Shanks
  records and contradicts (a) literally.** Agent-098 row 10 scores
  it Conflict −1 against the full grey-map pipeline; agents
  081/082 (via 099/100) catalogue it as non-literal under the
  author's own licence ("technically not 'correct'", "not taking
  things at face value"). The licence rescues consistency at a
  price agent-098 states plainly: it is doing real work, and a
  reading that needs it for BSGS, rainbow, *and* hashing has
  spent its literalness budget. "A little bit of understanding
  with math… (ai can do it)" (2026-11-24) partially refunds that
  budget for math generally — while ranking rainbow above it.
- **Stock imagery carries no parameters** (agent-170 §1, applied
  here): `shanks.jpg` is a meme image; seat 176 exists to test
  whether it hides any. Until a glyph-level, enumerated finding
  appears (§5.3), the image is evidence of theme, not of interval.

## 2. The exact missing bits

BSGS solves k·G = P for k in a known set. Its cost is ~sqrt(width)
group operations and storage; kangaroo (Pollard lambda, with
distinguished points) solves k in a known *contiguous interval* at
~sqrt(width) expected operations with small storage. Neither starts
from a pubkey alone: the scalar lives in a group of order ~2^256,
the pubkey is generic full-order with no subgroup or vanity
shortcut (agent-088 via 091/099), and no reduced key range has been
published (`PUZZLE.md`). The programme's standing scale rule,
pre-registered in batch 05 and carried by agents 091/099/170:
**run at residual width ≤2^90, refuse above 2^110, and between the
two stop for an owner ruling.** In constraint terms (256 − log2
width):

| Finisher | Residual width | Constraint required | Status |
|---|---:|---:|---|
| Classic BSGS, comfortable | ≤2^64 | ≥192 bits | nobody close |
| Kangaroo, comfortable | ≤2^80 | ≥176 bits | nobody close |
| Programme run ceiling | ≤2^90 | ≥166 bits | nobody close |
| Owner-ruling grey zone | 2^90–2^110 | 146–166 bits | nobody close |
| Refuse | >2^110 | <146 bits | **everything derived so far is here** |

What the published material has actually been shown to supply:

| Candidate constraint | Bits | Shortfall vs 176 (kangaroo) | Shortfall vs 166 (run ceiling) |
|---|---:|---:|---:|
| Token substring twice in WIF (best reading) | 48.7 | ~127.3 | ~117.3 |
| Each token character twice | 13.4 | ~162.6 | ~152.6 |
| Colour (pure function of letter, 525/525) | 0 | 176 | 166 |
| Letter cycle (phase only) | ~0 beyond phase | ~176 | ~166 |
| Grey digits as BSGS endpoints (batch 05) | intervals tiny-anchored or infeasibly wide (agent-091 row 27) | — | — |
| Union-BSGS over token intervals, best case | residual ~2^99.7 (agent-091 row 27) | in grey zone at best, and dead as enumerated | — |

Three confusions this table exists to block, each of which has
appeared in some form in the programme's history:

1. **Unknown-space size is not constraint.** An unconstrained
   20-char mask middle is 2^94.0–2^119.1 of space by alphabet
   (agent-140 §3). That number describes how much is *unknown*,
   not how much is *known*. BSGS consumes known constraint on the
   scalar; a large unknown middle inside a hash preimage supplies
   none, because hashing destroys interval structure — the scalar
   sha256(preimage) is uniform over the group regardless of how
   narrow the preimage family is. The preimage route
   (agent-099 hypothesis 1) and the BSGS route (hypothesis 2) are
   therefore mutually exclusive completions: if the grey map
   yields a passphrase to hash, BSGS is decoration (agent-099
   hypothesis 3, same point); BSGS does real work only if the map
   yields a WIF *fragment* or scalar bound directly.
2. **Fragment length is not fragment knowledge.** Placement maths
   (agents 098/099, batch 07): a known 36-char fragment is feasible
   only as a WIF prefix (union-BSGS residual ≈2^27.9 — comfortably
   inside the run ceiling *if the 36 chars were known*), a known
   40-char fragment is feasible at any scalar-zone placement, and a
   known 20-char fragment is dead at every placement. So the
   fragment route's arithmetic is fine and its premise is missing:
   no extraction has produced 36 known WIF characters, or any
   WIF-shaped output at all (agent-099 hypothesis 2: nine direct
   mechanisms plus A–D, 486 checked, `literal_valid 0`; batches
   11–14 grey lanes since, hits 0, never control-beating). The
   mask's 36 chars are not known characters — 26 of them are
   asterisks, the head-6 has no sourced rule, and the token as
   written cannot occur in Base58 at all (agent-140 §§1–2). Seat
   138's recomputation of the 36-char-prefix union width was
   pending at agent-140's writing; this seat asserts no updated
   width number, and §5.3 binds how seat 177's accounting may
   update this table.
3. **Search vocabulary is not a bounded space.** "Grind",
   "rainbow table", and "baby step giant step" all name *effort*;
   none names a set. Agent-170 §2 proved the rainbow version (no
   target hash to look up); the Shanks version is the same
   starvation with a different missing input (no interval to
   search). Batch 18 must not borrow rainbow's "search" as a space
   (agent-170 §5.6(v)), and symmetrically must not let "BSGS"
   lend rainbow a boundedness it does not have.

**The exact gap, stated once:** the author named BSGS "very
important" and never specified (a) the bounded set — interval,
union of intervals, or known fragment — that is supposed to
contain the scalar; (b) its width, in bits or digits, even roughly;
(c) the derivation — which published material (grey map, token,
grid digits, skip cipher) is supposed to produce that bound, and
by what rule; or (d) the stage — whether BSGS completes a fragment
the grey map supplies, or operates on something else entirely.
Meanwhile the substrate BSGS would complete — grey-map extraction —
is itself unspecified and has never beaten M/G/N/shuffled controls,
so every BSGS variant multiplies an unidentified function by a
search space and inherits its null (parallel to agent-160 §4 and
agent-170 §4). The measured shortfall is ~127 bits against the
comfortable-kangaroo bar and ~117 bits against the run ceiling,
using the most generous constraint (48.7 bits) anyone has derived.
That is not a gap a bigger grind closes; it is a missing input.

## 3. GO/NO-GO checklist v2

A BSGS/kangaroo run is **GO only if every item below is satisfied
in writing, pre-registered before the run**. Any single failure is
NO-GO. This supersedes agent-091's test-5 formulation ("state a
contiguous scalar interval and compute its width") by making the
derivation, set-shape, and protocol requirements explicit — width
alone was never sufficient, because a narrow interval nobody has
reason to believe contains the key is a lottery ticket with good
arithmetic.

1. **Bounded set, formally stated.** An interval [a, b), a finite
   union of intervals with total measure stated, or a known WIF
   fragment with exact characters, length, and placement — written
   down exactly enough that an independent implementer searches
   the identical set. "Roughly the token region" fails.
2. **Containment argument.** A derivation from published material
   (post, grid, token, hints) by a stated rule, showing *why* the
   scalar must lie in the set — not merely that the set is narrow.
   The rule must be pre-registered before any checking, must not
   be fitted to the pubkey/address beyond the oracle itself, and
   must declare its free choices (pool, semantics, transform,
   placement) so multiplicity can be counted. An interval chosen
   because its width is convenient fails.
3. **Exact width accounting.** log2 of the set's measure, computed
   with union overlaps, Base58 numeric ranges (a fragment is a
   union of numeric intervals, not one interval — the ≈2^27.9
   prefix figure is a union width), checksum/compression bytes,
   and the group order cap all handled explicitly. Width ≤2^90:
   eligible. 2^90–2^110: stop, owner ruling required (agents
   091/099). >2^110: NO-GO, no exceptions by relabelling.
4. **Algorithm matched to set shape.** Kangaroo requires a single
   contiguous interval (or a stated reduction to one); union sets
   require BSGS or a stated union-kangaroo variant with its cost
   recomputed; fragment sets require the placement maths of §2
   (36 known chars only as prefix, 40 anywhere in scalar zone, 20
   never). Negated/related-point variants (seat 179) must state
   what an x-only match would and would not prove before running.
5. **No hash step in between.** If any step between the bounded
   material and the scalar is a hash (sha256 preimage, iterated
   hashing, brainwallet), the interval does not transfer and the
   run is NO-GO as BSGS, whatever its width. That construction is
   an enumeration lane and must be capped and controlled as one
   (ROSTER2 law), not dressed as interval search.
6. **Costed implementation, verified before the real run.**
   Expected operations, storage (BSGS baby-step table), memory,
   and wall-clock stated; implementation verified in CI on a
   known test vector (a planted scalar in a planted interval,
   recovered exactly) before it touches the target; per-seat caps
   declared in advance (≤20,000 oracle checks where the roster
   states it; interval-search work stated in operations, not
   oracle checks, and capped likewise). Exceeding a cap = stop
   and report, never silently raise it.
7. **Oracle and stop protocol.** Match = compressed pubkey and
   P2WPKH address both equal to target, verified in CI; counts/
   hits-only output; a hit stops the line immediately and the
   hitting key is never committed or printed (ROSTER2 law); a hit
   in a control lane is a pipeline bug, stop and report.
8. **Controls or chance accounting, as applicable.** Any graded
   metric short of a hit (gate/filter pass, relation count,
   census pattern) is read only under §5.2. A pure interval search
   has no near-signal: exhausted-without-hit kills exactly the
   stated set under the stated derivation, and nothing else —
   which is why item 2's derivation must be on record for the
   null to mean anything.

**Current state against the checklist:** item 1 fails (no set
stated by anyone, author or solver, that passes item 2); item 2
fails (best derivation supplies 48.7 bits, §2); item 3 fails by
~117 bits against the run ceiling on the most generous accounting;
items 4–8 are untested because 1–3 fail first. **Verdict: NO-GO.**
Batch 18's job is to audit whether any seat can move an item from
fail to pass — not to run search machinery in the absence of its
input (seats 174's kangaroo costing is paper-only by roster, which
is the correct form).

## 4. Readings ranked: dead, weak, live

"Dead as enumerated" means the stated enumeration, not the idea in
all forms (agent-091's rule). Batch-18 seat numbers in brackets.

**Dead — do not re-run in new clothing:**

1. **Alternative Shanks: Tonelli-Shanks, SQUFOF, class group**
   [171, 172]. Agent-091 row 26: dead, because the author
   disambiguated BSGS himself (2025-01-13). These seats are
   closure audits of a recorded kill. A null there confirms the
   kill and says nothing about BSGS; only a rule-1 hit (§5.1)
   could overturn it, and §5.3 binds that reading.
2. **Grid digits as BSGS endpoints; union-BSGS over token
   intervals** [173, 177, in their already-tried forms].
   Agent-091 row 27: intervals tiny-anchored or infeasibly wide;
   union best case ~2^99.7, in the grey zone even before its
   containment argument is examined; privatekeys.pw is explicitly
   not a range. New derivations must state what is new against
   this row or be counted as repeats.
3. **BSGS/kangaroo execution without a derived bounded set**
   [174, as execution]. Paper cost models only; §3 items 1–3 bind
   their conclusions. A cost model for searching a set nobody has
   derived is not evidence for the set (parallel agent-170 rank
   10).
4. **Pubkey/wallet-history shortcut to an interval** [178, 179, in
   their shortcut forms]. Generic full-order point, random-looking
   x, no token/grey signature beyond chance (agent-088 via 091
   row 31); lone deliberately-kept single key leaks nothing usable
   (agent-087 via 099). Relation hunts are capped enumeration
   lanes, read under §5.2/§5.3, not interval derivations.
5. **Token/filter constraints as a BSGS space.** 48.7 bits against
   a ≥166-bit run-ceiling requirement (§2). Tens of bits do not
   become an interval by being called one (agent-160 §7, same
   point for the mirror layout).

**Weak — coherent, post hoc, or a relabelling; batch 18 may close
them, nothing short of §5.1/§5.2 may promote them:**

6. **Two-level map semantics: baby-step = small grey steps,
   giant-step = chunk steps** [175]. Reduction-shaped in exactly
   agent-170 rank 8's sense: relabelling grey-map step sizes with
   BSGS vocabulary adds zero bits and its nulls are already
   recorded under grey-map labels (batches 11–13 cursor/scan
   semantics). Live only if it *predicts* a specific two-level
   selection rule distinct from those enumerations, declared
   before CI — and then it is that lane, not the vocabulary, that
   is tested, against the plain-lane comparator and all four
   controls (§5.2(f) interaction contrast).
7. **Shanks meme as parameter container** [176]. Lowest prior,
   highest specificity — parallel to agent-170 rank 11 (`#`
   plate). Only a glyph-level, enumerated finding shown absent
   from the stock meme source counts (§5.3); composition, caption,
   and JPEG artefacts do not.
8. **Interval from token+middle combined accounting** [177, in its
   optimistic form]. Adding constraint bits from independent
   sources is valid only if the sources are independent *and* each
   is a constraint on the scalar (not unknown-space size, §2
   confusion 1) *and* no hash step intervenes (§3 item 5). Any
   accounting that reaches ≥146 bits by summing a fragment's
   unknown space with the token's 48.7 must be read as the
   confusion, not the sum.
9. **Negated/related-point BSGS** [179, as mechanism]. Searching
   for −k or a related point changes the target, not the width;
   without a bounded set it inherits the full §2 shortfall. Its
   value is stating x-only-match implications exactly, so a future
   interval run does not misread its own output.

**Live residue — the only Shanks content that survives v2:**

10. **Conditional finisher + overlooked-obvious pointer.** BSGS/
    kangaroo remains the correct, ready finishing tool *if* a
    bounded set satisfying §3 is ever derived — most plausibly via
    agent-099 hypothesis 2 (grey map → known WIF fragment of ≥36
    chars as prefix, or ≥40 anywhere), the only reading under
    which the Shanks hints do real work. As a hypothesis today it
    is agent-091 row 6, "live (conditional only)", and the
    condition has moved no closer in 70 seats: the extraction it
    depends on is still unspecified and never control-beating.
    The pointer half — Shanks emblematic of the overlooked grey
    cells — is already part of the grey-map hypothesis
    (agent-098 rows 7/9) and inherits its standing. Neither half
    is an independent mechanism, and neither earns further seats
    beyond batch 18 absent a §5.5 revival condition.

No reading above rank 10 has both a hint hook and an untested cell
that is not a relabelling or a recorded kill. Ranks 6–9 are closure
work — legitimate, provided closure is recorded as closure (§5.4).

## 5. Pre-registered reading rules for batch-18 CI

Fixed now, before batch-18 CI exists and before any seat 171–179
file has landed. Controls = the four standard ones through the
identical pipeline: **M, G, N digit sequences and fixed-seed
shuffled grey (seed 20261211)**, counts reported separately, never
merged into real totals (ROSTER2 law). Per-seat caps as rostered
(≤20,000 oracle checks where stated, e.g. seat 178; paper seats
173/174/177 state operation counts, not oracle checks); exceeding
a cap = stop and report, not silently raise it.

1. **Hit is the only decisive outcome.** A real-lane candidate
   whose compressed pubkey and P2WPKH address match the target,
   oracle-verified in CI, solves the puzzle by that seat's exact
   construction — reading, semantics, and encoding together,
   including a hit in seats 171/172 overturning agent-091 row 26.
   Report counts only, never the candidate/key. A hit in a
   *control* lane is a pipeline bug; stop and report. No gate
   pass, filter pass, relation count, census pattern, width
   recount, or readable extract is a solve or "close".
2. **Near-signal (separation) threshold.** Hash-output and
   pure-search lanes **cannot** produce near-signal: 0 vs 0
   separates nothing, and an exhausted interval without a hit is a
   null about that set, not a graded score. Separation is
   available only to pre-declared graded metrics on *pre-hash*
   material (gate/filter pass, token fragment, readability,
   relation count against a stated chance model), and counts as
   signal worth exactly one pre-registered follow-up seat — not a
   revival, not a grind — only if **all** hold, mirroring
   agents 160/170 rule 2:
   (a) metric and lane declared in the seat file before CI;
   (b) real rate exceeds **each** of the four controls
   individually, not just their pool;
   (c) exact one-sided binomial/Poisson tail against the pooled
   control rate (or the seat's stated type-constrained chance
   model, per agent-140's seat-133 rule) gives p < 0.001 after
   Bonferroni correction over **all** declared metric×lane cells
   in the batch — Tonelli/SQUFOF variants (171/172), two-level
   step rules (175), relation families (178), and negated-point
   variants (179) are cells in that denominator;
   (d) absolute excess ≥ 5 events and rate ratio ≥ 3× pooled
   control (if pooled control is 0: real ≥ 10 events with
   expected < 1 under the chance model);
   (e) excess survives dedupe to unique extracts, and lanes
   overlapping batches 11–14/16/17 enumerations (175 relabels
   above all) count only their *new* cells;
   (f) for a *Shanks-specific* claim, the interaction contrast is
   positive: the Shanks-labelled lane separates from its controls
   by more than the same extract in the plain lane (single-level
   map, un-negated point, unlabelled step rule) separates from
   its controls, in the same pipeline. "Grey beats controls in a
   BSGS-labelled lane" without (f) is grey signal, credited to
   the grey-map hypothesis, not to Shanks mechanism.
   Anything failing any clause is chance: recorded as null, no
   follow-up, no threshold renegotiation after seeing counts.
3. **Paper/analysis-seat readings.** Seats 173/177 (interval
   derivation, constraint accounting): a derivation counts only
   if it satisfies §3 items 1–3 on its face — formal set,
   containment argument from published material, exact width with
   union/checksum handling, and no hash step (§3 item 5).
   Width ≤2^90 with containment: §3 GO path opens (subject to
   items 4–8). Width 2^90–2^110: undecided, stops for an owner
   ruling. Width >2^110, or width achieved by summing
   unknown-space with constraint (§4 rank 8), or containment by
   assertion: NO-GO stands, however favourable the headline
   number. Seat 174 (kangaroo costing): feasible-in-principle
   only for a named interval width with stated success probability
   and distinguished-point parameters; a costing that omits the
   missing-interval problem (§2) must be read as answering the
   cost question only. Seats 171/172: a null confirms agent-091
   row 26 and must not be reported as evidence about BSGS; a
   gate/census pattern counts only under rule 2. Seat 176: a
   hidden parameter counts only if glyph-level, enumerated cell
   by cell, and shown absent from the stock meme source; caption
   wording and composition do not count. Seat 179: x-only-match
   implications count as stated logic, not as search progress.
4. **All-zero outcome → demotion to pointer-only.** If batch-18 CI
   closes with hits 0 in every real and control lane, no metric
   clears rule 2, and no seat 173/177 derivation satisfies rule 3,
   then **Shanks demotes from live-conditional mechanism to
   pointer-only**: it records that the author emblematised the
   overlooked obvious (the grey cells) and gestured at
   search-completion, and nothing more specific. Consequences,
   binding on batches 19–20 unless rule 5 fires: no further
   Shanks-variant seats (no new Tonelli/SQUFOF forms, step-size
   relabellings, meme re-analyses, or costing recounts);
   agent-091 row 6 ("live, conditional only") is recorded as
   condition-unmet-after-audit and row 26/27 kills stand
   unchanged; synthesis seats 191/196 record Shanks as closed by
   quantified shortfall (§2: ~127 bits) + parameter-free naming +
   two-year silence (§1), with the §2 gap stated as
   resolved-by-demotion. Note the asymmetry with mirror and
   rainbow: mirror demoted to imagery-only because its depiction
   showed identity (agent-160), rainbow to vocabulary-only because
   its late records assert a completion step (agent-170); Shanks
   demotes to pointer-only because its algorithm is real and
   correctly named — what is missing is solely its input. The
   rank-10 conditional finisher therefore remains available as
   *engineering* inside any future seat that derives a §3 set,
   because there it is part of that seat's spec, not a Shanks
   claim. Pointer-only is not a mechanism and earns no seats.
5. **Revival conditions (exhaustive).** Shanks-as-mechanism
   revives only on: a rule-1 hit in any later pre-registered lane
   that includes a BSGS/kangaroo or alternative-Shanks step; a
   rule-2 separation in a lane declared before its CI; a §3
   checklist satisfied in full — in particular a derived bounded
   set of width ≤2^90 with a containment argument (rule 3), from
   any source including a control-beating grey extraction
   yielding a ≥36-char known prefix fragment; a rule-3
   parameter finding in the meme image that yields a specifiable
   set; publication by the author of any interval, bound, fragment
   length/placement, or width (even rough — "about N digits"
   would reprice §2 immediately); or a new author statement
   naming object+stage (§2(c)/(d)). "We haven't tried variant X"
   (another step rule, relation family, or costing assumption) is
   explicitly not a revival condition — that sentence has been
   true at every batch boundary and is how variant sweeps become
   unbounded (agents 060/140/160/170, same warning).
6. **What remains if all-zero.** Demoting Shanks changes nothing
   else's standing. The programme's open items are exactly:
   (i) the grey-map extraction function (agent-099) — still the
   single blocking unknown, still never control-beating, now
   carrying the rank-10 pointer as its only Shanks inheritance;
   (ii) mask-middle in weak form (agent-140): revival only via a
   match-count-supplied middle framed once, or a sourced head-6;
   (iii) generator identity as provenance only (agent-150, via
   160/170); (iv) mirror as imagery-only (agent-160);
   (v) rainbow as vocabulary-only (agent-170, on its all-zero);
   (vi) the author-question pack (agent-100), now including the
   Shanks question in §6. Absent (vi) or a hit, the honest
   end-state is agent-100's: ask, park, grind only after
   narrowing. In particular, no BSGS/kangaroo run of any width
   >2^110 is authorised by anything in batches 01–18, and the
   grey zone 2^90–2^110 requires an owner ruling that has not
   been sought because no derivation has reached it with a
   containment argument.

## 6. Exact author question (Shanks)

Extends agent-100's pack (its Q11 asked literal-vs-pointer and
interval size in passing; this is the standalone, multiple-choice
form, parallel to agent-170 §6). One primary question, so a
one-letter answer is usable; do not ask for the key, any part of
it, or a worked example with real characters. Copy-paste ready:

> One question about the Daniel Shanks hint, so I stop guessing
> what it points at. When you said baby-step giant-step is very
> important here, which of these do you mean? (A) A real BSGS
> search I should run — if so, roughly how big is the interval it
> searches (how many digits, or how many bits), and where do its
> bounds come from in the post/grid? (B) The grey map gives me
> part of the WIF (a fragment), and BSGS/search completes the
> rest — if so, roughly how many characters does the map give me?
> (C) Shanks is mainly pointing at "overlooking the obvious" —
> the small overlooked thing — rather than a search I run.
> (D) It just means searching/grinding in general. More than one
> letter is fine.

Reserve follow-ups, only if he engages, one per reply:

> If (A) or (B): is the thing BSGS completes a piece of the WIF
> itself, or a number/range the private key falls inside? And is
> software expected for that step, or can it be done by hand?

> Where does the Shanks step sit: before the grey map, after it,
> or is it describing the grey map itself (small steps and big
> steps through the grid)?

Reading of answers, pre-committed: (A) with any width/bounds
revives mechanism under §5.5 and converts the next batch into a
§3 checklist audit against the stated width; (B) with a fragment
length pins agent-099 hypothesis 2 and reprices the extraction
target (≥36 as prefix / ≥40 anywhere, §2) — below those lengths,
(B) is arithmetically dead as stated and must be recorded as
such, not rounded up; (C) confirms pointer-only (§5.4) and closes
the literal-step question; (D), a riddle, or no reply leaves §5.4
demotion standing and reprices any further Shanks seat to zero.
Any answer is information; none requires him to reveal key
material.

## Candidates checked

0. No candidate was constructed, checked, or printed in this seat.

## Hits

0. Puzzle remains NOT SOLVED; `experiments/batch-18/` was empty
when checked before finalizing (seats 171–179 not yet landed, no
waiting per brief); batch-18 CI not yet in existence. Programme
context: 170/200 seats, hits 0.

## Verdict

Shanks is the author's most precisely named hint and his most
quantifiably starved mechanism. Two records in January 2025 name
baby-step giant-step "very important" and disambiguate it from
every other Shanks — then two years of hints, including a grey-map
correction specific enough to kill a rival in one sentence, never
supply the one input BSGS cannot start without: a bounded set
known to contain the scalar. The best derived constraint is 48.7
bits against a ≥176-bit comfortable-kangaroo requirement and a
≥166-bit run ceiling — short by ~127 and ~117 bits respectively —
the pubkey offers no subgroup shortcut, the fragment route that
would make BSGS real (≥36 known chars as prefix, union residual
≈2^27.9) depends on an extraction that has never produced
WIF-shaped output or beaten controls, and the preimage route
destroys interval structure by hashing. §3's checklist v2 is
therefore NO-GO on items 1–3 before implementation questions even
arise. Alternative Shanks readings are dead by the author's own
disambiguation (agent-091 row 26); two-level step relabellings,
meme parameters, and combined-bit accountings are weak closure
work whose nulls are mostly already recorded under grey-map
labels. The sole live residue is a conditional finisher plus an
overlooked-obvious pointer, already part of the grey-map
hypothesis and inheriting its never-control-beating standing.
Batch-18 CI is to be read only through §5: hit decisive;
separation only at the stated four-control, Bonferroni-corrected,
interaction-contrast threshold (search/hash lanes can produce
none); paper derivations only at §3 width-plus-containment;
all-zero demotes Shanks to pointer-only and leaves grey-map
extraction, weak mask-middle, provenance-only generator,
imagery-only mirror, vocabulary-only rainbow, and the author
questions as the whole remaining programme.

## Next

1. Coordinator: integrate seats 171–179 when they land, run
   batch-18 CI once, and publish per-seat real/control counts,
   hits, declared metric×lane cell counts (the §5.2(c)
   denominator), any seat 173/177 width-plus-containment claim
   verbatim, and the §5 outcome (hit / rule-2 separation /
   rule-3 derivation / all-zero demotion) in the batch-18 README —
   applying §5 verbatim, not renegotiated. Declare overlaps with
   batches 11–14/16/17 lanes so relabelled cells are not
   double-counted as new coverage, and record seats 171/172
   nulls as confirming agent-091 row 26, not as BSGS evidence.
2. If all-zero: carry Shanks = pointer-only into batches 19–20
   and synthesis seats 191/196; spend no further seat on Shanks
   variants absent a §5.5 revival condition; no interval search
   above 2^90 without the §3 checklist, none above 2^110 at all.
3. Add the §6 question to the author pack (agent-100, replacing
   its Q11) as the Shanks item; it is the cheapest observation
   that can distinguish pointer from literal step, and the only
   one that can supply the interval §2 shows is missing.
