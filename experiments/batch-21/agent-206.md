# Agent 206 — Synthetic end-to-end planted-fragment recovery at reduced size (MITM pipeline proof)

**Status: NOT SOLVED. Candidates oracle-checked against the real
target: 0. Hits: 0.** Every recovery in this seat is a planted
synthetic scalar derived from a public label inside the script;
recovering it is a pipeline proof, **not a real hit**, and is
labelled `recovered_synthetic` / `hits=0` in every output line.
Script: `tools/ci/check_206_e2e.py`, cap 20,000 synthetic checks,
counts only — no planted key, fragment, candidate, WIF or pubkey
is printed — not run locally, CI is the judge, coordinator wires
it. Sources read: agent 190 (fragmentation-tax correction, §2
step 5 solver proof), agent 196 (§4 prerequisite 1), and
`tools/ci/harness.py` (Jacobian EC, x-only match, parity hole
seat 179 named).

## What this seat proves, and what it does not

Agent 190's reopened lane needs a solver that, given a declared
36-char extract as an interior WIF fragment plus the target
pubkey, searches the fragment's interval union by splitting both
the interval index and the in-interval offset. `check_190_adv.py`
proved that algebra on integers. This seat proves the **whole
pipeline end to end at reduced size**: plant a synthetic scalar,
build its WIF-like Base58Check string, extract an interior
fragment, hand the solver only the fragment value, its placement
and the synthetic target point, and recover the planted scalar
through EC point MITM — including the residue-class geometry,
the x-only baby table, both sign reconstructions per x-collision
(seat-179 relation branch), and the true-checksum fragment
filter. A negative control and a constructed relation leg are
part of the proof, not decoration.

It does **not** prove: anything about the real key or any real
extract (no real fragment, candidate or target contact); the
union over `F > 1` extracts or 8 placements (one fragment, one
placement per leg); compiled-solver performance or baby-table
memory at real size (Python Jacobian arithmetic here, ~10³–10⁴
entries per leg vs the real `2^22.556`-entry table, agent 190);
or the seat-179 harness fix itself (this solver implements
relation reporting locally; `harness.py` as read still discards
x-matches without parity).

## 1. Reduced parameters and scaling

Reduced WIF-like encoding mirrors the real compressed-WIF layout
`0x80 ‖ k ‖ 0x01 ‖ chk`, `X = C0 + k·2^shift + chk`, with scalar
256→80 bits (10 bytes) and checksum 32→8 bits (first byte of the
double-SHA256 of the body), so `shift = 16`, `chk < 256`, and
`X` is always exactly 18 Base58 chars. Fragment length `L = 10`
at placements `p = 3` and `p = 4`.

| Quantity | Real lane (190) | Reduced legs here |
|---|---:|---:|
| Scalar bits / WIF chars | 256 / 52 | 80 / 18 |
| Fragment `L` @ `p` | 36 @ 8 | 10 @ 3, 10 @ 4 |
| Trailing chars `s` | 8 | 5, 4 |
| Residue classes `R = 2^max(0,shift−(L+s))` | 1 | 2, 4 |
| Union measure `M ≈ 2^(bits − L·log2 58)` | `2^45.113` | `2^21.42` |
| Intervals `B` × width `W` | `2^38.249 × ~117` | ~280 × ~10,015; ~16,300 × ~173 |
| MITM entries (baby + giant) | `~2^23.556` | ~3.7k (p=3), ~4.5k (p=4) |

The reduced legs deliberately run at `R = 2` and `R = 4` —
harder than the real `p = 8` case (`R = 1`) — so the
residue-class rectangle decomposition is exercised, not assumed.
Brute force over the reduced union would be ~2.8M scalars per
leg; the MITM legs examine ~4k table/giant entries each, which
is the square-root behaviour agent 190 priced, at CI scale.
Four solver runs (p=3, p=4, negative, relation) plus geometry
assertions total roughly 15–16k counted checks, inside the
20,000 cap; the script asserts the cap as it counts and prints
the exact total.

A fifth leg ties the reduced model to real constants without
searching at real size: a planted synthetic 256-bit scalar is
encoded as a real 52-char compressed WIF (round-tripped through
`verify.wif_to_priv`, pubkey parity vs the harness), its 36-char
fragment at `p = 8` is extracted, and the script asserts `R = 1`,
integral step `D`, constant interval width across neighbours,
and the planted scalar inside its own free-checksum superset
interval.

## 2. Pipeline stages, as implemented

