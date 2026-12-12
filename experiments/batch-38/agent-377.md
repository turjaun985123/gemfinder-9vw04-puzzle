# Seat 377 — sources/HINTS ledger completeness

Scope: counts and file matching only. No author contact.
Candidates: 0. Hits: 0.

Read: `HINTS.md`, `PUZZLE.md`, the `sources/` listing, and every
`sources/*.md` transcript needed to assign same-date rows to files.

## Recount

| Item | Claimed | Recounted |
|---|---:|---:|
| `HINTS.md` title | 26 posts, 31 hint records | **29 table rows** |
| Distinct posts represented by those rows | — | **29** (29 rows − 1 split + 1 merge, below) |
| `PUZZLE.md` hint-theme pointer | "all 26 posts" | stale; 29 rows / 29 distinct posts |
| `sources/` files | — | **54** = 27 `.md` + 26 `.png` + 1 `AGNtn-LICENSE` |
| Source `.md` matched to a HINTS row | — | **27/27**, 0 orphan `.md` |
| HINTS rows with a source `.md` | — | **27/29** |
| HINTS rows with a screenshot `.png` | — | **26/29** |
| Rows fully landed (`.md` + `.png`) | — | **26/29** |
| Rows partial (`.md`, no `.png`) | — | **1/29** |
| Rows with neither copy nor screenshot | — | **2/29** |

Arithmetic check: 27 rows have a copy, but that is 27 files only
because row 16 merges 2 posts/files (+1) while rows 18–19 split
1 post/file into 2 rows (−1). Same offset for PNGs: 26 rows,
26 files.

The "31 hint records" figure is not reproducible from the table
(29 rows) under any counting rule stated in the repo. The
"26 posts" figure matches exactly the pre-2026-12-11 source set:
26 `.md` + 26 `.png` for rows 1–27, of which 26/27 rows are
fully landed and 1 is missing entirely (row 12). Rows 28–29
(2026-12-11/12) are 0/2 fully landed.

`HINTS.md` line 2, "Full reading copies + screenshots in
`sources/`", is therefore false for 3 of 29 rows (12, 28, 29).

## Row-by-row match

Stem = `sources/gemfinderofx-<stem>.md` + same-stem `.png`,
unless flagged. Row numbers are table order in `HINTS.md`.

| # | Date | Row (short) | Source stem | Status |
|---:|---|---|---|---|
| 1 | 2024-12-21 | Original post | `2024-12-21` | landed |
| 2 | 2024-12-22 | Don't really like rainbows | `2024-12-22` | landed |
| 3 | 2025-01-01 | All clues in post | `2025-01-01` | landed |
| 4 | 2025-01-02 | 5 chars appear 2×, mask | `2025-01-02` | landed |
| 5 | 2025-01-04 | Look in the mirror | `2025-01-04-1875410257754882121` | landed |
| 6 | 2025-01-04 | Don't like rainbows / else in post | `2025-01-04-1875574373853360303` | landed |
| 7 | 2025-01-05 | Small overlooked thing | `2025-01-05-1875737695177339343` | landed |
| 8 | 2025-01-05 | "WIF" | `2025-01-05-1875982446598181044` | landed |
| 9 | 2025-01-06 | Shanks meme | `2025-01-06` | landed |
| 10 | 2025-01-09 | Just your Brian | `2025-01-09` | landed |
| 11 | 2025-01-13 | WIF / rainbows / Shanks BSGS | `2025-01-13-1878634169410203733` | landed |
| 12 | 2025-01-13 | "He's close ngl 😂" | — | **MISSING .md + .png** |
| 13 | 2025-01-13 | Spelling incorrect on purpose | `2025-01-13-1878635172754788512` | landed |
| 14 | 2026-02-13 | Bitcoin still there / Grind | `2026-02-13` | landed |
| 15 | 2026-03-01 | Every Nth character | `2026-03-01` | landed |
| 16 | 2026-11-16 | Rainbow GIF, confirmed "Yes" | `2026-11-16-2122181658984284485` **and** `2026-11-16-2122360200921550936` | landed, **2 posts merged in 1 row** |
| 17 | 2026-11-16 | 0 zero, appears as is in WIF | `2026-11-16-2122436606015713739` | landed |
| 18 | 2026-11-21 | Correct / 1 person really close | `2026-11-21` (shared with row 19) | landed, **1 post split over 2 rows** |
| 19 | 2026-11-21 | Not at face value | `2026-11-21` (shared with row 18) | landed, split |
| 20 | 2026-11-24 | Good luck / rainbow table `#` plate | `2026-11-24-2125092863038124541` | landed |
| 21 | 2026-11-24 | Math / utility of 🌈 hints | `2026-11-24-2125356189613781186` | landed |
| 22 | 2026-11-27 | BINGO GIF | `2026-11-27` | landed |
| 23 | 2026-12-08 | Making good headway | `2026-12-08-2130391382930112544` | landed |
| 24 | 2026-12-08 | Rainbow table my friend | `2026-12-08-2130427801325154716` | landed |
| 25 | 2026-12-08 | Rainbow-table chain diagram | `2026-12-08-2130433759522791891` | landed |
| 26 | 2026-12-09 | Wouldn't be much of a puzzle / so close | `2026-12-09-2130463673206616566` | landed |
| 27 | 2026-12-09 | Good starting place + privatekeys.pw | `2026-12-09-2130716105316642937` | landed |
| 28 | 2026-12-11 | Mirror / grey numbers are a map | `2026-12-11` (.md only) | **PARTIAL: .png missing** (known) |
| 29 | 2026-12-12 | Breakdown promised "sometime next week" | — | **MISSING .md + .png** (known) |

