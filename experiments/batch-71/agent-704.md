# Agent 704 — Control B design: four ruling options refreshed as owner one-lines (Batch 71)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Design/paper only: no control, lookup, oracle, or gated execution
run; no local build/linter/test/grind; no throwaway file, marker,
or non-zero count declaration written anywhere; no shared file
edited; no commit. This file is the seat's only write. Counts
only; no candidate/fragment/scalar/key material. **Draft only —
no ruling is made by this seat, and nothing below authorises any
execution.** Naming: control B1/B2 are the batch-52 census-gate
negative controls (seat 512), not Gate B1/B2 (solver build /
MITM session).

## Hypothesis

Seat 633's four verbatim B-route ruling options can be refreshed
into owner-sayable one-lines — verbatim coordinator record text
unchanged — with public-scratch vs private-mirror consequences
stated plainly enough that the owner can pick one line, or none,
without re-reading seats 512/587/633. Silence selects nothing.

## Method / refresh check

Read: `agents/ROSTER8.md` header + Batch 71 section;
`experiments/batch-64/` README + seat 633 (options source), with
631/632/634 state lines via the README; seat 512 §§3–4
(protocol + public-repo risk, the consequence source);
`experiments/batch-70/README.md`; seat 679 §2.2 (options already
re-quoted once, batch 68). Grep for B-route / private-mirror /
public-scratch across batches 65–70 for any ruling since 633.

Refresh findings (counts only):

- Ruling lines on record since seat 633: **0**. Batches 65–70
  carry only "B-route ruling owed / still owed" records (68/678,
  69/689, 70/691, 70/695, 70/697, 70/699, Batch-70 README);
  seat 679 re-quoted the four options unchanged. The options
  therefore need refreshing of framing, not of substance: no
  option has been selected, superseded, or made moot.
- State unchanged: CONTROLS-OPEN-CARRIED; control B STILL-OPEN,
  unrun, 0/2 forms observed failing in CI; blocker is the
  ruling, not wiring (633). Control A queued behind this ruling
  (587 sequencing, via 632); control C needs no ruling (634).
- New context since 633: ROSTER8 makes Batch 71 the design batch
  (this seat) and Batch 76 the possible controls-execution
  batch, gated on this ruling for A/B. That changes *when* a
  ruling would be spent, not what any option means.
- Weights K 6.4 / P 5.5 / N 88.1 verbatim; LR = 1; no flip path
  (ROSTER8 Batch 71 LEDGER/design).

## The four options, refreshed

How to use: the owner says one owner one-line (or none). The
coordinator then records the matching verbatim line — seat 633
text, character-for-character — in the batch README of record.
The owner one-line is the decision; the verbatim line is the
record. Neither line, by itself, runs anything: execution still
waits for its gated batch (Batch 76 design) and the seat-512 §3
protocol binding on whichever route is chosen.

### Option (i) — Public scratch branch

- Owner one-line: "Run control B on a public scratch branch,
  shortest lifetime, seat-512 protocol binding."
- Coordinator records verbatim: "Control B route: public
  scratch branch, shortest lifetime, seat-512 §3-4 protocol
  binding"
- Consequence: strongest possible evidence — the two forms
  (B1 bare-marker, B2 non-zero count declaration, described in
  words only) observed failing in *this* repo's CI, satisfying
  seat-434 §4 item 3 as originally specified, no acceptance
  caveat needed. Price: each planted declaration is
  world-readable the moment it is pushed to this public repo,
  and deleting the branch minutes later is hygiene, not
  retraction — the commit stays reachable by sha for a time and
  may persist in forks, caches, event feeds, search indexes,
  and screenshots (512 §4). Foreseeable harm is a false alarm:
  the synthetic throwaway misread or quoted out of context as a
  solve declaration. Mitigations are already frozen in 512
  §§3–4 (disclaimer lines above the tripping line, branch/commit
  wording, coordinator watching, one run at a time, no PR or
  draft-only never merged, branch deleted as soon as the red
  step is observed) — they shrink the exposure window; they do
  not make it zero, and the owner is accepting the residual.
- Unblocks: control B execution, and control A behind it
  (587 sequencing). Census-gate closure still additionally
  needs the seat-514 floor-breach plant + benign near-miss
  (633 scope note) — B1+B2 red alone is not gate closure.

### Option (ii) — Private mirror, accepted as closure evidence

- Owner one-line: "Run control B in a private mirror with the
  identical workflow, and I accept that as closure evidence."
- Coordinator records verbatim: "Control B route: private
  mirror with identical verify.yml, accepted as closure
  evidence for seat-434 §4 item 3"
- Consequence: zero public exposure — no planted declaration
  ever touches the public repo, so no false-alarm surface at
  all. Price: weaker evidence, permanently labelled as such.
  It proves the pattern and step logic bite under an identical
  `verify.yml`; it does not prove *this* repo's CI bites
  (mirror drift, settings, or trigger differences are exactly
  what it cannot see). That is why seat 512 §4 / 633 require
  the acceptance to be explicit in the recorded line: the gate
  item must not silently close on weaker evidence than
  specified. The mirror's workflow identity (same file, checked
  how) becomes part of the recorded evidence, or the weakness
  compounds.
