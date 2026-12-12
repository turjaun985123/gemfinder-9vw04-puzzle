# Agent 415 — Residual nonce relations beyond the 414 list (affine box, capped, no expansion)

**Candidates checked: 0. Hits: 0. NOT SOLVED. Nothing run locally.**
Reading/writing only; CI is the judge. No candidate/key/fragment/
scalar printed anywhere, no author contact, no shared file edited,
no commit. Sources: agent-371 (batch 38, affine box), agent-414
(batch 42, same-k/neg-k re-assert), agent-328 S1, agent-410 §4.

## 0. Division of labour, exactly

- **414 list (2 relations):** same-k `k2 = k1` and neg-k
  `k2 = −k1`, re-asserted in closed form on the real fixtures
  (`tools/ci/check_414_s1.py`). Already closed on agent-268's
  differing `r` prefixes; 414 removes 371's degenerate-skip blind
  spot for these two and re-derives the verdict from the raw txs.
- **415 residual list:** everything else in 371's affine box, and
  nothing outside it:

  ```
  k2 = a·k1 + b  (mod n)
  a ∈ {−2, −1, 1, 2},  b ∈ [−1024, 1024],
  excluding (a, b) = (1, 0) and (−1, 0)   [the 414 pair]
  ```

  Count: 4 × 2,049 − 2 = **8,194 relations**. Hard cap: exactly
  8,194 asserted in CI (inside 371/328's inherited 10,000 cap, which
  is a ceiling, not headroom to spend).
- **No expansion.** No wider `a` set, no wider `b` range, no sparse
  offsets, ratios, product/square/key-offset/sighash-offset
  relations, no small/biased-nonce leg (that is 328's S3, separately
  gated on signature count). Any of those needs a new
  pre-registration with its own prior (328 kill criterion); this
  seat licenses none of them. A null here closes S1 related-nonce
  **as stated** — the box, minus the 414 pair already closed — and
  moves no weights (410 §4 ledger rule).

## 1. Test definition (CI only, counts only)

Fixture leg inherited from 371 unchanged: parse both archived spend
txs from `data/tx_spend_fixtures.json`, assert txid / single input /
witness pubkey = target / SIGHASH_ALL / prevout amount and
`r`-prefix match agent-268, recompute BIP143 `z`, ECDSA-verify each
signature against the target pubkey — match counts only, any failed
assert fails CI, never a silent skip. (Fixture file landed in the
working tree during this batch via sibling seats; contents not
inspected by this seat, and until the coordinator commits it and
wires the checker, CI still sees `FIXTURES_MISSING` — see 417. This
seat asserts no fixture fact beyond that.)

For each residual `(a, b)`: with `s_i = k_i⁻¹(z_i + r_i·d)`, the
relation gives `d·(r2/s2 − a·r1/s1) = a·z1/s1 + b − z2/s2 (mod n)`;
the implied scalar is checked only as `d·G == Q` against the target
pubkey, inside the checker. 371's implementation walks `d(b)·G` by
a fixed step point per `a`; the two excluded cells `(±1, 0)` are
simply not counted/tested in this leg (414 owns them), so the walk
and its counts must report `real_relations_tested 8194`, not 8,196.

**Degenerate cells are counted, never dropped.** If
`coef = r2/s2 − a·r1/s1 == 0` for some `a`, 371's walk skips that
`a` (414's blind-spot note). For the residual leg CI must report
`degenerate_a` and, per degenerate `a`, whether
`const0 + b == 0` for any `b` in range (`degenerate_unresolved`
count). Such a cell is neither a hit (it determines no scalar) nor
a tested miss: a closure claim from a null excludes unresolved
cells by name/count, and `degenerate_unresolved > 0` is reported to
the coordinator as counts only, not reinterpreted in-seat.
Expected value is 0; the rule exists so the count is honest either
way.

Output, counts only: signatures parsed, `r_equal`, relations
tested (8,194), `degenerate_a`, `degenerate_unresolved`, hits.
A hit prints `RELATION_HIT` and `hits 1` only — not `(a, b)`, not
any scalar (371 sealed-hit protocol: stop, report to owner in chat
only, recovery offline under owner's direction, never in CI, never
committed; 410 §2 rule 1 pre-empts synthesis).

## 2. Mandatory controls (always run, fixtures or not)

Synthetic hash-derived scalars/nonces in-script, never printed, not
puzzle candidates. Each control runs the full residual list
(8,194 relations); any failure fails CI.

| Control | Construction | Required |
|---|---|---|
| Planted residual | synthetic pair with `k2 = 2·k1 + 17` | hits ≥ 1 |
| Planted corner | synthetic pair with `k2 = −2·k1 − 1024` | hits ≥ 1 |
| Planted same-k (exclusion) | synthetic pair with `k2 = k1` | hits 0 on residual list |
| Planted neg-k (exclusion) | synthetic pair with `k2 = −k1` | hits 0 on residual list |
| Distinct nonces | unrelated `k1, k2`, same key | hits 0 |
| Shuffled sighash | planted-residual pair, `z1/z2` swapped | hits 0 |

The two exclusion controls are this seat's specific addition: they
prove the residual list really is the box minus the 414 pair, so a
414/415 double-count or an off-by-exclusion wiring error fails CI
instead of inflating the tested count. (Seat 416's broader negative
controls mirror this same surface; they complement, not replace,
the controls above.)

**Control total: 6 × 8,194 = 49,164 relations, hard cap 50,000.**
If fixtures are absent/uncommitted in CI: controls still run, CI
prints `FIXTURES_MISSING` + `NONCE_LEG_UNRUN=1`,
`real_relations_tested 0`, hits 0 — explicit unrun, not a null.

## 3. Verdict and kill criterion

- Candidates checked: **0**. Hits: **0**. NOT SOLVED.
- Residual list pre-registered: **8,194 relations** (371 affine box
  minus 414's same-k/neg-k), cap exact, no expansion licensed.
- Real relations run by this seat: **0** (CI-only law; fixture +
  wiring are the coordinator's leg, 417).
- Kill criterion: fixtures committed + checker wired + controls
  green + `degenerate_unresolved 0` + hits 0 ⇒ S1 reuse/
  related-nonce dead as stated across 414 (2) + 415 (8,194) =
  the full 8,196 box, with no cell double-counted. The box is not
  widened post hoc. Biased-nonce HNP (S3) is untouched by this
  null and remains separately gated.
- Next (coordinator only): commit fixture, wire the 414 + residual
  legs in CI exactly as listed, report counts / `RELATION_HIT`
  only, and the CI verdict the moment it is checked.
