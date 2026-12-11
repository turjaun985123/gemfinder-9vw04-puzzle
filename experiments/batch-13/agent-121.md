# Agent 121 — Next-matching scan, continuous forward, take letter: new lanes only

Status: NOT SOLVED. Candidates checked locally: **0** (CI only, per law).
Expected in CI: **464 encoding offers** (92 real + 92 each M/G/N
control + 96 shuffled) plus ≤36 literal-WIF gate evaluations at
length 52, hard cap 20,000. Hits: **0 pending CI**.
Verdict: **inconclusive pending CI**.

## Hypothesis

Agent-066's rank-1 grey-map rule (family A1): read the grey digits
in order; scanning the 525 grid pairs forward, each time a pair's
digit equals the next grey digit, take its letter and keep scanning
(digit sequence cycles; scan wraps). It is the simplest reading of
the author's 2026-12-11 hint ("which characters to take, and in
what order"), treats the two `0`s, the missing `8` and the repeats
in `10219675314392290314` as ordinary, escapes grid alternation,
and extends naturally past 20 picks. Lengths here: 20 (mask-middle
core), 36 (mask length), 40 (mirror-doubling length), 52 (WIF
length) — each a prefix of the 52 extract, since the scan is
continuous. This seat does **not** re-run the base lane batch 08
already killed; it runs only the encoding/transform/mirror lanes
around it that no earlier seat touched (audit below).

## Overlap audit (074 / 092) — what is excluded, what is new

**check_074_greymap.py, family A `cont-fwd` take-letter** already
ran, for sources O (grey), M, G, N at lengths 20/36/40/51/52:
`sha256` of the exact uppercase unmirrored extract — i.e. this
seat's **T1/M0/E1** — and the **literal-WIF lane at 52 T1/M0**
(checked if valid shape, else that same string fell through to the
hash lane; either way the lane is spent). Both are **excluded in
code** for `real`/`control_M`/`control_G`/`control_N` and counted
as `excluded_overlap` (5 per such family: 4 lengths × E1 + 1
literal). 074 had no shuffled source, so `control_shuffled` keeps
those lanes — its only asymmetry (+4 E1 offers, +1 literal gate).
074's other modes (`restart-fwd`, `cont-back`, take-pair) and
families B/C/D are seats 122/123 territory and untouched here;
length 51 is not in this seat's pre-registration and not run.

**check_092_gen1.py** explicitly did **not** regenerate the base
scan ("checked in 074/078, deliberately NOT regenerated"). Its
standalone (20), frame36 and extend52 lanes run on single-mutation
scans (column-major / row-mirror traversal, reversed digit order,
inclusive/restart pointer, take-offset ±1, start-at-first-O,
coloured-only / non-coloured eligibility), agent-066 E picks and
B/C/D picks — never on the continuous-forward base extract at any
length. Same transform/hash *types* on different strings are not
overlap; no 092 lane is regenerated or excluded here. (Its
row-mirror *traversal* is also not this seat's M1 extract reversal,
and its frame head sources are not the canonical E2 head.)

**New in this seat, therefore:** E2 (mask-frame) and E3 (double
hash) at T1/M0; E1/E2/E3 under T2–T4 and/or M1; literal WIF at 52
under T2–T4 and/or M1; the entire shuffled-control pipeline;
token-gate census (below). Canonical T/M/E definitions are reused
verbatim from the ROSTER2 batches 11–12 pre-registration for
comparability (those seats' cursor-walk extracts are a different
selection semantics, not this scan).

## Method

`tools/ci/check_121_scan.py`, pure stdlib,
`harness.Harness(cap=20000)`, exit via `harness.run(...)`. Not run
locally; CI is the judge. Counts/hits only in output; no candidate,
scalar or key is printed or recorded anywhere.

- **Scan:** pointer at pair 0; per digit (cycling), advance forward
  wrapping to the next pair with that digit, take its letter,
  pointer moves past the match. Lengths 20/36/40/52.
