# Agent 198 — Owner decision pack v2 (Round 2 synthesis)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Draft only: nobody was contacted. No local run, no shared file edited.
This seat writes only this file.

Sources: agent-100 (decision pack v1); batch READMEs 11–19;
agents 154/160 (mirror), 170 (rainbow), 180 (Shanks) question packs;
185 (community), 186 (author model v2), 187 (solvability audit),
188 (grid generation, P5 questions), 189 (key-generation routes),
190 (fragmentation-tax correction), 159 (missing mirror image).

## 1. What changed since decision pack v1

Agent-100 recommended: ask the author first, park as default, grind
only after the mechanism is narrowed. The owner instead ordered
another 100 agents. That round is now effectively spent (190/200
before this synthesis batch, hits 0 throughout), so v2 prices the
options with what those seats actually bought:

- **Grey-map cross-product and scan semantics exhausted as declared**
  (batches 11–13: 960 combos exactly once, then scan/selection lanes;
  hits 0, no control-beating extraction). Mask-middle preimage demoted
  to weak (batch 14 / agent-140). Digit generator not identified and,
  per agent-150, identifying it would not recover key bits anyway.
- **Three theme mechanisms demoted on pre-registered all-zero rules:**
  mirror → imagery-only (160), rainbow → vocabulary-only (170),
  Shanks → pointer-only (180). Each demotion is a label decision, not
  a proof of absence (190 §3), but none earns further variant seats
  absent its stated revival condition.
- **Community surface: nothing new** (185). No public close-call
  method, prize verified intact and unsolved (0.0202076 BTC, unmoved
  since 2024-11-28), public chronicles stale — our archive is ahead
  of them. Agent-100's reopen trigger (3) has not fired.
- **Author model v2** (186): episodic, reactive, retention-optimised
  hinting; precise questions have never received the parameter asked
  for; ~15/28 hint rows unfalsifiable, the one operational hint
  (grey map, 2026-12-11) was unsolicited. Judgement weights: fixed
  but flawed/underspecified construction ~50%, no fixed solution
  ~30%, expert metering a verified puzzle ~20%.
- **Solvability** (187): no unconditional by-hand pipeline exists;
  the single blank step is the extraction rule (pool, per-digit
  semantics, output encoding). Two coherent models remain —
  brainwallet-origin frame+hash, and known-WIF retrofit — plus the
  null. Search finishes (BSGS/rainbow) cannot even start: no
  interval, no target hash.
- **Key generation** (189): key-first random single WIF (2021 savings
  wallet repurposed in 2024) best fits; puzzle-first structured
  brainwallet is the live second. The fork is decidable by one author
  answer: did `9vw04` predate the grid, or come from the key?
- **Grid generation** (188): two programmatic stages, colour =
  f(letter class) exactly, columns are a wrap artefact, pixel channel
  closed. Process prior: extraction, if it exists, is probably simple
  code over stream order and class membership — the simple versions
  are exactly what batches 11–14 enumerated and missed.
- **One wrong kill corrected** (190): interior 36-char WIF fragments
  were wrongly gated as prefix-only. At centred placement the
  meet-in-the-middle cost is ~2^23.556 group ops with no
  attainability gate beyond Base58-cleanliness. This reopens one
  bounded, decisive lane (§2C) — the only genuinely new search
  surface Round 2 produced. 20-char fragments and the token remain
  infeasible; no extraction null is overturned.
- **Two integrity gaps remain open:** the 2026-12-11 mirror image was
  never archived, so seat 159's pixel diff is `NOT_RUN` and
  "identical blocks" is transcription-level only (159, batch-16
  README); and the harness silently counts an x-match without parity
  as hits 0, with no `RELATION_HIT` counter (179 via 190 §3). Neither
  invalidates past nulls; both are cheap to close and one is a
  prerequisite for §2C.

Net: the binding constraint is unchanged from v1 — mechanism
identification, not checking capacity — but the option set is now
sharper: one cheap decisive search lane exists, two cheap integrity
fixes are owed, and the author question can be made much harder to
deflect than v1's five questions.

