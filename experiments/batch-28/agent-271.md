# Agent 271 — Base conversions of the digit stream (capped, controls)

**Status: NOT SOLVED. Candidates checked locally: 0. Hits: 0
(cumulative, unchanged). Checker written, NOT run locally (workspace
law); counts below are the pre-registered CI-pending bound.**
Checker: `tools/ci/check_271_enc.py` — stdlib + `tools/ci/harness.py`,
deterministic, counts/hits only, hard cap 20,000 oracle checks
(real + controls), generated-offer bound 16,976 asserted in-script.

Programme state at seat start: 270 agents ran (batches 21–27 read:
MITM solver ready but real run NO-GO, fragment census frozen, grey
residual 9/9 cells null, digit generator closed provenance-only,
key-first and puzzle-first both strained, public surface null),
hits 0, NOT SOLVED, grey never beat M/G/N/shuffled controls, null
leads. This seat is encoding-zoo closure, not a new lead.

## Hypothesis

The 525-digit stream (letters are a fixed 26-cycle and carry no
information beyond phase) is a number written in some radix, or
contains / converts to a 256-bit scalar by a base conversion the
author could have performed with a converter: whole-stream packing
in an unspent radix, a scalar-sized window read in decimal/hex/
base58/base64 packing, a row/column substream as a number, the
20-digit colour substream tiled to scalar size, or the whole value
re-expressed in another base and truncated. A hit is proof
(pubkey equality via the harness, x-only = relation hit = negated
key); a miss closes exactly the enumeration below, nothing more.

Prior is low and stated plainly: no author hint mentions a radix or
conversion ("a little bit of understanding with math" is the nearest,
and it is generic); a 525-digit conversion is computer work, against
"just your Brian"; every window/tiling lane needs an unspecified
position/rotation choice (~9 extra bits of free parameter) that no
hint supplies. The seat's value is finite closure at low cost.

## Method (pre-registered; caps fixed before any CI run)

Already spent, **not re-offered**: seat 078 ran full / reversed /
column-major / row-mirror digit streams through packing bases
{26, 27, 36, 100, 256}, decimal (10) and hex (16) whole parses, and
pad-2/pad-3 parses (= bases 100/1000, 256), all mod n; seat 077 ran
colour-stream decimal parses; seat 016 killed the token-as-number
lane. This seat offers only what those did not:

| Block | Construction | Offers (bound) |
|---|---|---:|
| Whole-value, 5 orders × {real, shuffled-grid} | packing in every radix 11–64 except spent {16,26,27,36} mod n (50); bases {10,16,58,64} full values mod 2^256 and mod (n−1)+1 (8); same values split into 256-bit blocks (≤42); complement (9−d) base 10/16 (2); shifted (d+1) base 11 (1); alphabet-symbol lanes — base58 symbols with `0` dropped / `0` as `o`, base64 symbols 52+d (3); fraction readings ⌊n·D/10^L⌋, ⌊2^256·D/10^L⌋ and hex analogues (4); output-side: decimal value in hex head/tail-64, in base58 head/tail-52 packed + literal-WIF gate, hex value in decimal head/tail-77, in base58 head/tail-52 packed (≤10) | ≤120/stream, ≤1,200 |
| Windows, orders fwd/rev/column-major × {real, shuffled} | every stride-1 window mod n: decimal-77 (449), decimal-78 (448), hex-64 (462), base58-packing-44 (482), base64-packing-43 (483) | 2,324/stream, 13,944 |
| Rows/columns × {real, shuffled} | 21 rows + 25 columns, fwd+rev, packed bases {10,16,58} mod n | 276/grid, 552 |
| Colour tier O vs M/G/N/shuffled-O | fwd+rev through the whole-value pipeline minus blocks/output-side (value < 2^256), plus tiled-rotation windows at all 20 rotations: decimal-77, hex-64, base58-packing-44 | 128/direction, 1,280 |
| **Total** | | **≤16,976 generated, cap 20,000** |

Orders: reading order, reversed, column-major (21×25 digit grid),
per-row mirror, bottom-up. Windows are restricted to the first
three orders for cap reasons (adding row-mirror/bottom-up windows
for both grids would add 9,296 offers and breach the cap);
whole-value lanes cover all five. Stride->1 and non-overlapping
block windows are subsets of the stride-1 offsets and need no
separate lane; little-endian block order is the same scalar set.

