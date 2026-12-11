# Agent 200 — Final report draft for the owner (Round 2 synthesis)

Status: **NOT SOLVED. Candidates checked by this seat: 0. Hits: 0.**
Synthesis/reporting only: no script, no local run, no candidate
constructed or printed.

**Pending fold-in, stated plainly:** batch 20 (seats 191–199) was
still running in parallel when this draft was written. The
coordinator must fold in its results — especially the reconciled
negative census (seat 192) and the CI-count audit (seat 199) —
before this is treated as the programme's final word. Nothing below
claims a batch-20 result.

## 1. The short answer

The puzzle is **not solved**, and nobody else has solved it either:
the prize (0.0202076 BTC) was re-verified unmoved, and seat 185
found no public solver progress or close-call method since Round 1.

Round 2 did real work, but its honest summary is mostly negative:
it tested the author's newest hint (the grey numbers are "a map —
they tell you which characters to take, and in what order")
exhaustively in its natural forms, and it demoted four hint themes
that Round 1 had left open. One genuine error was found and
corrected (seat 190, §6), which reopens one concrete, bounded test.
That test, plus one question to the author, is where the remaining
value sits — not in another hundred agents sweeping variants.

## 2. Agents that actually ran

- Round 1: **100/100** agents (batches 01–10).
- Round 2: **90/90 confirmed** through batch 19 (seats 101–190),
  10/10 in every batch 11–19.
- Batch 20 (seats 191–200): this seat (200) is written; seats
  191–199 were **pending** at write time. Do not quote "200/200 ran"
  until the coordinator confirms them.

## 3. Candidate totals — with the caveat that matters

**Gross counts are not unique candidates.** Seats deliberately
re-checked reference anchors, controls ran through the same
pipelines as real extractions, and several batches declare overlaps
in their READMEs. Summing the numbers below gives an upper bound on
work done, not a count of distinct keys ruled out. The reconciled
unique total is seat 192's job and is pending.

| Programme part | Checked (gross) | Hits |
|---|---:|---:|
| Round 1 oracle-checked | 275,629 | 0 |
| Round 1 controls / HASH160 lane (separate categories) | 5,320 / 14,869 | 0 |
| Round 2 batches 11–14, real | 334 + 270 + 6,035 + 9,304 = 15,943 | 0 |
| Round 2 batches 11–14, controls | 1,208 + 990 + 23,464 + 36,848 = 62,510 | 0 |
| Batch 15 (generator fingerprint) | 0 oracle candidates by design | 0 |
| Batch 16 (mirror) | 37,565 total (≈20,429 real + ≈17,136 controls) | 0 |
| Batch 17 (rainbow) | 53,247 oracle checked (real/control split not published) | 0 |
| Batch 18 (Shanks) | 6,855 oracle (824 + 6,031) + 34,783 relation checks (15,283 + 19,500) | 0 |
| Batch 19 (adversarial) | CI green (below); per-seat checked counts not yet in the batch README — pending coordinator/seat-192 reconciliation, not estimated here | 0 |
| Batch 20 (synthesis) | pending | — |

So: batches 11–18 alone account for roughly **96,474 gross
real/oracle checks** (15,943 + 20,429 + 53,247 + 6,855) plus tens of
thousands of control and relation checks, on top of Round 1's
275,629 — **all hits 0**, and no extraction has ever beaten its
M/G/N/shuffled controls. That last fact matters more than the
totals: a correct mechanism should separate from controls; none has.

## 4. Round 2 batch commits and CI verdicts (including reds)

| Batch | Commit | CI verdict |
|---|---|---|
| 11 Grey-map cross-product I | `a93aba9` | run 48828011337 **GREEN** |
| 12 Grey-map cross-product II | `bdc73f2` | run 48828320151 **GREEN** |
| 13 Scan/selection semantics | `68565b2` | run 48828781664 **GREEN** |
| 14 Mask-middle deep dive | `28db62f` | run 48829504424 **GREEN** |
| 15 Digit-generator fingerprint | `e42c65e` | run 48830548471 **GREEN** |
| 16 Mirror mechanisms | `eace367` | run 48831452877 **RED** (seat 156 reversed-token assertion); fix `e3a5db3`; run 48831647112 **GREEN** |
| 17 Rainbow reinterpretations | `2294459` | run 48832495488 **RED** (seat 166 system count 30 vs 31); fix pushed; run 48832907757 **GREEN** |
| 18 Shanks / BSGS interval | `eecf830` | run 48833726343 **GREEN** first try |
| 19 Adversarial fresh eyes | `312f29b` | run 48834655214 **RED**; fix pushed; run 48834764671 **GREEN** |
| 20 Synthesis v2 | — | **pending** at write time |

The three reds were all small assertion/count errors in seat
scripts, fixed and re-run green; none hid a hit. Batches 11–12
together cover the pre-registered 960-combination grey-map
cross-product exactly once (5 pools × base × granularity × order ×
transform × mirror × encoding), so that space is closed as
enumerated, not merely sampled.

