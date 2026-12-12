# Agent 725 — BSGS skeleton: template for a landed bound/range (Batch 73)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Cumulative 610 agents, HEAD `6857fe0`, CI `48938885861` GREEN
(coordinator-supplied). Weights K 6.4 / P 5.5 / N 88.1 verbatim,
LR = 1, Δ = 0.

**LEDGER / DESIGN ONLY — no flip path, no mechanism run.** No
parameter has landed, so nothing below is instantiated. This
file is a pre-registration template: it fixes, in advance, what
a landed BSGS bound/range would have to contain, how it would
be priced and controlled, and which gates would still stand
between it and any build or run. It authorises no build, no
benchmark, no session, and no search. Counts/hits only; no
candidate, fragment, scalar, or key material anywhere in it.
No local build/lint/test/grind was run; CI is judge. This file
is the seat's only write; coordinator commits.

Sources read: `agents/ROSTER8.md` header + Batch 73 section;
seat 713 §6 (BSGS slots: unknown / range width / anchor /
scale; Q-B1–Q-B4 and arrival classes); Batch 70 README +
seat 696 (readiness NOT READY — PRICEABLE-ONLY, Gate B NO-GO,
solver UNBUILT); Batch 72 README (POST-READY-DRAFT, Gate A
CLOSED, nothing published); seat 673 (Gate B1/B2, G8/G9/G11,
late-run 46 → 47 hard chain); seats 283/284/285/289 (prior
BSGS/kangaroo lane: containment failure, width ceilings,
shape triggers, rectangle tiling). Seat 727 owns shared
instantiation rules and seat 729 the cost table; where this
skeleton touches those, it states the BSGS-specific instance
only and defers to them on conflict.

## 1. State the skeleton is written against

- On record, BSGS is **theme only**: Shanks meme (2025-01-06),
  BSGS "very important here" (2025-01-13), against "no
  software, just your Brian" (2025-01-09) — PUZZLE.md
  contradiction 3. "No reduced key range has been published."
  No unknown, width, anchor, step, or scale has ever been
  stated (seat 713 §6).
- The derivation lane already ran and closed on
  **containment, not width** (seat 283): narrow sets are
  cheap on paper; no route evidenced that the scalar lies in
  any of them. Seat 284's metadata bridges failed the same
  way. A landed parameter is therefore not a refinement of a
  derivation — it is the missing containment input itself,
  and the skeleton treats it that way: the author's statement
  is the containment claim, to be tested by exactly one
  bounded search of exactly the stated set, never widened
  by a seat.
- Prior width discipline, carried into §4: pre-registered
  run ceiling `W ≤ 2^90`, refuse `W > 2^110` (seats 046/173/
  180 via 283); `W = 2^100` GO only if evidenced (284);
  owner-PC kangaroo classes `W ≤ 2^80` / `2^80 < W ≤ 2^86`
  owner ruling / `W > 2^88` owner-only NO-GO, deterministic
  BSGS preferred below ~`2^54` (285). These are historical
  pricings, not standing authorisations; §4 reconciles them
  as classes, and no class converts to hours without a
  measured rate (§5).
- Gate state (Batch 70/72, seat 673): Gate B1 ABSENT, solver
  UNBUILT, G8/G9/G11 OPEN, Gate B2 ABSENT; Batches 46/47
  GATE-CLOSED-SKIP, late-run eligible in hard order 46 → 47.
  Nothing in Batches 71–72 changed this.

## 2. Landed-parameter shape: the template fields

A BSGS statement instantiates this skeleton only if intake
(seat 538 via 713 §6/§8) classifies it grade-A candidate:
quoted, slot-valued, new vs `HINTS.md`, authenticated.
The instantiation record must fill every field; an empty
field is a named gap that routes to formalisation, not a
value a seat may supply.

