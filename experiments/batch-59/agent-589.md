# Agent 589 — Owner one-line options draft per gate (Batch 59)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Cumulative 500 agents at HEAD `a1192f8`; weights
K 6.4 / P 5.5 / N 88.1 verbatim (batch-54 README).

**DRAFT ONLY.** This file drafts wording for the coordinator /
parent to present. It authorises **no author contact, no build,
no benchmark, no run, no parent session, and no other action**,
and it asks the owner nothing directly. No line below is in
force until the owner sends that line (brackets filled) and it
is recorded. Silence, "continue", or approving one gate is
**not** approval of any other gate: **one line moves exactly
one gate** (batch-39 seat 390; batch-50 seat 498 §6). Counts /
hits only; no key material. CI-only verification; no local
build/test/search was run for this seat.

Sources read: batch-39 README + seats 387–389 (Gate A lines
A1–A5, Gate B options/approval form, S1 sequencing);
batch-50 README + seats 496, 498, 500 (decision pack v5,
MITM readiness, Round 6 gated batches 55–58); batch-54
README + seat 537 (surface-gap / parent-leg ledger, gated
batches 55–58 GATE-CLOSED-SKIP, seats 541–580 uncounted).

Gate states carried in, unchanged by this draft: Gate A
UNAPPROVED; Gate B NO-GO (solver UNBUILT, benchmark
unmeasured, session approval absent); H2, tail p, and Run C
priceable-only / decision-gated; mirror/skip-N trigger NOT
FIRED; parent legs OPEN (batch-50 README; batch-54 README).

How to use: the owner copies **one** line per gate decided,
fills every bracket, and deletes the unchosen alternatives
inside it. A line with a bracket left blank, or with both
alternatives kept, is not a decision (batch-39 seat 388 §4).
Defer lines must name a trigger or date — open-ended deferral
is drift / neither-by-default, recorded as such (seat 498 §4).

---

## 1. Gate A — author ask (options A1–A5)

Precondition for A1–A3: approval is valid only for the exact
frozen message text quoted verbatim to the owner at approval
time, naming sender, channel, and follow-up cap; any text
change after approval lapses it (seat 387 §2; seat 498 §1).
Bundle-of-3 is the recommended form; modal outcome ~70%
theme/refusal/closeness, silence LR = 1, statement LR capped
≤ 10 (seats 386–387 via 498 §1).

- **A1 — approve the bundle:**
  > "A1 approved: send ONE message to @GemfinderOfX on X by
  > [public reply / DM], exactly the three-question text shown
  > to me, no edits; [I send it myself / I delegate sending
  > from my account]; at most ONE follow-up (Q2 alone) after
  > 4 weeks of silence, then stop; no reserve questions, no
  > second follow-up, no other channel without new approval."
- **A2 — approve one question only:**
  > "A2 approved: send ONE message to @GemfinderOfX on X by
  > [public reply / DM], exactly the output question (Q2) as
  > shown to me, nothing bundled; [I send it myself / I
  > delegate sending from my account]; [no follow-up at all /
  > one identical re-send after 4 weeks, then stop]; anything
  > further needs new approval."
- **A3 — approve with owner edits:**
  > "A3 approved with my edits: [owner's edited text,
  > verbatim]; send once by [public reply / DM];
  > [I send it myself / I delegate sending from my account];
  > one follow-up maximum after 4 weeks, then stop."
  > (Edits adding questions, or asking for anything from the
  > real grid/key, are re-priced before sending — seat 498 §1.)
- **A4 — defer, named trigger:**
  > "A4: Decision A deferred until [the breakdown post lands
  > and is recorded / date]; re-present it then with the
  > breakdown content priced in; no contact before that."
- **A5 — decline, recorded:**
  > "A5: Decision A declined; no author contact; record it as
  > declined, not pending; re-present only if [named trigger,
  > e.g. breakdown lands with ambiguous parameters / prize
  > changes / I ask]."

A1–A5 decide Gate A only. None of them approves B1, B2, H2,
tail p, Run C, mirror/skip-N compute, or any parent leg.

