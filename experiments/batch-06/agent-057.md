# Agent 057 — Grey map into alphabet cycle / letter positions (selection, not shift)

Batch 06. Candidates checked: 0. Hits: 0. No oracle check (per seat brief).

## Hypothesis

The author's 2026-12-11 hint says the grey numbers are "a map. They tell you
which characters to take, and in what order" — and explicitly **not** shift
instructions. This seat tests the map reading where the thing indexed into is
a letter sequence: each grey digit `d` **selects** the letter sitting at a
position derived from `d` in either

- the grid's fixed 26-letter cycle `TUVWYZROBMJKHLXQNPACDEFGIS`
  (Batch 01; `T`=0 … `O`=7 … `S`=25), or
- the plain alphabet `ABCDEFGHIJKLMNOPQRSTUVWXYZ` (`A`=0 … `O`=14 … `Z`=25),

including selection anchored at `O`'s own position in the cycle (index 7)
plus/minus `d`, since the grey pairs are the `O` pairs. This is selection
from a fixed ring in digit order — no text is being Caesar-shifted. (Caveat:
the `O ± d` variants are arithmetically equivalent to shifting the single
letter `O`; if the author's denial covers even that, those rows are the
weakest-framed and the pure index rows `cycle[d]` / `alpha[d]` are the clean
map reading. They are reported because the seat brief asks for them.)

Grey digits (Agent 008, reading order): `10219675314392290314` (20 digits;
digit 8 never occurs, so any single-digit selection can emit at most 9
distinct letters).

## Method

For each grey digit in order, select one letter under each indexing scheme
(0-based, 1-based `d-1`, `d+1`, `O`-anchored ±, reversed rings as a mirror
control), and record the 20-letter output, its `V`/`W` counts (token `9vw04`
letters, case-insensitive — grid has no lowercase), and Base58 validity
(`I` and `O` are not in Base58, so a WIF fragment cannot contain them).
Separately, read the grey digits as ten A1Z26 pairs (10=J, 21=U, …) in both
pairing offsets, plus mod-26 rescues. Pure arithmetic on published data; no
candidate key was constructed or checked against the oracle.

## Evidence

### Single-digit selection (20 letters each)

| Scheme | Output | V | W | I/O (Base58-invalid) |
|---|---|---|---|---|
| `cycle[d]` (0-based) | `UTVUMROZWUYWMVVMTWUY` | 3 | 3 | O×1 |
| `cycle[d-1]` (1-based) | `TSUTBZRYVTWVBUUBSVTW` | 3 | 2 | none |
| `cycle[d+1]` | `VUWVJOBRYVZYJWWJUYVZ` | 4 | 3 | O×1 |
| `alpha[d]` (0-based) | `BACBJGHFDBEDJCCJADBE` | 0 | 0 | none |
| `alpha[d-1]` (A1Z26 single) | `AZBAIFGECADCIBBIZCAD` | 0 | 0 | I×3 |
| `cycle[7+d]` (O-anchored +) | `BOMBNLXHJBKJNMMNOJBK` | 0 | 0 | O×2 |
| `cycle[7-d]` (O-anchored −) | `ROZRIUTVYRWYIZZIOYRW` | 1 | 2 | I×3, O×2 |
| `alpha[14+d]` (O-anchored +) | `POQPXUVTRPSRXQQXORPS` | 1 | 0 | O×2 |
| `alpha[14-d]` (O-anchored −) | `NOMNFIHJLNKLFMMFOLNK` | 0 | 0 | I×1, O×2 |
| reversed `cycle[d]` (mirror control) | `ISGINCADFIEFNGGNSFIE` | 0 | 0 | I×4 |
| reversed `alpha[d]` (mirror control) | `YZXYQTSUWYVWQXXQZWYV` | 2 | 3 | none |

Observations:

