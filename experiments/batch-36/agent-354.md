# Agent 354 — Hint cadence/metering statistics vs author-pattern base rates

**Oracle candidates checked: 0. Hits: 0. NOT SOLVED.** Counts only; no
author contact; no shared edits; no commit from this seat. Script:
`tools/ci/check_354_cadence.py` (pure stdlib, frozen transcription +
coding of the HINTS.md table; **not run locally**, workspace law —
numbers below are hand-derived from the frozen inputs, CI to confirm).

## Verdict up front

The cadence is **burst–silence–burst, attention-shaped, and
operationally thinning** — the shape seat 267 priced qualitatively as
"unbounded metering" (feature 2: p(·|M)=0.25 vs p(·|F)=0.65). This
seat quantifies that feature; it does **not** add a second factor.
Cadence alone discriminates **bounded** metering (finite inventory,
schedule, labelled endpoint — the solved comparators of seat 267 §2)
from everything else. It does **not** discriminate unbounded
metering-solvable from sincere flawed-fixed: both predict exactly
this series (seat 256's indistinguishability stands). If 267's
feature-2 judgement is replaced by these measurements, its headline
is unchanged: **LR(metering/flawed) ≈ 0.31, flawed favoured ≈ 3:1,
judgement-grade, already inside N ≈ 88.1% — do not multiply again.**
Weights K 6.4 / P 5.5 / N 88.1 carry verbatim.

## 0. Unit and a ledger discrepancy

HINTS.md's header says "26 posts, 31 hint records", but its table now
has **29 dated rows** (founding post 2024-12-21 through the
2026-12-12 breakdown announcement). This seat counts table rows:
29 rows, 28 hints excl. founding, **19 distinct active days**, span
**721 days**. Coordinator may want the header corrected (seat 377's
ledger audit owns it; not edited here).

Primary code per hint (one label, frozen in-script for audit):
**T** theme/mechanism name with no parameter, **O** operational
(format / solve-mode / literalness / extraction rule stated),
**E** engagement/meta (closeness, encouragement, hedge, pointer,
announcement). Flags: rainbow-themed, explicitly reactive
(reply/answer marker in the recorded text), param (checkable
structural value/rule: token mask 2025-01-02, "0 as is"
2026-11-16, grey-map rule 2026-12-11). Coding is judgement; the
frozen table in the script is the audit surface. Moving any single
borderline row (e.g. "not face value" E→O, "no software" O→E) changes
no conclusion below.

## 1. Inter-hint gaps: bimodal to an extreme

28 gaps (days): 1,10,1,2,0,1,0,1,3,4,0,0,**396**,16,**260**,
0,5,0,3,0,3,11,0,0,1,0,2,1.

- Median gap **1 day**; mean **25.75 days**; CV ≈ **3.33**. A
  scheduled metering process (weekly, priced 8-week window) has
  CV ≪ 1; this series is the opposite pole.
- **10/28 gaps are 0** (same-day clusters); 23/28 gaps ≤ 5 days.
- Two mega-gaps (396 d: 2025-01-13→2026-02-13; 260 d:
  2026-03-01→2026-11-16) are 7% of gaps but **656/721 = 91.0% of
  elapsed time**. Excluding them, mean gap is exactly **2.5 days**.
- Active on 19 of 722 calendar days (2.6%).

Epochs: **A launch** 2024-12-21→2025-01-13, 13 rows in 23 days;
**B isolated** 2026-02-13 + 2026-03-01, 2 rows; **C revival**
2026-11-16→2026-12-12, 14 rows in 26 days. A+C = 27/29 rows (93%)
inside 49 span-days (7% of the timeline).

Within-burst cadence is **stationary across the two-year gap**:
A gap mean 1.92 d / median 1; C gap mean 2.00 d / median 1. There is
no metering ramp (no acceleration toward a final clue as in Hunting
Time, no deceleration as an inventory runs out), and no schedule
resumption after silence — B is two isolated rows, then another
260-day silence, then a burst at the same tempo as launch. A rationing
author spending a finite inventory predicts tempo structure tied to
the inventory; an attention-driven author predicts tempo tied to
whether anyone is currently asking. Observed: the latter shape.

## 2. Bursts vs solver activity (what is actually documented)

Solver activity is mostly unobserved (X replies unindexed, DMs
invisible), so this is anchor-matching, not correlation:

- Epoch A ends 2025-01-13 with three same-day rows including
  "He's close ngl 😂" re a Portuguese YouTube overview — documented
  solver attention — followed by **396 days of silence**. Bounded
  metering continues on schedule after attention peaks; here the
  author vanishes at the peak. That is the single most
  anti-bounded-metering cadence fact in the series.
- Epoch C is dense with explicit reactions: ≥5/14 rows carry reply/
  answer markers ("Yes" rainbow confirmation, "Yes it is a 0…",
  "Yes you are correct…", BINGO GIF in reply to the lowercase
  question, "Wouldn't be much of a puzzle if I said so…") vs 1/12 in
  A. Close-claims (2026-11-21, 2026-12-08/09), the privatekeys.pw
  endorsement (2026-12-09) and the grey-map statement (2026-12-11)
  all sit inside C, and C terminates (so far) in a promised
  "fast breakdown… sometime next week" — an attention artefact,
  announced with no inventory ("how many clues remain" is never
  stated, in any epoch).
- Caveat: revival timing could be author-initiated (approaching the
  2-year anniversary of 2024-12-21 fits C's December density), and
  unobserved prompting cannot be excluded. Either driver —
  solver-prompted or anniversary-prompted — is exogenous to a clue
  inventory, which is the discriminating point vs bounded metering.

## 3. Theme vs operational ratio over time: thinning, not spending

All 28 hints: **T 11 / O 6 / E 11** (theme:operational = 1.83).
Param-bearing rows: **3/28** in 721 days, one of which ("0 appears
as is in the WIF") is contradicted by Base58 and one (36-char mask)
by WIF length; only the grey-map rule is both param-shaped and not
yet contradicted, and it arrived on day 720 with no start/order
values.

| Epoch | Hints | T | O | E | O share | T:O |
|---|---:|---:|---:|---:|---:|---:|
| A launch (Dec 24–Jan 25) | 12 | 5 | 4 | 3 | 33% | 1.25 |
| B isolated (Feb–Mar 26) | 2 | 1 | 0 | 1 | 0% | — |
| C revival (Nov–Dec 26) | 14 | 5 | 2 | 7 | 14% | 2.50 |

Direction: operational share halves, engagement share doubles
(25%→50%). Bounded metering predicts the opposite trajectory — as
the hunt ages and solvers are declared "so so close", instalments
should get *more* parameter-bearing (entropy accounting, final-clue
labelling in the comparators). Flawed/improvising predicts theme
repetition + engagement persistence, because themes are what the
author has. **Honesty check:** exact hypergeometric P(O_A ≥ 4 |
4/12 vs 2/14) is computed in-script and is **not significant**
(expected ≈ 0.2–0.3; rows are autocorrelated same-day clusters, so
even that p is anti-conservative). This is a direction consistent
with flawed, not a measured trend. Effective n is ~19 active days /
3 epochs, not 28 independent draws.

Theme repetition detail: rainbow rows **8/28 hints (29%)** across
both bursts, with **zero** rainbow parameters ever (no hash, charset,
chain length, or table size in 8 instalments over 721 days). Novel
mechanism names: rainbow (day 1), mirror (day 14), Shanks (day 16),
skip cipher (2026-03-01), grey-map reframe (2026-12-11) — after
epoch A, two new names in ~700 days, neither parameterised. A
metering author rations *parameters*; this author rations nothing
measurable and repeats *names*.

## 4. Metering prediction vs flawed prediction

| Observable | Bounded metering predicts | Flawed / unbounded predicts | Observed |
|---|---|---|---|
| Gap distribution | Regular or announced schedule, CV ≪ 1 | Burst–silence, CV > 1 | CV 3.33, 91% of time in 2 gaps |
| Inventory/endpoint | Finite count, final-clue label | Never stated | Never stated in 29 rows |
| Tempo over hunt | Ramp (accelerate to final / entropy ↓) | Stationary within bursts, attention-tied | A≈C tempo (1.92 vs 2.00 d) |
| After attention peak | Next scheduled instalment | Silence when prompting stops | 396 d silence after YouTube close-call |
| O share over time | Rising as inventory is spent | Flat/falling; T+E persist | 33%→14% (n.s. direction) |
| Param rows | Each instalment reduces entropy | Rare, hedged, sometimes contradicted | 3/28, 2 contradicted |
| Reactive share | Low; author-led schedule | High; answers when asked | ≥5/14 in C vs 1/12 in A |

Every row lands on the right-hand column. But the right-hand column
is **flawed OR unbounded-metering** — cadence cannot separate those
two, and seat 353's formal model should keep them merged on this
observable. The LR this seat supports is therefore exactly seat
267's feature 2 restated with measurements: p(cadence | bounded
metering) ≈ 0.15–0.25, p(cadence | flawed-or-unbounded) ≈ 0.5–0.65,
LR ≈ 0.3 — **the same evidence 267 already spent**. Folding it in
again would double-count; seat 359 must take cadence once.

## 5. Base-rate honesty (single author, no cohort)

- There is **no author cohort**: one author, one catalogued puzzle,
  no solved within-author calibration set (seat 267 §1). Nothing here
  estimates P(metering) as a base rate; the statistics describe this
  one series.
- The comparator "base rates" are four hand-picked legible cases
  (267 §2) with survivor/legibility bias, and they contain
  counterexamples both ways: Movie Enigma (solvable, ~4.4 yr, long
  quiet — silence ≠ flawed) and Hidden in Plain Sight (flawed yet
  parameter-ish and closed in ~3 months — flawed need not look like
  this). Cadence is a weak, shape-only discriminator; its LR is
  judgement anchored on definitions, not frequencies.
- Coding (T/O/E, reactive) is one seat's judgement, frozen in-script;
  solver activity is largely unobserved; X replies may contain
  parameter-bearing material this ledger lacks (open leg, seats
  333/377). Any of those could move the O share.
- What would change the verdict: the promised breakdown (or any
  future post) stating a finite remaining-clue inventory, a
  schedule, or one parameter (rainbow hash/charset, BSGS interval,
  skip N, grey-map start/order example) — bounded-metering behaviour
  appearing late counts, at reduced weight (267 §4). Another
  burst of theme/engagement rows changes nothing; already priced.

## Candidates / hits

Oracle candidates checked: **0**. Hits: **0**. Puzzle NOT SOLVED.
CI verdict pending coordinator; no commit or push from this seat.

## Next step

Coordinator: run `tools/ci/check_354_cadence.py` in the batch-36 CI
share (asserts the gap list, epoch counts, T/O/E totals, and prints
the descriptive hypergeometric p). Seat 359: take cadence **once**,
as the quantified form of 267 feature 2, discriminating bounded
metering only; do not stack it on 267's LR or on 259's N.