## 2. Gate B1 — MITM solver build commission

Build first, run later: one compiled solver, one declared
variant, synthetic recovery + negative control + checkpoint /
sealed-hit legs CI-green on the exact checkout commit, exit
codes 0/2/3/4/5 (seat 496 gate 1; seat 498 §2). Recommended
scope when asked: Option 2, Run A + R1 (~+8% over Run A
alone). B1 approval is **not** session approval.

- **Approve:**
  > "B1 approved: build the MITM solver, variant
  > [tiled / untiled], Option [1 Run A alone / 2 Run A + R1 /
  > 3 Run A + R1 + R1b] scope; synthetic recovery + negative
  > control + checkpoint + sealed-hit legs CI-green on the
  > exact checkout commit, exit codes 0/2/3/4/5; counts-only
  > reporting; this approves the build only, no owner-PC
  > session, no author contact, no Run C."
- **Decline:**
  > "B1 declined: do not build the MITM solver; record Gate B
  > as declined, not pending; re-present only if [named
  > trigger / I ask]."
- **Defer:**
  > "B1 deferred until [named trigger / date]; no build
  > before that; re-present with gate states re-verified."

## 3. Gate B2 — owner-PC session (G11)

Draft for later use only: this line is put **only after**
B1 lands and G7/G8/G10-as-implementation PASS with artefacts
named, and (per S1 sequencing, seat 389) after Gate A's
response window closes or a parameter lands. Today there is
nothing to run (seat 498 §2). On the day: census assertion →
synthetic self-test → benchmark gate; the real run starts
only if all three pass inside the declared window `W` and
caps, otherwise the session stops for a new decision.

- **Approve (seat 388 §4 exact form):**
  > "Approved: one session on my PC, solver commit [commit],
  > variant [tiled/untiled], Option [1/2/3], window W = [ ]
  > hours declared before the benchmark, caps and abort rules
  > as in seat 388 §5, sealed-hit protocol as in seat 388 §6,
  > counts-only reporting; start the real run only if census,
  > self-test, and benchmark all pass, otherwise stop and
  > report — do not change scope, window, threads, or expected
  > counts without asking me again; this covers this session
  > and scope only: no Run C, no author contact, no extension
  > if the bench is fast."
- **Decline:**
  > "B2 declined: no owner-PC MITM session; record it as
  > declined, not pending; re-present only if [named trigger
  > / I ask]."
- **Defer:**
  > "B2 deferred until [named trigger / date, e.g. Gate A
  > window closes]; no session before that; re-present with
  > solver commit, variant, Option, and W filled in."

Approving one Option is not approval of a wider one; a
CONDITIONAL benchmark is a new ask with the changed field
named, never a silent adjustment (seat 388 §4).

## 4. H2 — hash-lane execution (Batch 55, decision-gated)

Designed and capped only, not run, no checker written:
MIRROR / POST / PREFIX cells, caps 20,000 real + 20,000
control direct checks + 100,000 enumeration, controls
mandatory, Phase-0 census before any oracle contact,
automatic re-close if caps do not fit (seat 498 §5).
Deferred ≠ closed; unrun is never reported as null.

- **Approve:**
  > "H2 approved: execute the seat-445 H2 design exactly as
  > capped (≤20,000 real + ≤20,000 control direct checks,
  > ≤100,000 enumeration, Phase-0 census before oracle
  > contact, controls mandatory, counts/hits-only reporting);
  > this authorises H2 only — no author contact, no solver
  > build, no MITM run, no tail or Run C scope."
- **Decline:**
  > "H2 declined: do not execute the hash lane; keep it as a
  > priced deferred row, not closed; re-present only if
  > [named trigger / I ask]."
- **Defer:**
  > "H2 deferred until [named trigger / date]; no checker
  > written and no checks run before that."

## 5. Tail p — p=10 / p=11 (Batch 56, decision-gated)

