# Agent 094 — CI grind harness (`tools/ci/harness.py`)

Status: implemented, **not run locally** (CI-only law), no workflow
edit, no commit by this seat. Hits 0 programme-wide; this seat checks
no candidates itself — it is the reusable machinery seats 092/093 (and
any later grind) plug their generators into.

## Why

Batch-08's ten seats each re-derived the same machinery by hand:
Jacobian EC (075/077/079), affine oracle calls (071–074/078), dedupe,
caps, counters. That duplication already cost one red CI run: seat
079's mixed-addition `Z3` carried an extra factor of `z`, caught only
by its self-test. One harness = one EC implementation, one self-test,
one output discipline, reviewed once.

## What the harness provides

- **Jacobian EC** (a=0): `jac_double`, general `jac_add`, mixed
  `jac_add_g` (correct `Z3 = 2·Z1·H`), MSB `jac_mul_g`. Checking is
  x-only against the target, cross-multiplied (`X == TARGET_X·Z²`),
  so **no modular inversion per candidate**. An x-match also fires
  for the negated key, so a match is confirmed once against
  `tools/verify.py` parity before it counts — the affine oracle is
  called at most once in practice, not per candidate.
- **Self-test before any candidate**: multiplication vs oracle for
  k ∈ {1,2,3,5,0x12345,N−2,N−1}, general add, add-inverse → infinity,
  incremental-vs-multiply for k=1..50, and −G having G's x with
  flipped y. Prints `self_test=ok` only. A formula slip turns CI red
  with 0 candidates checked, exactly as 079's did.
- **Dedupe + hard cap**: one global seen-set across families;
  `cap` (default 20,000, the batch-08 convention) bounds total EC
  checks. Duplicates/invalid scalars don't consume cap; offers past
  the cap count as `truncated` and are *not* added to the seen-set,
  so truncation is never under-reported by repeats.
- **Counts/hits-only reporting**: per-family
  `generated/invalid/duplicates/truncated/checked/hits`, then a total
  line with `cap`, `elapsed_s`, `checks_per_s`. Nothing else prints.
  Candidate strings, passphrases, scalars, hashes and WIFs never
  print, and never enter an exception/assertion message (oracle WIF
  errors are swallowed whole — `verify.b58decode` names the bad
  character, so its message must not propagate).
- **Hit protocol**: generation stops immediately, counters so far
  print, then a bare line `HIT` (no family, no candidate), exit **2**.
  Exhaustion exits 0. Generator bugs/assertions propagate (red CI),
  never disguised as hit or pass. The candidate is reproduced
  privately from deterministic generation order + printed counters.
- **String lanes** (`derive`/`check_string`): `sha256`, `sha256d`,
  `sha1`, `md5`, `utf8be`, `utf8le`, `decimal`, `hex`, and `wif`
  (shape-gated literal WIF: length/prefix/Base58 before checksum, so
  junk costs no EC work). A lane that doesn't apply isn't counted.
- **Range scan** (`scan_range`): contiguous `[lo,hi]` by incremental
  mixed addition — one point-add per step instead of a full
  multiplication. `dedupe=False` is available only for ranges the
  caller guarantees disjoint, to avoid storing millions of ints;
  counters and cap still apply.

## How 092/093 plug in

Each seat writes one thin script; all checking/printing is the
harness's. Generators must be deterministic (insertion-ordered
families, no set/dict iteration over candidates) and pre-register
their family names and cap in their agent note.

```python
"""Seat 09X: <family>. Counts/hits only; see harness.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import Harness

def family_a(h):
    for s in generate_a():                    # deterministic, in-memory
        h.check_string(s, "a", lanes=("wif", "sha256"))

def family_b(h):
    h.check_scalars(generate_b_scalars(), "b")

if __name__ == "__main__":
    sys.exit(Harness(cap=20000).run({"a": family_a, "b": family_b}))
```

Rules for plug-in seats: never `print` from generator code; never put
a candidate in an assert message; raise the cap only with a stated
reason (range scans are the legitimate case); a shuffled/control side
is just another family name, sharing dedupe and cap unless the seat
deliberately runs a second `Harness`. The integrator adds one workflow
step per seat (`python tools/ci/check_09X_*.py`); this seat does not
edit the workflow. Exit 2 in CI = stop the programme line, reproduce
privately, report to owner — never commit the candidate.

## Throughput: what batch-08 actually measured

Batch-08 CI (runs 48821741868 + 48824235205) checked **259,274**
oracle candidates (+5,320 shuffled control +14,869 HASH160 relations),
hits 0, in a sweep the README records as **~12 minutes** — long enough
that its steps were removed from the push workflow afterwards.
**Per-seat timings were not recorded** (079's header: "CI prints no
timings"), so no honest per-seat rate exists; the harness's
`elapsed_s`/`checks_per_s` line exists to fix that from now on. What
can be stated from counts + method:

| Method | Seats | Checks |
|---|---|---|
| Affine oracle (~384 inversions/key) | 071,072,073,074,078 | 15,513 |
| Jacobian multiply (~256 doubles + ~128 adds/key) | 075,077,079-hash | 43,761 (+5,320 control) |
| Incremental add (1 mixed add/step) | 079 range | 200,000 |
| HASH160 relations (no EC) | 080 | 14,869 |

Aggregate bound: 279,463 total checks inside ~720 s wall (including
setup, the 076 simulation, and generation) ⇒ **≥ ~390 checks/s**
blended — a floor, not a rate, and a misleading one: 72% of checks
were the cheapest kind (incremental). Op-count ratios (estimates,
unverified until harness timings land in CI): one Jacobian multiply
≈ 384 point ops vs 1 for an incremental step, so range steps are
roughly **300× cheaper** than arbitrary-scalar checks; one affine
oracle call does ~384 modular inversions (each a full `pow(·,P−2,P)`)
vs zero for the harness, making affine seats plausibly the wall-time
dominants despite only 15,513 checks. First harness CI run replaces
these estimates with measured `checks_per_s` per seat.

## Scaling limits

- **Arbitrary scalars**: pure-Python Jacobian multiply is the wall.
  The 20,000 cap is sized so one seat stays a small fraction of a
  ~12-minute sweep. Order 10⁵ multiplies/seat is CI-feasible but
  must be justified per family; order 10⁶+ wants a native library
  (libsecp256k1/coincurve) or fixed-base precomputation (windowed
  multiples of G — a possible harness upgrade, deliberately not
  added now: more code, more self-test surface, no current family
  needs it).
- **Ranges**: incremental scan is ~300× cheaper per check, so
  10⁶–10⁷ contiguous scalars is the realistic CI envelope — bounded
  by dedupe memory if `dedupe=True` (~100 bytes/scalar in a Python
  set of ints ⇒ ~100 MB at 10⁶, ~1 GB at 10⁷: use `dedupe=False`
  for guaranteed-disjoint ranges) and by the cap the seat sets.
- **Generation** can dominate EC for string families (hashing,
  formatting); counters separate `generated` from `checked` so a
  generation-bound seat is visible in its own report line.
- **Parallelism**: none in-process. Shard by family or index parity
  across CI matrix jobs if ever needed; each shard prints its own
  counters, a hit in any shard is still bare `HIT` + exit 2, and
  counts merge by addition. Dedupe is per-shard then — cross-shard
  duplicates would double-count `checked`, so shard on a partition
  of the candidate space, not on overlapping generators.
- **Hard limit**: this harness grinds *bounded, pre-registered
  constructions*. It is not a brute-force tool for the 2²⁵⁶ space
  and no cap increase makes it one; if a family needs >10⁷ checks,
  the construction hypothesis is wrong, not the budget.
