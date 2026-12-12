# Agent 496 — MITM readiness final gate v5 (Run A/B/C + solver build)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Ledger only: no build,
test, grind, search, or author contact; counts only, no fragment/scalar/key
printed; no shared-file edit, no commit. This seat authorises nothing.

Sources: `experiments/batch-45/README.md`, `agent-443.md`, `agent-447.md`,
`experiments/batch-44/README.md`, `agents/ROSTER5.md` skip records
(Batches 46/47/48/49 GATE-CLOSED-SKIP 2026-12-12, seats 451–490 not
counted); exact approval form from seat 388 §4 as cited by 447.
HEAD `4b7268b`, cumulative 450 agents, weights K 6.4 / P 5.5 / N 88.1.

## Headline

**NOT READY — PRICEABLE-ONLY, GATE B NO-GO.** Every run below is priced
on measured counts; none is startable today, because the solver is
UNBUILT, the benchmark is unmeasured, and no session approval exists.
Batch 44 closed the exit-code table at **0/2/3/4/5** (item CLOSED, CI
48935520090 GREEN; supersedes seat 388's 0/2/3/4 wording) — that closes
a spec cell, not a run gate: G8 stays OPEN until a built solver honours
it, and G11 is separate.

## Readiness, one line each

- **Solver build: UNBUILT** — Gate B1 closed-skip (Batch 46, seats
  451–460 not counted, no owner build approval on record); G7/G8/
  G10-as-implementation OPEN, variant (tiled/untiled) undeclared.
- **Benchmark: UNMEASURED** — G9 OPEN and unpassable today (no solver
  to `--bench`); no exponent below converts to hours, any hour figure
  quoted now is invented (447).
- **Session approval: NONE** — G11 OPEN, not granted; Gate B2
  closed-skip (Batch 47, seats 461–470 not counted: no
  solver/benchmark/session approval); silence is not approval.
- **Run A: PRICEABLE-ONLY, NOT STARTED** — frozen L36 F=169,
  tier12=66, distinct=1586, p=2..9 ungated, ~2^31.514 untiled (443,
  field-by-field unchanged); first in every option, never re-frozen.
- **Option 2 A+R1: PRICEABLE-ONLY, recommended scope when asked** —
  R1 L37–40 F_unique 348/346/338/336, whole tier ~2^27.9, ~+8.0%
  over A, R1 only after a completed Run A null (443).
- **A+R1+R1b: PRICEABLE-ONLY, separate later decision** — R1b novel
  L36 F_unique=311 (union 471 − overlap 160), 2^30.9, total ~2^32.31,
  ~1.61x Option 2, each tier only after the previous completes null.
- **Run C R3/R4: PRICEABLE-ONLY, NOT authorised, not bundled** — R3
  L35 F_unique=479 not control-beating, frozen 14 admitted/465
  deferred at ≤32 (tiled 218/261 at ≤35), whole R3 ~46x Run A; R4
  L34 qualifiers=143 lower bound, whole-qualifier ~889x Run A,
  band-cap 1 frozen/3 tiled; sequencing is build → A+R1 verdict →
  measured-rate re-pricing → R3-subset and R4 as separate decisions
  (447). R3 admitted-subset composition tension (361 vs 365) and R4
  `QUALIFIERS_LOWER_BOUND` vs truncated=0 must settle before scope.
- **Tail p=10: ADMISSIBLE priced row, not approved** — expected
  2^28.667 at F=169, not inside frozen Run A; admissible ≠ approved.
- **Tail p=11: DECLARED-DECISION only** — one passer ~1.24x Run A, no
  evidence on record; p≥12 DEAD at family scale, not deferred.

## Exact owner lines needed to open each gate (none on record)

1. **Gate B1 (solver build)** — an owner line naming the build
   commission and the declared variant, e.g. in substance: "Build the
   MITM solver, variant [tiled/untiled], Option 2 A+R1 scope; synthetic
   recovery + negative control + checkpoint + sealed-hit legs CI-green
   on the exact checkout commit, exit codes 0/2/3/4/5." Until that line
   exists Batch 46 stays GATE-CLOSED-SKIP and may run late only if it
   opens. (No verbatim build-commission form is frozen in the sources
   read; the fields above are the closure criteria from 447 §4/ROSTER5
   Batch 46 — coordinator to freeze wording, not improvise it.)
2. **G9 (benchmark)** — no owner line alone opens it: it needs the built
   solver plus owner-PC `--bench` at the declared variant, window W
   declared **before** the benchmark, projection `T_upper ≤ W`,
   RSS ≤4096 MiB, zero swap, rate floor met; FAIL/CONDITIONAL stops
   for a new declared decision, never a silent scope/window change.
3. **G11 / Gate B2 (session)** — the exact approving reply (seat 388 §4,
   via 447), put only after G7/G8/G10-as-implementation PASS, no bracket
   left blank: "Approved: one session on my PC, solver commit [commit],
   variant [tiled/untiled], Option [1/2/3], window W = [ ] hours
   declared before the benchmark, caps and abort rules as in seat 388
   §5, sealed-hit protocol as in seat 388 §6, counts-only reporting.
   Start the real run only if census, self-test, and benchmark all
   pass; if any fails, stop and report — do not change scope, window,
   threads, or expected counts without asking me again. This approval
   covers this session and scope only: no Run C, no author contact, no
   extension if the bench is fast." Option 1 opens Run A alone,
   Option 2 opens A+R1, Option 3 opens A+R1+R1b; approval of one is
   not approval of a wider one.
4. **Run C R3 / R4** — separate G11-form owner lines, never bundled and
   never covered by an A+R1 approval: one naming the R3 subset size,
   placements p=2..10, variant, W, caps, and the deferred count in the
   ask itself; one naming R4 1-or-3 qualifiers at p=2..11 likewise.
   Whole-R3 (2^37.04-class frozen) or all-qualifier R4 (2^41.31-class
   frozen) additionally needs an explicit band-cap-raise line at that
   class, not a "long session" rounding. Put only after build CI-green,
   A+R1 verdict, and G9 measured rate.
5. **Tail p=10** — an owner line naming p=10 as its own priced row
   alongside a declared session (it is not inside Run A and no approval
   above includes it). **Tail p=11** — an owner line explicitly naming
   p=11, with itemised evidence singling it out and explicit acceptance
   at its price; no other approval carries p=11 with it.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. Readiness:
solver UNBUILT (Gate B1 closed-skip), benchmark unmeasured (G9),
session approval absent (G11/Gate B2 closed-skip); Run A, Option 2
A+R1, A+R1+R1b, Run C R3/R4, and tail p=10/11 all priceable-only.
Weights K 6.4 / P 5.5 / N 88.1 unchanged.

## Next step (exact)

None from this seat beyond coordinator synthesis: carry the headline
NOT READY / PRICEABLE-ONLY / Gate B NO-GO, keep Batches 46/47 as
GATE-CLOSED-SKIP until the owner lines above exist, and put no build,
benchmark, session, Run C, or tail ask from this file. No author contact.
