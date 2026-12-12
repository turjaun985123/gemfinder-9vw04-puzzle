# Agent 724 — Rainbow-table skeleton for a landed lookup target (Batch 73)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Cumulative 610 agents, HEAD `6857fe0`, CI `48938885861` GREEN
(coordinator-supplied). Weights K 6.4 / P 5.5 / N 88.1 verbatim,
LR = 1, Δ = 0.

**LEDGER / DESIGN ONLY — SKELETON-READY, NOT INSTANTIATED,
NOT PRICEABLE TODAY.** No rainbow parameter has landed. On record
is theme only (`PUZZLE.md`: rainbow remarks, GIF, gradient-table
image, "Rainbow table my friend", textbook H/R1–R3 chain diagram;
"What the table should look up was never said"). Seat 713 §5 fixed
the missing slots — lookup target, hash function, searched space,
reduction/chain parameters, scale — and the questions (Q-R1–Q-R4)
that would fill them. This seat builds the template those answers
would land in. It authorises no table build, no lookup, no oracle
call, and no gated execution; a landed answer would authorise at
most *proposing* one bounded, pre-registered instantiation, and
any build remains an owner/coordinator line (cf. Gate B1 for the
solver build; no rainbow-build gate exists on record, so none may
be assumed). Counts/hits only; no candidate, fragment, scalar, or
key material anywhere below. No local build/lint/test/grind was
run; CI is judge. This file is the seat's only write; coordinator
commits.

Sources read: `agents/ROSTER8.md` header + Batch 73 section;
seat 713 (rainbow questions and arrival classes); Batch 72 README
(POST-READY-DRAFT, Gate A closed, Batch 73 next); `PUZZLE.md`
rainbow theme + contradiction 3.

## 1. Three referents — only one belongs in this skeleton

"Rainbow" has live rival referents, and conflating them is the
main way this slot gets mis-instantiated:

| Referent | Shape | Route |
|---|---|---|
| **(a) Literal rainbow table** | Time–memory trade-off inverting a named hash over a named space, chains alternating hash H and column-dependent reductions R_i | This skeleton |
| **(b) Colour lookup** | Grid colours map to something (a colour→value/ordering table) | Re-route to colour/grey-axis classification (seat 713 Q-R3); grey enumeration is exhausted, so no sweep without a new axis value. Not a chain mechanism; chain parameters are meaningless here |
| **(c) Metaphor / flavour** | "Rainbow" as imagery, or generic "look it up / precompute something" | Theme, LR = 1. A plain dictionary or hash-set lookup relabelled "rainbow" is a seat-536 §2 rename, not a new mechanism |

Two further distinctions inside (a), fixed now so intake cannot
blur them later:

- **Rainbow vs Hellman vs distinguished-points vs plain
  dictionary.** Only the rainbow variant needs per-column
  reductions R_1…R_t; Hellman reuses one reduction (loops
  possible), distinguished-points changes the endpoint rule and
  lookup shape, a dictionary has no chains at all. If a landed
  statement names a different variant, the chain/reduction fields
  in §3 are re-derived for that variant before pricing — they are
  not carried over by analogy.
- **Rainbow inverts a hash; it does not solve a discrete log.**
  If the landed target turns out to be a curve quantity rather
  than a digest of a searchable preimage, this skeleton does not
  apply and the statement re-routes (BSGS skeleton, seat 725).
  The puzzle's known verification oracle is **not** automatically
  the lookup target: no seat may promote "the thing we can check
  candidates against" into "the hash to invert" without a landed
  statement saying so. That promotion is exactly the solver-
  invented half seat 538 forbids.

## 2. Landed-parameter shape: what must arrive

A rainbow statement is a **parameter** only under seat 538's test
(quoted, slot-valued, new vs `HINTS.md`, authenticated author
capture), with seat 713's caps: partial ≤ LR 2, complete spec
≤ LR 10, both below the flip bars (20/30). For this slot,
"complete" means every P0 field below is filled by the statement
itself — not by solver default:

