# Agent 065 — Pair → single WIF char under map selection

**Candidates checked: 0. Hits: 0. NOT SOLVED.** No oracle check was
run in this seat (per brief). No 51/52-char output is printed; long
outputs are shown as head/tail + hash only.

## Hypothesis

Agent 060's structural kill: raw grid output alternates letter/digit,
so the repaired token `9vwo4` (digit-letter-letter-letter-digit) and
a `Kw`–`Kz` prefix are impossible in any alternating string, however
repaired. Pair-collapse removes that obstruction in principle: each
(letter, digit) pair (26×10 = 260 values) maps to one Base58 char, so
adjacent output chars are unconstrained, lowercase `v/w/o` become
reachable, and `9vwo4` / `K`/`L` prefixes are no longer structurally
forbidden. Literal `9vw04` stays impossible (`0` ∉ Base58).

Question of this seat: do the natural pair sets — all 525 pairs, the
20 grey `O` pairs, the 80 special (`M`/`G`/`N`/`O`) pairs — produce
anything WIF-shaped or token-like under the natural collapse formulas?

## Method

Read `PUZZLE.md`, `data/grid.txt`, `experiments/batch-06/README.md`
(and agent 060 for the alternation argument). Grid verified locally
by counting only: 21×50 chars = 525 pairs in reading order; letter
cycle `TUVWYZROBMJKHLXQNPACDEFGIS` repeats exactly; `M`/`G`/`N`/`O`
occur 20× each (grey `O` digits `10219675314392290314`, no `8`);
221 of the 260 possible pairs actually occur.

Notation: `a` = alphabet index (A=0…Z=25), `c` = cycle index
(T=0…S=25), `d` = digit. Base58 alphabet in standard order
`123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz`.
Four primary formulas, all `mod 58`:

| ID | Formula | Reading |
|---|---|---|
| A | `(a·10 + d) mod 58` | pair as mixed-radix number, letter-major |
| B | `(c·10 + d) mod 58` | same, cycle order |
| C | `(d·26 + a) mod 58` | digit-major |
| D | `(d·26 + c) mod 58` | digit-major, cycle order |

Both `a·10+d` and `d·26+a` are bijections pair ↔ 0…259; `mod 58` is
the lossy step (260 = 4·58+28, so residues 0–27 — chars `1`…`U` —
have 5 pair preimages, residues 28–57 — `V`…`z` — have 4). A collapse
therefore cannot be inverted back to the pair; if the author intended
a reversible encoding, `mod 58` is already the wrong shape.

Secondary variants also computed, for multiplicity accounting:
`(a+1)·10+d` and `(c+1)·10+d` (these are just A/B rotated by +10 in
the alphabet — not independent mechanisms), `a+d` / `c+d`, and the
negations `−(a·10+d)`, `−(d·26+a) mod 58`. Sets: all 525 (reading
order), grey 20 (`O` pairs, reading order), special 80 (`M/G/N/O`
pairs, reading order; grouped-by-colour also checked). Scored on:
length, charset/distinct chars, first-char and valid-2-char-prefix
(`Kw Kx Ky Kz L1–L5`) possibility, token fragments
(`9vwo4`, its trigrams/bigrams, uppercase forms), and counts of
token chars `9 v w o 4`. No candidate was constructed for checking;
52-char windows inside the 525/80 outputs were counted, never
extracted or printed.

## Evidence

### 1. Lengths are wrong for a literal WIF in every set

525, 20, and 80 — none is 51/52. Reaching 52 requires an extra
declared step, each an invented parameter: a window choice
(474 windows in the 525 output, 29 in the 80), truncation, or
tiling/mirroring the 20 (e.g. 20+20+12). Per agent 060, any such
completion chosen after seeing the output is repair-shopping; a
20-char output is at most a stage-`F` fragment, and the 525/80
outputs are streams, not candidates.

### 2. Charset is Base58 by construction — that earns nothing

All outputs are 100% Base58-clean because the formula indexes the
Base58 alphabet. This is construction, not emergence (agent 060 §4):
it must not be scored as evidence. Distinct-char counts show how
constrained the small sets are:

| Formula | all 525 (distinct) | grey 20 (distinct) | special 80 (distinct) |
|---|---|---|---|
| A `a·10+d` | 58 | 9 | 27 |
| B `c·10+d` | 58 | 9 | 35 |
| C `d·26+a` | 58 | 9 | 26 |
| D `d·26+c` | 58 | 9 | 31 |

Grey 20 outputs in full (20 chars, fragment length only):
A `SRTSaXYWUSVUaTTaRUSV`, B `EDFENKLJGEHGNFFNDGEH`,
C `hF9hHwPVbh3bH99HFbh3`, D `a82aApGNUavUA22A8Uav`.
Long outputs masked, e.g. A/all525 `SWmq9Q1SLBbr…BHWfwF`
(sha256[:12] `0eea032a6384`), B/all525 `AEVZhx7EYfm2…P1EPfo`
(`f96c5aaf9122`), C/all525 `NhxHRg6h4u4K…7LhGy7` (`05f70b551f02`),
D/all525 `3Ndx5LuaBr5L…E1Nwem` (`8405b511eca3`);
special-80 heads A `SBPBRDQ6TCJ5…`, B `Efu7Dhv2Fgp1…`,
C `huphFoGT9Ma1…`, D `arsz8kKk2JdJ…`.

Why so few distinct chars in the small sets: under A/B a fixed letter
contributes a constant offset, so each colour's output is just its
digit sequence shifted into 10 consecutive Base58 chars
(e.g. A: `O`→`RSTUVWXYZa` for d=0…9; `M`→`56789ABCDE`,
`G`→`3456789ABC`, `N`→`FGHJKLMNPQ`). The letter carries no
information beyond choosing the shift — grey-20 under A/B is the grey
digit string wearing a Caesar shift, nothing more. Under C/D a fixed
letter steps by 26 mod 58 (e.g. C: `O`→`Fh9b3VwPqH`), still ≤10
reachable chars per colour.

