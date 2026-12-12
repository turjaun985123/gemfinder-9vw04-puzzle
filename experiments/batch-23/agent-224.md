# Agent 224 — Traversal-order match scans (grey residual cell 4)

Status: NOT SOLVED. Candidates checked: 0 (CI pending). Hits: 0.
Script: `tools/ci/check_224_grey.py` (written, not run locally —
workspace law: GitHub Actions CI is the only judge; coordinator
wires it). Cell: agent 195 §1A item 4 (batch-20 synthesis),
ranked earlier by agent 130 §2.4/§3.5. Sources read: agent-195
(cell 4 and its §2/§4 reading rules), `tools/ci/harness.py`,
agent-130 traversal cell, agent-157 + `check_157_mirror.py`
(match-count axes), `check_121_scan.py` (match predicate, T1–T4,
E2 frame), `check_092_gen1.py` and `check_153_mirror.py`
(overlap audit), `agents/ROSTER3.md` batch 23. Programme state
at write time: hits 0; batch 23 is the nine residual cells.

## 1. Hypothesis

The grey sentence ("which characters to take, and in what
order") does not state the order in which the printed grid is
scanned. A human could read down the columns, or serpentine
(boustrophedon) across rows/columns, while applying either
stated predicate: first-match (seat 074/121) or match-count,
"find that many of that digit, take the letter" (seat 157).
This seat runs exactly that cross-product and nothing else:
traversal order is the only new axis; source digits stay in
reading order (cell 3), the pool stays all 525 pairs
(cell 1 is pool restriction), takes are the matched letter/pair
(cell 5 is neighbour take).

## 2. Overlap audit — one correction to agent 195

Agent 195 hedged cell 4 with "unless 151–153 stated it".
Seat 153 **did** state it for column-major: its transpose
reading is column-major pair order (columns top-down,
left-to-right), run under continuous first-match, take letter
(20 picks) and take pair (40 chars), identity transform,
E1/E2/E3, real + M/G/N/shuffled. Seat 092 also ran
column-major continuous take-letter, real only, at lengths
20 (exact/lower/reversed/repair × sha256/sha256d/blake2s)
and 52 (same transforms × sha256, literal gate on
exact/repair). Those exact offers are **excluded and counted**
in the script (26 encoding offers + 1 gate), not regenerated
under a renamed axis. What is genuinely new here:

- serpentine (row and column) under match **and** match-count;
- match-count under column-major (157 ran forward/both_rev only);
- restart state under any traversal order (122: reading order);
- pair take continued to 52, lengths 36/51, and T2–T4 on
  traversal extracts, except the 092 cells excluded above.

Seat 093 hashed boustrophedon readings as passphrases, never
as scan picks, so serpentine-as-scan-order is untouched.

## 3. Pre-registered generation

| Axis | Values |
|---|---|
| Traversal (pool order, all 525 pairs) | `col_major` (c outer, r inner); `row_serpentine` (rows alternate direction); `col_serpentine` (columns alternate direction) |
| Semantics | `match` (first pair with digit = d) / `match_count` (d-th such pair) |
| State | continuous (pointer past pick, wrap) / restart (rescan from traversal index 0) |
| Zero rule (match-count only) | first / tenth / nopick (seat 157 verbatim) |
| Take | letter / pair (digit-take excluded: returns d itself) |
| Source | real grey O, `control_M`, `control_G`, `control_N`, `control_shuffled` (`random.Random(20261211)`), digits in reading order, identical pipeline, counts separate |
| Length | 20/36/51/52, prefixes of the 52-char extract |
| Transform | T1 identity; T2 lowercase; T3 lowercase + 0→o; T4 O→0 then swapcase |
| Lane | E1 sha256 + E3 sha256d per length; E2 sha256(mask frame) once at length 20; literal-WIF gate at 51/52 |

Extracts: 3 traversals × (match 2×2 + match-count 2×3×2) =
48 per source, 240 total. Counting wraps, so a d-th match
always exists; restart with a repeated digit re-picks the same
pair (stated degeneracy, harness duplicates, not signal).
Declared out of scope: reversed traversals and
row/column-reversed-only orders (dihedral, 151–153), char-grid
scans, extract reversal (152), KDF tail (dead, 182/184),
fragment census (seat 190 lane). A null closes none of those.

## 4. Counts (asserted in script; cap 20,000)

| Family | Extracts | Encoding offers | Excluded overlap | Literal gates |
|---|---:|---:|---:|---:|
| `real` | 48 | 1,718 | 10 | 383 (+1 excluded) |
| each control (×4) | 48 | 1,724 | 4 | 384 |
| **Total** | **240** | **8,614** | **26** | **1,919** |

Gross offers 240 × 4 transforms × 9 = 8,640, minus 26 excluded
(letter cell: T1 length-20 E1/E2/E3 × 5 sources, plus real-only
T2/T3 length-20 E1/E3 and T1/T2 length-52 E1; pair cell: T1 E2
× 5 sources, the frame depending only on the first 20 chars).
Worst case with every literal gate passing: 8,614 + 1,919 =
10,533 ≤ 20,000, so **truncated = 0 by construction**.
Duplicates (T3 = T2 on letter-only extracts, restart re-picks,
identical scalars across lanes) reduce `checked` below offers;
that is accounting, not signal. Output is counts/hits only; no
candidate, scalar or key is printed. On a hit the harness
prints counters then a bare `HIT`/`RELATION_HIT` and returns 2 —
stop, owner-only report in chat, never commit a key.
Generation order is deterministic (family, traversal,
semantics, state, zero rule, take, transform, length, lane),
so a hit reproduces privately from counters alone.

## 5. Reading rules (fixed before CI)

1. A hit counts only if oracle-verified in CI (harness parity
   confirmation; x-match without parity is `RELATION_HIT`, the
   negated key, equally a solve).
2. Real-vs-control separation is meaningful only on a hit or a
   literal-gate pass. Per agent 195 §2, a uniform hash-lane
   null does not discriminate "grey true, semantics unguessed"
   from misdirection; it closes traversal-order match/match-
   count **as specified in §3** (three forward traversals, both
   states, all zero rules, letter/pair, T1–T4, E1/E2/E3 +
   literal) and nothing beyond it.
3. Literal-gate passes without an oracle hit are expected
   noise at this volume, in real and controls alike.
4. No post-hoc axis shopping: reversed traversals or new
   transforms after a null need a new pre-registered seat.

## Candidates checked

0. Script written and pre-registered; not run locally.
Expected 8,614 encoding offers plus any literal-gate passes,
cap 20,000, truncated 0, in CI.

## Hits

0. Puzzle remains NOT SOLVED (cumulative hits 0; this seat's
CI verdict pending coordinator integration).

## Next

1. Coordinator: wire `check_224_grey.py` into the batch-23 CI
   run; report per-family generated/invalid/duplicates/
   truncated/checked/hits plus excluded-overlap and
   literal-gate counts, exactly as printed.
2. If null: record cell 4 closed as bounded in §5.2 for the
   batch-23 synthesis (seat 230), with the §2 correction that
   column-major first-match continuous was already partly dead
   via seats 092/153 — agent 195's hedge is resolved.
3. If HIT/RELATION_HIT: stop; owner-only report in chat; no
   key in repo or CI output, per programme law.
