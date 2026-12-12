# Seat 416 — Negative controls for 414–415: shuffled/unrelated spends

**Candidates checked: 0. Hits: 0. NOT SOLVED. CI-pending** (no local
execution; reading/writing only). Synthetic data only, counts only, no
real fixture/signature/candidate read or constructed, no scalar
printed, no author contact, no shared file edited, no commit.
Deliverables: `tools/ci/check_416_controls.py`, this file.

## What this seat controls

Seats 414–415 run the S1 surface from agent-328 / seat 371 on the real
spend fixtures: 414 = same-k / k₂ = −k₁ (both visible as r₁ = r₂),
415 = residual affine box k₂ = a·k₁ + b, a ∈ {−2,−1,1,2},
b ∈ [−1024, 1024] (8,196 relations per pair, cap 10,000). This seat
mirrors that exact surface on synthetic spends and requires every
shuffled/unrelated pairing to return null — so a future 414/415 null
is attributable to the real spends, not to a checker that fires (or
never fires) on anything.

## Negative controls (24 pairs = 8 categories × 3 replicates)

All hash-derived in-script, deterministic, never printed. Each pair
runs the full 8,196-relation box: 196,704 negative relations total,
all asserted null; any hit fails CI.

| Category | Construction | r₁=r₂ expected |
|---|---|---|
| same_key_unrelated_nonces | one key, unrelated k₁/k₂ | no |
| unrelated_keys | two keys, verified vs first key | no |
| shuffled_pool_pairing | spend 0 re-paired with spend 2 of a 4-spend pool (cross-key pairing no key produced) | no |
| shuffled_sighash_planted | planted same-k pair, z₁/z₂ swapped | yes (by construction) |
| shuffled_components | r/s components crossed between spends | no |
| shuffled_spend_order | unrelated pair, spend order swapped | no |
| unrelated_sighash | planted same-k pair, z₂ replaced by unrelated z | yes (by construction) |
| cross_key_shuffled_sighash | two keys, sighashes swapped, vs first key | no |

The two "yes" rows are deliberate: r-equality alone (414's leg) cannot
distinguish a genuine same-k pair from a same-k pair fed the wrong
sighash — the affine leg with correct z assignment is what must null,
and it is asserted to. The other 18 negative pairs assert r₁ ≠ r₂, so
414's leg is also shown not to fire on unrelated/shuffled spends.

## Positive controls (5 pairs, non-vacuity)

Planted same-k, k₂ = −k₁, a=2/b=17, a=−2/b=−1024 (box corner),
a=1/b=1024 (box edge): each asserted to hit ≥ 1 (40,980 relations).
Without these, an always-null checker would pass the negative leg
while proving nothing about 414/415. Positive-control hits are
synthetic algebra checks, not puzzle hits.

Totals asserted in-script: 29 control pairs, 237,684 control
relations, negative relation hits 0, negative r-equal 6 (the two
planted categories × 3), positive r-equal 2. Output is per-category
counts plus `CONTROLS_416_PASS=1` and `candidates 0 hits 0`.

## Interpretation rules (pre-registered)

- **All green in CI:** the 414/415 checker surface is calibrated —
  fires on planted relations incl. box corners, nulls on
  shuffled/unrelated spends. A subsequent real-fixture null then
  closes S1 as stated (328 kill criterion); a real hit follows the
  sealed-hit protocol, never widened post hoc.
- **Any negative control fires:** checker/wiring bug. It is not a
  puzzle relation, must not be reported as one, and 414/415 results
  are void until the checker is fixed and this seat re-runs green.
- **Any positive control misses:** checker is vacuous/broken; same
  consequence — 414/415 nulls carry no weight.
- This seat validates checker behaviour only. It says nothing about
  the real spends (no fixture read) and moves no weights (K 6.4 /
  P 5.5 / N 88.1 unchanged).

## Coordinator wiring (exact)

Workflow currently has no `tools/ci/` step. Add:

```yaml
      - name: Seat 416 controls
        run: python tools/ci/check_416_controls.py
```

Pure stdlib, no dependency, no network. Expected CI output: 8 negative
+ 5 positive category lines, `negative_relation_hits 0`,
`CONTROLS_416_PASS=1`, `candidates 0 hits 0`. Until that run exists
this seat is **CI-pending**, not passed.

## Counts

- Candidates checked: 0
- Hits: 0
- Negative control pairs encoded: 24 (196,704 relations, asserted null)
- Positive control pairs encoded: 5 (40,980 relations, asserted firing)
- Real signatures/fixtures read: 0
- Runs authorised by this seat: 0 (CI run is the coordinator's wiring)
