# Agent 201 — MITM core solver design + synthetic proof

**Candidates checked: 0 real. Hits: 0. NOT SOLVED** (200 agents ran
before Round 3, hits 0). Script: `tools/ci/check_201_mitm.py`, pure
stdlib, synthetic only, cap 20,000 synthetic checks, counts/hits only,
not run locally — CI is the judge and will count the checks.
Sources: ROSTER3 batch 21, seat 190 (rectangle split), seat 196
(union sizing, prerequisites), seat 199 §2 (RELATION_HIT spec),
`tools/verify.py`, `tools/ci/harness.py`.

## Hypothesis

Seat 190's correction is implementable as a single core solver: for a
known 36-char WIF fragment at placement `p ∈ {2,…,9}`, the matching
scalars (free-checksum superset) form a rectangle
`{a + i·D + j : i < B, j < W}` with `D = 58^(52−p)/2^40` an exact
integer (`p ≤ 12`, so residue factor `R = 1` at every production
placement), measure `M = B·W ≈ 2^45.113`. Splitting **both** `i` and
`j` gives a meet-in-the-middle whose baby table is shared across all
`F` clean fragments at one placement and whose giant side costs
`≈ F·M/m` for baby budget `m`. With `m = 2^24`: giant
`≈ F·2^21.113` per placement, `F·2^24.113` over 8 placements
(seat 196 §3) — provided the baby table is the two-dimensional
rectangle side below, not a contiguous offset table (a contiguous
`[0, m)` baby table with `W ≪ m` would force `B ≈ 2^38` giant steps
at `p=8`; that is the pre-190 pricing error in implementation form).

## Method — core solver design (owner-PC, compiled; CI proves logic)

**Inputs.** `F` Base58-clean 36-char fragments regenerated privately
from seat 196's census configs (never printed/committed), placements
`p = 2..9`, target pubkey point `P`. Per placement, per fragment:
`a, D, B, W` from seat 190 §1 exact rational arithmetic
(`alpha`, `D`, `width` as fractions; `i` range = intervals meeting
`[1, n)`; first/last partial intervals included whole, filtered
later). Seat 205 audits this arithmetic; the script implements it.

**Split.** Choose `v = min(W, m)`, `u = floor(m/v)` (so `u·v ≤ m` at
every placement: `p=2` has `W ≈ 2^42, B ≈ 2^3.1` → `u=1`, baby is
contiguous offsets, giant chunks `j`; `p=8` has `W ≈ 116` →
`u ≈ 2^17.1`, baby spans interval index; `p=9` has `W ≈ 2` →
`u = 2^23`). Write `i = i0 + u·i1`, `j = j0 + v·j1`.

**Baby table (per placement, shared over fragments).** Entries
`(i0·D + j0)·G` for `i0 < u`, `j0 < v`, keyed x-only, value = packed
baby index (`i0·v + j0`). `D` and `(u, v)` depend on `p`, so the
table is rebuilt per placement (8 builds of `2^24`, `2^27` total
entries — negligible beside the giant side; this refines seat 196's
"one build reused across placements"). One table resident at a time.
Storage/lookup structure and memory pricing are seat 203's; the core
requires only: x-only key (128-bit truncated x is enough — false
collisions are filtered, see below), baby index recoverable, and
duplicate x values retained as a list, never overwritten.

**Giant side (per fragment).** Points
`Q = P − (a + u·i1·D + v·j1)·G` over all `(i1, j1)` blocks,
enumerated incrementally (constant step `−v·G` within a row,
`−u·D·G` between rows; seat 204 owns the engine). Each `Q` is one
x-only table lookup. Compiled implementation should batch-invert
affine x coordinates (Montgomery trick); the Python proof inverts
per point at reduced size only.

