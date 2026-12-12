# Agent 726 — Token/mask skeleton (Batch 73)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Cumulative 610 agents, HEAD `6857fe0`, CI `48938885861` GREEN
(coordinator-supplied). Weights K 6.4 / P 5.5 / N 88.1 verbatim,
LR = 1, Δ = 0.

**LEDGER / DESIGN ONLY — SKELETON, NOT INSTANTIATED.** No
token/mask parameter has landed. Nothing below is run, looked
up, or checked against any oracle, and this file authorises no
mechanism, enumeration, or gated execution. It is a blank
template to be filled *only* if an authenticated author
statement supplying a token/mask reading ever lands (via
breakdown/author intake, Batch 77 / late-run 61, or a Gate A
answer), so that on arrival the statement can be classified
parameter vs theme under seat 538 and, if and only if it is a
complete parameter, turned into one bounded pre-registered
follow-up proposal without a seat inventing the missing half.

Sources read: `agents/ROSTER8.md` header + Batch 73 section;
`PUZZLE.md` (token/mask facts, contradictions 1–4);
`experiments/batch-54/agent-538.md` (parameter-vs-theme test,
LR caps, intake states); `experiments/batch-72/README.md`
(POST-READY-DRAFT, Gate A closed, Batch 73 next, design only).
Counts/hits only; no candidate, fragment, scalar, or key
material. No local build/lint/test/grind was run; CI is judge.
This file is the seat's only write; coordinator commits.

## 1. The slot, and what "landed" would mean

The rostered slot (ROSTER8 Batch 73, seat 726; seat 711's census
row "Token / mask reading"): *how the token and the author's
36-char example map onto a WIF-shaped output*, valued in a way
that resolves `PUZZLE.md` contradictions 1, 2, and 4. Seat 711
states the test in one line: a valued reading is a slot;
"not at face value" repeated is theme.

"Landed" therefore means all of the following, before this
skeleton is touched: (a) new author material exists; (b) it is
authenticated and deduped at intake (seat 538 §1.3–1.4,
seat 715 pipeline); (c) at least one statement in it addresses
the token/mask reading with a quoted value for a named
sub-slot (§3 below). Anything short of that — silence, a
repeat, a solver's own reading however elegant — leaves this
skeleton blank. Solver-proposed semantics are not classifiable
at all (538 §1): a reading invented by a seat to make
contradictions 1/2/4 cohere is not a parameter, not theme, and
not evidence; it must not be written into the template as if
it were a landed value awaiting confirmation. Likewise a
yes/no author confirmation of a solver-supplied reading
carries no slot value originated by the author (seat 713 §2,
rule 1 — and this puzzle's own record shows such answers
reversing, contradiction 1 itself); it is coded at most as a
ledger note, never as the value that instantiates §5.

## 2. The three contradictions the template must close

From `PUZZLE.md`, verbatim in substance; a landed reading is
complete only if it closes each one it claims to close, by
quoted value, not by paraphrase:

1. **Alphabet.** The token "appears as is in the WIF" (author,
   2026-11-16, including that its `0` is a zero) vs Base58
   excluding `0` — after which the author agreed with the
   objection ("not taking things at face value") and has also
   said "the spelling is incorrect on purpose" (2025-01-13).
   Closure requires a stated referent and alphabet/encoding
   rule (§3, T1–T2) under which the claim is either literally
   true, true after a named transformation, or withdrawn as
   metaphor/not-used. Repeating any of the three existing
   wordings closes nothing; they are already ledgered and
   dedupe to repeats.
