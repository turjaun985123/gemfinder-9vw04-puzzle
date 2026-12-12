# Seat 358 — Direction sensitivity: LR each observable needs to flip K/P order or overturn N (Batch 36)

Status: **NOT SOLVED. Candidates checked: 0. Hits: 0.**
Desk/arithmetic only: no local run, no oracle, no author contact, no
shared file touched, no commit from this seat.
`tools/ci/check_358_dir.py` written (pure stdlib, arithmetic only) for
the batch CI share; **not run locally**.

Sources: seat 259 (weights/thresholds/sensitivity), seat 303
(breakdown LR ceilings), seat 307 (construction/timeline classes),
seat 298 (Decisions A/B/C), batch-30 README (synthesis v3),
batch-34 README (provenance ceiling), batch-35 README
(HINT-NULL-AS-ENUMERATED), `agents/ROSTER4.md` Batch 36.

**Verdict up front: the K/P order is cheap and N is expensive, and no
observable type on the current menu except a corroborated test or a
hit reaches N's price.** Flipping K/P order needs LR_P/K > ≈1.18 —
theme (LR = 1) cannot do it, but almost anything direction-specific
above compatibility grade can. Overturning N needs LR ≈13.8 (K) /
≈16.0 (P) merely to tie, and the pre-registered flip bars LR ≥ 20
(K-over-N) / ≥ 30 (P-over-N) to declare. Every capped observable type
in the programme — breakdown statements, author-ask answers as
statements, provenance, testimony, MITM null — has a pre-registered
ceiling at or below LR 10–15 and therefore **cannot overturn N alone**;
several can flip K/P order. Only two future observables can plausibly
reach 20/30: (i) a control-beating separation / corroborating test
triggered by a parameter-bearing statement, and (ii) a hit (MITM or
otherwise), which collapses the weights rather than flipping them.

## 1. State, definitions, denominator discipline

Operative judgement weights (seat 259, carried verbatim through
batches 30/34/35): **K (key-first, recoverable fixed extraction)
6.4% / P (puzzle-first, ditto) 5.5% / N (operational null: flawed,
metered, or other — no recoverable fixed extraction as intended)
88.1%**. Odds N:K ≈ 13.7, N:P ≈ 16.1, K:P ≈ 1.18 (programme quotes
from unrounded weights; quoted-weight arithmetic gives 13.77 / 16.02 /
1.164 — same bars to rounding; this seat uses the conservative quoted
1.18 for order).

Flagged discrepancy carried by name (batch-34 README; seats 269/340):
259's weights were computed *entering* Batch 26, and its P-STRAINED
conditional row gives **Base B: K 5.6 / P 3.4 / N 91.0**. §2 prices
both bases; no conclusion below depends on choosing one.

Update model: an observable with multiplier *m* for one hypothesis
multiplies that weight by *m*, leaves the other two weights' relative
odds unchanged, renormalises. Denominators are not interchangeable
(seats 303 §3, 307 §3): LR_KP (token-predates, 3–5) is not LR_KN, and
multiplying it by a testimony LR_KN is denominator laundering. Every
row in §3 names its denominator. Judgement LRs are labelled judgement;
the only measured-LR route is a separation test (§3, last rows).

## 2. Required LRs (the price list)

| Event | Required LR (operative base) | log₁₀ | Base B (5.6/3.4/91.0) |
|---|---:|---:|---:|
| Flip K/P order (P over K) | LR_P/K **> 1.18** | 0.07 | > 1.65 |
| Flip K/P order by taxing K alone | LR against K > 1.18 (m_K < 0.85) | — | > 1.65 |
| N share drops below 50% (still plurality) via K / via P | m_K > 12.9 / m_P > 14.9 | 1.11 / 1.17 | 15.7 / 25.1 |
| Tie N (plurality change) via K / via P | m_K > **13.8** / m_P > **16.0** | 1.14 / 1.20 | 16.3 / 26.8 |
| Tie N by boosting K and P equally (order unchanged) | common m > 7.4 | 0.87 | 10.1 |
| Majority (>50%) for K / P | m_K > 14.6 / m_P > 17.2 | 1.17 / 1.24 | 16.9 / 28.4 |
| **Pre-registered flip bar** (seat 249 via 259/303, unmoved) | **LR_KN ≥ 20 / LR_PN ≥ 30** | 1.30 / 1.48 | same bars; still clear plurality (K→54%, P→51%) |
| Declaration grade (≥2/3) K / P | m_K ≥ 29.3 / m_P ≥ 34.4 | 1.47 / 1.54 | 33.7 / 56.8 |
| ≥90% for K / P | m_K ≥ 131.6 / m_P ≥ 154.6 | 2.12 / 2.19 | — |
| N strengthened to ≥90% / ≥95% / ≥99% | m_N ≥ 1.22 / 2.57 / 13.4 | 0.09 / 0.41 / 1.13 | — |

