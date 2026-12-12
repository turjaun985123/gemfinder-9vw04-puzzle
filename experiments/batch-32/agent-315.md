# Agent 315 — Negative-control re-proof: wrong fragment returns null under negation tiling (CI, counts only)

**Candidates checked: 0. Hits: 0. NOT SOLVED. Unverified until CI
runs `tools/ci/check_315_mitm.py`** (synthetic only, hard cap 20,000
synthetic checks, counts only, not run locally — CI is the judge).
No author contact, no shared file edited, no commit from this seat,
no real fragment/candidate/scalar generated, checked, or printed.

Sources read: `agents/ROSTER4.md` (Batch 32 roster),
`experiments/batch-21/agent-208.md` (untiled negative control),
`experiments/batch-29/agent-289.md` + `tools/ci/check_289_alg.py`
(negation tiling, toy-scale proof), `experiments/batch-30/agent-296.md`
(gate table: G3 negative control PASS untiled, G7 tiling-integrated
OPEN), `experiments/batch-30/agent-300.md` §Batch 32 (entry gate).

**Sibling status at writing:** `experiments/batch-32/` was empty —
seats 311–314 and 316–320 had not landed. In particular seat 312's
re-freeze decision (tiling integrated vs frozen untiled spec stands)
is unknown to this seat. This re-proof therefore tests the **tiled**
shape, which is the stricter obligation: the untiled null is already
CI-proven (seat 208, 11,895 checks, batch-21 CI), and agent-296 §2
requires the negative control re-proven under tiling before a tiled
null means anything. If 312 freezes the untiled spec, this seat's
green is surplus evidence, not a contradiction; if 312 integrates
tiling, this seat discharges the negative-control component of G7.
Nothing below asserts sibling results.

## 1. What was actually unproven before this seat

Three gaps, each named in the prior record, none closed by 208+289:

1. **Union, not single fragment.** Seat 208 searched one wrong
   rectangle; seat 289 searched one decoy offset. The real run
   searches a union (F = 169 × p = 2..9). A solver bug that leaks
   across fragment slots — wrong base applied to a centre stream,
   fragment identity dropped in aggregation — is invisible to a
   single-fragment control and fatal to a union null.
2. **Tiled centre enumeration.** Under negation tiling the searched
   set per fragment is centres ± inclusive baby, whose coverage
   overshoots the rectangle (boundary row/column, top/bottom
   streams). Seat 208's mod-D null argument was for the untiled
   rectangle; it does not transfer automatically (agent-296 G7).
3. **Counter discipline.** Seat 289's `solve()` silently `continue`d
   past out-of-rectangle candidates. In the real solver a verified
   out-of-rectangle candidate is the RELATION_HIT-shaped outcome
   (agent-296 §2: classification by range check, not sign) and must
   surface, never be dropped; and a null is only a null if
   **completed centres == planned centres** — an early exit that
   returns nothing is indistinguishable from a completed null
   without that accounting.

This seat's script closes exactly these three, at seat-289 geometry
for comparability (64×36 rectangle, D = 1000, W = 36, blocks
U×V = 16×9, inclusive baby 17×10 = 170, 10 diagonal-pair centres).
It does not re-prove planted recovery as a lane (seat 314), census
(seat 311), checkpointing (seat 317), or solver existence — no
solver exists in repo (agent-296 G8 OPEN), and a green here does
not authorise an owner-PC run (G11, owner-gated).

## 2. Why every null in the script is deterministic

Coverage offsets are centre ± baby with centre j ∈ {0,9,18,27,36}
and baby j0 ∈ [0,9], so every coverage offset has residue mod D in
[−9, 45] (i.e. {991..999} ∪ {0..45}), and coverage span is
[−9, 64045] (asserted in-script, leg A). A raw x-match against a
searched fragment with base `a'` occurs iff the synthetic target
scalar equals `a' + c ± b` for some centre/baby pair (mod-n wrap is
impossible at these magnitudes: all quantities are ~10⁶, nowhere
near n). So raw-null follows from disjointness of the target from
`a' + coverage`, which the five wrong-fragment shifts guarantee two
independent ways:

| Wrong shift | Mechanism | Disjointness |
|---|---|---|
| +500, −500 (D/2) | residue | shifted coverage residues [491,545] vs planted residues [0,35] and gap residue 250 |
| +250000, +500000 | magnitude | smallest candidate A+249991 exceeds largest planted/gap scalar A+63250 |
| −250000 | magnitude | largest candidate A−185955 is below smallest planted scalar A |

These are the synthetic analogues of seat 208's far-shift rule
(wrong fragment differing in an early character, supersets provably
disjoint). **Adjacent fragment values r ± 1 are deliberately not
used as controls**, here or in the owner-PC pre-flight: their
free-checksum supersets overlap the true set by
(2³²−1)/2⁴⁰ ≈ 0.0039 scalar units per interval (leg E asserts
0 < overlap < 0.004), so a raw collision against r ± 1 can be
correct solver behaviour and would make the control uninterpretable.
A control whose failure might be correct behaviour proves nothing.

## 3. Legs and pre-registered reading (fixed before any CI count)

97 fragment searches, 970 planned centre lookups, plus coverage and
arithmetic legs; total synthetic checks counted by the script under
the 20,000 cap, exact total printed by CI.

