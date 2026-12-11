# Agent 074 — CI grey-map candidate set v1 (agent-066 A–D)

**Candidates checked in this seat: 0. Hits: 0. NOT SOLVED.**
Nothing was run locally (workspace law: CI is the judge). This seat writes
the pre-registered checker `tools/ci/check_074_greymap.py`; the counts below
are exact generation arithmetic, and the checked/hit counts are what CI is
expected to print. Grey digits: `10219675314392290314` (asserted in-script
against the O pairs of `data/grid.txt`).

## Design

Sources, all through the identical pipeline: grey **O** (the claim) and
controls **M**, **G**, **N** (agent 060 §7 controls; agent 066 A–D specs).
A source's digit sequence and anchors are its letter's 20 pairs in reading
order, derived from the grid in-script — no control sequence is hardcoded.
Lengths for every variant: **20 / 36 / 40 / 51 / 52**. Generation order is
deterministic: family A→D, source O,M,G,N, variant as listed, length
ascending. Candidate strings exist in memory only; the script prints
**only per-family/source counts and hit counts** — never a candidate
string, passphrase, scalar, or candidate hash.

### Families (agent 066 A–D, verbatim mechanisms)

- **A. Next-matching-digit scan** (6 variants/source): mode × take.
  Modes: continuous forward from pair 0 (digit sequence cycles, scan wraps
  the 525 pairs, pointer moves past each taken pair); restart-per-anchor
  (each pick seeks its digit forward, exclusive, from that pick's anchor,
  anchors cycling); continuous backward from the last pair (mirror).
  Take: letter, or pair (⌈L/2⌉ pairs, truncated to L). 3×2×5 = **30/source**.
- **B. Per-anchor skip-d-take-next** (10 variants/source): flat `+(d+1)`
  (skip d, take next), flat `+(d−1)` (count anchor as first; d=0 takes the
  pair before), row-wise `+(d+1)` strict (pick dropped if it would leave
  the anchor's 25-pair row) — each taking letter / digit / pair — plus
  char-level (skip d chars after the anchor digit, take next char, flat
  wrap). Bases are ≤20 picks (40 chars as pairs), tiled/truncated to each
  length (agent 060 length completion). 10×5 = **50/source**.
- **C. Take-d runs** (3 variants/source): per anchor in order, concatenate
  next d chars after the anchor pair / next d pairs after it / first d
  chars of its row (d=0 contributes nothing; flat wrap where applicable),
  then truncate/tile to length. 3×5 = **15/source**.
- **D. Bucket reading** (4 variants/source): pool = all 525 pairs /
  coloured (M,G,N,O) pairs only; bucket order = 0–9 ascending / source
  first-appearance order with unseen digits appended ascending (full pool
  always covered); letters only, first L. 4×5 = **20/source**.

### Stages (per generated string)

1. **Literal WIF** — only if length 51/52 *and* valid shape: Base58
   charset, prefix `K`/`L` (52) or `5` (51), and frame+checksum accepted
   by `tools/verify.py:wif_to_priv`. That scalar is checked.
2. **Else SHA256(passphrase) scalar** — brainwallet lane, passphrase = the
   string exactly as extracted (uppercase, no repair/case variants in v1).
3. **Additionally, scalar-from-digits where applicable** — only when the
   string is all digits: its decimal integer value as scalar. (In this
   set that is exactly B's three digit-take bases.) No digit-subsequence
   extraction from mixed strings — that would duplicate B-digit lanes
   under other family labels.

Scalars outside `1 ≤ k < n` are counted `invalid_scalar` and skipped
(expected 0). Checks are deduped globally by scalar value; a duplicate is
counted under the family/source that regenerated it, the check itself
under the first producer. Oracle: `verify.pubkey_compressed` vs the
published pubkey. Hard cap **20,000** deduped checks (agent 060 §7);
truncation, if ever reached, is printed, never silent. On a hit the script
stops, prints counts so far with `hits=1`, and exits 2 — the candidate is
reproduced privately from the deterministic generation order, never from
CI output.

## Expected counts (exact generation arithmetic; CI to confirm)

Per source: A 30 + B 50 + C 15 + D 20 = **115 strings**; ×4 sources =
**460 generated**. Digit-scalar lane: B digit-take 3 bases × 5 lengths =
15/source = **60**. Primary lane is 1 check per string (literal or hash),
so **520 scalar checks before dedupe** — far under the 20,000 cap,
`truncated=0` expected. Grey-only subset: 115 strings, 130 checks.

Expected dedupe: D's ascending-order variants are source-independent by
construction (2 pools × 5 lengths = 10 strings regenerated identically by
each of M, G, N after O) = **30 duplicates**, all in family D controls.
No other structural duplicates are known (lengths of one variant are
distinct strings; A/C/D length variants are nested prefixes and B's are
prefix/tiles of one base — distinct passphrases, but *not* independent
evidence; multiplicity accounting must treat the 5 lengths as one
mechanism, per agent 060 §5). Expected CI totals therefore:

```
total generated=460 literal_valid=0 hash=460 digit_scalar=60
      duplicates=30 invalid_scalar=0 checked=490 hits=0 truncated=0
```

`literal_valid=0` is an expectation, not a certainty: 184 strings are
length 51/52, but a valid frame+checksum at stage L is a ~2^-40 event per
string (agent 060 §4) and most extractions fail charset/prefix first. Any
`literal_valid ≥ 1` in CI is itself a decisive signal before the oracle
result. Likewise `checked` may differ from 490 only via an unanticipated
exact collision, an invalid scalar, or a hit stopping the run early —
each is printed in its own counter, so a deviation is self-explaining.

## Scope limits (v1, deliberate)

- Agent 066 E (nth-occurrence, cumulative alphabet skip) excluded — A–D
  first, as pre-registered; E only if A–D are null.
- No charset repair (`0/O→o`), case-folding, reversed digit order, or
  shuffled-grey control in v1: M/G/N are the controls; repairs are
  separate multiplicity-bearing variants for a v2 amendment if warranted.
- B's tiling to 36/51/52 and C/D truncation are length completions, not
  author-plausible continuations; a hit there would need the completion
  rule itself justified post-hoc. A's continuation to 52 is native
  (keep scanning), which is part of why A leads agent 066's ranking.
- The script is not wired into a CI workflow by this seat (no other
  edits); integrator adds the workflow step.

## Candidates checked / Hits

0 / 0 in this seat — design + checker only, not run locally. Puzzle
remains NOT SOLVED. CI run of `tools/ci/check_074_greymap.py` is expected
to check 490 deduped scalars (130 grey-source before dedupe) and print
per-family/source counts with `hits=0`, or stop with `hits=1` and exit 2.

## Next

Integrator: wire `python3 tools/ci/check_074_greymap.py` into CI, report
the printed counts verbatim (pass/fail/hit), and only then judge A–D
against the M/G/N control rows — a grey-only signal must beat its own
controls (agent 060 §7), and equal performance is generic, not a lead.
