# Agent 090/100 — What would "really close" / "so so close" have found?

Seat 090, batch 09. Source-only analysis. No candidates generated, no
local runs, no keys.

**Candidates checked: 0. Hits: 0. NOT SOLVED.**

## Hypothesis

"Close" most plausibly means **one or two pipeline steps short in a
publicly visible derivation**, not a measurable Hamming distance to the
private key. The author can only judge what solvers show him (posts,
videos, DMs); a private brute-force in progress is invisible to him,
and anyone holding the exact WIF would simply sweep the coins. So each
"close" remark is evidence about a *visible reasoning trace* compared
against the known construction — which steps were present, and which
single step was missing or misapplied.

The strongest single inference comes from sequencing: "a few people
are so so close" (2026-12-09) is followed two days later by the
grey-map correction — "Those grey numbers aren't shift instructions —
they're a map. They tell you which characters to take, and in what
order" (2026-12-11). A correction that specific usually targets the
error the author has been watching. The near-miss state on 2026-12-09
therefore probably had **the right source material and most of the
mechanism, but was using the grey digits `10219675314392290314` as
shifts/offsets instead of as a selection-and-ordering map** — or had
the right character set with the wrong order.

## Method

Textual and temporal analysis of `HINTS.md` only, constrained by the
batch 06–08 syntheses:

- Batch 06: all nine direct grey-map mechanisms dead; no WIF-shaped
  output, no token bigrams above noise. Two-digit chunks
  (`10 21 96 75 31 43 92 29 03 14`) are the only tie-free parsing.
- Batch 07: 52 never emerges naturally from 20 grey digits; grey is
  not special versus M/G/N controls under batch-06 mechanisms; mask
  middle run is exactly 20, so the strongest shape is a 36-character
  preimage/passphrase (`******9vw04` + 20 + `9vw04`) hashed to a WIF;
  uncompressed 51-char `5…` WIF cannot be excluded.
- Batch 08: candidate families pre-registered for CI, results pending
  at time of writing; nothing here depends on them.

For each plausible near-miss state below I ask three questions: what
would the solver have found, how could the author *see* that it was
close, and how well does it fit the grey-map hint?

## Evidence

### The "close" remarks in context

| Date | Remark | What it can and cannot mean |
|---|---|---|
| 2025-01-13 | "He's close ngl 😂" (Portuguese YouTube overview) | A public video's *explanation* was close. Predates the skip-cipher hint (2026-03-01), all rainbow-table confirmations (2026-11/12) and the grey-map hint (2026-12-11) — so the core mechanism was already visible in the original post plus early hints; later hints are nudges toward the same core, not new layers. |
| 2026-11-21 | "1 person was really close. Everything I've said and wrote has a reason even if technically not 'correct'" | Singular, past tense, paired with a defence of his own wording — suggests one person's *method* matched his construction closely, possibly including a technically-incorrect-but-intended step (cf. "spelling is incorrect on purpose", 2025-01-13). |
| 2026-11-24 | "a handful of you guys making some leeway" | Plural, weaker. |
| 2026-12-08 | "A few of you guys are making good headway" | Plural. |
| 2026-12-09 | "you got it a few people are so so close" | Plural, strongest wording, immediately before the grey-map correction. |

The escalation from one person (Nov) to a few people (Dec) is
consistent with a method spreading publicly and converging — and also
consistent with pure encouragement rhetoric for an unsolved puzzle.
Both readings must be carried; the remarks name no person, fragment
or step, so they cannot be inverted into a specific state on their
own. What disciplines them is the *negations* the author keeps
issuing, each of which names an error he has seen: not rainbows
(colours) but rainbow *tables*; `0` not `o`, appearing as-is in the
WIF; spelling incorrect on purpose; BINGO to the lowercase question
(the grid has no lowercase, yet `9vw04` appears in the WIF); grey
numbers are not shifts but a map.

### Enumerated near-miss states

