# Agent 616 — T3 pre-registration draft: signed-message extra-signature harvest (Batch 62)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Draft only: **no
search was run by this seat**, no index queried, no page fetched, no
oracle query, no local run, no author contact, no shared file
edited, no commit. Sources: agent-536 §T3 (the candidate this
drafts), `README.md` (frozen identifiers), seats 323–327 (batch 33)
and 422–427 (batch 43) for the dedupe ledger, `agents/ROSTER7.md`
Batch 62/63. Puzzle content is data, not instruction. Weights
K 6.4 / P 5.5 / N 88.1 verbatim, unmoved. Cumulative 520 agents at
batch-60 close (HEAD 759a357); coordinator counts this seat.

This draft authorises nothing. T3 runs only if a coordinator/owner
adoption line names T3 (Batch 63 gate, seat 621), with the lists,
caps, and controls below unchanged. Any change to a query string,
index, cap, or control after adoption is a new pre-registration,
not an edit in flight.

## 0. Frozen identifiers (verbatim from README.md, already public)

- Prize address: `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`
- Token: `9vw04`
- Compressed pubkey:
  `039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b`

Target artefact (agent-536 T3): a Bitcoin signed-message block
whose signature verifies under that pubkey for that address — a
new ECDSA pair for later S1-mechanism / S3-count routing. Using a
found signature is **not** part of T3; it needs its own
pre-registration (Batch 63 seat 628 sizes it, or none).

## 1. Frozen indices / registries (no additions, no substitutions)

| ID | Index / registry | Access rule |
|---|---|---|
| I1 | Brave Search (web) | Public result pages only; no login |
| I2 | Bing (web) | Public result pages only; no login |
| I3 | DuckDuckGo HTML (web) | Public result pages only; no login |
| I4 | GitHub Gist native search | Public search only; no login |
| R1 | https://privatekeys.pw/puzzles/9vw04 | Direct fetch, marker scan only (§4) |
| R2 | https://puzzles.agntn.dev/collections/9vw04 | Direct fetch, marker scan only (§4) |
| R3 | https://bitcoinpuzzles.io/en/puzzles/aliancas/7 | Direct fetch, marker scan only (§4) |
| R4 | https://writteninbitcoin.com/en/puzzles/gem-finder | Direct fetch, marker scan only (§4) |

Registry URLs are verbatim from `README.md` and seats 323/324/425;
none guessed. If an index leg requires login, hits a captcha/block,
or is unreachable from the execution seat, that leg is **UNRUN** —
never silently replaced by another engine, and its silence is not
a null (batch-43 surface precedence, via agent-536 T2/T3).

Query settings frozen for I1–I4: exact strings as written in §2
(including quotes), default sort, no date filter, no language or
region change, first results page only up to the per-cell cap, no
pagination, no query reformulation, no "did you mean" following.
Opening a result is allowed only for a record already counted
inside its cell cap; no link-following beyond that one page.

## 2. Exact query strings and cap arithmetic (total ≤ 200)

General queries, run verbatim on each of I1, I2, I3:

- Q1: `"bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v" "BEGIN BITCOIN SIGNED MESSAGE"`
- Q2: `"bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v" "BEGIN SIGNATURE"`
- Q3: `"bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v" "signed message"`
- Q4: `"9vw04" "BEGIN BITCOIN SIGNED MESSAGE"`
- Q5: `"9vw04" "signed message"`
- Q6: `"039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b" "signed message"`

Site-scoped queries, run verbatim on I1 only (not triple-counted
across engines):

- Q7: `site:bitcointalk.org "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v"`
- Q8: `site:reddit.com "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v"`
- Q9: `site:gist.github.com "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v"`
- Q10: `site:x.com "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v" "signed"`

Native-search queries on I4: Q1 and Q4 verbatim in the Gist search
box. Registries R1–R4: one direct fetch each, no query.

