# Agent 301 — Breakdown-post intake protocol (pre-registration)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Protocol design only:
no search, no script, no local run, no candidate constructed or
checked, no author contact, no shared-file edit, no commit from this
seat. This file is the seat's only write.

Sources read, by assignment: `HINTS.md`, `agents/ROSTER4.md`,
`experiments/batch-30/README.md`, `experiments/batch-30/agent-300.md`
(§0 state, §3 Batch 31 entry gate, §4 intake design, §5 bookkeeping).
Archive-format and prize facts below are copied from the existing
`sources/gemfinderofx-2026-12-11.md` frontmatter shape and
`PUZZLE.md` / `README.md` on-chain lines.

## 0. State at pre-registration (frozen before content is read)

- Cumulative: **300 seats ran** (batch-30 README: actual 10/10,
  cumulative 300). **Hits 0, NOT SOLVED.** Batch 30 CI
  `48931793792` GREEN first push.
- The breakdown is **promised, not landed**: author post 2026-12-12,
  "Sometime next week I'll do a fast breakdown on the puzzle so far.
  Happy hunting"
  (https://x.com/GemfinderOfX/status/2131453014422716899, 00:16;
  `HINTS.md` last row). No breakdown content exists in the repo at
  this writing, and none was read for this seat.
- Direction weights carried verbatim until intake closes otherwise:
  **K ≈ 6.4%, P ≈ 5.5%, N ≈ 88.1%** (agent-300 §0). The promise
  itself is **LR = 1**: it moves no weight, reopens no dead lane
  (agent-300 §1), and authorises no contact.
- This protocol is fixed **before** the breakdown is read for
  content. Amendments after first content read are permitted only
  for safety (claimed-solve handling, §6) or capture mechanics, must
  be logged as amendments with date and reason in the intake seat
  file that applies them, and may not loosen a classification,
  dedupe, or stop rule retroactively. Classification taxonomy is
  seat 302's and LR/routing is seat 303's; this seat fixes capture,
  archive, dedupe, prize re-verification, and the stop rule those
  seats operate under.

## 1. What counts as "landed" (trigger definition)

The intake trigger fires on the first of:

1. A post (top-level, reply, quote, or thread) by the author handle
   `@GemfinderOfX` that self-describes as the breakdown, or that is
   substantively a retrospective on the puzzle so far (multiple
   prior hints revisited, method/progress commentary), whether or
   not it uses the word "breakdown".
2. A thread whose first post meets (1): the whole thread is one
   intake unit, captured in order, however many posts it runs to.
   Later additions to the same thread are appended to the same
   intake unit with their own capture timestamps, not treated as a
   second breakdown.
3. An author post that is plainly a new hint but not a breakdown:
   this does **not** fire breakdown intake. It is logged as a watch
   observation (§7), deduped (§4), and routed to the Batch 33
   surface lane (seat 327); seats 304–309 stay in watch mode.

Ambiguity rule: if it cannot be told from the post itself whether
it is the breakdown or another hint, capture and archive it under
§2–§3 anyway (capture is cheap and reversible), mark the intake
unit `trigger: ambiguous`, and let seat 310 decide the verdict
state. Ambiguity never upgrades content: ambiguous trigger ⇒
`INTAKE-INCONCLUSIVE` ceiling unless 310 records why it is the
breakdown.

Non-author material (third-party summaries, videos, aggregator
pages about a breakdown) never fires the trigger by itself; it is
a pointer to find the author post, and is deduped as surface
material. If the author post cannot be reached (deleted, gated),
that fact is recorded with date and route attempted; intake closes
`INTAKE-INCONCLUSIVE`, never reconstructed from third-party quotes.

## 2. Capture protocol (on landing, before classification)

Capture first, classify second. No seat reads for meaning, quotes
in chat, or starts a content lane (304–309) until the capture
record below exists. Capture is read-only and public: no reply, no
like, no follow, no DM, no quote-post — **no author contact** in
any form, including engagement signals.

