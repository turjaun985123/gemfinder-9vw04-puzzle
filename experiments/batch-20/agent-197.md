# Agent 197 — Exact remaining gap v2: the decision tree after 190 seats

Seat 197, batch 20 (Round 2 synthesis). Analysis only; no script, no
local run, no candidate constructed or printed, no shared file edited.

**Candidates checked by this seat: 0. Hits: 0. NOT SOLVED.**

Sources: agent 099 (Round 1 gap), synthesis seats 140, 150, 160, 170,
180, 186, 187, 189, 190, and batch 11–19 READMEs. Seat 195 was
pending at tasking and was not waited for or used. Batch 19's README
records its CI as pending, so batch-19 verdicts below are analysis
and pre-registration, not CI results; batches 11–18 closed CI-green,
hits 0 throughout (real checked, gross offers including overlaps and
controls where the README says so — never summed here as unique
coverage, per agent 190 §3).

## Hypothesis

Agent 099's Round 1 gap — *one unspecified extraction function:
pool, per-digit selection semantics, and output encoding* — is still
the centre of the gap, but it is no longer the whole statement of it.
After 90 more seats the gap is a small decision tree of **six
unknowns**, of which pool/semantics/encoding are only the last three.
Two unknowns now sit *above* the extraction function (does a fixed
solution exist at all? which direction was the key built?), and one
unknown that 099 folded into "encoding" has been promoted above
pool/semantics by seat 190: **the extraction's output type**, because
a 36-char output is now testable as a WIF fragment by computation
alone, while a 20-char output is not testable as anything without
further specification. Everything else that looked like an unknown in
Round 1 — mask-middle, mirror, rainbow, Shanks, digit generator —
has been demoted from "unknown" to "label": each multiplies the
unspecified function by a permutation, a hash, a search, or a
provenance story and inherits its null (agents 140, 150, 160, 170,
180). They are not separate branches of the tree any more.

## Method

Took 099's gap statement as the baseline, applied each Round 2
demotion/correction from the batch READMEs and synthesis seats, and
re-stated what remains as unknowns with, for each: its options, the
evidence that would collapse it, and who can supply that evidence
(author / computation / community). No new enumeration; counts cited
are the READMEs' and seats' own.

## Evidence

### 1. What changed since agent 099

| Round 1 item (099) | Status after 190 seats | Source |
|---|---|---|
| Grey-map extraction unspecified (pool / semantics / encoding) | **Still unspecified, and now much more heavily enumerated null:** 960-combo cross-product covered exactly once (batches 11–12: real 334 + 270, controls 1,208 + 990, hits 0, no grey-vs-control separation); scan/selection semantics (batch 13: real 6,035, controls 23,464, hits 0) | batch 11–13 READMEs |
| Hypothesis 1: grey → 20-char middle of 36-char preimage, hashed (best structural fit) | **Demoted to weak.** Batch 14 framed the pre-registered middles (real 9,304, controls 36,848, hits 0); per agent 140's pre-registered rule the shape survives only via a middle mechanism outside agent 130's list (match-count scan first) or a sourced head-6 rule nobody has stated. Widening head/hash/separator axes post hoc is the named multiplicity trap | 140 §5; batch 14 README |
| Hypothesis 2: grey → WIF fragment + BSGS, "36-char fragment feasible only as prefix" | **Gate and price corrected (seat 190); premise still missing.** Splitting the interval index as well as the offset (MITM) makes a known 36-char fragment at centred placement p=8 cost ≈2^23.556 group ops, cheaper than the prefix route (2^27.864), with **no attainability gate** — Base58-cleanliness only (~2–6% pass). "Feasible only as a prefix" (099, 180) is false; agent 138's census tested only the prefix gate. Threshold restated: any scalar-zone fragment of ≥29 chars at p≤12 is at run cost. 20-char fragments (≥2^70.420) and the token remain dead | 190 §§1–2; batch 19 README |
| Mirror readings dead as enumerated; theme live | **Demoted to imagery-only.** Two-record theme, no operation/object named; the 2026-12-11 depiction is identity+duplication at transcription level (pixel diff NOT_RUN, image not archived — seat 159); batch 16 all-zero (checked 37,565 gross, hits 0) triggers agent 160's demotion rule. Mirror permutes an unidentified function; there is no control-beating signal for it to amplify | 160 §§2, 4–5; batch 16 README |
| Rainbow / brainwallet cluster | **Demoted to vocabulary-only.** Literal lookup mechanism-dead (no target hash published); single-target table strictly dominated by enumeration; corpora guessing-rank floor >~4e12; batch 17 all-zero (oracle checked 53,247, hits 0) triggers agent 170's demotion. Residue: "rainbow" as negation selecting grey cells + assertion of a hash/search completion — already inside the grey-map hypothesis | 170 §§2, 4–5; batch 17 README |
| Shanks/BSGS starved: ~117 bits short of run ceiling | **Demoted to pointer-only, shortfall unchanged.** Best derived constraint still 48.7 bits (token twice) vs ≥166 bits for the ≤2^90 run ceiling; no interval, union, or known fragment has been published or derived; batch 18 CI green, hits 0, triggers agent 180's demotion. Seat 190 reprices *fragment* completion, not interval BSGS — the missing input is the same | 180 §2; 190 §3; batch 18 README |
| Digit stream structured, generator unknown | **Provenance-only.** Batch 15 rejected every single-mechanism generator class as sole mechanism (CI green, 0 oracle candidates by design); residual is a five-feature conjunction only a composite fits, underdetermined. Decisively: I(key; generator ID \| digits) = 0 absent an evidenced seed=key/payload link — the digits are already known exactly, so identifying their generator adds zero bits downstream | 150 §§4.9, 5; batch 15 README |
| Solvability as intended: unproven | **Sharpened into a fork + a null.** Seat 189: key-first random single WIF (2021 savings wallet repurposed 2024) best fit; puzzle-first structured brainwallet live second; the fork is which came first, token or grid. Seat 187: no unconditional by-hand pipeline; obstruction is exactly the extraction rule; two coherent models (brainwallet-origin frame+hash; known-WIF retrofit reversible grid) plus a null. Seat 186: author models — expert metering a verified puzzle ~20%, fixed-but-flawed/underspecified construction ~50%, **no fixed solution ~30%** (judgement weights, not measurement) | 189 §3; 187 §§5–6; 186 §4 |
| Community "close" claims | Still zero progress weight: no public solver progress or close-call since Round 1, prize re-verified unsolved, agent-100 reopen trigger not fired (seat 185 via batch 19 README) | batch 19 README |

