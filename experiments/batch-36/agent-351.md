# Agent 351 — Old-wallet timeline LR re-price with sensitivity (Batch 36)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** No script, no local
run, no candidate constructed or printed, no author contact.
Hand arithmetic on recorded facts only; every LR below is a
**judgement LR**, labelled as such, not a measured base rate.
Sources: `PUZZLE.md` (on-chain), batch-25 README + agent-249/250,
batch-26 README + agent-258/259/260, agent-268 (raw-tx follow-up to
258 §5), `agents/ROSTER4.md` batch 36. Operative base, per roster:
**K 6.4 / P 5.5 / N 88.1** (judgement weights; K = key-first retrofit
with recoverable fixed extraction, P = puzzle-first ditto, N =
operational null, agent-249 §1 definitions).

## Verdict up front

**The timeline, re-priced standalone, favours K over P by judgement
LR ≈ 2.5× (sensitivity 1.5×–5.1×) and K over N by only ≈ 1.1×
(1.0×–1.4×) — and almost all of it is already inside the 6.4/5.5/88.1
base.** Agent-249's E1 block priced this biography (implied K:P ≈ 4×,
K:N ≈ 1.6×, wider than timeline-only because E1 also carried amounts,
handling and trim), agent-258 priced reuse-old vs fresh-2021 at
LR ≈ 10.5×, and agent-259 explicitly did not re-charge E1. Applying
the standalone timeline LR to the base again would be double-counting.
The genuinely *unused* residue is small: agent-268's post-258
confirmations that fall outside seat 355's self-change/trim scope
(service round-trip character of the 2021 activity, record
completeness, tx1 sweep shape, 2021-vs-2024 sequence difference).
Priced together, with their shared latent trait capped, that residue
is judgement Δ factors **(K 1.04, P 0.99, N 1.00)** — ΔLR K:P ≈ 1.05,
range 1.00–1.10 — moving the base to ≈ **6.6 / 5.4 / 87.9** if seat
360 chooses to apply it. K/P order unchanged, N untouched in any
material sense: no plausible timeline parameter lifts K over N,
because N also repurposes an old wallet.

## 1. The observable (timeline only, deliberately narrowed)

From `PUZZLE.md` + agent-258 §1 + agent-268 §2 (4-tx record complete):

| Date | Event | Gap |
|---|---|---|
| 2021-01-05 | funded (wallet pre-dates puzzle by 1,446 d) | — |
| 2021-10-20 | spend 1; public key exposed by the spend | +288 d |
| 2021-11-03 | top-up receive to same address | +14 d |
| 2024-11-28 | spend 2 after 1,135 d dormancy; pubkey exposed again | 23 d before post |
| 2024-12-21 | puzzle post; balance unmoved since spend 2 | — |

Scope discipline for batch 36: amounts/non-roundness (258 B3),
receive-reuse + self-change handling (B2) and trim size/destination
(B4) are **not** re-priced here — B2/B4's post-268 update belongs to
seat 355, and charging it in both seats is exactly the intra-batch
double-count seat 359 must not inherit. This seat prices *when*
things happened, plus the two 268 timeline-adjacent residuals in §4.

## 2. Dependence on already-priced evidence (no double-count ledger)

| Sub-observable | Already priced where | Residual for 351 |
|---|---|---|
| Funded 2021, ~4 y pre-post | 249 E1; 258 deterministic kill of fresh-2024, conditioned out vs fresh-2021 steelman | none |
| Early spend + top-up within funding year (B1 timing) | 249 E1; 258 B1 (block LR 4.7× old:fresh at w=0.3) | 268 characterisation only (§4) |
| 1,135 d dormancy (B5) | 258 B5, LR 0.51× old:fresh — favours the fresh/P side; included in 258's joint | none; exact day count adds nothing beyond the >1,000 d bin |
| Spend 2 timing, 23 d pre-post | 249 E1; 258 B4 (≤60 d bin) | none here; destination update → seat 355 |
| Pubkey exposed by both spends | implicit in B1/B4 spend choices | **LR = 1** standalone: conditional on spending from a P2WPKH address, exposure is mechanical under K, P and N alike. The oracle/BSGS utility of an exposed pubkey is solver-side; crediting it to P-design would need the 2021 spend to be puzzle-motivated, which is the fresh-2021 steelman already priced. Sign-ambiguous, priced 1 |
| Unmoved since 2024-11-28 | prize-integrity checks (268, 329) | LR = 1: K, P and flawed-N authors all leave the prize in place |
| "Been in Bitcoin for many years" | excluded by 258 §2 | LR = 1 here (author statement; seat 352/357 territory if anywhere) |