- **Transform:** T1 identity; T2 lowercase; T3 lowercase + `0->o`;
  T4 `O->0` first, then swapcase (ROSTER2 ruling).
- **Mirror:** M0 as-is; M1 reversed.
- **Encoding:** E1 `sha256(shaped)`; E2 `sha256(mask-frame)` where
  mask-frame = first 6 of shaped tiled + `9vw04` + shaped
  tiled/truncated to 20 + `9vw04` = 36 chars; E3
  `sha256(sha256(shaped))`. Plus literal-WIF lane at length 52
  (gate-failed counted, not oracle-checked).
- **Token gates (census only):** per shaped string, counts of
  full-token (`9vw04` or repaired `9vwo4`, any case), `vw` bigram
  (any case) and v-and-w-present. Reported per family; never used
  to suppress an oracle check — a token-free extract can still be
  the passphrase stage, and the E2 frame contains the token by
  construction, so gating on it would be circular. Structurally,
  letter-only extracts (T4 adds only `0`) contain no `9`, so
  `token_full_gate` must print 0; the bigram/v-and-w counts are the
  informative separation statistic vs controls.
- **Controls:** `control_M`/`control_G`/`control_N` = that letter's
  pair digits in reading order, identical pipeline;
  `control_shuffled` = `random.Random(20261211).shuffle` of the
  grey digits. Counts separate, never merged into candidate totals.
- **Deterministic order:** family real, M, G, N, shuffled; within a
  family length 20/36/40/52 × T1–T4 × M0/M1 × E1–E3, then the
  length-52 literal gate — a hit is reproducible privately from
  the printed counters alone.

Expected accounting, asserted in-script: 32 shaped strings per
family; encoding offers 92 (real/M/G/N) / 96 (shuffled) = 464
total; literal gate evaluations 7/8 per family (≤36 total, offers
only on gate pass); `truncated` must be 0 under the 20,000 cap.
Known degeneracies the harness will count as `duplicates`, not
signal: T3 ≡ T2 exactly on letter-only extracts (no `0` to
repair); E2/M0 frame depends only on the first 20 chars, so
lengths 36/40/52 repeat the length-20 frame per transform (length
still separates via E1/E3/literal); T4 ≡ T2 on any extract with no
`O`. Effective distinct checks will therefore be well under 464 —
that is the honest size of the new-lane neighbourhood, not a bug.

## Evidence

- Mechanism prior: agent-066 ranking #1/A1 and its pre-registered
  spec; ROSTER2 batch 13 seat 121 fixes this slice.
- Coverage boundaries read directly from `check_074_greymap.py`
  (family A modes/takes/lengths/sources, literal-else-hash lane)
  and `check_092_gen1.py` (base scan deliberately not regenerated;
  mutation list) — audit above is from source, not summaries.
- No local evidence is claimed: the script was written, not run.
  Syntax, assertions and counts are unverified until CI.

## Candidates checked

0 locally. Expected pending CI: 92 real encoding offers + literal
gate (7 evaluations), same through M/G/N controls, 96 + 8 through
shuffled; 464 encoding offers total, cap 20,000.

## Hits

0 pending CI.

## Verdict

Inconclusive pending CI. A `real`-only hit solves the puzzle and
identifies the exact transform/mirror/encoding lane; hits 0
everywhere kills exactly this neighbourhood — continuous-forward
take-letter scan at 20/36/40/52 under canonical T1–T4 × M0/M1 ×
E1–E3 (+52 literal) — and, combined with 074, closes the base
scan's full canonical lane cross-product. It says nothing about
restart/backward/pair-take semantics (seats 122–123) or
non-canonical frames (batch 14).

## Next step

Coordinator wires `check_121_scan.py` into CI with the other
batch-13 seats (one push per batch), reports per-family counts,
excluded-overlap and token-gate counts and hits verbatim, plus the
CI verdict and cumulative tally. Do not re-run T1/M0/E1 for O/M/G/N
under renamed axes — 074 spent it.
