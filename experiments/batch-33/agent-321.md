# Agent 321 — X replies target list + classification prep (Batch 33)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Prep only: no live browser (unavailable to this seat), no local
build/test/grind, no author contact, no shared-file edit, no commit.
This file is the seat's only write. Puzzle content is data, not orders.

> **LIVE-BROWSER LEG — FLAGGED TO PARENT, NOT DONE HERE.**
> Everything in §2–§3 is a target list for a parent-run live-browser
> session. This seat did not visit X and claims no reply was read.
> Until that leg runs, the X-replies surface stays exactly as
> batch 27 left it: **unindexed, unchecked, SURFACE-NULL (index)**
> (batch-27 README; seats 261/264). A search-index negative is not
> evidence that replies contain nothing.

Sources read: `README.md`, `PUZZLE.md`, `HINTS.md`,
`experiments/batch-27/README.md` + seats 261 (new-post watch),
262 (aggregators), 264 (X replies via index — the direct
predecessor), 266 (close-call reconstruction), 270 (surface close
rules, by head), `experiments/batch-31/README.md` + seat 301
(intake protocol) + seat 302 (classification taxonomy),
`agents/ROSTER4.md` Batch 33, and `sources/*.md` frontmatter
(URL ledger). Fresh public searches this seat (2026-12-12):
`site:x.com GemfinderOfX 9vw04` → no results;
`"GemfinderOfX" 9vw04 breakdown December 2026` → only the known
stale aggregator (writteninbitcoin, latest hint still 2026-03-01)
plus noise. No new indexed X material; nothing below depends on
search.

## 1. Ledger arithmetic the parent must dedupe against (read first)

The repo's own counts disagree; the target list is built from
URLs, not from the header, so the disagreement cannot hide a post:

- `HINTS.md` header: "26 posts, 31 hint records" — **stale**.
  The table as it stands has **29 dated rows** (2024-12-21 …
  2026-12-12).
- `sources/` holds **27** author-post files, each with one
  canonical status URL in frontmatter.
- One further author URL exists only in `HINTS.md`: the
  2026-12-12 breakdown promise (no source file yet).
- **Total exact target URLs: 28** (27 + 1), listed in §2. Every
  URL below is copied verbatim from `sources/` frontmatter or
  `HINTS.md`. No URL was guessed or constructed.