Correlation warning inherited from 258 §4: B1–B4 share one latent
trait ("uses the prize address as ordinary savings"); their naive
LR product (≈36×) overstates the joint mixture LR (≈10.5×) by
≈3.4×. Every number below uses the joint, never the product.

## 3. Standalone re-price: from reuse-old LR to K/P/N

258's LR ≈ 10.5× is **reuse-old : fresh-2021**, not K:P. Translating
needs each hypothesis's old-wallet share `a_H` (judgement): with
fresh likelihood normalised to 1 and reuse likelihood `L`,
P(timeline | H) ∝ a_H·L + (1 − a_H). Central judgement inputs:
`a_K = 0.90` (K is near-defined by a pre-existing key/wallet),
`a_P = 0.30` (P's brainwallet-as-savings cell, 258 §6, survives;
segregated-designed cell does not), `a_N = 0.80` (249 E1: N also
repurposes, only mildly less K-specific), `L = 10.5` (258, w_sloppy
= 0.3). Factors: K 9.55, P 3.85, N 8.60, i.e. judgement LRs
**K:P ≈ 2.5×, K:N ≈ 1.1×, P:N ≈ 0.45×**.

Consistency check: 249's E1 scores (+0.30/−0.30/+0.10 log₁₀) imply
K:P = 4.0×, K:N = 1.6×, P:N = 0.40×. E1 is *stronger* than
timeline-only because it also carried B2–B4 content. Timeline-only
re-pricing therefore warrants **no upward revision** of E1; if
anything E1 sits at the strong end (it corresponds to `a_P ≈ 0.15`
in the table below). 258 §6's "factor ~2–4" for direction is
confirmed and narrowed to ≈2.5 central.

### Sensitivity: K:P judgement LR over L (258's w_sloppy) × a_P

`a_K = 0.90` fixed. L rows are 258's own sweep (w_sloppy 0.7/0.5/
0.3/0.1); note L = 6.4 at w = 0.5 is a coincidence with K's 6.4%
weight — different quantities, do not conflate.

| L (reuse:fresh) | a_P = 0.15 | a_P = 0.30 | a_P = 0.50 |
|---:|---:|---:|---:|
| 4.5 | 2.7 | 2.0 | 1.5 |
| 6.4 | 3.2 | 2.2 | 1.6 |
| 10.5 | 3.9 | 2.5 | 1.7 |
| 30.8 | 5.1 | 2.8 | 1.8 |

Saturation is the structural point: as L → ∞, K:P → a_K/a_P
(6.0 / 3.0 / 1.8 in the three columns). **No strength of wallet-age
evidence can push the timeline's K:P LR past the ratio of old-wallet
shares** — the brainwallet-as-savings cell caps it. The load-bearing
unknown is `a_P`, not L; and `a_P` is where seat 352's token-predates
audit enters. If 352 raises the designed-in-2021 share, this seat's
K:P falls toward 1.5–1.7 without any new timeline fact. Seats 351
and 352 must not both price an `a_P` shift; 359 owns the joint.

Other sensitivities at L = 10.5, a_P = 0.30 (judgement):
`a_K` 0.75 → K:P 2.1; `a_K` 0.95 → 2.6. K:N over `a_N`:
0.60 → 1.4; 0.80 → 1.1; 0.90 → 1.0 (P:N 0.57 / 0.45 / 0.40).
K-over-N via timeline alone would need `a_N < 0.07` at saturation —
i.e. N almost never repurposing an old wallet — contradicting 249's
N construction. Timeline evidence cannot flip N off the top
(needs LR ≈ 13.7 for K, agent-259 §5) under any defensible cell.