## 2. Options

Costs are judgement ranges in owner/coordinator/agent/CI time, not
measurements. "Information gain" is what the option settles even on
a null/refusal, which is the outcome to plan for.

### A. Ask the author (one consolidated message, §3)

- **Cost:** ~zero compute; one short message from the owner and the
  wait. Social cost low: the author replies to solvers, escalates
  hints in response to theories, and volunteered the grey-map
  correction unprompted (186 §1.1).
- **Expected information gain:** highest of any option per unit cost.
  The message is designed so that (i) a worked dummy example tests
  whether a fixed mechanism exists at all (separating 186's models
  A/B from C) and specifies pool/base/order in one act, while asking
  for zero key material — refusal cannot hide behind "wouldn't be
  much of a puzzle"; (ii) output type/length/alphabet collapses the
  fragment-vs-preimage fork that decides whether hashing or search
  is even eligible (187 §5, 186 §6.2); (iii) the token fork separates
  key-first retrofit from puzzle-first brainwallet (189 §5.1).
  Even a deflection is information: it reprices the author models
  and makes parking clearly correct.
- **Realistic odds (186 §5):** conditional on a direct question,
  ~70% locus-confirmation/theme/refusal-with-closeness, ~20% a usable
  partial answer, ~10% a parameter. Plan for the 70%.
- **Trigger:** owner approval to send. No other prerequisite; it runs
  in parallel with B–E and should not wait for them. Send once;
  at most one fallback follow-up (§3), then stop chasing — silence
  is this author's default state (396- and 260-day gaps), so repeated
  nudging buys nothing.

### B. Park the programme

- **Cost:** ~zero. One integration commit recording the parked state;
  repo, oracle and findings remain resumable cold.
- **Expected information gain:** none directly — that is the point.
  It stops spending agent/CI/owner time at the current marginal
  P(solve), which 190 seats at hits 0 have driven low for undirected
  work. Nothing decays: the prize has sat since 2024-12-21 and was
  verified intact 2026-12-10 (185).
- **Trigger:** this is the standing default once the cheap closures
  (C–E) are done and A has been sent and answered-or-not within the
  pre-committed window (§4). **Reopen triggers (any one):**
  (1) author gives a parameter-bearing or example-bearing answer;
  (2) a new author hint that is operational/falsifiable like the
  grey-map sentence (186: ~15% of a hypothetical next unsolicited
  hint); (3) a public close-call method disclosure (185 triggers:
  chronicle absorbs a newer post, alliance chat opens, video
  transcript surfaces, prize moves on-chain); (4) seat-159 rerun
  finds a real asymmetry; (5) prize materially increases.
  Absent a trigger, parking is not giving up; it is refusing to pay
  enumeration prices for an identification problem (agent-100).

### C. Owner-PC union MITM after CI census (agent-190 lane)

- **Cost:** two stages. Stage 1 (CI census): one pre-registered
  script reusing batch-13/14 generators, cap 20,000 objects
  real+controls, counts only — a coordinator task, not a batch.
  Stage 2 (owner PC, never CI): only if the census returns F ≥ 1
  Base58-clean real 36-char extracts. At F=210, ~2^31.827 giant
  steps across placements p=2..9 with a ~0.5 GB shared table —
  hours in compiled code on the owner's PC (190 §2). Even F=20,000
  is ~2^38.4 total. Prerequisites: harness fix (E) and a synthetic
  union self-test at F scale before the real run (190 §2.5).
- **Expected information gain:** decisive in both directions for its
  declared scope. A hit solves the puzzle outright (chance hit
  negligible at union measure 8·F·2^45.113 ≪ 2^256). A null kills
  every censused extract as a scalar-zone 36-char WIF fragment at
  any placement p=2..9 — strictly stronger than agent-138's
  prefix-only null — and closes mask-frame claim 3 for the admitted
  middles. It says nothing about preimage forms or undeclared
  mechanisms, and a clean passer in the census is **not** signal
  (controls pass at the same ~2–6% rate; that is expected).
