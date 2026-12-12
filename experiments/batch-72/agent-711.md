# Agent 711 — Purpose audit: breakdown-post preparation (Batch 72, ROSTER8)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Cumulative 600 agents at Batch 71 close (HEAD `fa37186`, CI
48938713753 GREEN per brief); Batch 72 in flight, its seats
uncounted until close. Weights K 6.4 / P 5.5 / N 88.1 verbatim,
LR = 1, Δ = 0 — no named trigger, no weight movement.
LEDGER/design only: reading/grep/counting/reasoning, no local
build/linter/test/grind, no lookup/oracle/gated execution, no
publication, no author contact, no shared-file edit, no commit.
This file is the seat's only write. Counts/hits only; no
candidate, fragment, scalar or key material.

Sources read: `agents/ROSTER8.md` header + Batch 72 section;
`experiments/batch-54/agent-538.md` (parameter slots and intake
taxonomy, after seats 302/386); Gate A A1–A5 record in
`experiments/batch-68/agent-679.md` §1.1 (seat-589 wording
carried verbatim) and `experiments/batch-68/README.md`;
`PUZZLE.md`; `HINTS.md` (29 dated rows, latest 2026-12-12);
`experiments/batch-71/README.md`.

## 0. Two different "breakdowns" — do not conflate

1. **The author's promised breakdown** (2026-12-12, `HINTS.md`:
   "Sometime next week I'll do a fast breakdown on the puzzle so
   far"). Inbound. State: INTAKE-NOT-LANDED (Batches 68/70/71).
   If it lands it is one answer event coded under seat 538 §3.
   The promise itself is theme, LR = 1 (538 §4.2).
2. **Our breakdown post** (this batch). Outbound, draft-only.
   ROSTER8 header: "NO author contact, NO post publication and
   NO run is authorised by this roster. Gate A (author ask /
   breakdown-post publication) … [is an] owner/coordinator
   decision". Batch 72 has no flip path; seat 718 drafts the
   owner line, seat 720 names the gate. Preparing the draft
   authorises nothing.

This audit covers (2) only: what it would be *for*, what it
would ask, what it must not ask, and how it sits against
A1–A5. Draft text is seat 712, phrasing seat 713, venue/timing
seat 714, intake seat 715, risk seat 716 — not duplicated here.

## 1. Purpose test

A breakdown post is justified only by a purpose that survives
seat 538's pricing. Exactly one does:

**Primary (only priced) purpose: elicit a parameter.** A reply
counts as a parameter only if it is quoted + slot-valued + new
(deduped vs `HINTS.md`) + authenticated from the established
author account (538 §1). Even then the ceiling is LR ≤ 2 for a
partial parameter (one sourced axis, grade B) and judgement
LR ≤ 10 for a complete operational spec or worked example
(grade A) — both below the flip bars LR ≥ 20 (K over N) and
LR ≥ 30 (P over N). So the post cannot flip anything by
itself; at best it earns one bounded, pre-registered follow-up
batch whose corroboration could. The post is a flip
*instrument*, never a flip.

Purposes that do **not** justify posting, and must not be
smuggled in as if they did:

- **Documentation / community summary.** Legitimate as record,
  but LR = 1, no flip path, and the repo already is that
  record. If this is the real purpose, say so; do not price it
  as an ask.
- **Eliciting theme** — closeness, recap, emphasis, imagery,
  "any more hints?". Theme LR = 1 by construction (538 §§1–2);
  warmth, length and repetition never raise a grade.
- **Eliciting solver theories.** Solver-proposed semantics are
  not classifiable at all (538 §1, after 302 §3 `GS`); a
  community reply, however operational it looks, is
  `ANS-UNVERIFIED`, LR = 1, unless authenticated as the
  author (538 §1.4). Community input can at most suggest a
  formalisation lead; it cannot fill a slot. A post aimed at
  the community therefore has a strictly weaker purpose than
  a post the author might answer, and the draft must not
  blur the two audiences.
- **Pressure / prompting the author by public means.** That is
  author contact in substance (see §4) and belongs to Gate A,
  not to a drafting batch.

Corollary: if the draft cannot name the slot(s) it asks about
(§2), it has no priced purpose and seat 719's fallback
(archive as decision-pack annex, no re-draft on a calendar)
is the correct outcome.

## 2. What it would ask for — parameter slots (seat 538)

Ask only for values that complete a named slot such that a
bounded test can be pre-registered without inventing a second
value (538 §1.2). The slot census, mapped to this puzzle's
open axes (`PUZZLE.md` hint themes + contradictions; 538 §4.1
grey open slots; ROSTER8 Batch 73 skeleton slots):

