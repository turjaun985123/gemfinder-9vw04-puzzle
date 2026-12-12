# Agent 713 — Parameter request list: mirror / skip-N / rainbow-table / BSGS (Batch 72)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Cumulative 600 agents, HEAD `fa37186`, CI `48938713753` GREEN
(coordinator-supplied). Weights K 6.4 / P 5.5 / N 88.1 verbatim,
LR = 1, Δ = 0.

**DRAFT / DESIGN ONLY.** Nothing below is published, sent, or
asked of anyone. No author contact, no lookup, no oracle, no
gated execution is authorised by this file. Publication of any
breakdown post is a Gate A owner line (seat 718 drafts the
options); this seat only prepares the question wording so that
*if* an answer ever arrives, it is classifiable on arrival as
parameter vs theme under seat 538, without a seat having to
invent the missing half of it afterwards.

Sources read: `agents/ROSTER8.md` header + Batch 72 section;
seat 538 (parameter slots, classification test, LR caps, intake
states); `PUZZLE.md` (hint themes + contradictions 1–4);
`experiments/batch-71/README.md` (CONTROLS-OPEN-CARRIED, design
only, Batch 72 next). Hint wordings below are from `PUZZLE.md` /
`HINTS.md` as already ledgered; no new material is classified
here. Counts/hits only; no candidate, fragment, scalar, or key
material anywhere in the draft questions — and none is asked
for. No local build/lint/test/grind was run; CI is judge. This
file is the seat's only write; coordinator commits.

## 1. What "classifiable on arrival" requires (seat 538, applied to phrasing)

Seat 538: a statement is a **parameter** only if it is quoted,
slot-valued, new (deduped vs `HINTS.md`), and authenticated
(primary capture from the author account). Everything else —
recap, imagery, algorithm names without inputs, operation
families without the parameter, emphasis, promises, evasion,
silence — is **theme, LR = 1, Δ = 0**. Partial parameter (one
sourced axis, others open) caps at LR ≤ 2; a complete
operational spec or worked example caps at judgement LR ≤ 10;
both sit below the flip bars (LR ≥ 20 K over N, LR ≥ 30 P over
N), so no answer to any question below flips anything by
itself — at most it authorises *proposing* one bounded,
pre-registered follow-up. Aggregate LR for one answer event is
the strongest single statement, never the product: four
half-answers do not sum to one parameter.

That test dictates five phrasing rules for the request list:

