# Agent 124 — Skip-k-then-take scan across pools (continuous cursor)

Status: NOT SOLVED. Candidates checked locally: **0** (CI only, per law).
Expected in CI: **1,920 real encoding offers** (+160 literal-WIF offers,
480 literal gate failures, decimal lane on all-digit extracts) and the
same pipeline through each of 4 controls; ≤11,040 offers total, hard
cap 20,000. Hits: **0 pending CI**. Verdict: **inconclusive pending CI**.

## Hypothesis

Agent-066 ranked find/count/take rules a human can do with a finger as
the most author-plausible grey-map family; its #2 was "at each grey
pair, skip `d` pairs, take the next one". ROSTER2 batch 13 seat 124
asks the scan form: grey digit = count to skip, then take — skip-`d`,
skip-`d+1`, skip-`d-1` — across pools. A hit in `real` with no hit in
controls identifies pool + skip mode + shaping + lane exactly; a clean
miss kills this continuous-scan enumeration only.

## Coverage audit first: what check_074 B-family already ran

Agent-066 family B, as implemented in `tools/ci/check_074_greymap.py`,
was **per-anchor only**, and none of its exact strings is regenerated
here:

- Flat `+(d+1)` from each source letter's own pair (= skip `d` after
  the anchor, take next), flat `+(d-1)` (count anchor as first; `d=0`
  takes the pair before), row-strict `+(d+1)` (pick dropped if it
  leaves the anchor's 25-pair row) — each taking letter / digit /
  pair — plus char-level skip-`d`-chars after the anchor digit.
  10 variants/source.
- Bases ≤20 picks, **tiled/truncated** to lengths 20/36/40/51/52.
- Lanes: literal WIF if valid shape, **else** sha256 (never both),
  plus decimal scalar for digit takes. No transforms, no mirror, no
  mask-frame, no double-hash.
- Sources O (real) + M/G/N controls. **No shuffled-grey control.**
- Grid pairs only: no post-text, alphabet-cycle, or digit-stream
  pool as a scan target, and no continuous cursor (every pick
  restarted from its own anchor).

So the new lanes in this seat are exactly the complement: continuous
cursor, five pools, continuation (not tiling) to length, canonical
transform/mirror/encoding shaping, shuffled control added.

## Method

`tools/ci/check_124_scan.py`, pure stdlib,
`harness.Harness(cap=20000)`, exit via `harness.run(...)`. Not run
locally; CI is the judge. Counts/hits only; no candidate, scalar or
key is printed or recorded.

- **Cursor:** `pos` starts at pool index 0 (next unread element). For
  each source digit `d`, cycling: skip `k` elements starting at
  `pos`, take the next element, `pos` moves just past it, all modulo
  pool length. Keep scanning until the extract reaches the target
  char length (pair elements may overshoot by one char, truncated).
- **Skip modes (4):** `skip_d` (`k=d`), `skip_dplus1` (`k=d+1`), and
  `skip_d-1` in both of its `d=0` readings — `skip_dminus1_clamp`
  (`k=max(d-1,0)`, skip none; the hand-natural reading, agent-066
  constraint 1) and `skip_dminus1_wrap` (`k=d-1`, so `d=0` takes the
  element just before `pos`). Running both avoids silently choosing
  the one free decision the roster wording leaves open.
- **Pools (5, batches 11–12 definitions):** grid letters (525), grid
  pairs as 2-char elements (525), post-text-alnum (267, seat 109
  definition), alphabet-cycle `TUVWYZROBMJKHLXQNPACDEFGIS` (26,
  seat 113; the continuous form is also agent-066's cumulative cycle
  skip, its E2), grid digit-stream (525). Pool sizes asserted.
- **Lengths:** 20 / 36 / 40 / 52 chars, reached by continuing the
  scan with digits cycling — never by tiling a 20-pick base (074's
  completion, deliberately not repeated). Lengths of one
  pool/skip are nested prefixes: one mechanism for multiplicity,
  not four independent ones.
- **Shaping:** canonical ROSTER2 transforms T1 identity, T2
  lowercase, T3 lowercase + `0->o`, T4 `O->0` then swapcase; mirror
  M0 as-is / M1 reversed.
- **Lanes per shaped extract, in order:** literal-WIF (length 52
  only here; 480 gate failures per source counted and printed, not
  oracle-checked), decimal scalar if the shaped extract is all
  digits (in practice the digit pool; ≤128 offers/source), then
  E1 sha256(extract), E2 sha256(mask-frame: head-6 tiled +
  `9vw04` + middle-20 tiled/truncated + `9vw04`), E3
  sha256(sha256(extract)).

**Relation to batches 11–12, stated plainly:** taken index `i` here
is `sum(k_0..k_i)+i`, so unclamped skip-`d-1` / skip-`d` /
skip-`d+1` extracts sit exactly one pool position before the
cross-product cursor extracts at base 0 / 1 / 2. They are near
neighbours of the 960-combination cross-product, not duplicates of
it (different start convention: pool[0] is skippable/takable, cursor
rests past the taken element), and skip-`d+1`'s step size was never
in batches 11–12 at all. Lengths 36/40/52 by continuation and the
literal/decimal lanes are likewise outside that enumeration.

**Controls, identical pipeline, reported separately, never merged:**
`control_M`, `control_G`, `control_N` (that letter's pair digits,
reading order) and `control_shuffled`
(`random.Random(20261211).shuffle` of the grey digits, asserted a
permutation). Grey sequence asserted against
`10219675314392290314` from the O pairs in-script.

**Counts:** per source 5 pools × 4 skip modes × 4 lengths × 4
transforms × 2 mirrors = 640 shaped extracts (asserted), 1,920
encoding offers, 160 literal offers, 480 literal gate failures.
Total offers ≤11,040 across 5 sources, under the 20,000 cap, so
`truncated` must be 0. Duplicates are expected and deduped by the
harness (T1=T2=T4 on digit extracts; E2 of a longer M0 extract
repeats E2 of its 20-char prefix) — not a signal. Deterministic
generation order: family `real`, `control_M`, `control_G`,
`control_N`, `control_shuffled`; within a family pool
letters/pairs/post/alphabet/digits × skip mode as listed × length
20/36/40/52 × transform T1–T4 × mirror M0/M1 × lane
literal/decimal/E1/E2/E3 — a hit is reproducible privately from the
printed counters alone.

## Evidence

- Agent-066 #2/B pre-registration and the 074 implementation (audit
  above) bound what is already dead: per-anchor skip forms with
  tiled completion, sha-or-literal lane. This seat spends nothing
  re-checking those strings.
