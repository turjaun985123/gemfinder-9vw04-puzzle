# Agent 723 — Skip-N skeleton: template for a landed N/sequence pair (Batch 73)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Cumulative 610 agents, HEAD `6857fe0`, CI `48938885861` GREEN
(coordinator-supplied). Weights K 6.4 / P 5.5 / N 88.1 verbatim,
LR = 1, Δ = 0.

**LEDGER / DESIGN ONLY — NO MECHANISM RUN.** No parameter has
landed. Nothing below runs, instantiates, or authorises a skip-N
extraction, lookup, oracle query, or gated execution. This file is
a blank pre-registration skeleton to be filled *only if* an
author-sourced N/sequence pair ever lands and passes intake; even
then, instantiation is a separate bounded, pre-registered batch
under late-run Batch 48 precedence (below), not an act this seat
or this skeleton can perform.

Sources read: `agents/ROSTER8.md` header + Batch 73 section;
seat 713 §4 (skip-N questions Q-S1–Q-S4 and arrival classes);
seat 692 negative-ledger rows for encoding zoo, algebraic lanes,
and the skip-N trigger-gated test; `experiments/batch-72/README.md`
(POST-READY-DRAFT, Gate A closed, Batch 73 next, none run).
Counts/hits only; no candidate, fragment, scalar, or key material
anywhere below, and no candidate N value is suggested. No local
build/lint/test/grind was run; CI is judge. This file is the
seat's only write; coordinator commits.

## 1. State this skeleton inherits (unchanged)

- On record, skip-N is theme only: "Every Nth character has
  something to say there could be a fixed interval skip cipher
  hidden in the sequence" (2026-03-01, via seat 713 §4) — an
  operation family with N unstated. Seat 713 pre-classifies a
  repeat of that wording, with N still unstated, as theme,
  `REPEAT`, LR = 1.
- Ledger row (seat 692): skip-N trigger-gated test, seats
  348/406/449/507, status `deferred`, count 0, frozen
  56 real + 224 control extracts as published, oracle cap 0,
  trigger NOT FIRED. Reopening trigger as ledgered: author-sourced
  N or declared trigger; no N sweep meanwhile; precedence to
  late-run Batch 48 stands.
- ROSTER8 precedence: late runs pre-empt at the next batch
  boundary, keep original seat numbers, and 48 runs before 58
  for mirror/skip-N mechanisms. A landed skip-N parameter
  therefore routes to late-run Batch 48 first; this skeleton is
  the paperwork that batch (or a pre-emption batch sized to the
  mechanism) fills in — it does not create a parallel lane beside
  Batch 48, and it does not queue-jump a gate that is still closed.
- Controls state is CONTROLS-OPEN-CARRIED (Batch 72 README,
  carried). A filled skeleton inherits that state; it may not
  quote a green CI as proof of a landed gate while the gate
  negative controls remain unrun (seat 692).
- Flip path: none from this seat. Per seat 713, even a complete
  landed spec caps at judgement LR ≤ 10 (partial ≤ 2), below the
  flip bars (LR ≥ 20 K over N, LR ≥ 30 P over N). The skeleton
  at most supports *proposing* one bounded follow-up.

## 2. The landed-parameter shape (what must arrive before the template opens)

The template opens only on a statement that is quoted,
slot-valued, new (deduped vs `HINTS.md`), and authenticated —
seat 538's parameter test as applied by seat 713 §1. For skip-N
the slot set is the Q-S1–Q-S4 set, stated here as fields, not
values:

| # | Field | Why it is load-bearing |
|---|---|---|
| S-a | **N**, in the author's own words/figures, unprompted by any suggested value | N confirmed from a solver's guess fails the newness test (seat 713 §4); N alone is still only partial |
| S-b | **Sequence**: the pool it runs over and how that pool is read (order, filtering, unit — character/pair/other as the author states it) | Same N over a different sequence is a different mechanism; sequence alone is only partial |
| S-c | **Stride semantics**: does "every Nth" mean take one every N positions, or skip N then take one? | The two readings differ by one in stride and produce disjoint index sets in general; a skeleton that guesses this has invented a parameter |
| S-d | **Start offset + indexing base**: where counting starts, and whether the first element is position 0 or 1 in the author's counting | Offset/base shifts every taken position; unstated offset = open slot, not a default |
| S-e | **Direction**: forward or reverse traversal of the sequence | Reverse traversal is a distinct tuple, and also the point where skip-N can collide with the mirror lane (seat 722) — must be stated, not inferred |
| S-f | **Termination**: stop at end of sequence vs wrap around; if wrap, how many passes / what stops it | Wrap changes output length and can revisit positions; unbounded wrap is not a priceable mechanism |
| S-g | **Output**: what the taken elements form, and how many there are | Without output type/length there is nothing to check and no cap to freeze; a length that contradicts S-a–S-f is a formalisation problem, not a licence to adjust a field |
| S-h | **Stage / order**: where skip-N sits relative to any other landed step (mirror, token/mask reading, etc.) | Order is a completeness element (seat 713 Q-X2); skip-then-mirror and mirror-then-skip are different tuples |
| S-i | **Dummy worked example** (optional, strongest form): the author applies the operation to made-up data | Grade-A form under seat 538 via 713; resolves S-c/S-d ambiguity without touching real material. Never real key material |