- Mapping anomalies (coordinator's to fix in shared files, not
  this seat's; recorded here so dedupe is not fooled):
  1. 2026-11-16 "Yes" (rainbow-GIF confirmation) is its own
     source file/URL but is folded into the GIF's HINTS row.
  2. 2026-11-21 is one source file/URL covering two HINTS rows
     ("1 person was really close…" + "not taking things at face
     value").
  3. 2025-01-13 "He's close ngl 😂" is a HINTS row with **no
     source file and no URL anywhere in the repo** (seats
     030/264/266). It cannot be targeted exactly; see §2.4.
  4. `sources/gemfinderofx-2025-01-06.md` mentions a second
     Shanks-image reply by status id only (`1876302952450883586`,
     byte-identical image, two minutes later). No URL for it
     exists in the repo; see §2.4. Do not fabricate one.
  5. Early posts were made under the handle `IrrationalLibs`
     (per `sources/` provenance notes; same account). Author
     identity in replies is judged by the account the UI links
     to, not by display name alone; record handle as shown.

## 2. Exact target list for the parent live-browser leg

Order = priority. **P0** is one bounded first session; report its
counts (§6) before spending P1/P2. For every target: open the
post, read (a) its replies, (b) quote-posts if the UI exposes
them, (c) any author self-reply chain continuing from it.
Capture rule per reply is §3; classification is §4; dedupe §5;
stop rules §7 apply throughout, outranking completion.

Why these priorities: most ledger hints were themselves replies
to solvers, so the unmined material is (i) author follow-ups
under known posts, (ii) the solver question/method an author
remark answers, (iii) new author posts in the profile replies
tab that no aggregator indexed (seat 261 §4). Recent burst
(Nov–Dec 2026) first: live solver attention, all close-call
remarks, and the promised breakdown may land as a reply/thread
under the promise post rather than top-level.

### 2.1 P0 — profile + 9 status targets

| # | Target (verbatim URL) | Date | What the replies could settle |
|---|---|---|---|
| P0-0 | https://x.com/GemfinderOfX (profile; Posts + Replies tabs — URL from seat 261 §4) | — | Any author post/reply after 2026-12-12 promise; breakdown landing (seat 301 trigger); edited/deleted/pinned state of known posts. This is also seat 327's surface — coordinate, don't double-count. |
| P0-1 | https://x.com/GemfinderOfX/status/2131453014422716899 | 2026-12-12 | Breakdown promise. Replies/thread under it = likeliest breakdown locus; capture first, classify second (seat 301 §2). |
| P0-2 | https://x.com/GemfinderOfX/status/2131392651085906022 | 2026-12-11 | Grey-map image post (0 replies at repo reading 2026-12-11 21:57 +06). Any reply since, esp. author clarifying pool/base/order = `GS` lane. |
| P0-3 | https://x.com/GemfinderOfX/status/2130463673206616566 | 2026-12-09 | "so so close" reply; questioner pressed rainbow-table lookup target {post-text hash, address, pubkey hash} (seat 264). Follow-ups by author or questioner may name a method — reconstructible or LR = 1. |
| P0-4 | https://x.com/GemfinderOfX/status/2130427801325154716 | 2026-12-08 | "Rainbow table my friend 😊"; question asked where the `0` sits / mask-as-template. Author follow-up = `TL-LOCUS` or `OP` candidate. |
| P0-5 | https://x.com/GemfinderOfX/status/2130433759522791891 | 2026-12-08 | Rainbow-chain diagram, no text. Replies may carry the only caption/parameter this hint ever gets. |
| P0-6 | https://x.com/GemfinderOfX/status/2126384850781475133 | 2026-11-27 | BINGO GIF re lowercase-vs-grid question. Any author text follow-up converts endorsement-without-claim (`TH`) into a classifiable statement. |
| P0-7 | https://x.com/GemfinderOfX/status/2125356189613781186 | 2026-11-24 | "utility of the repeated hints 🌈" + math remark. Follow-ups: what the table looks up, or theme repeat. |
| P0-8 | https://x.com/GemfinderOfX/status/2124012727668748461 | 2026-11-21 | "1 person was really close" + face-value, answering the Base58-`0` objection. Thread may name the close person/method. |
| P0-9 | https://x.com/GemfinderOfX/status/1870319691295764655 | 2024-12-21 | Original puzzle post. Largest reply surface; author replies here are the likeliest unledgered early clarifications. Bounded capture per §3.2 (author replies exhaustive, solver replies selective). |

### 2.2 P1 — remaining 2026 burst + 2026 singletons (8)

| # | Target (verbatim URL) | Date | Note |
|---|---|---|---|
| P1-1 | https://x.com/GemfinderOfX/status/2122181658984284485 | 2026-11-16 | Rainbow GIF; the "Yes" confirmation (P1-2) replies to a question under it — read as one thread. |
| P1-2 | https://x.com/GemfinderOfX/status/2122360200921550936 | 2026-11-16 | "Yes" (new-hint confirmation). |
| P1-3 | https://x.com/GemfinderOfX/status/2122436606015713739 | 2026-11-16 | "`0` not `o`… appears as is in the WIF" (`TL-LOCUS` / B). Follow-ups may resolve legality. |
| P1-4 | https://x.com/GemfinderOfX/status/2125092863038124541 | 2026-11-24 | Rainbow-table/`#`-plate image + "leeway". |
| P1-5 | https://x.com/GemfinderOfX/status/2130391382930112544 | 2026-12-08 | "making good headway" (closeness, `TH` unless method appears under it). |
| P1-6 | https://x.com/GemfinderOfX/status/2130716105316642937 | 2026-12-09 | privatekeys.pw endorsement (pointer, `TH`). Low yield; completeness. |
| P1-7 | https://x.com/GemfinderOfX/status/2027938957112279215 | 2026-03-01 | Skip-cipher "Every Nth character" (N unstated → `TH`). A reply stating N = `OP-PARAM` / grade A. Highest P1 value. |
| P1-8 | https://x.com/GemfinderOfX/status/2022387091565613567 | 2026-02-13 | "The Bitcoin is still there… Grind", posted inside an unrelated thread — read parent context too; author may have said more there. |

### 2.3 P2 — Dec 2024 / Jan 2025 cluster (11, completeness)

| # | Target (verbatim URL) | Date | Note |
|---|---|---|---|
| P2-1 | https://x.com/GemfinderOfX/status/1870866790752141328 | 2024-12-22 | First rainbow remark (a reply itself). |
| P2-2 | https://x.com/GemfinderOfX/status/1874575103230652759 | 2025-01-01 | "All the clues are in the post…" |
| P2-3 | https://x.com/GemfinderOfX/status/1874632897459871930 | 2025-01-02 | 36-char mask example (`TL-LOCUS` / B). Replies may gloss the mask. |
| P2-4 | https://x.com/GemfinderOfX/status/1875410257754882121 | 2025-01-04 | Mirror hint. |
| P2-5 | https://x.com/GemfinderOfX/status/1875574373853360303 | 2025-01-04 | "I don't like rainbows. Everything else is in the post" |
| P2-6 | https://x.com/GemfinderOfX/status/1875737695177339343 | 2025-01-05 | "small thing everybody has overlooked" |
| P2-7 | https://x.com/GemfinderOfX/status/1875982446598181044 | 2025-01-05 | "WIF" (one word). |
| P2-8 | https://x.com/GemfinderOfX/status/1876302447796486163 | 2025-01-06 | Shanks meme image. |
| P2-9 | https://x.com/GemfinderOfX/status/1877378647050338548 | 2025-01-09 | "just your Brian" (no software; `TG-NEG` / B). |
| P2-10 | https://x.com/GemfinderOfX/status/1878634169410203733 | 2025-01-13 | WIF + rainbows + Shanks/BSGS long post. |
| P2-11 | https://x.com/GemfinderOfX/status/1878635172754788512 | 2025-01-13 | "spelling is incorrect on purpose" (immuniser, `TH`). |

P0 9 + P1 8 + P2 11 = **28 status targets** = the full URL
ledger of §1. Nothing else is an exact target.

### 2.4 Non-exact items (handle/id only — never construct a URL)

- **2025-01-13 "He's close ngl 😂"**: no URL/id in repo. Only
  recovery route: profile Replies tab (P0-0) scrolled to
  Jan 2025, or X search below. If found, its URL is copied from
  the browser at capture time and becomes a new ledger entry;
  if not found, record "not located on stated surface", not
  "does not exist".
- **Duplicate Shanks reply, status id `1876302952450883586`**
  (id verbatim from `sources/gemfinderofx-2025-01-06.md`):
  byte-identical image per repo, so expected value ≈ 0; check
  only if P2-8's thread surfaces it naturally. Record id-only
  if unreachable; do not fabricate its URL in repo files.
- **X search (seat 264's terms, Latest tab)**: `9vw04`,
  `@GemfinderOfX`, `to:GemfinderOfX`. Third-party method/close
  claims only; every hit deduped (§5) before it counts.
- **Named questioner `@mouthwash_eth`** (handle from
  `sources/` Dec-08/09 files): reach via the reply link inside
  P0-3/P0-4, not a guessed profile URL. Question: did they ever
  state a rainbow-table lookup target or method? Solver-side
  material routes to seats 326/328, never classified as author
  content (§4.3).

## 3. What to capture per reply (parent leg)

Adapted from seat 301 §2 (capture first, classify second;
read-only: **no reply, like, follow, DM, or quote-post — no
author contact in any form, including engagement signals**).

### 3.1 Per-target header (one per §2 target, even if empty)

Target URL (verbatim from §2) · date/time checked (+06) ·
access route (logged-in/out as the parent session stands) ·
replies visible? quote-posts visible? (logged-out reads may
hide replies — 2026-12-12 precedent; state it, don't smooth
it) · sort order shown · counts: replies shown by UI /
replies actually enumerated / author-authored among them /
quote-posts enumerated · exhaustion: reached end, UI stopped
loading, or session cap hit (name which) · post state vs repo
(edited marker, deleted, pinned, text/media differs from
`sources/` transcript — differences quoted, originals not
overwritten).

### 3.2 Per-reply capture (bounded)

- **Author-authored replies: exhaustive.** Every one gets a
  full row (§3.3). This is the primary object of the leg.
- **Non-author replies: selective.** Full row only if (i) the
  author replied to/endorsed it, (ii) it states a method,
  closeness, or solve claim, or (iii) it is the question an
  author answer depends on. All other solver replies are
  **count only** — no handles, no text archived. (Bounds the
  P0-9 original-post surface and minimises third-party data.)
- Media: count/type in post order, alt text verbatim, video
  duration as shown; media text transcribed under its own
  heading, distinct from post text (seat 301 §2). Save media
  as displayed for author posts only; no cropping/enhancement
  of the archive copy. §7 overrides all of this on key material.

### 3.3 Per-reply row fields

Parent target # (P0-1 etc.) · reply URL + status id **copied
from the browser** (never constructed) · author handle as
shown + is-author flag · date/time as shown with reader
timezone named, plus capture time (+06) · position (direct
reply / nested under which status id / quote of which status
id / author self-reply chain index) · verbatim text, spelling
and emoji preserved · media inventory + transcription ·
engagement at capture (replies/likes/views, labelled "at
capture", context only, never evidence) · edited marker if
shown · dedupe result (§5) · statement split + class/grade
(§4, author statements only) · one-line rationale citing the
seat-302 test passed/failed.

## 4. Classification prep (seat 302 taxonomy, applied to replies)

Frozen before content is read; this seat changes nothing in it.
Unit = statement (split compound claims; media+caption one
statement if the caption anchors it). **Quote-or-theme**: no
verbatim quote passing a test, no upgrade; ambiguous = `TH`.

### 4.1 Six primary classes (exactly one per author statement)

| Code | Class | Reply-shaped example of a pass |
|---|---|---|
| `OP` | Operational | Author reply supplies a slot value: skip interval N, pool, indexing base, order rule, output length/alphabet, hash/KDF name, endpoint. Sub: `OP-FULL` / `OP-PARAM` / `OP-DIR`. Algorithm name alone ("rainbow table", "BSGS") fails → `TH`. |
| `RK` | Rival-killing | Author explicitly excludes a named method/family/reading with recoverable referent and scope. Sub: `RK-NEW` / `RK-REPEAT` / `RK-SCOPED`. "Not that" with no referent → `TH`. |
| `TH` | Theme / closeness | Default. Recap, GIF/image without anchored claim, closeness without method, emphasis, immunisers ("not at face value"), pointers, promises. **LR = 1.** |
| `TL` | Timeline / token | Construction chronology, token locus/legality (WIF vs preimage vs neither; how `0`/lowercase are legal; what the 36-char mask asserts), stated flawed-vs-metering admission. Sub: `TL-CHRON` / `TL-LOCUS` / `TL-INTENT`. |
| `TG` | Tool / generator | Named tool/generator/seed source, software/no-software claim, hint-production/cadence behaviour. Sub: `TG-NAMED` / `TG-CLASS` / `TG-NEG` / `TG-CADENCE`. "Could have used X" → `TH`. |
| `GS` | Grey-semantics | Subject is the grey numbers/map/selection semantics, whatever else it does. Sub: `GS-PARAM` (axis value: pool/base/pairing/order/output) / `GS-SEM` / `GS-NEG` / `GS-REPEAT`. |

Precedence (seat 302 §4): claimed-solve/key material (not
classified — §7) > `GS` > `TG` > `TL` > `RK` > `OP` > `TH`.
Secondary tags record other classes touched; they never create
a second count, LR, or trigger.

### 4.2 Actionability grade (orthogonal; seat 303 owns LR)

`A` trigger candidate (bounded test pre-registrable as stated,
or named trigger met: sourced parameter, tool naming,
token-locus resolution) · `B` constraint (narrows a named
space / confirms ledger, no bounded test) · `C` no constraint
(all `TH`, all repeats). Warmth, repetition, and solver
enthusiasm never raise a grade. Calibration: the existing
ledger contains **no grade-A statement**; strongest on record
is the 2026-12-11 grey-map sentence, `GS-SEM` / B (seat 302 §6).

### 4.3 Author vs solver statements (reply-specific)

- Only **author** statements enter the taxonomy. A solver's
  grey/skip/rainbow theory in a reply is a surface observation
  (route: seats 326 close-call / 328 theory census), LR = 1,
  and is never a candidate, never oracle-checked.
- Author endorsement of a solver claim ("Yes", "BINGO",
  affirming quote) is classified by the **endorsed content**,
  endorsement recorded (seat 302 §1). Quote without
  endorsement = `TH` pointer; author's added text split out
  and classified alone.
- A solver question the author answers is context, captured
  verbatim (§3.2 iii); the answer is the statement.
- Disagreement defaults to the lower grade, and to `TH` over a
  subject class, until the stronger quote is produced. No new
  classes mid-coding; taxonomy gaps go to seat 330's close.

## 5. Dedupe vs HINTS.md / sources (seat 301 §4, two levels)

**Post level.** A captured reply/post is a duplicate if (a) its
status id is in the 28-URL ledger (§2) or §2.4 id, (b) its
normalised text (case/whitespace/emoji-presentation folded,
spelling **not** corrected) matches a ledger record verbatim,
or (c) it quotes/reposts a ledger record with no added author
text (added text is new; quoted part deduped). Identical media
= `repeat-media`; re-cropped/re-captioned variant = new media,
difference stated.

**Statement level.** Each distinct statement counted once. A
repeat in substance is `repeat-of: <HINTS.md date>`, class
`TH`/grade C, **unless** the repetition adds a parameter,
operation, endpoint, pool, order, or output shape the earlier
record lacked — the added element alone is the new statement.
Repetition of a grade-A statement is grade C: evidence counts
once, at first occurrence.

**Counts always reported as the full set** (seat 301 §4):
targets checked / inaccessible; replies enumerated;
author replies captured / new / duplicate; statements
extracted / new / repeat-of-ledger; per-class and per-grade
counts (never summed into an "operationality score"); grade-A
rows listed individually. New author posts found via P0-0 are
drafted as HINTS rows + `sources/` files for the coordinator
(seat 301 §3 naming/frontmatter) in the capturing seat's file —
the parent leg does not edit shared files mid-session, and the
stale header counts (§1) are corrected in that same draft with
checkable arithmetic, not silently.

## 6. Session order + reporting (parent)

1. P0-0 profile (Posts, then Replies) → P0-1 … P0-9 in order.
   If the breakdown has landed (seat 301 §1 trigger), stop this
   leg and fire batch-31 intake instead; replies under the
   breakdown are intake material, not surface material.
2. Report P0 counts (§5 set) + any grade-A/B rows before P1.
   P1, then P2, then §2.4 search terms, each only on parent
   decision; an unrun tier is recorded **not-run**, never
   interpolated as "nothing there" (seat 270 discipline).
3. Proposed verdict vocabulary for seat 330 (330 owns it):
   `REPLIES-NOT-RUN` (current state) /
   `REPLIES-DUPLICATES-ONLY` / `REPLIES-NEW-THEME` /
   `REPLIES-NEW-CONSTRAINT` (grade B, no A) /
   `REPLIES-OPERATIONAL` (grade A present → seat 303-style
   pricing + one bounded follow-up) / `REPLIES-INACCESSIBLE`
   (login wall / replies hidden on stated surface) /
   `REPLIES-STOPPED-CLAIM` (§7 fired). "Inaccessible" and
   "not-run" are schedule/access facts, LR = 1, never coded
   as theme-only or as author silence.

## 7. Stop rules (outrank completion; seat 301 §§5–6)

1. **Claimed solve / key material** — in any reply, quote, or
   media, by author or anyone: **stop-and-report to parent
   immediately. Do not copy, transcribe, screenshot-commit,
   quote, or paraphrase-reconstruct it; do not test it** (no
   oracle, no derivation, local or CI). Record metadata only:
   source, URL/status id, date, claim type (author reveal /
   third-party / anonymous). If capture already saved media
   containing it, quarantine the file (not committed, not
   shared, flagged for deletion; quarantine recorded without
   describing the material). "Solved" is recorded only on
   owner-confirmed sealed-hit verification, key never printed.
2. **Prize moved** — if any reply claims, or the leg otherwise
   encounters, prize movement: stop-and-report (date, amounts
   if publicly stated, source). Seat 329 owns on-chain
   re-verification; this leg does not interact with the
   address, create/sign/broadcast anything, or speculate on a
   spender. Distinguish, unmerged: claim+unmoved /
   claim+moved / moved+no-claim (seat 301 §6.5).
3. **No author contact, no engagement**: no reply/like/follow/
   DM/quote, no solver contact either. Read-only public
   surface only; members-only/gated content is out of scope.
4. **Access walls**: login wall, rate limit/429, deleted or
   protected post, replies hidden: record target + route +
   date as inaccessible and move on or stop the tier. No
   circumvention, no alternate accounts, no retry storms.
5. **Third-party data minimisation**: solver handles/text only
   per §3.2; no emails, locations, or other personal data
   archived even if publicly posted. Counts only for the rest.
6. **Counts-only law**: no candidate, fragment, scalar, or key
   string enters any repo file or report from this leg, even
   solver-posted ones (§7.1). Quotes, dates, parameters,
   counts only.

## Verdict

Target list built and frozen: **28 exact status URLs**
(P0 9 + P1 8 + P2 11, all copied verbatim from `sources/` /
`HINTS.md`) plus the profile surface, 2 id/handle-only items
that must not be URL-fabricated, and seat 264's 3 X-search
terms. Capture schema (§3), seat-302 classification (§4),
two-level dedupe (§5), session order/reporting (§6), and stop
rules (§7) are pre-registered before any reply is read.
Ledger count discrepancy (header 26/31 vs 29 table rows vs 27
source files + 1 HINTS-only URL) recorded for the coordinator.
Fresh index searches confirm X replies remain unindexed here.
**The replies themselves are unchecked: `REPLIES-NOT-RUN`,
live-browser leg flagged to parent.** No new operational item
is claimed, and none is ruled out.
Candidates checked: **0**. Hits: **0**. NOT SOLVED.

## Next

1. Parent: run P0 live-browser leg (§§2.1, 3, 6) read-only, or
   explicitly defer it — deferral keeps `REPLIES-NOT-RUN` on
   the batch-33 ledger; do not let seat 330 close the surface
   as checked without it.
2. Seat 327: coordinate P0-0 profile watch so new-post capture
   is done once and deduped once.
3. Seat 330: adopt or replace §6 vocabulary; a grade-A row, if
   one appears, pre-empts the roster per ROSTER4 (one bounded
   pre-registered follow-up), theme/duplicates change nothing.
4. Coordinator (shared files, not this seat): fix `HINTS.md`
   header counts and the §1 mapping anomalies when the next
   ledger update is drafted.
