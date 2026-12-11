# Agent 151 — Mirrored grid readings as pool/order for the grey map

Status: NOT SOLVED. Candidates checked: 0 local, pending CI.
Hits: 0. Script: `tools/ci/check_151_mirror.py` (CI-only, not run
locally; counts/hits only, no candidate ever printed).

## Hypothesis

The mirror hints — "sometimes you just need to look in the mirror"
(2025-01-04) and the 2026-12-11 image showing the grid over both
faces of a mirror cartoon, with grey numbers as "a map. They tell
you which characters to take, and in what order" — may mean the
grey map is applied to a *mirrored reading* of the grid rather than
the reading order every batch 11–14 enumeration used. The three
non-identity pair-level flips of the 21×25 pair grid are the
candidate readings:

- `rows_rev`: row order reversed, within-row pair order unchanged
  (mirror across the horizontal axis);
- `cols_rev`: within-row pair order reversed, row order unchanged
  (mirror across the vertical axis);
- `both180`: both flips (180° rotation; the flat pair list
  reversed).

Pair-level flips preserve the letter+digit pair structure. A
char-level mirror (each row string reversed, digits before letters)
is a different claim and is excluded here; it belongs with seats
153/154. Identity reading is excluded as already covered (cursor
batches 11–12, scan seats 074/121/123). The identical-faces detail
of the 2026-12-11 image arguably points at identity rather than a
flip — seat 154 owns that analysis; this seat closes the flip
cells either way, so the verdict does not depend on resolving it.

## Method (pre-registered exact variant grid)

Fixed in the script docstring before any run:

| Axis | Values |
|---|---|
| Reading | `rows_rev`, `cols_rev`, `both180` (3) |
| Map order | `listed` (source digits in original reading order: grey `10219675314392290314`) or `traversal` (source digits re-read in the mirrored reading's order — the map as seen in the mirror) (2) |
| Semantics | cursor-advance and scan-next-matching (below) |
| Transform | T1 identity, T2 lowercase, T3 lowercase + `0->o`, T4 `O->0` then swapcase (4) |
| Extract mirror | M0 as-is, M1 reversed (2) |
| Encoding | E1 `sha256(extract)`, E2 `sha256(first6 + 9vw04 + first20 + 9vw04)`, E3 `sha256d(extract)` (3) |
| Literal lane | only 52-char shaped strings passing the harness Base58/shape/checksum gate (no 51-char extract exists in this grid); gate failures counted, not oracle-checked |
| Sources | real grey O, plus controls M, G, N and shuffled grey (`random.Random(20261211)`, shuffled copy of the corresponding listed/traversal grey sequence), identical pipeline, counts separate |

Semantics, canonical forms only:

- **Cursor-advance** (ROSTER2 batches 11–12): pool = the mirrored
  reading's 525 letters or 525 pairs, base 0 or 1; cursor starts at
  pool index 0, advances by value+base modulo 525 per digit value,
  takes the pool element. Extracts 20 chars (letters) / 40 (pairs).
- **Scan-next-matching** (batch 13 / seat 121): continuous forward
  scan in the mirrored reading order, pointer at pair 0, wrap
  modulo 525, pointer moves past each match, digit sequence
  cycles. Take letter at 20 and 52 picks; take pair at 20 and 26
  picks (40/52 chars) — the natural 20-pick length and the
  literal-52 continuation, nothing else.

Deliberately excluded axes: digit-stream pool / digit take (cannot
carry token letters, transforms degenerate), pair granularity and
sorted map order (the author stressed which characters *and in
what order*; the 20 digits are the map), restart-per-anchor scan
(seats 074/122 partition), other scan lengths, transposes and
diagonals (seat 153's dihedral partition — 153 should dedupe the
three flip readings' cells against this seat rather than recount
them).

### Overlap audit (excluded, counted, never offered)

- **X1** — `both180` letter scan, map `listed` (any source) or map
  `traversal` (real/M/G/N, where traversal digits are exactly the
  reversed listed digits) is seat 122's continuous-backward scan
  (CB / CB-RD): E1/E3 at 20/52 picks and E2 at 20 picks under
  T1/T2/T4 × M0/M1 plus the literal gate already ran. T3 strings
  equal T2 on letter extracts and E2-at-52 M0 repeats the
  E2-at-20 M0 frame, so those scalars are excluded too; only
  E2 at 52 picks, M1 is new. Shuffled `traversal` is offered in
  full: shuffle-of-reversed-grey ≠ reverse-of-shuffled-grey, so it
  is not seat 122's CB-RD shuffled cell.
- **X2** — real, `cols_rev`, letter scan, map `listed` is seat
  092's per-row-mirror traversal: at 20 picks E1/E3 of T1/M0,
  T2/M0, T1/M1 (and T3/M0, same string as T2/M0), at 52 picks E1
  of the same plus the T1/M0 literal gate, already ran and are
  excluded. Controls, traversal map, pair take, E2 and the
  remaining transforms in that reading are new. Seat 092's
  frame36 lane used its own 24 leading-six sources, not
  first-6-of-extract, so E2 is not excluded; a coincidental head
  match would make that one scalar a repeat the counts cannot
  distinguish.
- **X3** — `both180` pair scan, map `listed`, real/M/G/N: seat
  074's continuous-backward pair take at lengths 40/52 is this
  cell's 20/26 picks under T1/M0/E1 plus the literal gate;
  excluded.
- Seat 129's mirror starts (backward scan from mirrored anchor
  positions) differ in traversal, start and direction from every
  cell here. Cursor-advance over a mirrored pool has no prior
  coverage: batches 11–12 reversed extracts, never pools.

