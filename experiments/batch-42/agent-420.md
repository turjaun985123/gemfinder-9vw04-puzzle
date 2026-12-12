# Seat 420 — Batch 42 synthesis template (S1 fixtures + nonce closure)

**Pre-registered synthesis. Written without reading sibling batch-42 files
(seats 411–419). This seat checks 0 candidates, 0 hits. Counts only: no
key material, fragments, scalars, or fixture values in this file.
Integrator fills every `<…>` from seats 411–419 + CI, then deletes the
unused verdict branch. Unfilled = verdict not yet issuable.**

Inputs read: `experiments/batch-41/README.md`, `agents/ROSTER5.md`
(batches 42–43). Batch 41 close carried in: 410 cumulative agents,
candidates 0, hits 0, NOT SOLVED, INTAKE-NOT-LANDED, weights
K 6.4 / P 5.5 / N 88.1 verbatim, HINTS 29 rows unchanged, prize
UNMOVED at last verify (2,020,760 sats, 2 UTXOs, 4 txs, mempool 0,
2026-12-12 05:10 UTC). Batch 42 is LEDGER per ROSTER5: narrow flip
only via a relation hit, none expected; no weight movement without a
named trigger.

## 1. Verdict template — exactly one state, fail-closed precedence

Precedence (highest first; first matching row is the verdict, lower
rows are not also claimed):

| # | State | Fires iff |
|---|---|---|
| 1 | **HIT / PRE-EMPT** | Any seat 414–416 reports a relation hit. Stop-and-report per sealed-hit discipline; never commit key material. Roster pre-empted: one bounded pre-registered batch sized to the mechanism, then resume. S1 verdict below is not issued. |
| 2 | **S1-STILL-OPEN** | Any closure criterion in §2 is failed, missing, unverified, waived without stated reason, or contradicted between seats. Default state: silence or an absent seat report lands here, never in CLOSED. |
| 3 | **S1-CLOSED** | Every criterion in §2 passes on cited seat evidence + green CI on the exact commit. Means only: the pre-registered S1 relation list was exhausted null on verified real fixtures with controls null. It does not mean the puzzle is closer, and moves no weight. |

Verdict line (integrator completes one):

> **Batch 42 verdict: S1-CLOSED / S1-STILL-OPEN** — seats ran `<n>/10`,
> cumulative `<410+n>` agents, candidates checked `<n>`, hits `<n>`,
> NOT SOLVED (unless row 1 fired). CI `<run id>` `<GREEN/RED>`.
> Weights K 6.4 / P 5.5 / N 88.1 verbatim (Δ=0; no named trigger).
> Open items carried: `<list, or "none">`.

Rules: candidates/hits are the summed seat counts as reported, never
estimated; a relation check counts as checked only where the seat
states its denominator. If CI is red or unrun, verdict is at most
S1-STILL-OPEN with reason "unverified", regardless of seat claims.

## 2. Closure criteria (all required for S1-CLOSED)

| Seat | Criterion | Pass evidence required | Result |
|---|---|---|---|
| 411 | Fixture spec frozen | `data/tx_spend_fixtures.json` schema + fields + provenance requirements stated; fetch outside CI | `<PASS/FAIL — counts>` |
| 412 | Fixture acquisition | Public chain data only; source + retrieval date recorded; 0 key material | `<PASS/FAIL — counts>` |
| 413 | Fixture integrity | Txids/amounts/scripts cross-checked; mismatches = 0 or each named | `<checked n, mismatches n>` |
| 414 | Core S1 relations on full (r,s,z) | Same-k and k2=-k1 re-asserted on real fixtures (seat-371 follow-up); null result with denominator | `<pairs n, hits n>` |
| 415 | Residual nonce relations | Pre-registered list only, exhausted as listed; no post-hoc additions silently included | `<relations n, pairs n, hits n>` |
| 416 | Negative controls | Shuffled/unrelated spends return null for every 414–415 checker; a control hit invalidates the corresponding null | `<controls n, control hits n>` |
| 417 | Fixture CI wiring | FIXTURES_MISSING path retired, or still-open named explicitly (named still-open ⇒ S1-STILL-OPEN) | `<RETIRED/STILL-OPEN>` |
| 418 | Oracle relation-blindness (seat-376) | S1 checkers in permanent gate, or waived with stated reason (reasonless waiver ⇒ S1-STILL-OPEN) | `<GATED/WAIVED+reason>` |
| 419 | S1 ledger entry | Closed relations vs still-open listed; no weight movement claimed | `<closed n, still-open n>` |

Any `<…>` left unfilled, any FAIL, any control hit, or any seat
absent ⇒ **S1-STILL-OPEN**, with the failing rows named as the
carried open items. A still-open item is carried, not re-spent,
until its named trigger or a later roster seat addresses it.

## 3. Fixture provenance line (one line, integrator completes)

> Fixtures: `<n>` spends in `data/tx_spend_fixtures.json`, public chain
> data from `<source>`, retrieved `<YYYY-MM-DD>`, cross-checked
> `<n>/<n>` (txids/amounts/scripts, mismatches `<n>`), fetch outside
> CI, CI path `<FIXTURES_MISSING retired / still-open>`, key material
> 0.

If fixtures were not acquired or not verified, the line instead reads:

> Fixtures: NOT LANDED — `<reason from 412/413>`; S1 checks ran on
> `<0 / synthetic-only n>` fixtures; verdict S1-STILL-OPEN.

No fixture values, txid lists, or scalars are copied into the batch
README; the fixture file + seat reports are the record.

## 4. Batch 43 readiness

Batch 43 (seats 421–430, public-surface + prize watch repeat,
TRIGGER-WATCH, no flip path without new material) is **READY** iff
all of the following hold at batch-42 close; integrator ticks each:

- [ ] No row-1 pre-emption: hits 0 in batch 42, no parameter-bearing
      author/breakdown statement landed during the batch. If either
      fired, batch 43 does not launch as rostered; the bounded
      mechanism batch goes first, then resume at 421.
- [ ] Prize state known: last verify UNMOVED (batch 41 figures above);
      seat 421 re-verifies first, moved = stop-and-report before any
      other batch-43 seat claims a surface verdict.
- [ ] Dedupe baseline frozen: HINTS at `<29 / updated n>` rows;
      seats 422/425–427 dedupe against that exact count.
- [ ] Live-browser leg assigned: seat 423 (X replies surface) and the
      batch-41 parent leg (X top-level+replies since status
      2131453014422716899, unindexed) are parent-agent work; generic
      seats record them as flagged, never as covered.
- [ ] No dependency on S1 outcome: S1-CLOSED and S1-STILL-OPEN both
      leave batch 43 launchable as rostered; still-open S1 items are
      carried in the ledger (seat 429 surface-gap style), not folded
      into batch-43 seats.
- [ ] Weights and dead lanes unchanged: K 6.4 / P 5.5 / N 88.1;
      grey residual, generator families, zoo/algebra as enumerated,
      and simulations as simulated are not re-spent in batch 43
      without their named triggers (batch-41 triggers stand: grey =
      sourced parameter + control-beating corroboration; skip-N gate
      CLOSED; mirror parameter NOT-FIRED; tool/generator T1 CLOSED).

Readiness line (integrator completes one):

> **Batch 43: READY** (no dependency except pre-emption) /
> **Batch 43: HELD** — `<pre-emption or missing tick named>`.

## 5. This seat

Candidates checked 0, hits 0. No sibling batch-42 file read; no
fixture fetched; no author contact; no run authorised by this file.