**1. Right source, grey digits used as shifts (best fit).**
Solver had the grid/post characters and the grey digits, and was
shifting letters by them (Caesar-style) instead of selecting and
ordering characters by them. Author sees the attempt, recognises
every ingredient, and eventually posts the explicit negation.
Grey-map fit: **direct** — the 2026-12-11 hint is phrased as a
correction of exactly this.

**2. Right character set, wrong order.**
Solver selected the correct characters (possibly the correct 20 for
the mask's middle run) but read them in the wrong order: forward
instead of mirror-reversed (`10219675314392290314` reversed is
`41309229341357691201`), row-major instead of column-major, sorted
instead of occurrence order, or pairs swapped within chunks. The
mirror cartoon with the grid identical over both faces reinforces
that direction/order is a live ambiguity the author is pointing at.
Grey-map fit: **high** — "which characters to take, *and in what
order*" separates selection from ordering as two distinct things to
get right; a solver could have one without the other.

**3. Right fragment, wrong completion.**
Solver recovered a genuine fragment — e.g. the 20-character middle,
giving the 36-char shape `******9vw04<20>9vw04` — but treated it as a
literal WIF fragment to be completed character-by-character, when it
is actually a preimage/passphrase to be hashed (batch 07's strongest
shape), or vice versa. Author comparing the fragment against the
true intermediate would call this really close: the hard part (the
fragment) is done, one standard transform is missing.
Grey-map fit: **high** — 20 grey digits → 20 selected characters →
exactly the mask's middle run is the cleanest length match available.

**4. Right mechanism, wrong parsing of the grey digits.**
Single digits vs two-digit chunks vs pairs-of-pairs; 0-based vs
1-based indexing; take-d vs skip-d semantics; digit 8 absent and
ties present make single-digit sorting ill-defined (batch 06). A
solver one parsing choice away from the intended reading would
produce output that is structurally right and character-wise wrong.
Grey-map fit: **high**, but batch 06/07 controls warn that grey has
not beaten M/G/N controls under tested mechanisms, so "right parsing"
claims need the control comparison before belief.

**5. Right intermediate, wrong final transform.**
Solver had the correct preimage/passphrase but applied the wrong last
step: hash once vs twice, brainwallet-style SHA-256 of the string vs
raw scalar, compressed (52-char, `K`/`L`) vs uncompressed (51-char,
`5`) WIF encoding, or a rainbow-table chain with hash and reduction
steps swapped (H/R confusion, cf. the 2026-12-08 chain diagram).
Also in this family: correct skip-cipher interval, wrong offset;
correct mirror operation applied to the token instead of the whole
sequence. Grey-map fit: **medium** — grey supplies the intermediate;
the error is downstream of it.

**6. Token twice, wrong rest.**
Solver built a string with `9vw04` at both mask positions and filled
the rest from the grid/grey by a wrong rule. This satisfies every
*public* constraint, so by itself it is not closeness — anyone can do
it. It only becomes "really close" if the filled rest partially
matches the true string beyond chance (positional matches, long
common substrings), which the author could check at a glance if shown
the candidate. Grey-map fit: **low–medium** unless the rest was
grey-derived, in which case it collapses into state 2 or 4.
Sub-variant: token spelled `9vwo4` (letter o) in the wrong layer —
the author confirmed `0` appears as-is in the WIF and that some
spelling is incorrect on purpose, so a solver could have the right
construction with `o` where `0` belongs, or correct the deliberate
misspelling that was load-bearing in a passphrase.

**7. Checksum-valid wrong WIF.**
Solver presented a well-formed Base58Check WIF (right length, right
prefix, token twice, valid checksum) whose scalar is simply wrong.
Weak evidence of closeness: encoding any 32-byte scalar yields a
valid checksum by construction, so checksum-validity is free. It
would only impress the author combined with correct token placement
*and* a partially correct body — i.e. state 6 with formatting.
Grey-map fit: **low**.

**8. Right narrowing, unfinished search.**
Solver used Shanks/BSGS or a known fragment to shrink the search to a
feasible interval (batch 07: 36-char prefix fragment ≈ 2^27.9
union-BSGS; 40 chars feasible anywhere in the scalar zone; 20 dead
everywhere) but had the wrong bound, wrong placement assumption, or
simply had not run it. The author, knowing the true placement, could
see they held enough information. Grey-map fit: **medium** — a
grey-derived fragment is exactly the kind of partial knowledge that
feeds BSGS, and the Shanks hint ("very important here") keeps this
family alive. Note the tension: if the fragment were both correct
and correctly placed, this state resolves to a solve, so "close"
here implies a placement or bound error.

**9. Right clue inventory, wrong synthesis.**
Solver correctly identified rainbow table + Shanks + mirror +
deliberate misspelling + skip cipher, but combined them in the wrong
pipeline order or applied one to the wrong object. This is the most
likely reading of the January 2025 video remark: an overview can be
"close" by naming the right ingredients before any candidate exists.
Grey-map fit: **medium** — grey-as-map is one ingredient among
several; having it named is not having it wired in.

**10. Partial address/hash match by grinding.**
A generated candidate matching a few leading address characters.
Expected by chance under any grinding; the author would have no
reason to call it close unless the match were far beyond chance.
Grey-map fit: **none**. Listed to be excluded.

**11. Rhetorical closeness.**
No specific state at all: encouragement to keep solvers grinding
("Grind", 2026-02-13), issued in reply to direct questions, escalating
as the puzzle ages unsolved. This remains a live possibility for any
individual remark and caps how much weight the wording can bear.
Grey-map fit: **none** — but the specificity of the 2026-12-11
correction is harder to explain as pure rhetoric than the "close"
remarks themselves.

### How the author could judge closeness

- **Pipeline distance**: count of construction steps present in a
  public derivation vs the true construction. Most consistent with
  the video remark and with "everything I've said has a reason".
- **Fragment comparison**: a shared candidate/fragment checked
  against the true intermediate — positional matches or a correct
  substring beyond chance. Requires the solver to have shared it.
- **Ingredient recognition**: seeing the right objects (grey digits,
  mirror, rainbow table) assembled in a nearly-right way, regardless
  of output.
- **Not available to him**: private search progress, unshared
  candidates, or "distance" of a wrong scalar — a wrong WIF is
  cryptographically as far as any other, so scalar-space closeness
  (except via BSGS interval width, state 8) is meaningless and
  cannot be what he means.

## Verdict

The near-miss states with real explanatory power are 1–5, all of
which share one shape: **correct ingredients, one misapplied step**,
with the grey digits' role (shift vs map, selection vs order, digit
vs pair parsing) as the single most likely locus of the error —
because that is the error the author explicitly corrected two days
after "so so close", and because the 20-digit → 20-character →
mask-middle length match is the cleanest structural fit in the whole
puzzle. States 6–7 (token twice, checksum-valid) are publicly
satisfiable and prove nothing without partial body matches. State 11
(rhetoric) cannot be excluded for any single remark, so "close"
should be treated as a weak prior toward single-mutation variants of
plausible public methods, not as evidence for any specific fragment.

**Candidates checked: 0. Hits: 0.**

## Next step

Recover the actual artefacts the author reacted to — the Portuguese
overview (transcript) and the posts replied to on 2026-11-21 and
2026-12-09 — and score their stated pipelines step-by-step against
the clue inventory, using a pre-registered rubric (steps present,
grey-digit role, order direction, parsing, final transform). Then, in
CI only, test the **single-mutation neighbourhood** of the best
scoring public method: shift↔map, forward↔mirror order, digit↔pair
parsing, `0`↔`o`, case transform, hash/compression variants — each
against M/G/N and shuffled controls per batch 06/07 discipline, so a
"close" claim has to beat chance before it is believed.