Net effect: Round 2 did not narrow the extraction function — it
*cleared the ground around it*. Every themed completion (mirror,
rainbow, Shanks, generator, mask-middle-as-preimage) that could have
supplied the missing specification from the side has been demoted,
and two framings 099 did not have — the existence question (186) and
the construction-direction fork (189) — now gate the extraction
question itself. Seat 190 is the one correction that *opens* space:
it converts one branch of the tree (36-char output) from
author-gated to computation-testable for already-declared extracts.

### 2. The exact remaining gap v2 — six unknowns

Stated once, precisely:

> **Between the public material and the key stand six unknowns, in
> gating order. (U0) Whether a fixed solution exists. (U1) Which
> direction the secret was built — key-first retrofit or
> puzzle-first derivation. (U2) The extraction's output type,
> length, and alphabet. (U3) The pool the grey map selects from.
> (U4) The per-digit selection semantics (granularity, base, order
> rule). (U5) The completion encoding (hash/KDF, fragment placement,
> head rule, token repair). U3–U5 are agent 099's extraction
> function. U0–U2 are new as explicit unknowns, and U2 now outranks
> U3–U4 because seat 190 made one of its options (a ≥29-char, in
> particular 36-char, fragment) decidable by computation without
> knowing U3–U5, while the others (20-char middle, passphrase) are
> not decidable at any compute budget without them. Nothing else is
> unknown in a way that blocks solving: transcription, oracle,
> finishing arithmetic, and themed completions are all settled or
> demoted.**

### 3. The decision tree

Each unknown: options, what collapses it, who can supply that.

