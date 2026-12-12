# Agent 269 — Public-surface evidence synthesis design (Batch 27)

Status: **NOT SOLVED. Candidates checked: 0. Hits: 0.**
Design only: `tools/ci/check_269_pub.py` (written, syntax-checked,
**not run locally**; CI only, counts/statistics only, 8,000 draws
≤ 20,000 cap). No search performed by this seat, **no author contact**
(public surface only, agent-260 §5 Batch-27 hard boundary), no
candidate constructed, checked, or printed. No commit from this seat.
Sources: batch-25 README, batch-26 README, agent-259, agent-260.
Seats 261–268/270 are parallel/unknown here; nothing below asserts
their findings — this file fixes how seat 270 must score whatever
they bring back, before any of it is read as evidence.

**Verdict up front: on the public surface, almost nothing that could
plausibly be found flips anything. Duplicates, theme hints, closeness
claims, solver theories, and silence are LR = 1 by pre-registration.
A flip needs an authenticated, parameter-bearing, direction-
discriminating item — a worked dummy example, exact extraction
semantics (pool/base/order/output), a sourced head-6 rule, or a
seed↔key link — scored LR ≥ 20 (K) / ≥ 30 (P) under the caps in §3.
Even then, from current bases a flip buys "top", not declaration
grade. The batch's main risk is not missing signal; it is
manufacturing it by counting one item ten times.**

## 1. Bases — one ambiguity the coordinator must reconcile first

Batch 25 closed K-STRAINED (CI 48929721987 GREEN); batch 26 closed
P-STRAINED, D-BOTH-STRAINED (CI 48930083342 GREEN, oracle 324,
hits 0). Agent-259's operative weights entering batch 26 were
**K 6.4 / P 5.5 / N 88.1**, and 259 §4 pre-registered that a
P-STRAINED landing folds mechanically to **K 5.6 / P 3.4 / N 91.0**.
The batch-26 README reports P-STRAINED yet quotes 6.4/5.5/88.1.
Either the fold was deliberately not applied (strain judged
non-symmetric — legitimate, but then say so) or it was missed.
Seat 270 must not quote operative weights until this is reconciled;
this seat carries both bases (A = README-quoted, B = 259-folded)
and every conclusion below holds on both. Flip thresholds are
249's, via 259 §5 / 260 §4, **unmoved**: LR ≥ 20 K-over-N,
LR ≥ 30 P-over-N; LR ≤ 2 is "interesting" and flips nothing.

## 2. What a flip would actually buy (script asserts these)

| Finding strength | Base A (6.4/5.5/88.1) | Base B (5.6/3.4/91.0) |
|---|---|---|
| LR 2 (vague operational, K) | 12.0 / 5.2 / 82.8 | 10.6 / 3.2 / 86.2 |
| LR 4 (token fork, P) | 5.5 / 18.9 / 75.6 | 5.1 / 12.3 / 82.6 |
| LR 10 (partial parameter, P) | 4.3 / 36.8 / 58.9 | 4.3 / 26.0 / 69.7 |
| **LR 20 K (flip)** | **57.8 / 2.5 / 39.8** | **54.3 / 1.7 / 44.1** |
| **LR 30 P (flip)** | **2.5 / 63.6 / 34.0** | **2.8 / 51.4 / 45.8** |
| Undirected fixed-mechanism L = 20 (K and P both ×20) | 39.3 / 33.7 / 27.0 | 41.3 / 25.1 / 33.6 |

Tie-with-N needs LR ≈ 13.8/16.0 (A) or 16.3/26.8 (B) for K/P;
declaration grade (≥ 2/3) needs LR ≈ 29/34 (A) or 34/57 (B).
Two consequences seat 270 must state verbatim if a flip is claimed:
(i) LR 20/30 is a *ranking* flip, not a solved-direction claim —
on base B, LR 30 for P is 51%, a coin-flip top; (ii) **undirected**
evidence for a fixed mechanism (e.g. a dummy example that does not
say which came first) must be booked to K and P jointly, never
converted into a directional LR 20/30 — at L = 20 neither family
reaches 50% on either base, and booking it to one side would be
the single easiest way to fake a flip in this batch.

