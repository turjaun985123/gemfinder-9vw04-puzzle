# Agent 598 — Decision pack v6 (Batch 60)

Gate states, carried unchanged into this pack: candidates
checked 0, hits 0, NOT SOLVED, cumulative 510 agents at HEAD
`ae6186f`, weights K 6.4 / P 5.5 / N 88.1 verbatim, LR = 1;
Gate A (author ask) is UNAPPROVED with owner lines A1–A5 all
absent; Gate B1 (solver build) is ABSENT/NO-GO with the solver
UNBUILT and G8/G9/G11 OPEN; Gate B2 (owner-PC session) is
ABSENT with G11 not granted and the benchmark unmeasured; the
H2, tail p=10, tail p=11, and Run C owner lines are all ABSENT
(batches 55–57 GATE-CLOSED-SKIP, p>=12 dead, prerequisites
A+R1 verdict + measured rate both absent); mirror/skip-N is
trigger-gated and NOT FIRED; parent legs remain OPEN;
provenance/controls remain CONTROLS-OPEN-CARRIED; UNSET/
deferred rows CARRY-UNCHANGED; and the overall verdict stays
DECISION-PACK-READY / ALL GATES CLOSED by absence of owner
lines, not by evidence (batch-59 README; batch-59 seat 589).
This pack authorises nothing.

**DRAFT ONLY.** Decision pack v6 restates the batch-59 gate
table and points at the copy-paste owner one-lines already
drafted in batch-59 seat 589; it does not re-draft them, ask
the owner anything directly, or authorise author contact, a
build, a benchmark, a run, a parent session, or any other
action. No line in seat 589 is in force until the owner sends
that line with every bracket filled and it is recorded.
Silence, "continue", or approving one gate is not approval of
any other gate: one line moves exactly one gate (seat 589,
preamble). Counts/hits only; no key material. CI-only
verification; no local build/test/search was run for this
seat, and this seat is unverified until CI is green on the
commit that carries it.

Sources read: batch-59 README (gate table, CI 48937156791
GREEN, cumulative 510) and batch-59 seat 589 (owner one-line
options per gate, §§1–9). Nothing in either source was
superseded by a newer owner line at the time of writing; if
an owner line has landed since HEAD `ae6186f`, this pack's
gate states must be re-verified before it is presented.

---

## 1. Batch-59 gate table, carried verbatim in substance

| Gate / ledger | State carried into Batch 60 |
|---|---|
| Gate A author ask | UNAPPROVED, A1–A5 all absent; late-run Batch 49 eligible, pre-empts if A1/A2/A3 lands (581) |
| Gate B1 solver build | ABSENT/NO-GO, solver UNBUILT, G8/G9/G11 OPEN; late-run Batch 46 eligible, B1 does not open B2 (582) |
| Gate B2 session | ABSENT, G11 not granted, benchmark unmeasured; late-run Batch 47; Run A+R1 Option 2 ~+8% over A, priceable only, no hours until G9 (583) |
| H2 / tail p=10 / p=11 / Run C | Owner lines all ABSENT, batches 55–57 GATE-CLOSED-SKIP; p>=12 dead; prerequisites A+R1 verdict + measured rate both absent (584) |
| Skipped seats | 80 uncounted (46–49, 55–58), all late-run eligible-conditional, none eligible now; cumulative 500 pre-batch verified three ways; every flip path sits in a skipped batch (585) |
| Watch ledger | Breakdown INTAKE-NOT-LANDED, surface INCONCLUSIVE, prize unmoved (batch-51 record); trigger-only recheck with single-seat detectors, no calendar rounds (586) |
| Provenance/controls | CONTROLS-OPEN-CARRIED unchanged, A/B/C unrun (5 scratch runs, B-route ruling owed), mirror PNG / promise screenshot / row12 / duplicate Shanks open (587) |
| UNSET/deferred | CARRY-UNCHANGED from batch 53, nothing upgraded; R1b 311-vs-484, R3 composition blocker, truncated-366 correction restated (588) |
| Owner options | Copy-paste one-line approve/decline/defer per gate drafted in seat 589, one line moves one gate, draft only (589) |

Carrying this table forward changes no state in it. In
particular, "ALL GATES CLOSED" remains a statement about
missing owner lines, never a null result, a lead, or evidence
against any lane; unrun lanes stay unrun, not closed.

## 2. The decision pack: owner one-lines by reference (seat 589)

