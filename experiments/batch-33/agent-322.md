# Agent 322 — Batch 33 — Video metadata retry (429 leg)

Date: 2026-12-12. Public sources only (web search + text fetch; no live
browser). No author/solver contact, no commit, no shared edits, no
candidates, no key material. Checked: 0. Hits: 0. NOT SOLVED (unchanged).

## Prior state (dedupe baseline, not re-claimed as new)

- Exactly one known 9vw04 video in repo: KryoTutorias,
  https://www.youtube.com/watch?v=ZVqCO1ZCHus — known only via the
  bitcoinpuzzles.io alliance page "analise de terceiros" link
  (seats 083/084 batch 09, 185 batch 19, 263/264/265 batch 27).
  Title, upload date, description, transcript, method: never retrieved;
  YouTube text fetch HTTP 429 in seats 083, 084 and 263.
- Identity with author's 2025-01-13 "He's close ngl 😂" Portuguese-
  overview remark (HINTS.md / PUZZLE.md): plausible, unproven; no
  source file for that remark.
- All other close claims author-side only, no method attached:
  "1 person was really close" (2026-11-21), leeway/headway
  (2026-11-24, 2026-12-08), "a few people are so so close"
  (2026-12-09, in rainbow-table-lookup thread, seat 264).
- Batch-27 verdict: SURFACE-NULL (index); one known video metadata
  unreachable 429; close claims LR≈1 unreconstructible.

## Sources / windows searched this seat (2026-12-12)

Window: all-time index as returned 2026-12-12 (no date filter offered);
delta interest is post-batch-27 (same day) plus any older item prior
seats missed. 11 search queries (EN + PT):

1. `"9vw04" Bitcoin puzzle YouTube video` (en)
2. `"Desafio 9vw04" Bitcoin vídeo KryoTutorias` (pt)
3. `"ZVqCO1ZCHus"` (en) — bare video ID
4. `site:youtube.com GemfinderOfX OR 9vw04` (en)
5. `KryoTutorias youtube bitcoin desafio puzzle` (pt)
6. `"9vw04" transcript OR subtitles OR description video puzzle` (en)
7. `"GemfinderOfX" video OR youtube OR tiktok OR rumble close` (en)
8. `"9vw04" resolvido OR solução OR "chave privada" vídeo` (pt)
9. `"bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v" video OR youtube` (en)
10. `"9vw04" archive.org OR webcache OR mirror video` (en)
11. `"He's close" Gemfinder Portuguese YouTube overview puzzle` (en)

Plus 2 direct text fetches (below). No live browser, no login, no
gated chat, no contact.

## Results, deduped vs repo

- **No new video found on any platform.** Every YouTube/TikTok hit
  returned was unrelated (generic Bitcoin-puzzle/mining videos;
  "Gem Finder" TikTok accounts about gemstones, none naming
  9vw04/GemfinderOfX/the prize address in title or snippet).
  No Rumble/Vimeo/X-video hit. No transcript/subtitle/description
  copy of any 9vw04 video is indexed.
- **Bare-ID query (3): zero indexed copies** — all hits unrelated
  noise. The video ID itself is not in the search index.
- **site:youtube.com query (4):** only 2 hits, both unrelated
  ("Gemini Gems", a gem battle game). Consistent with seat 263:
  either the known video's title/description lacks token `9vw04`
  and author handle, or it is unindexed/deleted/private — search
  cannot distinguish these.
- **Only relevant hits are already-known chronicles**, neither
  mentioning any video: writteninbitcoin.com/en/puzzles/gem-finder
  (unsolved, prize unspent at its 2026-11-25 check; lags repo hints,
  latest shown 2026-03-01) and puzzles.agntn.dev 9vw04 record
  ("open"). Both dedupe to PUZZLE.md/HINTS.md; nothing operational.
- **No solve claim, partial-key claim, or method claim** tied to any
  video in any source retrieved. Nothing to extract; no
  reconstructible method claim exists in the public video surface
  as indexed. Close claims remain LR≈1 (seat 266/263 standing).

## Direct fetches

1. Known video page https://www.youtube.com/watch?v=ZVqCO1ZCHus —
   **HTTP 429 again** (4th seat: 083, 084, 263, 322; fetch retried
   3× by the tool, all 429). **This leg is UNRUN, not null:** a 429
   proves neither existence nor deletion, and title/date/
   description/transcript/method remain unverified. Per instruction
   it was not re-attempted through alternate endpoints/mirrors in
   this seat.
2. Alliance page https://bitcoinpuzzles.io/en/puzzles/aliancas/7 —
   fetched OK (crawl 2026-12-12 04:21 UTC): "Desafio 9vw04
   (0.02 BTC)", 76 members, leader CRS, "Last message about 3 hours
   ago", chat members-only. Public third-party-analysis list
   unchanged vs seat 263/265: the same single KryoTutorias YouTube
   link, canalqb GitHub, privatekeys.pw, agntn. No second video,
   no progress/method/close-call claim in public text. (Member
   roster not reproduced; not needed for this seat.)

## What remains unindexed / unreachable

- The one known video's metadata + any transcript/description
  (429-blocked; ID and token absent from search index).
- Whether that video is the 2025-01-13 "close" Portuguese overview.
- Any video whose title/description omits `9vw04`, `GemfinderOfX`,
  the prize address, and `KryoTutorias` — invisible to every query
  above by construction.
- Gated alliance chat (members-only; out of scope, public-only law).
- X replies/quote-posts naming a video (seat 321's leg; unindexed
  here, live-browser flag belongs to parent).

## Verdict

**Index leg: negative / no new signal. Metadata leg: UNRUN (429),
not null.** Public video surface is exactly as batch 27 left it:
one known video, metadata unreachable for the 4th consecutive seat,
zero indexed copies, no other 9vw04 video, no reconstructible
method claim, close remarks still unaccompanied author assertions
(LR≈1). Nothing here supports or refutes any extraction hypothesis.
Only routes that could change this: (a) a future non-429 fetch of
that one video's public metadata — ideally via live browser by an
agent that has one, capturing title/channel/date/description only;
(b) X reply surface (seat 321); (c) gated alliance chat (out of
scope). Do not re-run this census until one of those changes.
Checked 0, hits 0.
