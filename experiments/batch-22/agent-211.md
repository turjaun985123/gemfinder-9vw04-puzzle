# Agent 211 — Fragment census: grey extracts at lengths 29–40, F_clean recount per length

**Status: NOT SOLVED. Candidates oracle-checked: 0. Hits: 0**
(no oracle contact in this seat; census objects are counted
separately by the script). Script: `tools/ci/check_211_census.py`,
cap 20,000 distinct census objects, counts only, not run locally —
CI is the judge, coordinator wires it. Context read: ROSTER3
batch 22, agent 196 + `check_196_synth.py`, batch-21 README
(MITM synthetic proven, real candidates 0). Baseline from seat
196 at length 36 only: real F_clean tier12 = 66, grand = 169,
controls equal or higher — no separation, as pre-registered there.

## What this seat does

Extends the seat-196 census from length 36 to every length
29–40, over grey-extract semantics **already declared** in prior
scripts. No new semantics are invented: each declaring seat
script's own `main()` is run with its harness class replaced by
a capture stub (the seat-196 reconstruction method), so the exact
declared configs, transforms, mirrors and source constructions
generate the strings and nothing is oracle-checked.

Semantic groups captured:

- **cross** — seats 101–120, batches 11–12 cursor cross-product.
- **scan** — seats 121–129, batch 13 scan/selection semantics.
- **mask** — seats 131–136 and 139, batch 14 mask frames/middles.

Excluded, labelled in the script output rather than silently
skipped: mirror seats 151–159 (seat 214's partition), post-text /
token-frame extracts (seat 215), pre-harness seats 074/075/092/093
(no capture-stub interface; their families were partitioned into
and superseded by seats 101–129), and rainbow/generator/shanks/
MITM scripts (not grey-extract semantics).

Two tiers, reported separately throughout:

- **Tier A, exact:** strings offered by a declaring seat at
  length 29–40 exactly as offered, deduped per group/source/
  length (lane repeats collapse). Declared lengths concentrate
  at 32/36/40, so other lengths may be empty in this tier — that
  emptiness is itself the exact-declared record, printed per
  length, not filled in.
- **Tier B, prefix:** length-L prefixes (29 ≤ L ≤ 40, L < len)
  of distinct captured strings of length 36–64. Nested-prefix
  length semantics are declared by seats 121/122/125/129
  (lengths are prefixes of one longer extract), so reading the
  same declared extract at an undeclared length is the same
  semantics, not a new config. Tiling a 20-char extract up to
  29–40 is **not** generalised: it enters only where a seat
  itself offered the tiled length.

`F_clean(L)` = distinct length-L strings whose characters are
all Base58 — the only charset gate for an interior WIF fragment
(seat 190). The script prints, counts only: per tier × group ×
source × length rows (non-empty), the headline union recount per
tier × source × length for **all** lengths 29–40, combined A+B
per source × length, offer counts, and totals with
`oracle_checked=0`. Controls M/G/N/shuffled are captured where
the declaring seat offers them, reported separately and never
merged; seat 212 owns the dedicated control census.

**Cap and truncation.** 20,000 distinct census objects total,
admitted in pre-declared order: tier A before B; within a tier
real, control_M, control_G, control_N, control_shuffled; then
length 29–40. Real is therefore admitted before any control and
exact-declared objects before prefix-derived ones. Objects
beyond the cap are counted per tier/source/length as
`truncated` and printed; every `F_clean` is over admitted
objects with `distinct_generated` alongside, so truncation can
never masquerade as a zero. If truncation bites, it bites
controls and tier B first, by construction.

## Pre-registered reading, fixed before any count exists

- This is a **sizing census, not a signal test.** Seat 196
  already established that Base58-clean passers occur in real
  and controls alike at length 36 (controls higher). The same
  expectation holds per length here: `F_clean(L) > 0` at any
  length, in any tier, is not evidence for that length or
  semantics, and no real-vs-control separation claim may be
  drawn from this seat (seat 212 is the control seat; even
  there, separation would need its own pre-registration).
- What the recount **does** decide is the input size for later
  fragment pricing: seats 216 (placement pricing per family)
  and 217/218 (shorter/longer fragment cost frontier) consume
  `F_clean(L)` per length, tier and group. Shorter fragments
  are cheaper to attain but carry a larger completion measure;
  the per-length table is what makes that trade-off computable
  instead of guessed. Tier A and tier B must be priced
  separately — B is a length-reading of declared extracts, A
  is what was literally declared — and combined A+B is the
  union input if a later run chooses both.
- `F_clean(L) = 0` for real at some length (with
  `truncated = 0` for that cell) closes only that cell: no
  captured declared extract of that length/tier can be an
  interior WIF fragment. It says nothing about other lengths,
  undeclared configs, mirror/post-text families (seats
  214/215), or preimage forms.
- Length-36 cells here will **not** reproduce seat 196's
  66/169 exactly, by construction: 196's tiers (E2-frame
  exclusion, canonical repaired frames, head/placement
  extensions) are a different partition from this seat's
  exact-offer/prefix tiers over a wider seat set. A mismatch
  is expected and is not a discrepancy to chase; 196 remains
  the headline for its own declared scope.

## Limits

- Capture inherits each declaring seat's own exclusions
  (overlap audits removed some lanes before offering); a string
  a seat deliberately did not offer is absent here. The census
  is of declared-and-offered semantics, which is the
  pre-registered scope, not of every string those semantics
  could produce under undeclared parameters.
- Scalar offers (hash/decimal lanes) are counted as
  `scalar_offers_ignored` and never censused: they are not
  fragment strings.
- No placement, attainability or MITM cost is computed here;
  that is seats 216–218, gated on this recount and on the
  batch-21 solver readiness verdict (design ready, real run
  NO-GO until CI gates).

## Candidates checked / Hits

Oracle-checked: **0**. Census objects: counted by the script in
CI under the 20,000 cap, `truncated` printed per cell. Hits:
**0** (no oracle contact; nothing here can hit).

## Next step

Coordinator: wire `check_211_census.py` into batch-22 CI and
report the per-length union `F_clean` lines (tier A, tier B,
combined A+B; real first, controls alongside), any
`truncated > 0` cells, and the CI verdict verbatim. Seats
212–215 then fill the control/scan/mirror/post-text partitions
and 216–218 price placements and the length frontier from
these counts.