| # | Field | Required content |
|---|---|---|
| F1 | Provenance | Verbatim quote, locator/date, author-account authentication, dedupe vs `HINTS.md`; intake class/grade and LR (complete spec ≤ 10, partial ≤ 2 — below flip bars 20/30 either way) |
| F2 | Unknown | What is solved for, in the author's terms mapped to one formal quantity: the scalar itself, an offset from a known point, or the index `x` of an arithmetic progression. "BSGS" naming no unknown is theme |
| F3 | Set shape `S` | Closed form, one of: interval `[a, a+W)`, upper bound `[0, W)`, centred interval, AP `r + s·x, x ∈ [0, W)`, or a small union (`J` named). Shape is not negotiable downstream: measure without shape does not qualify (285 trigger spec) |
| F4 | Anchor | The known point the interval is measured from, exact or explicitly order-of-magnitude. Width without anchor, or anchor without width, is partial (713 §6) and does not instantiate |
| F5 | Width / bound | `W` exact, or a stated bound class (bit-length, decimal magnitude) with inclusivity fixed (`<` vs `≤`, both endpoints). An order-of-magnitude width instantiates only as the widest set the wording licenses, priced as such — never the narrowest |
| F6 | Multiplicity `F` | Number of equally-licensed variants of `S` the wording admits (endpoint readings, sign/branch, unit readings). Effective width is `F·W`; the `log2 F` tax is paid before pricing (283), and variants are enumerated in the record, not discovered mid-run |
| F7 | Containment basis | Which sentence of the statement asserts the unknown lies in `S`, quoted. Inference by a seat ("the range probably means…") is not containment and downgrades the record to partial |
| F8 | Scale / locus | Hand-sized vs computer-sized as stated (713 Q-B3), and how the statement sits with contradiction 3. Recorded for the ledger; scale wording never substitutes for F4/F5 |
| F9 | Dummy example | Author's worked example on invented data if supplied (713 Q-B4), checked for consistency with F2–F5 on paper. Inconsistency = formalisation stop, not seat-side repair |
| F10 | Failure reading | Fixed in advance (§6): a completed null kills exactly `S` as instantiated (all `F` variants), nothing wider and not the BSGS theme |

Partial shapes and their routes, pre-committed (extends
713 §6; all LR ≤ 2, formalisation only, checking 0):

- **Width only / anchor only / bit-length only** → partial;
  open slot named; no sweep over the missing axis, no
  assumed anchor at 0 unless the wording states an upper
  bound (which is F3 `[0, W)`, a complete shape, not an
  assumption).
- **AP step without index range, or range without step** →
  partial; the transform in 285 (T2) needs both.
- **Union with `J` unstated or large** → not BSGS-shaped;
  re-route to intake as theme/partial. Fragment-union sets
  belong to the MITM lane (Run A), not this skeleton (285).
- **Metaphor with named halves** (713 Q-B2) → re-route to
  the named split's slots; this skeleton does not absorb it.
- **Repeat of "very important" / meme / algorithm name** →
  theme, LR = 1, skeleton not instantiated.
- **"Not used / metaphor, no referent"** → negative; ledger
  update, capped shared Δ at most (713 §8); skeleton stays
  uninstantiated and is not re-drafted on a calendar.

## 3. Instantiation sequence (if and only if F1–F10 fill)

One bounded, pre-registered batch sized to the mechanism
(ROSTER8 pre-emption rule; seat 727 shared rules). Steps in
order; each step's output is a record, and a stop at any
step is a verdict, not a failure to be routed around.

1. **Intake + formalisation.** Code the statement under
   seat 538 §3; fill F1–F10; a second seat independently
   reproduces the set arithmetic (width, `F` tax, endpoint
   count) from the quote alone. Disagreement on `S` =
   ambiguous = partial until the stronger reading's quote
   is produced; no seat picks the convenient reading.
2. **Dead-lane screen.** Dedupe `S` against priced state:
   seat 283/284 conditional rows (a landed set identical to
   a row already searched or already null as enumerated is
   priced state, LR = 1), small-scalar/date-seed nulls, and
   the grey-decimal-bound row (width fits, containment was
   absent — a landed statement supplying that containment
   is new; the digits alone are not). Seat 728 owns the
   screen; this step records its result for `S`.
3. **Pricing in class terms (§4)** and a gate proposal
   (§5). Pricing proposes; it authorises nothing.
4. **Build — only under a Gate B1 line naming this variant**
   (§5), with synthetic controls (§6) CI-green on the exact
   commit before any real input exists.