2. **Length.** The author's example is 36 chars with the token
   shown twice (2025-01-02, "All 5 of these numbers and
   letters appear 2 times in the private key example") vs a
   real WIF at 51/52 chars. Closure requires stated values
   for what the example's length denotes, what its masked
   positions denote, and how its positions anchor to the
   output's positions (§3, T3–T4) — or an explicit statement
   that the example is not length/position-bearing. A reading
   that fixes the alphabet (1) but leaves the 36-vs-51/52 gap
   to seat arithmetic is partial, not complete.
4. **Case/source.** The grid has no lowercase letters vs the
   token containing lowercase `v`,`w`; asked directly
   (2026-11-27) how the token fits a WIF when the grid has no
   lowercase, the author replied only with a BINGO GIF.
   Closure requires a stated case rule and a stated source
   for the token's characters relative to the grid (§3,
   T2, T5) — or an explicit statement that the token is not
   grid-sourced. The BINGO reply is already ledgered; a
   further GIF/emphasis reply is theme, LR = 1.

Contradiction 3 ("no software" vs BSGS/rainbow/"Grind") is
**out of this seat's scope** and this skeleton does not close
it. It is recorded here only as an interaction: if a landed
token/mask reading implies a search scale or a named
operation, that implication is split off as its own statement
(538 §1) and routed to the relevant sibling skeleton
(722 mirror / 723 skip-N / 724 rainbow / 725 BSGS) or to
contradiction-3 ledger handling — it is not priced inside
this template, and no scale is inferred from the mask's
length or masked-position count by a seat.

## 3. Sub-slot decomposition (the value must fill these, by quote)

A token/mask reading is a compound claim; intake splits it
statement-by-statement (538 §1) and codes each sub-slot
separately. The skeleton's completeness gate (§5) is defined
over this list. Every field is blank until an author quote
fills it; "open" is a valid, reportable state.

| ID | Sub-slot | Value shape required (author-supplied) |
|---|---|---|
| T1 | Referent | What object the token/example is claimed to appear in or denote (the output itself, an intermediate form, an example only, or explicitly not-used/metaphor), named in the author's words |
| T2 | Alphabet / encoding / case rule | The named alphabet or encoding and the rule covering the `0` and the lowercase characters, with any parameters the named rule needs — a rule name whose parameters are left to seats is partial |
| T3 | Length reconciliation | What the 36-char length denotes relative to a 51/52-char output: which positions, if any, are omitted, added, or not position-bearing, as counts/positions stated by the author |
| T4 | Occurrence / position semantics | What the two shown occurrences denote (same role or different, anchored how, order/overlap rule if any) and what "appear 2 times" counts — the token, or each of its characters |
| T5 | Source of the remaining characters | Where the non-token characters come from, if the reading claims a source at all (grid or other named pool, with pool/order values) — or an explicit statement that the reading supplies no source |
| T6 | Stage / order | Where this reading sits relative to any other named operation (before/after/independent), only if the author states an order; unstated order is open, never assumed |
| T7 | Worked/dummy example | The reading demonstrated on a non-real, author-chosen example — the grade-A form (`ANS-EXAMPLE`, 538 §3); its absence caps completeness as §4 states |

Two anti-invention rules bind every row. First, no sub-slot
may be filled from the mask's shape by seat reasoning (e.g.
deriving anchoring from where the token sits in the example,
or a case rule from the grid's alphabet): shape-derived
values are solver semantics, unclassifiable, and writing them
in would manufacture the very parameter the template exists
to test for. Second, cross-slot values are not double-counted:
if T5's source turns out to be a mirror/skip/grey operation,
that operation's value belongs to its own skeleton (722/723,
grey axes per 538 §4.1) and is cross-referenced here by ID,
not re-priced as token/mask evidence; aggregate LR for one
answer event remains the strongest single statement's LR,
never a product (538 §2).

## 4. Parameter vs theme test, specialised to this slot

The general test is seat 538 §1, unchanged: a statement is a
parameter only if **quoted + slot-valued + new +
authenticated**; partial parameter (one sourced axis, others
open) caps at LR ≤ 2; complete operational spec or worked
example caps at judgement LR ≤ 10; theme is LR = 1, Δ = 0;
both caps sit below the flip bars (LR ≥ 20 flips K over N,
LR ≥ 30 flips P over N), so no landed reading flips anything
by itself — at most it authorises *proposing* one bounded
corroborating follow-up, priced by its own arithmetic.
Coder disagreement defaults to the lower grade / theme;
ambiguous = theme until the stronger reading's quote is
produced (538 §1.1). Applied arrival shapes:

