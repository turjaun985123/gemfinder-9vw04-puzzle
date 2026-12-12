# Agent 381 — Worked mini-example ask refresh

Status: NOT SOLVED. **Candidates checked: 0. Hits: 0.**
Prepare only: **no author contact, nothing sent.** Desk analysis
only; no local run, no script, no commit from this seat. This seat
writes only this file. Sending either draft below requires explicit
owner approval first (approval-gated pack, per seat 302 Next §3).

Sources read: `experiments/batch-31/README.md`,
`experiments/batch-31/agent-302.md`,
`experiments/batch-35/README.md`,
`experiments/batch-20/agent-195.md`,
`experiments/batch-20/agent-198.md`.

## 0. Why refresh, and what changed since seats 195/198

Seat 195 §4 named the one reviving author answer: a worked
mini-example on dummy material, because one example pins pool,
semantics, source order, and encoding simultaneously, which no
yes/no parameter question does. Seat 198 §3 turned that into a
three-question message (mini-example + output type/length/alphabet
+ token provenance) with an output-only fallback. That design
stands; this seat narrows and re-arms it against two later facts:

- **Batch 31 (seats 301–310):** the promised breakdown post had
  **not landed** in the public index at batch close
  (`INTAKE-NOT-LANDED`, a schedule fact, LR = 1). Seat 302 froze the
  classification taxonomy before any breakdown content: six primary
  classes by subject (`OP`/`RK`/`TH`/`TL`/`TG`/`GS`), an orthogonal
  actionability grade (A/B/C), quote-or-theme as the upgrade rule,
  repeats deduped to zero new evidence, and theme/closeness material
  at **LR = 1**. Two clauses matter directly for this ask: a worked
  example on toy data is `OP` **only for the slots it actually pins
  down, listed one by one** (302 §3), and clarification questions
  route to Batch 39's approval-gated pack — this file.
- **Batch 35 (seats 341–350):** verdict
  **HINT-NULL-AS-ENUMERATED** — every hint contradiction formalised
  into priced classes, no separation from controls, no fragment
  yield, theme LR = 1 throughout, model weights unchanged, no lane
  authorised. Nothing in batches 31–35 supplied a sourced parameter
  (no skip interval, no pool, no output shape), so the binding
  constraint seat 198 identified — mechanism identification, not
  checking capacity — is unchanged, and the mini-example remains
  the highest-information ask available.

**Refresh decisions vs seat 198 §3:**

1. **Drop the token-provenance question from this message.** It was
   question 3 of 3; seat 198 itself warned that precise multi-part
   questions get answered around, not through. Two asks (example,
   output shape) that jointly specify the mechanism beat three asks
   competing for one reply. Token provenance becomes a reserve
   question, one per reply, only if the author engages.
2. **Short variant is now the primary send; long variant is the
   scaffold.** Seat 198's main message was the long form and its
   fallback was output-only. Reversed here: the short form carries
   *both* asks at low construction burden, which suits an episodic
   replier; the long form is held for the case where the author
   engages but is unsure what format would help — it is a fill-in
   template, not a second cold message.
3. **Pre-commit the scoring under seat 302's taxonomy** (§4 below),
   so any reply is classified by quoted slots, not by warmth, and a
   theme/refusal/silence outcome is priced in advance at LR = 1
   rather than rationalised afterwards.

## 1. Short variant (primary; copy-paste ready, draft only)

> Thank you for the grey-map hint — I've been trying to apply the
> map the way you mean it, and I want to check I'm using it right
> without asking for anything from the real puzzle.
>
> Could you show the map working once on a tiny made-up example —
> a fake grid and a few fake grey numbers, nothing from the real
> one — so I can see which characters get taken, and in what
> order? And for the real map, roughly how many characters does it
> produce, what kind are they (lowercase, digits, mixed?), and is
> that the WIF itself, part of the WIF, or something that still has
> to be hashed or searched to reach the WIF?
>
> Even just one of those would help a lot. Thanks either way for
> the puzzle.

Design notes: both asks in two sentences; "nothing from the real
one" and "even just one" lower the refusal surface; the output
question offers the three endpoint options (WIF itself / part of
the WIF / hashed-or-searched) so a one-line reply can still fill
the endpoint slot. No token question, no mirror/rainbow/Shanks
questions, no contradiction is put to the author.

## 2. Long variant (scaffold if the author engages; draft only)

Send only if the author replies willingly but vaguely, or asks what
would help. It is a template to fill in, not a questionnaire.

