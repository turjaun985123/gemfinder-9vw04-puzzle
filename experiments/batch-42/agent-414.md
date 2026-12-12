# Seat 414 — S1 same-k / k2=-k1 re-assert design on real fixtures

Batch 42. Extends `tools/ci/check_371_nonce.py` (agent-371 leg B,
agent-328 S1) with `tools/ci/check_414_s1.py`. CI-only; not run
locally; no commit by this seat. Counts only; a hit prints
`RELATION_HIT` + hit count, never a scalar.

## Verdict up front

Candidates 0, hits 0 — and, as of this seat, the real-fixture leg is
**unrun**: `data/tx_spend_fixtures.json` is absent (`data/` holds only
`grid.txt` and `puzzle.json`, verified by listing). The named path is
therefore the `FIXTURES_MISSING` path: controls run in CI, real
relations tested 0, `S1_REASSERT_UNRUN=1`, exit 0. This seat adds a
design + checker, not a new empirical result on the spends.

## What is already closed, and what this re-asserts

- agent-268 recorded r prefixes `d546904c` (spend1) vs `d410ce84`
  (spend2): r1 != r2. Both same-k (k2 = k1) and neg-k (k2 = -k1)
  force x(k2·G) = x(k1·G), hence r1 == r2. On the prefix record
  alone, both relations are already closed.
- 371's affine box (a ∈ {-2,-1,1,2}, b ∈ [-1024,1024], 8,196
  relations) contains both relations as (a=±1, b=0), but its walk
  **skips an `a` entirely when coef = r2/s2 − a·r1/s1 == 0**
  (counted `degenerate_a`). If coef == 0 and const0 + b == 0 at
  b = 0, the true scalar satisfies the relation equation yet is
  never point-tested. That is the one blind spot this seat closes.
- 414 solves each relation in closed form from the 2×2 system
  s_i = k_i⁻¹(z_i + r_i·d) (mod N), unconditionally:
  - same-k: d = (s2·z1 − s1·z2) / (s1·r2 − s2·r1)
  - neg-k:  d = −(s2·z1 + s1·z2) / (s1·r2 + s2·r1)
  Each implied scalar is compared only as d·G == target pubkey,
  inside the function; a zero denominator is counted `degenerate`,
  never silently dropped. The formulas run whether or not r1 == r2,
  so the test does not assume the prefix verdict it re-asserts.
- No new search space: these 2 relations are a subset of 371's box.
  The value is (a) no degenerate skip, (b) verdict re-derived from
  the archived raw txs rather than the prefix record.

## Fixture path (inherited from 371, unchanged)

`data/tx_spend_fixtures.json`, schema in 371's docstring; coordinator
fetches raw txs outside CI (CI is offline). When present, 414 reuses
371's `load_fixture()` per spend, which asserts: txid matches the
agent-268 pair, prevout amount, single input, P2WPKH witness with
the target pubkey, SIGHASH_ALL DER signature, r prefix matches 268,
BIP143 sighash recomputed, ECDSA signature verifies. Any failed
assert fails CI — never a silent skip. Then: `r_equal` count,
2 real relations tested, `degenerate` count, hit ⇒ `RELATION_HIT`.

## Controls (always run, incl. FIXTURES_MISSING)

Synthetic hash-derived scalars (371's `_synth_scalar` /
`sign_synthetic`), never printed, not puzzle candidates; 8 control
relations total:

| control | construction | required |
|---|---|---|
| planted same-k | k2 = k1, two z | exactly 1 of 2 hits |
| planted neg-k | k2 = −k1, two z | exactly 1 of 2 hits |
| distinct nonces | unrelated k1, k2 | 0 hits |
| shuffled sighash | planted same-k, z1/z2 swapped | 0 hits |

"Exactly 1" also cross-checks that the same-k form does not fire on
a neg-k pair and vice versa.

## Expected CI output today (fixtures absent)

```
control_planted_same_k relations 2 hits 1 degenerate 0
control_planted_neg_k relations 2 hits 1 degenerate 0
control_distinct_nonces relations 2 hits 0 degenerate 0
control_shuffled_sighash relations 2 hits 0 degenerate 0
control_relations_tested 8
FIXTURES_MISSING
S1_REASSERT_UNRUN=1
real_signatures_parsed 0 real_relations_tested 0
candidates 0 hits 0
```

Unverified until CI runs it (no local run per law). Once the
coordinator archives the fixtures, the same checker flips to
`S1_REASSERT_RUN=1` with `real_relations_tested 2`; expected
`r_equal 0`, hits 0, per the 268 prefixes — anything else is either
a fixture-integrity failure (CI red via 371's asserts) or a
`RELATION_HIT` for the coordinator, scalar never printed.

## Files

- `tools/ci/check_414_s1.py` — checker (imports 371 by path).
- `experiments/batch-42/agent-414.md` — this note.

Candidates 0, hits 0.
