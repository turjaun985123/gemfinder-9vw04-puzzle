# Agent 355 — Self-change / trim-to-service evidence pricing (batch 27)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Counts and hand
arithmetic only; no local runs, no author contact, no shared edits.
Sources: batch-27 agent-268 (raw transactions), batch-26 agent-258
(wallet biography pricing this seat updates), batch-27 agent-267
(flawed-vs-metering), `HINTS.md` (26 posts + 2026-12-12 breakdown
promise), `agents/ROSTER4.md` batch 36.

## Verdict up front

The batch-27 on-chain facts — self-change on **both** spends, no
co-spend ever, the 420,000-sat trim sent to a high-volume external
address, and a 2021 deposit/withdrawal round trip through a second
high-volume address — are **mostly already priced**. Seat 258's
LR ≈ 10.5× for reuse-old over a fresh-2021 purpose wallet already
charged for inferred self-change (block B2, LR ≈ 2.0×) and for the
pre-post trim (block B4, LR ≈ 3.1×) before the raw transactions were
fetched. What seat 268 adds is confirmation of B2, a pre-registered
*weakening* of B4 (external destination, 258 §5.2), and a
savings-like characterisation of the 2021 activity. Net incremental
price, judgement-grade:

> **LR(reuse-old / fresh-purpose | 258 already booked) ≈ 1.15×**
> (range ≈ 0.9–1.5×). 258's 10.5× becomes ≈ 12×, same order, same
> conclusion. Translated to construction direction this is a
> K-over-P odds multiplier of ≈ 1.03–1.07× and **no material N
> movement**: K 6.4 / P 5.5 / N 88.1 → ≈ 6.7 / 5.5 / 87.8 if applied
> alone, and seat 359 should apply **LR = 1.0 from this seat** if
> seat 351's old-wallet re-price already folds in seat 268.

This evidence shows the author adjusting a *balance*, not adjusting
the puzzle or hints to solver progress. It does not show the artefact
being serviced/adapted for solvers; that axis is seat 354's
(cadence/metering) and 353's (flawed-vs-metering), and §4 fixes the
dependence rule so the two are not multiplied as if independent.

## 1. Hypotheses being priced

- **R (reuse / live wallet):** the prize address is a pre-existing
  ordinary wallet the author used as savings and adjusted down to
  prize size before posting. The puzzle was wrapped around a live
  balance, not around a segregated fixed artefact.
- **F (fixed purpose artefact):** seat 258's steelman — a wallet
  created by Jan 2021 for a future puzzle and held for it, in its
  disciplined and sloppy (savings-raiding) mixture forms. Fresh-2024
  is already deterministically dead (funded 2021-01-05, 1,446 days
  before the post) and earns no further LR here.

R-vs-F is **segregation intent, not secret origin** (258 §6). It
loads on K (key-first retrofit) over P (puzzle-first) only through
the assumed row–column correlation, and on N (flawed/metered/other)
hardly at all: a flawed-fixed author and a metering author can both
hold either kind of wallet. Anyone quoting this seat as direct
evidence against a fixed solvable extraction is over-claiming.

## 2. Observables (seat 268 counts, restated for pricing)

4 confirmed txs total, 0 mempool, balance 2,020,760 sats in 2 UTXOs,
unmoved since 2024-11-28 (two explorers, identical).

| # | Observable | Count / value |
|---|---|---|
| O1 | Self-change on both spends, single-input, payment-first/change-second, change back to the prize address itself; no co-spend with any other address in 4/4 txs | 2/2 spends |
| O2 | Trim destination external and high-volume (`bc1qzcj46…`: 6,482 funded outputs, 6,501 txs), not an author savings address; 420,000 sats round, 23 days pre-post, leaving 20,760 sats (1.038%) above the advertised 0.02 BTC | 1 trim |
| O3 | 2021 counterparty is one high-volume address (`1K43zifV…`: 23,760 funded outputs, 23,802 txs) on **both** legs: prize → service 2,032,356 sats (2021-10-20), service → prize 1,928,356 sats 14 days later | round trip, Δ = 104,000 sats |
| O4 | Funding tx is a 2-UTXO sweep with no change (migration shape); sequence fields differ between 2021 and 2024 spends (`0xfffffffe` vs `0xffffffff`) | weak, see §3 |
| — | No ECDSA nonce reuse (`r` differs); pubkey as recorded | excluded: discriminates nothing here |

Already charged by 258 and **not** re-charged: address age, early
spend + top-up as such (B1), receive-reuse + inferred self-change as
such (B2), non-round funding/top-up (B3), trim timing/roundness/
small excess/2-UTXO split as such (B4), >1,000-day dormancy (B5,
which favours F). The only new information is the *confirmation
structure* in O1, the *destination* in O2, and the *same-service
round-trip shape* in O3.