Exactly one p per line, and per seat 500 only after the
Gate B2 A+R1 verdict. p=10 is admissible as its own priced
row (expected 2^28.667 at F=169), not inside frozen Run A
p=2..9; admissible ≠ approved. p=11 is declared-decision
only: one passer ≈1.24× the whole Run A giant, and a
survivor count alone is not evidence — the line must name
placement-specific motivation independent of the gate
(seat 498 §5; seat 496 gate 5). p≥12 is DEAD at family
scale; **no owner line below reopens it** — that needs a
named trigger, not an approval.

- **Approve p=10:**
  > "Tail p=10 approved as its own priced row alongside
  > [named declared session], counts/hits-only reporting;
  > this approves p=10 only — not p=11, not Run C, no
  > extension to any other placement."
- **Approve p=11 (evidence required in the line):**
  > "Tail p=11 approved: my placement-specific evidence is
  > [evidence independent of the gate], and I accept its
  > price (≈1.24× Run A per passer) for [named declared
  > session], counts/hits-only reporting; this approves
  > p=11 only — not p=10, not Run C, no other placement."
- **Decline:**
  > "Tail extension declined: no p=10 and no p=11 search;
  > p≥12 stays DEAD; re-present only if [named trigger /
  > I ask]."
- **Defer:**
  > "Tail extension deferred until [named trigger / date,
  > e.g. A+R1 verdict recorded]; no tail search before that;
  > re-present naming exactly one p."

## 6. Run C — R3 subset / R4 qualifiers (Batch 57, decision-gated)

Separate lines per tier, never bundled, never covered by a
B2 / A+R1 approval. Put only after build CI-green, A+R1
verdict, and G9 measured-rate re-pricing; R3 admitted-subset
composition tension and R4 qualifier-bound status must
settle before scope (seat 496 gate 4). Whole-R3 ≈46× Run A
and R4 qualifiers ≈889× Run A, stated unsoftened in any ask
(seat 498 §2); a whole-tier scope additionally needs an
explicit band-cap-raise line at that class.

- **Approve R3 subset:**
  > "Run C R3 approved: subset size [ ], placements p=2..10,
  > variant [tiled/untiled], window W = [ ] hours declared
  > before the benchmark, caps/sealed-hit/counts-only as in
  > seat 388 §§5–6, deferred count [ ] stated here; start
  > only if census, self-test, and benchmark pass; this
  > approves this R3 subset only — no R4, no author contact,
  > no extension."
- **Approve R4 qualifiers:**
  > "Run C R4 approved: [1 / 3] qualifier(s), placements
  > p=2..11, variant [tiled/untiled], window W = [ ] hours
  > declared before the benchmark, caps/sealed-hit/counts-only
  > as in seat 388 §§5–6, qualifier bound stated here as
  > [ ]; start only if census, self-test, and benchmark pass;
  > this approves this R4 scope only — no R3, no author
  > contact, no extension."
- **Decline:**
  > "Run C declined: no R3 and no R4 session; record it as
  > declined, not pending; re-present only if [named trigger
  > / I ask]."
- **Defer:**
  > "Run C deferred until [named trigger / date, e.g. A+R1
  > verdict + measured-rate re-pricing recorded]; no Run C
  > scope is approved before that."

## 7. Mirror / skip-N — trigger-gated, not owner-openable

Batch 48 / Batch 58 territory: no sourced mirror parameter
and no author-sourced skip N exist, theme LR = 1, and the
mirror image is unarchived (batch-54 seat 537 leg G3;
batch-50 seat 498 §3). **An owner line alone cannot open
this gate** — revival needs a sourced axis parameter
(breakdown / author post / provenance landing; the mirror
PNG alone is image evidence, not a parameter) plus
control-beating corroboration. The lines below only record
how a future trigger will be handled; none licenses a sweep
today, and Batch 58 yields to late-run Batch 48 precedence
(seat 500).

- **Approve the trigger rule (conditional, fires nothing):**
  > "Mirror/skip-N trigger rule approved: if a sourced
  > [mirror parameter / skip N] lands and is recorded, bring
  > me a one-line execution ask naming its source, caps, and
  > controls before any compute; until then no mirror or
  > skip-N search is authorised."