Controls (mandatory, identical pipeline, counts separate, never
merged): whole-stream/windows/rows-cols run on a shuffled grid
(digit multiset permuted into the same positions,
`random.Random(271271)`) — M/G/N are 20-digit streams and cannot
control a 525-digit pipeline, so they control the colour tier where
lengths match, alongside shuffled-O (`random.Random(20261211)`,
seat-229 convention). The oracle is exact, so a control hit would
indicate a checker bug, not a solution; the controls exist to catch
pipeline asymmetry and to keep any extraction claim honest.

Anchors asserted in-script from `data/` before any candidate:
grid shape 21×50, 525 pairs, digit-frequency vector (seat 004),
O/M/G/N digit strings (seats 006/008/053), `data/puzzle.json`
pubkey/grid/token against the harness target. Synthetic self-test
(packing, base58 encode/symbol values, window-count formula,
77-digit size, block reconstruction) runs before the grind.
Output is family counters + bare `HIT`/`RELATION_HIT` only;
no candidate, scalar or WIF is ever printed.

## Evidence

- **Radix < 10 is literally impossible.** The stream contains every
  digit 0–9 (frequencies 43–61 per digit, seat 004; chi² vs uniform
  4.96, df 9), so it is not a binary/octal/etc. numeral. Packing
  digit values ≥ radix is arithmetic, not a base conversion of the
  string, and is excluded; digit remaps (d mod 2, thresholds) belong
  to pair→byte territory (seat 272), not this seat.
- **Scalar sizes are exact, not chosen for fit:** 10^77 < n < 10^78,
  so a 77-digit decimal window is always a valid scalar with the
  mod-n reduction the identity; 64 hex digits = 256 bits;
  44 base58-packing digits ≈ 257.8 bits; 43 base64-packing digits
  = 258 bits; 52 base58 chars is the compressed-WIF length. Seats
  042/047 priced first/last-77-digit and first-64-hex windows as
  BSGS bounds and checked no candidates; this seat checks every
  such window as an exact scalar, which is the unspent part.
- **Conversion adds no information.** The whole stream carries at
  most 525·log₂10 ≈ 1,744 bits; every lane here is a deterministic
  function of it, and mod-n / truncation discards most of that.
  False-hit probability over ≤16,976 offers is ~16,976/2^256 —
  negligible, x-only matches included — so a CI hit needs no
  control comparison to be decisive, and a CI miss is a clean
  closure of this enumeration only.
- **Nothing in the digit statistics points at a radix.** Marginals
  are uniform-consistent; the known structure (no equal digits at
  lags 1–3, local balance; batches 05/24) is generator flavour,
  already closed as provenance-only, and is invariant under the
  shuffled control by construction — which is precisely why the
  shuffled grid, not a fresh random stream, is the matched null.
- **Exclusions are named, not hidden:** radices > 64 other than the
  spent {100, 256, 1000} (no standard alphabet above 64; an
  arbitrary radix like 137 has no author story); chunk→byte
  encodings (seat 272); separator/hash spellings of the stream
  (spent in batches 03–04/08); row-mirror/bottom-up windows (cap,
  above); any lane needing a salt, token prefix or second rule.

## Candidates checked

0 locally (checker not run, per law). CI-pending: ≤16,976
generated offers under the 20,000 hard cap, real + controls,
dedupe/invalid/truncated counted by the harness; `truncated`
must print 0 or the bound reasoning above is wrong and must be
reported as such. Relation hits are counted separately by the
harness and are a solve if they fire.

## Hits

**0.** NOT SOLVED. Cumulative programme hits remain 0.

## Verdict

Prepared, unverified. If CI prints hits 0 / relation_hits 0 with
truncated 0, the base-conversion lane is closed as enumerated:
every radix 11–64 whole-value packing, the standard reductions,
blocks, symbol/fraction/output-side conversions, all scalar-sized
decimal/hex/base58/base64 windows in three orders, row/column
numbers, and colour-stream conversions against M/G/N/shuffled
controls. That would leave base conversion with no unspent
author-plausible form, consistent with the null-leads state after
270 agents. If CI fires, the bare token plus the deterministic
family order in the script header reproduces the candidate
privately; nothing is printed or committed.

## Next step

Parent: run `tools/ci/check_271_enc.py` in CI and record the
printed counters here / in the batch-28 README. Seat 279's ranking
should demote base conversion to closed-as-enumerated on a null;
reopen only with a named convention outside the exclusion list
above (e.g. a remapped-digit binary reading, which is seat 272's
lane, or a hint that actually names a radix). Do not widen the
radix sweep past 64 or add window orders without a new
pre-registered cap — that would be grinding, not closure.