5. **Benchmark (G9-shaped) and session approval
   (G11-shaped)** for the declared scope/window, in that
   order, exactly as the MITM chain requires (673 §4).
6. **Run, or recorded non-run.** Counts only; sealed-hit /
   stop-and-report on any hit or relation hit; null read
   per F10. No extension, widening, or second set under the
   same approval — a wider `S` is a new parameter and a new
   pre-registration.

## 4. Pricing classes (no hours until measured rate)

Deterministic BSGS on width `W` costs ~`√W` baby steps
(stored) plus ~`W/m` giant steps at baby size `m`; the
time–memory point is chosen at build-spec time and frozen
in the record. Kangaroo/DP trades the deterministic null
for low memory and is the wrong tool where a proof of
absence is the point (285). Classes below reconcile the
283/284/285 ceilings; they price the *proposal*, and the
owner line in §5 decides.

| Effective width `F·W` | Class | Skeleton reading |
|---|---|---|
| `≤ ~2^54` | Deterministic BSGS, small | Cheapest decisive test; null proves absence in `S`. Still gated (§5) — smallness waives no gate |
| `2^54 – 2^80` | Deterministic BSGS or kangaroo | Owner-PC territory per 285; choice BSGS-vs-kangaroo fixed in pre-registration by whether the null must prove absence |
| `2^80 – 2^86` | Owner ruling | Weeks-class on owner PC (285, planning model); proposal must state memory point and checkpointing, not hours |
| `2^86 – 2^90` | At pre-registered ceiling | Inside 283's `2^90` ceiling, outside 285's owner-only comfort: proposal must name whose hardware and what spend, or not be made |
| `2^90 – 2^100` | Evidenced-only | Above the standing ceiling; GO only on grade-A containment plus explicit owner decision (284). Default: do not propose |
| `> 2^100`, refuse `> 2^110` | NO-GO | Negative-EV territory (180/283/284). A landed width here is recorded, LR booked, and not searched; it does not license splitting `S` into searched subsets hoping for luck |

Two pricing guards: (i) `F` is inside the width — a narrow
`W` with many licensed variants prices at `F·W`, and
shrinking `F` by seat-side reading choices is forbidden
(step 1); (ii) no exponent in this table is a time. Hours
exist only after a G9-shaped measured rate for the built
variant at its declared thread count (673 §5), and only
for that scope.

## 5. Relation to solver-build Gate B1 — the load-bearing section

The existing Gate B1 is **not** a generic "build a solver"
gate. As defined (seat 582 via 673 §1) it commissions one
compiled solver, one declared variant, recommended scope
Option 2 A+R1 — the MITM fragment-rectangle solver for
Run A+R1, with its frozen inputs (F=169 extracts,
placements p=2..9), synthetic recovery + negative control +
checkpoint/sealed-hit legs CI-green. Late-run Batch 46
(seats 451–460) is that commission's execution vehicle;
Batch 47 behind it is the B2/G11 session. A landed BSGS
bound/range interacts with that structure in exactly three
ways, and conflating them is the error this skeleton exists
to prevent:

1. **A landed parameter does not open Gate B1.** Intake
   grade-A caps at LR ≤ 10, below both flip bars (713 §1);
   it authorises *proposing* the bounded batch of §3, whose
   build step still needs an owner line naming the BSGS
   variant and scope. Silence, the standing order, and this
   skeleton are none of them that line (673 §1, same rule).
2. **A B1 line for the MITM solver does not cover a BSGS
   interval solver, and vice versa.** The input shapes
   differ (fragment rectangle union vs interval/AP `S`),
   so the variant, flag contract, census assertion, and
   null meaning differ. Shared components — compiled loop,
   x-only baby lookup, exit-code table 0/2/3/4/5,
   checkpoint/resume, sealed-hit protocol (673 §3) — are
   reusable *in principle*, and seat 289's negation tiling
   is BSGS-shaped machinery already designed for the
   rectangle; but reuse is an implementation claim that
   must re-pass G7/G8-shaped legs (variant integrated
   end-to-end, synthetic recovery + negative control
   CI-green on the exact commit) for the interval variant.
   It is never inherited by assertion. If both commissions
   are ever live, each keeps its own scope line; neither
   approval widens the other, and a BSGS run is not a
   Run A substitute nor Run A a BSGS substitute — their
   nulls kill different sets (F10 vs the F=169 union).