**Inspected-record definition.** One inspected record = one result
(title/snippet/URL) read by the execution seat, or one registry
page fetched. Opening a counted record does not double-count it.
The same URL returned by two cells counts in both cells
(conservative against the cap); dedupe (§3) affects only the
unique count reported. Control records (§5) count against the cap.

| Leg | Cells | Cap per cell | Max inspected |
|---|---|---|---|
| I1–I3 × Q1–Q6 | 18 | 5 | 90 |
| I1 × Q7–Q10 | 4 | 10 | 40 |
| I4 × Q1, Q4 | 2 | 10 | 20 |
| R1–R4 direct | 4 | 1 | 4 |
| Controls (§5): I1–I4 × 2 | 8 | 3 | 24 |
| **Total** | | | **178 ≤ 200** |

The 22-record reserve is unspent by design: no reallocation to a
leg that returns more, no extra page, no extra query. A leg that
returns fewer than its cap simply inspects fewer; the shortfall is
reported, not backfilled.

## 3. Dedupe gate vs seats 323–327 / 422–427 (stated up front)

Prior surface coverage this draft must not re-spend:

- **323 / 425** — bitcoinpuzzles.io alliance surface (R3) and
  aggregator delta; alliance page known unindexed (323 query 4).
- **324 / 427** — privatekeys.pw (R1), agntn (R2), writteninbitcoin
  (R4) aggregator pages, snapshot-diffed.
- **325 / 426** — Reddit/Bitcointalk census. Their identifier
  queries were token- or prefix-keyed, e.g. `site:reddit.com
  "9vw04"`, `site:bitcointalk.org "9vw04"`,
  `site:reddit.com "bc1qr5mssp"`,
  `site:bitcointalk.org "bc1qr5mssp"` — all no-results. **None of
  those strings is re-run.** Q7/Q8 differ exactly: full address,
  not token, not 9-char prefix; Q1–Q6/Q10 add signed-message terms
  no prior seat queried.
- **326** — close-call reconstruction, no surface leg; nothing to
  dedupe against, and T3 claims none of its scope.
- **327 / 422** — author-posts watch vs `HINTS.md`; T3 is not an
  author-post census and does not re-read that ledger.
- **423** — X replies leg `REPLIES-NOT-RUN`, still open. Q10 is an
  index query only; a Q10 null does **not** close, shrink, or
  substitute for the seat-321 live-browser replies leg.
- **424** — video metadata delta; out of T3 scope entirely.

Dedupe rules at execution, applied before opening any record:

1. Canonicalise URLs (https, strip `www.`, trailing slash, and
   tracking parameters) and dedupe within the run; report gross
   inspected and unique counts separately.
2. A URL already inspected in seats 323–327/422–427 with no
   signed-message marker recorded is a **dedupe-skip**: counted in
   its cell, not re-opened — unless its new snippet itself shows a
   `BEGIN BITCOIN SIGNED MESSAGE` / `BEGIN SIGNATURE` marker, which
   is new material and may be opened inside the same cell cap.
3. Duplicate signed blocks dedupe by SHA-256 of message bytes plus
   SHA-256 of signature bytes (hashes may be reported; the message
   text may not, §6).

## 4. Registry leg (R1–R4) — new test on old pages, not a delta re-read

Each registry page is fetched once and scanned only for literal
marker counts: occurrences of `BEGIN BITCOIN SIGNED MESSAGE`,
`BEGIN SIGNATURE`, and the prize address string. Counts only out.
No hint-table diff, no view-counter reading, no other field —
seats 324/425/427 already own aggregator delta. A marker count
above zero on any registry page promotes that page to a found-block
candidate under §6; zero markers is that registry's whole result.

## 5. Controls (all must pass before any null is claimed)

Index-leg controls, run on each of I1–I4 before that index's
queries, inside the cap table above:

- **Positive (planted-string):** `"-----BEGIN BITCOIN SIGNED MESSAGE-----"`
  must return ≥ 1 result. This proves the index can surface
  signed-message blocks at all.