Arrival classes, fixed in advance (seat 713 §4, restated as
skeleton routing):

| Arrival | Class | Skeleton action |
|---|---|---|
| S-a + S-b + S-c–S-g supplied, new, authenticated (S-h if other steps claimed) | Grade-A candidate | Open template §3; dedupe §4 **before** any run is proposed |
| N alone, sequence unstated | Partial parameter, LR ≤ 2 | Formalisation only; template stays closed; **no sweep over sequences** to "complete" it |
| Sequence alone, N unstated | Partial parameter, LR ≤ 2 | Formalisation only; template stays closed; **no sweep over N** |
| N + sequence, but stride/offset/termination open | Partial parameter, LR ≤ 2 | Formalisation only; open fields named by letter (S-c etc.); no defaulting, no trying both readings as a mini-sweep |
| "Every Nth" repeated, N unstated | Theme, `REPEAT`, LR = 1 | Nothing opens; weights verbatim |
| Not used / metaphor only (Q-X1) | Negative | Ledger update per seat 713 §2; capped shared Δ at most, only if a live rival actually dies; skeleton archived unfilled |
| Unauthenticated or community-supplied N/sequence | `ANS-UNVERIFIED` / not classifiable, LR = 1 | Nothing opens, however operational it looks |

The partial rows are the skeleton's main defensive function:
the historical failure mode this programme prices is completing
a half-landed parameter by sweeping the missing axis. A sweep
over N, sequences, offsets, or stride readings is exactly the
enumerated-lane re-spend §4 exists to prevent, and no field of
§3 may be filled by enumeration.

## 3. Pre-registration template (blank; fill only on a grade-A arrival)

Copy verbatim into the instantiating batch's first seat file;
every field filled or the batch does not run. Angle brackets are
fields, not values.

```
SKIP-N PRE-REGISTRATION (instantiation of seat-723 skeleton)
Provenance: <verbatim quote + locator/date + authentication basis>
Intake class: <grade / LR cap / dedupe vs HINTS.md result>
Fields: S-a N=< >  S-b sequence=<pool, read order, filter, unit>
        S-c stride semantics=< >  S-d offset/base=< >
        S-e direction=< >  S-f termination=< >
        S-g output type/length=< >  S-h stage/order=< >
        S-i dummy example=<present/absent; consistent Y/N>
Tuple identity: <the S-a..S-h tuple stated in one line, counts only>
Dedupe verdict (§4): <NOVEL / DEAD-ENUMERATED / AMBIGUOUS + lane + seat refs>
Frozen-extract reconciliation: <relation to 56 real + 224 control
        frozen extracts, seat 692 row; identical / disjoint / superset>
Scope: exactly the landed tuple; zero neighbouring N, offset,
        sequence, direction, or stride-reading variants
Placement/output multiplicity: <enumerated count, frozen before
        any oracle contact; if 1, state 1>
Oracle cap: <hard count, frozen; truncated reported, never silent>
Controls: <matched negative controls, count + construction class,
        run/observed first; controls never searched as signal>
Stop rules: <cap reached / control failure = UNRUN not null /
        sealed-hit stop-and-report / dedupe ambiguity discovered>
Reporting: generated / duplicates / checked / real / control /
        truncated per seat; counts/hits only; lanes never summed
Authorisation line: <owner/coordinator line naming this batch;
        skeleton + landed parameter alone authorise nothing>
```

Template rules:

1. **One tuple, one batch.** The scope line is the whole
   mechanism. Any variant a seat wishes it could also try is a
   new parameter claim requiring its own landing, not a
   sensitivity check inside this batch.
2. **Cap before contact.** Oracle cap and output multiplicity are
   frozen in the pre-registration commit, before any checking.
   If the landed output needs placement multiplicity to be
   checkable at all, that multiplicity is enumerated and counted
   in the cap — it is not discovered mid-run.
3. **Controls first, failure = UNRUN.** Matched controls (same
   construction class, known-wrong by construction) are observed
   before real extracts are read as anything. A control failure
   voids the run as UNRUN, never as a null (seat 692 vocabulary).
   Control counts stay in their own lane and are never added to
   real counts or to the 660,133 gross.
4. **Sealed-hit / stop-and-report.** A hit, or key-shaped
   material arriving at any point, stops the batch immediately;
   nothing key-shaped is committed, printed, or copied into the
   repo. Counts only in every artefact.
