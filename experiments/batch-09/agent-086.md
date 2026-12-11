# Agent 086/100 — IrrationalLibs-era posts, deep read

**Seat:** what the author said in the first month, in order; what changed
later; is the earliest hint closest to the construction; grey-map hint
(2026-12-11) vs early statements.
**Candidates checked: 0. Hits: 0. NOT SOLVED.** No runs, no keys.

## Hypothesis

Date alone is the wrong weighting. The corpus sorts into four kinds with
different evidential value: (1) the original post itself — the
construction artifact; (2) the author's own early canonisation of his
hints (2025-01-13), which ranks them; (3) reactive January replies,
close to construction in time but shaped by what solvers were missing;
(4) late (2026) statements — far more explicit and operational, but
demonstrably loose in literal truth. If that is right, the 2026-12-11
grey-map hint should be trusted exactly where it *converges* with the
early pillars (mirror, small overlooked thing, everything in the post)
and distrusted where late literal claims already fail (a literal `0` in
a Base58 WIF).

## Method

Read `HINTS.md`, every `sources/` transcript for 2024-12-21…2025-01-13
in date order (12 files), the later transcripts needed for the
comparison (2026-02-13, 2026-03-01, 2026-11-16/21/24, 2026-12-08/09/11),
and the batch-02 / batch-03 coordinator syntheses. Quotes below are
verbatim from the transcripts, spelling included. No candidate
generation, no local solver runs.

Provenance note: the January posts were made as **IrrationalLibs**
(batch-03); nine of them have Wayback captures under that name dated
the day of posting, so their wording is contemporaneously confirmed.
2024-12-21, 2024-12-22 and 2025-01-09 have no capture and rest on X API
text + screenshot. `HINTS.md`'s 2025-01-13 "He's close ngl 😂" has no
source file at all (batch-02 corpus gap) — it is the weakest-attested
early record and is given no weight below.

## Evidence — the first month, in order

| Date | Exact quote | What it adds |
|---|---|---|
| 2024-12-21 | "Everything for the private key can be found within this message." (+ token `9vw04`, address, grid image) | Containment claim. The artifact itself. |
| 2024-12-22 | "I don’t really like rainbows." | Earliest hint, next day: rainbow, by negation. |
| 2025-01-01 | "All the clues are in the post… you just aren’t looking hard enough." | Containment repeated; solvers missing something. |
| 2025-01-02 | "All 5 of these numbers and letters appear 2 times in the private key example" + `******9vw04********************9vw04` | Token-twice structure (batch-02: mask is illustrative, not coordinates; literal `0` breaks Base58). |
| 2025-01-04 | "Remember everything and I mean everything. Every word is a clue sometimes you just need to look in the mirror" | Mirror; total-clue claim. |
| 2025-01-04 | "I don’t like rainbows. Everything else is in the post" | Rainbow negation repeated, containment again. |
| 2025-01-05 | "It’s there you just need to find the small thing everybody has overlooked so far" | A small, overlooked element exists. |
| 2025-01-05 | "WIF" | Target format named, one word. |
| 2025-01-06 | Shanks meme image, caption "THE FACE YOU MAKE WHEN PPL OVERLOOK THE OBVIOUS" | Daniel Shanks, unnamed; "overlook" repeated. |
| 2025-01-09 | "Nope just your Brian and everything in the post" | No software needed; "Brian" misspelling. |
| 2025-01-13 | "Yes it is a WIF and it may not seem possible but I can assure you that it is 100% possible. I don’t like rainbows is a hit. And another hit was a imagine of Daniel shanks the creator of “baby step giant step” and trust me that’s very important here" | **Canonisation**: author labels rainbow + Shanks/BSGS as the hints, ranks BSGS "very important". |
| 2025-01-13 | "Also the last hint. the spelling is incorrect on purpose 😉" | Deliberate misspelling declared ("hit", "imagine", "Brian"). |

That is the whole architecture inside 23 days: containment, rainbow,
token-twice, mirror, small overlooked thing, WIF, Shanks/BSGS,
brain/no-software, deliberate misspelling. Nothing in 2026 introduces
a new *pillar*; later posts name mechanisms (skip cipher, rainbow
table, grey map) that elaborate pillars already present — with the
partial exception of the skip cipher, which has no explicit January
ancestor except "small thing overlooked" + mirror selection.

## What changed later

