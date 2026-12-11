# Agent 089 — Timing / hint-cadence analysis

- **Candidates tested: 0**
- **Hits: 0**
- Scope: dates only, from `PUZZLE.md`, `HINTS.md`, and `sources/*.md`.
  No candidate generation, no key material, no local runs.

## Hypothesis

The cadence is **reactive, not a scheduled hint drip**: the author posts in
short bursts when solvers are visibly active, goes silent for many months
when they are not, and each return burst is more operationally specific
than the last. If true, (a) the 2024-11-28 spend is deliberate prize
preparation around a pre-existing key, (b) the author very likely still
knows the solution, and (c) new hints are best provoked by public solver
progress rather than awaited on a schedule.

## Method

1. Extracted every dated event: on-chain events from `PUZZLE.md`, hint
   dates from the `HINTS.md` table, cross-checked against the `date:`
   frontmatter of all 27 `sources/gemfinderofx-*.md` files.
2. Computed day gaps between consecutive distinct dates and grouped
   events into clusters separated by >30-day silences.
3. Classified each burst by trigger evidence in the source notes
   (reply vs standalone post, named solver being answered, "close /
   headway / leeway" language) and by hint specificity.

Counting caveat: `HINTS.md` header says "26 posts, 31 hint records" but
its table has 28 rows and `sources/` holds 27 post files — some rows
merge two posts (2026-11-16: 2 rows, 3 files) and some split one
(2026-11-21: 2 rows, 1 file; 2025-01-13 "He's close" has no own file).
The archive is also known-incomplete: the 2025-01-06 source notes a
second Shanks reply two minutes later that is not in `HINTS.md`. So this
is the cadence of the *archived* record, a lower bound on author activity.

## Evidence — exact date table

Gap = days since previous row. "Records" = `HINTS.md` rows that date.

| Date | Gap | Records | Event |
|---|---:|---:|---|
| 2021-01-05 | — | — | Address funded, 0.02547616 BTC (`PUZZLE.md`) |
| 2021-10-20 | 288 | — | First spend; pubkey exposed |
| 2024-11-28 | 1,135 | — | Second spend; leaves 0.0202076 BTC, unmoved since |
| 2024-12-21 | 23 | 1 | Original post: ~0.02 BTC, token `9vw04`, grid image |
| 2024-12-22 | 1 | 1 | "I don't really like rainbows" (reply) |
| 2025-01-01 | 10 | 1 | "All the clues are in the post… aren't looking hard enough" |
| 2025-01-02 | 1 | 1 | `9vw04` twice in 36-char private-key example |
| 2025-01-04 | 2 | 2 | Mirror hint; rainbows repeated |
| 2025-01-05 | 1 | 2 | "Small thing everybody has overlooked"; "WIF" |
| 2025-01-06 | 1 | 1 | Daniel Shanks / BSGS meme (sent twice, 2 min apart) |
| 2025-01-09 | 3 | 1 | "Just your Brian", no software needed |
| 2025-01-13 | 4 | 3 | WIF + rainbow + BSGS "very important"; "He's close" (Portuguese YouTube overview); spelling incorrect on purpose; "also the last hint" |
| 2026-02-13 | 396 | 1 | "The Bitcoin is still there. All the clues are too. Grind" |
| 2026-03-01 | 16 | 1 | Fixed-interval skip cipher, every Nth character |
| 2026-11-16 | 260 | 2 (3 files) | Rainbow GIF confirmed as hint; `0` not `o`, "appears as is in the WIF" |
| 2026-11-21 | 5 | 2 (1 file) | "1 person was really close"; "not taking things at face value" (reply to Base58-has-no-zero objection) |
| 2026-11-24 | 3 | 2 | "Handful… making some leeway" + rainbow-table/`#` plate image; math help, "utility of the repeated hints 🌈" |
| 2026-11-27 | 3 | 1 | BINGO GIF, replying to @solver1998 on lowercase-vs-grid question |
| 2026-12-08 | 11 | 3 | "Good headway"; "Rainbow table my friend" (reply to @mouthwash_eth); H/R1–R3 chain diagram |
| 2026-12-09 | 1 | 2 | "A few people are so so close" (reply on what the table should look up); endorses privatekeys.pw puzzle page |
| 2026-12-11 | 2 | 1 | Image-only, not a reply: grey numbers "aren't shift instructions — they're a map. They tell you which characters to take, and in what order" |

### 1. The 2024-11-28 spend → 2024-12-21 post gap (23 days)

- The address is **not fresh**: funded 2021-01-05, spent from in 2021,
  then untouched for 1,135 days until 2024-11-28. The puzzle was built
  around a **pre-existing key**, not a key generated for the puzzle —
  i.e. the grid/token encode an existing WIF, which fits the known
  contradictions (Base58 has no `0`, grid has no lowercase) being
  obfuscation layers over a fixed target rather than design errors in a
  generated one.
- The spend left 0.0202076 BTC and the post 23 days later advertises
  "0.02 bitcoin ≈ $2,000". Trimming to just above the advertised prize,
  three weeks before announcing, reads as deliberate preparation, not
  coincidence; an unrelated spend followed by an opportunistic puzzle
  would be unlikely to land within 1% of the announced amount. 23 days
  is a plausible construction window for the grid image and post.
- Side effect the author either intended or accepted: the spend exposed
  the compressed pubkey, giving solvers an exact offline oracle. A
  puzzle author trimming a prize from an old address may not have
  realised this; either way it is now load-bearing for verification.
- Curiosity, probably meaningless: the launch burst also spans exactly
  23 days (2024-12-21 → 2025-01-13).

### 2. Cadence 2024-12 → 2026-12: three bursts, two long silences

- **Burst A (launch), 2024-12-21 → 2025-01-13:** 13 records in 23 days,
  median gap 1–2 days, ending with the author declaring "also the last
  hint". This is the only burst that looks planned: rainbow (day 1),
  token structure, mirror, overlooked-thing, WIF, Shanks/BSGS, then a
  summary post naming rainbow + BSGS as the important hints.
- **Silence 1: 396 days** (2025-01-13 → 2026-02-13). Consistent with
  "last hint" being meant literally at the time.
- **Burst B (revival), 2026-02-13 + 2026-03-01:** only 2 records, 16
  days apart. The 2026-02-13 source notes it answers a reply saying
  "9 months later…" under an unrelated thread — i.e. **prompted by a
  solver resurfacing**, not scheduled. It adds one genuinely new
  mechanism (skip cipher) after a pure "still there, grind" nudge.
- **Silence 2: 260 days** (2026-03-01 → 2026-11-16).
- **Burst C (late 2026), 2026-11-16 → 2026-12-11:** 13 records in 25
  days — same density as launch, ~2 years on (720 days post→grey-map;
  burst C ends 10 days before the 2-year anniversary of the post).
- Overall: 26 of 28 records fall inside two ~3.5-week windows; outside
  them the author is silent for 8–13 months at a stretch. That is a
  bimodal, engagement-driven cadence, not drip-feed puzzle design.

### 3. Clustering around solver activity

The source notes show burst B and C posts are predominantly **replies to
named/visible solvers**, and their content tracks solver discourse:

- 2025-01-13 "He's close" reacts to a Portuguese YouTube overview —
  solver media existed within the launch window.
- 2026-02-13 answers a "9 months later…" reply; 2026-11-21 answers the
  Base58-no-zero objection; 2026-11-27 BINGO answers @solver1998's
  lowercase question; 2026-12-08/09 answer @mouthwash_eth on the `0`
  and on what the rainbow table should look up.
- "Close / leeway / headway" claims cluster inside bursts and escalate:
  "1 person was really close" (2026-11-21) → "handful… leeway"
  (2026-11-24) → "good headway" (2026-12-08) → "so so close"
  (2026-12-09). These are unverifiable and may be motivational, but
  their placement — always mid-burst, never during silence — fits an
  author watching a live solver community (and, on 2026-12-09, endorsing
  its privatekeys.pw page as the starting place).
- The 2026-12-11 grey-map post is the exception that proves the
  pattern: image-only, **not a reply**, posted 2 days after the
  privatekeys.pw endorsement. Its wording is a negation — "aren't
  shift instructions" — which only makes sense against a live solver
  theory that grey digits are Caesar shifts. The author is correcting
  the community's current best guess, unprompted, in public.

### 4. Specificity escalates across bursts

- Burst A: themes only (rainbow, mirror, Shanks, overlooked thing),
  plus contradictions left standing.
- Burst B: one mechanism sketch (fixed-interval skip cipher, N unstated).
- Burst C: theme → named tool ("rainbow table my friend", chain diagram
  H/R1–R3) → **operational instruction** (grey numbers = selection +
  order map, explicitly not shifts). The grey-map hint is the most
  falsifiable, mechanism-level statement the author has made, and it
  arrived only after ~2 years unsolved and a fresh wave of solver
  attention. That trajectory — vague → named → operational, each step
  triggered by renewed activity — is what an author who knows the
  solution and is metering help looks like. An author who had lost the
  key or never had a consistent encoding would more plausibly repeat
  themes than issue a precise, checkable correction of a specific
  wrong interpretation.

### 5. What this implies about engagement / solvability

- **Author engagement: high but episodic.** Still posting substantive
  hints 720 days after launch, answering individual solvers by name,
  endorsing community resources. Not abandoned; not continuously tended.
- **Solvability: probably real.** Pre-existing key trimmed to the prize
  23 days pre-launch, balance unmoved since, escalating specificity,
  and a correction (grey-map) that constrains the solution space in a
  testable way. The main counter-signal is the standing contradictions
  (`0` in a WIF, 36-char mask, "no software" vs BSGS/rainbow-table),
  which the author has acknowledged as deliberate ("not taking things
  at face value", "even if technically not 'correct'") rather than
  resolved — consistent with intentional misdirection, but also the
  exact cover a troll would use. Timing alone cannot distinguish
  "hard but solvable" from "engagement farming with plausible hints";
  the grey-map claim can, because it is falsifiable against the grid.
- **No deadline pressure:** no expiry, no range publication, no
  proof-of-knowledge (e.g. signed message) in two years. The prize
  sitting unmoved through both silences means silence ≠ abandonment.
- **Practical consequence:** hint supply is endogenous to solver
  activity. Public, specific, wrong-but-close theories are what draw
  corrections (Base58 objection → "face value"; lowercase question →
  BINGO; shift theory → grey-map). Quiet private work draws nothing.

## Verdict

Hypothesis supported. Cadence is two dense bursts (13 records / 23 days
at launch; 13 records / 25 days in late 2026) plus a 2-post revival,
separated by 396- and 260-day silences, with burst content demonstrably
reacting to solver questions and theories. The 23-day spend→post gap and
trim-to-prize amount indicate deliberate preparation around a 2021 key.
Author remains engaged and is escalating hint specificity, most recently
the falsifiable grey-map instruction on 2026-12-11 — behaviour more
consistent with a known, solvable puzzle being metered out than with an
abandoned or unsolvable one, though timing evidence alone cannot prove
solvability. Candidates 0, hits 0.

## Next step

Treat the 2026-12-11 grey-map statement as the current binding
constraint and prioritise seats that test it directly (grey `O`-pair
digits as selection/order map over grid positions, pairs, or the letter
cycle, including mirrored/doubled application) against the pubkey
oracle. In parallel, if the coordinator wants more author signal, the
cadence says to publish a specific, checkable intermediate theory
publicly — corrections have historically followed within days — rather
than waiting for a scheduled hint that this record shows does not exist.