**U0 — Existence: is there a fixed solution at all?**
Options (agent 186's models, judgement weights): (A) verified-
solvable, metered ~20%; (B) fixed intended construction, technically
flawed/underspecified, never endpoint-verified ~50%; (C) no fixed
solution — improvised, lost, or never more than a vibe ~30%.
This is the root of the tree: under C, U1–U5 have no true values and
no enumeration can succeed; under B, U1–U5 have intended values but
the endpoint (token `0`, 36-char "WIF", lowercase from uppercase
grid) may not compose into a real key even when correctly guessed —
which is why 187's literalness budget allows at most one hint cluster
to be literal.
*Collapses it:* a worked grey-map mini-example on dummy material
(coherent example kills C and most of B's underspecification;
refusal/theme-answer reprices B/C up — agent 186 §6, the single
highest-value ask); a parameter-bearing author answer (A sharply
up); an oracle hit (existence proven retroactively, whatever the
model). Computation **cannot** collapse U0 downward: exhaustion
kills enumerated families, not the unenumerated rule space (187
null; 099). Community disclosure of a "close" method would bear on
U0 only if the method were checkable — none has been (seat 185).
*Supplier: author, effectively only.*

**U1 — Construction direction: key-first or puzzle-first?**
Options (agent 189): (R1) key-first — full-entropy random single WIF
(possibly an exported HD leaf, observationally collapsed into R1)
held as a 2021 savings wallet, trimmed to prize size Nov 2024, grid
built around the known WIF, `9vw04` selected/invented at puzzle time
(best fit: savings-pattern amounts, single-key spend behaviour,
WIF-centric vocabulary; costs only loose statements, already proven
loose). (R4) puzzle-first — structured brainwallet ≤2020, passphrase/
frame hashed to the scalar, grid encodes the passphrase; the only
route making token/mask/`0`/36-char literal at zero author cost
(agent 137 via 189), at the price of a four-year gestation and
savings use of a purpose wallet. Vanity, weak-RNG, custodial,
multisig, patterned-scalar routes are dead or collapsed (189 §2).
U1 sets the prior over U2: R1 predicts extraction output is
WIF-shaped (case must come from somewhere — a real design constraint
the uppercase grid imposes); R4 predicts a 36-char alphanumeric
preimage frame and that Base58/case gates on extracted text are the
wrong gates. These are 187's Model II and Model I respectively;
187's Model III (fragment + search) is a U2 option, not a U1 option,
and its price is the one seat 190 corrected.
*Collapses it:* one author answer — "did `9vw04` exist before you
made the grid in 2024, or did you take it from the key?" (189 §5.1);
full spend-tx data (fresh change address revives active HD;
confirmed self-change cements single-key handling — archive/explorer
bookkeeping); or the *shape* of any future control-beating
extraction (WIF-shaped ⇒ R1, frame-shaped ⇒ R4 — output shape is
itself the discriminator, 189 §5.3).
*Supplier: author (one question), or computation/community (tx data,
control-beating extraction).*

**U2 — Output type, length, alphabet. (Promoted by seat 190.)**
Options: (a) full 52-char WIF (187 branch 7a; finish = oracle check,
"Brian"-literal); (b) 36-char preimage frame hashed to the key
(099 hypothesis 1, now weak per 140; finish = one hash, but needs
exact head-6, token form, and hash — U5 in full); (c) **≥29-char WIF
fragment** (36-char centred p=8 ≈2^23.556 MITM, no attainability
gate, Base58-cleanliness only; finish = union MITM over declared
extracts × placements p=2..9 — seat 190 §2 lane, census in CI,
search on owner PC, never CI); (d) 20-char middle/passphrase
material only (dead as a fragment at every placement, ≥2^70.420;
live only as input to (b) or a KDF lane); (e) scalar interval/union
for BSGS/kangaroo (no instance published or derived; ~117 bits
short — 180 §2, demoted to pointer).
Why U2 outranks U3–U4 now: under (c), the *truth* of a declared
extract is decidable without knowing whether the mechanism that
produced it is the author's — every Base58-clean batch-13 36-char
extract and batch-14 mask frame can be searched as an interior
fragment, hit decisive regardless of controls, null closing those
extracts as fragments at all placements p=2..9 (strictly stronger
than agent 138's prefix-only closure). Under (b)/(d), by contrast,
an extract is untestable until U5 (head, hash, token repair) is also
exactly right, and hash lanes cannot produce control separation at
all (170 §5) — so a null there is weak evidence and a hit needs
every parameter simultaneously. Output type therefore decides
whether computation can make progress unaided, which is why agent
186 ranks "output type + length + alphabet" as the second-highest-
value author answer, ahead of pool/semantics.
*Collapses it:* author statement of type/length/alphabet (186 §6.2);
computation, partially and asymmetrically — the seat-190 lane
collapses (c) for declared extracts (hit ⇒ solved; null ⇒ (c) dead
for those extracts, silent on undeclared mechanisms and on (b)/(d));
a control-beating extraction whose shape names its type (189 §5.3).
*Supplier: author fully; computation for the fragment branch only.*

**U3 — Pool: what set of characters does the grey map select from?**
Options as enumerated: grid pairs/letters/digits in various
traversals, alphabet cycle `TUVWYZROBMJKHLXQNPACDEFGIS`, post/address/
token material (dead, 099), colour classes (zero extra bits). The
960-combo cross-product (batches 11–12) and scan semantics (batch 13)
covered the declared pool × base × granularity space exactly once,
hits 0, grey never separating from M/G/N/shuffled controls.
*Collapses it:* author answer (099's closing question — "from what
set of characters?"); the dummy worked example (shows the pool by
construction); a pre-registered extraction beating all four controls
at the syntheses' Bonferroni-corrected threshold (160/170/180 §5
rules) — none in 190 seats.
*Supplier: author, or computation via control separation (not yet
observed; further variant sweeps without a new pool idea only
enlarge the census).*

**U4 — Per-digit semantics: what does each grey digit instruct?**
Options as enumerated: index/offset into pool, sort/order key,
next-matching-digit scan, match-count scan (the top untested cell at
agent 130; carried by seat 157 in batch 16, null), skip strides,
pair-vs-single granularity, base and direction conventions. Grey
digits `10219675314392290314` as shifts are author-retracted
(2026-12-11); as a selection-and-order map they are author-asserted
but parameter-free. Every specified semantics is dead or
control-null; untested variants are unconstrained invention (099).
*Collapses it:* dummy worked example (the only ask that specifies
semantics without touching real material — 186 §6.1); author
parameter answer; control-beating extraction. Note U3 and U4 are
jointly, not separately, testable by computation: a null kills a
(pool, semantics) pair, which is why the cross-product had to be
covered as a product — and why one author example is worth more than
another product sweep.
*Supplier: author, or computation via control separation.*

**U5 — Completion encoding: how does output become the key?**
Options: identity (output is the WIF); hash/KDF construction (which
hash, iteration, frame assembly, head-6 rule, token `9vw04` vs
repaired `9vwo4` — batch 14 enumerated the declared combinations,
null, hence mask-middle weak); fragment placement p and MITM finish
(seat 190: placement is now *searchable*, p=2..9 union at trivial
cost, so under U2(c) this sub-unknown collapses by computation);
interval BSGS (no interval — 180). U5 is where model B (U0) bites:
if the author never verified the endpoint, the intended U5 may be
one that cannot produce a valid WIF at all, and no correct U3/U4
guess will oracle-hit through it.
*Collapses it:* author statement (hash named, placement named, head
rule sourced); computation under U2(c) only (placement union +
Base58-clean census); oracle hit through any declared combination.
*Supplier: author generally; computation for fragment placement.*

**Demoted, not unknowns:** mirror object/operation/stage (160 §4 —
imagery-only; revival needs author naming the operation or the
archived 2026-12-11 image pixel-diffed, seat 159 NOT_RUN — a
community/owner archival act, not a search); rainbow
object/parameter/target/stage (170 §4 — vocabulary-only; revival
needs a published target hash or named parameter); Shanks bounded
set/width/derivation (180 §2 — pointer-only; revival needs an
interval of width ≤2^90 with containment argument); digit-generator
identity (150 §§4.9, 5 — provenance-only; revival needs an evidenced
seed=key/payload link, e.g. exact stream reproduction from a named
seed tied to the key); mask-middle head/hash axes (140 §5 — weak;
revival needs a middle mechanism outside agent 130's list or a
sourced head-6). Each revival condition is an author disclosure or a
single named observation; none is a seat-shaped search any more.

### 4. Minimal sufficient information

Two forms — what the author could supply, and what computation could
supply unaided. Anything less than one of these leaves at least one
gating unknown open and the puzzle unsolvable-in-principle from the
public material (not merely unsolved-so-far).

**Author-supplied, minimal sufficient set (any one of):**

1. **One worked dummy example + endpoint declaration.** The grey map
   applied to invented material showing pool, per-digit semantics,
   and order (collapses U0-C, U3, U4), plus one sentence naming the
   output type/length/alphabet and completion (collapses U2, U5;
   U1 falls out of the output shape). This is agent 186's asks 1+2
   fused, and it is minimal in the sense that removing either half
   reopens a gating unknown: example without endpoint leaves
   fragment-vs-preimage undecided (and hash lanes untestable);
   endpoint without example leaves the cross-product unbounded.
2. **Any ≥29-char true WIF fragment with its placement** (36 chars
   with placement unknown in p=2..9 also suffices — seat 190 union
   MITM, ≈2^23.556 per fragment at p=8). Bypasses U0–U5 entirely;
   ~170 bits of constraint against the ≥166-bit run ceiling
   (180 §2). A 20-char fragment does **not** suffice (≥2^70.420).
3. **A scalar interval of width ≤2^90** (≤2^80 comfortable) with a
   containment reason — the BSGS/kangaroo input agent 180's
   checklist requires. Bypasses U3–U5; still needs U0/U1 to be
   non-null for the interval to actually contain the key.
4. **The full 36-char preimage + hash construction**, or passphrase
   + KDF — bypasses U3/U4, decisive by one hash + oracle check.
   (The middle 20 alone does not suffice: head-6 is unsourced,
   agent 140.)

Note what is *not* sufficient, however welcome: another theme hint,
a closeness claim, a pool name without semantics, semantics without
output type, the generator's identity, mirror/rainbow/Shanks
clarifications alone. Each leaves a gating unknown standing; agent
186's pre-registered prediction is that the modal next unsolicited
hint (~65% theme/social-proof) is exactly of this insufficient kind.

**Computation-supplied, minimal sufficient (any one of):**

1. **A hit in the seat-190 lane** — Base58-clean census of declared
   batch-13 extracts + batch-14 mask frames in CI, union MITM on the
   owner PC over p=2..9 (with seat 179's relation/parity reporting
   fixed first). This is the only computation-only path that can
   *solve* rather than merely close: it needs no author input and
   no true mechanism, only one declared extract that happens to be
   a true fragment. Its null is also the strongest closure available
   unaided — but closure is not solution, and it is silent on
   undeclared mechanisms and on the preimage branch.
2. **A control-beating extraction** — grey output separating from
   M, G, N, and shuffled-grey through an identical pre-registered
   pipeline at the syntheses' corrected threshold, with output
   shape naming U2/U1. This collapses U3/U4 jointly and converts
   the remaining work into a bounded enumeration; it does not by
   itself yield the key. No such separation exists in 190 seats.
3. Full spend-tx data collapses part of U1 only — useful, never
   sufficient alone.

**Community-supplied:** a disclosed, checkable near-miss method
(would collapse whichever unknowns it specifies), or archival of
the 2026-12-11 mirror image for seat 159's pixel diff (collapses a
demoted label, not a gating unknown). Seat 185 found no public
solver progress to mine; this channel is currently empty.

