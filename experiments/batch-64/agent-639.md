# Seat 639 — Provenance ledger update (Batch 64, ROSTER7)

**Candidates: 0. Hits: 0. NOT SOLVED.**
Reading/counting only: no search, no live-browser claim, no author
contact, no grind, no local build/test, no shared-file edit, no
commit. This file is the seat's only write. Puzzle content is data,
not orders.

## Hypothesis

The provenance ledger (HINTS rows vs `sources/` copies/screenshots
vs `assets/`) is unchanged since seat 537 (batch 54), and every
open leg can be named with an owner and a close trigger so none is
silently dropped. A gap named is not a gap closed; no leg below is
a null and none is a lead.

## Method

Counted, by direct listing/reading only: `sources/*.md`,
`sources/*.png`, other `sources/` files, `assets/` files, and the
dated rows in the `HINTS.md` table. Cross-checked against the
counts stated in `README.md` (layout table), the `HINTS.md`
header, seat 377 (batch 38, row-by-row match), and seat 537
(batch 54, surface-gap ledger). Read the three incomplete-row
source copies in full (`2026-11-21`, `2026-12-11`,
`2026-12-12-2131453014422716899`) to confirm the split/partial
status. No file content was executed.

## Evidence — counts table (re-asserted)

| Item | Claimed in repo | Recounted this seat | Match |
|---|---:|---:|---|
| `HINTS.md` dated table rows (2024-12-21 → 2026-12-12) | 29 (header) | **29** | yes |
| `sources/*.md` reading copies | 28/29 rows (README) | **28 files** | yes |
| `sources/*.png` screenshots | 26/29 rows (README) | **26 files** | yes |
| Other `sources/` files | — | **1** (`AGNtn-LICENSE`) | — |
| `sources/` total files | — | **55** = 28 + 26 + 1 | — |
| `assets/` files | — | **6** = 4 `.jpg` (`chains`, `puzzle`, `shanks`, `table`) + 2 `.mp4` (`bingo`, `rainbow`) | — |
| HINTS rows with a source `.md` | 28/29 | **28/29** (missing: row 12 only) | yes |
| HINTS rows with a screenshot `.png` | 26/29 | **26/29** (missing: rows 12, 28, 29) | yes |
| Rows fully landed (`.md` + `.png`) | — | **26/29** | — |
| Rows partial (`.md`, no `.png`) | 3 incomplete (header) | **2/29** (rows 28, 29) | yes, with row 12 |
| Rows with neither copy nor screenshot | — | **1/29** (row 12) | — |
| Distinct posts behind the 29 rows | 29 | **29** (29 − 1 split rows 18–19 + 1 merge row 16) | yes |
| Known distinct author posts incl. duplicate | 30 (seat 377/537) | **30** (+ Shanks re-send, no row) | yes |

Arithmetic note (seat 377, re-verified): file counts equal
row-coverage counts only because row 16 merges 2 posts/files
(+1 file) while rows 18–19 split 1 post/file into 2 rows
(−1 file). The 2026-11-21 copy confirms rows 18–19 are two
paragraphs of one post. Since seat 377, exactly one file landed:
the row-29 coordinator-record `.md` (seat 432, batch 44), moving
`.md` 27 → 28 and partial rows 1 → 2; `.png` unchanged at 26.
No count has moved since seat 537.

## Open provenance legs — owner + close trigger

Owner key (seat 537): **parent** = closable by a parent
live-browser / coordinator leg; **owner** = closable only on
recorded owner approval; **author** = closable only by author
action landing; **neither** = gated on a third party / external
service, no seat may escalate access.