**Forbidden move, quantified:** multiplying the operative base by
the standalone K:P ≈ 2.5 again gives ≈ 14.5 / 5.0 / 80.5. That
number is double-counted E1 and must not appear in seat 360's Δ
table as a timeline contribution.

## 4. The unused residue: post-258 confirmations (268), B2/B4 excluded

Agent-268 landed after both 249 and 258, so its confirmations are
the only timeline-adjacent evidence not inside the base. Excluding
self-change confirmation and trim destination (seat 355), what
remains:

1. **B1 characterised**: 2021 activity is a service deposit-and-
   withdrawal round trip 14 d apart, not an ambiguous spend/receive
   pair. Firmer savings-use reading of timing already priced in B1;
   removes a downside branch of 258's B1 cell rather than adding a
   new observable.
2. **Record completeness**: tx_count = 4 retires 258's caveat that
   an incomplete record would weaken B2/B4 toward the low-LR end.
   Raises the *expected* L modestly (258's range truncates upward),
   it does not create a new block.
3. **tx1 funding shape**: a two-UTXO sweep from a small
   single-address wallet (wallet-migration shape), not an exchange
   batch payout. Weakly reuse-old; unpriced by 258's B1–B5.
4. **Sequence difference** tx2 vs tx4 (268 §5.4): weak nudge toward
   different software/settings or re-import of a kept WIF in 2024 —
   the branch 258 §5.4 pre-registered as slightly retrofit-shaped.
   Equally compatible with N-repurposing; near-neutral K vs N,
   weakly against a continuously-held designed P wallet.

All four load on the same single-address/savings trait as B1–B4, so
they are capped jointly, not multiplied: combined judgement
ΔLR K:P ≈ **1.05** (range 1.00 if 268 is read as pure confirmation
of what 258 assumed, to 1.10 at the generous end), ΔLR K:N ≈ 1.04,
ΔLR P:N ≈ 0.99. As Δ factors for seat 360: **(K 1.04, P 0.99,
N 1.00)**, judgement-labelled. Applied to 6.4/5.5/88.1:
≈ **6.6 / 5.4 / 87.9**. Applied instead to agent-259's conditional
P-STRAINED row (5.6/3.4/91.0 — the unresolved base discrepancy
flagged in batch-34's README, not this seat's to settle):
≈ 5.8 / 3.4 / 90.8. Either way: K/P order unchanged, N dominant,
movement inside judgement noise. This Δ is offered to 359/360, not
asserted as new operative weights.

## 5. What would actually move this observable

- Raw-tx discriminators are now exhausted (268 settled 258 §5.1–5.4;
  no co-spend, no nonce reuse). Further timeline LR needs a new
  *kind* of fact: e.g. pre-2021 linkage of the funding wallet to a
  designed artefact (would raise `a_P`, cutting K:P), or author
  statement on wallet origin (owner-gated; no contact from this
  seat, and 249 prices token-predates alone at LR 3–5 on K/P order
  only — that is seat 352's fork, not re-priced here).
- A prize move would be a stop-and-report event, not an LR update.

## Verdict

**NOT SOLVED; timeline re-priced, mostly already spent.**
Standalone judgement LRs: K:P ≈ 2.5× (1.5–5.1 sensitivity, capped
by a_K/a_P), K:N ≈ 1.1× (≤1.4), P:N ≈ 0.45× — consistent with, and
narrower than, 249's E1, so no revision of E1 is warranted.
Incremental Δ vs the 6.4/5.5/88.1 base is only the 268 residue
outside seat 355's scope: factors (1.04, 0.99, 1.00) judgement,
≈ 6.6/5.4/87.9 if applied. Pubkey exposure and prize stillness are
LR = 1. The timeline remains K's best single asset and is
structurally incapable of lifting K over N or, on its unused
residue alone, of changing any ranking.

## Next step

Seat 359: take Δ (1.04, 0.99, 1.00) as this seat's sole contribution,
jointly cap it with seat 355's B2/B4 update (shared latent trait —
do not multiply uncapped), and reconcile `a_P` with seat 352 before
quoting any combined K:P. Seat 360: Δ table entry is the residue
only; the standalone 2.5× belongs in a footnote as already-priced
E1 content, never as a Δ. No commit from this seat.