1. **Plant (separate from solver).** Scalar derived from a
   public label in the script — zero secrecy, by design. The
   solver function receives only `(fragment value, placement,
   target point)`; labels and planted scalars never enter it.
2. **Geometry.** From the fragment value alone: `α`, step
   `D = 58^(L+s)/2^shift`, width, residue classes
   `R = D.denominator`, per-class exact-AP starts
   `a_c + i'·(R·D)` and constant interval width (agent 190 §1
   formulas, generalised in `shift`/`chk_range`). Edge
   intervals enter the same rectangle; out-of-range candidates
   are counted as `invalid`, never silently dropped.
3. **Baby table.** `(i0·R·D + j0)·G` for `i0 < u`, `j0 < v`
   (`u ≈ sqrt(B/R)`, `v ≈ sqrt(W)`), built incrementally with
   harness Jacobian adds, keyed by affine x only, shared across
   residue classes (relative offsets; class base `a_c` enters
   on the giant side). The infinity entry (`i0 = j0 = 0`) is
   keyed explicitly.
4. **Giant side.** Per class, `Q = P_target − (a_c + i1·u·R·D +
   j1·v)·G`, incremental in both indices, x-lookup per step.
5. **Collision handling (seat 179).** Every x-collision is
   reconstructed **both ways**, `a_c + offset ± baby_scalar`.
   The exact-sign reconstruction must match the target pubkey
   exactly (asserted); the other sign must not. A negated-branch
   recovery is counted as `relation_recovered`, never discarded
   for parity.
6. **Filters, in the right order.** Pubkey-exact match is
   decisive and is **not gated** by the fragment filter — a
   relation recovery whose own WIF fragment differs is still a
   solve in the real lane. The true-checksum fragment filter
   (rebuild the candidate's own WIF-like string with its real
   checksum byte, compare the fragment) is counted as
   `fragment_pass_exact` / `fragment_fail_exact`: it is the
   substantive check against the free-checksum superset, and
   for a genuinely planted fragment it must pass. (The checksum
   byte itself is consistent by construction; the filter's
   content is fragment-on-true-checksum vs fragment-on-some-free
   -checksum.)

## 3. Legs and pre-registered reading

Fixed before any CI count exists:

- **reduced_p3 / reduced_p4:** exactly one distinct recovered
  scalar, equal to the planted scalar (asserted in memory,
  never printed), `collisions ≥ 1`,
  `fragment_pass_exact ≥ 1`. Anything else is a pipeline bug;
  labels are not to be retuned post hoc to make it pass.
- **negative_p3:** same p=3 fragment, unrelated synthetic
  target whose true fragment differs (asserted precondition):
  recovered count must be **0**. This is the control that the
  solver is searching the fragment's union, not merely
  returning something pubkey-shaped.
- **relation_p3:** synthetic target constructed as
  `a_c + offset − 1` for a chosen giant tuple, so the collision
  arrives on the negated branch (`Q = −G` against baby `G`):
  exactly that scalar recovered, `relation_recovered ≥ 1`.
  This exercises the exact reporting hole seat 179 flagged,
  inside the MITM rather than in a range scan.
- **real_geometry:** geometry assertions only,
  `recovered_synthetic=0`.
- Every line prints `hits=0`; the total line prints
  `synthetic_recovery_is_not_real_hit=1`. A green CI run means
  "pipeline proven at reduced size", nothing more. A red run
  means the owner-PC solver design in agent 190 §2 / agent 196
  §4 is **not yet proven** and must not be run on real extracts
  until the failing stage is fixed and this seat is green.

## Candidates checked / Hits

Real candidates oracle-checked: **0**. Synthetic checks: counted
by the script under the 20,000 cap (baby entries + giant steps +
candidate evaluations + geometry assertions; harness self-test
excluded), exact total printed by CI. Hits: **0** — synthetic
recoveries are labelled as such and are not hits.

## Next step

Coordinator: wire `check_206_e2e.py` into batch-21 CI and report
the per-leg count lines and verdict verbatim. On green, agent
196 §4 prerequisite 1 is satisfied at reduced size; the
remaining gates before any owner-PC union run are unchanged:
the measured `F` from the seat-196 census, the seat-179
`RELATION_HIT` fix in `harness.py` and in the compiled solver,
and a synthetic union self-test at the measured `F` scale
(agent 096 P6) in the compiled solver itself. On red, fix the
pipeline stage the assertion names; do not run the real lane.
