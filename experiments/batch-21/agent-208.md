# Agent 208 — Negative-control MITM: a wrong fragment must return null, and what a false positive would actually mean

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
No local run; synthetic/arithmetic verifier
`tools/ci/check_208_neg.py` (hard cap 20,000 synthetic checks,
counts only, no candidates/keys printed or generated — CI is the
judge). Sources read: `experiments/batch-19/agent-190.md`,
`tools/ci/harness.py` (and its `check_190_adv.py` synthetic leg as
the positive-control precedent).

## Hypothesis

Seat 190 reopened the 36-char interior-fragment lane: a known
fragment of length `L` at scalar-zone placement `p` is a union of
`B` intervals of width `W`, measure `M = B·W ≈ 2^(256−5.858L)`,
starts in exact arithmetic progression, searchable by splitting
both the interval index and the in-interval offset (MITM) at
`≈2·sqrt(M·R)` group ops, `R = 2^max(0,p−12)`. Before any owner-PC
union run over censused extracts, the solver needs a
**negative control**: feed it a fragment that is *wrong* for a
synthetic target point, and it must return null — not a collision,
not a near miss dressed as a hit. This seat specifies that control,
proves the null on a scaled synthetic analogue in CI, and prices
every distinct thing "false positive" could mean in this lane.

## Method

1. **Exact-membership framing.** The MITM is not a hash search.
   Baby side enumerates one half of the rectangle
   `{a + i·D + j}`, giant side enumerates the other half offset
   from the target point; a collision exists iff the target scalar
   (mod `n`) lies in the searched set. There is no birthday term
   and no probabilistic collision in exact arithmetic.
2. **Synthetic negative control (CI, scaled).** Same rectangle
   structure as seat 190's synthetic leg (`B=64` intervals,
   `W=49`, step `D > 2W`), 32 deterministic parameter sets, three
   searches each: (a) positive — target inside the set, must be
   recovered; (b) wrong fragment — set shifted by `D//2` (the
   analogue of a fragment value far from the true one), same
   target, must return null; (c) wrong target — target placed in
   the middle of an inter-interval gap, correct set, must return
   null. Nulls are guaranteed by a mod-`D` offset argument
   (below), not by luck, so CI assertions are deterministic.
3. **Exact false-positive census (CI, toy period).** Enumerate one
   full period of `D=1000` offsets against an interval of width
   `W=49`: exactly 49 offsets are members. This is the scaled
   analogue of `P(random target ∈ fragment set) = W/D`, measured
   exactly rather than sampled.
4. **Arithmetic pricing (CI)** of the real-parameter rates in §2,
   including the superset-widening and truncated-table terms.

## 1. Why the synthetic nulls are guaranteed, not sampled

Every element of `S = {a0 + i·D + j : i < B, j < W}` satisfies
`(x − a0) mod D = j ∈ [0, W)`. Therefore:

- **Wrong fragment:** `S' = S + D//2`. Membership of the true
  target `k = a0 + i·D + j` in `S'` would require
  `(j − D//2) mod D ∈ [0, W)`. With `W < D//2` that residue lies
  in `[D//2, D//2 + W)` (or its odd-`D` analogue), disjoint from
  `[0, W)`. Null, for every `i, j` — the shift cannot be absorbed
  by a different interval index.
- **Wrong target:** `k'` at gap offset `W + (D−W)//2` has
  `(k' − a0) mod D ∉ [0, W)`. Null by the same invariant.
- **Positive:** `k ∈ S` by construction, decomposition
  `i = i0 + u·i1`, `j = j0 + v·j1` unique since `D > W`, so the
  MITM must return exactly `k`. One EC point-equality confirmation
  via `harness.pubkey_fast` on synthetic scalars ties the integer
  recovery to the group, as in seat 190; no target contact.

The pairing matters: **a negative control alone proves nothing** —
a dead solver that returns null for everything passes it. The
control is only meaningful run at the same parameters, placement
and union size as a positive control that recovers its planted
scalar (seat 190 §2 step 5). Sensitivity and specificity, both,
or neither is evidence.

## 2. False-positive rate reasoning, real parameters

"False positive" conflates four different events. Priced
separately for `L=36`, placements `p=2..9` (`R=1` throughout):

| Event | Probability / expectation | Consequence |
|---|---|---|
| Wrong fragment's exact set nevertheless contains the target scalar | `M/2^256 = 58^−36 ≈ 2^−210.9` per fragment-placement | Not an error at all: the recovered scalar passes the oracle and *is* the key. A post-oracle hit cannot be false. |
| Same, union over `F` extracts × 8 placements, x-only matching (target or its negation, seat 179) | `≤ 16F·2^−210.9`; `F=210 ⇒ ≈2^−199.2`; even `F=20,000 ⇒ ≈2^−192.6` (union bound; placements need not be independent) | Chance hit negligible, as seat 190 §2 step 4 already states. A hit is decisive regardless of controls. |
| Raw collision in the free-checksum **superset** that fails the full-WIF/fragment filter | Superset measure exceeds exact by factor `1 + 2^32/58^s`, worst at `p=9` (`s=7`): `≈1.0019`; at `p=8`: `≈1.00003`. Wrap-mod-`n` aliases add another `≈M/2^256` | Filtered deterministically (fragment re-check + checksum + oracle parity). Expected count is the row above times ~0.002 — still negligible. |
| Spurious lookups from a **truncated** baby-table key (implementation choice, not in the maths) | Table `m=2^24`, giant steps `≈2^28.8` per placement at `F=210`: product `2^52.8`; 64-bit truncation ⇒ `≈2^−11.2` expected spurious lookups per placement; 32-bit ⇒ `≈2^20.8` (≈1.9M) | Pure noise load, removed by full-point verification before anything is reported. Truncation reintroduces a birthday-style term the exact MITM does not have — budget for it or don't truncate. |

