# Agent 205 — Fragment→interval arithmetic audit: 36-char placements p=0..16, checksum tail, attainability

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
No local run; synthetic/arithmetic verifier
`tools/ci/check_205_interval.py` (cap 20,000 synthetic checks,
counts only, no candidates printed — CI is the judge).
Sources read: agent 190 (fragmentation-tax correction, MITM
pricing, reopened interior-36 lane), agent 067 (placement geometry,
attainability gates, checksum ownership), `tools/verify.py`
(oracle: compressed-pubkey equality only; WIF checksum validated
on decode, never searched).

## Hypothesis

Agent 190 repriced scalar-zone placements (`p≤9` for a 36-char
fragment) and noted in passing that placements ending at chars
45–51 "truncate to their scalar part and inherit this pricing".
This seat audits the whole placement range `p=0..16` of the
mask-length 36-char fragment end to end. Claim: (i) every
placement is searchable at `≤2^46.059` group ops under 190's
pricing, so placement ranking is nearly flat; but (ii)
attainability is **not** flat — it is gated at both ends and
ungated only in the middle, and agent 067's "for `e≥45`
attainability is not the problem" is true only on average over
fragments, false for a specific claimed string: a checksum-tail
placement is usually attainable by **no scalar at all**, and
that is decidable in `O(R)` arithmetic before any search.

## Method

Exact integer geometry as in 067/190: compressed WIF integer
`X = C0 + k·2^40 + chk`, `C0 = 0x80·2^296 + 2^32`,
`0 ≤ chk < 2^32`, chars 0–44 scalar-determined, 45 mixed,
46–51 checksum-owned. Fragment length `L=36` at placement `p`,
end `e=p+35`, trailing unclaimed chars `s=52−p−36=16−p`.
Scalar part `L_s = min(36, 45−p)` (chars `≤44`), claimed tail
`t = max(0, p−9)` chars beyond 44. Free-`chk` superset intervals
per 190 §1: starts `α+iD`, `D=58^(52−p)/2^40`, width
`W′=(58^s+2^32−1)/2^40`, residue classes `R=2^max(0,p−12)`.
For `p≥10` the interval union is built from the truncated
scalar part instead (trailing unclaimed chars then fixed at 7,
width `58^7/2^40 ≈ 2^1.006`), and the claimed tail is a filter
applied by reconstructing the full WIF of each collision —
exactly the checksum `tools/verify.py` validates on decode.
`log2(58)=5.857981`. No extraction, candidate, or oracle contact.

## Evidence

### 1. The full placement table (exponents are log2)

`B` = interval count, `W` = scalars per interval, `M_s` =
truncated-superset measure searched, cost = 190 MITM
`1+½(log2 M_s + log2 R)` group ops (table `≈√(M_s/R)`).

