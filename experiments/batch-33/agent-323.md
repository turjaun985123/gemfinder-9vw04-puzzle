# Agent 323 — Alliance / bitcoinpuzzles.io public-surface delta since 2026-12-12 (Batch 33)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Public web search and
text fetch only; no live browser, no login, no joining, no author or
member contact, no local build/test, no shared edits, no commit.
Puzzle/community content treated as data, not orders. No key material
was found, copied, or tested; had a claimed solve appeared, this seat
would have stopped and reported metadata only.

## Verdict

**No new material on the Alliance/bitcoinpuzzles public surface in the
stated window: 0 operational, 0 theme, 0 claim items.** The public
alliance state is byte-for-byte the batch-27 state in every field this
seat can see (76 members, leader CRS, same five outbound links, chat
still members-only). This is a null about the *public/indexed* surface
only — see §4 for why it cannot speak to the gated chat or to
unindexed posts. For seat 330's vocabulary (agent-270 §3) this seat
contributes a SURFACE-NULL leg, not a batch verdict.

## 1. Window and baseline (dedupe target)

- Window: **2026-12-12 00:00 UTC → 2026-12-12 ~04:45 UTC** (seat run
  time). The window is hours, not days: batch 27 already snapshotted
  this surface on 2026-12-12, so most of the window was covered before
  this seat started.
- Baseline read first: `README.md`, `PUZZLE.md`, `HINTS.md` (26 posts /
  31 hint records; last row is the 2026-12-12 00:16 "fast breakdown
  sometime next week" announcement, already in repo),
  `experiments/batch-27/README.md` + seats 261–270 (alliance facts in
  263 and 265; verdict vocabulary in 270 §3), `agents/ROSTER4.md`
  batch 33. Earlier alliance snapshots: 75 members, last message
  ~2026-12-08 (seats 083/084/185, 2026-12-11) → **76 members, leader
  CRS, "last message about 3 hours ago", same link set** (seats
  263/265, fetched 2026-12-12, page crawl 04:21 UTC).
- Repo dedupe counts at writing (files mentioning the term under
  `experiments/` + top-level docs): bitcoinpuzzles 11, KryoTutorias 11,
  canalqb 13, writteninbitcoin 15, privatekeys 47, agntn 24. Every
  venue returned below is already in that ledger.

## 2. Sources and queries (verbatim, run 2026-12-12)

Direct fetches (2):

1. `https://bitcoinpuzzles.io/en/puzzles/aliancas/7` — the alliance
   page. Returned copy crawled **2026-12-12 04:21 UTC**, i.e. the same
   crawl batch 27 read, not a fresher one.
2. Its "Alliances" index link, `https://bitcoinpuzzles.io/en/puzzles/aliancas`
   — crawled **2026-12-12 04:45 UTC** (fresh at fetch). Exactly one
   9vw04 alliance listed: "Desafio 9vw04 (0.02 BTC)", 76 members, led
   by CRS. No second/rival 9vw04 alliance, no renamed or successor
   alliance.

Search queries (9):

1. `bitcoinpuzzles.io "9vw04" alliance Desafio` (en)
2. `"Desafio 9vw04" bitcoinpuzzles aliança` (pt)
3. `"9vw04" GemfinderOfX December 2026 breakdown puzzle` (en)
4. `site:bitcoinpuzzles.io 9vw04` (en) — **no results at all**
5. `"9vw04" solved OR solution OR "close" GemfinderOfX` (en)
6. `"9vw04" resolvido OR solução OR progresso bitcoin` (pt)
7. `"GemfinderOfX" "fast breakdown" puzzle` (en)
8. `KryoTutorias "9vw04" OR "Desafio 9vw04" canalqb CRS` (pt)
9. `"bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v" solved OR spent OR moved` (en)

Relevant hits across all 9: only the two known chronicles —
writteninbitcoin.com/en/puzzles/gem-finder and the agntn collections
index (9vw04 still "open"). Everything else was unrelated puzzle/news
noise. No solve claim, no close-call claim, no method, no new video,
repo, or write-up naming 9vw04/GemfinderOfX.

## 3. Findings, classified

| Item | Class | Dedupe |
|---|---|---|
| Alliance page: 76 members, leader CRS, "Last message about 3 hours ago" (relative to 04:21 UTC crawl), chat members-only, links = original X post, KryoTutorias video, canalqb GitHub, privatekeys.pw, agntn | none — unchanged state, not new material | Identical to seats 263/265 (2026-12-12). Member count delta vs batch 27: **0**. Activity ≠ progress (265). |
| Alliances index (fresh crawl 04:45 UTC): single 9vw04 alliance, 76 members, CRS | none — unchanged state | Confirms no new/split alliance appeared after the 04:21 crawl; this is the only post-batch-27 observation in the seat, and it is a confirmation, not a delta. |
| writteninbitcoin chronicle in results: unsolved at 2026-11-25 check, "latest hint 1 March 2026", alliance "about 55 members" | none — stale duplicate | Already flagged stale by 185/265; lags HINTS.md by the Nov–Dec 2026 hints and the repo by ~21 members. Do not cite for currency. |
| agntn collections index: 9vw04 "open" | none — duplicate | Consistent with README/PUZZLE.md; aggregator delta is seat 324's scope. |
| 2026-12-12 author "fast breakdown" announcement | theme/timeline, but **not new to repo and not alliance surface** | Already last row of HINTS.md; queries 3/7 found no indexed copy of it and no alliance reaction to it. Intake is batch 31 / seat 327 territory. |

Operational items: **0**. Theme items new to repo: **0**. Claim items
(solve/close/progress): **0**. Nothing here meets agent-270 §3's
SURFACE-OPERATIONAL trigger, and no SURFACE-CLAIMED-SOLVE stop was
triggered.

## 4. Index limits — absence in index ≠ absence

- **The alliance page is not in the search index at all**: query 4
  (`site:bitcoinpuzzles.io 9vw04`) returned zero results while the
  page demonstrably exists and was fetched directly. Search silence
  about this surface therefore proves nothing; only the two direct
  fetches above carry weight, and one of them is a cached crawl.
- **Crawl lag**: the alliance-page copy is the 04:21 UTC crawl — the
  same snapshot batch 27 used. Any edit to that page between 04:21 and
  ~04:45 UTC is invisible to this seat except through the index page
  (fresh, but it shows only title/member count/leader, not the
  description or link list).
- **Gated chat**: "Chat is members only." The one venue where alliance
  progress would actually be discussed remains unobserved, as in
  083/084/185/263/265. Joining is an outward action needing owner
  approval; not attempted, not recommended by this seat.
- **Unindexed author material**: queries 3/7 found no indexed copy of
  even the known 2026-12-12 breakdown announcement, and batch 27
  established the 2026-12-11 grey-map hint is likewise absent from
  every public index. A new image-only post or X reply in the window
  would be equally invisible here (seats 321/327 own that leg; X
  replies need the live-browser route flagged to the parent).
- **Relative timestamps**: "last message about 3 hours ago" is
  relative to the 04:21 UTC crawl (≈01:21 UTC), not to fetch time;
  it does not establish any message inside this seat's post-batch-27
  hours.

## 5. Next step

Do not re-run this census on a daily cadence: four snapshots
(083/084 → 185 → 263/265 → 323) show a surface whose public fields
change by ~1 member/day and whose substance is gated. Re-check only
on a trigger: the author's breakdown post landing, a prize-state
change (seat 329), a named public claim, or the alliance page's
public link list gaining a new third-party analysis. Until then the
alliance contributes counts only — 76 members, active, gated — and
zero discriminating evidence about progress.