**Collision handling — nothing discarded.** An x-collision means
`Q = ±(i0·D + j0)·G`. Both reconstructions are tested:
`k_plus = a + (i0+u·i1)·D + (j0+v·j1)` (in-rectangle, bounds-checked
against `B, W` and `1 ≤ k < n`) and `k_minus = a + u·i1·D + v·j1 −
(i0·D + j0)` (sign-flipped/relation candidate). Each is verified by
full pubkey equality, then the full-WIF filter: recovered scalar's
WIF checksum round-trips and its substring at `p` equals the fragment
(this kills free-checksum superset matches, wrap-mod-`n` matches,
truncated-x false collisions, and partial-interval overflow). A
verified candidate is a solve regardless of which sign produced it;
reporting follows the seat-199/202 protocol (bare `HIT` /
`RELATION_HIT`, exit 2, no candidate material in any log). The
harness parity hole (seats 179/199) must be fixed by seat 202 before
any real run — this design assumes it, it does not substitute for it.

**What the core does not do.** No fragment generation (seat 196
census), no checkpoint/resume or hit protocol (seat 209), no
performance claims (seat 207), no negative control (seat 208 — a
wrong fragment must return null; the union leg's decoys are a
partial preview, not that proof), no end-to-end planted-fragment
run at production shape (seat 206). Controls are not searched
(seat 190 §2).

## Evidence — synthetic proof script (CI will count)

`check_201_mitm.py` implements the exact core above (geometry, shared
baby table, incremental giant steps, both-sign reconstruction,
full-WIF filter) on synthetic planted fragments only, three legs:

- **A, full-range:** `L=40, p=5` (same equations, longer fragment =
  smaller measure `M ≈ 2^21.68`, `B ≈ 2^20.675`, `W ∈ {2,3}`),
  `u=2048, v=3` → baby 6,144, giant ≈819. Full `i` range, no window.
- **B, windowed 36-char:** `L=36, p=8`, 8,192-interval window around
  the planted interval (`W ≈ 116`), `u=64, v=29` splits both
  dimensions → baby 1,856, giant ≤640. Proves the production shape;
  explicitly **not** a full-range closure.
- **C, union:** `L=41, p=4`, full range, 1 planted + 3 decoy
  fragments, one shared baby table (`u=256, v=3` → baby 768,
  giant ≈113/fragment). Asserts exact recovery of the planted
  scalar and no verified candidate from decoys.
- **Pricing asserts:** for `p=2..9`, `R=1`, `log2 M = 256−36·log2 58`,
  split `u·v ≤ 2^24` feasible, giant exponent `≈ log2 M − 24`
  (asserted in-script, not printed; counts-only output).

Each leg asserts recovered set = {planted scalar} exactly, WIF
checksum round-trip, and fragment-substring filter. The only
real-target contact is a guard: a synthetic target equalling the
real pubkey would print bare `HIT` and exit 2 — by construction it
cannot (synthetic scalars are hash-derived labels, and the guard
fires before any searching). No candidate, fragment, scalar, or key
is printed; output is per-leg baby/giant/collision/verification
counts plus total. Estimated total ≈11k synthetic checks, under the
20,000 cap, which the script asserts. **Unverified until CI runs
it** — written and syntax-checked by reading only, per workspace law.

## Candidates checked / Hits

Real candidates checked: **0**. Synthetic checks: **CI will count**
(cap 20,000, asserted in-script). Hits: **0**.

## Verdict

Core design is complete and internally consistent with seats
190/196: two-dimensional baby table shared per placement, giant
`F·2^24.113` over 8 placements at `m=2^24`, both-sign collision
handling, full-WIF filter. It is **not yet proven** — proof is the
CI run of `check_201_mitm.py` (synthetic legs A–C), and production
readiness additionally gates on seat 202 (RELATION_HIT fix),
203/204 (baby/giant engines at scale), 206 (end-to-end), 208
(negative control), 209 (checkpoint/hit protocol), and seat 196's
measured `F`. No real fragment was tested here; nothing about the
puzzle's solvability changes in this seat.

## Next step

Coordinator: wire `check_201_mitm.py` into batch-21 CI and report
per-leg counts + verdict verbatim. Seats 203/204 build on the
split/table contract above; seat 210 issues the readiness verdict
and exact owner-PC command spec only after 202/206/208 close.
