# Agent 123 — Next-matching-digit scan: take pair / digit / next-letter-after-match

Status: NOT SOLVED. Candidates checked locally: **0** (CI only, per law).
Expected in CI: **380 real encoding offers** (+31 literal-WIF offers at
length 52) and the same pipeline through 4 controls (380/380/380/384
encoding offers). Hits: **0 pending CI**. Verdict: **inconclusive
pending CI**.

## Hypothesis

Agent-066 ranked the find-next-matching-digit scan the leading
untested hand rule: read the grey digits `10219675314392290314` in
order, scan the grid forward, and each time a pair's digit equals the
next grey digit, take something from that match — "which characters
to take, and in what order" (author, 2026-12-11) read almost
literally, with the two `0`s, missing `8` and repeats all ordinary.
Check_074 family A tested that scan taking the matched **letter** or
**pair**, continuous-forward / restart-per-anchor / backward, lengths
20/36/40/51/52, through sha256 + literal-WIF only. Batch 13 splits
the remaining scan axes across seats: 121 continuous-forward
take-letter new lanes, 122 backward/restart, **123 (this seat) the
take semantics** — what exactly is copied at a match — under the
full ROSTER2 transform/mirror/encoding cross (T1–T4 × M0/M1 ×
E1–E3) that 074 never applied. A `real`-only hit identifies the take
rule; controls distinguish a grey-specific mechanism from a generic
scan artefact.

## Method

`tools/ci/check_123_scan.py`, pure stdlib,
`harness.Harness(cap=20000)`, exit via `harness.run(...)`. Not run
locally; CI is the judge. Counts/hits only in output; no candidate,
scalar or key is printed or recorded anywhere.

Fixed scan semantics (direction/start axes belong to seats 121/122/129
and are deliberately not varied here): continuous forward over the
525 pairs of `data/grid.txt` in reading order, pointer starts at pair
0, wraps modulo 525, source digit sequence (20 digits) cycles, each
pick advances to the next pair whose digit equals the next source
digit.

