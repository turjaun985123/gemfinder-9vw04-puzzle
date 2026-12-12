# Agent 383 — Breakdown-derived clarification question templates (conditional only)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Counts only.
**No contact made, and none authorised by this file.** No commit
from this seat. This file is the only file written by this seat.

Sources read for this seat, by assignment: Batch 31 README and
Batch 35 README. Nothing else is relied on.

## 0. Governing state

- Batch 31: **INTAKE-NOT-LANDED** (LR = 1, schedule fact). The
  breakdown post was not in the public index in any lane checked;
  aggregator lag and unindexed-reply legs were left open. A
  schedule, a snippet, or an expectation of a breakdown is not
  breakdown content.
- Batch 35: **HINT-NULL-AS-ENUMERATED**. Every formalised hint
  contradiction was priced with no separation and no fragment
  yield; theme LR = 1 throughout; no lane was authorised by that
  batch. Closed Batch 35 classes are therefore **non-triggers**
  for every template below: a template may not be used to
  re-ask a closed class in new wording.
- Consequence: every template in this file is **dormant and
  conditional**. It becomes a candidate question only if a
  breakdown actually lands, is taken in verbatim, and itself
  names the parameter ambiguously (§2–§3). Until then there is
  nothing to ask, and asking anyway would be soliciting new
  parameters, not clarifying a breakdown.

## 1. Scope: four named parameters, no others

Templates are keyed to exactly **4** named ambiguous parameters:

| # | Parameter | What it denotes (abstractly, pre-landing) |
|---|-----------|--------------------------------------------|
| 1 | **axis** | The axis/dimension along or about which an operation named in the breakdown is applied. |
| 2 | **pool** | The set from which elements named in the breakdown are drawn or counted, including its membership boundary. |
| 3 | **order** | The sequence, direction, or precedence in which elements or steps named in the breakdown are taken. |
| 4 | **output type** | The type/form of result the breakdown says is produced. |

Hard scope rules:

- **No fifth parameter.** If a landed breakdown is ambiguous
  about anything else, that is out of scope for this file and
  needs its own seat and its own approval; it may not be
  smuggled into one of the 4 templates above.
- **Absence is not ambiguity.** If the breakdown does not name
  a parameter at all, no template fires for it (§3). Asking
  about an unnamed parameter would be fishing for new
  information, not clarification.
- **Placeholders are filled only from the landed breakdown.**
  Every `[reading A]` / `[reading B]` / `[verbatim phrase]`
  slot must be filled from the breakdown's own words, quoted
  or directly paraphrased and marked as paraphrase. No value
  may be imported from prior batches, prior hypotheses, or
  closed Batch 35 classes. If a slot cannot be filled from the
  landed text alone, the template does not fire.
- **One parameter per question.** Templates are never merged
  into a compound question; a merged answer could not be
  attributed to a single parameter.
- **Non-leading form.** Each template offers the readings the
  breakdown itself leaves open, plus an explicit "different /
  neither" exit. No template asks for confirmation of a
  preferred reading, and none asks what the solution is.

## 2. Global trigger gates (all 5 required)

A template may be *proposed* (never sent by this seat) only
when **all 5** gates hold:

| Gate | Condition |
|------|-----------|
| G1 Landed | The breakdown has actually landed and been taken in verbatim through intake. INTAKE-NOT-LANDED, a schedule fact, an aggregator snippet, or an unindexed-reply rumour fails this gate. |
| G2 Locatable | The ambiguous parameter is named in a specific, quotable phrase of the landed text. |
| G3 Material | At least 2 readings are consistent with the landed text **and** they lead to different downstream counts, actions, or verdicts. If all readings converge, the ambiguity is immaterial and no question is warranted. |
| G4 Unresolvable internally | The ambiguity cannot be settled from the landed text itself, its internal consistency, or already-closed results, without adding a new assumption. |
| G5 Separate approval | Contact, and the exact final wording, are separately and explicitly approved by the user. This file grants no such approval, and no template here is pre-approved for sending. |

Failure of any 1 gate = template stays dormant. In the
current state G1 fails, so **0 of 8 templates are live**.

## 3. Per-parameter classification and trigger conditions

On landing, each of the 4 parameters is classified exactly
once, from the landed text only:

| State | Meaning | Template fires? |
|-------|---------|-----------------|
| ABSENT | Parameter not named in the breakdown. | No |
| CLEAR | Named, with exactly 1 reading consistent with the text. | No |
| AMBIGUOUS-IMMATERIAL | ≥2 readings, all converging downstream (G3 fails). | No |
| AMBIGUOUS-MATERIAL | Named, ≥2 readings, materially different downstream (G3 holds), not internally resolvable (G4 holds). | Yes — underspecified variant |
| CONTRADICTORY-MATERIAL | Two passages of the breakdown indicate incompatible values for the parameter, materially different downstream, not internally resolvable. | Yes — contradictory variant |

Parameter-specific trigger notes (in addition to G1–G5):