- **A coverage:** all 2,304 rectangle cells are centre ± baby;
  baby = 170, centres = 10, coverage span [−9, 64045] asserted.
  This is the sensitivity pairing seat 208 §1 demands: a negative
  control alone proves nothing, because a dead solver returns null
  for everything.
- **B union controls (the seat's core):** 7 planted synthetic
  scalars — minus-branch block, plus-branch block, top row, bottom
  row, boundary column i = 32, corner (0,0), far corner (63,35).
  Per planted scalar: (i) positive union of 6 fragments (5 wrong +
  true, true slot rotating) must recover exactly the planted scalar
  in-rectangle, zero verified-out, every wrong slot raw-null
  individually (per-fragment raw counts, so a wrong fragment cannot
  hide inside a union total), completed == planned == 60 centres;
  (ii) wrong-only union of 5 fragments, same target, must return
  **triple zero** — raw_x = 0, verified_in = 0, verified_out = 0 —
  with completed == planned == 50 centres. Triple zero is stronger
  than seat 208/289 nulls: not merely "no hit", but no raw x-match
  and no overshoot verification anywhere in the wrong union.
- **C wrong target:** gap-residue (250) synthetic targets at
  i ∈ {0, 21, 63} against true + all wrong fragments: triple zero,
  completed == planned. The solver searches the declared sets, not
  merely something pubkey-shaped (seat 206 negative-leg shape,
  under tiling).
- **D overshoot classification:** synthetic scalars A−9
  (centre (16,0) − baby (16,9)) and A+64045 (centre (48,36) +
  baby (16,9)) lie in coverage but outside the rectangle. Each must
  surface as exactly that scalar in verified_out, verified_in
  empty, raw ≥ 1. This is the false-negative twin: the outcome
  seat 289's script discarded must be counted and classified by
  range, not sign, and never mislabelled an in-rectangle hit.
- **E arithmetic:** accidental-membership exponent 58⁻³⁶ ≈ 2^−210.9
  per fragment-placement; union bound at the censused F = 169
  (agent-296; seat 208 used F = 210), 8 placements, x-only factor
  2: below 2^−199 — a post-oracle hit remains decisive regardless
  of controls, and a wrong-fragment return in pre-flight is a
  caught bug, not bad luck. Adjacent-overlap and superset-widening
  (p = 9, < 1.002) bounds asserted per §2.

**Reading, pre-registered:** green ⇒ G3 is re-evidenced under
tiling and the negative-control component of G7 (agent-296) is
discharged at toy scale; G7 as a whole still needs 314's planted
recovery at the re-frozen spec and the integrated solver self-test.
Red on any B(ii)/C assertion ⇒ the tiled solver design's null is
not trustworthy and no real union may be spent until the failing
leg is green; red on D ⇒ classification/reporting bug of exactly
the seat-179 shape; red on A/B(i) ⇒ sensitivity failure, nulls in
the same run are void as evidence. Labels are not to be retuned
post hoc to make a red run pass.

## 4. Protocol this fixes for the owner-PC pre-flight

Restating seat 208 §3 under tiling, as the gate the built solver's
self-test must pass before any real run (whoever builds it, seat
312's spec decision governing):

1. Positive planted recovery and wrong-fragment null at the **same**
   geometry, placement class, and union size; one without the other
   is not evidence.
2. Wrong fragment differs in an **early character** (far shift,
   supersets disjoint); r ± 1 never used as the control (§2).
3. Three counters reported separately — raw x-matches,
   verified-in-rectangle, verified-out-of-rectangle — plus
   completed vs planned **centre** counts; exit-0 null requires
   completed == planned and all three counters zero on the control.
4. Any non-null on the wrong-fragment/wrong-target control, or null
   on the positive/overshoot control, stops the run: solver bug
   until proven otherwise. Census control extracts (M/G/N/shuffled)
   remain attribution baseline only, never solver negative controls
   (seat 190/208 ruling stands) — their relation to the real target
   is unknown, which is precisely what a control must not be.

## Candidates checked / Hits

Real candidates checked: **0**. Synthetic checks: **CI will count**
(cap 20,000; 97 fragment searches / 970 centre lookups by design).
Hits: **0**. NOT SOLVED. This seat searched nothing real, contacted
nobody, edited no shared file, and committed nothing.

## Verdict

The negative control is now specified and scripted for the shape
that actually matters if tiling is integrated: wrong-fragment
**union**, tiled centres, triple-zero counters, completed ==
planned accounting, overshoot classification by range — with every
null deterministic by residue/magnitude disjointness and the
adjacent-fragment trap explicitly excluded. **Unverified until CI
runs it.** Even green, it changes no cost, prior, or gate beyond
G3-under-tiling / G7's negative component: solver unbuilt, Run A
not started, owner approval still the binding gate.

## Next step

Coordinator: wire `check_315_mitm.py` into the Batch 32 CI round
and report its counts verbatim; seat 320's gate table records G3
as re-evidenced-under-tiling only on green, and G7 as still open
pending 314 + integrated solver. Owner-PC pre-flight, if a solver
is ever commissioned, must implement §4 verbatim — a tiled null
without this control green at solver scale closes nothing
(agent-296 §3).