## 3. Incremental LR, observable by observable

Probabilities are judgement inputs conditional on B1–B5 already
observed — i.e. they price only what 268 revealed beyond what 258
assumed. They are not measured base rates; no reference class of
2021 puzzle wallets exists (258 §7).

| Obs. | p(·\|R) | p(·\|F mixture) | LR | Reasoning |
|---|---:|---:|---:|---|
| O1 confirmation | 0.90 | 0.65 | **1.38** | 258 already assumed self-change arithmetically; 268 removes the incomplete-record discount and kills `old_hd`/disciplined-HD jointly. But F's sloppy cell is also single-address, so confirmation cannot be worth B2's full 2.0× again. |
| O2 trim to service | 0.45 | 0.55 | **0.82** | Sign is negative, per 258 §5.2 pre-registration: a self-transfer to author savings would have read as deliberate prize-size adjustment; an external high-volume destination also reads as ordinary spending/selling that happened to precede the post. 268's own reading ("B4 weakens modestly, does not invert") is adopted. Timing + roundness keep it from weakening more. |
| O3 service round trip | 0.50 | 0.43 | **1.16** | Conditional on B1's spend-and-top-up occurring at all, routing both legs through one service is savings/trading behaviour; but a sloppy-F author who raids the wallet also most plausibly raids it *to* a service. Small LR only. |
| O4 sweep + sequence drift | — | — | **≈1.0** | Sweep funding fits R and a fresh author consolidating purchase UTXOs; sequence defaults drift across wallet versions. Excluded from the product. |