- **Honest prior:** low. No seat has produced a fragment known to be
  true, and extraction has never beaten controls. This lane is worth
  running because it is bounded, cheap, and decisive — not because
  success is likely. It is the one search Round 2 actually earned.
- **Trigger:** census first, unconditionally (it is cheap and its
  count F sizes stage 2). Stage 2 triggers on F ≥ 1 **and** E done
  **and** synthetic proof green. If F = 0, the lane closes for free
  and no PC time is spent.

### D. Archive the 2026-12-11 image + rerun seat 159

- **Cost:** owner/parent fetches the original image from status
  `2131392651085906022`, saves it as
  `sources/gemfinderofx-2026-12-11.png` (the sole unpaired record:
  27 `.md` vs 26 `.png`), adds Pillow to the workflow, reruns the
  already-written `tools/ci/check_159_mirror.py`. Minutes of owner
  time plus one CI run. (Batch-16 README states this action verbatim.)
- **Expected information gain:** closes the programme's only archival
  hole and converts "identical blocks" from transcription-level to
  pixel/cell-level. Outcomes: identity confirmed → mirror demotion
  rests on measurement, not a visual read; a single-cell asymmetry →
  the first new lead in the programme and a reopen trigger under B;
  scale/JPEG noise only → recorded as such, no reinterpretation.
  Low solve probability, but it is the cheapest untested claim in
  the repo, and green CI must not be read as "diffed, identical"
  until it runs (batch-16 README).
- **Trigger:** do regardless of A–C, before parking. If the image is
  no longer retrievable, record that fact in the repo and park the
  asymmetry hypothesis as untestable rather than killed.

### E. Harness `RELATION_HIT` fix (seat 179 flag)

- **Cost:** small code change in `tools/ci/harness.py`
  (`is_hit_scalar`/`scan_range`): an x-match without parity must
  print bare `RELATION_HIT` + count and exit 2, never silently count
  as hits 0; plus a synthetic CI test proving the path fires. One
  coordinator task, one CI run.
- **Expected information gain:** integrity, not coverage. It does not
  invalidate past nulls (negated-key probability is negligible in
  non-relation lanes, 190 §3), but "mirror lane searched, hits 0"
  currently carries exactly the reporting hole 179 named, and the
  MITM lane (C) must report relation collisions because a negated-key
  collision there **is** a solve and must not be discarded (190 §2.5).
- **Trigger:** before C stage 2 and before any future relation lane.
  No reason to defer: it is a prerequisite, not an experiment.

### F. Further agents (another batch / another 100)

- **Cost:** the most expensive option by far — 10 agents + CI +
  integration per batch, 100 agents for a full round, plus owner
  review — for work whose shape Round 2 has already mapped.
- **Expected information gain:** low and falling. Batches 11–19 show
  the pattern: each theme, given a full batch, demotes; each
  semantics family, given a cross-product, exhausts at hits 0 with
  no control separation. The one material discovery (190) came from
  red-teaming a pricing assumption, not from enumeration volume —
  and it produced a bounded lane (C), not a need for more seats.
  Undirected seats now mostly re-derive demotions or re-spend closed
  space under new labels; an unregistered miss does not even say
  which assumption failed (agent-100).
- **Trigger:** only on a §5 change-of-state. Then size the batch to
  the narrowed mechanism (likely one bounded, pre-registered batch
  with a declared cap), not another round 100 by default.

## 3. Recommended author message (copy-paste ready, draft only)

Merges 186's dummy mini-example ask, 189's token fork, and output
type/length/alphabet. Deliberately **not** included: the mirror
question (160: "what exactly is mirrored, and how?"), the rainbow
multiple-choice (170 §6), the Shanks multiple-choice (180 §6), the
grid-process questions (188 P5), and agent-100's reserve list. Those
are reserve items if he engages — one per reply — because asking
everything at once is how you get nothing (agent-100; 186 §1.1 shows
precise multi-part questions get answered around, not through).

