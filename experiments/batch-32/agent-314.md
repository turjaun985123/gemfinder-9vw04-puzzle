# Agent 314 — Synthetic planted-fragment recovery re-proof under the proposed re-frozen spec

**Candidates checked: 0 real. Hits: 0. NOT SOLVED.** Synthetic only:
every scalar/fragment/target in this seat is planted from a public
label in the script; recovering one is a pipeline proof, labelled
`recovered_synthetic` / `hits=0` in every output line. Script:
`tools/ci/check_314_mitm.py`, pure stdlib, hard cap 20,000 synthetic
checks, counts only, **not run locally — CI is the judge** and will
count the checks. No author contact, no shared-file edit, no commit.
Sources: seat 210 (frozen spec + §3 gates), seat 289 (negation
tiling), seat 296 (tiling amendment + gate table, G7), seats
201/206 (untiled synthetic proofs), batch-21/29 READMEs (CI counts).

## What this seat re-proves, and why

The untiled solver is already CI-proven: batch 21 GREEN
(`48925898510`, seat 201: 10,657 and seat 206: 15,670 synthetic
checks, real candidates 0). Negation tiling is CI-proven only at
toy-rectangle scale: batch 29 GREEN (`48931520740`, seat 289: 4,518
checks). Seat 296's amendment therefore left gate **G7 open**: the
206-shape end-to-end pipeline, the 208-shape negative control, the
planned-count accounting, and the classification rule all change
under tiling, and toy-scale leg B does not discharge them. This
seat is the synthetic leg of that re-proof, against the proposed
re-frozen spec = seat 210 as amended by 289/296. It does not by
itself re-freeze anything: a green CI run is evidence toward
adopting the amendment; the compiled solver, census preflight,
benchmark, and owner approval gates are untouched here and remain
exactly as seat 296 left them (real run still NO-GO).

The three deltas under test, integrated in one solver rather than
asserted separately:

1. **Inclusive-grid baby set** `{i0·step_r + j0 : 0≤i0≤U, 0≤j0≤V}`,
   size `(U+1)(V+1)`, x-only keys, duplicate x retained. The
   boundary row/column is load-bearing (289 §1): a half-open baby
   set silently loses the reflected block's edge and voids a null.
2. **Diagonal centres**: main centres pair a south-west block
   (minus branch) with the north-east block (plus branch), plus
   top-row minus-only and bottom-row plus-only centres, enumerated
   incrementally. Planned centres are exact integer accounting,
   `Σ_classes ceil(A/2)·(C+1)` with `A=ceil(count_i/U)`,
   `C=ceil(width/V)`; every solve asserts completed = planned, so
   a null leg proves it enumerated, not merely returned nothing.
3. **Classification by membership, not sign** (289 §1, 296 §2):
   verified + in-rectangle ⇒ HIT-class, verified +
   out-of-rectangle ⇒ RELATION-class, both signs reconstructed and
   range-checked, fragment filter diagnostic and never gating a
   pubkey-exact recovery. Under the untiled wording a minus-branch
   in-rectangle recovery would have been misreported as a relation
   hit; the branch leg below asserts it is HIT-class.

## Legs (pre-registered reading, fixed before any CI count)

- **real_geometry p=2,5,8,9** (the seat-210 self-test placements):
  planted synthetic 256-bit scalar, real 52-char WIF round-trip,
  36-char fragment extraction, `R=1`, integral step, constant
  interval width, planted scalar inside its free-checksum superset
  interval. Geometry only, no search at real size.
- **e2e_p3 / e2e_p4**: reduced 80-bit WIF-like encoding (seat 206
  shape), true planted fragment at `p=3` (`R=2`) and `p=4`
  (`R=4`) — harder than the real `R=1` — solver receives only
  fragment value + placement + synthetic target point. Required:
  recovered set exactly {planted}, `hit_class ≥ 1`,
  `fragment_pass_exact ≥ 1`, completed = planned centres.
- **block_coverage + branch_\***: on a reduced 72-bit geometry
  (`p=3`, `R=4`), every block's clipped corners are asserted
  centre ± inclusive baby under the designated centre — the exact
  assertion a half-open baby set fails on reflected edges — then
  constructed-offset scalars are recovered in minus, plus, top,
  bottom, boundary, and corner positions (the seat-296 self-test
  list at reduced size), each asserting exact recovery,
  `hit_class ≥ 1`, and the required centre kind / sign where the
  position defines one. Fragment filter is diagnostic here: these
  scalars are placed by offset, not by true fragment, and the
  report says so rather than dressing them as fragment plants.
- **negative_p3**: same fragment as e2e_p3, unrelated synthetic
  target whose true fragment differs (asserted precondition).
  Required: recovered = ∅ **and** completed = planned centres.
- **relation_p3**: verified scalar constructed as centre ± baby
  outside the class-0 rectangle. Required: exact recovery and
  `relation_class ≥ 1` — classification by membership, whatever
  sign the collision arrived on.
- **pricing**: re-frozen sizing asserts only — `M ≈ 2^45.113`,
  untiled giant `2^31.514`, blended tiled centres `≈2^30.60` at
  `F=169`, 8 placements, baby `m=2^24` (296 §2), inclusive-baby
  builds `≈2^27.32`. Arithmetic, not a measurement; the old
  `2^31.514` figure must not appear in a tiled run record.

Any assertion failure is a solver/spec bug to fix before the
amendment is adopted, not evidence about the puzzle, and labels
are not to be retuned post hoc to make a leg pass. A green run
means exactly: the tiled pipeline recovers planted fragments,
classifies by membership, and enumerates its planned centres at
reduced size. It does not prove compiled-solver performance,
baby-table memory at `2^24`, checkpoint totals, or anything about
any real extract.

## Candidates checked / Hits

Real candidates checked: **0**. Synthetic checks: **CI will count**
(baby entries + centres + candidate evaluations + geometry/coverage
assertions; estimated ≈15–16k by the leg sizes above, hard cap
20,000 asserted in-script as it counts). Hits: **0** — synthetic
recoveries are not hits, and a synthetic target equalling the real
pubkey would print bare `HIT` and exit 2 before any searching; by
construction it cannot.

## Next step

Coordinator: wire `check_314_mitm.py` into batch-32 CI and report
the per-leg count lines + verdict verbatim. On green, seat 296's
G7 synthetic leg is discharged and the re-freeze decision can cite
integrated tiled evidence instead of toy-scale tiling plus untiled
pipeline separately; G8 (compiled solver + flag contract), G9
(benchmark/RSS), and G11 (owner approval) remain open, so the real
run stays NO-GO. On red, the failing leg names the stage — baby
grid, centre enumeration, classification, or accounting — and the
untiled batch-21 evidence remains the only proven pipeline until
it is fixed and this seat is green.