Naive product: 1.38 × 0.82 × 1.16 ≈ **1.31×**. O1 and O3 are not
independent — one latent trait ("single-address wallet, service as
counterparty") generates both — so apply a correlation discount to
the log, factor 0.6 (same convention family as 258's ≈3.4× naive-
product correction and 267's 0.6): LR ≈ 1.31^0.6 ≈ **1.18×**, quoted
as **≈1.15×** after rounding toward 1 for judgement error. Sensitivity:
if O2 is read as neutral (trim-to-service is exactly how a reusing
author sheds excess) the product rises to ≈1.6 naive, ≈1.3
discounted; if O1 confirmation is read as fully anticipated
(LR 1.1) and O2 at 0.7, the net falls to ≈0.9. Hence the stated
range **0.9–1.5×**, centred barely above 1. The honest summary is
that 268 *firms up* 258 without *moving* it — which is what 268
itself claimed.

For reference, the from-scratch price of the self-change + trim
evidence (B2 × B4-as-weakened, correlation-discounted) is roughly
LR ≈ 3× for R over F. That number must never be added on top of
258/351; it is the same evidence seen from zero.

### Translation to K / P / N

258 §6: biography moves key-first-vs-puzzle-first by a factor of
~2–4 when the full LR ≈ 10.5× is applied, i.e. roughly a third of
the log. Applying the same share to the incremental 1.15× gives a
K/P odds multiplier of 1.15^(1/3) ≈ **1.05×** (range 1.03–1.07).
Applied alone to the operative weights (multiply K by 1.05,
renormalise): **K 6.4 → ≈6.7, P 5.5 → ≈5.5, N 88.1 → ≈87.8**.
K/P order unchanged (K already nominally ahead; the 1.18 flip
threshold from 259 is not approached from the P side), N unmoved in
any material sense. This seat cannot flip N and must not be quoted
in a Δ table as more than a ≤0.3-point K nudge — and only if 351 has
not already booked it (see §4).

## 4. Dependence vs seat 354 (cadence) — no double-count rule

Seat 354 prices hint cadence/metering statistics: burst structure,
the ~13-month silence, theme repetition without parameters,
closeness claims, the breakdown promise (`HINTS.md`: 26 posts,
2024-12-21 → 2026-12-11, plus 2026-12-12 "fast breakdown" promise).
This seat prices wallet handling. The *data* are disjoint (chain vs
posts), but the *latent trait* is shared: "author treats the puzzle
as a live, ordinary, improvisable thing rather than a segregated
fixed artefact" predicts both non-segregated wallet use (here) and
unbounded, solver-responsive hinting (354, and 267's flawed-over-
metering LR ≈ 0.31). Multiplying the two LRs at face value would
charge that trait twice.

Rules for seat 359 synthesis:

1. **Book the shared trait once.** Either (a) take 354's cadence LR
   at face value and shrink this seat's log₁₀ LR by 30–50% when
   combining (1.15× → ≈1.07–1.10× conditional), or (b) cap the
   combined author-behaviour block (353 + 354 + 355 + 357) at the
   strongest single member's LR times at most ~1.5. Do not do both.
2. **Hint-adjustment statements belong to 354, not here.** If the
   breakdown says hints were improvised, added when solvers stalled,
   or that there is no fixed solution, that is cadence/flawed
   evidence: LR = 1.0 in this seat's ledger, scored once in
   353/354. Conversely, wallet statements in the breakdown (§5)
   are scored here and are LR = 1.0 for 354.
3. **Overlap with 351:** if seat 351's old-wallet re-price folds in
   268's raw transactions, this seat's incremental 1.15× is already
   inside it and 359 must use **1.0** from 355. If 351 re-prices
   258's timeline only, 359 may apply the 1.15× (shrunk per rule 1).
   Never apply both 351-with-268 and 355.
4. **Overlap with 267/256:** the flawed-vs-metering decomposition
   already consumed the hint profile; nothing in this seat
   re-partitions M vs F. Wallet non-segregation is at most a
   qualitative consistency note for the flawed/improvising branch,
   LR ≈ 1.0–1.1 for N-internal purposes, not a booked factor.

## 5. Falsifiers in the promised breakdown

Pre-registered readings for the "fast breakdown on the puzzle so
far" promised 2026-12-12 (`HINTS.md`). Author statements carry a
documented falsehood/hedging rate (258 §2, 267 feature 4), so every
LR below is capped well under face value; a statement matching
public amounts/dates (420,000 sats, 2024-11-28) verifies almost
nothing, since those are on-chain public.

| Breakdown content | Reading | LR booked here |
|---|---|---|
| "That was my savings wallet; I trimmed/sold the excess before posting" (service named or not) | Confirms R directly; the trim-to-service shape is exactly this story | LR(R/F) ≈ 2–3 additional; K/P odds ×≈1.3; N unmoved |
| "I made the wallet in 2021 for this puzzle and held the prize; the 420k went to my other wallet / my exchange account to set the prize" | Revives F despite the high-volume destination (own service account is compatible with O2); contradicts the savings reading of O3 only if the 2021 round trip is also explained as prize management | LR(R/F) ≈ 0.3–0.5; combined with 258, reuse-old falls to ≈3–5×; K/P order may flip to P |
| "I imported the WIF into [wallet] in 2024 / change-to-self is that wallet's default" | Dates key handling, supports retrofit construction; neutral R-vs-F | LR(R/F) ≈ 1.0; small K-over-P nudge via 351/352, not booked here |
| "I adjusted/made up hints as people got close", "there's no fixed solution", or equivalent adaptive-author admission | Adaptive vs fixed artefact — but this is 353/354's datum (§4 rule 2) | **LR = 1.0 here**, scored once there |
| Parameter-bearing fixed extraction disclosed (hash/charset, interval, worked grey-map example, grind bound) | Fixed artefact wins on mechanism regardless of wallet biography; this seat's evidence becomes irrelevant to solvability | LR = 1.0 here; K/P/N move per mechanism seats, not wallet |
| Breakdown contradicts the chain ("never spent from it", "funded it in 2024", "trim went to my cold wallet" with no service account) | Author-reliability hit; flawed/N branch gains via 353 | LR(R/F) ≈ 1.0 here (chain facts stand); reliability priced in 353, not double-booked |
| Silence, theme repetition, closeness claims, no wallet mention | Already priced (256/267); cadence owns it | LR = 1.0 here |

No breakdown content short of a mechanism disclosure flips N, and
no wallet statement flips K/P by more than the order-only amounts
above. A claimed solve or prize movement remains the only STOP-class
event; none has occurred (prize unmoved, seat 268).

## 6. Limits

Judgement probabilities throughout, anchored on 258's cells; a
reader who prices O2 as neutral-to-positive gets ≈1.3× instead of
1.15× and no conclusion changes. Counterparty characterisation is
volume-based only — no entity is identified, and "service" includes
the author's own exchange account, which is why O2's weakening is
modest rather than decisive. One hop only; deeper tracing was not
done and is not needed for this price. Selection effects (authors
post wallets whose balance is near a round prize) are inherited
from 258 and not re-modelled.

## Verdict

**NOT SOLVED; 0 candidates, 0 hits.** Self-change confirmed (2/2
spends, no co-spend) and trim-to-service (420,000 sats to a
high-volume external address, 23 days pre-post) price at
**incremental LR ≈ 1.15× (0.9–1.5) for reuse-old over
fresh-purpose**, on top of 258's ≈10.5× — confirmation and a
pre-registered B4 weakening nearly cancel. K/P/N effect ≤0.3 points
(K ≈6.7 / P ≈5.5 / N ≈87.8 if applied alone); seat 359 applies
LR = 1.0 from this seat if 351 already includes 268, and shrinks
the log by 30–50% when combining with 354's cadence LR so the
shared "live artefact, not segregated fixed artefact" trait is
charged once. Breakdown falsifiers pre-registered in §5; adaptive-
hint admissions score in 353/354 only.