Per post in the intake unit, record:

| Field | Rule |
|---|---|
| URL | Canonical `https://x.com/GemfinderOfX/status/<id>`; status id is the primary key |
| Author | Handle as shown; note if display name/handle differs from `@GemfinderOfX` |
| Date/time | As shown on the post, with the reader timezone named (existing sources use e.g. "8:16 PM Dec 11, 2026 (reader local)"); plus capture date/time in +06 |
| Position | Top-level / reply (to whom, parent status id) / quote (quoted status id) / thread index `i/n` |
| Text | Verbatim, spelling preserved ("Brian", "hit", "imagine" precedent: author spelling is data). Line breaks preserved; emoji recorded as emoji, not described away |
| Media inventory | Count and type per item (image / GIF / video), in post order; alt text verbatim if present; for video, duration as shown |
| Engagement at capture | Replies / likes / views as shown, labelled "at capture" (context only, never evidence) |
| Access route | Logged-out public read / parent live-browser leg / other public mirror; if replies were not visible logged-out, say so (the 2026-12-12 promise row already carries this caveat) |
| Edit/deletion state | Edited marker if shown; if a post in the unit is later edited or deleted, re-capture is appended with a new timestamp — the original capture is never overwritten |

Media handling: save each media item as displayed; do not crop,
enhance, OCR-substitute, or re-encode for the archive copy (derived
readings belong in seat files, labelled as readings). If media
contains text, transcribe it in the archive file under a separate
"Media text (transcription)" heading, verbatim, distinct from the
post text. If any media or text purports to show a key/WIF/solution,
§6 overrides this section immediately.

## 3. Archive protocol (`sources/` + HINTS.md draft)

The coordinator applies shared-file changes; intake seats draft
them in their own seat files (agent-300 §4, seat 310). Naming
follows the existing convention:

- `sources/gemfinderofx-YYYY-MM-DD-<statusid>.md` per post
  (date = post date; for a thread, one file per post, cross-linked
  in thread order), and
  `sources/gemfinderofx-YYYY-MM-DD-<statusid>.png` (or the media's
  own extension) per media item, suffixed `-2`, `-3`, … in post
  order when a post carries more than one item.
- Frontmatter exactly in the existing shape:

  ```yaml
  ---
  url: https://x.com/GemfinderOfX/status/<id>
  author: "@GemfinderOfX"
  date: "YYYY-MM-DD"
  time_shown: "<as shown> (reader local)"
  ---
  ```

- Body order: capture metadata (§2 fields not in frontmatter) →
  verbatim text → media inventory → media-text transcription →
  "Reading" section (interpretation, clearly separated; a reading
  is not a quote and is never cited as one downstream).
