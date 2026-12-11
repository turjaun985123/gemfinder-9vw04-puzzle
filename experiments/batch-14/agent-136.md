# Agent 136 — Mask preimage as hex/base58/base36/base62 decoding lanes

Status: NOT SOLVED. Candidates checked locally: **0** (CI only, per law).
Expected in CI: ≤750 forms, ≤3,750 gate evaluations, ≤17,250 scalar
offers under the hard cap of 20,000 (real + controls), truncated 0 by
construction. Hits: **0 pending CI**. Verdict: **inconclusive pending
CI**.

## Hypothesis

Batches 11–13 treated the 36-char mask frame
(`head6 + 9vw04 + middle20 + 9vw04`) as a passphrase: E2 is
`sha256(frame)`. This seat tests the other reading of the same string:
the frame (or the 20-char middle alone) is itself an **encoded
integer** — hex, base58, base36 or base62 text — and the scalar is
the decoded value, its byte reversal, or a hash of the decoded bytes.
ROSTER2 seats 136 for hex/base58/base36 "validity gates first"; the
seat brief adds base62. Gates therefore run before any scalar lane
and are counted per decoding, so a lane that cannot pass — or cannot
fail — is a reported census result, not a silent zero.

## A priori gate facts (asserted in-script, not results)

| Decoding | Frame with literal `9vw04` | Repaired frame `9vwo4` | Middle alone |
|---|---|---|---|
| hex | **impossible**: `v`/`w` (either case) are not hex digits, in both token slots, for every middle | impossible, same reason | selective: passes only if all 20 chars are `0-9a-fA-F` (digit middles pass by construction) |
| base58 | **impossible**: token `0` is outside the Bitcoin base58 alphabet | selective: passes iff head+middle contain no `0`/`O`/`I`/`l` | selective, same excluded set |
| base36 (`0-9a-z`, case-insensitive) | always passes | always passes | always passes |
| base62 (`0-9A-Za-z`; alt order `0-9a-zA-Z` also run) | always passes | always passes | always passes |

Every middle admitted below is alphanumeric by construction, so the
base36/base62 gates pass 100% for real and controls alike: those
gates carry **no separation signal**, only their scalar lanes test
anything. The informative censuses are the hex-middle and
base58 (repaired-frame and middle) pass rates, real vs controls.
Anyone later claiming "the frame is base36/base62" from a gate pass
is claiming a tautology; only a hit would mean something.

## Method

`tools/ci/check_136_mask.py`, pure stdlib, `harness.Harness(cap=20000)`,
exit via `harness.run(...)`. Not run locally; CI is the judge.
Counts/hits only in output; no candidate, scalar or key is printed or
recorded anywhere. Grey digits `10219675314392290314` asserted
in-script against the O pairs; a decode self-test (known vectors,
both base62 orders, token gate facts above, `harness.derive` hex
parity) must pass before any candidate is trusted.

**Middles (30 per source, agent-130 admission: exact-20 or declared
first-20, identity/T1 only, deduped within source before lanes,
duplicates and dropped-short counted, never tiled):**

- Tier 1: next-matching cont-fwd / cont-back / restart-per-anchor
  take-letter; cont-fwd take-next-letter; per-anchor `+(d+1)`,
  `+(d-1)`, char-level skip-`d`; local-window index-`d` (0-based)
  within row / 26-cycle block / colour-special (M/G/N/O) class;
  two-digit chunk as absolute pair index and as offset from the
  chunk's first anchor, pair take (10 × 2 = 20 chars).
- Tier 2: take-`d` runs (next chars / next pairs / first-`d` row
  chars, declared first-20, dropped if short); bucket
  first-appearance order over all pairs and over coloured pairs
  (first-20); cont-fwd take-digit; cursor-advance, digit
  granularity, pools grid-letters / alphabet-cycle / digit-stream ×
  take/sorted order × base 0/1 (12 sources).
- Not admitted here: agent-130 families owned by other seats or
  needing their stated rules (124 skip-across-pools, 125 no-wrap,
  126 bucket-over-special, 129 start families, post-text cursor).
  Their middles are not silently approximated.

