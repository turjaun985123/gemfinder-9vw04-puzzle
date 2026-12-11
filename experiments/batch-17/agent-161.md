# Agent 161 — Reduction function as grey map: R formalisation + H→R chains

Status: NOT SOLVED. Candidates checked by this seat: 0 (CI script
only, no local run, per workspace law). Hits: 0, pending CI verdict
on `tools/ci/check_161_rainbow.py`. Counts/hits only; no candidate
string, scalar or key appears in this file or the script output.

Sources read: `README.md`, `PUZZLE.md`, `HINTS.md` (rainbow hints),
`agents/ROSTER2.md` batch 17, `data/grid.txt`, `tools/ci/harness.py`,
`experiments/batch-13/agent-130.md`, `experiments/batch-16/README.md`.
Context carried in: grey digits `10219675314392290314` are a map
("which characters to take, and in what order", 2026-12-11); literal
rainbow table dead in round 1 (no target hash published);
160/200 seats, hits 0, NOT SOLVED; mirror demoted to imagery-only
(batch 16 all-zero, seat 159 image missing / NOT_RUN).

## 1. Why the literal rainbow table cannot be the mechanism

A rainbow table is a time–memory trade-off for inverting a hash:
chains `x0 -H-> h0 -R1-> x1 -H-> h1 -R2-> x2 ...` are precomputed
over a known plaintext space, only endpoints stored, and a *target
hash* is reduced forward until it hits a stored endpoint. Three
preconditions fail here, each independently fatal to the literal
reading:

1. **No target hash.** What is published is a compressed pubkey /
   P2WPKH address. There is no `H(candidate)` value to reduce and
   look up; the oracle is EC multiplication, not a hash preimage.
2. **No known plaintext space.** R must map into the space the
   secret was drawn from. That space (passphrase? WIF string?
   20-char middle?) is the puzzle's central unknown, not a given.
3. **No table.** Nothing in the post is an endpoint table; the grid
   is 1,050 characters, far below any useful table for a space
   large enough to matter (seat 162 owns the feasibility recount).

So "rainbow table" can only be metaphor or misdirection — unless
the author *constructed* the key by running such a chain forward
from something in the post. That constructive reading is testable,
and it is what this seat formalises and enumerates: the grey map
plays the role of R, selecting characters from each hash to form
the next candidate. Note the asymmetry this creates: forward
chaining gets no TMTO benefit at all — it is just a deterministic
walk, and it hits only if the author walked the same walk. The
prior is therefore low; the value is closing the formal cell
cleanly, with controls, instead of leaving "rainbow = R?" as
unfalsifiable vocabulary for later seats.

## 2. Formalisation: R as grey map

Notation: `D = (d0..d19)` the source digit sequence (cycled),
`H = SHA-256`, `h = H(x)` bytes, `hex` its 64-char hex form,
`A` an alphabet of size `m`, `L` the output length,
`d_j = D[j mod 20]`. A chain is `x_{t} = R(H(x_{t-1}); D, A, L)`.
Three reductions, one per clause of the grey-map hint:

| Variant | Definition | Hint clause |
|---|---|---|
| R1 grey-position pick | stream `s_i = A[int(hex[i],16) mod m]`, `i=0..63`; cursor `c ← (c + d_j + 1) mod 64` per output position `j`; char = `s[c]` | "which characters to take" — digits select positions in the hash-derived stream |
| R2 grey-shifted index | char `j` = `A[(h[j mod 32] + d_j) mod m]` | digits shift which alphabet character each hash byte selects |
| R3 grey-order permutation | base `b_j = A[h[j mod 32] mod m]`; output = `b` permuted by stable sort of positions on `(d_j, j)` | "in what order" — digits order the taking |

Schedules (the R1–R3 labels in the author's chain diagram are
column indices in the textbook construction, so both readings are
pre-registered): **pure R1 / pure R2 / pure R3** (same R every
column — Hellman-style, chains merge on collision) and **cycle
R1→R2→R3→R1…** (column-dependent R, the actual rainbow
anti-merge device; step `t` uses `R[(t-1) mod 3]`).

Declared weaknesses, not hidden: R1's stream carries only a
nibble per position (`mod m` of a value 0–15), so for `A` = Base58
only the first 16 alphabet characters are reachable in R1 — a
real restriction of that cell, recorded so a null is not over-read.
R2/R3 reuse hash bytes past position 32 (`j mod 32`) at `L=52`.
None of R1–R3 is author-specified; they are the three simplest
formal completions of "grey digits select characters from a hash",
chosen before any run and not shopped afterwards.

