# Agent 166 — Rainbow table as lookup/index table (grey digits into grid-as-table)

Status: NOT SOLVED. Candidates checked: 0 at write time (CI pending).
Hits: 0. Script: `tools/ci/check_166_rainbow.py` (CI only, no local
run per workspace law). Context at write time: 160/200 seats, hits 0;
grey digits `10219675314392290314`; grid 21 rows × 25 pair-cols
(50 char-cols) = 525 pairs. Roster: `agents/ROSTER2.md` batch 17,
agent 166 — "Rainbow table as lookup of grey digits in grid (index
table reading)".

## Reading of the hint

"Rainbow table" taken literally as a **table**: the grid is an
indexable array and each grey digit is a key/index into it — "they
tell you which characters to take, and in what order" (2026-12-11)
with the taking done by direct lookup. No hash and no reduction
function on extracts (seat 161's partition), no cursor state
(batches 11–12), no scan/seek state (seats 074/121–123): every pick
is determined by the digit `d = d[i]`, its position `i` (0..19), its
anchor (the source letter's pair position), or the next digit
`next = d[(i+1) mod 20]`. Every system makes exactly 20 picks, so
length closes at 20 (letter/digit/char take) or 40 (pair take)
without tiling or truncation.

## Pre-registered coordinate systems (exact; bases and wrap stated)

Pair-target systems (30; each yields letter-20, pair-40, digit-20):

| Group | Systems |
|---|---|
| Digit = row / column, positional second axis | `GRID[d][i]`; `GRID[(d-1) mod 21][i]` (base-1, 0 wraps); `GRID[i][d]`; `GRID[i][(d-1) mod 25]` |
| Digit = row / column, anchor second axis | `GRID[d][anchor_col]`; base-1 row variant; `GRID[anchor_row][d]`; base-1 col variant |
| Digit pairs as coordinates (sliding) | `GRID[d][next]`, `GRID[next][d]`, and both base-1 forms `[(d-1) mod 21][(next-1) mod 25]` / swapped — 20 cyclic coords |
| Digit-th occurrence tables | `OccD[d][k]` for k = `i mod len`, `next mod len`, `d` (0-based d-th), `(d-1) mod len` (1-based d-th, 0 wraps to last), `prev mod len`, `(prev+1) mod len` (prev = earlier occurrences of d in the source), and from the table end `-1-(i mod len)`; `OccL[L][k]` for L = alphabet[d] and L = cycle[d], k = `i`/`next mod len`; `OccL[source_letter][d]`; first/last occurrence of digit d |
| Rainbow chain lookup | Digit-keyed first/last-occurrence table; looked-up pair's digit is the next key; 2 and 3 hops; final pair is the pick (4 systems) |

`OccD[x]` = pairs with digit x in reading order; `OccL[L]` = pairs
with letter L in reading order.

Char-target systems (6; one 20-char extract each; char table
21 × 50): `CHAR[d][i]`, `CHAR[i][d]`, sliding `CHAR[d][next]` /
`CHAR[next][d]`, and both base-1 forms (row mod 21, char-col mod 50).

**Transposes are declared degenerate, asserted in code, and never
double-offered.** Pair-table transpose T (25×21): T row=d, col=i is
`GRID[i][d]` (the digit=column system); T row=i, col=d is
`GRID[d][i]`; T coordinate (a,b) is the swapped sliding coordinate.
Char-table transpose swaps the char systems likewise;
occurrence-table transpose `[k][d]` at k=i is `occ_digit_by_i`. A
transpose therefore adds zero new extracts beyond the swapped-axis
systems, which are offered once each. Offering transposes as extra
families would inflate counts with duplicates dressed as coverage.

Excluded: whole-row / whole-column reads (row d or column d copied
whole) — no length closure at 20 picks without an invented
truncation.

## Overlap with spent cells (declared, excluded where identical)

- **Cursor-advance (batches 11–12, 960-combination cube):**
  cumulative `cursor += v+base mod 525`. No system here has
  cumulative state; mechanism-disjoint. Coincidental extract
  equality with a spent cursor extract cannot be detected from
  counts and is not claimed either way; dedupe is within-run only
  (harness scalar dedupe).
- **Chunk-absolute (seat 128):** 10 non-overlapping two-digit
  chunks as absolute pair index, (a,b)/(b,a) char or pair-col
  coordinate (base-0/base-1), divmod and mod-rescue forms, and
  offset-from-anchor — all excluded, including chunk coordinates
  into the transposed table (= seat 128's (b,a) form). This seat's
  coordinates are **sliding**: 20 cyclic (d[i], d[i+1]) coords.
  Even positions reuse chunk coordinate values, but the extract
  sequence and length (20 picks vs 10 chunks) differ.
- **Next-matching scan (074/121–123):** seek state excluded.
  `occ_digit_by_d0/d1` is the table form of agent 130's ranked
  remaining cell "take the d-th match" (restart-from-start
  occurrence count, no pointer between picks); offered here once,
  it closes that cell under the lanes below.
- **Seat 161 (same batch):** reduction-function chains H→R on
  extracts are theirs; this seat's chains hop only through grid
  pairs keyed by digit, no hashing inside the chain.

## Lanes, controls, accounting

Per extract: transforms T1 identity, T2 lowercase, T3 lowercase +
0→o, T4 O→0 then swapcase; mirror M0 as-is / M1 reversed (batches
11–12 canonical, for comparability); encodings **E1** sha256(shaped),
**E2** sha256(mask-frame first6 + `9vw04` + first20 + `9vw04`,
36 chars, no tiling — every extract ≥ 20 chars), **E3**
sha256(sha256(shaped)). Literal-WIF lane never applies (extracts
20/40 chars; gate evaluations 0 by construction).

Controls through the identical pipeline, counts separate, never
merged: **M / G / N** (that letter's 20 digits and its own anchors)
and **shuffled grey** (`random.Random(20261211)` shuffle of the grey
digits, keeping grey anchors/source letter, seat-128 convention).

Accounting, asserted in code before any check counts as valid:
per source 30×3 + 6 = **96 extracts**, ×8 shaped = 768, ×3
encodings = **2,304 offers**; five sources = 480 extracts,
**11,880 offers ≤ cap 20,000** (harness-enforced, real + controls),
so **truncated must be 0** by arithmetic. Known in-run degeneracies
counted as duplicates, not signal: T3 = T2 on letter-only extracts;
E2 depends only on the first 20 chars. Output is counts/hits only;
on a hit the harness prints counters then a bare `HIT` (exit 2),
reproducible privately from the deterministic order documented in
the script header. No candidate string is printed anywhere.

## Candidates checked / Hits

0 / 0 at write time. CI verdict pending; nothing here is evidence
until CI reports. Expected CI shape if null: checked ≤ 11,880
(duplicates/invalid subtracted by harness counters), truncated 0,
hits 0, exit 0.

## Verdict (pre-registration)

The lookup-table reading is now enumerable without ambiguity:
digit-as-row, digit-as-column, sliding digit-pair coordinates,
digit/letter occurrence tables, and digit-keyed chain hops, with
bases and wrap frozen above and transposes proven (in code, by
assertion) to be the swapped-axis systems rather than new cells.
Its author-plausibility is middling — a printed grid used as a
lookup table fits "which characters to take, and in what order"
and the repeated rainbow-table hints, but the positional second
axis (col = i) is an apparatus choice a human would need stated,
while the occurrence-table and anchor-axis forms need no extra
axis invention. Whatever CI returns, the null (if null) closes
direct-index lookup under E1/E2/E3 and should not be re-spent
under transpose or chunk-coordinate relabelling.

## Next

1. Coordinator: run `tools/ci/check_166_rainbow.py` in batch-17 CI;
   record generated/invalid/duplicates/truncated/checked/hits per
   family (real vs M/G/N/shuffled separately) and the CI verdict.
2. If hits 0: mark lookup-table reading closed under these lanes in
   the batch-17 synthesis (seat 170); do not re-offer transposes.
3. If a bare `HIT` prints: stop, reproduce privately from the
   documented order + counters, report to the owner in chat only —
   never commit a found key/WIF.