Two corollaries worth recording:

- **Short fragments invert the intuition.** For `L=20` accidental
  membership is `58^−20 ≈ 2^−117.2` per placement — still
  negligible; the 20-char lane is dead on search cost
  (seat 190), never on false positives. Only at token length
  (`L=5`, `≈2^−29.3`) does accidental membership become a real
  accounting term across many trials — and even there, a
  post-oracle hit is a solve, not an error.
- **The only true false-positive channel is implementation /
  reporting error**: a solver that returns a scalar not in the
  set, discards a negated-key (x-only) collision as a null
  (seat 179's harness hole), overwrites baby-table entries on
  duplicate x, or reports a raw superset collision as a hit.
  Combinatorics cannot price that; the negative control exists
  to catch it. In the synthetic control a returned value on a
  wrong fragment is *proof of bug*, because §1 makes the null
  deterministic — that is the control's whole value, and it is
  stronger than the real-parameter statement (where a return is
  merely `≈2^−211`-improbable, hence also bug, for practical
  purposes).

### Boundary caveat: choose the wrong fragment far, not adjacent

The free-checksum superset for fragment value `r+1` is shifted by
`58^s/2^40 = W` in scalar units but has width
`W + (2^32−1)/2^40 ≈ W + 0.0039`, so adjacent supersets overlap
by ~0.0039 scalar units per interval. A synthetic target sitting
within that sliver of its interval's top edge (`W≈116.5` at
`p=8`, `W≈2.01` at `p=9`) can legitimately collide against the
`r+1` superset and then fail the fragment filter — a correct
solver producing a confusing control result. Pre-register the
negative control with a fragment differing in an early character
(shift `≫ W`, supersets provably disjoint), or verify synthetic
non-membership in the wrong superset before the run. The CI
analogue uses shift `D//2 ≫ W` for exactly this reason. Report
raw superset collisions, x-only/negated collisions, and
post-filter hits as three separate counters; only the last is a
hit, and in a negative control all three are expected zero at
the chosen shift.

## 3. Pre-registered control protocol for the owner-PC solver

Before the real union run (seat 190 §2 step 3), at full `F`-scale
and each placement class:

1. **Positive:** planted synthetic scalar, its true 36-char
   fragment at `p=8` (and `p=5`), inside a synthetic union of
   `F` fragments — must recover, post-filter.
2. **Negative A (wrong fragment):** same synthetic target point,
   fragment altered in an early character — must return null,
   all three counters zero.
3. **Negative B (wrong target):** correct fragment, synthetic
   target point whose fragment differs — must return null.
4. **Negative C (negation handling):** planted scalar searched
   x-only must surface as a relation hit (seat 179), not be
   silently dropped — this is the false-*negative* twin of the
   control and the one past lanes could not see.
5. Any non-null in A/B, or null in 1/C, stops the run: solver
   bug until proven otherwise. Control fragments from the census
   (M/G/N/shuffled) are **not** solver negative controls — their
   relation to the real target is unknown; they remain
   attribution baseline only, unsearched, per seat 190.

## Candidates checked / Hits

0 / 0. No extraction, fragment, candidate or key was generated or
oracle-checked. The verifier uses synthetic rectangles, synthetic
scalars and arithmetic only, counts only, cap 20,000 synthetic
checks (32 trials × 3 searches × 112 MITM entries = 10,752, plus
1,000-offset exact census, plus arithmetic/EC confirmations —
asserted `≤ cap` in-script).

## Verdict

The MITM lane's false-positive risk is not combinatorial: exact
membership, `≈2^−199` chance-hit at realistic union size, and a
deterministic post-filter leave no probabilistic error channel.
Residual risk is solver correctness, and it is testable: the
synthetic wrong-fragment/wrong-target controls return null by
construction (§1), so any return in CI or in the owner-PC
pre-flight is a caught bug, provided the positive control at the
same scale recovers. This seat adds the specificity half that
seat 190's positive synthetic leg lacked; it does not change any
cost, gate or extraction verdict.

## Next step

Coordinator: wire `check_208_neg.py` into CI alongside
`check_190_adv.py`; require the §3 protocol (positive + negatives
A–C, three-counter reporting, seat-179 relation counter) as a
pre-flight gate before the owner-PC union MITM over censused
extracts. A clean pre-flight plus a real-run null then closes the
36-fragment lane with both error directions excluded.