| Arrival shape (abstract; no values pre-supplied) | Coding | Route |
|---|---|---|
| Repeat of ledgered wording ("not at face value", "spelling incorrect on purpose", BINGO/emphasis, closeness) | `TH`/C, `REPEAT` | LR = 1; skeleton stays blank |
| Literal/metaphor/not-used declared, no T2–T5 values | `TL` (token/locus), grade B at most; `RK-NEW` only if it excludes a *live* rival reading, capped per 538 §2 | Ledger update; closes the *wording* of contradiction 1 or 4 at most; no sweep, no instantiation |
| One sub-slot valued (e.g. T2 named with parameters, T3/T4 open) | Partial parameter, grade B, LR ≤ 2 | `INTAKE-PARTIAL`: formalisation only, checking 0, open sub-slots listed by ID; skeleton filled for that row only |
| T1–T5 valued such that a bounded test can be pre-registered without inventing a second value (T6 valued if order matters to the test; T7 present or its absence explicitly priced) | Complete parameter, grade A candidate, judgement LR ≤ 10 | `INTAKE-OPERATIONAL` candidate: §5 template completed as a *proposal*; flip only via corroboration vs LR 20/30 |
| Worked dummy example (T7) with T1–T4 recoverable from it by quote/transcription | Grade-A form (`ANS-EXAMPLE`) | As above; the example is transcribed, never extended to real material by a seat |
| Self-contradiction on the only grade-A candidate, unauthenticated, dedupe not shown, or capture incomplete | `INTAKE-INCONCLUSIVE` (default) | Authorises nothing; Δ = 0; missing evidence never upgrades |
| Claimed solve / key material in the same material | Sealed-hit handling (538 §3, seat 715 Stage 0) | Stop-and-report first; this skeleton is not filled from it; key material never copied |

Note the deliberate asymmetry: resolving a contradiction's
*wording* (row 2) is a ledger event, not a parameter — 538
allows a timeline/locus statement above grade B only if it
resolves a named contradiction, and even then it earns at
most the capped Δ, never a search over the sub-slots it
leaves open. Conversely, a complete parameter need not use
the word "contradiction" at all: if T1–T5 values jointly make
1, 2, and 4 cohere, the §5 checklist records that closure
sub-slot by sub-slot, quoting the value that does the work
in each case.

## 5. The blank template (fill only on a landed parameter)

```
TOKEN/MASK INTAKE — seat 726 skeleton, instantiated [date]
Provenance: locator / date / authentication basis / capture ID
Dedupe: vs HINTS.md frozen at intake date + prior intake — new? Y/N
Event class (538 §3): ______   Intake state: ______

Per-statement table (one row per statement, 538 §3):
  quote (verbatim) | 302 class/grade | sub-slot(s) T1–T7 |
  new/repeat | LR (alternatives named, judgement/measured) or LR=1

Sub-slot table:
  T1 referent        value: ______  quote: ______  or OPEN
  T2 alphabet/case   value: ______  quote: ______  or OPEN
  T3 length          value: ______  quote: ______  or OPEN
  T4 occurrence      value: ______  quote: ______  or OPEN
  T5 source          value: ______  quote: ______  or OPEN
                     (cross-ref skeleton ID if mirror/skip/grey)
  T6 stage/order     value: ______  quote: ______  or OPEN
  T7 dummy example   present/absent; transcription locator or —
Contradiction checklist: 1 closed by T__ quote / open;
  2 closed by T__ quote / open; 4 closed by T__ quote / open;
  3 not addressed by this skeleton (interaction routed to: __)
Completeness gate: bounded test pre-registerable with NO
  seat-invented value? Y/N — if N, list open sub-slots; STOP,
  formalisation only, candidates checked 0.
Dead-lane dedupe: value distinct from exhausted enumeration
  and from seat-536 §2 renames? Y/N, basis: ______
Follow-up PROPOSAL (only if gate = Y; proposal, not authority):
  scope / cap / controls-first step / metric / prior /
  multiplicity count / dedupe basis / stop rule /
  sealed-hit rule / counts-only reporting / seat cost class
Pricing: strongest single statement LR ___ (cap per 538 §2);
  Δ table or "Δ = 0, weights carried verbatim".
Routing decision: none / formalisation / propose one bounded
  batch per seat 727 shared rules — coordinator/owner line
  required before any run; controls state named
  (CONTROLS-OPEN-CARRIED until Batch 76 verdict says otherwise).
Counts: statements total / per class / per grade / repeats
  deduped / grade-A rows / open sub-slots by ID.
Candidates checked: 0 at template stage. Hits: 0.
```

