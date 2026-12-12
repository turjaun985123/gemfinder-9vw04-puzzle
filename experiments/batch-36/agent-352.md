# Agent 352 — Batch 36 — Token-predates fork: public-record evidence audit

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Public record only
(web search + one text fetch, no live browser), no local runs, no
author contact, no shared file edited, no commit from this seat.
Counts only; no key material anywhere below.

Read for this seat: `HINTS.md`, `PUZZLE.md`, Batch 33 verdict
(README + agent-330), `agents/ROSTER4.md` Batch 36 (seat 352:
"Token-predates fork evidence audit (public record only)").

## 0. The fork, and what would count

Direction weights entering (agent-259, carried through Batch 33):
**K (key-first retrofit, recoverable extraction) ≈ 6.4%,
P (puzzle-first, ditto) ≈ 5.5%, N (operational null) ≈ 88.1%**;
K:P odds ≈ 1.18, flip bars LR ≥ 20 (K/N) and ≥ 30 (P/N)
(agent-330 §4). The token fork: did `9vw04` predate / come from the
key (favours K), or was it constructed for the puzzle (favours P)?
Pre-registered pricing (agent-270/303/330): a token-predates fact
alone is **LR ≈ 3–5, K/P order only** — it cannot touch N on top.

This seat asks the narrower, checkable question: **does `9vw04` or
author activity appear in any public index dated before the
2024-12-21 04:05 UTC post?** Evidence classes, fixed before
searching:

- **Class A (fork-bearing):** a pre-2024-12-21 item linking the
  token to the author, the prize address, or a key/WIF context.
  Only this class can carry the LR 3–5.
- **Class B (author activity):** pre-post author posts / account
  creation / other puzzles under the handle. Expected under every
  hypothesis (post text: "I've been in Bitcoin for many years";
  wallet funded 2021) — LR ≈ 1 unless it names the token/key.
- **Class C (bare string collision):** `9vw04` (5 chars) occurring
  pre-2024 with no author/key link. A 5-character alphanumeric
  string collides by chance across VINs, part codes, hashes;
  LR = 1, recorded only to show dedupe was done.