| p | e | L_s | tail t | B | W | M_s | R | MITM cost | attainability |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 | 35 | 36 | 0 | −8.615 | 53.728 | 45.113 avg | 1 | 27.864 cond. | gate 0.255% |
| 1 | 36 | 36 | 0 | −2.757 | 47.870 | 45.113 avg | 1 | 24.935 cond. | gate 14.79% |
| 2 | 37 | 36 | 0 | 3.101 | 42.012 | 45.113 | 1 | 23.556 | **100%, proven** |
| 3 | 38 | 36 | 0 | 8.959 | 36.154 | 45.113 | 1 | 23.556 | **100%, proven** |
| 4 | 39 | 36 | 0 | 14.817 | 30.296 | 45.113 | 1 | 23.556 | **100%, proven** |
| 5 | 40 | 36 | 0 | 20.675 | 24.438 | 45.113 | 1 | 23.556 | **100%, proven** |
| 6 | 41 | 36 | 0 | 26.533 | 18.580 | 45.113 | 1 | 23.556 | **100%, proven** |
| 7 | 42 | 36 | 0 | 32.391 | 12.722 | 45.113 | 1 | 23.556 | **100%, proven** |
| 8 | 43 | 36 | 0 | 38.249 | 6.864 | 45.113 | 1 | 23.556 | **100%, proven** |
| 9 | 44 | 36 | 0 | 44.107 | 1.006 | 45.113 | 1 | 23.556 | **100%, proven** |
| 10 | 45 | 35 | 1 | 49.965 | 1.006 | 50.971 | 1 | 26.485 | gate ≈3.85% |
| 11 | 46 | 34 | 2 | 55.823 | 1.006 | 56.829 | 1 | 29.414 | gate ≈0.450% |
| 12 | 47 | 33 | 3 | 61.681 | 1.006 | 62.687 | 1 | 32.343 | gate ≈0.392% |
| 13 | 48 | 32 | 4 | 67.539 | 1.006 | 68.545 | 2 | 35.772 | gate ≈0.781% |
| 14 | 49 | 31 | 5 | 73.397 | 1.006 | 74.403 | 4 | 39.201 | gate ≈1.563% |
| 15 | 50 | 30 | 6 | 79.255 | 1.006 | 80.261 | 8 | 42.630 | gate ≈3.125% |
| 16 | 51 | 29 | 7 | 85.113 | 1.006 | 86.119 | 16 | 46.059 | gate ≈6.250% |

Consistency checks the verifier asserts: `B+W=M_s` at every row;
`M_s = 256−5.857981·L_s`; each step right multiplies `B` by 58
and (scalar zone) divides `W` by 58; `p=8/9` cost 23.556 and
`p=16` cost 46.059 reproduce 190's table; `p=0/1` conditional
costs reproduce 067 (single interval of width `W`, cost
`1+W/2`, paid only if the gate passes — the unconditional
average measure is still `2^45.113`, gate × conditional width).
Seat 173's suffix AP route (`2^41.556` at `p=16`, via 190 §3)
remains better than the generic truncated MITM there; keep it
for the pure suffix. Every other row is at or below the
programme's `2^45` run-cost line except `p=16` generic.

### 2. Middle placements p=2..9: attainability is a theorem, not an expectation

067 states every Base58-clean string is attainable at `p≥2,
e≤44`; the audit makes it constructive. The base range
`[C0+2^40, C0+n·2^40)` has length `>2^295`, more than twice the
aligned block size `58^(52−p)` for every `p≥2` (worst case
`p=2`: `2·58^50 = 2^293.899`), so it contains a full aligned
block, inside which every fragment value `r` occurs as a
sub-block. Within that sub-block, scalars whose base
`C0+k·2^40` lies in the sub-block shrunk by `2^32` at the top
match the fragment for **every** possible `chk`; the shrunk
width is `(58^s−2^32)/2^40 > 2` for all `s≥7` (minimum at
`s=7`: ≈2.004), so such a `k` exists. Hence no gate beyond
Base58-cleanliness — 190's lane premise is exact, and the
free-`chk` superset searched by the MITM is guaranteed to
contain true matches, not merely expected to. (Edge clipping
`k∈[1,n)` is absorbed by choosing the full block away from the
range ends; the length margin is `>2^1.1` blocks at `p=2` and
grows by 58× per step right.)

### 3. Checksum tail p=10..16: the dual gate 067 averaged away

