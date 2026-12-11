# Agent 073 — CI implementation of agent-048 trivial-scalar list

**Candidates checked in this seat: 0. Hits: 0 (to date). NOT SOLVED.**
Implementation only; nothing was run locally (per seat orders). The
check itself is for CI.

## Deliverable

`tools/ci/check_073_trivial.py` — pure stdlib, implements Tier 1–3 of
`experiments/batch-05/agent-048.md` exactly as frozen there, using the
oracle in `tools/verify.py` (`pubkey_compressed` vs `TARGET_PUB`).

Pipeline, in order:

1. Generate every candidate definition, with a per-rule count assert
   against agent-048's bound (a drift in any rule fails loudly in CI
   instead of silently changing the list):
   - Tier 1: T1.1 amounts×multipliers 52, T1.2 dates×formats 120,
     T1.3 post moment 9, T1.4 token numbers 20, T1.5 grid numbers
     (+ digit-doubled) 36, T1.6 token/handle strings×encodings 32,
     T1.7 self-reference 6, T1.8 amount strings×encodings 24 → 299.
   - Tier 2: T2.1 small/negated 200, T2.2 powers 993, T2.3 repeated
     byte 255, T2.4 named byte patterns (+ byte-reversed) 32,
     T2.5 repdigits/sequences 182, T2.6 famous small 18,
     T2.7 Fibonacci/primes/prime-digit prefixes 214 → 1,894.
   - Tier 3: T3.1 constant decimal digits 56, T3.2 constant hex
     digits 4, T3.3 curve constants 7, T3.4 rational pi 10 → 77.
   - **Generated total by construction: 2,270** (299 + 1,894 + 77),
     matching agent-048's ~2,000–2,500 expectation.
2. Deduplicate; reject `k = 0` and `k >= n` (secp256k1 order, imported
   from `verify.py`). Known rejections by construction include the
   T1.4 `0`, T2.3 byte `0xff` repeated, T2.4 `00000000`/`ffffffff`
   fills, T3.3 `p` and `n`, and the T1.6 36-char mask string's
   left-padded leg if it lands `>= n`.
3. Cap: if the deduplicated valid count exceeds 5,000, the script
   prints the counts with `hits=0`, checks nothing, and exits 1 —
   stop and re-register, never trim ad hoc (agent-048). By the bound
   above (unique ≤ 2,270) this cannot trigger unless a rule drifts,
   which the per-rule asserts already catch.
4. A SHA-256 hash of the canonical (sorted, 64-hex) deduplicated
   candidate list is computed before checking, per agent-048's
   freeze requirement. It is not printed: this seat's output contract
   is counts only (below).
5. Each remaining scalar is compared against the exact compressed
   pubkey oracle. On a hit the script stops, prints a bare `HIT`
   line, and never prints or commits the hitting scalar/WIF
   (repo law).

Output is only:

```
generated=<definitions generated, before dedup/rejection>
unique=<deduplicated valid scalars actually checked>
hits=<0 or 1>
```

(plus the bare `HIT` line iff a candidate hits).

## Implementation choices where agent-048 left a reading open

- **T1.3 `0405` and `405`** are the same integer; both are generated
  (bound 9 holds) and deduplication collapses them.
- **T1.6 left-padding a >32-byte string** (the 36-char mask): taken
  as the integer of the full byte string, then subject to the usual
  `>= n` rejection. No truncation was invented for this leg; the
  repeated/truncated leg already covers truncation.
- **T1.7 witness program / HASH160**: for P2WPKH the witness program
  *is* HASH160(compressed pubkey), so those two legs coincide by
  definition. The script decodes the witness program from
  `TARGET_ADDR` itself (bech32, checksum asserted) and, when
  `hashlib` provides ripemd160, asserts it equals
  HASH160(`TARGET_PUB` bytes); otherwise it uses the witness program
  for both legs. Both legs are generated; dedup collapses them.
  Right-padded = witness program followed by 12 zero bytes.
- **T2.4 byte-reversed form**: reversal of the full repeated/
  truncated 32-byte value.
- **T3.1/T3.2 constants** are generated inside the job at 120-digit
  `Decimal` precision (agent-048 note), not embedded as digit
  strings: pi by Machin's formula, e/phi/sqrt(2)/sqrt(3)/ln(2) by
  `Decimal` primitives, Euler–Mascheroni gamma by Euler–Maclaurin
  (`H_1000 − ln 1000 − 1/2000 + Σ B_{2k}/(2k·1000^{2k})`, B2..B30,
  first omitted term ~1e-85), Catalan by Euler–Maclaurin tail of
  `Σ [1/(4m+1)² − 1/(4m+3)²]` from m = 1000 (first omitted term
  < 1e-85). Each constant is prefix-asserted against its known first
  21 significant digits, so a precision/algorithm error fails the CI
  job instead of silently checking wrong digits. T3.1 takes the
  first L *significant* decimal digits by truncation (leading zero
  dropped for constants < 1); T3.2 extracts 64 hex digits after the
  point from the same `Decimal` values.
- No candidate, encoding, date, amount, or constant was added beyond
  agent-048's frozen list.

## Status / next

- Not run locally, not committed (per seat orders). CI verdict
  pending: whoever wires/pushes this should run
  `python tools/ci/check_073_trivial.py` in CI and record
  `generated` / `unique` / `hits` here. Expected: `generated=2270`,
  `unique` somewhat below that after dedup/rejection, `hits=0`
  (agent-048's survival argument).
- If `hits=0`, agent-048's H1 (literally trivial scalar) is closed
  with evidence; do not expand "obvious" post hoc.