> Thank you for the grey-map hint — it corrected something I had
> wrong, and I've been trying to apply the map the way you mean it.
> Could you help me check I'm using it right, without giving away
> anything from the real puzzle?
>
> 1. Could you show the map working on a tiny made-up example — a
> fake grid and fake grey numbers, nothing from the real one — just
> so I can see which characters get taken and in what order?
> 2. For the real map: roughly how many characters does it produce,
> what kind are they (lowercase, digits, mixed?), and is that the
> WIF itself, part of the WIF, or something that still has to be
> hashed or searched to reach the WIF?
> 3. Did `9vw04` exist before you made the grid, or did you take it
> from the key?
>
> Even answering just one of these would help a lot. Thanks either
> way for the puzzle.

**Fallback single question** — if the owner prefers to send only one
question, or as the single permitted follow-up if the message above
gets no reply: the output question, because it is the highest-value
ask that costs the author one short line (the mini-example is worth
more if answered, but asks him to construct something; as a lone
question, expected information favours the cheap one):

> One small question so I apply your grey-map hint correctly: what
> the map produces — roughly how many characters is it, what kind
> (lowercase / digits / mixed), and is it the WIF itself, part of
> the WIF, or something that still has to be hashed or searched to
> reach the WIF?

## 4. Pre-committed readings of every outcome

Fixed now, before any reply, so the answer cannot be rationalised
afterwards. "Launch" always means one bounded, pre-registered batch
or lane with a declared cap and M/G/N/shuffled controls — never an
open-ended grind.

| Outcome | Reading | Action |
|---|---|---|
| Coherent dummy example given | A fixed mechanism exists (186 models A/B; C largely dead); pool/base/order specified | Pre-register its exact instantiation; run one bounded batch. If it also implies output shape, fold in row below |
| Example given but incoherent / contradicts the grey-map sentence or itself | Flawed-but-fixed intent (model B) strengthened; mechanism as stated cannot be the whole story | One clarifying reserve question max; do not enumerate an incoherent spec; park if unresolved |
| Output = WIF itself, ~51/52 chars, Base58 alphabet | Known-WIF retrofit model (187 Model II, 189 R1) confirmed in shape; token/mask non-literal | Extraction target is now exact: one bounded batch over grey-map semantics scored on WIF-shaped, case-resolved output vs controls |
| Output = WIF fragment, length ≥36 | Fragment+search is real; 190 pricing applies (interior placement, no gate) | Census declared extracts of that length; owner-PC MITM per §2C. Length 29–35: same, at 190's corrected cost. Length ≤20: arithmetically dead as a BSGS finisher (190) — record as such, do not round up |
| Output = ~20 chars / 36-char frame, hashed to reach WIF | Brainwallet-origin model (187 Model I, 189 R4); token/mask literal; rainbow = hashing vocabulary | Mask-middle revives in its exact stated form only; one bounded batch on frame completion (head rule is the remaining unknown) |
| Output = something searched (interval/range named) | Shanks/rainbow literal after all; check width against the ≤2^90 run / >2^110 refuse rule (180) | Audit the stated width + containment before any run; no interval, no run |
| Token predates the grid | Puzzle-first (189 R4); grid encodes a designed secret | Weight frame/preimage lanes; token statements may be literal |
| Token taken from the key | Key-first retrofit (189 R1); each-char-twice is post-hoc selection | Weight WIF-shaped extraction; token/mask statements are loose talk, stop pricing them as constraints |
| Partial answer (one of the three, usable) | That axis collapses; others stay open | Act on the answered axis per rows above; reserve questions (160/170/180/188-P5/agent-100) one per reply if he stays engaged |
| Theme answer / GIF / "you're close" / closeness claim | The documented deflection pattern (186 §1.1); zero progress weight (185/186) | No new seats. Counts toward parking, not toward a grind |
| Answer contradicts known facts (e.g. `0` literally in the WIF) | Device or flawed intent (186 §3 immunisers); not a spec | Do not enumerate the impossible literal. At most one reserve question naming the contradiction politely; then park |
| Explicit refusal ("wouldn't be much of a puzzle") | He is protecting something or has nothing to give — indistinguishable, and both reprice undirected work down | Park under B with reopen triggers. Refusal of a *dummy* example is itself the datum 186 designed the ask to produce |
| Silence | Weak evidence only: silence is his default (186 §1). No model update worth acting on | One fallback follow-up (§3) after a reasonable window — suggest ~4 weeks, during which C/D/E proceed anyway — then park. No further chasing |