| Slot | Open value asked for | Why it is a slot, not theme |
|---|---|---|
| Operation | The named operation the hints point at, as an operation — not "rainbow/BSGS/mirror" repeated | Algorithm names without inputs are theme (538 §1) |
| Pool / source | Which characters/sequence the operation reads (grid, token, other named source) | Grey pool is an open axis (538 §4.1) |
| Indexing base | Base/origin from which positions count | Open grey axis |
| Digit-vs-pair / pairing | Whether the unit is a digit, a letter–digit pair, or another named unit | Open grey axis; colour is by pair (`PUZZLE.md`) |
| Order rule | The rule fixing take/order (the 2026-12-11 grey-map post asserts a map exists, supplies no rule value) | `GS-SEM`/B, no axis value (538 §4.1) |
| Output type / length / alphabet | What the operation outputs, its length and alphabet — the Gate A Q2 "output question" (seat 679 §1.1) | Resolves contradiction 2 (36-char mask vs 51/52-char WIF) only if valued |
| Skip interval N + sequence | A numeric N *and* the sequence it skips through | "Every Nth" with N unstated is theme (538 §1); N alone without sequence is partial at best |
| Mirror parameter | What is mirrored, about what axis/point, in what reading order | Mirror imagery repeats 2025-01-04; `REPEAT`, LR = 1 (538 §4.1) |
| Rainbow-table lookup target | What the table should look up, plus chain/reduction parameters needed to price a build | "What the table should look up was never said" (`PUZZLE.md`); target-less rainbow mentions are repeats |
| BSGS bound / range | The bound/range BSGS would search | "No reduced key range has been published" (`PUZZLE.md`); BSGS named without a range is theme, and contradiction 3 stands |
| Token / mask reading | How `9vw04` and the 36-char example map onto a WIF-shaped output | Contradictions 1/2/4 (`PUZZLE.md`): Base58 has no `0`; grid has no lowercase. A valued reading is a slot; "not at face value" repeated is theme |
| Hash / KDF name, derivation path, endpoint | Only if the operation slot is answered in those terms | Named slots in 538 §1.2; asking them cold invites theme |
| Interval / fragment bounds | Bounds only as abstract positions/lengths, never values (see §3) | Slot per 538 §1.2; value-bearing form is forbidden below |
| Worked / dummy example | The operation demonstrated on a non-real, author-chosen example input | Grade-A form (`ANS-EXAMPLE`, 538 §3); refusal of exactly this ask is the one pre-registered deflection (`INTAKE-REFUSED`) |

Framing rules that follow from 538, for seats 712/713 to apply:

- **One slot, one question.** Compounds are split at intake
  (538 §1); a compound question manufactures unclassifiable
  replies. The bundle-of-3 discipline in Gate A (679 §1.1) is
  the ceiling shape, not a floor to exceed.
- **Ask for the value, not confirmation of our value.**
  Leading/multiple-choice questions that supply candidate
  slot values contaminate the answer: a "yes" then cannot be
  shown new or slot-valued independent of our ingenuity, and
  missing slots must never be filled from dead enumeration's
  favourite values (538 §1). Dedupe vs `HINTS.md` must remain
  possible on arrival.
- **Phrase so the answer is classifiable on arrival**
  (ROSTER8 seat 713): a reply either supplies the slot value
  (parameter, capped) or it does not (theme, LR = 1). No
  wording that lets enthusiasm or closeness read as a partial
  parameter; ten partial hints do not sum to one parameter
  and aggregate LR is the strongest single statement, never
  the product (538 §2).
- **State the contradictions honestly** (seat 712): 1–4 in
  `PUZZLE.md` are named, not papered over; a post that hides
  them asks the author to resolve a problem it pretends does
  not exist.

## 3. What it must not ask

Hard exclusions — a draft containing any of these fails this
audit regardless of its other merits:

1. **Anything from the real grid/key.** Seat 679 §1.1 (A3):
   edits "asking for anything from the real grid/key, are
   re-priced before sending". No real fragment, character,
   position-value, scalar, or partial key material, in either
   direction: the post must not request it and must not
   publish any (counts/facts only, seat 712). A claimed solve
   or key material in a reply is stop-and-report, unclassified,
   never copied (538 §§1, 3; sealed-hit rule, seat 715).
2. **Confirmation of a candidate / near-miss.** Base58-clean
   passers and near-misses are non-signal by pre-registration
   (538 §2); asking the author to grade our candidates spends
   the ask on an unpriceable answer and leaks search state.
3. **Theme elicitation dressed as questions** — closeness
   ("how close is anyone?"), recap, re-confirmation of
   rainbow/BSGS/mirror/skip themes already in `HINTS.md`
   (repeats are counted zero new times, 538 §1.3), or
   open-ended "any hints?". Modal Gate A outcome is already
   ~70% theme/refusal/closeness (679 §1.1); the draft must
   not raise that share by design.
4. **Reserve / follow-up questions beyond the approved cap.**
   A1–A3 allow at most one follow-up after 4 weeks, then stop;
   no reserve questions, no second follow-up, no other channel
   without new approval (679 §1.1). A public post must not be
   used to queue the questions Gate A capped.
5. **Community grind / candidate submission.** No request for
   solvers to run searches, submit candidates, or share key
   material; no lookup/oracle execution is authorised by this
   batch, and soliciting it from others does not change that.