- Structural caveat carried from agent-066: per-anchor letter takes
  were cycle-forced; the continuous cursor is not — taken letters
  depend on cumulative skips, so any letter (incl. V/W) is reachable
  in the letters/pairs/post pools. The alphabet pool remains
  letters-only and the digit pool digits-only by construction;
  their lanes are stage-F/H (hash/decimal), not literal WIF.
- No local evidence is claimed: the script was written, not run.
  Syntax, assertions and counts are unverified until CI.

## Candidates checked

0 locally. Expected pending CI: 1,920 real encoding offers + 160
literal offers + ≤128 decimal offers, same through each of 4
controls (≤11,040 offers total, cap 20,000).

## Hits

0 pending CI.

## Verdict

Inconclusive pending CI. A `real`-only hit solves the puzzle and
identifies the mechanism; hits 0 everywhere kills exactly this
enumeration — continuous skip-`d-1`/`d`/`d+1`-then-take (both `d=0`
readings) over the five pools at lengths 20/36/40/52 under canonical
shaping and E1–E3/literal/decimal lanes — and nothing broader
(per-anchor forms were already 074's; restart/start-point variants
are seats 122/129, no-wrap seat 125).

## Next step

Coordinator wires `check_124_scan.py` into CI with the other
batch-13 seats (one push per batch), reports per-family counts,
literal gate-failure and decimal-offer counts and hits verbatim,
plus the CI verdict and cumulative tally. If hits are 0, do not
re-run this scan under renamed axes; the remaining scan semantics
belong to seats 121–123 and 125–129.