## 5. Is another 100 agents justified?

**No — not on current evidence, and not as the next step.**
Round 2 was ordered against agent-100's advice and it was not wasted:
it demoted three themes on pre-registered rules, exhausted the
grey-map cross-product, modelled the author, and produced one real
correction (190) with a bounded lane attached. But its own results
are the argument against Round 3: marginal seats now re-derive
demotions, re-spend closed enumerations, or formalise vocabulary.
The programme does not lack candidate-checking capacity or variant
ideas; it lacks one specified mechanism, and agents cannot vote that
into existence. Another 100 undirected seats would most plausibly
return hits 0 with better-organised negatives, at the highest cost
of any option here.

What would have to change to justify more agents — any **one** of:

1. **A parameter-bearing author answer** (example, output shape,
   interval, pool/rule) that narrows the mechanism to a
   pre-registerable enumeration with a declared cap. Then one
   bounded batch sized to that mechanism — not 100 by default.
2. **A control-beating extraction or census separation** under the
   standing four-control, Bonferroni-corrected rules (160/170/180),
   e.g. from the §2C census or a seat-159 asymmetry — a signal to
   follow, not a space to wander.
3. **A new operational author hint** (grey-map class: names an
   operation, kills a rival), or a public close-call method
   disclosure (185 triggers) — new information that changes what
   seats would test.
4. **A named, bounded mechanism nobody has enumerated**, stated
   exactly enough that a null refutes it — the 190 pattern
   (assumption audit → bounded lane), not another theme sweep.
5. **Prize materially increases**, repricing the EV of undirected
   work (agent-100 sensitivity: at 0.02 BTC, even P=5% per batch is
   0.001 BTC expected, before costs).

Until one of those fires, further agents are spending the most to
learn the least.

## 6. Recommendation and sequence

1. **Owner sends the §3 message** (or rules against asking — in
   which case B is the standing default and A is recorded as
   declined, not pending). Do not wait for an unsolicited hint as a
   strategy (186 §5).
2. **In parallel, close the cheap integrity items:** archive the
   2026-12-11 image and rerun seat 159 (D); land the harness
   `RELATION_HIT` fix (E). Neither needs a batch.
3. **Run the §2C CI census** (counts only, cap 20,000). On F ≥ 1 with
   E done and synthetic proof green, owner-PC union MITM over
   p=2..9; on F = 0, lane closes free.
4. **Read any author reply only through §4.** A usable answer
   launches exactly one bounded, pre-registered batch/lane; a
   deflection, refusal, or silence-after-fallback parks the
   programme under B with its five reopen triggers.
5. **No Round 3** unless a §5 condition fires.

Rationale in one line: ask the only source who can collapse the
mechanism space, run the one bounded search Round 2 actually
earned, fix the two integrity holes while waiting, and otherwise
park — because 190 seats have proven we can check candidates
cheaply and still do not know which candidates to check.

## Candidates checked / Hits / Verdict

Candidates checked: **0**. Hits: **0**. **NOT SOLVED.**
Decision pack v2: ask (A) + cheap closures (D, E) + bounded MITM
lane (C) in parallel, park (B) as the pre-committed default, further
agents (F) only on a §5 change-of-state. Another 100 agents is not
justified on current evidence.
