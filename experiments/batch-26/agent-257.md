# Agent 257 — Token-first simulation: `9vw04` first, key/grid built around it

**Oracle candidates checked: 0. Hits: 0. NOT SOLVED.**
Counts-only simulation, script `tools/ci/check_257_puz.py`, 18,000
generated objects under the 20,000 cap (6,000 mask-slot WIF-template
constructions; 2,000 late-slot; 2,000 suffix-slot; 2,000 36-char
templates; 3,000 constructive grids; 3,000 selection grids). No
template, WIF, scalar or grid is printed; no pubkey/address is
derived; nothing is compared to the target. **Not run locally**
(workspace law); analytic prices are hand-derived and re-printed by
the script, simulation counts are pending CI and judged by §6.
Sources: PUZZLE.md, HINTS.md, agent 242 (key-first retrofit).

## Verdict up front

1. **Token-first does not require grinding the key — construction
   is nearly free, and this qualifies agent 242.** 242 priced a
   twice-token WIF as a vanity grind (expected ~4.6×10¹⁴ trials
   anywhere, ~4.3×10¹⁷ at the mask slots) and correctly killed
   *grinding*. But an author who picks the token first can
   *construct* the key: splice `9vwo4` (the unique case-preserving
   Base58 repair of `9vw04`) into a valid WIF template at slots 6
   and 31, decode the template as a Base58 integer, solve for the
   scalar, rebuild a proper WIF. The checksum/rounding perturbation
   is < 2⁴⁰, below the 58⁷ place (~2⁴¹·⁰), so every digit ending at
   or before slot ~43 survives except for a carry whose probability
   at slot 35 is ~10⁻¹⁶. Expected construction cost: **~1 template
   solve, ~0 bits** — not 58.6 bits. ~2¹⁹⁷·⁴ scalars satisfy the
   twice-token constraint; the author needs any one of them, and
   interval arithmetic hands it over directly.