- Unblocks: same as (i), on the accepted-weaker basis. If a
  later reader disputes mirror evidence, the dispute is with
  this recorded acceptance, not with missing data — which is
  the point of recording it.

### Option (iii) — Private mirror first, then public confirmation

- Owner one-line: "Prove control B in a private mirror first,
  then one public confirmation run per form."
- Coordinator records verbatim: "Control B route: private
  mirror first, then one public confirmation run per form"
- Consequence: belt and braces, at double cost. The mirror leg
  de-risks the public leg (protocol, wording, cleanup rehearsed
  where a mistake is invisible), and the public leg then
  supplies full-strength evidence as in (i). But the public
  exposure of (i) is *not* avoided — it is only better
  rehearsed — so this option is not a privacy compromise; it is
  an execution-confidence compromise. It also creates two
  evidence sets to record and reconcile, and a mirror-green /
  public-red (or reverse) split would itself become an item to
  disposition. Worth its cost only if the owner values
  rehearsal over simplicity; on pure evidence-per-exposure it
  is dominated by (i) if exposure is acceptable and by (ii) if
  it is not.
- Unblocks: same as (i), after both legs; control A sequencing
  waits for the public leg unless the owner line says otherwise
  (it does not, as drafted).

### Option (iv) — Defer to a named trigger

- Owner one-line: "Defer control B until [named trigger];
  controls stay open-carried meanwhile."
- Coordinator records verbatim: "Control B deferred until
  [named trigger]; CONTROLS-OPEN-CARRIED stands"
- Consequence: no exposure, no evidence, no cost now — and no
  progress: CONTROLS-OPEN-CARRIED stands, control A stays
  queued behind it, Batch 76's A/B legs cannot launch, and
  every future synthesis keeps carrying the item (as batches
  64–70 already have, six batches of carry since 633's options
  were drafted in batch 64). Deferral is legitimate only with
  the trigger actually named — an unnamed deferral is silence
  wearing a label, and silence already does that for free.
  Fill-in candidates for the bracket (examples only, owner
  picks or replaces): "before any gated run that relies on the
  census gate", "Batch 76 launch", "a parameter-bearing author
  or breakdown statement lands". A date alone is the weakest
  form: it re-presents the same decision with no new
  information.
- Unblocks: nothing until the trigger fires; then the owner
  still owes a choice among (i)–(iii). Deferral postpones the
  ruling, it does not replace it.

## Public-scratch vs private-mirror, side by side

| Axis | Public scratch (i, and iii's second leg) | Private mirror (ii, and iii's first leg) |
|---|---|---|
| Exposure | World-readable from push; deletion ≠ retraction (sha reachability, forks, caches, indexes, screenshots) | None outside the mirror |
| False-alarm risk | Real, mitigated by 512 §§3–4, residual accepted by owner | None |
| Evidence strength | This repo's CI observed red; meets 434 §4 item 3 as specified | Identical-workflow logic proven; this repo's CI not proven; weaker, acceptance must be explicit |
| Extra machinery | None — trigger already fires on branch push (633) | Mirror creation + workflow-identity check + identity recorded as evidence |
| Failure reading | Frozen (633): green planted run = gate defect, stays OPEN; red in earlier step = invalid; deleted branch without recorded run ID = unobserved | Same reading rules, applied to mirror runs; plus mirror/public divergence is a new disposition item under (iii) |
| What it never proves | Either route: B1+B2 red alone ≠ census gate closed (514 floor plant + near-miss still owed); neither route proves every conceivable declaration is caught (512 §2 evasions, out of scope) | Same |

## What no option does

- No option authorises a puzzle search, a lookup, Gate A/B1/B2,
  H2, tail, Run C, or any T/S row (679 §2.2, re-asserted). A
  ruling line authorises the seat-512 §3 control protocol on
  the named route, in its gated execution batch, nothing else.
- No option moves the weights or flips the puzzle state; at
  most Batch 76 flips the *controls* state (open →
  closed-with-controls), a readiness flip (ROSTER8 header).
- No option is selected by silence, by this draft, by Batch 71
  completing, or by Batch 76 arriving. Until one verbatim line
  is recorded, CONTROLS-OPEN-CARRIED and "B-route ruling owed"
  remain the correct carry, exactly as batches 64–70 carried
  them.

## Verdict

**Control B design refreshed, draft only: four seat-633 options
stand verbatim and unselected (0 ruling lines since batch 64);
owner one-lines and public-vs-private consequences stated
above; blocker remains the ruling, not wiring.** Recommended
presentation order to the owner is (i), (ii), (iv), (iii) —
strongest evidence, zero exposure, honest deferral, then the
dominated hybrid — but ordering is presentation, not a ruling,
and this seat makes none. Candidates checked: **0**. Hits:
**0**. NOT SOLVED.
