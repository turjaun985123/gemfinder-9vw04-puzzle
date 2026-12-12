# Agent 223 — Source-sequence variants (agent-195 cell 3)

**Status: NOT SOLVED. Candidates oracle-checked: 0. Hits: 0**
(script written, not run locally — CI is the judge, coordinator
wires it). Script: `tools/ci/check_223_grey.py`, hard cap 20,000
oracle checks real+controls, counts/hits only, no candidate,
driver sequence, scalar or key ever printed. Sources read:
agent-195 (§1A cell 3), `tools/ci/harness.py`, seat 121's canonical
scan/shaping/encoding block, seat 214's canonical cursor definition.

## What this seat does

Agent-195 cell 3: the source digit order was only ever reading
order, sorted, or shuffled-control. This seat varies **only the
source sequence** and feeds each variant through canonical
extraction verbatim — pool, semantics, transforms and encodings
unchanged — so a null closes exactly these source orders under
canonical extraction, and a hit is attributable to source order
alone. It does not revive grey (195: weak, not live); it spends one
pre-registered seat on one of the nine named residual cells.

## Declared drivers (9 variants)

Anchor-order variants (digit drivers, length 20; anchors = the
source letter's 20 grid positions in the 21×25 pair grid, digit =
that pair's digit):

| Variant | Order |
|---|---|
| `col_major` | anchors by (col, row) |
| `mirror_h` | anchors by flipH position (row, 24−col) |
| `mirror_v` | anchors by flipV position (20−row, col) |
| `partner_next` | stable sort by letter of the following pair (flat reading order, wrapping) |
| `partner_mirror_h` | stable sort by letter at the flipH mirror position |
| `partner_mirror_v` | stable sort by letter at the flipV mirror position |

195's "sorted by partner letter" is underdetermined — an O pair's
own partner is a digit, not a letter — so the three readings above
(next pair; mirror partner, both axes, per seat 158's partner
terminology) are declared and run rather than silently choosing
one. Ascending only, reading-order tiebreak (stable sort);
descending is not run and remains a named gap, not a silent drop.

Two-digit chunk variants (value drivers 0–99 from the reading-order
digits d[0..19], cyclic, per 195's "021, 967, …" example):

| Variant | Values |
|---|---|
| `chunk_offset` | (d1d2),(d3d4),…,(d19d0) — 10 values, offset by one |
| `chunk_overlap` | (d_i, d_{i+1 mod 20}), i=0..19 — 20 values |
| `chunk_reversed` | aligned chunks with digits swapped — 10 values |

Excluded, with reasons: reading-order driver (spent — batches
11–12 cursor, seat 121 scan); rot180/reversed anchor order (equals
the reversed digit sequence = 195 cell 2, another seat's cell);
aligned unoffset/unreversed chunks (chunk-granularity baseline,
seat 128); chunk values reduced mod 10 for the scan (an invented
rule); descending partner sorts and non-cyclic chunk truncation
(named gaps above).

## Canonical extraction (verbatim, seats 121/214)

- Digit drivers: pair cursor base 0/1 take-letter (start index 0,
  advance by value+base mod 525, take letter, driver cycles) and
  continuous forward next-matching-digit scan take-letter (pointer
  from pair 0, wrap, pointer past match). 52 picks each.
- Chunk drivers: pair cursor base 0/1 take-letter (52 picks) and
  take-pair (26 picks = 52 chars). No scan — a chunk value is not
  a digit.
- Lengths 20/36/40/52 as prefixes; transforms T1 identity, T2
  lowercase, T3 lowercase + `0→o`, T4 `O→0` then swapcase; mirrors
  M0/M1; encodings E1 sha256, E2 sha256(mask-frame
  head6+`9vw04`+middle20+`9vw04`), E3 sha256d; literal-WIF gate at
  length 52 (failures counted, not checked); token gates
  (full/repaired token, `vw`, v-and-w) counted per shaped string,
  never used to suppress a check.

## Controls (mandatory, identical pipeline)

`control_M` / `control_G` / `control_N`: that letter's anchors and
digits under the same variant. `control_shuffled`: the variant's
own driver shuffled with `random.Random(20261211)` — same multiset,
order destroyed (post-variant shuffle, since shuffling anchors
before a sort would be undone by the sort). Families are
source × variant (45), counted separately, never merged.
Generation order: source (real, M, G, N, shuffled) × variant
(declared order) × stream × length × transform × mirror ×
encoding, literal gate after encodings at length 52 — a hit is
reproduced privately from this order plus printed counters.

**Pre-registered reading:** a hit/relation hit in any family
(including a control — that would indict the pipeline, not grey)
is decisive and stops the seat via the harness. A null closes
these nine source orders under canonical extraction only; it says
nothing about other semantics, pools or encodings (195 §2: hash
lanes do not discriminate misdirection from wrong semantics).
Token/literal gate counts are the only metric lane: real scoring
inside the control range is the expected null picture; a single
metric outside it is near-noise (seat 139) and promotes nothing
without a second pre-registered seat.

## Accounting

Digit variant = 3 streams, chunk variant = 4 streams; per stream
32 shaped strings, 96 encoding offers, 8 literal-gate evaluations.
Per source: 6×288 + 3×384 = 2,880 encoding offers; 5 sources =
**14,400 offers < 20,000 cap**, so truncation is impossible and
controls cannot be starved by generation order. Distinct checked
will be lower: declared degeneracies (T3≡T2 on letter-only
extracts, E2 frame depending only on the first 20 chars, T4≡T2
without `O`) are counted as harness duplicates, and per-family
audit counters report whether a variant driver coincides with the
reading-order/aligned-chunk baseline or an earlier variant of the
same source (coincidence = repeated spent work, reported, not
suppressed, so counters stay comparable across sources).

## Candidates / hits

Checked: 0 (not run locally). Hits: 0. Puzzle NOT SOLVED.

## Next

Coordinator: wire `check_223_grey.py` into CI, report verdict and
per-family counters. On null, cell 3 is closed as declared;
descending partner sorts / non-cyclic chunks stay named gaps for
195's ranked list, not automatic follow-ups.