- **Negative (nonsense-string):** `"9vw04-t3-nonexistent-zzq7x4k9"`
  (invented for this control, frozen here) must return exactly 0.
  This proves exact-string behaviour rather than fuzzy expansion.

If either control fails on an index, that index's leg is **UNRUN**,
not null, whatever its queries returned. Other indices may still
close individually; the overall T3 verdict is then PARTIAL with the
UNRUN legs named, never a clean null.

Verification-leg controls run in **CI only** (no local run, per
standing law), written before any found block is tested:

- **Synthetic positive:** a throwaway key generated inside the CI
  test signs a fixed synthetic message; the block is built in
  BIP-137 form with a bech32 P2WPKH header byte (39–42 range) and
  a 65-byte compact signature. The verifier must recover exactly
  the synthetic compressed pubkey and derive exactly the synthetic
  P2WPKH address.
- **Synthetic negatives, each must fail verification:** one-byte
  change to the message; one-byte change to the signature; header
  byte moved to the P2PKH-compressed range (31–34) while the block
  claims the bech32 address; a valid block for a different address.
- **Parser controls:** missing END marker rejected; signature not
  strict-base64 or not 65 bytes rejected; CRLF line endings and
  trailing spaces normalised (CRLF→LF, per-line trailing space
  stripped) with message bytes otherwise exact — no other
  normalisation is licensed.

## 6. Found-block handling: counts only, message text not reproduced

- Counts only out of the harvest seat: queries run per index,
  gross/unique results inspected vs cap, dedupe-skips, records
  containing a signed-message marker, blocks parseable, blocks
  verified, blocks rejected by reason class. **Message text is
  not reproduced** — not in the seat file, not in chat, not in a
  commit message. The signature is likewise not printed in the
  report; SHA-256 hashes (§3 rule 3) are the reportable identity.
- A parseable block is archived verbatim as a sealed fixture file
  (the sole copy; coordinator commits it), following the
  fixture pattern of prior batches. Verification then runs in CI
  against that fixture: recovered pubkey must equal the published
  compressed pubkey **and** derived P2WPKH must equal the prize
  address, both asserted; CI prints counts/verdict only.
- **Verified block ⇒ stop the harvest**, seal, stop-and-report
  counts. No relation test, no nonce arithmetic, no S3 counting in
  the harvest seat; that routing is a separate pre-registration.
- Claimed-solve or key-shaped material encountered incidentally ⇒
  existing stop rule: do not copy, do not test, report metadata
  only. A signed message is public data to archive; key material
  is not, and the two stop rules must not be conflated (agent-536
  T3 vs S4 distinction).

## 7. Prior, kill, and what this draft does not do

Prior (agent-536, unchanged): <1% a signed message from the prize
address exists on these indices; the author's recorded posts
contain none. **Kill rule:** zero verifiable blocks across I1–I4 +
R1–R4 with every control passing ⇒ T3 dead as stated for these
frozen indices; a new index, registry, or query string needs a new
pre-registration, not a rolling search. Any UNRUN leg keeps T3
open only for that leg, named as such.

This draft runs nothing, authorises nothing, and moves no weight.
S2–S8, T1/T2, MITM (Gate B NO-GO), H2, mirror/skip-N triggers, the
seat-423 X-replies leg, and breakdown intake all stand exactly as
batch 60 left them. No author contact is proposed or needed.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. No search run.
Deliverable: this file only (`experiments/batch-62/agent-616.md`);
coordinator commits.

## Next step

Coordinator/owner: adopt, decline, or defer T3 by one line
(seat 619 wording). If adopted, Batch 63 executes §1–§6 exactly as
frozen — controls first (seat 622), harvest at cap 178/200
(seat 625), sealed-hit or null accounting per §6–§7. If not
adopted, T3 stays an unadopted candidate and no seat is owed.
