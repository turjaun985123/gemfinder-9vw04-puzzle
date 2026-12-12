# Agent 716 — Breakdown-post risk review: author-relations, copycat/scam replies, false parameters

**Candidates checked: 0. Hits: 0. NOT SOLVED.** LEDGER/design
only: nothing published, no author contact, no lookup, no oracle,
no gated execution, no shared file edited, no commit from this
seat. Sources read: `agents/ROSTER8.md` header + Batch 72 section,
seat 386 (batch-39, LR caps), `HINTS.md`,
`experiments/batch-71/README.md`, `PUZZLE.md` contradictions.
Weights **K6.4/P5.5/N88.1** verbatim (K 6.4 / P 5.5 / N 88.1),
Δ = 0, LR = 1 for this seat. This review authorises no post;
publication remains a Gate A owner line (seat 718/720 own the
options and synthesis).

## Verdict

**RISKS MITIGABLE ON PAPER, NOT ELIMINABLE — residual
author-relations and scam-amplification risk must be accepted
explicitly in the Gate A line, or the draft stays archived
(seat 719).** No risk below is reduced by posting sooner, louder,
or in more places; several are created by the post itself and
persist after any deletion (deletion ≠ retraction, cf. seat 704).
The single strongest mitigations are already in the programme:
one frozen text, one channel, timing after the author's promised
breakdown window (seat 714), intake before interpretation
(seat 715), and seat-386 caps applied unchanged (§4). If any of
those is absent at posting time, this seat's rating flips to
**do-not-post until restored** — that is a design condition, not
a veto this seat can enforce.

## 1. Author-relations risks

Context that prices this section: the author's last recorded
statement (2026-12-12, `HINTS.md`) promises their own breakdown
"sometime next week". A programme post landing inside that window
is therefore not filling a silence; it is competing with a
promised author artefact. Gate A (A1–A5) is unapproved and no
author contact has occurred; a public post must not become a way
to obtain by publicity what Gate A has not approved privately.

| # | Risk | Mechanism | Mitigation (design only) | Residual |
|---|---|---|---|---|
| A1 | Pre-emption / thunder-stealing | Post appears before the promised breakdown; reads as impatience or a claim to own the narrative | Timing rule owned by seat 714: not before promised window + index lag has plausibly passed; draft states it is a solver-side summary, not the breakdown | Author may still read any timing as pressure |
| A2 | Perceived accusation | Naming the `PUZZLE.md` contradictions (mask/WIF, Base58, software-vs-Brian, lowercase) in public can read as "the puzzle is flawed / you misled us", however neutral the intent | Contradictions phrased as open parameter slots (seats 711/713), never as defects; no flawed-vs-metering language in the post; no closeness claim | Tone is judged by the reader, not the draft; screenshot excerpting can strip the neutrality |
| A3 | Scale intimidation / pile-on trigger | Citing programme scale (hundreds of agents, batches) can read as a mob arriving, and third parties may harass or spam the author in the thread | Post does not cite agent counts as leverage; no call to action directed at the author; no repeated tagging; moderation/stop rules seat 717 | Third-party behaviour is not controllable once posted; this is the main irreducible risk |
| A4 | Gate A circumvention | A public ask for parameters is functionally the author ask, minus the approval | Explicit in the Gate A line: approving the post approves exactly this text/channel/timing, and nothing else (no DM follow-up, no second channel, no re-post) | If the owner line is vague, every later improvisation inherits false cover |
| A5 | Defensive / immunising reply | Author replies with theme, closeness, GIF, or "not at face value" — historically the dominant reply shape in `HINTS.md` | Pre-committed handling: seat-386 `ANS-ACK`/`ANS-EVASIVE`, LR = 1 (§4); draft promises no reaction contingent on answer content | Disappointment pressure to "clarify" publicly = iterative extraction, forbidden by seat 386 §4 without new approval |
| A6 | Explicit refusal / block / retraction | Author asks not to be contacted, retracts a hint, or goes silent after posting | Refusal = park, no re-ask, no channel switch (seat 386 §§2–3); retraction coded `ANS-CONTRA` under its cap, never argued with in-thread | Relationship cost is paid even if LR handling is perfect |
| A7 | Silence misread by our own side | No reply gets narrated as deflection, guilt, or confirmation | Seat 386 §3 verbatim: silence LR = 1, Δ = 0, schedule fact only; seat 715 intake records "no detector fired / not landed", never a null | Internal discipline risk only — fully mitigable by citing §3 in the intake record |
| A8 | False endorsement / misattribution | Readers take the post as author-endorsed or official, especially if it summarises hints accurately | Draft self-labels as unofficial solver-side work; no author handle in a way that implies endorsement beyond factual reference | Copycats can strip the label (§2) |
| A9 | Commitment lock-in | Post wording accidentally promises a follow-up, a prize split, a solver release, or a deadline | Seat 712 text freeze checked against a no-promises list before any Gate A line; one post, no thread of additions | Edits after posting create two versions; both will circulate |

