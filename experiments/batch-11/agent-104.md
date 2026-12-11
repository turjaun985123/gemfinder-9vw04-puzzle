# Agent 104 — Round 2 grey-map cross-product: grid-letters / base 1 / pair

**Candidates checked locally: 0. Hits: 0 pending CI. Verdict:
inconclusive pending CI. NOT SOLVED.** Nothing was run locally
(workspace law: CI is the judge); no commit, no shared-file edits.
Script: `tools/ci/check_104_cross.py` — harness
(`tools/ci/harness.py`, cap 20,000), families `real` / `control_M` /
`control_G` / `control_N` / `control_shuffled`, counts/hits only;
candidate strings, scalars and keys are never printed. Semantics are
the canonical ones in `agents/ROSTER2.md` (batches 11–12
pre-registration), exactly as coded; this seat covers one cell of the
960-combination partition, exactly once.

## Hypothesis

Author, 2026-12-11: "Those grey numbers aren't shift instructions —
they're a map. They tell you which characters to take, and in what
order." This seat's cell: pool=grid-letters(525), base=1,
granularity=pair — the grey digits `10219675314392290314` (asserted
in-script against the O pairs of `data/grid.txt`) chunked as
10,21,96,75,31,43,92,29,03,14, each value advancing a cursor through
the 525 pair-letters (reading order). The M/G/N coloured-pair digits
and a fixed-seed shuffled-grey sequence run the identical pipeline as
controls, reported separately and never merged into candidate totals:
a grey-only signal must beat its own controls; equal performance is
generic.

## Method / enumeration (exact, as coded)

**Selection:** cursor starts at pool index 0; for each value `v`,
advance cursor by `v+base` (base=1) modulo 525, take the pool letter
at the cursor. Extracted string: 10 letters. All 48 combinations
(order 2 × mirror 2 × transform 4 × encoding 3), generated in that
deterministic nesting order per family:

- **order:** take (chunk values as listed) | sort (values stably
  sorted ascending before selection).
- **mirror:** M0 extracted as-is | M1 extracted reversed.
- **transform:** T1 identity; T2 lowercase; T3 lowercase + `0→o`;
  T4 swapcase + `O→0` (coded as `O→0` first, then swapcase, so the
  replacement is not undone by casing). Mirror and transform commute
  for T1–T4, so their relative order cannot change any string.
- **encoding:** E1 `sha256(extract)`; E2 `sha256(mask-frame)` where
  the frame is first 6 of extract tiled + `9vw04` + extract
  tiled/truncated to 20 + `9vw04` (36 chars); E3
  `sha256(sha256(extract))` double-hash.
- **literal-WIF lane:** offered whenever an extracted/transformed
  string is 51/52 chars (harness shape/checksum gate; gate-failed
  strings are not oracle-checked). Every extract in this slice is
  10 chars, so the lane is implemented but expected to offer
  0 scalars and report 0 gate-eligible strings.

**Controls, identical pipeline:** `control_M` / `control_G` /
`control_N` use that letter's 20 pair-digits derived from the grid
in-script (never hardcoded), chunked in pairs like grey;
`control_shuffled` is the 20 grey digits shuffled once with
`random.Random(20261211)`, then chunked in pairs like every source.
Generation order: family (`real`, M, G, N, shuffled), then order,
mirror, transform, encoding — a hit is reproduced privately from the
printed counters, never from CI output, and a hitting key is never
committed or printed.

## Candidates checked

0 locally. Expected in CI: **48 real combinations** (plus literal
lane, expected 0) and 48 per control family = **240 generated**
scalar offers, `truncated=0` (cap 20,000 is a bug guard, not a
target). Structural duplicates are expected and counted by the
harness, not hidden: the pool is letters only, so no extract contains
`0` and **T3 = T2 exactly** — 12 duplicate offers per family
(order 2 × mirror 2 × encoding 3), 60 in total, leaving
`checked ≤ 180` overall and ≤ 36 within `real` before any further
coincidence (e.g. a palindromic extract collapsing M0/M1, or a
control regenerating a real scalar). `invalid` expected 0 (a sha256 /
double-sha256 scalar ≥ curve order is a ~2^-128-class event).
Exact duplicates/checked/hits pending CI. The 48 combinations are
not independent evidence — they are transforms/encodings of two
10-letter extracts (take/sort), multiplicity per agent 060.

## Hits

0 pending CI. No hit is claimed, and no null is claimed either: this
seat has checked nothing until CI runs the script.

## Verdict (pre-registered interpretation)

**Inconclusive pending CI.** If CI returns `hits=0`: this exact cell
— grid-letters pool, base 1, pair granularity, canonical
order/mirror/transform/encoding semantics — is closed, and nothing
wider; the other 19 cells of the partition and the grey-map claim
itself remain open until their seats report. If CI returns a hit in
`real`: stop, report that a hit exists without the key, reproduce
privately from the deterministic generation order, verify against the
published pubkey with `tools/verify.py`, and wait — never commit or
print the hitting WIF/privkey. A hit in a control family is handled
the same way operationally, but read as evidence the pipeline is
generic rather than grey-specific, pending the coordinator's ruling.
A deviation from the expected counts above is self-explaining via the
harness counters (invalid / duplicates / truncated each printed).

## Next

Coordinator: wire `python3 tools/ci/check_104_cross.py` into CI with
the rest of batch 11 (one push per batch), report the printed
per-family counts and CI verdict verbatim, and judge this cell
against its M/G/N/shuffled control rows before merging it into the
960-combination census.