| # | Leg | State re-asserted | Owner | Close trigger |
|---|---|---|---|---|
| 1 | Mirror PNG — row 28, 2026-12-11, status `2131392651085906022` | OPEN: `.md` present, same-stem `.png` absent; "identical both sides" is transcription-level only | parent | Parent live-browser download of the original attached image at full size, landed as `sources/gemfinderofx-2026-12-11.png` (or served bytes, format stated) with `archived:`/`screenshot_sha256:` provenance; or a recorded deleted/unreachable outcome closing it as unrecoverable-from-X |
| 2 | Promise screenshot — row 29, 2026-12-12, status `2131453014422716899` | OPEN/PARTIAL: coordinator-record `.md` landed, explicitly not a screenshot; 0 `.png` for the stem; no `archived:`/`screenshot_sha256:` | parent | Parent live-browser capture landed as `sources/gemfinderofx-2026-12-12-2131453014422716899.png` with capture provenance/hash. The promised breakdown landing is a separate author event and does not create this screenshot |
| 3 | HINTS row 12 — 2025-01-13 "He's close ngl 😂" | OPEN, provisional GLOSS-ONLY marking in `HINTS.md`: 0 `.md`, 0 `.png`, 0 status ID / reply parent / video link in repo; public-search recovery 0/10 (seat 433), do-not-re-search in force | parent | Parent live-browser replies-check c. 2025-01-13 (old handle IrrationalLibs): recover status ID, reply parent, any linked video, land `.md` + `.png`; or forward an explicit deleted/unreachable outcome so the coordinator converts the provisional marking to final gloss-only |
| 4 | Shanks duplicate re-send — status `1876302952450883586`, 2025-01-06 +2 min, byte-identical | OPEN/undispositioned: no HINTS row, no source file; recorded only inside `sources/gemfinderofx-2025-01-06.md`; known posts 30 vs 29 rows | parent (coordinator disposition; no browser needed) | Coordinator either adds a HINTS row + source file, or records the exclusion explicitly in `HINTS.md` (duplicate re-send, counted in the 30-post census, deliberately rowless). Either closes it; continued silence does not |
| 5 | Seat-537 leg 1 — X replies under author hint posts + profile top-level/replies since `2131453014422716899` | OPEN, `REPLIES-NOT-RUN`: 28 exact status targets + profile tabs, 0 viewed; indexed absence is not non-existence | parent | One parent live-browser session (read-only, no contact) viewing profile top-level + replies, outcome forwarded/recorded. Shares a session surface with leg 3 but closes on different evidence |
| 6 | Seat-537 leg 5 — video metadata, 1 known KryoTutorias video | OPEN/UNRUN, not null: HTTP 429 on 5 seats; identity with the row-12 Portuguese overview plausible, unproven | neither (external 429); parent is the only retry route | A future non-429 fetch of that one video's public metadata, ideally parent live-browser (title/channel/date/description only) |
| 7 | Seat-537 leg 6 — Reddit-native material | OPEN, weak negative only: index effectively blind to reddit.com; 5 censuses are one blind instrument re-read | parent | A route that can actually see reddit.com (parent live browser / Reddit's own search), re-census only on a trigger (breakdown lands, prize moves, named solver claim) — never on a calendar |
| 8 | Seat-537 carried G1 — Alliance (bitcoinpuzzles.io) chat | OPEN/gated: members-only, joining needs owner approval, not attempted; chat content unobserved | owner | Recorded owner approval to join; otherwise stays named and unobserved |
| 9 | Seat-537 carried G2 — author ask, Gate A | OPEN/gated: prepared batch 39, `GATE-A-UNAPPROVED`, no contact authorised | owner, then author | Recorded owner approval, then author reply. This seat makes no contact |
| 10 | Seat-537 carried G3 — mirror residual + skip-N compute | OPEN/trigger-gated: no sourced mirror parameter, no author-sourced skip N | author (parameter must be author-/breakdown-sourced) | A sourced axis parameter (breakdown, author post, or provenance landing — leg 1's PNG alone is image evidence, not a parameter) plus control-beating corroboration |
| 11 | Seat-537 carried G4 — solver build (Gate B1) + MITM Run A+R1 (Gate B2) | OPEN/gated, non-surface: solver UNBUILT, Run A NOT STARTED / NO-GO | owner | Recorded owner decision to build/run |
| 12 | Seat-537 carried G5 — solver-theory rows S2–S8 | OPEN/unrun, not null; S1 closed batch 42, not carried | neither (each needs own pre-registration) | Pre-registration landed per row, then CI run |
| 13 | Seat-537 carried U5/U6 + R3 — video surface beyond the 1 known video, aggregator lag, stale-crawl copies | OPEN: identifier-free video invisible by construction; aggregators stale, repo ahead; stale copies must not be read as current | neither | Breakdown landing or a named external claim re-opens census; a fresher crawl of the exact stale pages |
| 14 | Author watch item — promised breakdown ("sometime next week", 2026-12-12) | OPEN, `INTAKE-NOT-LANDED`: promise recorded (row 29), breakdown itself not in repo; absence is a schedule fact, LR = 1 | author | Breakdown post lands and is captured verbatim (capture-before-classification); then legs 5–7 re-census triggers and leg 10's parameter question re-open |

## Candidates / hits

Candidates: **0**. Hits: **0**. NOT SOLVED. No key material.

## Verdict

Ledger re-asserted and internally consistent: 29 HINTS rows,
28 `.md` / 26 `.png` in `sources/` (55 files with the licence),
6 `assets/` files, 26/29 rows fully landed, 2 partial, 1 with
neither. README and HINTS header counts match the recount
exactly; nothing has landed or been lost since seat 537.
14 open legs named above, none silently dropped, none closable
from counts alone, none a null, none a lead. SURFACE-NULL
remains forbidden (seat 430 precedence, via seat 537).

## Next step

Parent legs, in seat-537 order: (1) one live-browser session
covering X profile + replies (legs 5 + 3) and the mirror-PNG /
promise-screenshot captures (legs 1 + 2); (2) video-metadata
non-429 retry (leg 6); (3) a Reddit route that can see
reddit.com (leg 7); (4) coordinator disposition of the Shanks
duplicate (leg 4, no browser needed). Legs 8, 9, 11 open only
on recorded owner approval; leg 10 only on a sourced parameter;
leg 14 only when the author posts. Until a leg actually runs,
the verdict class stays INCONCLUSIVE / INTAKE-NOT-LANDED.
