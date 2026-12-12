# Seat 382 — Pool-identity fallback parameter question (draft only)

**Status: prepare only. NO contact made or authorised by this seat.
Candidates checked 0, hits 0. Counts only. NOT SOLVED.**

Sources: batch-37 README (tier table finalised, CI 48933814407 GREEN),
batch-32 README (Run A/B readiness), seat 195 §1/§4 and seat 197
(U3/U4, minimal-sufficient set), seat 300 gap 3 (pool identity is the
fallback parameter question, sequenced after breakdown intake).

## 0. What this question is, and is not

The primary author ask remains the worked mini-example on dummy
material (seat 195 §4): one example pins pool + per-digit semantics +
order in a single act. This seat drafts the **fallback**: if the
example is declined, too much work, or unanswered, ask for the single
parameter with the highest residual value — **which character pool the
grey numbers index into** (seat 195 §4: of the single-parameter asks,
the pool is the best, because several residual cells are pool
questions and semantics are already heavily exhausted inside the
all-pairs pool).

Honesty constraint, pre-registered: **a pool name alone is not
sufficient to solve or to search** (seat 197 §4 lists "a pool name
without semantics" as explicitly not sufficient). Pool and semantics
are jointly, not separately, testable (seat 197 U3/U4). So an answer
to this question does exactly three things and no more:

1. It **promotes/reorders** the matching already-censused family
   inside the measured fragment tiers (§3), or names the one new
   census worth pre-registering if the pool is novel.
2. It **retires** the other pool families from promotion (they stay
   in their tiers at their measured counts — deferred ≠ deleted,
   batch-37 seat 369 ledger rule).
3. It is a **parameter-bearing trigger** for one bounded follow-up
   batch sized to the named pool. It authorises no MITM run, no
   solver session, and no weight movement beyond that routing;
   Runs A/B/C keep their separate owner approvals (batch-32).

## 1. Exact wording (send verbatim, only on owner approval)

Primary form:

> One parameter question, if you're willing — I'm not asking for any
> part of the key. You said the grey numbers are a map: they tell you
> which characters to take, and in what order. Which set of
> characters do they pick from? For example: (a) the letter/digit
> pairs in the grid itself, (b) only the coloured pairs, or only the
> non-coloured ones, (c) the text of the original post, (d) a fixed
> alphabet or character set, (e) the digits of the grid, or (f)
> something else entirely — and if so, what? Even just the letter of
> the closest option would help.

Design notes (not sent):

- One parameter only. It does not smuggle in semantics, base,
  digit-vs-pair, output length, or encoding; stacking parameters
  converts a cheap fallback into the full ask that was already
  declined/unanswered, and a compound non-answer then classifies
  nothing.
- Options are the enumerated/residual pools from seat 195 §1, in
  plain language, with an explicit "something else" exit so a novel
  pool is not forced into a wrong bucket. Option (b) is split out
  because pool-restricted scans were seat 195's top residual cell
  and were only run in batch 23 (grey23 family).
- "Not asking for any part of the key" is load-bearing: it separates
  this from a fragment request, which is a different decision.
- No mention of tiers, counts, MITM, controls, or this programme's
  internal state. The routing in §3 is ours, not his burden.
- If a reply names a pool **and** volunteers semantics/order/output
  shape, record verbatim and route as the fuller answer it is
  (worked-example class if it demonstrates the rule on material);
  do not downgrade it to pool-only, and do not follow up with a
  second question in the same exchange without fresh owner approval.

One-line variant (only if the channel forces brevity):

> Not asking for any part of the key — just: the grey numbers pick
> characters from which set? The grid pairs, only the coloured (or
> non-coloured) pairs, the post text, a fixed alphabet/charset, the
> grid digits, or something else?

## 2. Measured tier counts the routing uses (batch-37 README)

All counts measured, truncated=0, CI 48933814407 GREEN. No run
authorised by these numbers; they price, they do not launch.

| Tier | L | F_unique (real) | Price / admission |
|---|---:|---:|---|
| R0 (frozen Run A) | 36 | **169** (tier-1+2 = 66, distinct 1586; controls 202/254/267/228, never searched) | p=2..9 ungated; Run A NOT STARTED, solver UNBUILT, NO-GO (batch-32) |
| R1 | 40 | **336** | total 2^18.0 |
| R1 | 39 | **338** | 2^21.3 |
| R1 | 38 | **346** | 2^24.5 |
| R1 | 37 | **348** | 2^27.7 — whole R1 tier cheaper than Run A |
| R1b (new L36 families − R0) | 36 | **311 novel** (union 471 − R0 overlap 160) | 2^30.9; own expect-values, never joins R0 |
| R2 | 41–44 | **0** | empty-by-supply confirmed; a pool answer naming longer extracts is the only thing that could populate it, via new census + gates |
| R3 | 35 | **479** (controls 388/393/477/476 — real not control-beating) | admission: frozen ≤32 → 14 admitted / 465 deferred; tiled ≤35 → 218 / 261 |
| R4 | 34 | **490**, qualifiers **143** | qualifiers via D4-flagged post_text_token family; multiplicity≥2 route = 0; R4_VERDICT=QUALIFIERS_LOWER_BOUND |
| R5 | 33–29 | 499..558 | deferred; no union/subset search |

Per-family F_unique inside each tier is **not** in the batch-37
README, so this seat does not quote family counts. Routing below
therefore promotes a family *within* a tier whose total is the
measured ceiling; before any promoted sub-search is priced as its
own session, the coordinator must transcribe the per-family rows
from the batch-37 CI census (counts only) — never estimate them.

## 3. Answer → fragment-tier routing

General rule for every row: the answer changes **order and census
target only**. Tier totals above stand until a new census supersedes
them; a completed null still closes exactly the fragments ×
placements searched, quoted no wider (batch-32 seat 320 rule).

| Answer | Already censused? | Routing |
|---|---|---|
| (a) Grid pairs/letters, all 525 | Yes — grey/scan families are inside R0/R1/R1b/R3/R4 partitions; semantics enumerated there are dead/null as specified (960-combo cross-product + scan families, hits 0) | Promote grey-family fragments first within each tier, in tier rank order R1 (336/338/346/348) → R0 is frozen and does not reorder internally → R1b novel 311 → R3 admitted subset (14 frozen / 218 tiled of 479) → R4 qualifiers 143 of 490. No new census. The open residue is semantics, not pool: next ask, if any, is semantics/example, not another pool sweep. |
| (b) Coloured-only / non-coloured-only / same-colour-class | Yes, batch 23 (grey23 family; seat 363: genuinely new generation path vs R0, inside R1b) | Promote grey23-derived fragments to the head of R1b (novel 311 ceiling) and their L37–40 counterparts inside R1. Colour-restricted semantics beyond batch 23's declared set still need pre-registration + matched controls before any new instantiation; the answer alone does not license a variant sweep. |
| (c) Original post text (characters) | Yes — post_text families; R4's 143 qualifiers are exactly the D4-flagged post_text_token family | Promote post-text fragments within R1/R1b/R3, and treat R4 qualifiers=143 as corroborated admission (still QUALIFIERS_LOWER_BOUND, still Run C, still separate approval). Note the D4 excess was order-vs-charset against shuffled controls; a post-pool answer makes that the live signal to re-examine first, before any R3 deferred remainder (465 frozen / 261 tiled). |
| (c′) Post text at word/line level | No — seat 195 §1A item 6, never run (post pool was only alnum-character granularity) | Novel-pool route (§4): one bounded pre-registered census, controls, dedupe vs R0, then length routing. |
| (d) Fixed alphabet/charset — the enumerated alphabet cycle | Yes — cursor-cube pool, dead as enumerated | As (a): promotion within tiers only, no new census; residue is semantics. |
| (d′) Standard A–Z, Base58/WIF charset, keyboard order | No — seat 195 §1B residue, unrun | Novel-pool route (§4). Base58-charset answer additionally implies output alphabet; record that as a second volunteered parameter, do not assume it from (d) alone. |
| (e) Grid digits / digit stream | Yes — cursor-cube pool | As (a). |
| (f) Something else (mask/address/token material, hints text, colour names, named external text, …) | No (post/address/token character pools were enumerated dead per seat 197 U3; a *named* new source is still novel as specified) | Novel-pool route (§4), sized to the named source only. If the named source cannot be obtained exactly (e.g. a text we do not have byte-for-byte), record pool-named-but-unobtainable; no substitute text may be swept in its place. |
| "The numbers aren't picks from a pool" / order-key-only / theme restatement | — | Classify by content: if it names the set being ordered, route as that pool row above with semantics=reclassified; if it only restates "they're a map", it is a duplicate theme, LR=1, no routing change, weights carry verbatim. |
| Refusal / deflection / silence | — | §5 fallback. No inference about the pool from non-answer. |

## 4. Novel-pool route (the only new-census path an answer can open)

Pre-registered shape, one bounded batch, counts only until priced:

1. State the exact pool bytes/order and the exact semantics set
   **before** generating anything; matched controls (M/G/N/shuffled
   or pool-appropriate equivalents) declared alongside. A pool
   answer does not waive controls — grey has never beaten controls,
   and a novel pool is where multiplicity bites hardest.
2. Census Base58-clean fragments by length; dedupe across families
   and **subtract R0 overlap** (the R1b discipline: union 471 −
   overlap 160 = novel 311 is the template). Gross counts price
   nothing.
3. Length routing into the measured tiers, as *additions* requiring
   re-census of the affected tier total before pricing:
   L37–40 → R1 (current 348/346/338/336); L36 novel → R1b (311);
   L35 → R3 admission rules (479; 14/218 admitted, rest deferred
   with count); L34 → R4 qualifier rules (490; 143 qualifiers,
   multiplicity≥2 or D4 route only); L41–44 → R2, currently 0
   empty-by-supply, gate-passers only; L≤33 → R5 deferred
   (499..558), no search on a pool answer alone.
4. Any resulting session still needs its own owner approval and
   expect-values; Run A (R0, F=169) is neither joined nor re-frozen
   by anything in this route, and a Run A hit cancels the expansion
   question entirely (batch-32 seat 318 rule).

## 5. Fallback if unanswered

- **Classification:** silence, refusal, or theme-only reply =
  NO-ANSWER, LR=1. Weights unchanged, tier order unchanged, pool
  remains an open axis. Non-answer is not evidence for or against
  any pool, and must not be recorded as a null result for the
  grey-map claim.
- **No re-ask loop.** The question is asked at most once in this
  form. It may be re-raised only bundled with a genuinely new
  trigger (e.g. a breakdown post that leaves pool identity as the
  named ambiguity, per seat 300 Batch 39 entry gate) and fresh
  owner approval — never as a reminder/nudge sequence.
- **Unilateral programme continues on measured tiers**, in rank
  order, each step under its existing gate: close Run A readiness
  (solver build, benchmark, checkpoint — batch-32: design READY,
  solver UNBUILT, run NO-GO, owner approval ungranted) for R0
  F=169; R1 whole tier (336/338/346/348, cheaper than Run A) and
  R1b novel 311 are priced and ready for a Run B decision; R3/R4
  remain Run C material at their admission counts (14/218 of 479;
  143 qualifiers of 490), deferred remainders carried in the
  ledger with counts, never silently dropped.
- **Doing neither is a decision.** If the owner declines both the
  ask (Decision A) and the MITM session (Decision B), record that
  explicitly with the tier table as the standing priced state
  (seat 300 / seat 298 rule), rather than leaving the fallback
  question permanently "about to be sent".

## 6. Bookkeeping

Candidates checked 0, hits 0. No contact, no script, no local run,
no fragment/scalar constructed, no shared-file edit, no commit from
this seat. Deliverable is this draft + routing only; sending requires
explicit owner approval, separately (seat 300 Batch 39 close rule).