6. **Anything that pre-empts the author's own breakdown.**
   While INTAKE-NOT-LANDED stands, a post that demands the
   breakdown's content now, or sets the author a deadline,
   converts a schedule fact (silence LR = 1, 538 §4.2) into
   pressure — and burns the clean intake coding of whatever
   lands. Timing is seat 714's; the purpose audit's line is
   that pre-emption is not a purpose.
7. **Personal / off-puzzle material.** Nothing about the
   author beyond the puzzle record in `PUZZLE.md`/`HINTS.md`;
   no contact details, no venue-joining, no DM solicitation
   outside a Gate A line naming channel and sender.

## 4. Relation to Gate A A1–A5

Gate A state at Batch 68, unchanged in Batches 69–71 records
read here: **UNAPPROVED, A1–A5 absent, no contact, breakdown
INTAKE-NOT-LANDED, late-run Batch 49 eligible** (batch-68
README; 679 §0). A1–A5 (679 §1.1, verbatim substance):

- **A1** approve the bundle-of-3, one message to the author on
  X, exact frozen text, sender/channel named, ≤1 follow-up
  (Q2 alone) after 4 weeks, then stop.
- **A2** approve Q2 (output question) only, same frozen-text
  and follow-up discipline.
- **A3** approve with owner edits, verbatim; edits adding
  questions or asking for anything from the real grid/key are
  re-priced before sending.
- **A4** defer until a named trigger (e.g. the breakdown lands
  and is recorded); no contact before that.
- **A5** decline, recorded as declined not pending; re-present
  only on a named trigger.

How the breakdown post relates — four findings:

1. **Publication is itself a Gate A decision, not a way around
   one.** ROSTER8's header puts "author ask / breakdown-post
   publication" under the same Gate A, and seat 718 is
   "publication is a Gate A owner line". The frozen-text
   precondition for A1–A3 (approval valid only for the exact
   text shown, naming sender, channel, follow-up cap; any
   change lapses it) applies to the post with equal force:
   seat 712's draft is the text that would be frozen, and
   posting an edited version on an old approval would lapse it.
2. **A public post is not A1/A2 by another name.** A1/A2 are
   one message to the author on a named channel with a capped
   follow-up. A public post has a different audience (mostly
   unauthenticated, §1), no follow-up cap unless the owner
   line imposes one, and a maintenance/moderation tail
   (seat 717). Approving A1/A2 therefore does not approve the
   post, and approving the post does not discharge A1/A2;
   running both without an owner line saying so would double
   the ask and break the one-follow-up discipline in spirit.
   One line moves exactly one gate (679 preamble).
3. **A4/A5 bind the post if it is author-directed in
   substance.** Under A4 (defer until breakdown lands), a post
   tagged at, addressed to, or timed to prompt the author is
   contact before the trigger. Under A5 (declined), the same
   post would evade a recorded decline. A genuinely
   community-facing summary with no author address is the only
   form A4/A5 do not obviously bind — and per §1 that form
   has no priced purpose, so the owner line (seat 718) must
   state which form is being approved, not leave it ambiguous.
4. **Sequencing is the owner's, with one audit
   recommendation.** Because the author's breakdown may land
   and fill slots for free (intake under 538 §3, late-run
   Batch 61), and because a post spent before it lands cannot
   be un-spent, the purpose audit favours A4-shaped sequencing
   (draft now, decide after the breakdown window) over
   posting into the promised window — recommendation only;
   venue/timing options are seat 714's and the decision is
   seat 718's owner line. Silence after any approved post is
   INTAKE-NOT-LANDED / LR = 1, never deflection or evidence
   (538 §§3–4), except the single pre-registered dummy-example
   refusal.

## Verdict

**PURPOSE-AUDIT-COMPLETE / DRAFT-ONLY — NOT SOLVED.** The
breakdown post has exactly one priced purpose: eliciting a
quoted, slot-valued, new, authenticated parameter (§2 slot
census after seat 538), capped at LR ≤ 2 partial / ≤ 10
complete and therefore unable to flip K 6.4 / P 5.5 / N 88.1
verbatim without a corroborating bounded follow-up.
Documentation, theme elicitation, solver theories and public
pressure are not priced purposes. The post must not ask for
anything from the real grid/key, candidate grading, theme
repeats, reserve/follow-up questions beyond the Gate A cap,
community grind, or pre-emption of the author's promised
breakdown. Publication is a Gate A owner line under the same
frozen-text discipline as A1–A3; it is neither discharged by
nor a substitute for A1/A2, and A4/A5 bind any author-directed
form. Gate A remains UNAPPROVED, A1–A5 absent; nothing here
authorises publication or contact. Candidates checked: **0**.
Hits: **0**. NOT SOLVED.

## Next

1. Seat 712 drafts against §2/§3 (counts/facts only,
   contradictions named); seat 713 phrases the slot list for
   classifiability on arrival.
2. Seat 718's owner options must name audience form
   (author-directed vs community-facing), exact frozen text,
   sender, channel and follow-up cap — or decline/defer.
3. If never posted: seat 719 archive path, no weight movement,
   no re-draft on a calendar.
