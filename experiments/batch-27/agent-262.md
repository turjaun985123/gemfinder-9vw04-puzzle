# Agent 262 — privatekeys.pw / agntn record updates check

**Candidates checked: 0 (cap 20,000 unused). Hits: 0. NOT SOLVED.**
Public fetch/search only; no browser session, no author contact, no
commit from this seat. Checked 2026-12-12 (pages crawled
2026-12-12 04:21 UTC). Baseline for the diff: repo record collected
2026-12-11 (`PUZZLE.md`, `HINTS.md`, `data/puzzle.json`) plus the
last seat to snapshot both pages, agent-185 (fetched 2026-12-11).

## Verdict up front

**Neither record has updated since the repo record was collected.**
No new hint, no status change, no new key material, no range, no
solver method on either page. The only changed field anywhere is
the privatekeys.pw view counter (4,993 → 5,199, +206 since
agent-185's fetch). The repo remains **ahead of both**: the
2026-12-11 grey-map hint (`sources/gemfinderofx-2026-12-11.md`,
last row of `HINTS.md`) is still absent from agntn, and
privatekeys.pw's hint table still stops at 2026-03-01.

## 1. privatekeys.pw/puzzles/9vw04 (author-endorsed 2026-12-09)

Fetched 2026-12-12. Field-by-field vs repo record / agent-185:

| Field | Page now | Repo record | Diff |
|---|---|---|---|
| Status | UNSOLVED | unsolved | none |
| Views | 5,199 | 4,993 (agent-185, 2026-12-11) | **+206, only change** |
| Prize | 0.0202076 BTC (2,020,760 sats) | same | none |
| UTXOs | 1,928,356 + 92,404 sats | same | none |
| Address | `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v` | same | none |
| Last spend | none since 2024-11-28 | same | none |
| On-chain verification date | 2026-11-23 | 2026-11-23 (agent-185) | none — not re-verified since |
| Compressed pubkey | `039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b` | same | none |
| Grid description | 21×50 alternating, pair colours, M/G blue, N lavender, O grey, cropped bottom row | same | none |
| Hint table | 9 rows, 2024-12-22 → **2026-03-01** | 28 rows in `HINTS.md`, through 2026-12-11 | page stale: missing 2026-02-13 "Grind" and all 13 rows after 2026-03-01 |
| Cautions | literal `9vw04` impossible in Base58 WIF; 36-char mask < 51/52-char WIF; Shanks is a clue, not a disclosed range; no evidence unrestricted BSGS intended | same (`PUZZLE.md` contradictions) | none |
| Links | original X post, agntn record, mempool.space address | same three sources | none |

No solver attempt, close-call, partial key, or range is reported.
Absence of a solve here remains weak evidence (hint table is
9+ months stale); the load-bearing lines (balance, no spend since
2024-11-28) still agree with agntn and the repo oracle facts.

## 2. puzzles.agntn.dev/collections/9vw04 (research record)

Fetched 2026-12-12, plus its changelog
(puzzles.agntn.dev/changelog) to date the last change.

| Field | Page now | Repo record | Diff |
|---|---|---|---|
| Status | unsolved, closed 0/1, private keys 0% | unsolved, hits 0 | none |
| Prize | 0.0202076 BTC | same | none |
| Balance check | "On December 10, 2026, the address still held 2,020,760 sats in two unspent outputs; nothing has left it since November 2024" | verified 2026-12-10 (`PUZZLE.md`) | none — same check, not refreshed |
| Pubkey | `039d7ce8…3475b` compressed, key material "none published", verification "unverifiable" | same | none |
| Transactions | 4: funding 2021-01-05 0.02547616; decrease 2021-10-20; increase 2021-11-03; decrease 2024-11-28 0.0042 BTC | same history in `PUZZLE.md` | none |
| Hint record | 26 posts / 31 hint records, ending 2026-12-09 ("so so close"; privatekeys.pw endorsement) | same 26/31 **plus** 2026-12-11 grey-map post | **repo ahead by one post** — grey-map hint still not absorbed |
| Assets/sources | puzzle picture + 5 files, SHA-256 pinned; 26 posts with reading copies/screenshots, 15 Wayback captures | same archive mirrored in `assets/` + `sources/` | none |

Changelog confirms the dating: latest release v0.32.0,
2026-12-10 11:21 UTC, including "add 9vw04 December hints (#671)"
— i.e. the Dec 8–9 hints already in the repo record. Earlier
9vw04 entries: 2026-12-01 "add 9vw04 hints (#603)", 2026-10-29
"add 9vw04 (#537)". **No release after 2026-12-10**, so nothing
has landed since the repo record was collected on 2026-12-11 or
since agent-185's same-day snapshot.

## 3. Search corroboration

Two searches (`privatekeys.pw puzzles 9vw04 GemfinderOfX`;
`puzzles.agntn.dev 9vw04 collection update`) surfaced no newer
version of either page and no update announcement for either
record. (Search also returned writteninbitcoin's page, still
claiming the 2026-03-01 skip cipher as the latest hint — out of
this seat's scope, already covered by agent-185 §3, unchanged in
substance.)

## 4. Repo-side nit (noted, not edited — write scope is this file)

`HINTS.md` header still reads "all author posts (26 posts, 31 hint
records)" but the table now has 28 rows including 2026-12-11.
Header count wants a refresh next time the parent touches it;
`PUZZLE.md`'s "verified 2026-12-10 by agntn record" remains the
freshest balance attestation either record offers.

## Conclusion

- **Updates since repo record: none on either site.** One view
  counter moved (+206); every substantive field is byte-identical
  in substance to agent-185's 2026-12-11 snapshot.
- Both records still say: unsolved, 2,020,760 sats in two UTXOs,
  unspent since 2024-11-28, pubkey as in `data/puzzle.json`, no
  key material, no range, no solver method.
- Repo archive remains the most current public chronicle (one
  post ahead of agntn, 13 hint rows ahead of privatekeys.pw).
  Nothing here reopens or closes any solving lane; recheck is
  only worthwhile after a new agntn release (post-v0.32.0) or a
  privatekeys.pw verification-date change.
- Candidates checked: 0. Hits: 0. NOT SOLVED.
