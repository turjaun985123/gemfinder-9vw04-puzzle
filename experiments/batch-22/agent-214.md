# Agent 214 — Census: mirror/dihedral reading extracts as fragments 29–40

**Status: NOT SOLVED. Candidates oracle-checked: 0. Hits: 0**
(census only; nothing here can hit). Script:
`tools/ci/check_214_census.py`, cap 20,000 distinct census objects,
counts only, no strings printed, not run locally — CI is the judge,
coordinator wires it. Sources read: `agents/ROSTER3.md` (batch 22,
seat 214), batch-16 README, agent 196 (census precedent), and the
batch-16 mirror scripts' declared generation (seats 151/153 core).

## What this seat does

Inventories the mirror/dihedral **reading extracts** as candidate
WIF fragments at every length `L = 29..40`, reporting
`F_clean(source, L)` = distinct Base58-clean fragments, with
M/G/N/shuffled controls on the identical pipeline, counted
separately and never merged. This feeds seat 216 (placement
pricing per extract family) and seat 220 (ranked fragment list);
it prices nothing and searches nothing itself.

Context, stated plainly so the census is not misread: batch 16
closed green, hits 0, and mirror demoted to imagery-only under
agent 160's pre-registered rule (two-record hint theme, no
operation/object named, 2026-12-11 depiction is
identity+duplication, mask translational not palindromic). This
census does **not** revive mirror. It exists because batch 22 is
a fragment census expansion: even a demoted family gets its
declared extracts counted at fragment lengths, so a later union
MITM either includes them at known cost or excludes them by a
recorded decision — not by omission.

**Pre-registered reading, fixed before any count exists**
(agent 196 discipline):

- `F_clean(real, L) > 0` is **not signal**. Charset passers are
  expected in real and controls alike; `F_clean` only sizes a
  later search. No control separation is required or claimed.
- `F_clean(real, L) = 0` closes length `L` **for this declared
  set only** — these readings, streams and shapings — and says
  nothing about other mirror mechanisms (below) or other lengths.
- Control `F_clean` values are the attribution baseline: if real
  and controls pass at similar rates, that is the expected null
  picture, not a disappointment and not a lead.
- A later MITM hit over the union including these fragments
  would be decisive regardless of controls; a null would close
  exactly the censused fragments at the placements actually run
  (seat 216 prices placements `p = 0..52-L`; this seat does not
  choose them).

## Declared generation

Identical pipeline for every source; generation order is source
(real, control_M, control_G, control_N, control_shuffled) ×
transform × method × shaping × length, fully deterministic.

- **Sources.** Real = grey O digits (asserted against the grid);
  control_M/G/N = that letter's 20 pair digits in original
  reading order; control_shuffled = grey digits shuffled with
  `random.Random(20261211)`. Source digits always come from the
  original grid (seat 153 convention). Seat 151's traversal-order
  map axis (digits re-read in the mirrored order) is declared
  out of scope — a known, named gap, not a silent drop; if seat
  220 wants it, it is a separate census line with its own count.