## 5. What Round 2 demoted, and why

These are label demotions under pre-registered reading rules
(all-zero CI ⇒ demote), not proofs that the author meant nothing by
the hints. They mean: no further seats should be spent on these
themes without new evidence.

- **Mask-middle → weak** (seat 140, batch 14). The literal reading
  was already dead (a WIF is 51/52 chars and Base58 has no `0`, so
  `9vw04` cannot appear in WIF text as-is). The preimage form —
  36-char frame `[head6][9vw04][middle20][9vw04]` hashed to the
  key — survived Round 1 only because scan-semantics middles had
  never been framed. Batch 14 framed them (9,304 real checks,
  hits 0), on top of 12,672 gross Round-1 frame checks. The shape
  now survives only via a middle mechanism nobody has stated or a
  sourced rule for the 6-char head, which still does not exist.
  Widening the head/hash axes post hoc to rescue it would be the
  multiplicity trap, and seat 140 forbids it.
- **Digit generator → provenance only** (seat 150, batch 15). Every
  single-mechanism class (rejection sampler, Markov step-kernel,
  shuffle-bag, letter-conditioned, human typing, plain PRNG,
  low-discrepancy, encrypted payload) was rejected as the sole
  source of the 525-digit stream; the fingerprint is a conjunction
  no one class explains, and a composite that fits is
  underdetermined. Decisively: even identifying the generator would
  not help recover the key, because we already have the digits —
  unless a seed-equals-key link is independently evidenced, and
  none is.
- **Mirror → imagery only** (seat 160, batch 16). Two of 31 hint
  records, no operation or object ever named, and the 2026-12-11
  image depicts identity/duplication, not reflection. Batch 16's
  37,565 checks (including the match-count scan, Round 1's top
  untested cell) all missed. Caveat: the pixel-diff seat (159)
  could not run because the 2026-12-11 image was never archived in
  the repo (§8) — "identical blocks" is transcription-level only.
- **Rainbow → vocabulary only** (seat 170, batch 17). A literal
  rainbow table needs a target hash, a plaintext space, and an
  endpoint table; the puzzle supplies none of the three, and for a
  single target a table is strictly worse than enumerating the
  space directly. The `#` plate image contains no parameters.
  "Rainbow" reads as the author's word for "lookup in the coloured
  grid," not as a mechanism to build.
- **Shanks / BSGS → pointer only** (seat 180, batch 18). The author
  named baby-step giant-step "very important," but BSGS needs a
  bounded interval known to contain the key, and the best
  constraint anyone has derived falls ~117 bits short of a runnable
  search. Tonelli-Shanks and SQUFOF readings are dead on objects;
  the meme image carries no parameters. BSGS remains available as
  a *finisher* if a real fragment or interval ever appears — which
  is exactly what §6 partially changes.

## 6. The one wrong kill, corrected (seat 190) — and the reopened lane

Seat 190 red-teamed Round 1's conclusions and found **one material
error**, repeated since agent 050: the cost of completing a known
36-character WIF fragment was overstated because the old maths
never split the interval index. Corrected (meet-in-the-middle):

- A 36-char fragment at centred placement costs about **2^23.6**
  group operations, not 2^38.2 — cheap.
- There is **no attainability gate** at interior placements: a
  fragment only needs to be Base58-clean (≈2–6% of extracts pass),
  not pass the prefix gate seat 138 censused. The repeated claim
  "a 36-char fragment is feasible only as a prefix" is **false**,
  and the mask-frame fragment claim was therefore never actually
  decided.
- Unchanged: 20-char fragments and the token alone still cannot
  power a search; this correction manufactures no extraction. It
  removes a false wall in front of the one fragment length the
  author's mask actually supplies.

**Reopened lane (bounded, pre-registered by seat 190):** a CI
census (counts only, cap 20,000 objects) of all batch-13 36-char
extracts plus batch-14 repaired-token mask frames, counting how
many are Base58-clean, with M/G/N/shuffled controls reported
separately; then a union meet-in-the-middle search over the clean
real extracts at placements p = 2…9 on the owner's PC (never CI).
A hit would be decisive. A null would close every censused extract
as a WIF fragment at any placement — a strictly stronger closure
than anything Round 1 or 2 has produced — and close the mask-frame
fragment claim with it.

Note for the record: batch 18's README already flags that seat
180's fragment pricing is superseded — quote seats 173 + 190 on
fragments, not 180.

## 7. Ranked live hypotheses

