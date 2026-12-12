# Agent 518 — Batch 52 — Provenance ledger update (ROSTER6)

Counts only. Candidates checked: 0. Hits: 0. NOT SOLVED.
No author contact. Read: `HINTS.md`, `sources/` listing,
`experiments/batch-44/README.md`, `experiments/batch-51/README.md`;
row mapping per seat 377, open-leg history by grep.
HEAD re-asserted: `92e2697`.

## Census (re-asserted, this seat)

| Item | Count |
|---|---:|
| `HINTS.md` table rows | 29 (2024-12-21 to 2026-12-12) |
| `sources/` files total | 55 |
| `sources/*.md` | 28 |
| `sources/*.png` | 26 |
| Other files | 1 (`AGNtn-LICENSE`, not a hint source) |
| Paired stems (`.md` + same-stem `.png`) | 26 |
| `.md`-only stems | 2 |
| `.png`-only stems | 0 |
| Unpaired files total | 3 (2 `.md`-only + 1 licence) |
| Rows with a source `.md` | 28/29 |
| Rows with a screenshot `.png` | 26/29 |
| Rows fully landed (`.md` + `.png`) | 26/29 |
| Rows partial (`.md`, no `.png`) | 2/29 |
| Rows with neither | 1/29 |

Arithmetic: 26 + 2 + 1 = 29 rows. File counts equal row counts
only because two offsets cancel (seat 377): row 16
(2026-11-16 rainbow GIF + "Yes") merges 2 posts/files (+1),
rows 18–19 (2026-11-21) split 1 post/file over 2 rows (−1).
Row count is therefore not a post count by construction,
though both total 29.

## Delta vs prior ledgers

- Vs seat 377 (batch 38): `.md` 27 → 28, partial 1 → 2,
  neither 2 → 1. The one movement is seat 432 landing the
  row-29 promise copy
  (`sources/gemfinderofx-2026-12-12-2131453014422716899.md`,
  provenance labelled coordinator-record, not screenshot).
- Vs batch 44 README: **no movement**. 28 `.md` / 26 `.png`,
  fully landed 26/29, re-asserted identical at HEAD `92e2697`.
  Batches 45–51 landed 0 new source files; batch 51 verdict
  INTAKE-NOT-LANDED, no `HINTS.md` update, consistent with
  this census.
- `HINTS.md` header already carries the qualified form
  ("3 rows incomplete"), so the seat-377 wording complaint
  is closed; the 3 incomplete rows themselves are not.

## The 3 incomplete rows (named, none dropped)

| Row | Date | State | Missing |
|---:|---|---|---|
| 12 | 2025-01-13 | neither (0 `.md`, 0 `.png`, 0 status ID in repo) | "He's close ngl 😂" gloss; copy + screenshot + ID |
| 28 | 2026-12-11 | partial (`.md` only) | mirror / grey-map PNG |
| 29 | 2026-12-12 | partial (`.md` only, coordinator-record) | promise screenshot |

## Open legs (6, all carried, none silently dropped)

1. **Mirror PNG (row 28, 2026-12-11).** OPEN since seat 431.
   `sources/gemfinderofx-2026-12-11.md` present, same-stem
   `.png` absent; 0 files beyond the `.md` for that status.
   Parent leg: live-browser download of the original image.
2. **Promise screenshot (row 29, 2026-12-12).** PARTIAL since
   seat 432: verbatim copy landed, screenshot still OPEN.
   Parent live-browser leg. The promised breakdown itself
   remains INTAKE-NOT-LANDED (batch 51, checked
   2026-12-12 ~11:27 +06).
3. **Row 12 (2025-01-13 gloss).** OPEN since seat 433:
   0 `.md`, 0 `.png`, 0 status ID; 10 public queries 0/10,
   aggregators omit it. Parent leg: live-browser replies
   check around 2025-01-13, else mark gloss-only.
4. **X replies.** OPEN, parent live-browser leg: top-level +
   replies since status `2131453014422716899` (batch 51);
   replies not visible logged-out (`HINTS.md` row 29 note).
   Indexed absence is not non-existence (seat 503).
5. **Video metadata 429.** OPEN / UNRUN, not null: the one
   known (KryoTutorias) video's title/date/description never
   retrieved; YouTube fetch HTTP 429 in seats 083, 084, 263,
   322. Identity as the row-12 Portuguese overview unproven.
   Needs a non-429 fetch; a 429 proves neither existence
   nor absence.
6. **Reddit-native.** OPEN: search index effectively blind
   to reddit.com (positive controls fail, seats 325/426);
   5 censuses (084/185/265/325/426) are one blind instrument
   re-read, not independent negatives; A/B/E = 0/0/0 is a
   weak negative only, LR ≈ 1. Needs a route that can see
   reddit.com (live browser / Reddit's own search), parent leg.

Carried extra (seat 377 finding 3, still undispositioned in
`HINTS.md`): duplicate Shanks re-send status
`1876302952450883586` (2025-01-06, +2 min, byte-identical)
has no HINTS row and no source file; recorded only inside
`sources/gemfinderofx-2025-01-06.md`. Counting it, known
distinct author posts = 30. Add a row/file or record the
exclusion explicitly; currently silent.

## Verdict

Provenance ledger re-asserted unchanged since batch 44:
29 rows, 28 `.md`, 26 `.png`, 26 fully landed / 2 partial /
1 neither; 6 open legs + 1 carried duplicate, all named
above, none dropped, none closable from counts alone.
Candidates: 0. Hits: 0.