- **Token letters appear only where the scheme puts `V`/`W` at small
  indices.** In the cycle, `V`=2 and `W`=3, and grey digits 2 and 3 each
  occur 3 times — so `cycle[d]` emits V×3, W×3 automatically. This is a
  consequence of the cycle's head `TUVW…`, not independent evidence: any
  frequent small digit would land on whatever letters sit there. No scheme
  emits the substring `VW` except reversed-alphabet (which contains `…YVWQ…`);
  `cycle[d-1]` and `cycle[d+1]` contain `WV` once. The grey string itself
  contains `90` (positions 16–17) but not `904`.
- **Alphabet-index schemes are token-blind**: `alpha[d]` / `alpha[d-1]` can
  only reach `A`–`J`, so `v`/`w` can never appear. If the map is meant to
  surface the token letters, plain-alphabet indexing is out; cycle indexing
  is the only family that can.
- **Base58 cleanliness**: only `cycle[d-1]`, `alpha[d]`, and reversed
  `alpha[d]` avoid `I`/`O`. The most natural map reading, `cycle[d]`,
  contains one `O` (from digit 7, `O`'s own index) — fatal if the output
  were meant as literal WIF characters, harmless if it is an intermediate.
- **Length/alphabet ceiling**: every output is 20 uppercase letters from a
  9-letter subset — not a 51/52-char WIF, not the 36-char mask, no digits,
  no lowercase. Mirroring/doubling (author's mirror theme) gives 40 chars,
  still short and still digit-free. So single-digit selection into a letter
  ring cannot be the whole construction; at best it is one layer feeding
  something else (e.g. selecting grid characters, which is other seats'
  scope).

### Digit pairs as A1Z26

Pairs in reading order: `10 21 96 75 31 43 92 29 03 14` →
`J U ? ? ? ? ? ? C N`. **Six of ten pairs exceed 26** (96, 75, 31, 43, 92,
29), so plain A1Z26 is dead on its face — the first two pairs (10=J, 21=U)
are the only inviting ones, and they are exactly the pairs a reader sees
first. Offset pairing (skip first digit): `02 19 67 53 14 39 22 90 31` →
`B S ? ? N ? V ? ?` — again mostly out of range. Overlapping pairs fare no
better (9 of 19 out of range).

Mod-26 rescues (no author basis, recorded for completeness):
`alpha[(p-1) mod 26]` = `JURWEQNCCN` (W×1), `alpha[p mod 26]` =
`KVSXFRODDO` (V×1, O×2), `cycle[p mod 26]` = `JEAGZPXWWX` (W×2),
`cycle[(p-1) mod 26]` = `MDPFYNLVVL` (V×2). Ten letters, arbitrary wrap —
nothing distinguishes these from noise.

## Candidates / hits

Candidates checked: 0. Hits: 0. No oracle check performed, per brief; no
output above is a plausible complete WIF, so none was promoted to candidate.

## Verdict

**Mostly dead as a standalone reading; one live thread.** Pair-A1Z26 is
refuted by out-of-range pairs. Alphabet indexing cannot produce the token
letters. `O`-anchored selection produces no `V`/`W` in the + direction and
is shift-equivalent anyway. The surviving thread is plain cycle indexing
(`cycle[d]`, or 1-based `cycle[d-1]` which is also Base58-clean): it is the
only scheme consistent with "map, not shift" that surfaces `V` and `W` at
all — but that surfacing is forced by the cycle head `TUVW` plus frequent
digits 2/3, and the 20-char, 9-letter, digit-free output cannot itself be
the key. Treat cycle-index selection as a possible intermediate layer, not
a solution.

## Next

- If cycle selection is an intermediate, test what it could feed: e.g. the
  selected letters as row/column selectors into the grid, or interleaved
  with the grey digits themselves to reintroduce digits/lowercase for a
  36/52-char construction — coordinate with seats mapping grey digits into
  grid positions/pairs, since "which characters to take" more naturally
  points at grid characters than at a bare letter ring.
- Check whether `cycle[d-1]`'s Base58 cleanliness + `WV` substring is
  coincidence by running the same schemes on the other colour classes'
  digit strings (blue M/G, lavender N) as controls: if they look equally
  "structured", the grey result is generic.