- **Decline:**
  > "Mirror/skip-N declined: even if a parameter lands, do
  > not revive these lanes without asking me again; record
  > as declined, not pending."
- **Defer:**
  > "Mirror/skip-N deferred until [named trigger / date];
  > no search and no re-presentation before that, trigger or
  > not."

## 8. Parent legs — live-browser / coordinator (seat 537)

Seven named open legs; none is a null, none is a lead, and
SURFACE-NULL stays forbidden until a leg actually runs
(seat 537 §5). All parent work below is **read-only, no
author contact, no posting, no joining anything** — the
members-only alliance chat (leg G1) needs its own recorded
approval and is not included in any line here. Legs may be
approved together in one session line or one at a time;
each closes only on its own evidence.

- **Approve (umbrella, one session):**
  > "Parent legs approved: one read-only live-browser session,
  > no contact, covering [list legs from below]; land captures
  > with provenance/hash as specified in seat 537, or record
  > date/session/error if deleted/unreachable; report counts
  > and outcomes only."
- **Leg lines (pick any subset into the umbrella, or send
  singly with the same read-only / no-contact terms):**
  - X replies + row 12 (legs 1+4): "view profile top-level +
    replies since status 2131453014422716899 and replies
    c. 2025-01-13 (P0 targets first), recover status IDs /
    reply parents / linked video, or forward an explicit
    deleted/unreachable outcome for final gloss-only marking."
  - Mirror PNG + promise screenshot (legs 2+3): "download the
    original 2026-12-11 mirror image at full size and capture
    the 2026-12-12 promise status, landed with
    archived:/screenshot_sha256: provenance, format stated."
  - Video metadata retry (leg 5): "retry the one known
    video's public metadata (title/channel/date/description
    only); a further 429 is recorded as UNRUN, not null."
  - Reddit-native route (leg 6): "check reddit.com by a route
    that can actually see it, on the named trigger
    [breakdown lands / prize moves / named solver claim];
    no calendar re-census."
  - Duplicate Shanks disposition (leg 7, coordinator, no
    browser): "either add a HINTS row + source file for
    status 1876302952450883586, or record its exclusion
    explicitly in HINTS.md as a counted duplicate re-send."
- **Decline:**
  > "Parent legs declined: run no live-browser/coordinator
  > leg; keep all seven legs named OPEN (not null, not
  > closed); re-present only if [named trigger / I ask]."
- **Defer:**
  > "Parent legs deferred until [named trigger / date]; no
  > session before that; legs stay OPEN and SURFACE-NULL
  > stays forbidden meanwhile."

## 9. Doing neither — recordable in one line

Neither-by-default is the realised state and accrues the
costs in seat 498 §4 (flip-path instruments holstered,
weights steady, preparedness decays); recording it makes
silence compliance with a decision, not an open question.

> "Neither for now: Gate A neither approved nor declined,
> B1/B2/H2/tail/Run C not approved, mirror/skip-N trigger
> not fired, parent legs not run, as of [date]; review
> trigger = [breakdown landing / prize movement / date];
> expiry = [date / batch]."

---

## What no line above authorises

| Line | Does not authorise |
|---|---|
| A1–A3 | Any build/run; reserve questions; a second follow-up; another channel |
| B1 | Owner-PC session (B2/G11); author contact; Run C |
| B2 | Run C; tail p; author contact; wider Option; silent scope/window change |
| H2 | Author contact; solver build; any MITM run |
| Tail p=10 / p=11 | Each other; Run C; p≥12 (DEAD, trigger-only) |
| Run C R3 / R4 | Each other; author contact; whole-tier scope without band-cap-raise line |
| Mirror/skip-N rule | Any compute today; opening without a sourced parameter |
| Parent legs | Author contact; posting; joining the alliance chat; closing a leg without its evidence |

Candidates checked: **0**. Hits: **0**. NOT SOLVED.
Draft only — no contact made, no run authorised, no commit,
no shared-file edit; this file is the seat's only write.
