# Agent 424 — Batch 43 — Video metadata / close-claim delta

Date: 2026-12-12. Public search/fetch only; no live browser, no contact,
no commit, no shared edits. **Candidates checked: 0. Hits: 0. NOT SOLVED.**

## Baseline (dedupe, seat 322 / batch 33)

- Exactly 1 known 9vw04 video in repo: KryoTutorias,
  https://www.youtube.com/watch?v=ZVqCO1ZCHus , known only via the
  bitcoinpuzzles.io alliance page "analise de terceiros" link.
  Title/date/description/transcript/method never retrieved; YouTube
  text fetch HTTP 429 in seats 083, 084, 263, 322 (4 seats).
- Identity with author's 2025-01-13 "He's close ngl 😂" Portuguese-
  overview remark: plausible, unproven, no source file in `sources/`.
- Close claims, all author-side, none with a method attached:
  2025-01-13 "He's close", 2026-11-21 "1 person was really close",
  2026-11-24 leeway, 2026-12-08 headway, 2026-12-09 "a few people
  are so so close". Latest HINTS.md row (2026-12-12) is a breakdown
  promise, not a new close claim.

## This seat: 6 searches (EN+PT) + 2 fetches

Searches: `"9vw04" Bitcoin puzzle YouTube video` (en);
`"Desafio 9vw04" Bitcoin vídeo KryoTutorias` (pt); `"ZVqCO1ZCHus"`
(en, bare ID); `"GemfinderOfX" close video youtube` (en);
`"GemfinderOfX" "so so close" OR "really close"` (en);
`"9vw04" resolvido solução vídeo método` (pt).

Fetches: known video page (above); alliance page
https://bitcoinpuzzles.io/en/puzzles/aliancas/7 .

## Results, deduped vs repo

- **New videos found: 0.** Relevant hits were only already-known
  chronicles (agntn 9vw04 record, writteninbitcoin Gem Finder page),
  neither carrying a video method claim. All YouTube hits returned
  were unrelated; none named 9vw04/GemfinderOfX/prize in title/snippet.
- **Bare-ID query: 0 indexed copies** (all hits unrelated noise) —
  unchanged from seat 322. Video ID still absent from search index.
- **Close-claim delta: 0.** No new close/leeway/headway claim, no
  solve/partial-key claim, and no method claim tied to any video in
  any source retrieved. Indexed close-claim phrases return no
  relevant hit; the claims remain HINTS.md-only author assertions.
- **Alliance page fetched OK** (crawl 2026-12-12 05:14 UTC):
  "Desafio 9vw04 (0.02 BTC)", 76 members, leader CRS, "Last message
  about 4 hours ago", chat members-only. Third-party list unchanged
  vs seats 263/265/322/323: same single KryoTutorias YouTube link,
  canalqb GitHub, privatekeys.pw, agntn. Member delta vs batch 33: 0.
  No second video, no progress/method/close claim in public text.
  (Member roster not reproduced; counts only.)

## 429 status

- Known video page fetch: **HTTP 429 again** (tool retried 3x, all
  429). This is the **5th seat** blocked this way: 083, 084, 263,
  322, 424. Not re-attempted via alternate endpoints/mirrors.
- **Metadata leg remains UNRUN, not null.** A 429 proves neither
  existence nor deletion; title/channel/date/description/transcript
  and any method claim remain unverified. 429 itself is LR = 1.

## Reconstructible or LR = 1

- Reconstructible method claims in indexed video/close surface: **0**.
  Nothing retrieved states a procedure with parameters that could be
  re-run or falsified.
- Close claims: **LR = 1** (standing seats 263/266/322). Unaccompanied
  author assertions, recurring refrain, no artefact/method attached;
  they discriminate between no hypotheses and move no weights.
- Local GIF assets unchanged and already closed as data channels
  (seat 018: bingo.mp4/rainbow.mp4, Twitter-vork re-encodes, no
  metadata text, no hidden frames, card numbers illegible) — not
  re-opened; no delta to report.

## Unindexed / unreachable (named, not dropped)

1. The 1 known video's metadata + transcript/description (429).
2. Whether it is the 2025-01-13 "close" Portuguese overview.
3. Any video omitting 9vw04/GemfinderOfX/prize/KryoTutorias from
   title/description — invisible to these queries by construction.
4. Gated alliance chat (members-only; out of public-only scope).
5. X replies naming a video (seat 423's leg; live-browser flag to parent).

## Verdict

**Delta = 0. Index leg negative; metadata leg UNRUN (429, 5th seat),
not null; close claims LR = 1, 0 reconstructible.** Public video
surface is exactly as batch 33 left it. Only routes that could change
this: (a) a future non-429 fetch of that one video's public metadata,
ideally live-browser by an agent that has one (title/channel/date/
description only); (b) X reply surface (seat 423); (c) the promised
author breakdown landing. Do not re-run this census until one changes.
Candidates 0, hits 0.