| # | Field (P0 = priceability-blocking) | Acceptable landed form | If absent / guessed |
|---|---|---|---|
| R-1 | **Lookup target** (P0): what digest/value is known, and what kind of preimage is sought | Target type + provenance (where the target value comes from), single target vs a set of targets, target encoding and any truncation | No lookup exists. Theme or partial at most |
| R-2 | **Hash function H** (P0): exact algorithm and composition | Algorithm, variant, iteration/composition count, input encoding (byte/text form, case, any fixed prefix/suffix/context), output truncation | A hash *name* alone is one axis (LR ≤ 2, seat 713). Encoding guessed by a seat silently changes every chain; a miss then proves nothing |
| R-3 | **Searched space P** (P0): the preimage set | Alphabet/format grammar, length(s), any fixed or constrained positions *as structure* (counts/structure only in artefacts; any literal material stays sealed), and a deterministic index↔element bijection | Cardinality N = \|P\| uncomputable ⇒ coverage, build size, and dominance (§5) all unpriceable |
| R-4 | **Stage / output shape** (P0): where the recovered preimage goes next | What the preimage *is* in the pipeline (final answer vs input to a named next step) and how a recovery is confirmed beyond the hash match | A hash match with no confirmation rule is an ungradeable event; false-alarm handling (§4) cannot be specified |
| R-5 | **Scale class** (P1): hand-sized vs computer-sized, rough table/chain magnitude (seat 713 Q-R2) | Order-of-magnitude class in author's words | Not blocking if R-1–R-4 land (scale is then *derived*, §4), but its absence leaves contradiction 3 ("no software" vs rainbow/BSGS) unresolved as wording |
| R-6 | **Referent separation** (P0): literal table vs colours vs both (Q-R3), literal/metaphor/not-used (Q-X1) | Explicit per-family answer | Ambiguous = theme until the stronger reading's quote is produced (seat 538) |

Fields R-1–R-4 + R-6 are the author's to supply. Everything in
§3 is *design* — solver/owner choices made after landing, which
carry no LR and must be labelled solver-chosen in any
instantiation, never retro-read as author intent.

## 3. Chain/reduction parameters required before any build is priceable

Given R-1–R-4, a build still cannot be priced until these are
frozen in the pre-registration. Each is a named blank in the
template (§6); "standard rainbow table" is not a value.

1. **Reduction family R_i.** Exact deterministic map from digest
   (plus column index i) into P: which digest bits/bytes are
   consumed, index arithmetic (modulo N vs rejection vs
   multiply-shift), table-index/salt input if multiple tables,
   and bias handling when N is not a power of two. Must be
   specified to bit level — two implementations differing here
   build different tables and cannot share endpoints. If the
   author supplied a dummy worked chain (Q-R4), R_i must
   reproduce it; if not, R_i is solver-chosen and the
   instantiation says so.
2. **Chain length t** (hash/reduction steps per chain) and
   **chain count m** per table, **table count l** (distinct
   reduction families/salts). These three, with N, determine
   coverage, storage, and lookup cost (§4); none is priceable
   in isolation.
3. **Startpoint generation.** Deterministic rule (seeded PRNG +
   seed, or strided index range), startpoint dedupe rule, and
   whether startpoints are stored or regenerable from the seed
   (storage vs rebuild trade-off, stated explicitly).
4. **Endpoint rule.** Fixed-length chains (store start+end) vs
   distinguished-points variant (endpoint predicate, min/max
   chain length, abort rule for over-long chains). Switching
   variant after pricing invalidates the price.
5. **Merge/collision accounting.** How merged chains are
   detected and counted during build (endpoint collisions),
   whether merged chains are kept, dropped, or regenerated, and
   the realised distinct-endpoint count reported (counts only).
   Coverage is computed from realised merges, not nominal m·t.
6. **Storage format.** Bytes per entry (start index + endpoint
   representation), sort/index structure for endpoint lookup,
   total bytes cap. Endpoint truncation, if any, with its
   false-alarm consequence priced in §4.
7. **Lookup procedure.** Column-scan order, per-table step cap,
   false-alarm regeneration rule and cap (endpoint match whose
   regenerated chain does not contain the target), and the
   multi-target rule if R-1 landed as a set.
