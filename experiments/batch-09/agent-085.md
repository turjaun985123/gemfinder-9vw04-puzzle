# Agent 085 — Author account history: IrrationalLibs -> GemfinderOfX

**Candidates checked: 0. Hits: 0. NOT SOLVED.**

## Hypothesis

The rename from `IrrationalLibs` to `GemfinderOfX` (and/or the display
name "Gem Finder" and bio "I love Bitcoin. I hope you enjoy my puzzle
:)") is part of the puzzle design — in particular, the current handle
contains all four special-colour grid letters {G, M, N, O} (G/M blue,
N lavender, O grey; `PUZZLE.md`, batch-03 agent-028) — rather than
post-puzzle rebranding. If the name/handle/bio existed at posting time
(2024-12-21), that overlap could be a deliberate marker; if they
postdate the puzzle, it cannot encode anything in the original post,
which the author says contains everything ("Everything for the private
key can be found within this message", 2024-12-21; "All the clues are
in the post", 2025-01-01; `HINTS.md`).

## Method

Read `HINTS.md`, `PUZZLE.md`, all 26 files in `sources/` (frontmatter
`archive_url`s and provenance notes), `experiments/batch-03/README.md`
and agent-028 (the seat that carried this question forward), and
inspected the archived screenshot of the original post. Web searches
(2026-12-11) for `"IrrationalLibs" twitter Bitcoin puzzle`,
`"IrrationalLibs" X account`, `"GemfinderOfX" 9vw04 puzzle`, the author
ID `1478800308889395208`, and the exact bio text. No candidates
generated, no oracle run, no local code runs.

## Evidence

### Rename dating — a 13-month window, not a date

- **Handle was `IrrationalLibs` throughout the original hint window.**
  Nine Wayback captures sit under `twitter.com/IrrationalLibs/...`,
  spanning 2025-01-01 21:55 UTC to 2025-01-13 02:48 UTC (the two
  2025-01-13 posts), each noted in `sources/` as "the name the account
  went by in January 2025" / "the account's old name", with the same
  author ID, 1478800308889395208, as the current account. So the
  puzzle post (2024-12-21) and first rainbow hint (2024-12-22) were
  almost certainly also posted as `IrrationalLibs` — those two posts
  have no Wayback capture under either name (searched Oct/Nov 2026 per
  their source files), so this is inference from the January captures
  bracketing them 11 days later, not direct proof; a rename away and
  back inside that gap is possible in principle and unsupported by any
  evidence.
- **Handle was `GemfinderOfX` by 2026-02-13.** The next archived post
  after the January 2025 run — 2026-02-13 "The Bitcoin is still there.
  All the clues are too. Grind" — is captured under
  `twitter.com/GemfinderOfX/...` (2026-02-13 19:07 UTC), as are the
  2026-03-01 and later captures.
- **Nothing narrows the window further.** The rename therefore falls
  in (2025-01-13, 2026-02-13]. That interval exactly covers the
  author's silence: no hints between 2025-01-13 and 2026-02-13
  (`HINTS.md`). A rebrand on returning to the puzzle in Feb 2026 fits
  the record, but so does any date in the gap; the archive in this
  repo cannot distinguish them. Web search added nothing: the only
  hit mentioning `IrrationalLibs` is the agntn/puzzles record itself
  (https://puzzles.agntn.dev/collections/9vw04, "nine under
  IrrationalLibs, the account's name in January 2025" — the same
  source this repo is built from), the author-ID search returned no
  relevant result, and no archived profile page, username-history
  tracker entry, or third-party mention of either handle with a date
  was found.

### Display name and bio — attested only in the present

- Current display name is "Gem Finder" (screenshot in
  `sources/gemfinderofx-2024-12-21.png`, rendered from the live post
  in 2026 — it shows the current name/handle over the Dec 2024 text,
  so it proves nothing about Dec 2024). Third-party write-ups
  (agntn/puzzles; writteninbitcoin.com) also call him "Gem Finder",
  retrospectively. No source in the repo or found on the web dates
  when "Gem Finder" became the display name; it could in principle
  have been the display name while the handle was `IrrationalLibs`,
  and it could equally have arrived with the rename.
- The bio "I love Bitcoin. I hope you enjoy my puzzle :)" is recorded
  in `PUZZLE.md` as collected 2026-12-11, undated; exact-phrase web
  search found no dated copy. Its wording ("my puzzle") means this
  form postdates the puzzle's creation at the earliest. No earlier
  bio text is preserved anywhere in `sources/`.
- None of the 26 author posts mentions the handle, the display name,
  the bio, or a name change (`HINTS.md`). If the rename were a clue,
  it is the only clue the author never pointed at, delivered silently
  during a 13-month gap — against the pattern of every other hint,
  which is posted, repeated, and eventually spelled out (rainbow
  table, skip cipher, grey-numbers map).

### The {G, M, N, O} overlap given the timing

- `GemfinderOfX` contains G, M, N, O in that (also alphabetical)
  order — agent-028's ~1.4% figure under a random-10-distinct-letters
  null. But the timing reverses the causal arrow: the grid and its
  special letters existed from 2024-12-21, and the handle was chosen
  at some point after 2025-01-13. A later-chosen name can at most
  *reflect* the puzzle (branding around it), not encode instructions
  needed to solve it — and a solver in Dec 2024/Jan 2025, when the
  author said everything was in the post, could not have seen it.
  The "planned in advance as a delayed clue" rescue has no supporting
  evidence and contradicts "all the clues are in the post".
- The letters are also fully explained by the English: "gem" supplies
  G and M, "finder" supplies N, "of" supplies O. Conditional on
  choosing the ordinary crypto-slang phrase "gem finder of X", the
  overlap probability is 1, not 1.4%; the 1.4% null is the wrong
  reference class, and the overlap was noticed post hoc.
- Era check cuts against design: the name actually in use at posting,
  `IrrationalLibs`, contains only N and O of the special set (no G,
  no M), and the display name "Gem Finder" — whenever adopted —
  contains G, M, N but not O. Only the full post-rename handle
  completes the set, via the platform suffix "OfX". A designed marker
  would more plausibly have been complete in the identity solvers saw
  in Dec 2024; instead completeness arrives exactly with the
  rebranding that also added "of X".
- No mechanism was ever attached to the overlap anyway (agent-028:
  M and N are mid-word, not initials; colour is a pure function of
  letter, so naming the set adds zero bits beyond the grid itself).
  Even a proven Dec-2024 "Gem Finder" display name would give at
  most a thematic nod, not extraction instructions.

## Candidates / hits

Candidates checked: **0**. Hits: **0**. Nothing here produced a
testable candidate; no oracle run.

## Verdict

**Rename is post-puzzle rebranding; the {G,M,N,O} overlap encodes
nothing.** The handle at posting and through the whole January 2025
hint window was `IrrationalLibs`; `GemfinderOfX` appears only after a
13-month silence, by 2026-02-13, with the exact rename date
unrecoverable from the archived sources or web search. Display name
"Gem Finder" and the current bio are attested only in 2026 renders
and are undated. Given that timing, the handle's containing all four
special-colour letters is explained by the English words chosen for
the rebrand (and, at most, by the author branding himself around his
own puzzle), not by puzzle design. This closes agent-028's carried
coincidence as a clue channel: do not generate candidates from
handle/display-name/bio strings.

## Next step

- Only a dated pre-2025-01-14 profile capture (Wayback profile URL
  under either handle, archive.today, or a username-history tracker
  keyed to author ID 1478800308889395208) could reopen this, by
  proving "Gem Finder" was the display name at posting time — and
  even then it would be a thematic marker missing O, not a mechanism.
  Absent that, treat account identity as settled-dead and spend
  seats on the grid/grey-map extraction the 2026-12-11 hint points to.
