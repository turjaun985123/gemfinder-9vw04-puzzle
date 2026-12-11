# Agent 178 — Pubkey arithmetic relation hunt

Status: NOT SOLVED (no new evidence; CI verdict pending).
Candidates checked locally: 0. Hits: 0 known.
**Headline: the target point T (decompressed published pubkey, public)
is tested in CI against every pre-registered named relation below —
T ∓ s·G landing on a small named point, small multiples both ways,
s·T, s²·G, pairwise core sums/differences, and a·G + b·H for eight
named hash-to-curve points H — with byte-shuffled scalars as matched
controls. Planned upper bound 17,064 point-equality checks ≤ cap
20,000. Most relations are honestly equivalent to scalar candidates;
the point-only content is a·G + b·H with unknown-discrete-log H.
Absent author-built structure, expected hits ≈ 0: this closes a
named space, it is not a grind and not a BSGS interval.**

Sources read: `README.md`, `PUZZLE.md`, `HINTS.md`,
`agents/ROSTER2.md` batch 18 (this seat: "Pubkey arithmetic: point
additions of grid-derived scalars vs target (relation hunt, cap
20k)"), `tools/verify.py`, `tools/ci/harness.py`, `data/puzzle.json`,
`data/grid.txt`. Programme state per brief: 170/200 seats, hits 0;
grey digits `10219675314392290314`. No local run (workspace law);
`tools/ci/check_178_shanks.py` is written for CI only, not executed
here. No commit made by this seat.

## 1. Why point relations, and the honest reduction

Write T = d·G with d unknown. A relation hunt asks whether d was
*built* from grid material by arithmetic an author might plausibly
do (add a small offset, double, sum two extracts, combine with a
second named point) rather than being a bare hash of one string —
the shape every earlier scalar lane assumed. The oracle is full
point equality (affine x **and** y, infinity included), never
x-only; x-only implications are seat 179's brief.

Reduction honesty, stated before any run: with P = s·G,

| Relation | Equivalent scalar candidate |
|---|---|
| T − P = m·G / T + P = m·G | d = s + m / d = m − s |
| k·P = T / P = k·T | d = k·s / d = s/k |
| s·T = m·G | d = m/s |
| s²·G = T | d = s² |
| P_i ± P_j = T | d = s_i ± s_j |
| a·G + b·(s0·G) = T | d = a + b·s0 |
| a·G + b·H = T, H hash-to-curve | **none** — H's discrete log is unknown; a hit proves a relation, not a key |

So six of seven families repackage scalar candidates that point
form makes cheap to batch (one computed point tested against a
45-point named set). Only a·G + b·H is irreducibly point-level.
That asymmetry is the finding to carry into seat 180 either way:
if CI is green with hits 0, "d is a small arithmetic combination
of the scalars below, or T sits at small a,b from a named H" is
dead for exactly the enumerated sets — no more, no less.

## 2. Pre-registered scalar sources (exact)

Generation order is priority order; dedupe keeps first occurrence;
at most 720 scalars used, tail truncation counted if it ever bites.

- **Head strings:** token `9vw04`, `9VW04`, mask example
  `******9vw04********************9vw04`, prize address, compressed
  pubkey hex, grey digits, grey digits reversed.
- **Extracts (20):** grey-map cursor walks (cursor starts 0;
  cursor = (cursor + v + base) mod pool length; take pool[cursor],
  per grey digit v) over pools letters(525), digits(525),
  pairs(525), full-grid chars(1050), base 0/1, digit order
  as-listed / stably sorted (16); plus next-matching-digit scans
  forward/backward taking letter / taking pair (4).
- **Special-class strings** for each of O, M, G, N: digit sequence,
  pair concatenation, pair indices comma-joined, pair indices
  zero-padded-3 concatenated; plus O rows and O cols comma-joined.
  (Pair index determines row = idx//25, col = idx%25; the O row/col
  strings are included because their hashes differ, not because
  they carry new information.)
- **Streams:** letters, digits, full grid, columns, first three
  reversed; then the 21 grid rows.
- **Direct numeric scalars:** grey integer, grey-reversed integer,
  ten two-digit grey chunks, M/G/N digit-sequence integers,
  all-digits integer mod N, special-class pair-index sums and
  digit sums.
- **Lanes per string, in order:** sha256 BE, sha256d BE, sha1 BE,
  md5 BE, sha256(reversed), sha256(lowercase), utf8 BE mod N,
  utf8 LE mod N; plus decimal mod N iff all-digit, hex mod N iff
  all-hex of length ≥ 8.
- **Core scalars:** the sha256-lane scalar of each source string in
  order — a diverse subset for pairwise (first 48) and named bases
  (first 8), so pairwise is not 48 lanes of six strings.

## 3. Pre-registered relations and counting rule

One counted check = one computed point compared for full equality
against T, or once against a named point set (set size does not
multiply the count; declared here so the cap arithmetic is auditable).

- **Per scalar s (13 checks):** T−P ∈ SmallSet; T+P ∈ SmallSet;
  k·P = T for k ∈ {2,3,5,9,10,20,26,50} (8); P ∈ {k·T, same k} (1);
  s·T ∈ SmallSet; s²·G = T. SmallSet = {∞} ∪ {±m·G : m ∈
  1,2,3,4,5,6,7,8,9,10,12,20,21,25,26,36,50,51,52,100,525,1050}
  (45 named points; the m values are puzzle-shaped constants:
  token/mask/WIF lengths, grid dimensions, colour-class counts).
- **Pairwise core:** P_i+P_j = T, P_i−P_j = T, P_j−P_i = T for
  i<j over 48 core scalars: 3·1128 = 3,384 checks.
- **a·G + b·H = T:** H over 8 named hash-to-curve points
  (try-and-increment: x = sha256(label + ":" + counter), counter
  0..9, first liftable x, even y; labels: token, grey digits, mask,
  address, pubkey, full grid, letters, digits); a over
  {0,1,2,3,5,9,10,20,21,26,36,50,52} ∪ grey chunks
  {96,75,31,43,92,29,14} (20 values; chunks 10, 21, 03 already in
  the base set); b over {−2,−1,1,2,3,5,9,20}: 8·20·8 = 1,280.
- **a·G + b·(s0·G) = T:** s0 over first 8 core scalars, a as above,
  b over {−2,2,3,5,9,20} (b = ±1 excluded — already covered by the
  per-scalar T∓P relations): 8·20·6 = 960.
- **Controls:** first 160 used scalars, 32-byte big-endian form
  byte-shuffled under `random.Random(20261211 + index)`, read back
  BE mod N, identical 13 per-scalar relations: 2,080 checks,
  counted separately, never merged into the real total. A control
  hit would be a real hit (same target) and is reported the same
  bare way; controls exist to show the machinery's false-positive
  behaviour is nil, not to dilute the real count.

Upper bound: 720·13 + 3,384 + 1,280 + 960 + 2,080 = **17,064 ≤
20,000**. The script asserts this bound arithmetically before
grinding and asserts the live counter never exceeds the cap; a
cap breach in CI is an allocation bug, not a result.

## 4. CI script behaviour (`tools/ci/check_178_shanks.py`)

Written, **not run locally**. Order: harness self-test (Jacobian EC
vs `tools/verify.py` oracle) → relation self-test (target
decompression recompresses to the published pubkey; generic point
multiplication agrees with generator multiplication; N·T = ∞;
synthetic positive control T_syn = 1003·G is found by the T−P ∈
SmallSet shape with s = 1000; a·G + b·H construction reproduces
itself; SmallSet has exactly 45 points) → scalar collection with
counts printed (source strings, generated, duplicates, invalid,
used, truncated-by-design, core) → real families in the order
per-scalar, pairwise, a·G+b·H, a·G+b·s0·G → shuffled controls →
per-family check counts, real/control totals, hits.

Output discipline: counts only. Scalars, extracts, points and
relation identities are never printed. On any hit the script
prints only the total check count so far, then a bare `HIT`, and
exits 2 — the hitting relation is reproduced privately from the
deterministic order in §2–3 plus that count, reported to the owner
in chat only, and no key is ever committed or printed. Note the
a·G + b·H caveat from §1: that hit shape alone does not yield d.
Exit 0 = exhausted, hits 0. The grey sequence is asserted against
`data/grid.txt` before use, so a grid transcription drift turns CI
red loudly instead of silently testing the wrong scalars.

Known overlaps, declared: b = ±1, a ∈ SmallSet-m territory of
a·G + b·(s0·G) is excluded by construction; per-scalar T−P ∈
SmallSet with m = 0 (∞) is the plain s = d lane earlier seats
already spent for many of these scalars — it rides along because
the set test is one check, and gross check counts here are
therefore not unique-vs-history candidates. Novelty is the
combination space (offsets, multiples, pairwise, a + b·s0) and
the H relations, not the bare lanes.

## 5. Reading rules for the CI verdict

- **Green, hits 0:** the enumerated relation space is dead. Seat
  180 may cite: no small-offset / small-multiple / pairwise /
  a + b·s0 combination of these grid-derived scalars, and no
  small-(a,b) placement of T relative to the eight named H points.
  It may **not** cite this as evidence about BSGS interval width —
  relations say nothing about where d sits in [1, N).
- **Bare HIT, exit 2:** stop; coordinator reproduces privately
  from check count + §2–3 order; owner informed in chat only.
  If the shape is a·G + b·H, it is a structural relation to
  investigate, not a solve, until a key verifies against
  `tools/verify.py`.
- **Red (assertion):** read which assertion fired. Grid/grey
  mismatch = data drift; self-test failure = EC bug, no candidate
  verdict at all; cap breach = allocation bug. None of these is a
  puzzle result.

## Candidates checked

0 locally. CI will print exact per-family point-equality check
counts (planned upper bound 17,064 including 2,080 controls).

## Hits

0 known. Puzzle remains NOT SOLVED (170/200 seats before this
batch per brief, cumulative hits 0; batch-18 CI pending).