- HINTS.md entry draft (for coordinator, in seat 310's file): one
  table row per post in the existing `| Date | Hint |` format,
  quote-first, media described in words, source file named where
  the row is image-only (2026-12-11 precedent). The ledger counts
  in the HINTS.md header (currently "26 posts, 31 hint records")
  are updated in the same draft, with the new counts stated as
  `26 + n posts, 31 + m records` so the arithmetic is checkable.
  The 2026-12-12 promise row is **not** edited or removed when the
  breakdown lands; promise and delivery are separate records.
- Nothing key-like is archived: no WIF, private key, scalar, or
  fragment string enters `sources/`, HINTS.md, or any seat file,
  even if the breakdown itself prints one (§6). Counts, quotes,
  dates, and parameters only (agent-300 §5).

## 4. Dedupe protocol (against the 26-post / 31-record ledger)

Dedupe runs at two levels, and both counts are reported by seat 310:

**Post level.** A captured post is a duplicate if any of:
(a) its status id already appears in `sources/` or HINTS.md;
(b) its normalised text (case/whitespace/emoji-presentation folded,
spelling **not** corrected) matches an existing record verbatim;
(c) it is a quote/repost of an existing record with no added author
text — the quoted record is the evidence, the repost is a watch
observation. Added author text on a quote is new material; the
quoted part is deduped, the added part is not.

**Statement level.** Within new material, each distinct statement
is counted once for seat 302/310 classification. A statement that
repeats a ledger hint in substance (e.g. another rainbow-table
mention with no new operation or parameter) is recorded as
`repeat-of: <HINTS.md date>` and classified theme (LR = 1) unless
the repetition adds a parameter, operation, endpoint, pool, order,
or output shape the earlier record lacked — the added element, not
the repetition, is the new statement. Media dedupe: identical
media (same image/GIF as an archived asset) is `repeat-media`;
a re-cropped or re-captioned variant is new media with the
difference stated, not silently merged.

Reported counts, always as a set: posts captured / posts new /
posts duplicate; statements extracted / statements new /
statements repeat-of-ledger. A breakdown that is entirely repeats
is a valid intake result (`INTAKE-THEME-ONLY` territory for 310),
not a capture failure, and spawns no follow-up batch.

## 5. Prize re-verification (on landing and at batch close)

Run twice: when the trigger fires (before classification is
reported) and again at Batch 31 close, whichever verdict state
results. If the breakdown has not landed, run once at batch close
as part of the watch record (§7).

- Address: `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v` (P2WPKH,
  `PUZZLE.md` on-chain section). Expected state entering intake:
  balance **0.0202076 BTC = 2,020,760 sats** in two UTXOs
  (1,928,356 + 92,404 sats), unmoved since 2024-11-28; last
  programme verification 2026-12-12, prize unmoved (agent-300 §0,
  batch-27 README).
- Method: two independent public explorers, read-only. Record per
  check: date/time (+06), explorer names, balance in sats, UTXO
  count, latest transaction date touching the address. Counts and
  amounts only in repo files; no transaction is created, signed,
  or broadcast, and the address is never interacted with.
- Outcomes:
  - **Unmoved** (balance and UTXO set unchanged): record one line;
    intake proceeds. Incoming dust that changes balance without
    spending the two recorded UTXOs is recorded as dust with
    amounts, not as movement of the prize.
  - **Moved** (either recorded UTXO spent, in whole or part):
    **stop-and-report** (agent-300 §3). Freeze content lanes
    304–309, notify the parent/owner immediately with date,
    amounts, and explorer sources, and record only counts/amounts/
    dates in the repo. Movement is not by itself a solve claim,
    an author action, or evidence about method; no seat speculates
    on the spender in repo files. Intake verdict defaults to
    `INTAKE-INCONCLUSIVE` pending owner direction.
  - **Explorers disagree / unreachable**: record both readings and
    the disagreement; do not average, do not pick the convenient
    one; re-check once before batch close. Unresolved disagreement
    at close is stated in 310's verdict, not papered over.

## 6. Claimed-solve stop rule (overrides capture and archive)

If the breakdown — or any public source reached during intake —
purports to print a private key, WIF, scalar, seed, or complete
solution, or claims the puzzle is solved (by the author, a named
third party, or anonymously):

1. **Do not copy it.** No transcription, no screenshot committed,
   no quoting, no paraphrase that reconstructs it, in any seat
   file, source file, commit, or chat report. If a capture under
   §2 already saved media containing it before the content was
   recognised, that file is quarantined: not committed, not
   shared, flagged to the coordinator/parent for deletion, and the
   quarantine is recorded (file name, date, reason) without
   describing the key material.
2. **Do not test it.** No seat imports, derives, checks against the
   oracle (`tools/verify.py`), or otherwise verifies a claimed key
   locally or in CI. Verification, if the owner wants it, is the
   owner's sealed-hit protocol (agent-300 §5), owner-run, reported
   in chat only. A claimed key is untrusted input regardless of
   source; fake solve claims are a known feature of public puzzles
   and are recorded as claims, not facts.
3. **Record only the claim's metadata:** source, URL/status id,
   date, claim type (author reveal / third-party claim / anonymous
   claim / prize-moved-without-claim), and whether the prize check
   (§5) shows movement. That metadata is the entire repo record.
4. **Stop and report:** freeze seats 304–309 and any follow-up
   routing, notify the parent/owner immediately, and let the owner
   direct next steps. Batch 31 closes `INTAKE-INCONCLUSIVE` with
   the stop recorded, unless the owner directs otherwise. The
   standing "don't stop" order does not override this rule: a
   claimed solve is exactly the event the programme must not
   blunder through.
5. Distinguish in the report, without merging: (i) claim made,
   prize unmoved; (ii) claim made, prize moved; (iii) prize moved,
   no claim found. Each has different owner implications; none is
   recorded as "solved" by any seat. **Solved** is recorded only
   on owner-confirmed oracle verification under the sealed-hit
   protocol, and the hitting key material is never printed or
   committed even then.

## 7. Watch protocol (if not landed by batch close)

Seats 304–309 run as watch/dedupe seats (agent-300 §4). Each watch
check records: date/time (+06), surface checked (author profile
top-level posts as publicly visible; replies only via the parent
live-browser leg if the parent runs it — seats do not operate a
browser), newest author post date/status id seen, and dedupe
result against the ledger. Caveats are stated, not smoothed:
logged-out reads may not show replies (2026-12-12 precedent), so
"not landed" means "no breakdown found on the stated surface at
the stated time", never "the author posted nothing".

Close state if not landed: **`INTAKE-NOT-LANDED`** — a schedule
fact, not evidence. LR = 1; weights K 6.4 / P 5.5 / N 88.1 carry
verbatim; no capped Δ is taken for a non-event; no dead lane
reopens; the watch obligation rolls to Batch 33 seat 327 and the
Batch 39 pack proceeds on the not-landed branch (agent-300 §3,
Batch 39 entry gate). A later landing after Batch 31 closes fires
this same protocol as a pre-empting intake (agent-300 §3
pre-emption rule), not as a Batch 33 footnote.

## 8. Handoff checklist for seats 302–310

Intake is complete, and 310 may close, only when every box is
evidenced in a seat file:

- [ ] Trigger determination recorded (§1), including ambiguous or
      not-landed branch if taken
- [ ] Capture record per post complete (§2), access route and
      reply-visibility caveat stated
- [ ] Archive drafts named per §3; HINTS.md row(s) + ledger-count
      arithmetic drafted for coordinator; promise row untouched
- [ ] Dedupe counts reported as the full §4 set (post level and
      statement level), repeats tied to ledger dates
- [ ] Prize re-verification lines recorded (§5): landing check and
      close check, two explorers, sats/UTXO/latest-tx facts
- [ ] Claimed-solve rule (§6) explicitly stated as not triggered,
      or triggered with metadata-only record and stop evidenced
- [ ] No author contact, no key material, no fragment strings in
      any intake file; counts/quotes/dates/parameters only
- [ ] Exactly one verdict state from agent-300 §4
      (`INTAKE-OPERATIONAL` / `INTAKE-RIVAL-KILLING` /
      `INTAKE-THEME-ONLY` / `INTAKE-NOT-LANDED` /
      `INTAKE-INCONCLUSIVE`), defaulting to inconclusive if any
      box above is unevidenced

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. This seat pre-registered a
protocol; it captured nothing (the breakdown has not landed),
searched nothing, ran nothing locally, contacted nobody, edited no
shared file, and committed nothing.

## Next step

Seats 302 (classification taxonomy) and 303 (LR + routing rules)
complete the pre-registration before any breakdown content is read.
Seats 304–309 execute their content lanes only on the §1 trigger,
otherwise run the §7 watch. Parent: the breakdown watch and the
§6 stop rule are the two items that need a human reachable when
they fire; Decisions A (author ask) and B (MITM Run A) remain
owner-gated and are not authorised by this protocol.