### Accounting (asserted in-script, per family)

48 extracts (3 readings × 2 map orders × (4 cursor + 4 scan)),
384 shaped strings, 1,152 encoding offers and 96 literal gate
evaluations before exclusions. After X1–X3:

| Family | Encoding offers | Literal gate evals |
|---|---|---|
| real | 1,050 | 78 |
| control_M / G / N | 1,062 each | 79 each |
| control_shuffled | 1,108 | 88 |
| **Total** | **5,344** | **403** |

Only gate passes become literal offers, so total offers ≤ 5,747,
under the 20,000 cap (harness-enforced); truncated = 0 by
arithmetic (checked ≤ offers < cap). In-run degeneracies (T3 = T2
on letter extracts; E2/M0 depends only on the first 20 chars) are
counted by the harness as duplicates, not signal.

## Evidence

Prior mirror-adjacent cells are all null, which sets a low prior:
seat 092's per-row-mirror (`cols_rev`) letter scan for grey alone,
seat 122's backward scan (= `both180` letter scan, both digit
orders), seat 074's backward pair take, and seat 129's mirror
starts. What has never run is the uniform grid: `rows_rev` in any
semantics, cursor-advance over any mirrored pool, pair take and
controls under `cols_rev`, and the traversal-order map (digits
re-read in the mirror) under any reading. Batches 11–14 closed
the identity-reading grey-map/scan/mask space (150/200, hits 0);
this seat is the mirror-reading counterpart at the same canonical
semantics, so a null here is comparable to those nulls rather
than a weaker test. Controls run the identical pipeline, so any
future separation claim has its baseline in the same run; the
only success criterion is an oracle-verified hit (harness exit 2,
bare `HIT`, no key printed or committed).

## Checked

0 locally (workspace law: CI is the judge; no local builds, tests
or grinds). Pending CI: 5,344 encoding offers + ≤403 literal
offers across real and controls, exact per-family counts asserted
in the script so an accounting drift turns CI red instead of
silently changing the grid.

## Hits

0. Puzzle remains NOT SOLVED pending the CI verdict.

## Verdict

Pre-CI: the mirrored-reading hypothesis is precisely stated and
fully enumerated at canonical semantics, with prior mirror cells
(092/122/074) excluded rather than recounted. If CI is null, the
closed claim is exactly this grid — three pair-level flips ×
listed/traversal map × cursor-advance (letters/pairs pools, base
0/1) and continuous next-matching scan (letter/pair take, 20-pick
and 52-char lengths) × T1–T4 × extract mirror × E1–E3 + literal
gate, real and controls. A null does **not** close: char-level
mirroring, transposes/diagonals (153), mirror doubling of picks
(152), the identical-faces identity reading (154), restart scan
or sorted/pair-granularity map variants under a flipped reading.
If CI reports a hit, stop and report without the key, per law.

## Next

1. Coordinator: wire `check_151_mirror.py` into CI with the rest
   of batch 16, one push; report the verdict and the
   generated/duplicates/truncated/checked/hits counters per
   family against the table above (truncated must be 0).
2. Seat 153 (dihedral D4): dedupe the three flip readings against
   this grid; spend its offers on transposes/diagonals and any
   axis excluded here that it chooses to claim explicitly.
3. Seat 160 (mirror synthesis): read this seat's null (or hit)
   alongside 152–159; do not upgrade a null here into "mirror is
   dead" beyond the scoped claim in the verdict.