- **Readings.** The 7 non-identity dihedral transforms —
  rot90, rot180, rot270, flipH, flipV, transpose, anti — of both
  the pair grid (21×25 pairs) and the char grid (21×50 chars),
  row-major over the transformed grid. Dimension-swapping
  transforms give pair 25×21 / char 50×21; all preserve the full
  525 pairs / 1,050 chars (asserted by multiset equality, with a
  synthetic-matrix self-test pinning each transform's geometry).
  Identity is excluded: it is the batches 11–13 baseline and
  belongs to seats 211/213, not to mirror readings.
- **Streams.** 9 canonical extraction streams per reading, each
  exactly 40 chars — seat 153's methods extended to the fragment
  window, digit sequence cycling where more than 20 picks are
  needed (as seat 151's scan already cycled):
  pair cursor over letters base 0/1 (40 picks), pair cursor over
  pairs base 0/1 (20 picks), pair next-matching scan take-letter
  (40 picks) and take-pair (20 picks, same pick positions),
  char cursor base 0/1 (40 picks), char next-matching scan
  take-preceding-char (40 picks). Cursor semantics are the
  batches 11–12 canonical ones (start at pool index 0, advance
  by value+base mod pool length, take element). The extension
  past 20 picks is this census's declared construction: without
  it no 29–40 fragment exists at all, since the natural extracts
  are 10/20/40 chars. Prefixes of length ≤ 20 of the letter
  streams coincide with the spent natural extracts; the census
  objects here are lengths 29–40, which were never offered as
  fragments.
- **Shaping.** T1 identity, T2 lowercase, T3 lowercase + `0→o`,
  T4 `O→0` then swapcase (ROSTER2 canonical). Note the charset
  stakes, so clean rates are interpretable: Base58 excludes
  `0`, `O`, `I`, `l`; pair/char streams carry digits and the
  full letter cycle, so T1/T2 fragments must dodge `0` (and
  `O`/`I`/`l` by shaping), T3 repairs `0` but not `l`, T4
  converts `O` to the unclean `0`. Clean rate therefore varies
  by shaping by construction — another reason `F_clean` is
  inventory, not evidence.
- **Fragments.** Prefixes of each shaped 40-char stream at
  `L = 29..40` (take-length-as-prefix, seat 157 convention).
  No tiling, no suffixes, no sliding windows: a fragment is
  exactly what a longer reading extract would have started with.
  Suffix/window fragments would multiply the census by an
  undeclared axis; if wanted, they need their own seat.

**Declared exclusions** (batch-16 neighbours, not reading
extracts): reversed extracts and mirror doubling (152), mask /
mirror frames (155), reversed pools and passphrases (156),
mirror+skip-cipher and match-count scan (157), colour-partner
extracts (158), and the 2026-12-11 mirror image itself (159,
still NOT_RUN — image not in repo; nothing here substitutes for
archiving it). Chunk-value cursor variants (10-char natural
length in seat 153) are also excluded: extending 10 two-digit
chunk values to 40 picks would cycle the chunk sequence four
times, a construction nobody has declared.

## Accounting

7 transforms × 9 streams × 4 shapings × 12 lengths = **3,024
fragment offers per source, 15,120 over 5 sources**. Distinct
census objects are counted per source (the same string in real
and in a control is two source objects, as in seat 196), so
distinct ≤ offers = 15,120 < cap 20,000 and **truncated = 0 by
construction** — the script asserts the bound and prints
`truncated` rather than assuming it. No source can starve
another: the pipeline is balanced by design, which is why this
seat re-declares the 151/153 generation instead of capturing
all batch-16 scripts (their family structures are unbalanced —
e.g. seat 157's mirror_skip and seat 158's real-only colour
families have no control counterpart — and prefixing every
captured extract would blow the cap and truncate controls).

Output, counts only: per source × length (offers, distinct,
`F_clean`, clean rate), per source × grid (pair/char) × length,
per source × transform, source totals, and the grand total with
`oracle_checked=0 hits=0`. No fragment string appears in output,
logs or assertion messages; regeneration is deterministic from
the configs above.

For seat 216's use, the sizing input per length is exactly
`F_clean(real, L)`; the fragment measure at length `L` is
`2^(256 − L·log2 58)` before placement multiplicity (e.g.
`L=36` gives the familiar `2^45.113` of agents 190/196,
`L=40` gives `2^21.681`, `L=29` gives `2^86.119` — the short
end is inventory for completeness, not a runnable lane at any
plausible placement count, and seat 217 owns that frontier).

## Candidates checked / Hits

Oracle-checked: **0**. Census objects: counted by the script in
CI under the 20,000 cap, `truncated` printed (0 by construction).
Hits: **0** (no oracle contact; nothing here can hit).

## Next step

Coordinator: wire `check_214_census.py` into batch-22 CI and
report the per-source × length `F_clean` table, `truncated`, and
the CI verdict verbatim. Seat 216 prices placements from
`F_clean(real, L)`; seat 220 ranks this family against the other
batch-22 censuses on counts only. Do not read any clean passer
as mirror evidence — batch 16's imagery-only demotion stands
unless a later direct search hits.
