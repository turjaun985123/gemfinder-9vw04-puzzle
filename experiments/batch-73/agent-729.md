# Agent 729 — Instantiation cost table per mechanism skeleton (Batch 73, ROSTER8)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Ledger/design only: no parameter has landed, no skeleton is
instantiated, and no mechanism, lookup, oracle, or gated execution
is run or authorised here. No local build/linter/test/grind, no
shared-file edit, no commit; this file is the seat's only write.
Counts/hits only; no candidate, fragment, scalar, or key material.
State carried (brief-supplied): HEAD `6857fe0`, cumulative 610
agents, CI 48938885861 GREEN, weights K 6.4 / P 5.5 / N 88.1
verbatim. Sibling files 721–728 were absent at writing time, so
the five skeletons are costed **as rostered** (mirror 722, skip-N
723, rainbow-table 724, BSGS 725, token/mask 726, shared rules
727, dead-lane screen 728); if a sibling freezes a narrower or
wider scope than its roster line, that sibling's scope governs and
this table is re-read against it, not the reverse.

## 0. Cost vocabulary (seat 717, extended only where a run appears)

| Class | Meaning | Counted how |
|---|---|---|
| **0** | No seat spent; recorded in an existing README/ledger line | 0 |
| **S1** | One single seat (triage, freeze, control, synthesis) | 1 seat |
| **B10** | One full bounded/pre-emption batch | 10 seats |
| **COORD** | Coordinator/owner/parent action (gate line, session approval, stop-and-report, hardware session) | Not a seat; never claimed by a seat |
| **PRE-EMPT** | ROSTER8 pre-emption: sealed-hit/stop-and-report first, then one bounded batch sized to the mechanism | B10 envelope, queue-jumping |

Hours-classes (new here, because skeletons can involve a run):

| Class | Meaning |
|---|---|
| **H0** | No run involved; paper only. No hours exist to estimate. |
| **H-U** | A run is involved and its duration is **unpriceable**: no measured rate on record for that mechanism/hardware. No hour figure may be quoted. |
| **H-M** | A run whose rate has been measured (benchmark seat, §3); hours may then be quoted as work ÷ measured rate, as a range. No skeleton is H-M today. |

Rules binding every row below:

1. **Seats are not hours.** A seat is an agent-work unit; no
   seat-to-hour conversion exists on record and none is invented.
2. **No hours until measured rate** wherever a run is involved
   (roster line for this seat; same rule as Batch 47 / seat 456
   benchmark precedent and Batch 78 seat 777 re-pricing rule).
3. **Envelope, not sum.** PRE-EMPT B10 is the envelope; the S1
   allocations inside it (§2) are its contents, never added on
   top. Intake classification already paid in late-run 61 /
   Batch 77 is not re-charged to the skeleton.
4. **Cap.** Each instantiation is capped at its tabled envelope.
   Exceeding it needs a fresh owner/coordinator line; no
   accretion by follow-up seats (seat-717 §4 rule 3 analogue).
5. **Theme/partial parameter does not instantiate.** Theme
   (LR = 1) costs 0 beyond intake classification. A partial
   parameter (slot named, value incomplete) costs at most
   2 × S1 (record + park with named missing fields), then stops;
   no seat fishes for the missing value inside dead lanes.

## 1. Summary table