## Candidates checked

0. No candidate was constructed, checked, or printed in this seat.

## Hits

0. Puzzle remains NOT SOLVED after 190 seats.

## Verdict

**NOT SOLVED, and the gap is now a tree, not a function.** Agent
099's extraction function (pool, semantics, encoding) survives as
U3–U5, enumerated null across the 960-combo cross-product, scan
semantics, and mask-middle framing, with grey never beating
controls. Round 2 added the unknowns that gate it: existence
(U0: ~30% no fixed solution, ~50% fixed-but-flawed, ~20% verified —
agent 186), construction direction (U1: key-first retrofit best fit,
puzzle-first brainwallet live second — agent 189), and output type
(U2 — promoted by seat 190, because a 36-char fragment now needs
only Base58-cleanliness plus a ≈2^23.556 MITM, decidable by
computation for declared extracts, while a 20-char middle or
passphrase remains undecidable without exact completion parameters).
Mask-middle is weak (140), mirror imagery-only (160), rainbow
vocabulary-only (170), Shanks pointer-only (180), generator
provenance-only (150): none is a separate unknown any more, and each
revives only on a named author disclosure or single observation.
The minimal sufficient information is one worked dummy example plus
an endpoint declaration from the author — or, bypassing the
extraction entirely, a ≥29-char true fragment, a ≤2^90 interval, or
the full preimage+hash; computation unaided can solve only via a
seat-190 lane hit or identify the mechanism via control separation,
neither of which has occurred.

## Next step

1. Owner/author channel: send agent 186 §6's primary message
   (dummy worked example, else output type/length/alphabet). It is
   the only ask that collapses gating unknowns; do not substitute
   theme questions (mirror/rainbow/Shanks/generator), which the
   demotions have made non-gating.
2. Computation, one bounded lane: seat 190 §2 as pre-registered —
   CI Base58-clean census (cap 20,000, counts only) of batch-13
   36-char extracts + batch-14 mask frames with M/G/N/shuffled
   controls reported separately, seat-179 relation reporting fixed
   first, then owner-PC union MITM over p=2..9. Hit solves; null
   closes the fragment branch for declared extracts and leaves
   U0/U1/U2(b,d)/U3/U4 exactly as stated here.
3. Absent (1) answering or (2) hitting: park. Further variant
   sweeps over U3×U4, head/hash axes, or themed completions enlarge
   the negative census without touching a gating unknown (099,
   140 §5, 187 §6). Reopen triggers: parameter-bearing author
   answer, control-beating extraction, disclosed checkable method,
   or funds moving (proof someone solved it, not how).
