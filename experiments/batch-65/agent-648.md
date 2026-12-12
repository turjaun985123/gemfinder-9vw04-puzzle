# Agent 648 — Re-pricing only if a measured rate landed (Batch 65, ROSTER7)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Ledger only: no grind, build, benchmark, run, or author contact;
no local build/test, no shared-file edit, no commit. This file is
the seat's only write. Counts/hits only; no key material.
Weights K 6.4 / P 5.5 / N 88.1 verbatim; LR = 1 throughout.

## Verdict: NO MEASURED RATE IN-TREE — PRICES CARRIED VERBATIM

No measured MITM rate has landed, so no session cost is refreshed
and no hours figure is stated or invented. Every price below is
carried verbatim, in exponent / ratio form only, with its source.
This seat authorises no run.

## Method / evidence that no measured rate exists

Searched the tree at HEAD `4c26da8` (Batch 64 close, cumulative
540 agents, hits 0) by grep/file-listing only:

- **The producing batches never ran.** Batch 46 (Gate B1 solver
  build, seats 451–460) and Batch 47 (Gate B2 run, seats 461–470)
  were GATE-CLOSED-SKIP, seats not counted (batch-45 README;
  batch-50 seats 491/496/498; batch-59 seat 583). A skipped
  Batch 46 supplies no solver, so there is nothing to benchmark
  (seat 450, via 583).
- **Last gate audit says UNMEASURED.** Seat 582: G9 benchmark
  "OPEN — unpassable today (no solver to `--bench`)". Seat 583:
  "benchmark UNMEASURED (G9 OPEN, no solver to bench)" and "no
  hours figure exists until G9 measures a rate (388/443/496)".
  Seat 584: Run C measured rate "absent (no solver to benchmark,
  G8/G9 open; all figures are session-cost exponents, not hours)".
- **Carried unchanged since.** Batch 60 seats 591/598 restate
  "benchmark unmeasured … priceable only, Option 2 ~+8% over A,
  no hours until G9" and "prerequisites A+R1 verdict + measured
  rate both absent (59/584)". Batches 62 (T2-PAPER-KILLED) and 64
  (CONTROLS-OPEN-CARRIED) contain no bench/measured-rate/G9
  record at all (grep over both batch dirs: no hits).
- **No artefact.** No `*bench*` or `*solver*` file exists in-tree.
  The only MITM-named files are CI assertion scripts
  (`tools/ci/check_201/313/314/315/317_mitm.py`); none contains a
  benchmark, a steps/s or units/s figure, or a measured rate
  (their only "rate" is the 205/216 gate-pass rate, a census
  statistic, not a throughput).
- **Model rates are not measured rates.** The planning tables
  (e.g. seat 210 §5 / seat 296: 0.3/1/3/10 M steps/s) are labelled
  models/assumptions in-record (seat 316: "Model tables (210 §5 /
  296 §2) labelled model, never measurement"). They are not used
  here to derive hours; doing so would be inventing the hours
  this seat forbids.

## Prices carried verbatim (exponents / ratios only, no hours)

From batch-45 README (seats 441–447), restated batch-59 seats
583/584, unchanged at HEAD:

- **Run A:** "PRICEABLE-ONLY, frozen L36 F=169 tier12=66
  distinct=1586 p=2..9 ungated, NOT STARTED, solver UNBUILT,
  Gate B NO-GO" (45/443); "~2^31.514 untiled" (583).
- **R1 L37–40:** "PRICEABLE-ONLY, F_unique 348/346/338/336,
  whole tier ~2^27.9, cheaper than Run A" (45/443).
- **Option 2 A+R1:** "≈ 2^31.63, ~+8% over Run A alone —
  PRICEABLE-ONLY, solver UNBUILT, no hours figure exists until
  G9 measures a rate" (583; 45/443 "~+8.0% over A").
- **R1b novel L36:** "311 (union 471 - overlap 160), 2^30.9;
  … A+R1+R1b ~1.61x Option 2" (45/443) — quotable only with its
  definition label: batch-53 seat 523 flags the 311-vs-484
  tension (seat-363 wider family set), unresolved; this seat
  does not average or pick between them (that is seat 642's leg).
- **R2 L41–44:** "CLOSED empty-by-supply, F_unique=0 measured"
  (45/448, re-asserted 53/526) — no price, nothing to refresh.
- **R3 L35 / R4 L34 (Run C):** "only band-fitting purchase is an
  R3 subset; whole R3 ~46x Run A, R4 qualifiers ~889x Run A"
  (45/447; 584 verbatim). R4 qualifiers 143 is a floor, never an
  expect value (45/442). Run C "NOT authorised today" (447).
- **Tail p=10:** "ADMISSIBLE priced row, expected 2^28.667 at
  F=169, not inside frozen Run A, admissible is not approved"
  (45/446; 584).
- **Tail p=11:** "DECLARED-DECISION only … one passer ~1.24x
  Run A; no evidence on record" (45/446; 584).
- **Tail p>=12:** "DEAD at family scale, not deferred, not
  re-spent" (45/446) — no price carried.
- **H2 hash lane:** "PRICEABLE-ONLY design (445): MIRROR/POST/
  PREFIX cells, caps 20,000 real + 20,000 control + 100,000
  enum … execution decision-gated, not run, no checker written"
  (45/445; 584). Caps are counts, not a session-time price.
- **UNSET cells stay UNSET** (batch-53 README): R6 all cells
  (excluded, no price), subset/per-family gate cells, R3
  composition evidence. None is zero-filled or priced by this
  seat; a measured rate would not close them either — they are
  inventory absences, not rate absences.

## What would refresh these prices (trigger, not met)

Exactly the late-run chain seat 583 names, in order: (1) owner
Gate B1 commission → late-run Batch 46 builds the solver,
synthetic/negative-control/checkpoint/sealed-hit legs CI-green
on the exact commit; (2) G9 owner-PC benchmark per seat-316
protocol (window W declared before the benchmark, measured
rate + peak RSS, projection `T_upper ≤ W`, RSS ≤ 4096 MiB);
(3) G11 exact session approval → late-run Batch 47. Only a
rate landed that way converts the exponents above into hours,
and only for the scope/variant/thread count it was measured at
(seat 316: "a rate measured under one spec never prices"
another). Until then: exponents and ratios only.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. No measured
rate in-tree; all prices carried verbatim above; no hours
invented; weights K 6.4 / P 5.5 / N 88.1 unchanged, LR = 1.

## Next step (exact)

None from this seat. Coordinator carries prices as quoted;
seat 649's tier-table v7 may cite this file for the
no-measured-rate state. The only mover is an owner Gate B1
line (late-run Batch 46 first; B1 does not open B2).