Reference posteriors (operative base, favoured share): m_K = 2/3/5/10/
15/20 → K ≈ 12.0 / 17.0 / 25.5 / 40.6 / 50.6 / 57.8% (N still top
until m_K > 13.8; m_K = 15 is a bare majority *below* the flip bar —
plurality is not declaration, seat 259 §5). m_P = 2/3/5/10/15/30 →
P ≈ 10.4 / 14.9 / 22.5 / 36.8 / 46.6 / 63.6% (at m_P = 15, N is still
plurality at ≈49.8%). m_N = 3/5 → N ≈ 95.7 / 97.4%.

Sensitivity (seat 259 §6 variants, N 85–92% throughout): K/P order is
**not robust** — at d = 1.0 the order is already flipped (4.0/4.5/
91.5), and dropping the wallet-biography evidence flipped it even
before Batch 25. N-on-top **is robust**: no variant brings the tie
price below ≈9.7 (instance-only row, K 8.8/P 5.9/N 85.3), still above
every capped ceiling in §3 except the top of the C3 corroboration
range. On Base B the P flip bar (30) barely clears majority and
declaration needs ≈57 — P-side claims should be quoted against Base B
as well until the discrepancy is resolved by the coordinator.

## 3. Observable types vs the price list

Ceilings are the programme's pre-registered caps (seats 303/307,
batch-34), not this seat's inventions. "Order?" = can it flip K/P
order if it lands P-favouring (or K-taxing) at ceiling? "N?" = can it
overturn N (tie 13.8/16.0, flip bar 20/30) alone?

| Observable type (future landing) | Denominator | Plausible ceiling (source) | Order? | N? |
|---|---|---:|---|---|
| Theme / recap / closeness / GIF / restated anchor (breakdown or ask) | any | **LR = 1** exactly (303, 307 C0) | No | No |
| Silence / non-arrival inside window; metering admission; late breakdown | direction | LR = 1 (307 §5, C6; moves flawed:metering inside N only, ≤ ~4:1) | No | No |
| Compatibility: provenance/tool naming, fingerprint resemblance (Batch 34 class) | vs N | m ≤ 2, expected ≈1 (339/340; 303 tool row) | Yes, if direction-specific and >1.18 | No (2 ≪ 13.8) |
| Vague chronology, no order ("made it long ago") | favoured vs rivals | LR ≤ 1.5 (307 C1) | Barely, at ceiling | No |
| Close-call with reconstructible method, untested | vs N | LR ≤ 2 (303) | Yes at ceiling | No |
| Rival-killing denial of a live rival | vs named rival | LR 2–3 judgement, capped Δ (303) | Yes if rival is K | No |
| Token timeline: predates/from key vs coined for puzzle (breakdown C8 / ask Q3) | **LR_KP only** | 3–5 (260 via 303/307) | **Yes, decisively** | No — by construction; booking it vs N is laundering |
| Explicit construction order, pure testimony (breakdown C2 / ask chronology) | favoured vs each rival | cap **5** (307; uncapped optimistic 8 shown, not booked) | Yes | No (favoured → ~23–26%, N ~70%) |
| Flawed/lost admission, bare (breakdown C5) | LR_N over K and over P | cap 5 each (307) | No (symmetric tax) | Strengthens N → ≈97.4%; retires the question |
| Ask deflection/refusal (Decision A only, once) | Δlog₁₀ (−0.10, −0.10, +0.15) (249 via 260/298) | fixed Δ → ≈3.8/3.3/93.0 | No | Strengthens N |
| Complete operational spec / grey worked example, **statement alone** (breakdown / ask Q1–Q2) | vs N | LR ≤ **10** judgement (303) | Yes | No (K→40.6% / P→36.8%, N top) — material, not a flip |
| Partial spec (seat must supply an axis) | vs N | LR ≤ 2 (303) | Yes at ceiling | No |
| Order + checkable detail matching an **unused** observable (307 C3) | favoured vs N | LR 5–15 judgement, scaled by specificity | Yes | **K: plurality only at the extreme** (15 > 13.8, still < flip bar 20); P: no (15 < 16.0 tie, ≪ 30). ≥20/30 claimable only for an effectively unguessable dated prediction |
| Exact generator reproduction, no seed↔key link | direction | provenance only, m ≤ 2 class (240 via 303; batch 34) | Possibly | No |
| **Corroborating test of a named mechanism: control-beating separation** (280 §2.2 bar: Bonferroni p < 0.001 vs each of M/G/N/shuffled, excess ≥5, rate ratio ≥3×, WIF-shaped output) | mechanism's direction vs N | **measured LR, unbounded in principle**; p-value ≠ LR — multiplicity-priced arithmetic required (303 §5) | Yes | **Yes — the only computation-side route to 20/30.** No instance in 350 seats |
| **MITM hit** (Run A/B/C) or any hit | — | decisive | Moot | Moot — solve collapses weights; direction (WIF-fragment-shaped, K-leaning) is a by-product (297 U1) |
| Prize moves | — | stop-and-report, no LR (303) | Moot | Moot |