## 3. Evidence classes and LR caps (pre-registered, binding on 270)

Score the *item*, then apply §4 dedupe, then §5 update. Caps are
ceilings, not defaults; an item scores at its cap only if every
gate in its row passes.

| Class | Public finding | LR cap | Gates |
|---|---|---:|---|
| 0 | Duplicate/repost/quote/screenshot of known material; theme hint; closeness claim; GIF; solver theory without reconstructible method; silence/absence | **1** | — (260 §5; 249 non-flips) |
| 1 | New operational-sounding item, unauthenticated or secondhand (solver relaying "the author said…", unattributed screenshot, impersonation-possible handle) | 2 | New vs ledger (§4); operational content named |
| 2 | Authenticated author item, operational but non-parameter-bearing (names a stage/endpoint, kills a rival class, token-fork answer alone) | 4 | Provenance tier T1 (§4); direction stated |
| 3 | Authenticated author item bearing **one** parameter (pool *or* base *or* order *or* output type/length/alphabet; head-6 rule stated) | 10 | T1; parameter is checkable against artefact; not already priced in 249 E1–E8 / 259 B1–B4 |
| 4 | Parameter-bearing worked dummy example, or exact extraction semantics (pool+base+order+output jointly), or seed↔key-material link, or timestamped pre-grid token/key provenance | **flip-eligible: ≥20 K / ≥30 P** | T1; direction-discriminating component named separately from fixed-mechanism component (§2ii); instantiation pre-registered before any enumeration (260 §6 reading rules) |
| — | Prize moved / on-chain change | programme stop-and-report | 260 §5; not an LR, not a footnote |