> Thanks for replying. The thing I can't tell from the hint alone
> is the exact taking rule — which pool of characters the grey
> numbers point into, and what each number does. A dummy example
> would settle it without touching the real puzzle. If it's easier,
> here's the shape that would help, with completely made-up values:
>
> - Fake grid (a few rows is plenty):
> - Fake grey numbers, in order:
> - Characters taken, step by step, in the order taken:
> - Final string the map produces from that example:
> - After that: nothing more / it gets hashed / it gets searched
>   (delete as appropriate)
>
> Three to five grey numbers is enough — I only need to see the
> rule move, not a full-size run. And one line about the real map
> would help just as much: roughly how many characters it produces,
> what kind they are (lowercase only, digits, mixed case, the WIF
> alphabet?), and whether that output is the WIF itself, part of
> the WIF, or an input to a hash or a search.
>
> Please don't use any real characters, numbers, or fragments —
> invented ones are exactly what I need. If you'd rather not, no
> hard feelings; the output line alone would still help.

Design notes: the five template fields are chosen so a filled
example pins, by construction, the slots seat 302 lists — pool/
source, digit-vs-pair granularity, indexing base, order rule, and
endpoint (the "after that" field) — without naming any of them as
questions. "Three to five grey numbers" caps the construction
burden and signals that a partial, small example is wanted, not a
second puzzle. The explicit "don't use any real characters" line
protects the author from accidentally leaking material and removes
the most legitimate reason to refuse.

## 3. Why this is not asking for the solution

Stated honestly, including the part that cuts against us:

- **No key material is requested.** Both drafts ask for invented
  grid, invented grey numbers, and the characters those invented
  inputs produce. No real character, fragment, length-of-secret, or
  key-derived value is asked for; the long variant explicitly asks
  the author *not* to use real material. Nothing in a compliant
  reply can be checked against the prize, ground, or spent.
- **What is requested is the specification, not the answer.** The
  programme's null record (960-combo cross-product exhausted, scan
  semantics dead as enumerated, batch 35 hint-null-as-enumerated)
  shows the open variable is which rule the grey sentence names.
  A dummy example discloses the rule the way a worked example in a
  textbook discloses a method: the solver still has to apply it to
  the real grid, resolve every remaining slot the example does not
  pin, and reach the endpoint. That is a large hint, and this file
  does not pretend otherwise.
- **Because it is a large hint, refusal is legitimate and priced
  in advance.** If the author considers the taking rule itself to
  be the puzzle, declining protects the puzzle exactly as designed.
  Under §4, refusal/silence/theme is recorded at LR = 1 as a
  schedule-and-engagement fact; it is **not** evidence for the
  flawed/improvised model on its own, and it must not be quoted as
  such. Seat 198's stronger reading ("refusal of a dummy example
  is itself the datum") is deliberately softened here: batch 31
  showed non-landing is this author's default cadence, so
  non-answer separates almost nothing.
- **The output-shape half asks for even less.** Type, approximate
  length, and alphabet of the map's output disclose the shape of
  the endpoint, not its contents — comparable to being told a
  crossword answer's length and whether it is one word. It is
  included in both variants so the author can help at the lower
  disclosure level if the example is a step too far.

## 4. What each possible answer unlocks (pre-committed)

Scoring follows seat 302 verbatim: classify each statement by
subject, grade A/B/C by quoted content alone, `OP` only for slots
actually pinned, repeats deduped, theme LR = 1. "Unlocks" always
means at most **one bounded, pre-registered follow-up** sized to
the mechanism, with matched controls — never an open sweep, and
never a re-run of an enumerated-dead cell under a new label.