Reading: the menu splits cleanly. Everything *sayable* — by the
author in a breakdown or an ask answer, or inferable from provenance
— is capped at LR ≤ 10 as a statement, ≤ 15 with unused-observable
corroboration. That band flips K/P order easily and cannot overturn
N. N's price is reachable only by something *checkable that then
checks out*: the bounded follow-up test a parameter-bearing statement
triggers (seat 303 §5), or a hit. This is seat 307's closing line,
now priced against every observable type: nothing a breakdown can
*say* about construction reaches 20/30.

## 4. MITM null/hit pricing (Decision B observables)

- **Hit:** decisive, see table. Prior honestly low (grey below
  controls, F = 169 real vs 202/254/267/228; seat 298) — but it is a
  binary observable whose LR, conditional on landing, exceeds every
  bar in §2 by construction. Plausibility is a prior question, not a
  sensitivity question.
- **Clean null (Run A, R0 F = 169, p = 2..9):** closes exactly that
  tier; direction-symmetric (a true fragment was searchable under K,
  P, or neither — seat 298), so its differential K-vs-P multiplier is
  ≈1 < 1.18: **cannot flip K/P order**, and it taxes K+P jointly, so
  it moves *toward* N, never overturns it. Weight movement is at most
  the shared capped null Δlog₁₀N ≤ +0.05 (m_N ≤ 1.12 → N ≈ 89.3%),
  once per batch, shared with any other null-flavoured outcome
  (303 §4) — Run B/C nulls close their tiers but do not compound the
  Δ; repeated tier closures are not independent direction evidence.
- Conditional arithmetic for anyone tempted to price a null harder:
  if the searched tier held fraction *x* of K+P mass (*x* is **not
  measured**; grey's demotion argues it is small), a null multiplies
  N vs (K+P) by 1/(1−x): x = 0.10 → 1.11 (≈ the cap), 0.25 → 1.33,
  0.50 → 2.0, 0.90 → 10. Even x = 0.9 — nine-tenths of all
  fixed-construction mass inside R0, indefensible on the census —
  only reaches m_N = 10. There is no defensible x at which a MITM
  null is a direction event; it is tier closure, priced in advance
  (298), and reading it as more is the error this row exists to block.
- Truncated/interrupted run: lower bounds only, LR = 1, no Δ
  (303 §5 pattern; seat 320 gate table).

## 5. Author-ask answers by question (Decision A; prepare-only, no contact)

Per seat 298's three questions and seat 198 §4 reading rules via 303:

| Answer landing | Ceiling | Order? | N? |
|---|---:|---|---|
| Q1 dummy worked example, complete | statement LR ≤ 10; follow-up test unbounded (§3) | Yes | Only via its test |
| Q2 output = WIF / fragment ≥29–36 chars | statement ≤ 10; flip-grade only with the corroborating check it specifies (303 §3.2) | Yes (K-leaning) | Only via corroboration / MITM |
| Q2 output = hashed frame / passphrase-derived | statement ≤ 10, P-leaning | Yes | No alone |
| Q3 token predates / from key vs coined | LR_KP 3–5 | **Yes** | No (denominator) |
| Theme / closeness / GIF / contradiction of known facts | LR = 1 (contradiction taxes reliability, re-prices testimony caps down, 307 C7) | No | No |
| Refusal/deflection | fixed Δ (§3), once, then park | No | Strengthens N |
| Silence | LR = 1, no update (298) | No | No |

Seat 298's judgement odds (~70% theme/refusal, ~20% usable partial,
~10% a parameter) therefore read, in sensitivity terms: ~70% no
movement, ~20% order-flip-grade at most, ~10% buys the *instrument*
(a test that could reach 20/30), not the flip itself. The ask remains
the only named action that can reach the flip thresholds (298) —
precisely because it is the only route to a corroborating test, not
because any answer's statement-LR suffices.

