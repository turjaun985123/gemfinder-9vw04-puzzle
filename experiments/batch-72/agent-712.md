# Agent 712 — Draft post text v1 (Batch 72)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Cumulative 600 agents, HEAD `fa37186`, CI `48938713753` GREEN
(coordinator-supplied). Batch 72 is LEDGER/design with no flip
path. This file contains a **draft only**: nothing in it has
been published, no author has been contacted, and no lookup,
oracle, or gated execution was run. Publication would be a
Gate A owner decision (ROSTER8 header; seat 718 drafts the
options, seat 720 synthesises). No local build/linter/test/
grind was run; reading, grep, and counting only. CI is judge.
This file is the seat's only write; coordinator commits.

Sources read: `agents/ROSTER8.md` header + Batch 72 section
(seat 712 scope), `PUZZLE.md`, `HINTS.md`, and
`experiments/batch-71/README.md` (CONTROLS-DESIGN-READY /
CONTROLS-OPEN-CARRIED, cumulative 600, next = Batch 72 draft
only). Sibling seats 711/713–719 were not read and are not
assumed: where this draft touches purpose (711), parameter
phrasing (713), or venue/timing (714), it stays generic and
leaves the decision to those seats / the owner.

## 1. Source discipline for the draft

The draft in §3 uses **counts and facts only, taken only from
`PUZZLE.md` and `HINTS.md`**. Deliberate exclusions, even
where the source files contain the material:

- No candidate, fragment, scalar, or key material of any kind.
- No reproduction of the prize address or public key. Both are
  public puzzle facts in `PUZZLE.md`, but a clarification post
  does not need them, and counts/facts-only drafting is safer
  without key-shaped strings. The draft refers to "the prize
  address in the original post" instead.
- No verbatim 36-character mask string and no grid
  transcription. The draft states lengths and counts only.
  The token `9vw04` itself is retained: it is the puzzle's
  public name and the subject of two of the contradictions.
- No search-effort claims. This programme's internal counts
  (agents, batches, lanes) do not appear in the draft; they
  are not facts from `PUZZLE.md`/`HINTS.md` and would read as
  pressure rather than a question.
- Author claims are labelled as author claims (e.g. "close"
  reports), never restated as verified facts. Possibilities
  are labelled as possibilities (e.g. the grid may be cropped).