## Findings beyond the two known gaps

1. **Row 12 is a third gap, previously unflagged in this ledger.**
   2025-01-13 has 3 HINTS rows but only 2 source files; rows 11
   and 13 match them by transcript, leaving "He's close ngl 😂"
   with no copy and no screenshot. Its status ID appears nowhere
   in `HINTS.md`, `PUZZLE.md`, or the two 2025-01-13 source files,
   so it cannot even be named under the date+ID convention
   (16 of 27 `.md` use date+ID, 11 use date only) until the ID
   is recovered from outside these files.
2. **Row 16 merge / rows 18–19 split are real, not errors, but
   undocumented.** Row 16 = GIF post + separate "Yes" confirmation
   post. Rows 18–19 = two paragraphs of the single 2026-11-21
   post (whose transcript also has a closing "Best of luck 💪"
   that no row records). Any row-count = post-count assumption
   breaks on these; the coincidence that rows and distinct posts
   both total 29 hides two opposite offsets.
3. **One known author post is in neither ledger.**
   `sources/gemfinderofx-2025-01-06.md` notes the author re-sent
   the identical Shanks picture 2 minutes later as status
   `1876302952450883586`. It has no HINTS row and no source file.
   Counting it, known distinct author posts = 30, not 29.
   Coordinator must either add it or record it as a deliberate
   duplicate exclusion; currently the exclusion is silent.
4. **Row 28's copy is off-template.** It is the only `.md` with
   no same-stem `.png`, no `archived:`/`screenshot_sha256:`
   frontmatter, and no Screenshot section; it is also the only
   HINTS row carrying an explicit `sources/…` link (1/29 rows),
   so traceability for the other 28 rows is by date/content only.
5. **`PUZZLE.md` is behind HINTS by 2 rows.** It says "all 26
   posts", is dated collected 2026-12-11, and contains neither
   the 2026-12-11 grey-map hint nor the 2026-12-12 breakdown
   promise in its facts or hint themes.

## Breakdown post (row 29): INTAKE-NOT-LANDED

- Intake done: 1 HINTS row (2026-12-12) with quoted text, status
  URL `https://x.com/GemfinderOfX/status/2131453014422716899`,
  time note 00:16, and the caveat that replies were not visible
  logged-out.
- Not landed: 0 source files (no `.md`, no `.png`), 0 mentions
  in `PUZZLE.md`, and no later HINTS row recording the promised
  breakdown itself. Within this repo the promise is the last
  record; whether the breakdown has since been posted is not
  established by these files and was not checked (counts only,
  no author contact).

## Exact coordinator fix list

1. `HINTS.md` title: replace "(26 posts, 31 hint records)" with
   "(29 rows, 29 distinct posts; 27 landed in `sources/`)", or
   state a counting rule that reproduces "31". Do not keep both
   stale numbers.
2. `HINTS.md` line 2: qualify "Full reading copies + screenshots"
   with the 3 exceptions (rows 12, 28, 29), or land the files in
   items 4–6 first and then keep the sentence.
3. Annotate row 16 as 2 posts and rows 18–19 as 1 post, naming
   the source stems, so row count is never read as post count.
4. Land row 29: create
   `sources/gemfinderofx-2026-12-12-2131453014422716899.md` +
   same-stem `.png` in the standard template (url/author/date/
   archived/screenshot_sha256, transcript, screenshot), then
   flip its status from INTAKE-NOT-LANDED to landed.
5. Land row 28's screenshot:
   `sources/gemfinderofx-2026-12-11.png`, plus `archived:` and
   `screenshot_sha256:` frontmatter and a Screenshot section in
   the existing `.md`.
6. Land or explicitly waive row 12: recover its status ID
   (absent from the repo), then create the date+ID `.md` + `.png`;
   until then mark the row "no source copy" in `HINTS.md` itself.
7. Disposition the duplicate Shanks re-send
   (`1876302952450883586`): add a row/file, or add one line to
   `HINTS.md` recording it as an excluded duplicate.
8. `PUZZLE.md`: change "all 26 posts" to 29, and add the
   2026-12-11 grey-map hint and the 2026-12-12 breakdown promise
   to hint themes — or date-stamp `PUZZLE.md` as pre-2026-12-11
   so its silence is not read as absence.
9. Optional consistency: add the explicit source stem to every
   HINTS row (currently 1/29), which makes this audit a lookup
   instead of a transcript-matching exercise.

After items 4–6 land, the ledger would read 29/29 rows fully
landed, 29 `.md` + 29 `.png` (row 16's second file and rows
18–19's shared file offsetting), 0 missing.

Candidates: 0. Hits: 0.
