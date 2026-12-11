# Agent 140 — Mask-middle synthesis: live/dead verdict, exact bounds

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
Synthesis only: no script, no candidate constructed or printed, no
local run. Sources: `agents/ROSTER2.md` (seat 140; batch 14 =
seats 131–140), `experiments/batch-13/agent-130.md` (§4 batch-14
input pre-registration), batch-11/12/13 READMEs, and the recorded
mask-frame enumerations of seats 075/092 that agent 130 dedupes
against.

**CI status at write time, stated plainly:** batch 11 CI green
(run 48828011337, real 334, controls 1,208, hits 0); batch 12 CI
green (run 48828320151, real 270, controls 990, hits 0); batch 13
CI **pending** per its README ("Status before CI: NOT SOLVED hits0
pending"); batch 14 CI **pending** — seats 131–139 are roster
scope, not results, at this writing. Nothing below upgrades any
pending status, and the verdict is therefore conditional: §5 states
exactly what each batch-14 CI outcome would kill or revive.

## 1. The claim, decomposed

"Mask-middle" is three claims, with three different verdicts:

1. **Literal:** the 36-char example `******9vw04<20>9vw04` is a
   fragment of the WIF text, token included as-is.
2. **Preimage:** the 36-char string (6-char head + token + 20-char
   middle + token) is a passphrase/preimage hashed (or decoded) to
   the scalar; the 20 grey digits select/order the 20 middle chars.
3. **Fragment:** the 36 chars are a known WIF prefix/fragment and
   BSGS closes the rest (seat 138's recomputation).

The structural evidence for (2)/(3) is exact but thin: 6+5+20+5=36,
the middle run is exactly 20 = the grey-pick count, and the token
appears exactly twice as the author stated. Against: the 6-char
head has no sourced rule (every head used so far is enumerated
post hoc or invented — E2's head is the extract's own first 6
tiled), and no extraction has beaten M/G/N/shuffled controls.

## 2. Dead, with exact bounds

- **Claim 1 (literal) is dead by construction**, no enumeration
  needed: a WIF is 51/52 chars, not 36, and Base58 excludes `0`, so
  `9vw04` cannot occur in WIF text as-is. Any live form must be
  preimage (2), fragment-with-repair (3), or a repaired token
  (`9vwo4`) — each is a different claim from the author's literal
  wording, and the repair is an added assumption, not a reading.
- **Seat 075 preimage-36 enumeration: dead.** ≤98 batch-06 pick
  strings × 24 enumerated sixes × 4 token/hash combos (literal
  token × sha256/double-sha256/BLAKE2s-256; repaired token ×
  sha256) = ≤9,408 generated; CI EC-checked **9,216, hits 0**
  (batch-08 CI).
- **Seat 092 frame-36 enumeration: dead.** 36 unique picks (066
  A–E + single-mutation scans + B/C/D frame-only) × the same 24
  sixes × the same 4 combos = **3,456 checked, hits 0** (batch-10
  CI, run 48826705859).
- Gross frame checks across 075+092 = 12,672; the unique total is
  ≤ that (pick overlap between the two enumerations is not
  reconciled in the sources, so they must not be summed as unique).
- **E2 cursor-advance middles (batches 11–12): dead as
  enumerated.** The 960-combo cross-product (pool 5 × base 2 ×
  granularity 2 × order 2 × transform 4 × mirror 2 × encoding 3)
  contains exactly 960/3 = **320 nominal E2 mask-frame combos**
  (16 per seat × 20 seats) before dedupe. Batches 11–12 together
  checked real 334+270 = **604** and controls 1,208+990 = **2,198**
  across E1–E3 plus literal lane, hits 0; the READMEs do not split
  checked counts by encoding, so the E2 checked subset is bounded
  by, not equal to, 320 nominal. These middles are cursor-advance
  extracts with a tiled-extract head — their null does not touch
  scan-semantics middles or a sourced head.
- **Seat 074 scan extracts under sha256/literal lanes: dead**
  (486 checked incl. controls, literal-valid 0, hits 0), but 074
  never framed them; only the 092 subset above was framed. The
  unframed remainder is precisely what batch 14 admits.

## 3. What batch 14 can and cannot decide (bounds)

Admitted middles are frozen by agent 130 §4: exact-20 (or declared
first-20†), identity middle (transforms belong to seat 135's
lanes), dedupe against 092, paired M/G/N + shuffled controls
(seat 139), per-seat cap 20,000 truncating by tier.

- **Tier 1 source bound: ≤44 named sources** before dedupe and
  exact-20 drops — items 1–12 (12 sources), item 13 (12
  cursor-advance sources, already E2-dead per §2 unless a new
  hash/head lane makes them new), item 14 (next-matching from each
  anchor, a family of at most 20).
- **Tier 2 is only partly bounded:** items 15–20 (6 sources),
  item 21 capped at 12, item 22 (1, all-digit, weakest); items 23
  (no-wrap/wrap-once variants reaching 20) and 24 (token/mirror
  starts) have **no numeric cap in agent 130** — the coordinator
  must list their exact source counts before CI, or batch 14's
  enumeration bound is not exact.
- **Check ceiling:** 9 checking/analysis seats (131–139) × 20,000
  cap = ≤180,000 gross oracle checks; seats 133/137/138 are
  filter/designability/BSGS analysis, so the realistic checking
  ceiling is the 6 pipeline seats (131, 132, 134, 135, 136, 139)
  × 20,000 = ≤120,000, controls included in cap. Roster states
  the 20k cap explicitly only for 131 and 135; agent 130's cap
  rule is what binds the rest.
- **Scale honesty:** an unconstrained 20-char middle is
  26^20 ≈ 2^94.0 (letters), 36^20 ≈ 2^103.4 (alphanumeric-lower/
  digit), 58^20 ≈ 2^117.2, or 62^20 ≈ 2^119.1 chars of space,
  before the head-6 and hash choice. Batch 14 tests at most
  ~10^5 mechanism-named points of that space. A null therefore
  kills the enumerated mechanisms, never the shape; a hit is
  decisive precisely because the space is huge.
- **Known hole in the middle list:** agent 130's top untested scan
  semantics — match-count scan (take the `d`-th match) — is **not**
  in the Tier 1/2 middle list, and neither are seek-order or
  pool-restricted next-matching. Batch 14 cannot close
  mask-middle while the strongest scan cell has never supplied a
  middle. Likewise the head-6 remains unsourced: seat 132 tests
  head *rules*, but a null there kills those rules, not "some
  head"; and seat 137's token-twice analysis must keep preimage
  token-twice (true by construction in the frame, hence no
  evidence) separate from output-WIF each-char-twice (a filter
  whose chance rate seat 133 must state type-constrained, or a
  pass means nothing).

## 4. Verdict at write time

**Mask-middle (preimage form): LIVE, narrowed. Literal form:
DEAD. Every enumerated instance so far: DEAD.**

Live only in this exact sense: a 20-char middle supplied by a
grey-map mechanism not yet framed (batch-13 scan semantics per
agent 130 Tier 1/2, or the untested match-count cell), inside
`[head6][token][middle][token]`, under a hash/decoding lane, with
the head supplied by a stated rule. It is narrowed because
12,672 gross frame checks (075+092) and 320 nominal E2 cursor
frames are already null, the head-6 is unsourced, and grey has
never beaten controls in any pipeline (batches 11–12: real 604,
controls 2,198, hits 0/0 — no separation signal exists to
extrapolate from). It is not dead because the scan-semantics
middles have never been framed at all (074 hashed them bare;
batch 13, which would frame some via E2, is CI-pending), and the
length coincidence 20 = 20 remains the cleanest structural fit
in the programme.

Claim 3 (36-char fragment + BSGS) is **undecided pending seat
138** and batch-13/14 extractions; this seat asserts no width
number for it, since none is in the assigned sources.

## 5. Pre-registered reading of batch-14 CI (when it runs)

- **Any hit > 0:** solved by that seat's construction; report
  counts only, never the candidate/key (ROSTER2 law). Verdict
  flips to LIVE-confirmed for exactly that middle/head/lane.
- **Hits 0 everywhere, controls 0:** every batch-14 enumeration
  (admitted middles × 131 hash variants × 132 head rules × 134
  placements × 135 passphrase forms × 136 decoding lanes, as
  actually listed by those seats) is **dead as enumerated**, and
  mask-middle demotes from live-narrowed to **weak**: the shape
  survives only via (a) a middle mechanism outside agent 130's
  list — match-count scan first — or (b) a sourced head-6 rule
  nobody has stated. Do not widen head/hash/separator axes
  post hoc to rescue it; that is the multiplicity trap seats
  060/075/092 already flagged.
- **Filter/gate passes at chance rate** (133 each-char-twice,
  134 literal-WIF gate census): no revival; only a pass rate
  beating seat 133's type-constrained chance accounting, or a
  control separation in seat 139, counts as signal short of a hit.
- **Batch-13 signal override** (agent 130 §4): if batch-13 CI
  (still pending) shows a readable/token-bearing/control-beating
  extract, that mechanism's middle heads Tier 1 and this
  verdict's demotion rule applies only after it has been framed.

## Candidates checked

0. No candidate was constructed, checked, or printed in this seat.

## Hits

0. Puzzle remains NOT SOLVED; batch-14 CI pending at write time.

## Next

1. Coordinator: before batch-14 CI, publish exact source counts
   for agent 130 items 23–24 and each seat's admitted/dropped/
   duplicate-vs-092 counts, so the batch bound in §3 becomes
   exact rather than a ceiling.
2. After batch-14 CI, apply §5 verbatim; record real/control
   counts per seat, hits, and the resulting live/weak/dead state
   in the batch-14 README.
3. If demoted to weak: the only pre-registered revival paths are
   match-count-scan middle (agent 130 §3 item 1) framed once, or
   a sourced head-6 — not another axis sweep.
