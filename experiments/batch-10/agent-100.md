# Agent 100 — Owner decision pack (final seat, 100/100)

Candidates checked by this seat: **0**. Hits: **0**. **NOT SOLVED.**
No candidates, scalars, passphrases, WIFs or keys are recorded here.

## Hypothesis

The binding constraint is no longer candidate-checking capacity, it is
**mechanism identification**. Batch 08 exhausted its stated enumerations
(259,274 oracle-checked candidates, hits 0, CI run 48824235205 green),
and batch 09 showed the literal reading of the hints is impossible
(no WIF contains `0`, none is 36 chars, the uppercase grid does not
directly yield lowercase `v,w`), so at least one author statement is
non-literal — which the author himself confirms ("technically not
'correct'", "not taking things at face value"). Therefore the next
unit of work with positive expected value is the one that collapses
the mechanism space, not another blind enumeration inside it.

## Method

Synthesis only: read `experiments/batch-08/README.md`,
`experiments/batch-09/README.md` and `HINTS.md` (26 posts, 31 hint
records). No local runs, no new candidates, no other files edited.
Options are scored on (a) direct cost in agent/CI/owner time,
(b) probability of solving, stated as judgement ranges, not
measurements, and (c) information gained even on failure.

## Evidence

- **Exhaustion so far:** batch 08 checked 259,274 oracle candidates
  (+5,320 shuffled control +14,869 HASH160 relations), hits 0,
  including grey-map mechanisms A–D (486 checked), pair-collapse /
  take-d / 36-char preimage shapes (9,216 EC-checked), colours
  (5,320 + equal control), positions (11,848), brainwallet (852),
  hashes (232), trivial scalars (2,095), dates/small scalars
  (229,225). Prior batches checked 0 oracle candidates; this seat
  checks 0. Cumulative hits: 0. NOT SOLVED.
- **Literal impossibility (081/082):** 15 "technically not correct"
  entries — 6 provably false/impossible, 5 declared
  misspelling/negation devices, 4 hedged/unfalsifiable; the grey-map
  hint itself contains the O/0 conflation. Only meta-statements
  survive literal reading; the device is deliberate.
- **Grey-map is the most testable lead (086/090):** the 2026-12-11
  hint ("Those grey numbers aren't shift instructions — they're a
  map. They tell you which characters to take, and in what order")
  converges with the early pillars (mirror, overlooked small thing,
  containment), and it was issued two days after "so so close" —
  plausibly correcting the exact step near-miss solvers got wrong
  (grey digits' role: shift vs map, selection vs order, digit vs
  pair). The 20-digit → 20-char → mask-middle length match is the
  cleanest structural fit found.
- **No shortcut exists (088):** the pubkey is a generic full-order
  point; BSGS/kangaroo stay blocked until ≥~176 bits of contiguous
  scalar constraint are derived. Rainbow-table/BSGS hints therefore
  cannot be executed as literal instructions today; they are either
  metaphor, misdirection, or apply to a step we have not reached.
- **Author behaviour (085/086/089):** two dense hint bursts reacting
  to solver theories, escalating specificity, latest hint falsifiable.
  That is metered, solvable-puzzle behaviour — but timing alone
  cannot prove solvability, and "really close" remarks are
  unaccompanied assertions with no disclosed method (083/090).
  Community surface is thin (084): one verified video, a gated
  75-member alliance chat, X replies; no public close-call method
  to mine.
- **Prize:** 0.02 BTC per the original post; wallet history (087)
  shows a deliberate trim to just above 0.02 BTC and a lone
  single key — the prize is real and still there, and leaks nothing
  usable.

## The three options

### Option A — Next grind (another agent batch / bigger enumeration)

- **Cost:** one more 10-agent batch plus CI time (batch 08's sweep
  alone was ~12 minutes of CI and had to be removed from the push
  workflow), plus owner review/integration time. Broadening beyond
  pre-registered families costs more and verifies less.
- **What it would have to be to be rational:** not "more of the
  same". The plausible families are already exhausted at their
  stated enumerations. A grind only makes sense as a *bounded,
  pre-registered* enumeration of a newly specified mechanism —
  e.g. a full cross-product of grey-map variants (source string ×
  indexing base × digit-vs-pair × order rule × case/0 handling ×
  mirror on/off) with a hard candidate cap declared before running.
  Even that cross-product is large, and each axis multiplies it;
  without knowing which axes are real, most checks test mechanisms
  nobody believes.
- **Expected value:** prize 0.02 BTC. EV per batch = P(solve) ×
  0.02 BTC, before costs. Sensitivity (judgement, not measured):
  P = 1% → 0.0002 BTC; P = 5% → 0.001 BTC; P = 10% → 0.002 BTC.
  After 259,274 exhausted candidates and a proven-impossible
  literal reading, an *undirected* batch's P is at the low end of
  that range or below; a *mechanism-targeted* batch could justify
  the middle only if the mechanism is specified first. The grind
  also has negative information value if run unregistered: a miss
  would not tell us which assumption failed.
- **Verdict on A alone:** negative-to-marginal EV as the next step.
  It becomes the right step *after* Option C narrows the mechanism.

### Option B — Stop (park the programme)

- **Cost:** ~zero. One integration commit recording the parked
  state; repo, oracle and findings remain for reopening.
- **Expected value:** forfeits the 0.02 BTC unless reopened, but
  also stops spending agent/CI/owner time at the current low
  marginal P(solve). Nothing decays: the prize has sat since
  2024-12-21, the author confirmed in 2026-02-13 "The Bitcoin is
  still there", and the archive is complete enough to resume cold.
- **Reopen triggers (any one):** (1) author answers a mechanism
  question (Option C); (2) a new author hint that is falsifiable
  like the grey-map one; (3) a public close-call method disclosure
  from the alliance/YouTube/X surface; (4) prize materially
  increases. Absent a trigger, stopping is not giving up — it is
  refusing to pay enumeration prices for an identification problem.
- **Verdict on B alone:** correct default if C is refused or
  ignored; wasteful if C has not been tried, because C is nearly
  free.

### Option C — Ask the author (grey-map disambiguation)

- **Cost:** one short message and the wait. No agents, no CI.
  Social cost is low: the author actively replies to solvers,
  escalates hints in response to theories (089), and volunteered
  the grey-map correction unprompted on 2026-12-11.
- **Expected value:** highest of the three. A single yes/no on the
  right axis halves (or better) the mechanism cross-product; two
  or three answers can collapse it from "unbounded interpretation
  space" to "one pre-registerable enumeration with a cap". Even a
  refusal or a riddle is information: it reprices P(solve) for
  Option A downward and makes Option B clearly correct. The main
  risk is asking so many questions that the author answers none —
  hence a short primary message (≤5 questions, multiple-choice)
  with the full list held in reserve.
- **Verdict on C:** do this first.

## Exact questions to ask the author

Ask in this order; stop at the first five in the actual message.
Each is phrased so a one-word answer is usable. Do not ask for the
key, any part of it, or a worked example with real characters.

**Primary message (copy-paste ready):**

> Thank you for the grey-map hint — it corrected something I had
> wrong. So I apply the map the way you mean it, could you confirm
> five small things? (1) The characters I take: are they taken from
> the grid letters, from the text of the original post, or from
> somewhere else? (2) Is each grey number one digit, or are they
> read in pairs? (3) Does the first grey number point at the first
> character (counting from 1), or is counting from 0? (4) Do I
> take the characters in the order the grey numbers appear, or
> sort by the grey numbers? (5) What I get at the end: is it the
> WIF itself, or something I still have to transform (hash /
> rainbow table / mirror) to reach the WIF?

**Reserve questions (only if he engages; one or two per reply):**

6. How many characters does the map produce in total — and is that
   the full length of the thing it produces, or only the middle
   part (the part between the two `9vw04` copies in your example)?
7. Can the same character be taken twice, or is each position used
   at most once? If a grey number is larger than the source, do I
   wrap around / take modulo, or does that never happen?
8. The grid is uppercase but `9vw04` has lowercase `v,w`: does the
   map output get lowercased, is case decided some other way, or
   is the output not letters at that stage?
9. You said the `0` appears "as is" in the WIF, but WIF's alphabet
   has no `0`: is that one of the "technically not correct"
   statements, or does the `0` become a different character (e.g.
   `O`) in the final WIF?
10. Where do the mirror and the rainbow table apply — before the
    map, after the map, or are they describing the map itself?
    Same question for the fixed-interval skip cipher: is that the
    map, or a separate step?
11. Is the Daniel Shanks / baby-step giant-step hint a literal
    step a solver must run, or a pointer to "overlooking the
    obvious"? If literal, roughly how large is the interval it
    searches?
12. When you said someone was "so so close" (2026-12-09), was
    their mistake the grey numbers' role — the thing you corrected
    on 2026-12-11 — or something else?

Questions 1–5 disambiguate the mechanism's axes (source, digit vs
pair, indexing base, order rule, output type). Questions 6–8 pin
length/reuse/case so an enumeration can be pre-registered with an
exact candidate count. Questions 9–11 resolve which other hints are
literal steps vs devices, which decides whether any post-map
transform belongs in the enumeration. Question 12 tests the
batch-09 near-miss hypothesis directly.

## Verdict

**Recommended: Option C now, Option B as the standing default,
Option A only after C succeeds.** Send the five-question message,
park the grind while waiting, and pre-commit to the decision rule:
if the author answers ≥2 of questions 1–5, run exactly one bounded,
pre-registered batch enumerating the narrowed mechanism (cap
declared in advance, counts/hits only in CI, law 3 stop on any
hit); if he declines, riddles, or does not reply within a
reasonable window, stop under Option B with the four reopen
triggers above. Rationale: batch 08 proved we can check candidates
cheaply and batch 09 proved we do not know which candidates to
check; the author is the only source who can close that gap, he
has shown he will correct a wrong mechanism when he sees one, and
asking costs almost nothing against a 0.02 BTC prize. Grinding
first would spend the most to learn the least; stopping without
asking would abandon the cheapest information available.

## Next step

Owner decision on this pack. If approved: owner (or parent agent
on owner's word) sends the primary five-question message above;
no agent batch is launched until a reply arrives or a reopen
trigger fires. Candidates checked: 0. Hits: 0. NOT SOLVED.