## 3. Pre-registered enumeration (script: check_161_rainbow.py)

- **Sources (5), identical chains, counts separate, never merged:**
  real grey O digits; `control_M`, `control_G`, `control_N` (that
  letter's pair digits, reading order); `control_shuffled`
  (`random.Random(20261211).shuffle` of the grey digit list).
- **Seeds `x0` (6 per source, offered once per source):**
  next-matching cont-fwd letter extract, 20 picks (seat 074 A
  form); cursor-advance grid-letter extract, advance `d+1`, 20;
  the source digit sequence as a string; the public token; the
  rainbow-table hint phrase alnum-joined; the author's repeated
  rainbow phrase alnum-joined. The three fixed seeds are identical
  across sources, so for those chains sources differ *only*
  through `D` inside R — the cleanest control separation available.
- **Chains per source:** 6 seeds × 4 schedules × 2 alphabets
  (A–Z grid letters; Base58 WIF alphabet) × 2 lengths
  (20 = mask middle, 52 = WIF length) = **96 chains**, each
  **T = 20 steps** (one per grey digit). A chain stops early if
  an iterate repeats within the chain (cycle); stops counted.
- **Lanes per iterate:** E1 `sha256(x)` always; E2 `sha256(mask
  frame)` at `L=20` only; literal-WIF gate at `L=52` only
  (gate-failed counted, never oracle-checked). No E3: plain
  iterated hashing without R is seat 165's lane, and `H(x_t)` is
  already this chain's next link.
- **Counts, worst case by construction:** per source iterates
  ≤ 96×20 = 1,920; offers ≤ 1,920 (E1) + 960 (E2, `L=20` half)
  + 960 (literal, if every `L=52` gate passed) + 9 (seeds)
  = 3,849. Total ≤ 5 × 3,849 = **19,245 ≤ cap 20,000**, so
  truncated must be 0; the cap is a backstop, not a truncation
  plan. Cycle stops only lower the counts. Per-source merge
  census (distinct iterates vs iterates) is printed, counts only.
- **Deterministic order** (hit reproduction): family real,
  control_M, control_G, control_N, control_shuffled; seed offers
  first, then chains by seed, schedule, alphabet, length; steps
  `t=1..20`, lanes E1 then E2/gate. On a hit the harness prints
  counters then a bare `HIT` and exits 2; no key is ever printed
  or committed (repo law 4).

## 4. Interpretation rules, fixed before CI

- **Hit in real only:** decisive — the author constructed the key
  by a grey-R chain of this exact form; stop, report bare HIT.
- **Hit in a control:** equally decisive as a solve (oracle is the
  oracle), but it would falsify the grey-specific story; report
  the same way, interpret after.
- **All-zero (expected):** closes exactly this cell — R1/R2/R3 as
  defined, these 6 seeds, alphabets A–Z/Base58, lengths 20/52,
  depth ≤ 20, E1/E2/literal lanes. It does **not** close other R
  forms, other seeds, deeper chains, or the rainbow metaphor in
  its other readings (seats 162–170). A null here plus seat 162's
  feasibility recount is what would justify demoting "rainbow"
  to imagery/misdirection the way batch 16 demoted "mirror".
- Merge census is diagnostic only: heavy merging under pure
  schedules vs cycle would confirm the textbook behaviour in this
  output space; it is not evidence about the puzzle either way.

## Candidates checked

0 by this seat. CI will check ≤ 19,245 offers (≤ 9,600 iterates
plus seed/frame/literal offers) across the 5 sources, truncated 0
by construction.

## Hits

0. Puzzle remains NOT SOLVED, pending CI verdict.

## Verdict

The rainbow hint, taken literally, is mechanism-dead: no target
hash, no known plaintext space, no table. Its one testable
constructive reading — author ran `H→R` chains forward with the
grey map as R — is now formalised as three reductions (position
pick, shifted index, order permutation) under pure and cycling
schedules, seeded from the best extracts and hint passphrases,
with M/G/N/shuffled controls running identical chains. Whatever
CI returns, batch 17 gets a bounded claim instead of a metaphor:
either a bare HIT, or this R-cell closed at ≤ 19,245 offers with
the seams (R1 nibble restriction, byte reuse at `L=52`, invented
R forms) stated in advance.
