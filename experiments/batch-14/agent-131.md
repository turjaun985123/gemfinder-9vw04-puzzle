# Agent 131 — Mask-middle hash variants (sha256 / sha512-trunc / ripemd160 combos / sha256d)

Status: NOT SOLVED. Candidates checked locally: **0** (CI only, per
law; script written, not run). Expected in CI: at most **192 middles
generated per family** (real + 4 controls), deduped within family,
× 9 hash lanes = **≤ 8,640 offers**, under the pre-registered
20,000 cap, so no tier truncation. Hits: **0 pending CI**.
Verdict: **inconclusive pending CI**.

## Hypothesis

ROSTER2 batch 14, agent 131, on the input list frozen by agent 130
§4: the 20-char middle of the 36-char mask frame
(`head6 + 9vw04 + middle20 + 9vw04`, canonical E2 head = first 6
chars of the middle) is supplied by one of the 24 pre-registered
grey-extraction sources, and the scalar is a hash of the whole
frame. Batches 11–13 already ran `sha256(frame)` (E2) for many of
these middles and seat 092 ran sha256/sha256d/blake2s over its own
enumerated-head frames; what has not run is the frame under the
other hash functions an author might plausibly have used —
sha512 truncations, sha512/256, and ripemd160 combinations
(including Bitcoin's hash160). This seat enumerates exactly that:
same middles, same frame, new hash lanes, with the spent sha256
lane retained only so dedupe is measured rather than asserted.

## Method

`tools/ci/check_131_mask.py`, pure stdlib, `harness.Harness(cap=
20000)`, exit via `harness.run(...)`. Not run locally; CI is the
judge. Output is counts/hits only — no middle, frame, candidate,
scalar or key is ever printed. On a hit the harness prints counters
plus a bare `HIT` and exits 2; the candidate is reproducible
privately from the deterministic generation order stated in the
script docstring.

**Admission (agent 130 §4, binding).** Only the 24 numbered
sources, identity middle (T1) only, exact-20 rule: natural 20, or
the declared first-20 of sources 15–20 (and first-20-of-maximal
for source 23 where it reaches 20 picks). No tiled extract is
admitted; a source variant that fails its gate (strict chunk
offset out of range, take-d base or no-wrap extract short of 20)
is dropped and counted, never repaired. Transforms, reversal and
separators are seat 135; head-slot rules seat 132; frame
placements seat 134 — none touched here.

**Sources 1–24 as implemented** (variants inside a numbered source
are the originating seat's own; per-family generated count in
parentheses, total 192):

| # | Source | Variants |
|---|---|---|
| 1 | Next-matching cont-fwd, take letter (074 A / 121) | 1 |
| 2 | Next-matching restart-per-anchor exclusive, take letter (074 A) | 1 |
| 3 | Next-matching cont-back, take letter (074 A) | 1 |
| 4 | Cont-fwd take next letter after match (123) | 2 (next_a, next_b pointer rules) |
| 5 | Per-anchor offset +(d+1), take letter (074 B) | 1 |
| 6 | Per-anchor offset +(d−1), take letter (074 B) | 1 |
| 7 | Char-level skip-d after anchor digit, take next char (074 B) | 1 |
| 8 | Local window within row, take letter (127) | 4 index rules idx0/idx1/end0/end1 |
| 9 | Local window within 26-cycle block, take letter (127) | 4 index rules |
| 10 | Local window within anchor's colour class, take letter (127) | 4 index rules |
| 11 | Chunk as offset from anchor, take pair (128) | 8 (first/second anchor × ± × strict/mod; strict drops counted) |
| 12 | Chunk as absolute pair index, take pair (128 abs_v) | 1 (values in range, no rescue) |
| 13 | Cursor-advance digit granularity (batches 11–12) | 12 (3 pools × base 0/1 × take/sorted order) |
| 14 | Cont-fwd from each anchor as start, take letter (129 A) | 20 (pointer at anchor, fixed sequence) |
| 15–17 | Take-d runs: next-d chars / next-d pairs / first-d of row, first-20† (074 C) | 1 each |
| 18 | Bucket first-appearance, all pairs, first-20† (074 D) | 1 |
| 19 | Bucket first-appearance, coloured pairs, first-20† (074 D) | 1 |
| 20 | Special-pair bucket, first-20† (126) | 2 (descending, reversed first-appearance; ascending excluded per agent 130) |
| 21 | Skip-count across pools, letter-take (124) | 12 (3 pools × 4 skip modes; the agent-130 cap) |
| 22 | Cont-fwd take digit of match (123) | 1 (equals source sequence by construction) |
| 23 | No-wrap / wrap-once, take letter (125) | 4 (NW/W1 × once/cycle; short variants dropped) |
| 24 | Token-position starts fwd + mirror starts back, take letter (129 B/C) | 47 + 60, deduped vs source 14 |

**Hash lanes (9)** over the 36 frame bytes, scalar = big-endian
digest integer, no padding invented for 20-byte digests:
`sha256`, `sha256d`, `sha512_trunc_head` (first 32 bytes),
`sha512_trunc_tail` (last 32), `sha512_256`, `ripemd160`,
`hash160 = ripemd160(sha256(frame))`,
`sha256_ripemd160 = sha256(ripemd160(frame))`,
`ripemd160_sha512 = ripemd160(sha512(frame))`.
RIPEMD160 comes from hashlib if it passes the published `abc`
vector, else the pure-Python fallback verified against published
vectors (seat 080's construction); the script prints which source
was used. A hashlib build without ripemd160 therefore cannot
silently skip those lanes.

**Controls, identical pipeline, counts separate, never merged:**
`control_M` / `control_G` / `control_N` (that letter's anchors and
digit sequence; colour window follows the anchor letter) and
`control_shuffled` (O anchors, grey digits shuffled with seed
20261211). Seat 139 owns the formal separation test; here controls
are the paired baseline agent 130 requires.

**Dedupe.** (a) Middles deduped within each family in generation
order before hashing; generated / dropped / unique / duplicate
counts printed per family. This is where source 24's start
collapse and source 14/24 overlap are measured. (b) Dedupe vs
seat 092: its frame36 constructions are reconstructed exactly
from `check_092_gen1.py` (36 unique picks × 24 leading-six sources
× 4 token/hash combos; agent 130 recorded 36 picks and 3,456
frame checks, and the script asserts the 36) and their scalars
seed the harness seen set, so any offer repeating a 092-checked
scalar is counted as a duplicate and not EC-checked again; the
seed does not consume this seat's cap. The script also prints how
many unique middles per family coincide with a 092 pick (count
only) — a coinciding middle under a new head/hash is still new
coverage, per agent 130. Cross-family scalar duplicates are
counted by the harness as usual.

## Overlap audit

- **Batches 11–13 E2** already checked `sha256(canonical frame)`
  for the cursor, scan, window, chunk and start middles among
  sources 1, 3, 4, 8–14, 21, 22, 24 (under T1/M0). That one lane
  is therefore partly spent; it is kept as the measured baseline
  and its repeats surface as harness duplicates only where the
  scalar was seeded (092) or generated earlier in this run —
  repeats of batch 11–13 E2 scalars are re-checked and counted in
  `checked`, which the coordinator should not read as new
  coverage. The other eight lanes are new for every middle.
- **Seat 092** framed its own picks (single-mutation scans, E
  rules, B/C/D) under 24 enumerated heads with
  sha256/sha256d/blake2s and a repaired-token sha256. Sources
  5–7, 15–19 overlap its B/C/D picks as middles, but under the
  canonical head and new hash lanes; exact scalar repeats are
  deduped by the seed above. Blake2s is not re-run here (not in
  this seat's roster line); it appears only inside the 092 seed.
- **Seat 074** hashed A–D extracts alone, never framed; no overlap
  beyond the middles themselves.
- Nothing here tests head-slot rules (132), each-char-twice
  filtering (133), other placements/lengths (134), passphrase
  forms (135) or decoding lanes (136).

## Candidates checked

0 locally. In CI: ≤ 8,640 offers (≤ 192 middles × 5 families × 9
lanes, before within-family dedupe and admission drops), cap
20,000 harness-enforced; exact generated/dropped/unique/duplicate/
checked counts are whatever CI prints.

## Hits

0 pending CI. Puzzle remains NOT SOLVED at this writing.

## Verdict

Inconclusive pending CI. The enumeration is the full agent-130
§4 middle list under the canonical frame and nine hash lanes,
with admission drops, within-family dedupe, 092 scalar dedupe and
paired controls all counted in-script, so a clean CI miss kills
exactly this cell — these 24 sources × canonical head × these
hash functions — and nothing wider: other heads (132), placements
(134), passphrase forms (135) and decoding lanes (136) remain
open by design. A hit in `real` with none in controls would
identify the middle source family and hash lane up to the printed
counters; a hit only in a control would indict the pipeline, not
the puzzle.

## Next

1. Coordinator: wire `check_131_mask.py` into CI with the rest of
   batch 14, one push per batch; report the CI verdict and the
   printed per-family counts (especially middles dropped under
   exact-20, duplicates vs the 092 seed, and checked) before any
   seat claims this cell closed.
2. Seats 132–140: admit middles only per agent 130 §4, reusing
   this seat's source enumeration and dedupe counts rather than
   re-deriving them.