**Forms per unique middle (5):** `frame36` (head6 = `middle[:6]`,
canonical E2 shape), `frame36_repaired` (both tokens `9vwo4`),
`frame36_lower`, `middle20`, `middle20_lower`. Lowercase forms are
decoding-case lanes (base62 is case-sensitive, base36 is not — the
base36 lower/identity pair is an expected duplicate, counted by the
harness), not seat-135 passphrase forms. No separators, reversal or
head variants: seats 132/134/135 own those axes.

**Decodings per form (5), gate first, alphabets frozen in the
script:** hex (even length), base58 (Bitcoin alphabet, leading `1`
= zero byte), base36 (case-insensitive, leading `0` = zero byte),
base62 `0-9A-Za-z`, base62_alt `0-9a-zA-Z` (same gate, different
value — both orders closed in one seat instead of shopped later).

**Scalar lanes per passed gate (4):** direct decoded integer,
byte-reversed decoded integer, `sha256(decoded bytes)`,
`sha256d(decoded bytes)`. Plus `harness.derive` lanes per form:
`utf8be` / `utf8le` (the base256 reading — 36-char forms exceed the
curve order and count as invalid; **no modulus rescue anywhere in
this seat**) and `decimal` when the form is all digits.
`harness.derive(form, "hex")` is asserted equal to the direct hex
lane rather than offered twice.

**Overlap audit:** `sha256(frame)` (E2) and `sha256(middle)` (E1)
are spent in batches 11–13 and are **not** regenerated; hashing the
form string further is seats 131/135. Hashing *decoded bytes*,
direct/reversed decoded integers, and the utf8be/utf8le lanes (no
earlier `check_*.py` uses them) are new. Same middles as other
batch-14 seats are not overlap: the lanes differ, and agent 130
pre-registered exactly that division.

**Controls, identical pipeline, counts separate, never merged:**
`control_M` / `control_G` / `control_N` (that letter's digits and
anchors) and `control_shuffled` (grey digits shuffled,
`random.Random(20261211)`, O anchors).

**Bound:** unique middles ≤30/source → forms ≤150/source (750
total) → gate evaluations ≤3,750 → scalar offers ≤4 per passed gate
+ 3 harness lanes per form ≤15,000 + 2,250 = **17,250 < 20,000**
cap, so `truncated` must be 0; a nonzero truncation in CI is a bug
report, not a result. Checked ≤ offers, less duplicates (expected:
base36 case pairs, cursor/bucket collisions, digit-middle lanes)
and invalids (utf8 36-char forms, any zero decoded value).

## Candidates checked

0 locally. In CI: the harness `checked` total (≤17,250 offers),
reported per family with gate pass/fail per decoding; control counts
separate, never merged into the real total.

## Hits

0 pending CI. Puzzle remains NOT SOLVED unless CI prints the bare
`HIT` line (exit 2), in which case the candidate is reproduced
privately from the deterministic generation order documented in the
script header — never from CI output, and never committed.

## Verdict

Pending CI. What is already settled without a run: hex-frame and
literal-token base58-frame readings of the mask are **dead by
alphabet**, for every possible middle — no extraction rule can rescue
them, and batch-14 synthesis (seat 140) should record them as closed
by construction, not as null results. Base36/base62 frame readings
are the opposite: unfalsifiable by gate, testable only by hit, and
their direct scalars sit far below the curve order (~186/~214 bits
for 36 chars), so a hit there would also imply a small-scalar
construction the BSGS seats can cross-check. The genuinely selective
cells are hex-middle, base58-middle and base58-repaired-frame; their
real-vs-control pass rates are the census to read first when CI
lands. A clean miss closes direct/reversed/decoded-hash scalar lanes
for these 30 middle mechanisms × 5 forms only — not decoding lanes
over middles this seat did not admit, and not seat 132/134/135's
frame variants under these decodings.

## Next

1. Coordinator: wire `check_136_mask.py` into batch-14 CI (one push
   per batch), report the verdict and per-family gate census;
   truncated must read 0.
2. Seat 140 synthesis: record hex-frame and literal base58-frame as
   closed-by-alphabet; base36/base62 gates as non-separating.
3. Only if a selective gate (hex/base58) passes for real at a rate
   controls do not match: extend decoding lanes to the unadmitted
   agent-130 middle families before any new decoding alphabet
   (base64 etc. is not rostered and stays out).