5. **Null scope sentence.** A completed null closes exactly the
   landed tuple at exactly the searched placements, with
   deferred/unchosen variants (there should be none inside scope;
   neighbouring tuples are out of scope, not deferred) stated in
   the first sentence of the verdict. It does not close skip-N
   as a family, and it does not retroactively close the frozen
   56 + 224 design unless the reconciliation field says the
   tuple *is* that design.
6. **No hours until a measured rate.** Seat cost is stated in
   seats (seat 729 owns the cost table); run-time claims wait
   for a measured rate from an actual run, per ROSTER8.

## 4. Dedupe vs enumerated zoo/algebra dead lanes (the gate before any proposal)

A landed tuple that was already enumerated dead is priced state,
LR = 1, and the skeleton closes unfilled (seat 713 §4 arrival
table). Dedupe is **tuple-level, not family-level**: the question
is never "was skip-N tried?" but "was *this* S-a–S-h tuple, or a
tuple producing the identical index set over the identical
sequence with identical output handling, already checked?" Two
ledger lanes must be screened, in this order, plus the frozen
skip-N design itself.

### 4.1 Encoding zoo round 2 — `closed-null`, ENC-NULL-AS-ENUMERATED

Seat 692 row: seats 271–278, 83,432 oracle unsplit (incl.
seat-274 zero; seat-272 controls inside the 83,432, share
unstated), structural 6,300 signals in the structural lane
(never added to oracle counts), status `closed-null`, scope =
the zoo as enumerated, always quoted with the pixel-leg history
(seats 274/333 pixel legs PIL_MISSING/checked 0 in their batches;
batch-38 seat 371 re-ran the pixel leg in CI: NULL; seat-159
pixel check still NOT_RUN).

Screen:

- If the landed tuple's extraction is one of the zoo's enumerated
  encodings — same sequence construction, same stride/index set,
  same output handling, whatever vocabulary the author uses —
  verdict **DEAD-ENUMERATED**. Renaming is not novelty:
  "decimation", "every Nth", "stride", "column read", and
  "arithmetic-progression index set" describing the same index
  set over the same sequence are the same tuple. (This is the
  skip-N instance of the seat-536 §2 rename screen; seat 728
  owns the programme-wide screen.)
- The zoo's closure is scope-bound to its enumeration. A tuple
  demonstrably outside the enumerated set is not killed by the
  zoo row — but "demonstrably" is the operative word (see
  ambiguity rule below). The pixel-leg history must be quoted
  with any ENC-NULL citation; a dedupe verdict that leans on a
  pixel-dependent zoo leg inherits the seat-159 NOT_RUN caveat
  and cannot be stated as clean closure.
- Because the 83,432 is unsplit (controls inside, share unstated)
  and cross-seat overlap is unquantified programme-wide
  (seat 692 D7; no unique total exists), dedupe may not be argued
  from counts. It is argued from the enumeration manifest:
  tuple in manifest = dead; tuple provably disjoint from every
  manifest entry = novel on this lane; anything else = ambiguous.

### 4.2 Algebraic lanes — `conditional`, ALG-CONDITIONAL-ONLY

Seat 692 row: seats 281–288, 38,930 oracle unsplit (headline
corrected seat 436), 808 point checks in the relation lane,
synthetic 31,164 in the synthetic lane — three lanes, never
summed — status `conditional`, no interval derived.

Screen:

- Skip-N extraction is not algebra, but its index set *is* an
  arithmetic progression, and its output may be claimed to feed
  an algebraic relation. Both contact points are screened:
  (i) if the landed index set + sequence + output handling
  coincide with an algebraic-lane enumeration, that part is
  priced state under ALG-CONDITIONAL-ONLY scope; (ii) if the
  landed spec's second half is an interval/relation claim, that
  half inherits the algebraic row's conditional status — no
  interval has been derived on record, and a skip-N landing does
  not derive one. The extraction half and the algebra half are
  deduped and reported separately; neither borrows the other's
  status.
- `conditional` is not `closed-null`: the algebraic row does not
  kill a novel skip-N tuple, and a novel skip-N tuple does not
  upgrade or close the algebraic row. Synthetic-lane counts
  (31,164) and relation-lane counts (808) are never evidence
  about oracle coverage of the landed tuple.

### 4.3 Frozen skip-N design (56 real + 224 control) — `deferred`

The instantiating seat must state the landed tuple's relation
to the frozen extracts before proposing anything:

- **Identical**: the frozen design is the starting point, oracle
  cap moves from 0 only under the authorisation line, and the
  56/224 counts are quoted as published — not silently expanded.
- **Disjoint**: a fresh pre-registration (§3) is written; the
  frozen design stays deferred and untouched, and the new batch
  may not borrow its control construction without restating it.
