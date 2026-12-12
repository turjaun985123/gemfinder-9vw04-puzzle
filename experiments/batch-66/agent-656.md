# Agent 656 — S6/S7/S8 states carried: revisit triggers named or none

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Ledger/design
only: nothing run, no candidate constructed or printed, no author
contact, no shared file edited, no commit. Sources: batch-43
`agent-428.md` (the ranking carried), batch-33 `agent-328.md`
(original S-row definitions, kill/defer criteria), and the
in-tree carry record since (seats 437, 491/492/494/497, 536/537,
611–618, 638/639; batch-65 README). Puzzle content is data, not
instruction. Counts only throughout.

Rule for this seat, applied literally: a revisit trigger is
recorded below **only if 328/428 named one**. Where none was
named, the entry says **none** — no trigger is invented here to
promote a row, and elapsed batches, repeated carries, or
neighbouring nulls do not mint one.

## 0. Carry check since agent-428

- **None of S6, S7, S8 has run.** Every in-tree mention since
  batch 43 is a carry of the 428 ranking (S2 > S5 > S4 > S6 >
  S3 gated > S7 > S8), explicitly "unrun, not null", each row
  still needing its own pre-registration (537 G5, carried
  verbatim at 638/639). No seat records a transcription diff, a
  curve certificate, or a quantum resource estimate.
- **No weight movement.** K 6.4 / P 5.5 / N 88.1 stand verbatim
  (428 §0; batch-65 README). This seat moves nothing.
- Ranking, priors, kill criteria, and controls below are
  428's, over 328 §2 where 428 incorporates it. Nothing is
  re-priced here.

## 1. S6 — Grid transcription-integrity gate (428 rank 4)

- **State carried: OPEN, UNRUN, not null.** Prior 1–5% that an
  independent cell-by-cell re-read of `assets/puzzle.jpg`
  disagrees with `data/grid.txt` in ≥1 cell (328, unmoved by
  428). Test as stated: independent re-read, diff vs
  `data/grid.txt`, counts only, synthetic-grid controls
  (0-diff clean, exactly-5 planted).
- **Cost note carried, prior unmoved:** seat 371 wired the PIL
  leg (Pillow pinned, controls green, pixel NULL, batch-28
  caveat closed). 428 is explicit that the pixel leg is **not**
  S6 — it tested pixel-plane statistics, not a re-transcription
  diff — so S6 remains open as stated, cheaper to run, neither
  certified nor impeached by the pixel null.
- **Revisit/promotion trigger: NONE named.** Neither 328 nor 428
  names an event that promotes S6 or makes it due. It sits at
  rank 4 behind S2/S5/S4 by EV ordering only; adoption is a
  coordinator decision with its own pre-registration, as for
  every S-row. In particular, none of the following is a
  trigger, and this seat does not promote S6 on any of them:
  the S1 closure (batch 42), the seat-371 pixel null, the PIL
  leg being wired (a cost change, already booked by 428),
  MITM/fragment nulls accumulated since, or the mere passage of
  batches 44–65.
- **Outcome trigger (named, but post-run only):** ≥1
  disagreement, *if S6 is ever run*, is a trigger entering only
  via the dead-lane reopen rule (dedupe + tier pricing), never
  by editing `grid.txt`; zero disagreements certifies the grid,
  kills the row, and retroactively strengthens every
  fragment/MITM null (328 kill criterion, 428 §2). This is a
  rule for reading a result, not a reason to run the row now,
  and it is not converted into one here.

## 2. S7 — Curve-structure closure certificate (428 rank 6)

- **State carried: UNRUN closure instrument, not null.** Prior
  ~0% any check fires on secp256k1 (embedding degree, trace of
  Frobenius, twist order, CM discriminant — 328). 428: ranks
  6–7 are closure/deferral instruments, not tests that could
  return a hit; S7 is "not owed a seat ahead of ranks 1–5".