8. **Budgets and stop rules.** Pre-registered caps: build
   evaluations, storage bytes, lookup steps, false-alarm
   regenerations, and abort conditions. No wall-clock figure
   until a measured rate exists (ROSTER8 seat-729 rule: no hours
   until measured rate where a run is involved) — budgets are
   stated in evaluations/bytes/steps, which are rate-free.

## 4. Pricing formulas (paper only; no puzzle numbers exist to plug in)

With N = |P|, m chains/table, t chain length, l tables:

- **Build work** ≈ l · m · t hash+reduction evaluations
  (minus early termination only if the endpoint rule has one).
- **Storage** ≈ l · m entries × bytes/entry (§3.6).
- **Coverage.** Distinct points per column shrink by merges:
  m_1 = m, m_{i+1} ≈ N·(1 − e^(−m_i/N)); single-table success
  P ≈ 1 − ∏_{i=1..t} (1 − m_i/N), combined over l tables as
  1 − (1 − P)^l under the usual independence approximation.
  For m·t ≪ N, P ≈ m·t/N. The instantiation must state the
  target P *before* choosing m, t, l — choosing them first and
  reporting whatever P falls out is not a design.
- **Lookup work** ≤ l · t(t+1)/2 hash+reduction steps plus
  false-alarm regenerations (each ≤ t steps), capped per §3.7.
- **A miss is not a null.** Coverage P < 1 by construction, and
  encoding/reduction mismatch (§2 R-2, §3.1) produces misses
  even at P ≈ 1. A completed lookup with no recovery is recorded
  as "not recovered at stated coverage under stated encoding",
  never as "preimage not in P", and moves no weight by itself.
  Only a recovery confirmed under R-4's rule is an event, and it
  routes to sealed-hit/stop-and-report, counts only.

## 5. Dominance check — the gate most likely to kill instantiation

A rainbow build is **not** justified merely because the hint
names one. For a *single* target with *no pre-existing table*,
build work (≈ P·N evaluations for coverage P, by §4) is the same
order as directly enumerating P and hashing each element — the
table buys fast *repeat* lookups, not a cheaper first answer.
Instantiation therefore requires one of these to be named in the
pre-registration, or the proposal fails closed:

- **Many targets / repeated lookups** against the same H and P
  (R-1 landed as a set, or a stated reuse), so build cost
  amortises; or
- **A pre-existing table** the parameter points to (then §3 is
  replaced by provenance/format-match verification: exact H,
  P, R_i, t, endpoint format, source integrity — a table built
  for a different encoding is worthless and unverifiable by
  sampling endpoints alone); or
- **A stated time-after-landing constraint** that direct
  enumeration cannot meet but precomputation-then-lookup can,
  with the constraint sourced, not asserted.

The same check compares against the other skeletons before any
build proposal: if P is small, direct enumeration dominates; if
the unknown is a bounded curve quantity, BSGS (seat 725) is the
mechanism and rainbow is a category error (§1); if P is the full
key space, no table is buildable and the statement is theme or
metaphor regardless of wording. Dead-lane screen: if P is a
space already enumerated dead (grey/generator/zoo/algebra lanes),
a rainbow table over it is a rename of priced state, LR = 1 —
dedupe against the negative ledger before pricing, exactly as
seat 713 requires for skip-N.

## 6. Instantiation template (blank; fill only on a landed parameter)

```
RAINBOW INSTANTIATION — pre-registration (one bounded batch)
Trigger:      quoted statement + locator/date + authentication
              + dedupe vs HINTS.md (seat 538 class/grade, LR cap)
Referent:     Q-X1 / Q-R3 answer verbatim class (literal table?)
R-1 target:   type / provenance / single-or-set / encoding
R-2 hash H:   algorithm / composition / input encoding / truncation
R-3 space P:  grammar / lengths / N = |P| (formula shown) / bijection
R-4 stage:    preimage role / confirmation rule beyond hash match
Dominance:    many-targets | existing-table | time-constraint (named)
              + comparison vs enumeration / BSGS / dead-lane dedupe
Design (solver-chosen, no LR):
  R_i family (bit-level) / t / m / l / target coverage P
  startpoint rule + seed handling / endpoint rule / merge policy
  storage bytes/entry + total cap / lookup + false-alarm caps
Controls (run first, §7): positive / negative / false-alarm
Budgets:      build evals cap / storage cap / lookup steps cap
              (no hours until measured rate)
Stop rules:   cap breach, control failure, encoding ambiguity,
              claimed recovery -> sealed-hit/stop-and-report
Reporting:    counts/hits only; miss = coverage-qualified, not null
Authorisation: owner/coordinator line for build, separate line
              for lookup; this template authorises neither
```