- **Superset/subset/overlap**: the overlap is enumerated in
  counts before any run; overlapping extracts already frozen are
  not re-counted as new coverage, and the union is never quoted
  as unique coverage without a counts-only hash-set union in CI
  (seat 692 §1).

### 4.4 Ambiguity rule (fail-closed)

If dedupe cannot be settled from the manifests on paper —
manifest incomplete, tuple equivalence undecidable from the
landed wording, pixel-caveat leg load-bearing — verdict is
**AMBIGUOUS**: template stays closed, one formalisation seat is
proposed to settle the manifest question, and no run is proposed
in the meantime. Ambiguity never resolves in favour of running,
and a landed parameter's LR cap (≤ 10) is not spent twice: once
as "novel" for routing and again as evidence after a null.

### 4.5 Neighbouring dead lanes (screened, owned elsewhere)

For completeness of the instantiation checklist only: grey
residual (closed-null as enumerated; revival needs sourced axis
parameter + control-beating corroboration), generator families
(closed provenance-only), simulations as simulated (conditional,
not key-space closure), tail p ≥ 12 (dead), and mirror
(unrun, seat 722 skeleton; a reverse-direction skip-N tuple
must also be screened against the mirror tuple space so the
same index set is not run once as mirror and once as skip-N).
Seat 728 owns the full dead-lane screen; this seat asserts only
that a skip-N instantiation checklist omitting any of these is
incomplete.

## 5. Instantiation sequence (if and only if §2 + §4 pass)

1. Intake coding of the landing (seat 713 §8 worksheet): quote,
   dedupe vs `HINTS.md`, class/grade, LR cap, route. Aggregate
   LR = strongest single statement, never a product.
2. Dedupe seat (§4) returning NOVEL in writing, with lane refs.
   DEAD-ENUMERATED or AMBIGUOUS stops the sequence here.
3. Pre-registration seat filling §3 verbatim, committed before
   any oracle contact; caps and controls frozen.
4. Authorisation line naming the batch (late-run Batch 48
   precedence; pre-emption at a batch boundary if mid-roster).
   The landed parameter + this skeleton + a filled template,
   together, still authorise nothing without that line.
5. One bounded batch sized to the tuple: controls observed
   first, then real extracts to cap, counts-only reporting
   (generated/duplicates/checked/real/control/truncated),
   sealed-hit stop armed throughout.
6. Ledger entry: outcome coded closed-null (tuple scope only) /
   conditional / unrun per seat 692 vocabulary; gross updated
   only by the batch's own checked counts in the oracle lane;
   weights move only via the pre-committed LR accounting, never
   by narrative.

Estimated seat cost of the sequence itself (formalisation +
dedupe + pre-registration) is a small fixed number of seats;
seat 729 owns the cost table and any run-size pricing. No hours
are stated here.

## Verdict

Skip-N skeleton ready and unfilled: landed-parameter shape
defined as fields S-a–S-i (N, sequence, stride semantics,
offset/base, direction, termination, output, stage, dummy
example) from seat 713's Q-S1–Q-S4, with partial arrivals
(N-only, sequence-only, open stride/offset) routed to
formalisation only and axis sweeps explicitly forbidden; blank
pre-registration template (§3) with one-tuple scope, cap-before-
contact, controls-first/UNRUN-on-control-failure, sealed-hit
stop, and tuple-scoped null sentence; dedupe gate (§4) against
encoding zoo round 2 (`closed-null`, ENC-NULL-AS-ENUMERATED,
83,432 unsplit, pixel-leg history attached), algebraic lanes
(`conditional`, ALG-CONDITIONAL-ONLY, 38,930 / 808 / 31,164 in
separate lanes, never summed), and the frozen skip-N design
(56 real + 224 control, `deferred`, oracle cap 0), with
tuple-level (not family-level) identity, rename-is-not-novelty,
and a fail-closed AMBIGUOUS verdict. Route on any future
landing: late-run Batch 48 precedence, one bounded
pre-registered batch, authorisation line required — this
skeleton authorises no run, and no parameter has landed.
Weights K 6.4 / P 5.5 / N 88.1 carried verbatim, Δ = 0.
Candidates checked: **0**. Hits: **0**. NOT SOLVED.

## Next

1. Seat 728 screens this skeleton in the programme-wide
   dead-lane pass; seat 729 prices instantiation; seat 730
   synthesis records skeletons ready per slot, none instantiated.
2. If a skip-N parameter ever lands (breakdown, post reply, or
   otherwise): code it under seat 713 §8, then §2/§4 of this
   file, in that order; do not fill §3 before the dedupe verdict.
3. If nothing lands: skeleton archives unfilled with Batch 73;
   skip-N row stays `deferred`, trigger NOT FIRED, no re-draft
   on a calendar.