One internal discrepancy found while counting, recorded here
and **not** put in the public draft (it is our paperwork, not
the author's): `PUZZLE.md` says "see HINTS.md for all 26
posts", while `HINTS.md`'s header says 29 dated rows and a
direct count of dated table rows gives **29** (2024-12-21 to
2026-12-12). The draft therefore says "29 dated hint rows",
following the counted source. A coordinator may wish to fix
the `PUZZLE.md` cross-reference in a separate shared-file
edit; this seat does not edit shared files.

### Fact inventory the draft draws on (all traceable)

| Fact used | Value | Source |
|---|---|---|
| Original post | 2024-12-21, 0.02 BTC offered | PUZZLE.md / HINTS.md row 1 |
| Balance as recorded | 0.0202076 BTC, unmoved since 2024-11-28, verified 2026-12-10 per the cited record | PUZZLE.md on-chain |
| Grid | 21 rows × 50 = 1,050 characters, alternating letter/digit, no lowercase, five colours by pair | PUZZLE.md grid |
| Grid completeness | Bottom row at image edge; grid **may** continue past the picture | PUZZLE.md grid |
| Token example | 36-character example, token appearing twice in it | PUZZLE.md token; HINTS.md 2025-01-02 |
| Real WIF length | 51/52 characters; Base58 excludes `0` | PUZZLE.md token |
| Hint rows | 29 dated rows, 2024-12-21 to 2026-12-12 (counted) | HINTS.md |
| Rainbow theme | 8 of 29 rows (7 naming rainbows/rainbow table, 1 rainbow-emoji row); lookup target never stated | HINTS.md count; PUZZLE.md themes |
| Shanks / BSGS | Meme 2025-01-06; "very important here" 2025-01-13 | HINTS.md |
| No-software statement | 2025-01-09, "just your Brian" [sic] | HINTS.md |
| Mirror theme | 2025-01-04; mirror image + grey-numbers-as-map statement 2026-12-11 | HINTS.md |
| Skip cipher | 2026-03-01; interval and sequence unspecified | HINTS.md; PUZZLE.md themes |
| "Close" reports | Author statements 2025-01-13, 2026-11-21, 2026-12-09 — unverified | HINTS.md |
| Reduced key range | None published | PUZZLE.md on-chain |
| Promised breakdown | 2026-12-12: "Sometime next week I'll do a fast breakdown on the puzzle so far" | HINTS.md last row |

## 2. What the draft is trying to do (and not do)

Frame: a polite public summary-plus-questions post that the
promised breakdown could answer, written so it still reads
correctly if posted after the breakdown appears (the opening
acknowledges the promise rather than demanding one). It names
the four `PUZZLE.md` contradictions honestly and asks, for
each, which reading is intended — it does not accuse the
author of error, since the author has already said the
spelling is "incorrect on purpose" (2025-01-13), that things
are "not taking things at face value" (2026-11-21), and that
everything was said "even if technically not 'correct'"
(2026-11-21). It asks for **clarification of intent /
parameters**, never for the key, a fragment, or a shortcut
that would end the puzzle for everyone. Bracketed slots
(`[venue/link]`, `[date]`) are for seat 714 / the owner; the
draft is venue-neutral.

## 3. Draft post text v1 (unpublished)

> **Title (if the venue takes one):** The 9vw04 puzzle — a
> fact summary and four honest questions
>
> Hi all — a summary of what's publicly known about the
> 9vw04 puzzle, and the questions I hope the author's
> promised breakdown can clear up. Posting facts only; if
> I've got any of them wrong, corrections are welcome.
>
> **What's known**
>
> - The original post (21 Dec 2024) offered 0.02 BTC and said
>   everything needed for the private key is in the message.
>   The prize address in that post held 0.0202076 BTC,
>   unmoved since 28 Nov 2024, as last verified on
>   10 Dec 2026.
> - The attached image shows a grid of 21 rows × 50
>   characters (1,050 in total), alternating letters and
>   digits, with no lowercase letters, coloured by pair in
>   five colours. The bottom row sits right at the edge of
>   the image, so the grid may continue beyond the picture —
>   or may not.
> - The token 9vw04 appears in the post, and a later example
>   (2 Jan 2025) shows it appearing twice inside a
>   36-character string.
> - There are 29 dated hint posts on record (Dec 2024 to
>   Dec 2026). The recurring themes are rainbows / rainbow
>   tables (8 of the 29 rows), Daniel Shanks and baby-step
>   giant-step, looking in the mirror, a possible fixed-
>   interval skip cipher, and — most recently — grey numbers
>   described as a map for which characters to take and in
>   what order. The author has said a few people have been
>   very close, and on 12 Dec 2026 promised a breakdown of
>   the puzzle so far. No reduced key range has been
>   published.
>
> **Four things that don't fit together yet**
>
> These may all be deliberate — the author has said the
> spelling is incorrect on purpose and that things aren't to
> be taken at face value — but solvers can't tell which
> reading is intended:
>
> 1. The token contains a `0`, and the author has said it
>    "appears as is in the WIF" — but a WIF is Base58, which
>    has no `0` character at all. Is the token meant
>    literally, or is it a transformed/encoded form of
>    something that does appear?
> 2. The example string is 36 characters, but a real WIF is
>    51 or 52 characters. Is the example a shortened
>    illustration, a different format, or a clue about
>    length itself?
> 3. One hint says no software is needed — just your brain
>    and the post — while others point at baby-step
>    giant-step and rainbow tables, which are software
>    techniques. Is computation expected, and if a rainbow
>    table is involved, what is it meant to look up?
> 4. The grid contains no lowercase letters, but the token
>    contains lowercase `v` and `w`. Where would lowercase
>    characters come from — a transformation step, a
>    different source, or is case itself part of the clue?
>
> **What would help most**
>
> Not the answer — just which reading of each point above is
> the intended one, and, for the skip-cipher and grey-number
> map hints, what sequence they operate on. Even "that's
> deliberate, keep going" on any of the four would save
> solvers from chasing a reading that was never intended.
>
> Thanks to the author for the puzzle and the promised
> breakdown. [Link to original post / starting place, if the
> venue allows links.]

### Drafting notes (not part of the post)

- Length is one screenful; no tables, no code blocks, no
  key-shaped strings, so it survives venues that strip
  formatting. Seat 714 owns any venue-specific shortening.
- "As last verified on 10 Dec 2026" is load-bearing: the
  balance claim is dated, not asserted as live. If posting
  is delayed, that line must be re-dated or dropped — the
  prize recheck is a parent leg (ROSTER8 header), never a
  seat claim.
- The "close" reports are attributed ("the author has
  said"), matching their unverified status in `HINTS.md`.
- Question 3 asks what a rainbow table should look up —
  the exact gap `PUZZLE.md` records ("What the table should
  look up was never said") — without proposing an answer.
- The closing asks for reading-clarification only. It does
  not request the key, any fragment, a range, or private
  contact, and it does not mention this programme, agent
  counts, or search effort.
- If the promised breakdown lands before any posting
  decision, the draft must be re-checked against it first
  (intake is late-run Batch 61 / Batch 77 territory); posting
  questions the breakdown already answered would be noise.
  That check is a precondition, not an edit this seat can
  make now.

## 4. Honesty / compliance check

- Every number in the draft traces to the §1 inventory:
  0.02, 0.0202076, 21×50=1,050, five colours, 36, 51/52, 29
  rows, 8 rainbow rows, and the dates. No other quantities
  are asserted.
- All four `PUZZLE.md` contradictions are named, in the same
  order, with the author's own "on purpose / not at face
  value" framing included so the post does not misrepresent
  them as gotchas.
- No fragment, scalar, candidate, or key material; no
  address/public-key strings; no mask or grid transcription.
- Nothing published, nobody contacted, no lookup/oracle/
  gated execution, no shared-file edit, no commit.

## 5. Verdict

**DRAFT-V1-COMPLETE (unpublished).** A counts/facts-only
post text exists in §3, contradictions named honestly,
ready for seat 713's parameter phrasing, seat 714's
venue/timing options, seat 716's risk review, and seat
718's owner one-lines. It authorises no publication:
posting remains a Gate A owner decision, and the draft
must be re-checked against the promised breakdown if that
lands first. One paperwork item for the coordinator: the
26-vs-29 hint-count cross-reference in `PUZZLE.md` (§1).

Candidates checked: **0**. Hits: **0**. NOT SOLVED.