| Answer | Class / grade (302) | What it unlocks |
|---|---|---|
| Coherent dummy example, step-by-step takes shown | `GS-PARAM` / A for each slot the example pins (pool, granularity, base, order, semantics); endpoint slot only if the "after that" field or final string pins it | The exact instantiation becomes pre-registrable: one bounded batch applying the demonstrated rule to the real material, controls identical pipeline. Slots the example does not pin stay open and are listed, not assumed. This is seat 195's reviving answer. |
| Example given, but only inputs → final string (no steps) | `GS-PARAM` / B (A only if the rule is uniquely reconstructible from the pair, quoted) | Narrows semantics to rules consistent with the input/output pair; one bounded batch over that named, finite rule set. If many rules fit, it is a constraint, not a mechanism — do not enumerate the residue. |
| Example incoherent, or contradicts the grey-map sentence / itself | `GS-SEM` / B at best; contradiction recorded verbatim | Strengthens flawed-but-fixed intent; the stated rule cannot be the whole story. At most one clarifying reserve question. Do not enumerate an incoherent spec. |
| Output = WIF itself, ~51/52 chars, WIF (Base58) alphabet | `OP-PARAM` (endpoint + length + alphabet slots) / A | Endpoint is exact and literal: extraction target is a WIF-shaped string. One bounded batch over grey semantics scored on WIF-shaped, case-resolved output vs controls; token/mask statements stop being priced as literal constraints. |
| Output = part of the WIF, length ≥ 36 | `OP-PARAM` / A | Fragment-plus-search is real at the length where interior-placement meet-in-the-middle is cheap (seat 190 pricing via 195/198): census declared extracts of that length first (counts only), owner-PC search only on a non-empty census. |
| Output = part of the WIF, length 29–35 | `OP-PARAM` / A, cost-gated | Same fragment lane, but only after re-pricing at the stated length; do not round the length up to the cheap regime. |
| Output = part of the WIF, length ≤ 20 | `OP-PARAM` / B | Arithmetically dead as a search finisher at that length (195/198); recorded as a constraint that kills fragment-completion readings, not as a lane. The remaining unknown (what completes it) becomes the reserve question. |
| Output = ~20-char or 36-char string, hashed to reach the WIF | `OP-PARAM` / A | Preimage/frame model confirmed in shape: mask-frame readings revive **only** in their exact stated form; one bounded batch on frame completion, head rule as the named remaining unknown. Alphabet answer simultaneously resolves the `0`/lowercase-vs-Base58 contradiction class (batch 35, seat 342) for the frame. |
| Output = something searched, interval/range named | `OP-PARAM` / A only with width and containment quoted; otherwise `TH` / C | Audit stated width against the pre-registered run/refuse bounds before any run. No interval, no run — algorithm names without inputs stay theme (302 §3). |
| Alphabet only (e.g. "lowercase and digits") | `OP-PARAM` / B | Kills every extraction lane whose output alphabet mismatches, and settles which side of the batch-35 contradiction partition the output lives on. Constraint only; no batch without a second slot. |
| Length only, or type only | `OP-PARAM` / B | Narrows one named axis (length rule or endpoint). Ledger update, capped weight movement once, per seat 303's routing. |
| Partial: one ask answered usefully, other ignored | Grade the answered half as above; silence on the other half is ungraded | Act on the answered axis only. The unanswered half may be re-asked once, as the single permitted follow-up, in the other variant's wording. |
| Theme reply: closeness, imagery, recap, "you're close", algorithm name without inputs | `TH` / C, LR = 1 | Nothing. Recorded, deduped against the hint ledger, weights carry verbatim. Counts toward parking, never toward a grind. |
| Explicit refusal | `TH` / C, LR = 1 (engagement fact) | Nothing unlocked, nothing inferred about construction quality (§3). Park with reopen triggers; do not re-ask in new wording. |
| Silence | Ungraded; schedule fact (batch 31 precedent) | At most one follow-up after a reasonable window, then park. Silence is this author's default state and separates no models. |
| Answer contradicts known facts (e.g. an impossible literal) | Recorded verbatim; not a spec | Do not enumerate the impossible literal. At most one polite reserve question naming the contradiction; then park. |

Two cross-cutting rules: (1) a grade-A row outweighs any number of
grade-C rows, and zero grade-A rows is a clean result, not a
near-miss (302 §7); (2) any reply that repeats prior hint material
is `REPEAT`, counted zero new times, however warmly worded.

## 5. Send protocol (for the owner, if approved)

1. Owner approval is required before anything is sent; this seat
   sends nothing and contacts nobody.
2. Send the **short variant once**. Hold the long variant unless
   the author engages vaguely or asks what would help.
3. At most **one** follow-up total (long variant, or the unanswered
   half re-asked once), after a reasonable window; then stop.
   Repeated nudging buys nothing against this author's cadence.
4. Reserve questions (token provenance, mirror, rainbow/Shanks
   multiple-choice, grid process) stay in reserve, one per reply,
   only while the author is actively engaged — never bundled into
   this message.
5. Score any reply through §4 and seat 302's taxonomy before any
   follow-up work is sized; a usable answer launches exactly one
   bounded, pre-registered batch/lane, a theme/refusal/silence
   outcome parks the programme with its reopen triggers.

## Verdict

Refreshed ask: two questions instead of seat 198's three, short
variant primary, long variant as an engagement scaffold with a
five-field dummy-example template, scoring pre-committed under
seat 302's taxonomy, and refusal/silence priced at LR = 1 in
advance. The mini-example remains the one author answer that
specifies pool, semantics, order, and (with the output half)
endpoint in a single act, while requesting zero key material; the
output type/length/alphabet half is the lower-disclosure fallback
that still collapses the fragment-vs-preimage fork. Batches 31 and
35 changed the pricing of non-answers, not the value of an answer.
Candidates checked: **0**. Hits: **0**. NOT SOLVED.

## Next

1. Owner: approve, amend, or decline sending the short variant.
   Declining is recorded as declined, not left pending.
2. If sent and answered: classify under seat 302, route by §4,
   size at most one bounded follow-up.
3. If sent and unanswered/refused/theme: park with reopen
   triggers; no further wording variants of this ask.