## 6. Combinations and dependence (for seat 359)

- Three *independent* LR-3 observables multiply to 27 > 20 (K flip);
  three perfectly correlated ones are worth 3. Batch 36's sibling
  discriminators (351–357) largely read the same latent author trait
  (old wallet, cadence, first-puzzle pattern, close-call responses)
  and several re-read evidence already inside the weights (seat 258's
  LR ≈ 10.5 is spent; re-pricing it *down* by a factor >1.18 flips
  K/P order with no new observable at all — the cheapest order-flip
  on the menu, and a bookkeeping event, not evidence). Seat 359 must
  state the dependence structure before any product is quoted;
  a product of judgement LRs sharing a latent factor is the
  double-count seats 303 §3.1 / 307 §4 exist to prevent.
- One breakdown post = one testimony: aggregate statement LR = the
  strongest single statement, capped 5 for testimony (307 §4), not a
  product across C-classes. C3 corroboration may exceed it only via
  the checked observable, priced separately.
- The only legitimate compounding toward 20/30: statement (≤10)
  *then* its pre-registered test separating — and there the test's
  measured LR replaces, not multiplies, the statement's judgement LR
  for the same mechanism (303 §3.2, stage A vs stage B).

## 7. Limitations

- Weights and most ceilings are judgement, not measured posteriors;
  §2's arithmetic is exact given the weights, and the weights are
  the soft part. Base B and the 259 variants bound that softness:
  order conclusions are fragile by design (that is the finding),
  N conclusions survive every variant.
- Ceilings inherit seats 303/307's caps; a coordinator who revises a
  cap revises §3's row, but must do so before the observable lands
  (303 §7) or the claim drops to inconclusive.
- "Plausibly reach" for the separation row is in-principle: 350 seats
  have produced no separation, and batch 35 closed
  HINT-NULL-AS-ENUMERATED with theme LR = 1 throughout. Sensitivity
  says what *would* suffice, not that it is likely.

## Candidates / hits

- Candidates checked by this seat: **0**. Hits: **0**. NOT SOLVED.
- Script: `tools/ci/check_358_dir.py` (pure stdlib, arithmetic only,
  written not run locally; asserts §2 thresholds on both bases,
  reference posteriors, capped-null and deflection Δs, MITM-null
  conditional multipliers).

## Verdict

Direction sensitivity, priced: **K/P order flips on LR > ≈1.18** —
any direction-specific observable above compatibility grade
(token timeline 3–5, testimony ≤5, rival-killing 2–3, even a
provenance nudge at m ≤ 2, or a downward re-price of seat 258) can do
it, and theme/silence/metering (LR = 1) cannot. **Overturning N
needs LR ≈13.8/16.0 to tie and the pre-registered 20/30 to flip** —
no statement-type observable reaches it: breakdown classes and
author-ask answers cap at LR ≤ 10 as statements (≤15 with
unused-observable corroboration, K-plurality at the extreme only),
MITM null is direction-symmetric tier closure capped at
Δlog₁₀N ≤ +0.05, and deflection/flawed-admission only strengthen N.
The two observables that can plausibly reach 20/30 are a
control-beating corroborating test triggered by a parameter-bearing
statement, and a hit — which is why Decisions A (ask, as test-buying
instrument) and B (MITM session) remain the whole game, and why
Batch 36's discriminators should be read as K/P-order instruments
with dependence stated (seat 359), never as N-overturn candidates.
Weights unchanged: **K 6.4 / P 5.5 / N 88.1** (Base B 5.6/3.4/91.0
carried by name).

## Next step

Seat 359: combine 351–357 under §6's dependence rules against §2's
price list (no product without an independence argument). Seat 360:
Δ table vs 6.4/5.5/88.1 with judgement LRs labelled; any claimed
order flip must show LR_P/K > 1.18 with denominator named, any
claimed N movement must show which §3 row and ceiling it came from.
Coordinator: add `check_358_dir.py` to the batch-36 CI share.