1. **Grey-map extraction to a full secret, rule still unknown.**
   The author's one operational hint says the grey digits select
   characters and their order. Every fully specified version
   (960-combination cross-product, scan semantics, mirror/rainbow
   relabellings) has missed and none beat controls, so if this is
   the mechanism, the pool, per-digit rule, or output encoding is
   something nobody has guessed yet. Two sub-forms remain live and
   nothing in 190 seats separates them (seat 189): *key-first* — an
   ordinary full-entropy 2021 savings key, grid built around the
   known WIF in 2024 (best fit to the wallet's history); and
   *puzzle-first structured brainwallet* — the 36-char frame is a
   passphrase hashed to the key, the only reading making the token
   and mask literal, at the price of a four-year gestation.
2. **The reopened interior-36 fragment lane** (§6). Not evidence
   that any extract *is* a fragment — but now the cheapest decisive
   test available, and the only lane whose cost fell by orders of
   magnitude this round.
3. **Mask-middle preimage, weak form** (§5): survives only via an
   unstated middle mechanism or a sourced head-6 rule.
4. **The null family** (seat 186): the author has a fixed intended
   construction but hints engagement-first and never supplies a
   parameter (~50%); or there is no fixed solvable construction
   behind the hints (~30%); or an expert is metering a verified
   puzzle (~20%). These are judgement probabilities, not
   measurements — but two years of precise questions receiving
   locus-confirmation or deflection, never the parameter asked for,
   is the pattern any plan must price in.
5. **Conditional finishers only:** BSGS/kangaroo if a ≥176-bit
   fragment or a bounded interval is ever evidenced; rainbow as
   vocabulary for grid lookup; mirror as imagery; generator
   identification as provenance. None is a standalone programme.

Dead and not to be revived without new evidence: literal token in
WIF text, vanity generation, weak-RNG key, custodial/multisig
origins, patterned/small scalar, literal rainbow lookup,
Tonelli-Shanks/SQUFOF, and every enumerated extraction family in
the negative census.

## 8. The exact remaining gap

One step, named precisely (seats 099/187): **the extraction rule**.
The published material gives a shape — "which characters to take,
and in what order" — but not:

- the **pool** characters are taken from,
- the **per-digit selection semantics** (advance-by, index-into,
  skip-count, match-count, …),
- the **order rule**, or
- the **output**: how many characters, from what alphabet, and
  whether it is the WIF itself, a fragment of it (and at what
  placement), or a preimage to be hashed (and with what head rule,
  if the 36-char frame).

Everything before that step is hand-feasible; everything after it
is either trivial (import a WIF) or software by orders of magnitude
(hash search, BSGS with no interval, a rainbow table with no target
hash). That is why "just your Brian" and "baby-step giant-step is
very important" cannot both be literal, and why more enumeration
enlarges the negative census without touching the gap.

## 9. Open actions

1. **Archive the 2026-12-11 mirror image** (status
   2131392651085906022) as `sources/gemfinderofx-2026-12-11.png`,
   add Pillow to the workflow, and re-run seat 159's pixel diff.
   Until then, batch 16's green CI must not be read as "diffed,
   identical."
2. **Fix the harness parity hole** (seats 179/190, verified still
   open): an x-coordinate match with wrong y-parity — i.e. the
   negated key, which is a solve — is silently counted as
   checked/hits 0. Report x-match-without-parity explicitly before
   any further search lane runs, including §6's.
3. **Run the seat-190 census + owner-PC union MITM** (§6), exactly
   as pre-registered: counts only in CI, search on the owner's PC,
   solver self-tested on a synthetic fragment first. A 40-char
   follow-on is cheaper still if the 36-char null lands.
4. **Ask the author one question** (seat 186, superseding the
   agent-100 pack as the first ask): a worked grey-map mini-example
   on dummy material — fake grid, fake numbers, nothing from the
   real puzzle — or, failing that, what the map produces (roughly
   how many characters; WIF itself, part of it, or something to be
   hashed/searched). A dummy example tests whether a fixed
   mechanism exists and specifies it in one act, while asking for
   zero key material. A theme answer or silence reprices the null
   family upward and justifies parking.
5. **Coordinator fold-in:** batch-20 seats 191–199, batch-19
   per-seat checked counts, and the reconciled unique-candidate
   total (seat 192) into this report and the batch READMEs.

## 10. Recommendation

**Park the grind; spend the next effort only on the four bounded
actions above.** Concretely: archive the image and fix the harness
(bookkeeping, cheap), run the census + MITM (the one decisive test
Round 2 produced), and send the author the dummy-example question.
Do not launch a Round 3 variant sweep: batches 11–19 show that
unspecified-mechanism enumeration has hit diminishing returns, and
every theme that could be demoted has been. Reopen at scale only on
a trigger — an author answer with operational content, a public
close-call method (seat 185: none exists today), the prize moving
on-chain, or a hit/separation in the §6 lane.

## Candidates checked

0. No candidate was constructed, checked, or printed in this seat.

## Hits

0. Puzzle remains **NOT SOLVED** (190/200 seats confirmed through
batch 19; batch 20 pending fold-in).

## Next

Coordinator: fold in batch-20 results and batch-19 counts, then
issue this as the final owner report; owner decision on §9 actions
3–4 (MITM run, author ask) is the gate for any further programme.