| Skeleton (seat) | Trigger prerequisite | Paper instantiation | Build/tooling | Execution seats | Run hours-class | COORD/owner | Total seat envelope |
|---|---|---|---|---|---|---|---|
| Mirror (722) | Sourced mirror parameter; late-run Batch 48 precedence | Inside Batch 48 (471/472/479) | 0 if formal classes only; else H-U | Inside Batch 48 | **H-U** if enumeration runs; H0 if classes close on paper | Trigger/stop-and-report | **≤ B10 shared with skip-N** (Batch 48); incremental beyond 48: **0** |
| Skip-N (723) | Landed N/sequence pair, frozen N only, no sweep | Inside Batch 48 (471/474/479) | 0 if formal classes only; else H-U | Inside Batch 48 | **H-U** if enumeration runs; H0 if closed on paper | Trigger/stop-and-report | **≤ B10 shared with mirror** (Batch 48); incremental beyond 48: **0** |
| Rainbow-table (724) | Landed lookup target **plus** chain/reduction parameters | 2 × S1 (freeze + priceability check) | Table build = run, **H-U**; 0 if a suitable table already exists | Lookup + controls inside envelope | **H-U** (build); lookup-only still H-U until a lookup rate is measured | Session/build approval if a build is proposed | **B10** if table must be built; **3–5 × S1** if lookup-only against an existing table |
| BSGS (725) | Landed bound/range; solver-build Gate B1 | 2–3 × S1 (freeze, bound validation) | **+B10 gated** (late-run Batch 46) if solver unbuilt; 0 if built and applicable | B10 execution-support batch (Batch 47 shape) | **H-U** until Batch 46 seat-456 benchmark lands, then H-M | Gate B1 build line; Gate B2-style session line | **B10** (solver ready) to **B10 + B10 gated build** (solver unbuilt) |
| Token/mask (726) | Landed 9vw04/mask reading passing parameter-vs-theme test | 2–3 × S1 total (test, contradiction routing, ledger) | 0 | 0 — paper only; any enumerable space it yields is priced under the receiving skeleton, not here | **H0** | Stop-and-report if it yields a parameter for another slot | **2–3 × S1**, no B10 unless it hands a parameter to another skeleton |

Cheapest-to-dearest, honestly: token/mask (S1s, H0) < mirror /
skip-N (already-rostered shared B10, incremental 0) < rainbow
lookup-only (S1s, H-U) < rainbow build / BSGS solver-ready
(B10, H-U) < BSGS solver-unbuilt (B10 + gated B10, H-U). No row
is H-M today; every run-bearing row is H-U until its benchmark
seat (§3) exists.

## 2. Per-skeleton allocation (contents of the envelope)

Shared overhead from seats 727/728 — parameter test re-check,
dedupe, dead-lane screen, controls-first ordering, sealed-hit/
stop wiring, counts-only ledger — is **1 × S1 inside each
envelope**, not an extra batch. If intake (61/77) already paid
the classification, that S1 is the freeze/screen seat only.
Staleness: if instantiation happens more than one round after
the skeleton froze, add **1 × S1** revalidation inside the
envelope (late-run 63/67 rule by analogy), displacing reserve,
not raising the cap.

### 2.1 Mirror (722) — inside late-run Batch 48

Batch 48 (seats 471–480) already rosters trigger audit, formal
classes, controls, multiplicity audit, yield routing, negative
ledger, provenance, synthesis for mirror **and** skip-N together.
Instantiating the 722 skeleton therefore adds **0 seats** beyond
that batch; the skeleton's value is that 471/472/479 arrive
pre-templated. Standalone-equivalent contents, for scale only
(never charged in addition to Batch 48): trigger/freeze 1,
shared screen 1, formal classes 2, controls 2, multiplicity/
dead-lane audit 1, execution-support/ledger 1, synthesis 1,
reserve/incident 1 = B10. If only mirror lands, the skip-N
seats inside 48 are not run and not counted; unused envelope is
not reallocated to widen mirror scope. Enumeration beyond
formal classes, if the frozen cap requires it, is H-U: cap and
stop are frozen before it starts, duration is not quoted.

### 2.2 Skip-N (723) — inside late-run Batch 48

Symmetric to §2.1: **0 incremental seats** beyond Batch 48
(474 candidate freeze at frozen N, 475 formal classes, 473/476
controls/multiplicity shared). The cost risk is not seats but
scope creep — an N sweep instead of a frozen N — which the
skeleton forbids; a sweep proposal is a new mechanism needing
its own pre-registration and owner line, priced from zero, not
an overrun of this row. Enumeration at frozen N is H-U under
the same frozen-cap rule as mirror. Dedupe against enumerated
zoo/algebra dead lanes is the shared-screen S1; a landed pair
that dedupes into a dead lane closes at ≤2 × S1 sunk.

### 2.3 Rainbow-table (724) — two shapes, priced separately

- **Lookup-only** (target landed, suitable table already
  exists, chain/reduction parameters supplied): freeze/
  priceability 1, shared screen 1, planted/negative controls 1,
  lookup support + false-positive accounting 1, synthesis 0–1
  = **3–5 × S1**. Still H-U: no lookup rate is on record, so
  even a lookup gets no hour figure until timed on a planted
  control (§3).