Net author-relations judgement: the post's expected information
gain is a parameter the author has so far not supplied through
29 recorded hint rows, while its relationship cost is front-loaded
and irreversible. That asymmetry is exactly why Gate A, not a
seat, owns the decision — and why seat 719's archive fallback
costs nothing in weights.

## 2. Copycat / scam reply risks

A public parameter request is also a public announcement that an
audience exists which wants operational detail about a funded
puzzle. That audience is the scam target, and the post lends the
scam its credibility and its vocabulary.

| # | Risk | Shape it takes | Handling (design only) |
|---|---|---|---|
| S1 | Author impersonation | Lookalike account replies with a "parameter", a "breakdown", or a claimed solve | Authentication before classification (seat 386 §5.9): primary capture from the established author account with locator/date, else `ANS-UNVERIFIED`, LR = 1, no seat acts on it |
| S2 | Fake solve / key material | Reply purports to print a solution or key material, genuine or bait | `ANS-CLAIM`: stop-and-report; record source/date/claim type only; never copy key material into the repo, never import/verify it from a seat, no LR |
| S3 | Phishing / malware "solver" | Links to solver downloads, rainbow-table downloads, lookalike puzzle pages, "verify your wallet" flows | Post itself carries a no-downloads / no-fees / no-DM line (seat 712 to freeze wording); seats never click-run or fetch reply links as intake; links recorded as counts/types only |
| S4 | Fee / split / hint-selling | "I am close, fund the grind / buy the hint / split the prize" replies and DMs | Non-engagement; no seat negotiates, prices, or repeats the offer as a lead; a close-call claim without reconstructible method is theme (seat 386 §2) |
| S5 | Copycat post | Our draft reposted elsewhere with the unofficial label stripped, or with a scam link added | Canonical text archived in-repo at posting (counts/facts only); copies are `ANS-UNVERIFIED` material, never chased or corrected in public without a new owner line |
| S6 | Screenshot forgery | Fabricated author reply/breakdown screenshot circulates faster than any primary capture | Screenshot without primary capture = `ANS-UNVERIFIED`, LR = 1 however operational it looks (seat 386 §2); index/search silence never upgrades it |
| S7 | Reply-farming / brigading | Volume, likes, and quote-posts manufacture apparent consensus for a reading | Volume and warmth carry LR = 1 (seat 386 §5.6); multiplicity counted at intake (seat 715), best-of-many selection voids the trigger |
| S8 | Harvesting our respondents | Scammers DM people who reply helpfully, using the thread as a target list | Draft discourages DM contact and states the programme will not DM anyone; moderation cost and stop rules are seat 717's, named before posting, not improvised after |

No mitigation makes S1–S8 impossible; they are the standing cost
of a public thread about a funded puzzle. The design goal is
narrower: ensure no scam artefact can enter the ledger as
evidence, and no seat behaviour (clicking, quoting, arguing,
correcting) amplifies it. Fail-closed throughout: unverifiable
means LR = 1 and no action, not "probably fine".

## 3. False-parameter handling

A parameter can be false in four distinct ways, and they must not
be merged, because the handling differs:

1. **Non-author parameter, honestly offered.** A community reply
   supplies a slot value (mirror reading, skip interval,
   rainbow-table target, BSGS bound, mask reading — seat 713
   slots). This is a *hypothesis*, not an author statement: it
   borrows none of seat 386's author-statement caps, carries
   LR = 1 for K/P/N until tested, and enters only through
   seat 715 intake + dead-lane screen + a pre-registered bounded
   test if one is ever approved. Plausibility is not provenance.
2. **Non-author parameter, dishonestly offered** (S1/S4/S6).
   `ANS-UNVERIFIED` or scam handling above; LR = 1; the
   operational appearance is the bait, not a reason to test
   first and authenticate later.
3. **Author parameter that is wrong, mistaken, or later
   retracted.** Coded under seat 386 as written: stage-A cap
   applies, flip only via the bounded corroborating test;
   retraction `ANS-CONTRA`, LR ≤ 2 against the package the
   retracted hint supported (LR = 1 if it was already demoted),
   old LR removed, never kept alongside the update. A claim
   contradicted by the existing record prices reliability, and
   top-of-range pricing is unavailable to the rest of that answer.
4. **Author theme dressed as parameter.** Restated hints,
   closeness, imagery, narrative resolution of a contradiction
   without the missing slot value: quote-or-theme (seat 386
   §5.2), dedupe against `HINTS.md` first (§5.3), ambiguous
   defaults to theme, grade B at most / LR ≤ 2 for narrative
   resolution, and no dead lane revives on it (§5.4).

Cross-cutting rules, all inherited, none new:

- **No ad-hoc testing on arrival.** A landed parameter — from
  anyone — authorises no lookup by the seat that notices it.
  Routing is intake (715) → slot/skeleton match (713 / Batch 73)
  or late-run precedence (Batch 48 for mirror/skip-N) → exactly
  one bounded, pre-registered follow-up sized to the mechanism,
  controls first, cap and stop rule frozen before any check.
- **Missing slots stay missing.** A partial parameter routes to
  formalisation checking 0; sweeping the open axes is the dead
  enumeration renamed (seat 386 §2). No neighbouring-parameter
  sweep, no interval run, no MITM change follows from a reply.