How to use (seat 589, preamble): the owner copies one line
per gate decided, fills every bracket, and deletes the
unchosen alternatives inside it. A line with a bracket left
blank, or with both alternatives kept, is not a decision.
Defer lines must name a trigger or date; open-ended deferral
is drift / neither-by-default and is recorded as such.

| Decision | Owner lines (seat 589) | Gate today | What one landed line would do |
|---|---|---|---|
| Gate A — author ask | §1: A1 bundle / A2 Q2-only / A3 owner edits / A4 defer / A5 decline | UNAPPROVED | A1–A3 make late-run Batch 49 eligible and pre-empting; A4/A5 record defer/decline. Valid only for the exact frozen text shown at approval; any later text change lapses it |
| Gate B1 — solver build | §2: approve / decline / defer | ABSENT/NO-GO, solver UNBUILT | Approval commissions the build only (recommended scope Option 2, Run A + R1) and makes late-run Batch 46 eligible; it does not open B2 |
| Gate B2 — owner-PC session (G11) | §3: approve (exact form) / decline / defer | ABSENT, benchmark unmeasured | Draft for later use only: put only after B1 lands, G7/G8/G10-as-implementation PASS, and Gate A's window closes or a parameter lands; late-run Batch 47 territory |
| H2 — hash lane | §4: approve / decline / defer | Owner line ABSENT, GATE-CLOSED-SKIP | Approval executes the capped seat-445 design exactly as capped; decline keeps it a priced deferred row, not closed |
| Tail p=10 / p=11 | §5: approve p=10 / approve p=11 (evidence in-line) / decline / defer | Owner lines ABSENT, GATE-CLOSED-SKIP | Exactly one p per line, only after the Gate B2 A+R1 verdict; p>=12 stays DEAD and no owner line reopens it |
| Run C — R3 subset / R4 qualifiers | §6: approve R3 / approve R4 / decline / defer | Owner line ABSENT, GATE-CLOSED-SKIP | Separate lines per tier, never bundled, never covered by a B2 approval; put only after build CI-green, A+R1 verdict, and G9 measured-rate re-pricing |
| Mirror / skip-N | §7: approve trigger rule / decline / defer | Trigger NOT FIRED | An owner line alone cannot open this gate; revival additionally needs a sourced parameter plus control-beating corroboration. The trigger-rule line fires nothing today |
| Parent legs | §8: umbrella approve / leg lines / decline / defer | Seven legs OPEN | One read-only, no-contact session covering the listed legs; each leg closes only on its own evidence; SURFACE-NULL stays forbidden until a leg actually runs |
| Doing neither | §9: one recordable line | Neither-by-default is the realised state | Recording it makes silence compliance with a decision, with a named review trigger and expiry, instead of an open question |

Sequencing reminders carried from seat 589: B1 before B2;
Gate A's response window (or a landed parameter) before B2 is
put; A+R1 verdict before tail p and before Run C; measured
rate (G9) before any hours are quoted for B2 or Run C;
sourced parameter before any mirror/skip-N compute. Approving
a narrower Option never approves a wider one, and a
CONDITIONAL benchmark is a new ask with the changed field
named, never a silent adjustment.

## 3. What no line in this pack authorises

| Line (seat 589) | Does not authorise |
|---|---|
| A1–A3 (§1) | Any build/run; reserve questions; a second follow-up; another channel |
| B1 (§2) | Owner-PC session (B2/G11); author contact; Run C |
| B2 (§3) | Run C; tail p; author contact; wider Option; silent scope/window change |
| H2 (§4) | Author contact; solver build; any MITM run |
| Tail p=10 / p=11 (§5) | Each other; Run C; p>=12 (DEAD, trigger-only) |
| Run C R3 / R4 (§6) | Each other; author contact; whole-tier scope without a band-cap-raise line |
| Mirror/skip-N rule (§7) | Any compute today; opening without a sourced parameter |
| Parent legs (§8) | Author contact; posting; joining the alliance chat; closing a leg without its evidence |

## 4. Standing state after this seat

Nothing moved. Cumulative stays 510 agents (this seat is
inside Batch 60's 591–600 range and adds no candidates),
candidates checked 0, hits 0, NOT SOLVED, weights unchanged,
every flip path still sits in a skipped, late-run-conditional
batch (46–49, 55–58), and the next action on every gate is
an owner line from seat 589 or a named trigger landing —
not another synthesis round re-stating the same states. If
neither arrives, seat 589 §9 ("neither for now", with review
trigger and expiry filled in) is the honest recordable state.

Candidates checked: **0**. Hits: **0**. NOT SOLVED.
Draft only — no contact made, no run authorised, no commit,
no shared-file edit; this file is the seat's only write.