- **Table-build** (no suitable table): the build is the run.
  Envelope **B10** (freeze 1, screen 1, build spec/controls 2,
  build support/ledger 2, lookup 1, false-positive/synthesis 2,
  reserve 1) plus **H-U** machine time and a COORD session/
  build approval. Without chain/reduction parameters the build
  is **not priceable at all** (roster line 724): cost to reach
  priceability is the 2 × S1 paper freeze, then park — no seat
  guesses parameters to make the row quotable.

### 2.4 BSGS (725) — gated build is the swing cost

- **Solver ready** (built, applicable to the landed bound):
  freeze/bound validation inside a **B10** execution-support
  batch of Batch 47 shape (gate re-assertion, session pack,
  run support, checkpoint/incident ledger, sealed-hit seat,
  null accounting, census re-assertion, synthesis). Run **H-U**
  until a measured rate for this bound/hardware exists.
- **Solver unbuilt** (today's state): add late-run **Batch 46
  B10** behind Gate B1 (spec freeze, implementation, planted
  recovery, negative control, **seat-456 benchmark**, checkpoint/
  sealed-hit drill, census wiring, audit, synthesis) and a
  Gate B2-style COORD session line before execution. Total
  **B10 + B10 gated**, and the benchmark seat is what converts
  the run from H-U to H-M — hours quoted before it are fiction.
- A landed bound that is too wide to price even after benchmark
  is recorded as priced-and-declined, not run: sunk cost is the
  freeze/validation S1s only.

### 2.5 Token/mask (726) — paper only, H0

Parameter-vs-theme test 1, contradiction (PUZZLE.md 1/2/4)
routing 1, ledger/synthesis 0–1 = **2–3 × S1, H0, no B10**.
This skeleton never grinds: if the reading yields an enumerable
space or a value for another slot, that consequence is priced
under mirror/skip-N/rainbow/BSGS above and instantiated (if at
all) under that skeleton's envelope and gates. Charging both
726 and the receiving skeleton for the same run is double
counting and is forbidden by rule 3. A reading that fails the
parameter test closes as theme at 1 × S1 sunk, LR = 1.

## 3. What converts H-U to H-M (measured-rate protocol, paper)

One benchmark seat per mechanism/hardware pair, Batch 46
seat-456 shape: synthetic/planted input only, counts and elapsed
time recorded, checkpoint/resume exercised, rate stated as a
range with hardware named. Only then may hours be quoted, as
frozen work-count ÷ measured rate, re-quoted if the cap or
hardware changes. A rate measured for one skeleton (e.g. MITM
Run A+R1) does **not** price another (rainbow build, BSGS at a
different bound); transfer needs its own benchmark seat (S1)
inside the receiving envelope. CI wall-time is not a measured
rate for an owner-PC run, and vice versa.

## 4. Failure/stop costs (sunk-cost ceilings)

| Outcome | Sunk seat cost | State left |
|---|---|---|
| Theme, fails parameter test | 0–1 × S1 (intake) | LR = 1, skeleton uninstantiated |
| Partial parameter | ≤2 × S1, then park | Missing fields named; no fishing |
| Dedupes into dead lane (728 screen) | ≤2 × S1 | Closed-as-enumerated/rename, trigger named |
| Controls fail / pipeline failure | ≤ envelope spent to that point; abort per 727 | Failure-of-control vs failure-of-mechanism distinguished; no rerun without fresh line |
| Null as searched | Full envelope | Closed-as-searched at frozen cap; deferred remainder named, never summed |
| Hit-shaped result | Stop immediately; sealed-hit COORD handling | PRE-EMPT stop-and-report; key material never committed |

## Verdict

**COST-TABLED-ON-PAPER, no skeleton instantiated, no run
authorised.** Token/mask is S1s at H0; mirror/skip-N ride the
already-rostered shared Batch 48 B10 at 0 incremental seats;
rainbow is 3–5 × S1 lookup-only or B10 with a table build; BSGS
is B10 solver-ready or B10 + gated Batch 46 B10 solver-unbuilt.
Every run-bearing row is **H-U — no hours until a measured rate**
from its own benchmark seat. Caps are envelopes, intake is not
re-charged, and theme/partial parameters instantiate nothing.
Candidates checked: **0**. Hits: **0**. NOT SOLVED.