1. **axis** — Fires only if the breakdown names an axis (or an
   operation that cannot be stated without one) but leaves
   which axis, or its reference frame/direction, open between
   ≥2 text-consistent readings; or two passages indicate
   incompatible axes. Does not fire if the axis is merely
   implied by a prior hypothesis of ours.
2. **pool** — Fires only if the breakdown names a pool but its
   membership boundary (what is in, what is out) is open
   between ≥2 text-consistent readings, or two passages give
   incompatible boundaries. Does not fire to ask for a pool
   size the breakdown never purports to give.
3. **order** — Fires only if the breakdown names an ordering
   but its direction, starting point, or step precedence is
   open between ≥2 text-consistent readings, or two passages
   give incompatible orders. Does not fire if the order is
   presentational only and downstream counts are unchanged
   (that is AMBIGUOUS-IMMATERIAL).
4. **output type** — Fires only if the breakdown describes a
   result but its type/form is open between ≥2 text-consistent
   readings that would be routed differently downstream, or
   two passages indicate incompatible types. Does not fire to
   ask whether the output is "the answer" in general terms;
   the readings must be the breakdown's own.

Selection discipline if more than 1 parameter fires: propose
at most 1 question per fired parameter (maximum 4), ordered
by materiality (largest downstream divergence first), each
still subject to G5 individually. Firing is permission to
*propose*, never an obligation to ask all of them.

## 4. Templates (8 = 4 parameters × 2 variants)

Placeholders: `[verbatim phrase]` = exact quote from the
landed breakdown; `[reading A]` / `[reading B]` = the
text-consistent readings, in the breakdown's own terms.

### 4.1 axis

- **Underspecified:** "In '[verbatim phrase]', which axis is
  meant: [reading A] or [reading B], or a different axis? If a
  different one, how is it defined?"
- **Contradictory:** "'[verbatim phrase 1]' seems to indicate
  [reading A] for the axis, while '[verbatim phrase 2]' seems
  to indicate [reading B]. Which is intended, or how do the
  two fit together?"

### 4.2 pool

- **Underspecified:** "In '[verbatim phrase]', what exactly is
  in the pool: [reading A] or [reading B], or a different set?
  If a different set, what is its membership rule?"
- **Contradictory:** "'[verbatim phrase 1]' seems to put
  [reading A] in the pool, while '[verbatim phrase 2]' seems
  to put [reading B] in it. Which boundary is intended, or how
  do the two fit together?"

### 4.3 order

- **Underspecified:** "In '[verbatim phrase]', in what order
  are these taken: [reading A] or [reading B], or a different
  order? If a different order, what determines it?"
- **Contradictory:** "'[verbatim phrase 1]' seems to give the
  order as [reading A], while '[verbatim phrase 2]' seems to
  give it as [reading B]. Which is intended, or how do the two
  fit together?"

### 4.4 output type

- **Underspecified:** "In '[verbatim phrase]', what type of
  output is produced: [reading A] or [reading B], or a
  different type? If a different type, how would you describe
  it?"
- **Contradictory:** "'[verbatim phrase 1]' seems to describe
  the output as [reading A], while '[verbatim phrase 2]' seems
  to describe it as [reading B]. Which is intended, or how do
  the two fit together?"

Wording constraints on any filled template: quote accurately;
do not add examples drawn from our own candidates or counts;
do not mention prior batches, closed classes, or this
programme's internal weights; do not append a follow-up
question. A filled template that needs any of those to make
sense has failed G2/G4 and stays dormant.

## 5. Answer routing (if a question is ever approved and answered)

- An answer counts as a **sourced parameter** only if it
  explicitly selects or defines a value for the named
  parameter. A thematic, joking, or non-committal reply is
  LR = 1 (Batch 31 / Batch 35 discipline) and resolves
  nothing.
- Record any answer verbatim against the parameter it
  addresses; reclassify that parameter (§3) from the answer
  text alone. An answer about one parameter never reclassifies
  another.
- A resolved parameter authorises nothing by itself: no lane,
  search, or re-run of a closed class starts without its own
  pre-registration and approval. In particular, an answer may
  not be used to resurrect a Batch 35 closed class unless the
  breakdown itself named that parameter and the answer
  supplies the missing sourced value.
- No follow-up template is authorised by an answer. A further
  clarification needs a fresh G1–G5 evaluation and fresh G5
  approval.
- No answer, or no approval, leaves the state exactly as it
  is: INTAKE-NOT-LANDED discipline for unlanded material,
  HINT-NULL-AS-ENUMERATED for the closed classes, counts
  unchanged.

## 6. Counts

- Parameters in scope: **4** (axis, pool, order, output type).
- Templates: **8** (2 variants per parameter).
- Global trigger gates: **5** (G1–G5), all required.
- Templates live in the current state: **0** (G1 fails;
  INTAKE-NOT-LANDED).
- Contact made: **0**. Contact authorised by this file: **0**.
- **Candidates checked: 0. Hits: 0. NOT SOLVED.**