Arrival routing, pre-committed (from seat 713 §5): target + hash
+ space (+ scale) new ⇒ grade-A candidate, LR ≤ 10, route here
for a *proposal*; target only or hash only ⇒ partial, LR ≤ 2,
formalisation only, open fields named, no axis sweep (no trying
hashes until one "works", no trying spaces); colours answer ⇒
§1(b) re-route; repeat imagery ⇒ theme, LR = 1; not-used/metaphor
⇒ negative per seat 713 §2, capped shared Δ at most.

## 7. Controls required before any real lookup

Per shared instantiation rules (seat 727 owns the general form;
rainbow-specific instances fixed here):

- **Positive control:** a synthetic target generated from a
  dummy preimage inside P under the frozen H/encoding/R_i,
  planted before build; lookup must recover it. Proves the
  chain/reduction/endpoint plumbing end-to-end. Dummy material
  only, never key-shaped, never committed.
- **Negative control:** a synthetic target whose preimage is
  outside P; lookup must miss *cleanly* (false alarms bounded by
  cap, no spurious "recovery"). Distinguishes a working miss
  from a broken lookup — without it, §4's miss semantics are
  uninterpretable.
- **False-alarm control:** endpoint-collision behaviour observed
  and counted against the §3.7 cap, so a real lookup's
  regeneration count is read against a known baseline.
- **Determinism check:** rebuild (or partial rebuild) reproduces
  identical endpoint counts/manifest hash; counts only in
  artefacts. A table that cannot be reproduced cannot be priced
  or trusted.
- Control failure aborts the instantiation; it is recorded as
  failure-of-pipeline, never as evidence about the puzzle
  (Batch 71 negative-control semantics). CONTROLS-OPEN-CARRIED
  stands programme-wide; these controls are designed here, run
  only inside an authorised instantiation.

## Verdict

Rainbow-table skeleton **ready and uninstantiated**: the three
referents are separated (only a literal hash-inversion table
belongs here; colours re-route, metaphor/rename is theme), the
landed-parameter shape is fixed (R-1 target, R-2 exact hash +
encoding, R-3 searched space with computable N, R-4 stage/
confirmation, R-6 referent separation — all author-supplied,
partials capped LR ≤ 2, complete ≤ LR 10), the eight
chain/reduction design parameters that must freeze before any
build is priceable are named (reduction family bit-level, t/m/l,
startpoint rule, endpoint rule, merge accounting, storage
format, lookup/false-alarm procedure, rate-free budgets), pricing
is stated as formulas with coverage-qualified miss semantics,
and a dominance check is pre-committed: single-target rainbow
with no existing table does not beat direct enumeration, so
instantiation needs many-targets, an existing table, or a
sourced time constraint — plus dead-lane dedupe — or it fails
closed. Today no field is filled: **not priceable, no build or
lookup authorised, no weight movement.** Weights K 6.4 / P 5.5 /
N 88.1 verbatim, Δ = 0. Candidates checked: **0**. Hits: **0**.
NOT SOLVED.

## Next

1. Seat 730 synthesis: this skeleton joins 722/723/725/726 as
   ready-per-slot; seat 729 prices instantiation in seat-class
   only (no hours until measured rate).
2. If a rainbow statement ever lands (breakdown, post reply, or
   otherwise): classify under seat 713 §5 / §6 above as one
   answer event; fill the template only from the statement;
   dominance check before any build proposal; build and lookup
   each need their own owner/coordinator line.
3. If nothing lands: skeleton archives with Batch 73; no
   re-draft on a calendar, no parameter invented to fill it.