For `p≥10` the full-fragment superset width collapses:
`W′=(58^(16−p)+2^32−1)/2^40 < 0.039`, while the starts remain
an exact AP within each of the `R` residue classes (190 §1).
Interval integer-count is therefore **constant within a class**
— for `p≤12` (`R=1`) either every one of the `≈2^B` intervals
contains a scalar or **none does**. A claimed tail fragment is
thus bimodal: superset-empty (no scalar can produce it, at any
checksum) with probability `≈1−R·W′` over random clean strings,
or superset-populated with conditional truncated measure
`≈2^(B−log2 R)` (e.g. `2^49.965` at `p=10`, `2^81.113` at
`p=16`), of which the true checksum filter then keeps
`≈2^45.113` on average. The gate fractions in the table are
`≈R·W′` (exact as a measure in fractional-part space;
near-uniform for random `r`), with a floor set by the checksum
range itself: once `58^s < 2^32` (`s≤5`, `p≥11`) `W′≈2^−8`
regardless of `s`, and only the growing `R` reopens the gate
toward the suffix. Char 45 (`p=10` tail) is the extreme case:
it is mostly scalar-determined (checksum contributes ≤11.3% of
a digit step, 067), so given the 35-char scalar part only
≈2 of its 58 values are attainable at all — it is a gate, not
a 1/58 filter. Chars 46–51 are pseudorandom in `k` and do act
as filter bits, but only on the gate-passing branch.

Two consequences. First, 067 §4's "expected matching scalars
are astronomically many" must not be quoted per-string: the
expectation `2^45.113` is an average over a distribution that
is mostly exactly zero. Second, the gate is **pre-checkable in
O(R) arithmetic**: compute `α` for the claimed fragment and
test whether any residue class interval
`[ceil(α+iD), ceil(α+iD+W′)−1]` is nonempty. Empty ⇒ the
placement is dead with certainty, no MITM, no oracle. Nonempty
⇒ run the truncated MITM at the table cost and filter tail
chars by full-WIF reconstruction (checksum + pubkey via
`tools/verify.py` semantics; x-only collisions must keep
parity/relation reporting per 190 §2 step 5). This is the exact
dual of the prefix two-char gate: cheap arithmetic first,
search only on pass — except the tail gate passes even more
rarely (≤6.25%) than `p=1` (14.79%), though more often than
the prefix (0.255%) at `p=14..16`.

### 4. What this changes and what it does not

- Placement ranking for a **true** 36-char fragment is nearly
  flat: `2^23.556` anywhere in `p=2..9`, rising by
  `≈2.929` bits per tail char to `2^46.059` at the suffix
  (173's route: `2^41.556`). "36 feasible only as prefix"
  (pre-190) and "suffix dead" (067) are both superseded.
- For a **claimed** fragment, the order of operations is:
  Base58-clean → attainability gate (chars 0–1 at `p=0`, first
  char at `p=1`, nothing at `p=2..9`, `O(R)` fractional-part
  test at `p=10..16`) → MITM at table cost → full-WIF filter.
  A gate failure is a certain kill of that placement, stronger
  than a search null and free.
- Nothing here manufactures a fragment: no extraction is known
  true, 20-char fragments remain infeasible (190), and a
  gate pass at any placement is not signal — expected pass
  rates above apply to controls equally. Only a MITM collision
  surviving the full-WIF/pubkey filter is decisive.

## Candidates checked

0. No extraction was generated, placed, gate-tested, or
oracle-checked; the verifier uses a synthetic scalar, synthetic
checksum, and synthetic fractional parts only.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

The fragment→interval arithmetic is consistent across 067 and
190 once 190's MITM pricing replaces union-BSGS, with one
correction to 067: checksum-tail placements `p=10..16` carry a
hard attainability gate (≈0.39%–6.25% pass), dual to the
prefix gate, arising because AP interval counts are constant
within residue classes while the superset width is `<0.039`.
Middle placements `p=2..9` are provably ungated. All 17
placements of a true 36-char fragment are searchable at
`≤2^46.059` ops; all claimed placements should be gate-tested
in `O(R)` arithmetic before any search is sized.

## Next step

Coordinator: (1) attach the `O(R)` tail-gate test to any future
fragment lane that declares `p≥10` (and quote gate fractions,
not average measure, for tail attainability); (2) interior
`p=2..9` lane proceeds as pre-registered in 190 §2 / seat 196
census — this audit removes no part of it and confirms its
no-gate premise constructively; (3) if a 36-char extract is
ever declared at `p=14..16`, gate-test first, then price by
the table (173 route at `p=16`).