- **Strongest statement only.** One answer event, one evidence
  event; ten partial replies do not sum to one parameter, and
  statements pointing at different families are never netted or
  multiplied (seat 386 §4). Reply *count* is not evidence.
- **Ledger hygiene.** Reply material never merges into
  `HINTS.md` (author record only). Intake keeps provenance,
  dedupe result, and class per statement (seat 386 §6 table);
  a false parameter that entered as a hypothesis is recorded as
  tested-and-failed or untested, never silently dropped, so it
  cannot re-enter later as "new".
- **Cost honesty.** The price of a false grade-A parameter is
  one bounded follow-up batch plus controls — real, but capped
  by pre-registration. The uncapped cost only appears if the
  programme breaks its own rules (sweeps, re-asks, second
  follow-ups); every such break is a deviation that drops the
  affected claim to inconclusive (seat 386 §5.1).

## 4. LR caps per seat 386 — unchanged

Posting a breakdown-request changes the channel, and seat 386 is
explicit that channel confers no premium and no penalty. Caps
below are inherited verbatim in effect; this seat re-prices
nothing and adds no post-specific cap, bonus, or discount.

| Reply content | LR cap (statement alone) |
|---|---|
| Silence / non-response / seen-receipt | **LR = 1, Δ = 0** — never deflection, never a null |
| Theme / closeness / recap / imagery / promise | **LR = 1, Δ = 0**, however warmly worded |
| Evasive non-answer, no parameter | **LR = 1, Δ = 0** |
| Unauthenticated / second-hand / impersonation-possible | **LR = 1, Δ = 0** until primary capture |
| Non-author hypothesis (honest community parameter) | **LR = 1** for K/P/N until a pre-registered test; no author cap borrowed |
| Partial parameter, slots still open | **LR ≤ 2** compatibility; formalisation only, no sweep |
| Worked example pinning only some slots | **LR ≤ 2**; grade A only for slots actually pinned |
| Complete operational specification / complete grey worked example | Judgement **LR ≤ 10**; flip only via bounded corroborating test |
| Rival-killing, live rival | Judgement LR 2–3 vs named rival; shared capped Δ only, once |
| Retraction of a prior hint | **LR ≤ 2** vs supported package; LR = 1 if already demoted |
| Self-contradictory slot | **LR = 1** for that slot until resolved by author statement |
| Explicit refusal of the dummy-example ask | Single pre-registered deflection Δ, at most once ever, then park; any other refusal LR = 1 |
| Claimed solve / prize movement | No LR; `ANS-CLAIM` stop-and-report |

Flip bars stand above every statement cap: LR ≥ 20 (K over N)
and LR ≥ 30 (P over N); **no uncorroborated statement alone —
author, community, or breakdown-post reply — clears either bar.**
Weights therefore remain **K6.4/P5.5/N88.1** verbatim through any
reply that is not a corroborating test result or a hit, and any
intake that moves them must show its Δ table or state Δ = 0.

## 5. Conditions and blockers for seats 718/720

This review supports a POST-READY-DRAFT verdict only if all of
the following are simultaneously true at decision time; each
missing item is a named blocker, not a detail:

1. Gate A owner line approves exact text, channel, and timing —
   and explicitly accepts the residual A3/S1–S8 risks above.
2. Timing respects the promised-breakdown window + index lag
   (seat 714); posting inside the window needs its own explicit
   owner justification, recorded, not assumed.
3. Draft carries the unofficial label, no-promises check, and
   no-downloads/no-fees/no-DM line (seat 712).
4. Intake (715) and moderation/stop rules (717) are staffed
   before posting, with seat-386 caps cited in the intake form.
5. One post, no DM companion, no re-post, no iterative
   extraction; refusal/silence handling pre-committed per §1.

If the owner declines or defers, seat 719's archive path is the
zero-risk terminus: no weight movement, no re-draft on a calendar,
draft retained as decision-pack annex.

## Verdict (restated)

Author-relations risk is front-loaded, partly irreducible
(third-party pile-on, tone-as-read), and asymmetric against the
parameter gain; copycat/scam replies are a standing cost of a
public thread, containable at the ledger boundary by
authentication-first and `ANS-CLAIM`/`ANS-UNVERIFIED` handling;
false parameters are handled without new machinery — provenance
separates hypothesis from author statement, and seat-386 caps
(LR = 1 theme/silence/unauthenticated, ≤ 2 partial, ≤ 10
complete, flip bars 20/30 above all statement caps) apply
unchanged to every reply channel. Nothing here publishes,
contacts, or authorises anything. Candidates checked: **0**.
Hits: **0**. NOT SOLVED. Weights K6.4/P5.5/N88.1 verbatim, Δ = 0.

## Next

- Seat 717: price the moderation/detector cost of S3/S7/S8 and
  A3 before any posting decision; stop rules named in advance.
- Seat 718: owner one-lines must include explicit residual-risk
  acceptance (condition 1) alongside approve/edit/decline/defer.
- Seat 720: POST-READY-DRAFT only if §5 conditions 1–5 all hold;
  otherwise blocker named, gate named, nothing published.