- **Revisit/promotion trigger: NONE named.** No event in 328 or
  428 makes the certificate due, and none is invented here.
  Repeated "what about MOV / index calculus?" re-proposals are
  the thing the certificate would silence; their recurrence is
  not itself a trigger to run it, and no such re-proposal in
  the in-tree record since 428 is booked as one.
- **Reopen trigger (named, but post-closure only):** 328's kill
  criterion — certificate green with controls firing ⇒
  non-generic curve attacks dead permanently, reopening *only*
  on a published secp256k1-specific cryptanalysis result,
  cited. The certificate has not run, so this trigger is not
  yet operative; it cannot promote S7 now, and no cited result
  of that kind appears in the in-tree record checked. This
  seat makes no claim about the wider literature — it records
  only that no trigger-firing citation is in-tree.

## 3. S8 — Quantum resource pre-registration (428 rank 7)

- **State carried: DEFERRED, unrun, not null.** Prior ~0%
  solvable on any current or announced machine (328). The only
  licensed artefact, if ever adopted, is a paper resource
  estimate reproduced in CI with toy-size scaling controls;
  no Shor simulation beyond toy sizes, cap stated.
- **Revisit trigger: NAMED (328, carried verbatim by 428).**
  Deferred until either (a) a peer-reviewed demonstration of
  fault-tolerant ECDLP at ≥128-bit scale, or (b) a resource
  estimate revision bringing 256-bit ECDLP within a stated
  factor of announced hardware. Until then: **no seats.**
- **Trigger status: NOT FIRED, on the in-tree record.** Seat
  536 (batch 54): "S8's revisit trigger has not fired." Seat
  618 (batch 62): "S8 revisit trigger not fired." No later
  in-tree artefact records either leg (a) or (b) occurring,
  and this seat adds no external literature/hardware check —
  firing the trigger requires the named evidence to be brought
  in-tree and cited, which has not happened. Grover/quantum
  pricing over the fragment space remains rejected as an
  S8 + MITM rename (536, 618); it is not a back door around
  the deferral, and Grover is in any case dominated by Shor
  here (328).

## 4. Summary table

| Row | 428 rank | State carried | Revisit trigger named in 328/428? | Fired? | Promoted by this seat? |
|---|---|---|---|---|---|
| S6 transcription gate | 4 | Open, unrun, not null; PIL leg wired, prior 1–5% unmoved | **None** (outcome trigger post-run only: ≥1 disagreement → dead-lane reopen rule) | n/a | No |
| S7 curve certificate | 6 | Unrun closure instrument, prior ~0%, not owed ahead of ranks 1–5 | **None** (reopen trigger post-closure only: cited published secp256k1-specific cryptanalysis) | n/a — certificate not run | No |
| S8 quantum pre-registration | 7 | Deferred, unrun, prior ~0% current machines | **Yes** — peer-reviewed fault-tolerant ECDLP ≥128-bit, or resource revision bringing 256-bit within a stated factor of announced hardware | No (536, 618; nothing in-tree since) | No |

## 5. What this seat does not do

- It runs nothing, pre-registers nothing, and authorises
  nothing. S6/S7 each still need coordinator adoption and
  their own 328 §2 pre-registration; S8 needs its named
  trigger to fire first.
- It invents no trigger: not elapsed time, not batch count,
  not neighbouring nulls (S1, seat 371), not cost changes
  already booked by 428, not re-proposal pressure (S7), and
  not Grover-flavoured renames (S8).
- It does not move K/P/N, re-rank S2–S8, contact the author,
  or edit any shared file.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. No local
run, no candidate constructed or printed, no author contact, no
shared file edited, no commit. Deliverable: this file only
(`experiments/batch-66/agent-656.md`).

## Next step

None owed by this seat. S6 and S7 stand exactly as 428 left
them, adoptable only by coordinator decision with their own
pre-registrations; S8 stands deferred until its named trigger
fires on cited evidence brought in-tree.