### 3. Token: impossible in grey/special under A–D, absent in all-525

This is the decisive structural result. For the grey and special
sets the token is not merely absent, it is unreachable:

- **A:** special-80 reachable chars are `3`–`E` (G/M), `F`–`Q` (N),
  `R`–`a` (O) — `v`, `w`, `o` unreachable. Grey-20 reaches none of
  `9 v w o 4`.
- **B:** reachable blocks `y`–`8` (G), `Z`–`i` (M), `m`–`v` (N),
  `D`–`N` (O) — `w` and `o` unreachable in special-80; grey-20
  reaches none of `9 v w o 4`.
- **C:** char `4` has pair preimages {B9, D0, J2, P4, V6} — no
  special letter — so `4` is unreachable in special-80 for any
  digits (observed count 0). Grey-20 reaches `9`×3, `w`×1, but no
  `v`/`o`/`4`.
- **D:** char `9` has preimages {B0, D4, R9, T7, X2} — no special
  letter — so `9` is unreachable in special-80 (observed 0).
  Grey-20 reaches `v`×2 only.

In all-525 every token char occurs (counts 3–19 per formula), so the
token is possible in principle — pair-collapse does break agent
060's alternation kill — but no formula produces even a token
trigram: `9vw`, `vwo`, `wo4` occur 0 times in all 525/80/20 outputs
under A–D, forward or reversed. Isolated bigrams are at chance
level: `o4`×1 (B, all-525), `9V`×1 (C, all-525; A, special-80 as a
subsequence adjacency), against a uniform expectation of ≈0.16 per
specific bigram in 525 chars. The secondary variants do no better:
best fragment anywhere is `vw`×2 (negated A, special grouped) and
`VW`×2 (`c+d`, grouped) — still no trigram, and `a+d`/`c+d` can
never emit `v/w/o` at all (range 0–34 covers only Base58 chars
`1`…`Z`-ish, indices <35). Rotating the alphabet by any of the 58
offsets (the free parameter hidden in A1-vs-A0-style choices)
produces `9vwo4` in **none** of the 4 formulas × 3 sets — rotation
shopping cannot manufacture the token here.

### 4. K/L prefix: possible in principle, absent at every natural start

Generically, `K` and `L` each have 5 pair preimages per formula
(e.g. A: `K`←{B8,H6,N4,T2,Z0}, `L`←{B9,H7,N5,T3,Z1}), so a map that
selected the right first two pairs could start `Kw`–`L5`. The natural
starts do not: all-525 begins with pair `T9` → A`S` B`A` C`N` D`3`;
grey-20 and special-80 (reading order) begin with `O1` → A`S` B`E`
C`h` D`a`; grouped special begins `M6` → A`B` B`f` C`u` D`r`. No
valid 2-char WIF prefix at any natural start under A–D (the closest
secondary variant, `(c+1)·10+d` on all-525, starts `LQ…` — `L`
followed by an invalid second char). Alphabet rotation cannot fix
the all-525/grey starts either: 0 of 58 rotations give a valid
2-char prefix for A–D on those sets (the first two output indices
have a fixed difference no rotation can repair).

Counting 52-char windows with a valid 2-char prefix inside the
525-stream: A 3, B 1, C 1, D 2 (secondary variants 0–3), vs ≈1.27
expected per formula by chance (474 × 9/58²). Special-80: 0 windows
under every variant, vs ≈0.08 expected. Window-prefix hits are
exactly chance-level and, per §1, choosing one would be inventing
the candidate.

## Candidates checked

0. Nothing was oracle-checked; no 51/52-char string was extracted,
printed, or completed from any output.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Pair-collapse is the right *shape* of fix for agent 060's alternation
kill — it makes `9vwo4` and `K`/`L` prefixes reachable in principle —
but every concrete natural instantiation is dead. Lengths 525/20/80
are not WIF lengths; Base58-cleanliness is by construction and worth
0 bits; under A/B the grey/special outputs are merely Caesar-shifted
digit strings (≤10 reachable chars per colour); the token is
structurally unreachable in the grey-20 and special-80 sets under all
four primary formulas (missing `v/w/o`, or `4`, or `9` by preimage
arithmetic); all-525 contains no token trigram under any variant,
forward, reversed, or alphabet-rotated; and no natural start gives a
valid `Kw`–`L5` prefix, with window-prefix counts at chance level.
The mechanism survives only as an intermediate encoding stage: a map
that selects exactly 52 pairs (not the grey/special sets themselves)
could in principle emit a WIF-shaped string this way — but then the
selection rule, formula, and rotation must all be pre-registered
before looking, since together they are easily expressive enough to
manufacture prefixes and fragments by shopping.

## Next

- Do not pursue grey-20/special-80 pair-collapse as a literal or
  fragment lane under A–D; the preimage kills in §3 are exact, not
  statistical.
- If pair-collapse is used at all, it belongs downstream of a
  selection mechanism that yields exactly 52 pairs: pre-register
  (selection rule, formula A–D, alphabet rotation, order) as one
  tuple in agent 060's schema, score against N/M/G and shuffled
  controls, and apply the frame/checksum gate before any oracle
  budget is spent. A `9vwo4` or valid-checksum emergence under a
  pre-registered tuple would be the signal; anything found by
  scanning formulas/rotations/windows after the fact is multiplicity
  noise (this seat alone scanned 10 variants × 3 sets × 58 rotations
  and found nothing above isolated bigrams).