1. **Silence, then escalation.** 2025-01-13 → 2026-02-13 ("The Bitcoin
   is still there. All the clues are too. Grind") is a 13-month gap.
   From 2026-11 on, hints get explicit to the point of naming the
   technique outright: rainbow GIF confirmed as a hint (2026-11-16,
   "Yes"); "the main thing is utility of the repeated hints '🌈'"
   (2026-11-24); "Rainbow table my friend 😊" plus a chain diagram
   (2026-12-08). Early rainbow was a negation pun; late rainbow is a
   labelled method. Same pillar, opposite register.
2. **A genuinely new mechanism word:** 2026-03-01, "Every Nth character
   has something to say there could be a fixed interval skip cipher
   hidden in the sequence" — hedged ("there could be"), unlike the
   flat January assertions. Selection/order enters here; the grey-map
   hint later generalises it.
3. **Literal truth loosens.** 2026-11-16: "Yes it is a 0 ( zero ) not a
   'o' and yes it appears as is in the WIF" — impossible for Base58
   (batch-02: only repair is `9vwo4`). Five days later the author
   re-attaches his own 2025-01-13 spelling note and says "Everything
   I’ve said and wrote has a reason even if technically not 'correct'"
   and "The main idea of this is not taking things at face value"
   (2026-11-21). So late literal claims are, by the author's own
   framing, not to be taken literally. Likewise "the last hint"
   (2025-01-13) was not last.
4. **Compute stance flips.** 2025-01-09 "just your Brian" (no software)
   already sat awkwardly beside BSGS being "very important" four days
   later; by 2026-11-24 it is "a little bit of understanding with math
   would be helpful (ai can do it if you couldn't)", and 2026-12-09 he
   endorses an external starting place (privatekeys.pw). "Brian" reads
   as the deliberate-misspelling pun (batch-03: brainwallet vocabulary),
   not a compute bound.
5. **Closeness theatre recurs unchanged:** "He's close" (2025-01-13,
   unattested), "1 person was really close" (2026-11-21), "a few
   people are so so close" (2026-12-09). Batch-03 already noted this
   discriminates nothing.

## Is the earliest hint closest to the construction?

Partly — but rank by kind, not date:

- **Highest weight: the 2024-12-21 post itself.** It *is* the
  construction (grid + token + address); "Everything for the private
  key can be found within this message" is a claim about that artifact.
- **Next: 2024-12-22 rainbow + 2025-01-13 canonisation.** The rainbow
  denial came one day after posting, before a solver consensus could
  form — the best candidate for a premeditated hint. The 2025-01-13
  post is the author ranking his own hints while construction was
  three weeks old; "trust me that's very important here" (BSGS) is the
  strongest importance signal in the whole corpus.
- **Middle: the other January replies.** Contemporaneous, but visibly
  reactive — "you just aren't looking hard enough", "overlooked so
  far", one-word "WIF" answering a question. They tell us what solvers
  were missing, which biases what got hinted; absence of a topic in
  January (e.g. grey, skip) is therefore weak evidence it was absent
  from the construction.
- **Lowest literal weight: 2026 statements**, ~2 years on, with proven
  literal falsehoods (literal `0`, "last hint") and an author who now
  says not to take him at face value. But they are the most
  *operational* statements in the corpus, and operational specificity
  is testable in a way January puns are not.

## Grey-map hint (2026-12-11) vs early statements

The hint (image-only; text on the mirror frame): "Those grey numbers
aren't shift instructions — they're a map. They tell you which
characters to take, and in what order." The image pastes the identical
grid over both faces of a mirror cartoon. Per `sources/…2026-12-11.md`,
grey = the `O` pairs, 20 digits `10219675314392290314` (agent 008).

Convergences with the early corpus — three, all independent:

- **Mirror** (2025-01-04): the Dec-11 image is literally the mirror
  hint restaged, grid identical on both sides. The author is pointing
  back at his January pillar, not inventing a new one.
- **Small overlooked thing** (2025-01-05) + "PPL OVERLOOK THE OBVIOUS"
  (2025-01-06): grey `O` pairs are exactly a small, easily-missed
  element of the original grid, and the `O`/`0` transcription trap is
  the same face-value trap as the token (batch-02).
- **Containment** (2024-12-21, 2025-01-01, 2025-01-04): a map read off
  the original grid keeps "everything in the post" true. If the author
  were retrofitting, this is still the retrofit most consistent with
  his earliest claims; nothing early contradicts selection-and-order,
  and 2026-03-01's skip cipher is its fixed-interval special case.

Tensions: January never mentions grey, colour classes, or selection —
but per the reactivity point above, that absence is weak evidence.
The real tension is length: 20 grey digits vs a 52-char WIF, so the
map must repeat, mirror-double, or feed a further stage (rainbow/BSGS,
per the canonised pillars) rather than directly spell the key. And
the hint's confident, corrective tone ("aren't shift instructions")
matches the late register whose literal claims have failed before —
specificity is not proof.

## Verdict

The first month already contains every pillar; later posts escalate
explicitness while loosening literal reliability. Earliest is closest
only for the artifact itself, the next-day rainbow hint, and the
2025-01-13 self-ranking. The grey-map hint is the most testable lead
in the corpus precisely because it converges with three early pillars
(mirror, overlooked small thing, containment) while contradicting
none — treat it as a disclosure to be tested under early constraints,
not as a late literal claim to be believed. **Candidates: 0. Hits: 0.**

## Next step

Pre-register grey-map readings *constrained by the early pillars*
before any checking: mirror-doubled map (20→40) and/or repeated map
toward 52 chars, token-twice / `9vwo4` as filter (batch-02), output
feeding the canonised rainbow/BSGS stage rather than assumed to be
the WIF directly. In parallel, archival: recover the parent posts each
January reply answered (mentions are stripped in the transcripts) to
separate volunteered hints from reactive ones, and find or retire the
unattested 2025-01-13 "He's close" record.
