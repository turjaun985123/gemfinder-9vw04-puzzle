# Agent 156 — Reversed pools and passphrases

Status: NOT SOLVED. Hits: 0 at writing (150/200 seats, hits 0).
Script `tools/ci/check_156_mirror.py` pre-registered, **not run
locally** (workspace law: CI is the judge); coordinator wires CI.
Counts below are pre-registered offer bounds, not results. No
candidate string, scalar, or key is printed anywhere; the token,
address, post text, and grid below are public puzzle data.

Seat: ROSTER2 batch 16 (mirror mechanisms), agent 156 — reversed
post text / reversed token / reversed address as pools and
passphrases, extended per brief to reversed grid strings. This is
reversal of the pool/passphrase itself, distinct from reversing an
extract (the M1 axis batches 11–12 already ran on forward pools).

## Reversed pools (generation order)

| Pool | Definition | Length |
|---|---|---|
| `rev_post267` | post-text-alnum pool of seats 109–112, reversed | 267 |
| `rev_token5` | `40wv9` (token `9vw04` reversed) | 5 |
| `rev_token_rep5` | `4owv9` (repaired token `9vwo4` reversed) | 5 |
| `rev_address42` | prize address reversed | 42 |
| `rev_grid_flat1050` | grid rows joined, whole string reversed | 1050 |
| `rev_grid_pairs1050` | grid pairs in reverse order, pair intact | 1050 |
| `rev_grid_letters525` | pair letters reversed | 525 |
| `rev_grid_digits525` | pair digits reversed | 525 |

Note: seat 072 hashed plain `4owv9` under both lanes; that exact
form is excluded as spent in the passphrase lane (coordinator fix
round after CI red run 48831452877: original assert/docs had the
reversal misspelled `4ovw9`; pool itself was computed by reversal).

## (a) Grey-map lane

Digit sources, identical pipeline, counts separate, never merged:
real grey O digits `10219675314392290314`, controls M/G/N (that
letter's pair digits, reading order), control shuffled
(`random.Random(20261211).shuffle` of the grey digit list).

**Cursor** (all 8 pools): cursor starts at pool index 0; for each
value `v`, advance by `v+base` modulo pool length, take the pool
element there. Axes: granularity digit (20 values, extract 20) /
pair (10 two-digit chunk values, extract 10) × base 0/1 × order
take/sorted × transform T1 identity, T2 lowercase, T3 lowercase +
0→o, T4 O→0 then swapcase (check_109 definitions) × encoding
E1 sha256(extract), E2 sha256(mask-frame: extract tiled to 6 +
`9vw04` + extract tiled/truncated to 20 + `9vw04`), E3
sha256d(extract). No mirror axis — pool reversal is this seat's
axis, and M1-of-reversed would blur into the spent forward-pool
mirror cells. No literal-WIF lane (extracts are 10/20 chars).
Offers: 8 × 2 × 2 × 2 × 4 × 3 = **768 per source**.

**Scan** (`rev_post267` and `rev_address42` only): pointer starts
at index 0; for each source digit `d` (order take/sorted), advance
forward wrapping to the next index `i` with `pool[i] == str(d)`;
take `pool[i+1]` (take-after, pointer → i+2) or `pool[i-1]`
(take-before, pointer → i+1), indices modulo pool length; extract
20, same T1–T4 × E1–E3. If any sought digit is absent from the
pool the extract is unavailable — counted as `scan_unavailable`,
never offered, no rescue rule. `rev_address42` contains no `0`,
so every source containing 0 (including grey and shuffled) is
unavailable there; `rev_post267` contains all ten digits and is
always available. Scan is deliberately not run on the grid pools
(forward scan of the reversed grid string is seat 122's
continuous-backward scan under another name) nor on the
token/letter pools (they lack the digits the predicate needs).
Offers: at most 2 × 2 × 2 × 4 × 3 = **192 per source**, at least
96 (rev_post267 alone).

Map total: at most 5 × 960 = **4,800 offers** (real ≤ 960,
controls ≤ 3,840).

**Spent-cell exclusion.** Batches 11–12 ran the *forward*
post-text pool cursor cube (base 0/1, digit/pair, T1–T4, M0/M1,
E1–E3), and likewise forward grid-letters and digit-stream pools.
Every pool here is reversed and the mirror axis is dropped, so no
cell coincides with a spent batch-11/12 cell at mechanism level.
A coincidental extract-string equality with a spent string is not
excluded; it would be an ordinary check, not new coverage, and
cannot be identified without printing candidates.

## (b) Passphrase lane

12 base strings, in order: reversed raw post text, `rev_post267`,
`rev_token5`, `rev_token_rep5`, `rev_address42`,
`rev_address42+rev_token5`, `rev_token5+rev_address42`,
`rev_address42+rev_token_rep5`, `rev_grid_flat1050`,
`rev_grid_pairs1050`, `rev_grid_letters525`, `rev_grid_digits525`.

Forms per base (28, exact): case identity/lower/upper/swapcase,
each as plain, 5-char chunks joined by space/dash/underscore,
10-char chunks joined by space, plain with 0→o, plain with O→0.
Lanes sha256 and sha256d per form: at most 12 × 28 × 2 = **672
offers**.

Control: the shuffled-text equivalent of each base (characters
shuffled with a fresh `Random(20261211)` per base, asserted a
permutation) through the identical form pipeline: at most **672
offers**. This lane has no digit source, so M/G/N controls do not
apply; shuffled-text is the declared equivalent control.

**Spent-form exclusion.** A generated form exactly equal to
`40wv9`, the reversed address, or the reversed grid-flat string
is counted as `excluded_spent` and not offered — seat 072 already
hashed those three plain strings under sha256 and sha256d.
Case/repair variants that collapse onto one of those strings are
excluded by the same string equality; the exact excluded count is
printed by CI. Other degeneracies (chunk joins on a 5-char base,
repairs with nothing to repair, case variants of an
already-lowercase string) are offered and surface as harness
duplicates, not hidden.

## Accounting

Total offers ≤ 4,800 + 1,344 = **6,144**, hard cap 20,000
(harness-enforced), so **truncated must be 0** by construction.
Oracle only (harness x-match + `tools/verify.py` parity confirm);
on a hit the harness prints counters plus a bare `HIT` and exits
2 — stop, reproduce privately from the deterministic generation
order recorded in the script docstring, never commit a key.

## Candidates checked

0 at writing. Pre-registered offers ≤ 6,144 (map real ≤ 960, map
controls ≤ 3,840, passphrase real ≤ 672, passphrase shuffled-text
control ≤ 672), minus `excluded_spent` forms and unavailable scan
extracts; duplicates/invalid counted by the harness in CI.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Pre-registration only; no verdict until CI runs. The seat's claim
to new coverage is narrow and stated: reversal applied to the
pool/passphrase before selection/hashing, which neither the
forward-pool cursor cube (11–12), extract-mirror axis, backward
grid scan (122), nor seat 072's plain reversed strings cover —
except the three plain forms explicitly excluded above. A null
closes reversed-pool cursor/scan and these 28 passphrase spellings
per reversed base; it says nothing about mirrored-glyph readings,
dihedral grid readings (151–153), or mirror-doubling (152).

## Next

Coordinator: wire `check_156_mirror.py` into CI, report the
verdict and per-family counters (incl. `scan_unavailable` and
`excluded_spent`) when it runs; on `HIT`, stop and follow the
no-key-in-repo law.