3. **Build ≠ run, again.** Even with a BSGS-named B1 line
   and a built, CI-green variant, the run needs its own
   G9-shaped benchmark (window declared before the
   benchmark; FAIL/CONDITIONAL stops for a new decision,
   never a silent scope change) and G11-shaped session
   approval naming scope, window, caps, and reading rules
   (673 §§2–3). B1 approval alone authorises no real run —
   for this variant exactly as for the MITM one.

Sequencing note: if a BSGS parameter lands while Batches
46/47 remain gated, §3's batch pre-empts per the ROSTER8
rule (parameter-bearing statement → sealed-hit/stop first,
then one bounded pre-registered batch, then resume), but
pre-emption moves the *proposal* forward, not the gates:
steps 4–6 still wait for their owner lines, and the batch
records GATE-CLOSED-SKIP for any step whose line is absent
rather than simulating it.

## 6. Controls and reading rules (fixed before any build)

- **Synthetic planted recovery:** planted unknowns at both
  endpoints of `S`, interior, and — for AP shape — index 0
  and `W−1`, recovered exactly through the full pipeline
  (lookup, reconstruction, range check, verification),
  counts only, CI-green on the exact commit. Boundary
  plants are mandatory: endpoint inclusivity (F5) is where
  interval searches silently lose the answer.
- **Matched negative control:** identical procedure on a
  disjoint/shifted set of the same width and shape must
  return null (283's control design). A control that
  "finds" something, or a pipeline that cannot run the
  control, blocks the real run — width alone earns nothing.
- **Relation hits are not discarded:** a verified match
  outside `S` is RELATION_HIT (exit 2 class, 673 §3),
  stop-and-report, sealed-hit rule; sign/branch never
  decides hit-vs-relation, the range check does (289).
- **Null reading (F10):** a completed null kills exactly
  `S` as instantiated — that anchor, that width, all `F`
  variants searched. It does not kill BSGS-as-theme, a
  wider or shifted set, or any other slot; and it is
  booked as a conditional-lane closure, never summed into
  a unique-candidate total. An incomplete/paused run is
  inconclusive, never a null (285, kangaroo form; same
  rule deterministic: coverage fraction stated, absence
  claimed only at full coverage).
- **No key-shaped material** in fixtures, logs, or the
  record; synthetic plants are invented values, and the
  real target is contacted only by the approved run itself
  under its session line.

## Verdict

BSGS skeleton ready and uninstantiated: landed-parameter
shape fixed as fields F1–F10 (unknown / set shape / anchor /
width / multiplicity / containment basis / scale / dummy
example / failure reading), partial shapes pre-routed to
formalisation at LR ≤ 2, instantiation sequenced as one
bounded pre-registered batch, pricing reconciled into
width classes from the 283/284/285 ceilings with the `F`
tax inside the width and no hours without a measured rate,
controls fixed (endpoint plants, matched disjoint control,
relation-hit and null readings). Relation to Gate B1
stated without blur: a landed parameter opens no gate; the
existing B1 commission is the MITM Run A+R1 solver and
neither covers nor is covered by a BSGS interval variant,
whose build needs its own owner line and whose run needs
G9/G11-shaped benchmark and session approval after it.
**No build authorised, no mechanism run, no parameter
landed.** Weights K 6.4 / P 5.5 / N 88.1 carried verbatim,
Δ = 0. Candidates checked: **0**. Hits: **0**. NOT SOLVED.

## Next

1. Seat 727 (shared instantiation rules) and seat 729 (cost
   table) may cite §§3–4 as the BSGS instance; seat 730
   synthesis records skeleton-ready / none instantiated.
2. If a BSGS parameter ever lands (breakdown, post reply,
   author statement): intake under 713 §8, fill F1–F10,
   propose the §3 batch; gates per §5, in order, by name.
3. If none lands: this skeleton archives with Batch 73;
   no weight movement, no re-draft on a calendar, BSGS
   remains theme at LR = 1.