- **Already booked, not re-counted:** wallet funded 2021-01-05,
  spends 2021-10-20 and 2024-11-28 (PUZZLE.md; seat 351's lane).
  Restating old-wallet facts is LR = 1 (agent-330 §4).

## 1. Method

14 searches + 1 text fetch, 2026-12-12. Queries (verbatim):

1. `"9vw04" before 2024`
2. `"GemfinderOfX" 2024 OR 2023 OR 2022`
3. `"bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v"` (exact address)
4. `"9vw04" bitcoin`
5. `site:x.com GemfinderOfX`
6. `"@GemfinderOfX" joined`
7. `"9VW04" OR "9Vw04" puzzle` (case variants)
8. `"9vw04" -bitcoin -puzzle -Gemfinder` (collision hunt)
9. `"GemfinderOfX" twitter December 2024 account created`
10. `site:github.com "9vw04"`
11. `site:bitcointalk.org "9vw04" OR GemfinderOfX`
12. `"9vw04" 2023 OR 2022 OR 2021 OR 2020`
13. `"Gem Finder" "I love Bitcoin. I hope you enjoy my puzzle"` (bio)
14. `"9vw04" solved private key claimed` (claimed-solve check)

Fetch: https://writteninbitcoin.com/en/puzzles/gem-finder
(crawled 2026-12-12 04:55 UTC per fetch header).

## 2. Results, deduped

Unique relevant sources across all 14 searches, after dedupe:
**4** — writteninbitcoin.com puzzle page, puzzles.agntn.dev
(authors / collections / changelog = one record), pi.dev package
mirror of the same agntn record (duplicate, counted once), and a
bitcoinpuzzles.io alliance mention inside the writteninbitcoin
page. Every one of them dates the puzzle's first appearance to
**21 December 2024** and lists nothing earlier: writteninbitcoin
"posted on X by @GemfinderOfX on 21 December 2024", official-source
list starting "Gem Finder on X, 21 Dec 2024"; agntn authors page:
"Published the 9vw04 Bitcoin puzzle on X in December 2024 and
added hints through December 2026" — one puzzle, no earlier
author activity recorded.

| Class | Pre-2024-12-21 items found |
|---|---|
| A token+author/key-linked | **0** |
| B author activity (posts, join date, other puzzles) | **0 in index** (join date not returned by any query; see §3) |
| C bare-string collisions | 0 exact-token hits; near-miss noise only (VW VIN decoders, PDB entry 9VWV, NHTSA VW recall PDFs — none contains the token as an author/key artefact) |
| Claimed solve | **0** (query 14 returns the same 4 deduped sources; status "not solved", prize unspent since posting) |

The exact-address query (3) returned **no puzzle page at all** —
only unrelated blockchair transaction PDFs and address-validator
tools. The handle+years query (2) returned zero handle hits
(generic "gem" noise). Queries 5, 10, 11 returned literally
"No results found."

## 3. Index limits — why this absence is weak (positive controls)

The index fails on things known to exist, so its silence about
pre-post material is close to uninformative:

- `site:x.com GemfinderOfX` → 0 results, although the 2024-12-21
  post and ~29 hint posts exist (HINTS.md). X is effectively
  unindexed here — consistent with Batch 33 (X replies leg unrun,
  parent live-browser leg L1 still open; SURFACE-INCONCLUSIVE).
- `site:github.com "9vw04"` → 0, although a solver repo
  (canalqb/puzzle_bc1qr5mssp…, active 2025-10-30) is linked from
  the fetched page. GitHub code/repo surface is not covered.
- Exact prize address → no puzzle page; the index fuzzy-matches
  bech32 strings into unrelated transactions. Address-first
  pre-post mentions would likely be missed the same way.
- Quotes, negation, and year terms are not honoured: query 8
  (negations) and query 12 (2020–2023) both returned the same
  Dec-2024 puzzle pages at rank 1. There is no working date
  filter in this index; "before 2024" was enforced only by
  reading dates in returned snippets.
- Reddit: index effectively blind (Batch 33 seat 325, positive
  controls fail) — not re-spent here; a pre-post Reddit mention
  would not have been seen. Bitcointalk negative is somewhat
  stronger (seat 325 controls return real threads), and query 11
  is empty, but `site:` returning 0 even for known surfaces
  caps how much weight that carries.
- Account creation / join date: not in the index at all. That is
  a profile-surface fact (parent live-browser leg), not a search
  fact. Even if returned, it is Class B, LR ≈ 1 (see §4).

Realistic sensitivity: if the author *had* publicly posted the
token before 2024-12-21 on X (the only venue the author is known
to use), this index would very likely miss it (control: it misses
the known X posts). Sensitivity for a Class A item existing in
the public record is judgement **s ≈ 0.05–0.30**, and most of
that mass is for non-X venues (forums, aggregators) where the
author has never been observed.

## 4. LR pricing

**If found (counterfactual, pre-registered):** a Class A item
dated before 2024-12-21 would price at the booked **LR ≈ 3–5
for K over P** (judgement; token existing before the puzzle is
natural if read off / derived from a pre-existing key, strained
if the puzzle was built around a fresh token — though a
puzzle-first author could still have coined it earlier, which is
why the LR is single-digit). That flips K/P order wider, moves
K to roughly 17–25% on renormalisation, and leaves **N on top**
— nowhere near the LR 20 K/N flip bar. A Class B item (old
account, earlier unrelated posts) prices **LR ≈ 1.0–1.5** for
K/P and ~1 vs N: an old account is predicted by the post text
and the 2021 wallet under all three hypotheses. A Class C
collision prices **LR = 1** exactly.

**Not found (actual):** absence in this index is weak evidence,
priced honestly:

- P(no Class A find | K): key-first does not require the token
  ever to have been public before the post — it can sit in a
  private WIF until 2024-12-21. Even if it was public, detection
  s ≤ 0.30. Judgement **0.85–0.97**.
- P(no Class A find | P): puzzle-first predicts no pre-post
  token almost surely; residual is an earlier coinage or a
  Class C collision misread as A (excluded by class rules).
  Judgement **0.90–0.99**.
- P(no Class A find | N): same construction space as P for this
  observable. Judgement **0.88–0.99**.

LR(K/P) for the null result ≈ 0.85–1.05, central ≈ **0.95**;
LR(K/N) and LR(P/N) ≈ 0.9–1.05. All inside noise of the
judgement weights themselves. **Recommended Δ = 0: K 6.4 /
P 5.5 / N 88.1 stand unchanged.** Applying even the central
0.95 would move K by ~0.3 points — false precision on a
judgement LR from a demonstrably blind index. This null must
not be summed with Batch 27/33 surface nulls as independent
coverage: it is the same index, failing the same controls.

## 5. What would actually settle the fork

1. **Author answer** (Batch 39 seat 384's question, owner-gated,
   not asked here): token predates key vs constructed for puzzle
   — the booked LR 3–5 instrument.
2. **Parent live-browser leg:** X profile joined date + earliest
   posts/replies (Batch 33 leg L1/L6). Settles Class B only;
   LR ≈ 1 unless an early post names the token (then Class A).
3. **A dated third-party archive** (e.g. Wayback capture of the
   profile pre-2024-12-21) — not in this index; would need its
   own named search, and a capture showing no token is still
   only as strong as its coverage of the author's posts.

None of these is a seat-level search repeat. Re-running this
index with more query variants has expected LR ≈ 1 and should
not be re-spent without a new index/venue (trigger: breakdown
post naming token origin, author answer, or profile leg
returning pre-post material).

## Candidates checked

0. No candidate constructed, checked, or printed; no local run,
build, or test. Author not contacted.

## Hits

0. Puzzle remains NOT SOLVED. No claimed solve found; no
stop-and-report event.

## Next step

Coordinator (seat 360): record Δ = 0 from this seat in the
Batch 36 Δ table vs K 6.4 / P 5.5 / N 88.1, with the
counterfactual Class A price (LR 3–5, K/P order only) carried
as the fork's value if seat 384's author question is ever
approved and answered. Parent: X profile joined-date/earliest-
posts leg remains the only route to Class B facts; it is
LR ≈ 1 unless it surfaces the token. No commit or push from
this seat.
