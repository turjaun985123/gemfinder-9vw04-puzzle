# Agent 157 — Mirror + skip cipher, plus match-count scan

Status: NOT SOLVED. Candidates checked: 0 (CI pending). Hits: 0.
Script: `tools/ci/check_157_mirror.py` (written, not run locally —
workspace law: GitHub Actions CI is the only judge). Sources read:
`README.md`, `PUZZLE.md`, `HINTS.md`, `agents/ROSTER2.md` batch 16
(seats 151–160; this seat: "Mirror + skip cipher: fixed N on
mirrored sequences, pre-registered N set"), `data/grid.txt`,
`tools/ci/harness.py`, `experiments/batch-13/agent-130.md`
(scan-coverage map), `tools/ci/check_121_scan.py` (E2 mask-frame
convention), `tools/ci/check_124_scan.py` (post-pool definition).
Programme state at write time: 150/200 seats, hits 0.

## 1. Hypothesis

Two author hints compose: mirror (2025-01-04 "sometimes you just
need to look in the mirror"; 2026-12-11 mirror cartoon with the
grid identical on both faces) and skip cipher (2026-03-01 "Every
Nth character has something to say there could be a fixed interval
skip cipher hidden in the sequence"). Family 1 tests fixed-N
every-Nth extraction over mirrored sequences. The 2026-12-11 grey
hint (grey digits `10219675314392290314` are "a map. They tell you
which characters to take, and in what order") is tested by family
2, the match-count scan agent 130 ranked the strongest untested
scan cell (§2.4, §3 item 1): "for each grey number, find that many
of that digit, take the letter." Neither seat 074 (first match)
nor seat 124 (skip pool elements) is this rule.

## 2. Family 1 — mirror + skip (pre-registered)

Mirrored sequences (10). Pair grid `P[r][c]`, r 0..20, c 0..24:

| Op | Sequence | Reading |
|---|---|---|
| `row_rev` | `P[r][24-c]` | left-right mirror |
| `col_rev` | `P[20-r][c]` | top-bottom mirror |
| `both_rev` | `P[20-r][24-c]` | 180° turn; equals reversed 525-pair sequence (stated degeneracy) |

Units per op: letters (525), pairs (525 units, letter+digit),
digits (525) → 9 sequences; plus `post_rev`, the 267-char alnum
post pool (check_109/check_124 definition) reversed → 10 total.
Forward (unmirrored) sequences are deliberately excluded: forward
skip extraction is seat 124's territory and is not regenerated.

Fixed N, two tiers, frozen before any run:

- **Tier A: N = 2..12, every offset 0..N-1** (77 combos).
  Exhaustive offset where a by-eye skip is plausible and where
  the length closures live: 525/10 ≈ 52 (WIF), 525/15 = 35 ≈ 36
  (mask), 525/26 ≈ 20 (mask middle).
- **Tier B: N = 13..52, offsets {0, N-1} only** (80 combos): the
  two canonical readings, "take the 1st, then every Nth" and
  "take the Nth, 2Nth, …". Other Tier-B offsets are declared out
  of scope for this seat; a null here does not close them and a
  follow-up must pre-register them, not shop them.

Extract: units at indices offset, offset+N, offset+2N, …, enough
units for 52 chars (52 units; 26 pair-units), joined, truncated
to 52. Take lengths **20/36/51/52** are prefixes of that extract.

Wrap vs no-wrap: where `offset+(needed-1)*N < sequence length`
the two forms are character-identical, so the extract is offered
once and the (extract, length) cell counted `nowrap_full`; where
no-wrap would run short, only the wrap form (indices mod sequence
length) is offered and the cell counted `wrap_needed`. No
duplicate offers and no short extracts; the census is printed so
the wrap axis is accounted, not silently collapsed.

Extracts: 10 × (77 + 80) = **1,570**. This family has no digit
source, so it has no M/G/N/shuffled control; controls belong to
family 2, per the seat brief.

## 3. Family 2 — match-count scan (named sub-family)

Rule: for each source digit `d` in order (cycling), scan the pair
pool counting pairs whose digit equals `d`; take the **d-th** such
pair. Variants pre-registered as a full cross-product, 24 per
source:

| Axis | Values |
|---|---|
| Direction | forward pool / mirrored pool (`both_rev` pair order) |
| State | continuous pointer (start index 0, move past pick, wrap) / restart (rescan from index 0 per pick) |
| Zero rule (`d=0`) | first match / tenth match / no pick (digit skipped, cycling continues until take length reached) |
| Take unit | letter / pair |

Digit-take is excluded by construction: it returns the source
digit itself and carries no information. Take lengths 20/36/51/52
chars as prefixes of the 52-char extract (52 letter picks, or 26
pair picks truncated to 52). Counting wraps around the pool, so a
d-th match always exists (each source digit occurs in the pool at
least at its own anchor pair); `0`, the missing `8`, and repeated
digits are ordinary, per agent 066/130 constraints. Restart with a
repeated digit re-picks the same pair — a stated degeneracy the
harness counts as duplicates, not signal.

Sources (5), identical pipeline, counts separate, never merged:
real grey (O digits), `control_M`, `control_G`, `control_N` (that
letter's pair digits, reading order), `control_shuffled`
(`random.Random(20261211).shuffle` of the grey digit list, the
batches 11–12 convention). Extracts: 5 × 24 = **120**.

Overlap audit: forward first-match scanning (seat 074 family A,
seat 121) is not regenerated — match-count picks differ from
first-match picks whenever any source digit exceeds 1, which
holds for all five sources. This is new coverage on agent 130's
map, not a renamed cell.

## 4. Lanes and counts

Identity transform only (lowercase / 0-repair transforms are out
of scope for this seat — a stated limit, given the token's
lowercase `v`,`w`). Per extract:

- **E1** sha256(extract) at lengths 20/36/51/52 — 4 offers.
- **E2** sha256(mask frame) once, at length 20: head6 + `9vw04` +
  middle20 + `9vw04` = 36 chars (check_121 convention). At
  lengths 36/51/52 the frame is identical (same first 20 chars),
  so re-offering would be pure duplicates; declared, not hidden.
- **E3** sha256(sha256(extract)) at lengths 20/36/51/52 — 4 offers.
- **Literal-WIF gate** at lengths 51/52: gate-failed counted,
  never oracle-checked; gate-passed offered via the harness `wif`
  lane.

| Family | Extracts | Encoding offers | Literal gate evals |
|---|---:|---:|---:|
| `mirror_skip` | 1,570 | 14,130 | 3,140 |
| `mc_real` | 24 | 216 | 48 |
| `mc_control_M` | 24 | 216 | 48 |
| `mc_control_G` | 24 | 216 | 48 |
| `mc_control_N` | 24 | 216 | 48 |
| `mc_control_shuffled` | 24 | 216 | 48 |
| **Total** | **1,690** | **15,210** | **3,380** |

Cap: harness hard cap **20,000** oracle checks. Even in the
impossible worst case where every literal gate passed, total
offers would be 15,210 + 3,380 = 18,590 ≤ 20,000, so
**truncated = 0 by construction**; no priority truncation is
needed and none is applied. Duplicates (identical scalars across
extracts/lanes) are counted by the harness and reduce `checked`
below offers; that is accounting, not signal. All counts above
are asserted in the script; generation order is deterministic
(family, sequence, tier/N/offset or direction/state/zero/take,
length, lane), so a hit is reproducible privately from counters
alone. Output is counts/hits only; no candidate, scalar, or key
is ever printed. On a hit the harness prints counters then a bare
`HIT` and returns 2 — stop, report to the owner in chat only,
never commit a key.

## 5. Reading rules (fixed before CI)

1. A hit counts only if oracle-verified in CI (compressed pubkey
   and P2WPKH address, via the harness parity confirmation).
2. Family 2 separation: real-vs-control comparison is meaningful
   only on a hit or a literal-gate pass; a uniform null across
   real and controls closes match-count as specified here (both
   directions, both states, all three zero rules, letter/pair
   take, E1/E2/E3 + literal) and nothing beyond it.
3. A family-1 null closes Tier-A exhaustive-offset and Tier-B
   canonical-offset mirror+skip under identity transform only.
   It does not close Tier-B non-canonical offsets, transformed
   (lowercase/0-repair) extracts, or char-level (1,050-char)
   mirrored sequences, none of which this seat claims.
4. Literal-gate passes without an oracle hit are expected noise
   at this volume and are not evidence for any mechanism.

## Candidates checked

0. Script written and pre-registered; not run locally. Expected
15,210 encoding offers plus any literal-gate passes, cap 20,000,
truncated 0, in CI.

## Hits

0. Puzzle remains NOT SOLVED (150/200 seats, cumulative hits 0;
this seat's CI verdict pending coordinator integration).

## Next

1. Coordinator: integrate `check_157_mirror.py` into the batch-16
   CI run; report per-family generated/invalid/duplicates/
   truncated/checked/hits plus the nowrap/wrap census and
   literal-gate counts, exactly as printed.
2. If null: record mirror+skip (as bounded in §5.3) and
   match-count (as bounded in §5.2) as closed cells for the
   batch-16 mirror synthesis (seat 160) and agent 130's ranked
   list; next scan cells are seek-order and pool-restricted
   next-matching (130 §3 items 2–3), not re-runs of this seat.
3. If HIT: stop; owner-only report in chat; no key in repo or CI
   output, per programme law.