Explicit non-flips carried forward (249 §5, 259 §5, 260 §4):
generator reproduction without seed=key link; Base58-clean census
passers; hash-lane near-misses; another fingerprint vs iid;
fingerprint-only direction claims ignoring 244's identifiability
gate; a public close-call claim without reconstructible method
(267's gate). A class-4 item that is direction-neutral scores as
undirected L (§2), capped at 30 joint, and flips no direction.

## 4. Dedupe rules (the batch's real failure mode)

One provenance cluster = one evidence unit, however many surfaces
it appears on. Ten reposts of one LR-2 item naively multiply to
LR 1024 — a fake flip; deduped they are LR 2 (script asserts).

1. **Ledger first.** Every item gets a row before scoring: canonical
   URL, platform, handle, timestamp (with timezone), normalised
   quote text, quote-hash, first-seen date, source seat. Material
   already in the repo (hints ledger, prior surface seats) is
   matched by quote/URL/date and marked known — class 0, however
   newly re-discovered it feels (260 §5 entry gate).
2. **Cluster by provenance, not by wording.** Reposts, quote-posts,
   screenshots (incl. cropped/translated), Wayback captures of one
   page, thread replies restating the parent, solver posts citing
   the same author post, and cross-platform mirrors of one
   announcement are one cluster. An edit that adds a parameter is
   a new item *within* the cluster; an edit that doesn't, isn't.
3. **Independence must be earned.** Two items multiply only if
   neither derives from the other or from a common source, and
   they are not the same author repeating themselves. Same-cluster
   distinct items combine as: strongest in full + 0.25 × each
   further log₁₀ LR, then the class cap (script: LR 4/2/2 same-
   cluster → 5.7 effective, not 16). When in doubt, same cluster.
4. **Provenance tiers.** T1: author's established account/channel
   with continuity to pre-2026-12-11 posts, or a signed/timestamped
   artefact verifiable without trusting the poster. T2: plausible
   but unverifiable attribution. T3: anonymous/secondhand. Class
   ≥ 2 requires T1; T2 caps at class 1; T3 is class 0 unless the
   content is independently checkable against the artefact (then
   score the check, not the claim). Impersonation is the default
   hypothesis for a convenient new account.
5. **Timestamps are claims.** A "predates the grid" item (class 4)
   needs a timestamp the author could not backdate (platform-
   anchored, archived by a third party before the puzzle, or
   on-chain) — a self-hosted page date is T3.
6. **Search-effort honesty.** Each seat's source list and date
   window (new since 2026-12-11) is recorded; "not found" is
   reported per source actually searched. Absence across the whole
   batch is one capped null update (§5), never per-seat nulls
   summed, and never evidence about the author (silence is this
   author's default; 260 §6).

## 5. Update framework (mechanical for seat 270)

1. Start from the reconciled base (§1); show A and B if unreconciled.
2. Per cluster: assign class (§3) → LR at or below cap, with the
   direction split written as (LR_K, LR_P, LR_N) — undirected
   fixed-mechanism support enters as (L, L, 1), token-fork as
   (4, 1, 1) or (1, 4, 1), rival-killing as the stated ratio only.
3. Combine clusters multiplicatively in log₁₀; same-cluster items
   via §4.3. No item already priced in 249/259 is re-spent:
   wallet biography, grey nulls, digit fingerprint, colour/
   dimension post-hoc, and both families' strain are in the base.
4. Null batch (zero new-operational items, sources declared):
   Δlog₁₀ N ≤ +0.05 **once for the batch** (249 confirm-and-park
   cap via 259 §4 / 260 §4) → A: 5.5/4.7/89.8; B: 4.8/2.9/92.3.
   Zero is a clean result and the expected one; state it plainly.
5. Scorer disagreement: a second seat re-scores any class ≥ 2 item
   blind to the first score; if scores differ by > 0.3 log₁₀, the
   lower stands until the discrepancy is named. Script propagates
   sd 0.15 log₁₀ scorer error around nominal LR 20/30 (base A):
   a nominal flip remains top with P > 0.9 but declaration-grade
   is not implied — report median share and P(top), not just "flip".
6. Verdict vocabulary only: no trigger ⇒ grey (demoted), generator
   (CLOSED, provenance-only), and D-BOTH-STRAINED carry forward
   verbatim (260 §5 close gate). A class-4 trigger pre-empts the
   roster: one bounded, pre-registered batch sized to the
   mechanism, before batches 28–30 proceed as planned (260 §6).

## 6. What would change my mind

A T1 class-4 item with a named direction component — that, and
only that, on this surface. A class-3 parameter would move the
weights materially (LR 10: N still top on both bases) and would
justify re-pricing the author-ask/MITM decisions, not a direction
claim. Anything class ≤ 2 leaves the programme exactly where
batch 26 left it, and seat 270 should say so without decoration.

## Candidates / hits

- Candidates checked by this seat: **0**. Hits: **0**.
- Simulated draws in script: 8,000 ≤ 20,000 cap; counts/statistics
  only; no candidate constructed or printed; author not contacted.

## Verdict

Public-surface synthesis, designed honestly: **the flip bar is
LR 20 (K) / LR 30 (P), unmoved, and only an authenticated,
parameter-bearing, direction-discriminating item can clear it;
everything else the public surface plausibly holds is capped at
LR ≤ 10, and the modal finding — duplicates, theme, closeness,
silence — is LR 1.** Dedupe by provenance cluster (§4) is what
stands between this batch and a manufactured flip. Weights entering
the batch are N-dominant on either base (88–91%); a null batch
moves N by at most the pre-capped +0.05 log₁₀, once. NOT SOLVED.

## Next step

Coordinator: reconcile the §1 base ambiguity in the batch-27
README before quoting weights; run `tools/ci/check_269_pub.py` in
the batch-27 CI share (flip-table values must match §2 within
0.3pt). Seat 270: ledger every item (§4.1), cluster, class, cap,
then apply §5 mechanically; record new-operational count (possibly
zero), dedupe counts, and whether any §3 class-4 trigger fired.
No author contact; owner decisions (author ask, MITM Run A) remain
260 §6, untouched by this batch.