1. **Ask for a value, never for a yes/no on a solver theory.**
   A "yes" to a leading question carries no slot value, cannot
   be deduped, and this puzzle's own record shows yes-answers
   reversing (contradiction 1: the token "appears as is in the
   WIF", then agreement with the Base58 objection — "not taking
   things at face value"). Every question below is a fill-in:
   the value must originate with the author, or the newness
   test in 538 §1.3 is unpassable by construction.
2. **Name the slot, not candidate values.** Naming the axis
   ("which sequence?", "what is hashed?") defines the slot;
   offering a menu of specific values to pick from contaminates
   the answer (author selecting a solver's guess is weaker than
   author supplying a value, and a menu that omits the true
   value manufactures a false negative). Generic category words
   that define an axis (row-wise vs column-wise, literal vs
   metaphor) are allowed; specific numbers/ranges/readings are
   not supplied.
3. **One slot per numbered question.** Compound answers get
   split statement-by-statement at intake (538 §1); numbering
   (Q-M1, Q-S1, …) lets a reply cite the slot it fills, so a
   partial reply is still cleanly partial instead of mush.
4. **Every question carries pre-classified exits.** "Not used /
   metaphor only", "don't remember", and "won't say yet" are
   offered explicitly for each family. This is not politeness:
   without an exit, a forced answer risks confabulation, and
   an unforced non-answer gets misread. With exits, each
   outcome is classifiable in advance — *not used / metaphor*
   is a negative that can kill a live rival reading (capped,
   §5); *don't remember / won't say* is evasion/theme,
   LR = 1; silence is `INTAKE-NOT-LANDED`, never a null.
5. **Ask stage and output shape with the value.** A value
   without its input pool, pipeline stage, and output type is
   at most a partial parameter (LR ≤ 2) and routes to
   formalisation, not search (538 §1). The P1 questions below
   exist to give a P0 answer a chance of arriving grade-A
   complete; they are not separate asks for more hints.

Two standing guards: the list is addressed to the **author**
only — community replies to a public post are solver-proposed
semantics, not classifiable at all (538 §1), and an
unauthenticated "author" reply is `ANS-UNVERIFIED`, LR = 1,
however operational it looks. And the strongest form of answer
is invited safely: a **worked example on dummy data the author
invents** (apply the operation to a made-up short string),
which is grade-A form under 538 without touching any real
material. The draft must say explicitly: do not post any part
of the real key.

## 2. Master question (ask first; classifies all four families at once)

> **Q-X1.** For each of these four hints — mirror, every-Nth /
> skip, rainbow table, baby-step giant-step (Shanks) — which
> is it: **(a)** a literal step you actually used, **(b)** a
> metaphor / flavour for something else, **(c)** not used at
> all, or **(d)** you won't say yet?
>
> **Q-X2.** If more than one is a literal step, in what order
> do they happen?

Classification on arrival, fixed in advance:

| Answer | Class | LR cap |
|---|---|---|
| (a) literal, no slot values follow | Theme — algorithm/operation name without inputs (538 §1) | LR = 1 |
| (b) metaphor, metaphor's referent named with a slot value | Re-route to that referent's slot; classify there | per slot, §3–§6 |
| (b) metaphor, referent not named | Theme | LR = 1 |
| (c) not used, for a family with a live parameterised rival reading | Rival-killing negative (`RK-NEW` form) | capped shared Δ only (§5) |
| (c) not used, family already dead/enumerated | Repeat of priced state | LR = 1 |
| (d) won't say / no answer to Q-X1 | Evasion / not-landed | LR = 1 |
| Q-X2 order given, steps themselves slot-valued | Completeness element of those slots (stage axis) | no separate LR |
| Q-X2 order given, steps not slot-valued | Theme (order of unnamed operations) | LR = 1 |

Q-X1 also bears on PUZZLE.md contradiction 3 ("no software,
just your Brian" vs BSGS + rainbow table + "Grind"): a (b)/(c)
answer for rainbow/BSGS, or an (a) answer that names a
hand-doable scale, resolves the contradiction's *wording*; per
538 a timeline/locus statement earns more than grade B only if
it resolves a named contradiction, and even then it is a
ledger update, not a sweep. An (a) answer with no scale leaves
contradiction 3 exactly as open as it is now.

## 3. Mirror

On record (theme): "sometimes you just need to look in the
mirror" (2025-01-04); mirror cartoon image with identical grid
both sides (2026-12-11, classified `TH`/C repeat by seat 538
§4.1). Missing slots: **object** (what is mirrored), **axis /
operation** (reverse the order vs flip the image vs mirror
each symbol), **stage** (before or after character selection),
**count** (once, or at more than one stage).

> **Q-M1 (P0).** Mirror: what exactly gets mirrored — the whole
> grid, each row, the sequence you read off it, something
> else — and is it reversed in order, flipped like an image,
> or something else?
> **Q-M2 (P1).** At what stage — before you pick characters
> out, or after? Once, or more than once?
> **Q-M3 (P1, dummy example).** Could you show it on a made-up
> short example (not the real puzzle)?

| Answer | Class | LR cap / route |
|---|---|---|
| Object + axis + stage all supplied, new | Grade-A candidate (`OP-FULL` form) | ≤ 10; route: late-run Batch 48 precedence (mirror/skip-N), Batch 73 seat-722 skeleton |
| Object only, or axis only | Partial parameter (`OP-PARAM`, grade B) | ≤ 2; formalisation only, open slots named |
| Dummy worked example, consistent | Grade-A form (`ANS-EXAMPLE`) | ≤ 10; same route as above |
| "Look in the mirror" / mirror image / emoji, again | Theme, `REPEAT` | LR = 1 |
| Not used / metaphor (via Q-X1) | Negative, §2 table | capped Δ at most |
| Mirror claimed but object/axis refused | Evasion on the slot | LR = 1 |

Note the trap the phrasing avoids: the 2026-12-11 image shows
the grid *identical* both sides, so "the mirror image" as an
answer would be a repeat of imagery, not an operation. Q-M1
forces object + axis in words; anything less is pre-classified
partial or theme, and no seat may fill the other axis from the
picture.

## 4. Skip-N (fixed-interval skip cipher)

On record (theme): "Every Nth character has something to say
there could be a fixed interval skip cipher hidden in the
sequence" (2026-03-01). Seat 538 names this exact shape —
operation family with N unstated — as theme. Missing slots:
**N**, **sequence** it runs over, **start offset / indexing
base**, **direction**, **termination** (stop at end vs wrap),
**output** (what the taken characters form).

> **Q-S1 (P0).** Skip: what is N, and what sequence does it
> run over (the grid read how — rows, columns, letters only,
> digits only, pairs, something else)?
> **Q-S2 (P1).** Where do you start counting, which direction,
> and do you stop at the end or wrap around?
> **Q-S3 (P1).** What do the characters you take form, and how
> many of them are there?
> **Q-S4 (P1, dummy example).** Could you show it on a made-up
> short example (not the real puzzle)?

| Answer | Class | LR cap / route |
|---|---|---|
| N + sequence + offset/direction + output, new | Grade-A candidate | ≤ 10; route: late-run Batch 48, Batch 73 seat-723 skeleton; dedupe vs enumerated zoo/algebra dead lanes first — a landed combination already enumerated dead is priced state, LR = 1 |
| N alone, sequence unstated | Partial parameter (one axis) | ≤ 2; formalisation only — no sweep over sequences |
| Sequence alone, N unstated | Partial parameter (one axis) | ≤ 2; formalisation only — no sweep over N |
| "Every Nth" repeated, N still unstated | Theme, `REPEAT` | LR = 1 |
| Not used / metaphor (via Q-X1) | Negative, §2 table | capped Δ at most |

N is the clearest case for rule 2: the draft must not list
candidate N values or ask "is it N = …?" — a confirmed guess
would fail the newness test and be indistinguishable from
politeness. N arriving unprompted, in the author's own words,
is what makes it a parameter.

## 5. Rainbow table

On record (theme): "I don't really like rainbows" (2024-12-22,
repeated), rainbow GIF confirmed as hint (2026-11-16), rainbow
gradient table + `#` plate image (2026-11-24), "Rainbow table
my friend" (2026-12-08), textbook chain diagram H/R1–R3
(2026-12-08). PUZZLE.md: "What the table should look up was
never said." Missing slots: **lookup target** (what is hashed /
what is being looked up), **hash function**, **searched space**
(alphabet, length, format of the thing searched), **reduction
/ chain parameters**, **scale** (table size / chain length
class). A rainbow table without a target and a space is not a
priceable build; Batch 73 seat 724's skeleton needs exactly
these before any build is even costable.

> **Q-R1 (P0).** Rainbow table: what would the table look up —
> a hash of what, and what are you searching for (what kind of
> thing, how long, what characters)?
> **Q-R2 (P1).** Which hash, if a specific one? And roughly
> how big a table / how long are the chains — hand-sized, or
> computer-sized?
> **Q-R3 (P1).** Is "rainbow" the table, the colours in the
> grid, or both?
> **Q-R4 (P1, dummy example).** Could you show one tiny chain
> on made-up data (not the real puzzle)?

| Answer | Class | LR cap / route |
|---|---|---|
| Target + hash + searched space (+ scale), new | Grade-A candidate | ≤ 10; route: Batch 73 seat-724 skeleton instantiation proposal; no build authorised by the answer alone |
| Target named, hash/space open | Partial parameter | ≤ 2; formalisation only |
| Hash named alone | Partial parameter (one axis) | ≤ 2; no table build is priceable from a hash name |
| Q-R3 answered "the colours" with a colour slot value | Re-route: colour/grey-axis statement, classify under `GS` rules (538 §4.1 slots) | per grey caps; grey enumeration already exhausted, so no sweep without a new axis value |
| Q-R3 answered "the colours", no slot value | Theme | LR = 1 |
| Rainbow GIF / "rainbow table my friend" / chain diagram, again | Theme, `REPEAT` | LR = 1 |
| Not used / metaphor (via Q-X1) | Negative, §2 table | capped Δ at most |

Q-R3 is doing quiet work: "rainbow" has two live referents in
the record (literal table vs grid colours), and an answer that
doesn't separate them is ambiguous = theme until the stronger
reading's quote is produced (538 §1.1). The question makes the
author separate them, so intake doesn't have to guess.

## 6. BSGS (baby-step giant-step / Shanks)

On record (theme): Shanks meme "THE FACE YOU MAKE WHEN PPL
OVERLOOK THE OBVIOUS" (2025-01-06); BSGS "very important here"
(2025-01-13). PUZZLE.md: no reduced key range has been
published — and BSGS over the full curve is not a method, it
is a name. Missing slots: **unknown quantity** (what is being
solved for), **range / bound** (how wide the unknown interval
is), **anchor** (known starting point the interval is measured
from), **scale** (baby-step count class / hand vs computer).
Range width without an anchor, or an anchor without a width,
is not routable; both together are what Gate B1 (solver build)
would ever be sized from.

> **Q-B1 (P0).** Baby-step giant-step: what is the unknown you
> would solve for, and how big is the range it hides in —
> roughly how many possibilities, and starting from what known
> point?
> **Q-B2 (P1).** Is it the actual Shanks algorithm on the
> curve, or a metaphor for meeting in the middle / splitting
> the problem in two some other way? If the other way, what
> are the two halves?
> **Q-B3 (P1).** Hand-sized or computer-sized — and if
> computer, roughly what scale?
> **Q-B4 (P1, dummy example).** Could you show it on a tiny
> made-up example (not the real puzzle)?

| Answer | Class | LR cap / route |
|---|---|---|
| Unknown + range width + anchor, new | Grade-A candidate | ≤ 10; route: Batch 73 seat-725 skeleton; solver build remains Gate B1, not authorised by the answer |
| Range width alone, no anchor | Partial / directional at most | ≤ 2; formalisation only |
| Anchor alone, no width | Partial parameter | ≤ 2; formalisation only |
| Q-B2 "metaphor", halves named with slot values | Re-route to the named split's slots | per those slots |
| Q-B2 "metaphor", halves not named | Theme | LR = 1 |
| "BSGS is very important" / Shanks meme, again | Theme, `REPEAT` | LR = 1 |
| Not used / metaphor (via Q-X1) | Negative, §2 table | capped Δ at most |

The draft deliberately does not suggest a range, a bit-length,
or an anchor (rule 2): any number in the question would make
the answer a confirmation, not a parameter, and a wrong
suggested scale would anchor the author away from the true
one. "Roughly how many possibilities" invites an
order-of-magnitude answer, which is already classifiable
(partial/directional) and priceable in class terms without
asking for anything key-shaped.

## 7. Post-ready block (verbatim draft; publication still Gate A)

Kept short enough to paste whole; P0 questions + master only,
P1s held for a follow-up if the author engages. Seat 712 owns
the surrounding post text; this block is the parameter ask
inside it, and seat 711 owns what the post must not ask.

> Four of your hints could each be a literal step or a
> metaphor, and solvers can't tell which — that one answer
> would help more than another hint. For each — mirror,
> every-Nth/skip, rainbow table, baby-step giant-step — is it
> (a) a literal step you used, (b) a metaphor, (c) not used,
> or (d) won't say yet? And for any literal one:
>
> - Mirror: what exactly gets mirrored, and reversed or
>   flipped how?
> - Skip: what is N, and what sequence does it run over?
> - Rainbow table: what would it look up — a hash of what,
>   searching for what kind of thing?
> - Baby-step giant-step: what unknown, in roughly how big a
>   range, starting from what known point?
>
> A tiny made-up example of any of them (not the real puzzle —
> please don't post any part of the real key) would settle it.
> "Not used" and "won't say" are fine answers too.

If the post must shrink further, the floor is Q-X1 plus the
four P0 lines; dropping Q-X1's exits or merging the four P0s
into "please explain the hints" destroys classifiability and
the block should not be posted in that form.

## 8. Arrival worksheet (intake side, pre-committed)

Whatever arrives is coded under seat 538 §3 verbatim:
per-statement quote + locator/date, dedupe vs `HINTS.md`,
class/grade, LR with named alternatives or LR = 1, route.
Pre-committed outcomes for this request list specifically:

- **≥1 grade-A slot set** → `INTAKE-OPERATIONAL` form; stage-A
  LR ≤ 10; exactly one bounded follow-up *proposed* (late-run
  48 for mirror/skip-N, Batch 73 skeleton for rainbow/BSGS),
  sized and pre-registered before any run; flip only via
  corroboration against LR 20/30.
- **Partials only** → `INTAKE-PARTIAL`; LR ≤ 2 at most,
  aggregate = strongest single statement; open slots listed by
  name; formalisation, checking 0; no axis sweep.
- **Negatives only** (not used / metaphor with no referent) →
  ledger update; shared capped Δ (Δlog₁₀ N ≤ +0.05 once per
  batch, 538 §2) only where a live rival actually dies;
  otherwise LR = 1.
- **Theme / repeats / evasion** → `INTAKE-THEME-ONLY`, LR = 1,
  weights verbatim. Warmth, length, and reply count change
  nothing.
- **No reply** → `INTAKE-NOT-LANDED`, LR = 1; never deflection,
  never a null, never evidence about the puzzle.
- **Unauthenticated or community answers** → `ANS-UNVERIFIED`
  / not classifiable, LR = 1, regardless of content.
- **Claimed solve / key material in a reply** → stop-and-report,
  sealed-hit rule; never copied into the repo (seat 715 owns
  the intake pipeline; seat 716 owns false-parameter handling).

## Verdict

Parameter request list drafted for all four families —
mirror (object/axis/stage), skip-N (N/sequence/offset/output),
rainbow-table (target/hash/space/scale), BSGS
(unknown/range/anchor/scale) — each as numbered fill-in
questions with pre-classified exits, a master literal/metaphor/
not-used/won't-say question in front, a paste-ready P0 block,
and an arrival worksheet fixing class, grade, LR cap, and
route for every answer shape before any answer exists. No
candidate values are suggested in the questions, so a supplied
value passes seat 538's newness test by construction; repeats,
imagery, and algorithm names are pre-classified theme at
LR = 1; partials cap at LR ≤ 2 and complete specs at LR ≤ 10,
below both flip bars. **Draft only: nothing published, no
author contact, no execution authorised.** Weights K 6.4 /
P 5.5 / N 88.1 carried verbatim, Δ = 0. Candidates checked:
**0**. Hits: **0**. NOT SOLVED.

## Next

1. Seat 712 may embed §7's block in the draft post; seat 720
   synthesis decides POST-READY-DRAFT or blocker. Publication
   remains a Gate A owner line (seat 718 options).
2. If an answer ever lands (post reply, breakdown, or
   otherwise): code it under §8 / seat 538 §3 as one answer
   event; do not re-draft the questions to fit the answer.
3. If the post is never approved: this list archives with the
   Batch 72 draft as decision-pack annex (seat 719); no weight
   movement, no re-draft on a calendar.
