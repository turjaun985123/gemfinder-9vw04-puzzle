# Agent 225 — Before-match neighbour take: letter/pair preceding each match

Status: NOT SOLVED. Candidates checked locally: **0** (CI only, per law).
Expected in CI: **375 real encoding offers** (+31 literal-WIF offers at
length 52) and the same pipeline through 4 controls (384 encoding
offers each). Hits: **0 pending CI**. Verdict: **inconclusive
pending CI**.

## Hypothesis

Agent-195 §1A cell 5 (ranked residual grey-map cells; originally
agent-130 §3 item 4): the before-match neighbour take — letter/pair
immediately *preceding* each match in the continuous-forward
next-matching-digit scan — completing seat 123's after-match cell
(`next_a`/`next_b`). By-eye equally simple ("take the character
before the one the number names"); demoted in 130/195 only on wording
fit against the 2026-12-11 grey sentence ("which characters to take,
and in what order"). This seat runs it as the exact mirror of
check_123: identical fixed scan, lengths, transforms, mirrors,
encodings and controls, only the take moves to before the match, so
a null closes the neighbour-take axis symmetrically and a `real`-only
hit identifies the take rule against matched controls.

## Method

`tools/ci/check_225_grey.py`, pure stdlib,
`harness.Harness(cap=20000)`, exit via `harness.run(...)`. Not run
locally; CI is the judge. Counts/hits only in output; no candidate,
scalar or key is printed or recorded anywhere.

Fixed scan semantics (identical to seat 123, deliberately not
varied): continuous forward over the 525 pairs of `data/grid.txt` in
reading order, pointer starts at pair 0, wraps modulo 525, source
digit sequence (20 digits) cycles, each pick advances to the next
pair whose digit equals the next source digit.

Take semantics (this seat's axis), matched pair at index `idx`,
preceding pair `prev = (idx - 1) % 525` (wrapping; a match at pair 0
takes pair 524):

- **prev_letter_a** — letter of the preceding pair; pointer resumes
  after the **match** (`idx + 1`).
- **prev_letter_b** — letter of the preceding pair; pointer resumes
  after the **taken** pair (`idx`), so the matched pair may be
  re-scanned and re-matched if the next sought digit repeats it.
  That repetition is the declared semantics, not a bug.
- **prev_pair_a** — letter+digit of the preceding pair;
  `ceil(length/2)` picks truncated to length (as in 074/123);
  pointer resumes after the match.
- **prev_pair_b** — letter+digit of the preceding pair; pointer
  resumes after the taken pair (`idx`).

The a/b split mirrors 123's `next_a`/`next_b` resume ambiguity.
Honest degeneracy: grid letters run in one fixed 26-cycle, so the
preceding pair's letter is a fixed letterwise predecessor (grid-cycle
order, not alphabet order) of the matched letter — `prev_letter_*`
extracts are a fixed substitution of the take-matched-letter
extracts (074/121; the b rule also changes the pick sequence), and
their novelty is the encoding of that substituted string, not new
picks. `prev_pair_*` additionally carries the preceding pair's
digit, which no earlier take recorded.

Lengths 20/36/40/52. Transform/mirror/encoding, ROSTER2 canonical,
identical to 123: T1 identity; T2 lowercase; T3 lowercase + `0->o`;
T4 `O->0` first, then swapcase. M0 as extracted; M1 reversed.
E1 `sha256(extract)`; E2 `sha256(mask-frame)` (first 6 of extract
tiled + `9vw04` + extract tiled/truncated to 20 + `9vw04` = 36
chars); E3 `sha256(sha256(extract))`. Plus literal-WIF lane at
length 52 only (gate-failed counts printed for lengths 20/36/40; a
52-char string failing WIF shape/checksum is offered to the harness
`wif` lane and derives no scalar).

**Spent-cell audit (not claimed wholly new):** check_092 (seat 092)
already ran `scan(READING, GREY, length, take_offset=-1)` —
`prev_letter_a`, real grey source only, no controls — at length 20
under {identity, lowercase, reversed, repair, token affixes} ×
{sha256, sha256d, blake2s}, in its 36-char frame lane (24 fixed head
sources), and at length 52 under {identity, lowercase, reversed,
repair} × sha256 plus the literal-WIF gate. The exact combinations
coinciding with this cross are **excluded in-script** (asserted and
printed): real/`prev_letter_a`/length 20/(T1,M0),(T2,M0),(T1,M1) ×
E1,E3 (6 offers); length 52/same pairs × E1 (3) and the (T1,M0)
literal offer (1) — 10 excluded total. Everything else is new
relative to 092: `prev_pair_*` and both b resume rules entirely,
lengths 36/40, T3/T4 and remaining transform/mirror pairs, E2 with
the extract-derived head (092's heads were a fixed list; coincidental
equality of the extract's first 6 chars with one of those 24 heads
would make that single E2 offer a cross-seat duplicate — noted, not
excluded, as it cannot be settled without running the extract), and
all four controls. Seat 153's char-level preceding-char take is a
different cell (the char before a matched digit char is the matched
pair's own letter), as is seat 156's `take_before` on reversed
post/address pools; neither is re-run here.

Controls, identical pipeline, counts reported separately and never
merged into candidate totals: `control_M`, `control_G`, `control_N`
(that letter's 20 pair digits, reading order, as the sought-digit
sequence) and `control_shuffled` (`random.Random(20261211).shuffle`
of the grey digit list, asserted a permutation). Grey digits asserted
against `10219675314392290314`; each source asserted 20 digits.
Deterministic generation order: family `real`, `control_M`,
`control_G`, `control_N`, `control_shuffled`; within a family take
prev_letter_a/prev_letter_b/prev_pair_a/prev_pair_b × length
20/36/40/52 × transform T1–T4 × mirror M0/M1, literal-WIF offer then
encoding E1–E3, skipping the excluded 092 combinations — a hit is
reproducible privately from the printed counters alone. Hard cap
20,000 oracle checks (real+controls), harness-enforced.

## Evidence

- Mechanism prior: agent-195 §1A item 5; agent-130 §3 item 4;
  seat 123's after-match cell is the completed half. Author wording:
  HINTS.md (2026-12-11).
- Coverage boundary is exact, from reading
  `tools/ci/check_123_scan.py` (the mirrored pipeline) and
  `tools/ci/check_092_gen1.py` (`take_offset=-1` lane: lengths,
  transforms, hashes, frame heads, literal gate as audited above).
  Agent-195 lists this cell as never run; the audit above refines
  that — `prev_letter_a` was partially spent by 092 without controls
  or the full cross, and those exact offers are excluded rather than
  re-claimed.
- Expected CI accounting per family: 4 takes × 4 lengths × 4
  transforms × 2 mirrors × 3 encodings = 384 encoding offers, minus
  9 excluded 092 duplicates for real (375; controls 384 each); total
  1,911 encoding offers. Literal lane: 32 length-52 offers per
  family (31 real), 96 gate failures per family at lengths 20/36/40.
  Far under the 20,000 cap, so `truncated` must be 0. `duplicates`
  are expected (E2 frames coincide across lengths ≥ 20 — the frame
  uses only the extract's first 6 and first 20 chars; T1/T2/T4
  collide on extracts with no O/0) and are not a signal; the signal
  is only `hits` in `real` vs controls.
- No local evidence is claimed: the script was written, not run.
  Syntax, assertions and counts are unverified until CI.

## Candidates checked

0 locally. Expected pending CI: 375 real encoding offers + 31
literal-WIF offers (96 literal gate failures, 10 excluded 092
duplicates), and 384 encoding offers through each of
control_M/G/N/shuffled (cap 20,000).

## Hits

0 pending CI.

## Verdict

Inconclusive pending CI. A `real`-only hit solves the puzzle and
identifies the before-match take (a vs b distinguishes the resume
rule; letter vs pair distinguishes granularity). Hits 0 everywhere
kills exactly these before-match takes under continuous-forward
scan, lengths 20/36/40/52, T1–T4 × M0/M1 × E1–E3 — completing the
neighbour-take axis with seat 123, not the scan family as a whole
(agent-195 §1A cells 1–4, 6–9 remain separate seats).

## Next step

Coordinator wires `check_225_grey.py` into CI with the other
batch-23 seats (one push per batch), reports per-family counts,
literal offered/gate-failed and excluded-092 counts and hits
verbatim, plus the CI verdict and cumulative tally. No commit/push
by this seat.
