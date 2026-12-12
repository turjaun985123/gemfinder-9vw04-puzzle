# Agent 284 — BSGS interval derivation attempt B (metadata source)

**Candidates checked by this seat: 0. Hits: 0. NOT SOLVED.**
Cumulative programme state at seat start: 280 seats, hits 0
(batch-21…28 READMEs). This seat writes only this file and
`tools/ci/check_284_alg.py`; the script is **not run locally**
(workspace law: CI is the judge), so counts below are
pre-registered planned counts pending the coordinator's CI run.
No author contact. No shared-file edits, no commit by this seat.

## Distinctness from attempt A

Seat 283 (attempt A) owns the WIF-character/fragment source of
constraint. This seat uses **no WIF characters and no grid
extract at all**. Its only constraint source is the public
numeric metadata: wallet dates, satoshi amounts, grid
dimensions, token digits, mask length. If A and B both fail, they
fail for independent reasons; neither result re-weights the other.

## What a BSGS interval derivation must produce

BSGS/kangaroo needs a *logical entailment* `a <= k < a + W`
(seat 174 pricing: `W <= 2^90` trivial, `2^100` GO if evidenced,
`>= 2^110` negative EV; seat 180: Shanks demoted to pointer-only,
missing ~117 bits vs the then-best constraint; PUZZLE.md: "No
reduced key range has been published"). Feasibility at `W = 2^100`
means **>= 156 bits of narrowing** from the 256-bit scalar.
Three metadata bridges could in principle supply an interval;
each is priced, and the plausible cores are oracle-checked under
cap with a matched control.

## Bridge 1 — generation time (the only real entailment)

The wallet was funded 2021-01-05 and spent from 2021-10-20 and
2024-11-28 (PUZZLE.md), so the key *existed* before 2021-01-05.
That bounds a **time**, not the scalar. It becomes a scalar
interval only under the extra assumption `k = unix timestamp`
(or ms timestamp) of generation:

- `k = timestamp_s`, generation in [2009-01-03, 2021-01-05]:
  width 378,864,000 s ≈ **2^28.5** — BSGS-trivial width.
- `k = timestamp_ms`: width ≈ **2^38.5** — still trivial.

Width is not the problem; evidence is. Nothing in HINTS.md
mentions dates, timestamps, or small keys; the Shanks hints say
BSGS is "very important" without naming any range. And the
neighbouring weak-generation form, `k = hash(timestamp)` /
date-seeded RNG, destroys contiguity — no interval transfers
through a hash, so BSGS is inapplicable there (that seed-space
brute force is seat 236's lane, already null as enumerated).
A `k = timestamp` key would also be a ~29-bit key guarding a
wallet funded years before the puzzle — possible for a puzzle,
but it is an assumption stacked on the hint, not a derivation
from it. The script oracle-checks ±150 s/ms around the four
recorded dates (funding, both spends, post) as the capped core;
the full 2^28.5 interval is *not* scanned in CI (cap), and this
seat does not claim it closed — it is a minutes-class owner-PC
scan **iff** anyone ever evidences the bridge.

## Bridge 2 — amounts and dimensions as scalar magnitude

`k` near a satoshi amount (2,020,760; 1,928,356; 92,404;
2,547,616 initial funding), a dimension (21/50/1050/525/26/5),
the mask/WIF lengths (36/52), token digits (904/9/4), or a date
read as YYYYMMDD. Every such interval is tiny (largest anchor
< 2^22), so width is again trivially BSGS-feasible — and again
nothing entails it: amounts and dates are *consequences* of
wallet use, independent of the scalar's magnitude given the
pubkey. Conditional on the published pubkey they carry ~0 bits
about where `k` sits in `[1, n-1]`. This is the "small thing
everybody has overlooked" reading taken literally as a small
*number*; seat 073 (trivial keys) is the neighbouring prior.
Script checks ±150 around all 27 anchors (4 amounts + 8 dims +
3 token + 4 YYYYMMDD + 8 timestamp s/ms), control = same 27
anchors shifted by +1,000,003, matched count.

## Bridge 3 — combinatorial rank (selection-count interval)

If the author had encoded `k` as the lexicographic rank of an
`m`-subset of the 525 grid pairs, `k in [0, C(525, m))` is a
genuine interval from a non-character source (selection count,
not extract content). Priced in-script: `C(525, 36) > 2^110`
(infeasible; a 36-char extract needs `m >= 36` selections), and
the feasibility threshold `C(525, m) <= 2^100` sits at
`m ≈ 16` (script prints the exact threshold, asserted 14–18) —
less than half the selections any WIF-length extract requires.
Rank encoding is also unhinted and author-implausible (no casual
tool emits subset ranks as keys; hash-of-selection is the casual
form and again breaks contiguity). **Dead on width alone**, no
oracle spend.

## Information budget (why no metadata variant can work)

Even under a generous fiction — timestamp window (28.5 bits) +
largest amount (< 22 bits) + all dimension/token/mask numbers
(<= 16 bits combined) treated as *independent exact constraints
on k*, which they are not — the total is **< 70 bits**, against
the **>= 156 bits** a `2^100` interval needs: a **> 86-bit
shortfall** before any plausibility discount. The script asserts
both bounds. Metadata therefore cannot be repaired into a BSGS
interval by combining fields; only a character/fragment source
(attempt A / batch-21 MITM) carries enough bits, which is
exactly why the programme's live lane is fragment-shaped.

## Method / planned counts

`tools/ci/check_284_alg.py`, deterministic order, harness
counts/hits only, cap 20,000:

| Family | Construction | Planned offers |
|---|---|---|
| arithmetic | timestamp widths, info budget, `C(525,m)` threshold asserts | 7 checks, 0 oracle |
| `metadata_interval_real` | 27 anchors × ±150 | 8,127 |
| `metadata_interval_control_shifted` | same anchors +1,000,003 × ±150 | 8,127 |

Total offers 16,254 <= cap; small anchors (4/5/9/21…) yield a
few invalid non-positive scalars, counted as `invalid` by the
harness; `truncated` must be 0. A hit/relation hit in either
family is a solve: bare token only, reproduce privately from
counters, report to owner in chat, never print/commit the key.

## Verdict (pre-registered)

- **Any HIT / RELATION_HIT**: stop, owner-only report as above.
- **Null, `truncated=0`**: closes exactly the ±150 cores around
  the 27 metadata anchors. It does **not** close the full
  `k = timestamp` interval (2^28.5) or `k < 2^22` small-key
  space — those remain formally open but *unevidenced*: no hint
  selects them, the info-budget argument shows metadata cannot
  entail an interval, and bridges 1–2 are assumptions, not
  derivations. Recommendation: **no owner-PC interval scan and
  no Round-4 metadata-interval seat** without a new author hint
  that actually mentions a range, date, amount, or small key.
- **Red CI**: script bug, no verdict; quote counts only from green.

Standing conclusion independent of the CI null: **attempt B
fails as a derivation.** The metadata source is ~86+ bits short
even under generous fiction and logically entails no scalar
bound; BSGS remains pointer-only (seat 180) unless attempt A /
the fragment MITM supplies the interval. Shanks' "very
important" is still best read as pointing at that fragment
algebra, not at wallet metadata.

## Next

1. Coordinator: add `check_284_alg.py` to the batch-29 CI run;
   record per-family counts from the green run; remove the step
   after green per programme habit.
2. Seat 290 (synthesis): record B as "metadata interval:
   derivation fails on entailment + >86-bit budget shortfall;
   ±150 anchor cores null as enumerated (pending CI)"; keep
   A/fragment and B/metadata verdicts separate.
3. Round 4: no metadata-interval follow-up absent a new public
   hint naming a range/date/amount (public record only; no
   author contact).