2. **But token-first WIF construction is strained on timeline,
   spelling and mask shape — not on cost.** The prize address was
   funded 2021-01-05, almost four years before the puzzle post, so
   a key constructed around a pre-chosen token implies the puzzle
   (or at least the vanity key) was planned before 2021. A
   constructor splicing `9vwo4` into a template *sees* the lowercase
   `o`; publishing the token as `9vw04` and insisting "yes it is a
   0 (zero) … yes it appears as is in the WIF" then requires the
   deliberate-misspelling layer on top ("spelling is incorrect on
   purpose" makes this possible, not free). And a constructor
   holding a full 52-char template who masks it positionally would
   most naturally mask 52 chars; the actual mask is 36.
3. **The plausible token-first variant is grid-first, key-old:**
   token invented in 2024, grid built around the token (cheap and
   fingerprint-silent, §4), old 2021 key untouched, token acting as
   extraction label / count schematic rather than a WIF substring.
   This collapses most of the distance to 242's key-first verdict:
   in both surviving stories the mask has no positional authority
   over the WIF, and nobody paid a grind.
4. **Fingerprint:** a constructed WIF is indistinguishable from a
   random one except at the token slots *if the template filler was
   random* — but then the filler is ~197 bits of secret the grid
   must supply. If the filler came from a phrase, the grid, or a
   pattern, that choice, not the token, is the searchable surface.
   On the grid side, token-first construction leaves the same
   silent fingerprint 242 found for constructive embedding, plus
   one weak directional clue: `V` is immediately followed by `W`
   in the letter cycle (`…T U V W Y…`), which a token-aware cycle
   designer guarantees and a random permutation gives with
   probability 1/26. That is evidence the cycle and token are
   related; it does not by itself say which came first, since
   reading `VW` off an existing cycle explains it equally well.

## 1. The token-first routes

Author picks `9vw04` first. Three builds are then available:

- **(a) Grind the key** until its WIF contains the token twice.
  Priced by 242, reprinted by the script: literal token impossible
  (`0` ∉ Base58, p = 0); repaired `9vwo4` twice anywhere in 52
  chars ~4.6×10¹⁴ expected trials (48.7 bits), twice at mask slots
  58¹⁰ ≈ 4.3×10¹⁷ (58.6 bits), once anywhere ~1.4×10⁷ (23.7 bits).
  Dead as a casual author process, exactly as 242 concluded.
- **(b) Construct the key** around the token by Base58 template
  arithmetic. Priced/simulated in §2 — this seat's new route.
- **(c) Construct the grid** around the token, key untouched.
  §4.

The distinction matters because 242's headline ("the author did
not grind a WIF containing the token twice") is sometimes read as
"the WIF cannot contain the token twice by author design". Route
(b) shows the second statement does not follow: substring-twice is
ungrindable but trivially constructible, provided the author (or
their script) treats the WIF as a number rather than a string to
search. The author's own hints cut both ways on that competence:
rainbow tables, BSGS "very important here" and "a little bit of
understanding with math would be helpful (ai can do it)" suggest
script-assisted construction is within reach; "just your Brian and
everything in the post" suggests the *solver* needs no software,
which says nothing about the author's build.

## 2. Construction arithmetic and simulation design

A compressed WIF is the Base58 encoding of
`0x80 ‖ k ‖ 0x01 ‖ checksum₄`, i.e. as an integer

```
N = (0x80 << 296) + (k << 40) + (1 << 32) + c,   c < 2^32.
```

Given any 52-char template `T` starting `K`/`L` with `9vwo4`
spliced at slots 6–10 and 31–35, set
`k = floor((decode(T) − (0x80<<296) − (1<<32)) / 2⁴⁰)`. The rebuilt
WIF integer differs from `decode(T)` by `c − remainder`, magnitude
< 2⁴⁰. Base58 places: slot 44 is 58⁷ ≈ 2⁴¹·⁰, slot 45 is
58⁶ ≈ 2³⁵·¹. So the perturbation can only rewrite roughly the last
7 digits; digits at slots ≤ 43 change only if a borrow/carry chain
propagates up from below, with probability ~2⁴⁰/58¹⁶ ≈ 10⁻¹⁶·² of
reaching slot 35 (the end of the second mask token). The script
simulates exactly this, starting each trial from a random valid
synthetic WIF (so the template head is in the narrow valid range —
arbitrary `K`/`L` filler mostly decodes outside the scalar range,
which is why the splice-into-valid-template procedure, not a
free-form template, is the realistic author process):

- **Mask slots (6 and 31), n = 6,000:** both tokens predicted to
  survive in ~all valid trials; template-vs-rebuilt digit diffs
  confined to slots ≥ 44, zero diffs in the first 36 slots.
- **Late slot (41, token ends 45), n = 2,000:** first four token
  chars survive ~always; the last char (58⁶ place, below the
  perturbation) is scrambled — full-token survival well under 1.
  This brackets the construction boundary between slots 43 and 45.
- **Suffix slot (47, token ends 51), n = 2,000:** construction
  destroys the token; survival ~58⁻⁵ ≈ 0 expected in sample. A
  suffix token must instead be *ground*: construct the first
  token, then search the huge interval of scalars preserving it
  for a WIF ending in the token — expected 58⁵ ≈ 6.6×10⁸ trials
  (29.3 bits), feasible for a determined author, so suffix
  placement is expensive-but-possible, not excluded.
- **Invalid rate:** splicing at slot 6 moves `k` by at most
  ~2²²⁹·⁵, so out-of-range solves are ~2⁻²⁶ — predicted 0 invalid
  in sample. A large invalid count would indict the procedure, not
  the arithmetic.

Entropy accounting: fixing 10 Base58 digits leaves
2²⁵⁶ · 58⁻¹⁰ ≈ 2¹⁹⁷·⁴ valid scalars. Construction picks one
essentially for free, but the *choice* among them is the secret.
Random filler ⇒ ~197 unknown bits, which the grid (525 digit
cells, plus colours/order) has ample capacity to encode — so
token-first construction is compatible with a solvable puzzle
only if the grid encodes the filler/scalar, exactly as in the
key-first story. Patterned filler (phrase-derived, grid-derived,
repeated blocks) would collapse that entropy and is the only
version of route (b) a solver could search without the grid's
extraction semantics. Nothing in the hints points at patterned
filler.

## 3. Mask schematic fit under token-first

The 36-char mask `******9vw04********************9vw04` (tokens at
6–10 and 31–35, second token flush with the end) against a
token-first author holding a constructed 52-char WIF:

| Placement of mask in 52-char WIF | Token slots | Constructible? | Fit |
|---|---|---|---|
| At head (offset 0) | 6, 31 (ends 35) | Yes, ~free | Head 6 stars + 20 between match mask; final 16 WIF chars simply unshown |
| Centred (offset 8) | 14, 39 (ends 43) | Yes, ~free | Arbitrary offset; no reason to centre |
| Suffix-aligned (offset 16) | 22, 47 (ends 51) | No — grind ~6.6×10⁸ for 2nd token | Explains flush end, but author then paid a grind and hid the head |
| Schematic / count example | — | n/a | "private key **example**", wrong length, `0` for `o`: author drawing the idea, not the positions |

Two further mask readings simulated/priced:

- **36-char template as the scalar itself** (author constructs a
  36-char Base58 string containing the token twice and uses its
  value as `k`): the WIF of that scalar is a fresh encoding;
  token survival anywhere is ~48·58⁻⁵ per trial, predicted 0 of
  2,000. A 36-char construction does not transfer the token into
  the WIF. So if the mask length is literal, the token lives in
  some 36-char string that is *not* the WIF — a fragment, an
  intermediate, or an example — and mask positions carry no WIF
  information.
- **Count reading** (each of the five repaired chars exactly twice
  in the WIF): grind ~10⁴ trials (242), or constructible by the
  same template method with filler chosen to meet the counts.
  Cheapest "twice" under every route; the mask's contiguous token
  display is then pure schematic.

Net mask fit: head placement is the only positional reading that
is both constructible for free and uses the mask's own offsets,
but it requires the author to truncate the mask at 36 for no
stated reason. Schematic/count remains the better fit, as in 242;
token-first construction removes the *cost* objection to head
placement without removing the *shape* objection.

## 4. Grid built around the token: fingerprint

Token-first grid construction is the mirror of 242's constructive
embedding, with the token known before the first cell is drawn:

- **Digits:** forcing `9,0,4` twice at extraction slots in a
  lag-1–3-ban digit stream (lookahead generator) keeps lag repeats
  at exactly 0 and tilts each of `9,0,4` counts by +2 against a
  mean of 52.5 (binomial sd ≈ 6.9) — silent in a single grid.
  Script: 3,000 constructive streams, `lag_zero` predicted = n.
- **Letters:** `V`/`W` need no forcing at all if extraction slots
  are chosen on the cycle — `V` and `W` slots occur ~21 times each
  in 525 letters and, because the cycle runs `…T U V W Y…`, every
  `V` slot is immediately followed by a `W` slot. A token-first
  designer who also chose the cycle order gets `VW` adjacency for
  free; a random permutation gives ordered `VW` adjacency with
  probability 1/26. Weak evidence of token↔cycle relatedness,
  directionally ambiguous (see verdict 4).
- **Selection control:** in an *unforced* ban stream, ordered
  slots reading `9,0,4,9,0,4` as a subsequence are selectable in
  ~every stream (each digit available ~52 times; script measures
  3,000). So "the grid can be made to read the token" is true of
  essentially any grid and is evidence of nothing; only a *fixed,
  independently motivated* extraction (e.g. the grey map) reading
  the token would count.
- **Real grid baseline** (script re-measures): alternation and
  cycle breaks 0, lag-1–3 repeats 0, `V`/`W` slots ~21 each,
  `VW` adjacencies = `V` count (cycle consequence). Nothing in the
  real grid contradicts token-first construction — which is the
  problem: construction is silent, so fingerprint absence cannot
  distinguish "grid built around token" from "grid built around
  nothing", exactly 242's conclusion for key-first construction.

## 5. Timeline and spelling: the real costs of token-first

- **Timeline.** Route (b) requires the constructed key to be the
  funded address: construction before 2021-01-05, puzzle posted
  2024-12-21. A four-year-old vanity/construction project later
  turned into a puzzle is possible; a token chosen in 2024 cannot
  retroactively construct the 2021 key. Any 2024 token-first
  activity is therefore confined to the grid and the hints
  (route c), with the key's relationship to the token being
  noticed, asserted, or schematic — i.e. key-first in effect.
- **Spelling.** Route (b)'s author writes `9vwo4` into a template
  and reads it back from the rebuilt WIF. Publishing `9vw04`,
  confirming the zero, and only later conceding "not taking things
  at face value" / "spelling is incorrect on purpose" is a
  deliberate extra layer. Route (c)'s author invents `9vw04` as a
  digit-letter token (grid has digits and uppercase letters; the
  lowercase is already a deviation) and the zero is natural.
  Spelling thus mildly favours grid-token over WIF-template-token.
- **Lowercase.** The grid has no lowercase; the token's `v`,`w`
  are lowercase. Under route (b) lowercase is forced by Base58
  (`V`,`W` variants also exist — 4 case variants, 242 — so even
  there the exact case is a choice). Under route (c) lowercase is
  unexplained decoration or a deliberate "not face value" marker,
  consistent with the BINGO reply when asked about it.

## 6. Decision rules for the CI counts

- **Mask-slot splice:** `preserved` should be ~6,000/6,000 for
  both tokens, `diff_in_first36_total` = 0, `diff_min_slot_lt44`
  ~0, invalid ~0. Any material token loss here breaks the
  construction claim and must be reported as such (it would mean
  the perturbation analysis is wrong, e.g. a formula error).
- **Late-41 splice:** char preservation ~n for slots 41–44, much
  lower at slot 45; full-token preservation strictly between the
  mask-slot and suffix rates. This brackets the boundary.
- **Suffix-47 splice:** preserved ~0 of 2,000 (expected
  2,000·58⁻⁵ ≈ 0.003). A large count would mean the tail is not
  checksum-scrambled as modelled.
- **Mask36-as-scalar:** `token_anywhere` ~0 (expected ≈ 0.00015).
- **Grid construct:** `lag_zero` = n exactly (a miss is a script
  bug); `9/0/4` count means ~2 above the 52.5 baseline.
  **Grid select:** `subsequence_selectable` ~n.
- No CI outcome moves the timeline/spelling verdict; the counts
  validate the construction mechanism and its boundary.

## 7. What remains open

- Whether the real WIF contains `9vwo4` twice at head-mask slots
  is unknowable without the key; construction makes it *possible*
  at ~zero author cost, timeline/spelling make it *unlikely*.
  Searches may include head-slot placement as a declared family
  but must not treat 242's grind price as excluding it, nor this
  seat's construction price as evidencing it.
- If route (b) happened, the template filler is the secret
  (~197 bits if random) and the grid must encode it; extraction
  semantics (grey map) remain the blocking unknown, as in 240/242.
- The one-question author ask is unchanged from 242, sharpened:
  "is the mask an example, the first 36 chars, or the counts?"

## Candidates / hits

Oracle candidates checked: 0. Generated in CI: 18,000 synthetic
objects under the 20,000 cap (actual count printed by CI).
Hits: 0. Puzzle NOT SOLVED. CI verdict pending coordinator.
No commit or push from this seat.
