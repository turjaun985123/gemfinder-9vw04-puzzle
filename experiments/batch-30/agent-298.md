# Agent 298 — Owner decision pack v3 (Round 3 synthesis)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Draft only: nobody was contacted, nothing was run locally, no shared
file was edited, no commit from this seat. This seat writes only this
file. Every decision below is **unapproved** until the owner says so
explicitly; silence/default is not approval for any of them.

Sources: batch READMEs 21–29 (this seat's assignment); agent-198
(decision pack v2, incl. §3 author message and §4 reading rules);
agent-260 §6 and agent-270 §5 (owner decision lines, carried
unchanged); agent-290 §0 (state entering Batch 29, breakdown-post
handling); `HINTS.md` (2026-12-12 breakdown post).

## 0. The three decisions, up front

Three independent, parallel owner decisions. None is gated on Batch 30
or on each other; none should wait for further batches. Doing none of
them by default is also a decision and should be recorded as one.

### Decision A — Author ask (unapproved since v2; unchanged)

> **Owner line:** "Approve sending one message to the author — three
> questions, no key material asked: (1) a worked dummy example of
> the grey map on a fake grid; (2) the output's type/length/alphabet
> and whether it is the WIF, part of it, or something hashed/searched
> to reach it; (3) did `9vw04` exist before the grid or was it taken
> from the key? Wording per agent-198 §3 verbatim unless you edit
> it; you send it, or explicitly delegate sending; at most one
> follow-up, then stop. Approve / decline / edit?"

- **Status:** framed in v2 (agent-198), re-framed in agent-260 §6 and
  agent-270 §5, still not approved, not sent. No seat has contacted
  the author; Batch 27's surface work was public-record only and
  explicitly excluded contact.
- **Why it still leads:** it remains the only named action that can
  reach the pre-registered flip thresholds (LR ≥ 20 K-over-N, ≥ 30
  P-over-N; agent-260 §4). Batches 21–29 produced no
  control-beating extraction and no hit, so the other two flip
  instruments have not fired either. A dummy example separates
  fixed-mechanism from no-fixed-mechanism; output shape decides
  whether fragment search, hashing, or interval search is even
  eligible; the token answer flips K/P order at minimum.
- **Odds, plainly (agent-198, judgement, unchanged):** ~70%
  locus-confirmation / theme / refusal-with-closeness, ~20% usable
  partial answer, ~10% a parameter. Silence is no update (the
  author's default state is long gaps). Even a deflection reprices
  the author models once (Δlog₁₀ = (−0.10, −0.10, +0.15) per
  agent-249 via agent-260), then the ask is parked.
- **New context since v2, priced honestly:** the author volunteered
  the 2026-12-12 breakdown promise unprompted (Decision C), and
  Batch 27 found his first-puzzle pattern favours flawed/underspecified
  construction over expert metering ~3:1 (judgement). Neither raises
  the ask's odds enough to re-price them; if anything, a forthcoming
  breakdown is a reason the owner *may* choose to sequence A after C
  — that sequencing choice is the owner's, and §3 prices it. It is
  not a reason to drop A: a "fast breakdown" in this author's record
  is at least as likely to be theme/closeness (LR = 1) as parameters.
- **Reading rules:** agent-198 §4 mechanically (dummy example ⇒
  pre-register its exact instantiation, one bounded batch; output =
  WIF/fragment ≥ 36 ⇒ fragment lane priced, MITM per Decision B;
  output = ~36-char frame hashed ⇒ mask-middle revives in stated
  form only; theme/GIF/closeness ⇒ LR = 1, no new seats;
  contradiction of known facts ⇒ not a spec, do not enumerate the
  impossible literal; refusal/silence ⇒ park, no chasing). Reserve
  questions (mirror, rainbow, Shanks, grid process) are not
  included; one per reply only if he engages. Fallback if only one
  question is sent: question 2.
- **Until approval: no contact** — no messages, replies, DMs, or
  sockpuppet engagement from any seat.

### Decision B — MITM owner-PC Run A (unapproved; design READY, run NO-GO)

> **Owner line:** "Approve one session on your PC for MITM Run A —
> frozen spec R0, L = 36, grand-union F = 169 fragments, placements
> p = 2..9, exact command per seat 210 §4, checkpoint/resume and
> sealed-hit protocol ready before starting. Minutes-class by seat
> 207's model (estimate until benchmarked on your PC). A clean null
> is the modal outcome and closes exactly that tier. Approve the
> session / decline / defer?"

- **Status:** design READY since Batch 21 (seat 210 readiness);
  real run NO-GO until the gates below are evidenced *and* the owner
  approves a session. Real candidates checked by the MITM lane so
  far: **0** (synthetic proofs only). Nothing in Batches 22–29
  re-froze, re-ranked, or substituted for Run A: Batch 22 priced the
  census and tiers (R0 frozen F = 169; R1 L37–40; decision rules
  D1–D8; p ≥ 12 dead at family scale; L24–28 infeasible any F ≥ 1),
  Batch 23's grey-residual nulls and Batch 29's algebra
  (ALG-CONDITIONAL-ONLY, no interval derived) neither create nor
  destroy fragments in R0.
- **Gate checklist, each evidenced against an artefact, not prose:**
  RELATION_HIT harness fix + self-test green (seat 202, Batch-21 CI
  green — the v2 prerequisite E is therefore closed); synthetic
  planted-fragment recovery + deterministic negative control
  (seats 206/208); checkpoint/resume + sealed-hit protocol ready
  (seat 209); **benchmark measured on the owner PC** (open — seat
  207's minutes-class figure is a model estimate until measured);
  owner approval of the session (open — this decision). A gate with
  no artefact is an open gate; the two open gates are both
  owner-side, which is why this decision is the whole remaining
  critical path for the lane.
- **Why independent:** a true interior fragment is searchable whether
  the author was key-first, puzzle-first, or neither. Direction
  verdicts (K-STRAINED Batch 25, P-STRAINED Batch 26,
  D-BOTH-STRAINED / null leads K ≈ 6.4% / P ≈ 5.5% / N ≈ 88.1%,
  seat 259) neither create nor destroy fragments, and simulation,
  encoding-zoo, and algebra batches must not delay it further. It is
  the only unilateral lane that can solve the puzzle outright
  without the author. Expansion tiers (Run B/C) keep seat 220's
  sequencing and D1–D8; controls are never searched.
- **Reading rules:** HIT / RELATION_HIT = solved, stop immediately,
  token + counts only leave the machine, key/WIF never printed,
  committed, or logged (standing law). Clean null closes exactly
  the searched tier (unique fragments × placements as run) and
  nothing wider — not grey, not direction, not the puzzle.
  Interruption without resume ⇒ counts are lower bounds, no closure.
  Run A/B/C counts never merged; gross never summed as unique.
- **Honest prior:** low, and lower than at v2 in one respect: grey
  has now also failed its nine residual cells (Batch 23) on top of
  never beating controls in the census (F = 169 real vs
  202/254/267/228 control counts, Batch 22). The lane is worth its
  one session because it is bounded, cheap, and decisive in both
  directions for its declared scope — not because success is likely.
  A null is the modal outcome, priced in advance so it is read as
  tier closure, not failure.
- **Until approval: NO-GO.** No MITM/BSGS/Kangaroo run on any
  machine, including via Batch 30 seats. Batch 29 derived no
  interval, so no algebraic search is run-eligible either
  (≤ 2^90 run / > 2^110 refuse rule has nothing to apply to).

### Decision C — Breakdown watch (new in v3; unapproved)

> **Owner line:** "The author posted on 2026-12-12: 'Sometime next
> week I'll do a fast breakdown on the puzzle so far. Happy
> hunting.' Approve a passive watch for that breakdown — public
> record only, no contact, no engagement — with any
> parameter-bearing content treated as a named trigger and
> theme/closeness content treated as LR = 1? Approve / decline /
> set the cadence yourself?"

- **What exists:** one top-level post, 2026-12-12 00:16,
  `https://x.com/GemfinderOfX/status/2131453014422716899`, recorded
  in `HINTS.md`; no other new top-level posts at recording time;
  replies not visible logged-out. Batch 27 (public surface) closed
  SURFACE-NULL on the index, prize unmoved as of 2026-12-12 (seat
  268, two explorers), with X replies unindexed and a live-browser
  check flagged to the parent. Batch 28's README and agent-290 §0
  both carry the post as a surface item: LR = 1 until it lands with
  parameters; it authorises no contact and raises no lane's prior.
- **What approval would mean, concretely:** a named, bounded,
  passive watch — periodic public-record checks for the breakdown
  post (and only it), each check logged with date and result
  (landed / not landed / replies-only), archiving the post's text
  and any images into the repo record if it lands. No replies, no
  DMs, no likes/follows from programme accounts, no prompting the
  author to hurry. Cadence and stop date are the owner's to set;
  a sane default to approve or edit: check daily for two weeks from
  2026-12-12 (the promise was "sometime next week"), then weekly
  for a further month, then stop and record non-delivery as the
  outcome. The live-browser X-replies check flagged by Batch 27 is
  a parent task, not a seat task, and is part of this decision if
  the owner wants replies covered, not just top-level posts.
- **Reading rules, pre-committed:** parameter-bearing content
  (a worked example, output shape, pool/base/order, an interval, a
  rule that kills a rival) = named trigger: pre-register its exact
  instantiation, one bounded batch sized to the mechanism, before
  resuming any roster; agent-198 §4 rows apply as for an author
  answer. Theme/closeness/GIF content = LR = 1, no new seats, no
  weight movement. Content contradicting known facts = not a spec.
  Non-delivery by the stop date = weak evidence only, consistent
  with the episodic author model; it does not by itself reprice
  anything, and it must not be converted into a reason to chase
  (that would collapse C into an unapproved A).
- **Why it needs its own approval:** a watch is recurring scheduled
  work and recurring attention; it should exist because the owner
  chose it, with a cadence and an expiry, not accrete by default
  from batch to batch. Declining C costs little — the breakdown, if
  it lands, will still be in the public record when next looked at —
  except the small chance it is deleted or edited before capture,
  which is the honest price of declining.
- **Until approval:** no watch is running on this seat's authority,
  and this file schedules nothing.

## 1. What changed since decision pack v2

V2 (agent-198, at ~190 seats) recommended: ask (A) + cheap closures
(D archive image, E harness fix) + bounded MITM lane (C), park (B)
as pre-committed default, further agents (F) only on a change of
state, another 100 agents not justified. The owner instead ordered
the programme onward; Batches 21–29 (90 seats, cumulative **290**,
each batch 10/10 ran) are now spent. Hits 0 throughout. NOT SOLVED.
What those seats bought, per the batch READMEs:

- **MITM lane went from pricing to ready-to-run, and then stopped at
  the owner's door.** Batch 21 built and synthetically proved the
  solver (planted-fragment recovery, negative controls,
  checkpoint/resume, sealed-hit protocol; CI green run 48925898510
  after one red) and closed v2's harness prerequisite E (seat 202).
  Batch 22 censused and priced the fragment tiers and froze Run A
  (R0, F = 169, p = 2..9). Real candidates checked: still 0. The
  lane's remaining gates are the owner-PC benchmark and the owner's
  session approval — Decision B.
- **Grey is demoted, with the residual cells now also null.**
  Batch 22: real extracts never beat matched controls. Batch 23:
  all nine residual cells null as enumerated (checked 35,239,
  truncated 0, hits 0, relation_hits 0; CI 48926512066 green first
  push). No grey revival absent a sourced parameter or control
  separation.
- **Digit generator CLOSED, provenance-only** (Batch 24, seat 240):
  simple RNG/spreadsheet/constrained models rejected as sole
  mechanism (~99k simulated streams, oracle-checked 19,022, hits 0).
  Letter cycle is a two-block decomposition, not shuffle-shaped
  (seat 239). Reopens only on seat 240's named triggers.
- **Both construction directions strained; the operational null
  leads.** Key-first K-STRAINED as simulated (Batch 25), puzzle-first
  P-STRAINED as simulated (Batch 26), judgement weights
  K ≈ 6.4% / P ≈ 5.5% / N ≈ 88.1% (seat 259). These are simulation
  verdicts about construction stories, not evidence about the key;
  flipping N still needs LR ≥ 20/30 from a control-beating
  extraction, a parameter-bearing author answer, or a hit — none of
  which Batches 21–29 produced.
- **Public surface null; prize unmoved** (Batch 27): nothing new in
  the public index, aggregators lag this repo, close claims
  unreconstructible (LR = 1), X replies unindexed (live-browser flag
  to parent), one known video's metadata unreachable (429).
- **Encoding zoo round 2 null as enumerated** (Batch 28,
  ENC-NULL-AS-ENUMERATED; checked 83,432, truncated 0, hits 0;
  seat 274's pixel leg PIL_MISSING, i.e. unrun, not null).
- **Algebraic lanes conditional-only** (Batch 29,
  ALG-CONDITIONAL-ONLY): no interval derived, BSGS containment fails
  or falls >86 bits short, GLV/kangaroo/rainbow closed for this
  shape; the one repricing (negation tiling, giant steps
  2^31.514 → ~2^30.6, seat 289) is bookkeeping for Decision B's
  lane, not a new search.
- **One new author surface item:** the 2026-12-12 breakdown promise
  — Decision C. It is the first author post since the grey-map
  sentence that could plausibly carry parameters, and it is also
  exactly the kind of post this author's record says may carry none.
- **V2's cheap closure D** (archive the 2026-12-11 mirror image,
  rerun seat 159) is not recorded as closed in READMEs 21–29; if it
  is still open it remains a minutes-scale parent/owner fetch, not a
  batch, and should be closed or recorded untestable before any
  park. This seat did not verify the archive state beyond the
  READMEs and flags it rather than asserting it.

Net: the binding constraint is unchanged from v1 and v2 — mechanism
identification, not checking capacity — but the option set has
narrowed to the three decisions above. Everything unilateral and
bounded has either been run to a null or is built and waiting on
Decision B; everything that could identify the mechanism runs
through the author (A or C).

## 2. Options not led with, and why

- **Park the programme:** still the correct pre-committed default
  once A/B/C are decided (sent-or-declined, run-or-declined,
  watched-or-declined) and no trigger has fired. Reopen triggers
  (any one): (1) parameter-bearing author answer or breakdown
  content; (2) new operational/falsifiable author hint; (3) public
  close-call method disclosure or prize movement on-chain;
  (4) seat-159 rerun finding a real asymmetry; (5) prize materially
  increases. Parking is refusing to pay enumeration prices for an
  identification problem; nothing decays while parked.
- **Further agents / Round 4:** v2 said another 100 was not
  justified; 90 more seats since have strengthened, not weakened,
  that judgement — each themed batch (grey residual, generator,
  key-first, puzzle-first, surface, encoding zoo, algebra) closed
  its lane as enumerated at hits 0. A Round 4 roster, if the owner
  orders one under the standing order, should be designed from
  ranked gaps with a named entry gate and flip path per batch
  (agent-260 §5 pattern), and maintenance/census batches labelled
  as such so the owner can price them. Undirected seats remain the
  most expensive way to learn the least. This pack does not design
  Round 4; it insists the three decisions not be buried under it.
- **Bigger searches (BSGS/Kangaroo/rainbow, wider MITM tiers):**
  no interval exists (Batch 29), so interval searches cannot start;
  MITM expansion tiers keep seat 220's D1–D8 sequencing behind
  Run A's verdict, not ahead of it. Controls are never searched.

## 3. Recommended sequence

1. **Decide B first, because it is the only decision whose delay is
   pure loss:** the lane is built, frozen, and decisive for its
   tier; every batch since Batch 21 has routed around it. Approve
   the session (benchmark first, then Run A under seat 210 §4 with
   checkpoint/resume and sealed-hit protocol), or decline/defer on
   the record.
2. **Decide C in the same sitting:** approve the passive watch with
   a cadence and stop date, or decline and accept the
   deletion-before-capture risk. C is cheap and time-boxed; its
   only failure mode is existing without an expiry.
3. **Decide A explicitly — including its sequencing against C.**
   Two defensible orders: send A now in parallel (the ask does not
   depend on the breakdown, and the author's reply latency is long),
   or hold A until the breakdown lands or the watch expires (avoids
   asking questions the breakdown might answer, at the cost of
   weeks). Either is fine; drifting into a third state — A neither
   sent nor declined, re-framed every synthesis batch — is the one
   outcome this pack exists to prevent. If declined, record it as
   declined, not pending.
4. **Close or record v2's item D** (2026-12-11 image archive +
   seat-159 rerun) as a parent task, whichever way A/B/C go.
5. **Then park, or run a gated Round 4** — owner's standing-order
   call, priced by §2. Any trigger from A or C pre-empts the roster
   with one bounded, pre-registered batch sized to the mechanism.

Rationale in one line: run the one bounded search the programme has
actually earned, watch the one promised author artefact with an
expiry, put the author question to a yes/no instead of re-framing
it a fourth time, and otherwise stop paying enumeration prices for
an identification problem 290 seats have mapped.

## Candidates checked / Hits / Verdict

Candidates checked: **0**. Hits: **0**. **NOT SOLVED.**
Decision pack v3: three unapproved owner decisions lead — (A) author
ask, unchanged since v2; (B) MITM owner-PC Run A, design READY, run
NO-GO, remaining gates owner-side; (C) passive breakdown watch, new,
needs cadence + expiry. Park remains the pre-committed default after
they are decided; further agents only on a named trigger or a gated
roster the owner prices knowingly. No author contact, no local run,
no shared file edited, no commit from this seat.