Take semantics (this seat's axis), matched pair at index `idx`:

- **pair** — take letter+digit of the matched pair;
  `ceil(length/2)` picks truncated to length (as in 074); pointer
  resumes after the match.
- **digit** — take the matched pair's digit; pointer resumes after
  the match. **Degenerate by construction**: the matched digit
  equals the sought digit, so the extract is exactly the source digit
  sequence cycled/truncated to length (asserted in-script). Included
  because 074 family A never offered it and it costs almost nothing;
  a hit here would be a digit-sequence passphrase hit, *not* evidence
  for the scan, and must be reported as such. Cross-seat overlap with
  earlier digit-sequence hashing is noted, not excluded.
- **next_a** — take the letter of the pair *after* the match
  (`PAIRS[idx+1]`, wrapping); pointer resumes after the **match**
  (`idx+1`), so the taken pair may be re-scanned for the next digit.
- **next_b** — same taken letter; pointer resumes after the **taken**
  pair (`idx+2`). The a/b split is the one genuine ambiguity in
  "take the next letter after the match, keep scanning": finger
  resumes where the match was, or where the copied letter was.

Lengths 20/36/40/52 (batch-13 roster lengths; 51 is not in this
batch's roster line — left to synthesis seat 130 if wanted).
Digit-first pair copy (`digit+letter` within the pair) is likewise
not registered here; noted as a residual for seat 130 rather than
invented mid-seat.

Transform/mirror/encoding, ROSTER2 batches 11–12 canonical:
T1 identity; T2 lowercase; T3 lowercase + `0->o`; T4 `O->0` first,
then swapcase. M0 as extracted; M1 reversed. E1 `sha256(extract)`;
E2 `sha256(mask-frame)` (first 6 of extract tiled + `9vw04` +
extract tiled/truncated to 20 + `9vw04` = 36 chars);
E3 `sha256(sha256(extract))`. Plus literal-WIF lane at length 52
only (gate-failed counts printed for lengths 20/36/40; a 52-char
string failing WIF shape/checksum is offered to the harness `wif`
lane and derives no scalar).

**New-lanes-only audit vs check_074:** 074 family A cont-fwd already
offered, for grey/M/G/N, take=pair at lengths 20/36/40/51/52 through
sha256 (= T1/M0/E1 here) plus literal-WIF at 51/52. Those exact
combinations are **excluded** in-script (per such family: 4 encoding
offers + 1 length-52 literal offer; exclusion count asserted and
printed). Everything else is new relative to 074: digit/next_a/next_b
entirely, and for pair all of T2–T4, M1, E2, E3 and combinations.
The shuffled control was not in 074, so nothing is excluded for it.
Take-letter is seat 121's axis and is not touched here; backward and
restart-per-anchor are seat 122's.

Controls, identical pipeline, counts reported separately and never
merged into candidate totals: `control_M`, `control_G`, `control_N`
(that letter's 20 pair digits, reading order, as the sought-digit
sequence) and `control_shuffled` (`random.Random(20261211).shuffle`
of the grey digit list, asserted a permutation). Grey digits asserted
against `10219675314392290314`; each source asserted 20 digits.
Deterministic generation order: family `real`, `control_M`,
`control_G`, `control_N`, `control_shuffled`; within a family take
pair/digit/next_a/next_b × length 20/36/40/52 × transform T1–T4 ×
mirror M0/M1, literal-WIF offer then encoding E1–E3, skipping the
excluded 074 combinations — a hit is reproducible privately from the
printed counters alone. Hard cap 20,000 oracle checks
(real+controls), harness-enforced.

## Evidence

- Mechanism prior: agent-066 (#1/A1–A2 pre-registration; A3/A4 are
  seats 122's restart/backward axes). Author wording and grey-digit
  provenance: HINTS.md (2026-12-11), agent-008.
- Coverage boundary is exact, from reading `tools/ci/check_074_greymap.py`
  family A: modes cont-fwd/restart-fwd/cont-back × take letter/pair ×
  lengths 20/36/40/51/52 × sources O/M/G/N, lanes sha256 + literal +
  decimal-scalar-from-digits (the last only fires on all-digit
  strings, which letter/pair extracts never are). No T2–T4, no
  mirror, no E2/E3, no shuffled control, no digit/next-letter take —
  precisely the lanes this seat adds, minus the excluded overlap.
- Expected CI accounting per family: 4 takes × 4 lengths × 4
  transforms × 2 mirrors × 3 encodings = 384 encoding offers, minus
  4 excluded 074 duplicates where applicable (real/M/G/N: 380;
  shuffled: 384); total 1,904 encoding offers. Literal lane: 32
  length-52 offers per family (31 after exclusion), 96 gate failures
  per family at lengths 20/36/40. Far under the 20,000 cap, so
  `truncated` must be 0. `duplicates` are expected (T1 = T2 = T4 on
  digit-only extracts; digit-take extracts repeat across lengths'
  prefixes under E2 tiling, etc.) and are not a signal; the signal
  is only `hits` in `real` vs controls, with the digit-take caveat
  above.
- No local evidence is claimed: the script was written, not run.
  Syntax, assertions and counts are unverified until CI.

## Candidates checked

0 locally. Expected pending CI: 380 real encoding offers + 31
literal-WIF offers (96 literal gate failures, 5 excluded 074
duplicates), and 380/380/380/384 encoding offers through
control_M/G/N/shuffled respectively (cap 20,000).

## Hits

0 pending CI.

## Verdict

Inconclusive pending CI. A `real`-only hit in pair/next_a/next_b
solves the puzzle and identifies the take semantics (next_a vs
next_b distinguishes the resume rule); a digit-take hit solves it
without evidencing the scan. Hits 0 everywhere kills exactly these
take semantics under continuous-forward scan, lengths 20/36/40/52,
T1–T4 × M0/M1 × E1–E3 — not the scan family as a whole (seats
121/122/124/125/129 own the neighbouring axes).

## Next step

Coordinator wires `check_123_scan.py` into CI with the other
batch-13 seats (one push per batch), reports per-family counts,
literal offered/gate-failed and excluded-074 counts and hits
verbatim, plus the CI verdict and cumulative tally. Seat 130
synthesis should record the residuals left open here: length 51,
digit-first pair copy, and next-pair (not just next-letter) after
match.