Instantiation rules, fail-closed: (i) the template is filled
at intake, in the intake batch — never retrospectively from
memory of a statement, and never from a solver's paraphrase;
(ii) any OPEN sub-slot that the proposed test would need
filled by seat choice fails the completeness gate — the
remedy is formalisation and a named open-slot list, not a
smaller sweep; (iii) a filled template is a *proposal* for
one bounded batch sized to the mechanism (ROSTER8 header
pre-emption rule; seat 727 shared instantiation rules), not
an execution authority — coordinator/owner authorisation,
controls-first sequencing, cap, metric, multiplicity, and
stop/sealed-hit rules must all be on record before anything
runs, and this seat's file grants none of them; (iv) reporting
from any later run is counts/hits only, with Base58-clean
passers and near-misses non-signal by pre-registration
(538 §2); (v) if the landed value instead belongs to
mirror/skip-N/rainbow/BSGS, this template records the
cross-reference and stays otherwise blank — the sibling
skeleton owns instantiation, and late-run Batch 48 precedence
for mirror/skip-N (ROSTER8 header) is unaffected by anything
here.

## 6. Dead-lane screen

This skeleton re-spends nothing. Without a landed value it
authorises no enumeration over mask placements, substitutions,
case variants, anchoring choices, or source pools — those
axes are exactly the open sub-slots, and sweeping them would
be filling T2–T5 by brute force instead of by quote. It does
not reopen grey residual, generator families, zoo/algebra as
enumerated, simulations as simulated, or tail p≥12 (ROSTER8
header dead lanes), and a landed reading that merely renames
one of those lanes (seat-536 §2) fails the template's
dead-lane dedupe line and routes to `INTAKE-PARTIAL` at best.
Seat 728 owns the batch-wide screen; this section is the
token/mask-local statement of it.

## Verdict

**SKELETON-READY, NOT INSTANTIATED.** The token/mask slot is
decomposed into sub-slots T1–T7 with a quoted-value
requirement per row; contradictions 1 (alphabet), 2 (length),
and 4 (case/source) each have a named closure condition and
contradiction 3 is explicitly out of scope with its
interaction routed; the seat-538 parameter-vs-theme test is
specialised to seven arrival shapes with LR caps ≤2 partial /
≤10 complete below the LR 20/30 flip bars; and §5 is a blank,
fail-closed pre-registration template whose completeness gate
blocks any follow-up that would need a seat-invented value.
No parameter has landed, so nothing is filled, run, or
priced: weights K 6.4 / P 5.5 / N 88.1 verbatim, LR = 1,
Δ = 0. Candidates checked: **0**. Hits: **0**. NOT SOLVED.

## Next

1. If token/mask material lands (intake Batch 77 / late-run
   61 / Gate A answer): code it under §4, fill §5 only from
   quoted values, and report the intake state with its Δ
   table or "Δ = 0, carried verbatim".
2. If it does not land: this skeleton stays blank and
   uncounted as evidence; silence is `INTAKE-NOT-LANDED`,
   LR = 1, never a null and never a reason to sweep T2–T5.
3. Seat 727 (shared instantiation rules) and seat 730
   (Batch 73 synthesis) own the cross-skeleton rules and the
   batch verdict; this seat claims neither.
