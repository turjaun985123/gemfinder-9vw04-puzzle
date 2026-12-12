# Seat 372 — Stale top-level README status correction (DRAFT for coordinator)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** No local test run, no
author contact, no shared-file edit, no commit. This file is a
ready-to-apply draft only; the coordinator applies it.

Scope read: top-level `README.md`, `experiments/batch-30/README.md`
through `experiments/batch-37/README.md`, and the `HINTS.md` header /
table (recounted in full below). Line anchors are the files as read
for this seat.

## 1. Stale-claim inventory — top-level README.md

| Anchor | Current claim | Verdict | Evidence / correction |
|---|---|---|---|
| `README.md:3` | "300 agents ran (batches 01-30)" | **STALE** | Batch 37 closed 10/10, cumulative **370** (batches 31–37 each 10/10: 310/320/330/340/350/360/370). Batch 38 seats are not counted until that batch closes — Law 3, count only agents that actually ran/closed. |
| `README.md:3` | "Latest synthesis: experiments/batch-30/" | **STALE** | Latest closed batch is **batch-37**, verdict `TIER-TABLE-FINALISED`, CI `48933814407` GREEN first push, truncated=0 everywhere. |
| `README.md:3` | (no weights stated) | **STALE BY OMISSION** | Operative weights **K 6.4 / P 5.5 / N 88.1**, unchanged through batches 33–37. Carry the named discrepancy: seat 259's conditional fold (5.6 / 3.4 / 91.0) is **unapplied/unresolved** (batches 34, 36) and must not be presented as operative, nor folded silently into a batch delta. |
| `README.md:3` | (no MITM status stated; batch-30 framing implied MITM #1 actionable) | **STALE BY OMISSION** | MITM Run A: **NOT STARTED, solver UNBUILT, run NO-GO, owner approval ungranted** (batch 32 verdict `MITM-NOT-READY-SOLVER-UNBUILT`; re-asserted batch 37). Batch 37 made Run B/C **priceable only — no run authorised**. Nothing has searched the real target. |
| `README.md:3` | (no breakdown-promise status) | **STALE BY OMISSION** | Author post 2026-12-12 promised a breakdown "sometime next week" (`HINTS.md:36`). Batches 31 and 33: **INTAKE-NOT-LANDED** on the public index, LR=1 schedule fact only. Do not claim it has landed, and do not claim non-landing beyond the batch-33 check. |
| `README.md:3` | (no tier table) | **STALE BY OMISSION** | Batch 37 measured the Run B/C tier table (truncated=0); §2 below inserts it verbatim from the batch-37 verdict. |
| `README.md:22` | "`HINTS.md` \| All 26 author posts / 31 hint records, dated" | **STALE / WRONG COUNT** | `HINTS.md` table has **29 dated rows** (recount §3). "26 posts / 31 records" matches neither the row count nor anything derivable from the file; rows ≠ posts (no per-row post IDs), so no post count may be asserted from this file. "All" is also unproven: X replies remain an unrun parent leg (batch 33). |
| `README.md:25` | "`sources/` \| Reading copies + screenshots of all 26 author posts" | **STALE / UNVERIFIED** | Same dead "26" figure; coverage of the 2026-12-11 and 2026-12-12 rows is not asserted anywhere in the read scope (the Dec-11 row references `sources/gemfinderofx-2026-12-11.md`; the Dec-12 row gives only the post URL). Soften per §2, or coordinator verifies a `sources/` census before restoring any number. |
| `README.md:26` | "`agents/ROSTER.md` \| The 100-agent assignment roster (10 batches x 10)" | **STALE / INCOMPLETE** | Rosters now run to `agents/ROSTER4.md` (Round 4, seats 301–400, batches 31–40 — batch 30 / `README.md:3` itself). A layout row naming only the first 100 seats misleads. |
| `README.md:3` | "NOT SOLVED. Hits: 0." / standing order 2026-12-12 / "Round 4 seats 301-400 in agents/ROSTER4.md" | **STILL TRUE — keep** | Every batch 31–37 README: candidates 0, hits 0, NOT SOLVED. Add "candidates checked: 0" and the closed-seat range 301–370 for precision. |
| `README.md:11` | "Prize recorded: 0.0202076 BTC (2,020,760 sats, two UTXOs)" | **STILL TRUE — optionally freshen** | Re-verified **UNMOVED** 2026-12-12 (batch 33, seat 329: two explorers agree, 2,020,760 sats, UTXOs 1,928,356 + 92,404, mempool 0). |
| `README.md:21` | "`PUZZLE.md` \| Every known fact about the puzzle, with sources" | **UNVERIFIED in this seat's scope** | `PUZZLE.md` was not in the read scope; neither confirm nor "correct" it here. Flagged so the coordinator does not mistake silence for verification. |
| `README.md:27`–`29`, Laws, Sources | experiments/tools/tests rows, Laws 1–5, source links | **No staleness found** | Laws still match batch practice (CI-only, count-actual, never push a found key). |

## 2. Ready-to-apply replacement text — README.md

### 2a. Replace `README.md:3` and insert the current-state block after it

```diff
-**Status: NOT SOLVED. Hits: 0. 300 agents ran (batches 01-30), standing order 2026-12-12: don't stop until solved; Round 4 seats 301-400 in agents/ROSTER4.md. Latest synthesis: experiments/batch-30/.**
+**Status: NOT SOLVED. Candidates checked: 0. Hits: 0. 370 agents ran in
+closed batches 01-37 (batches 31-37 each 10/10); standing order
+2026-12-12: don't stop until solved; Round 4 seats 301-400 in
+agents/ROSTER4.md (seats 301-370 closed; later seats are not counted
+until their batch closes). Latest closed batch:
+experiments/batch-37/ (TIER-TABLE-FINALISED, CI 48933814407 GREEN).**
+
+## Current state (through batch 37)
+
+- **Weights (operative): K 6.4 / P 5.5 / N 88.1**, unchanged through
+  batches 33-37. Seat 259's conditional fold (5.6 / 3.4 / 91.0) is
+  unapplied and unresolved; it is not the operative weighting.
+- **MITM:** Run A (L=36, F=169, placements p=2..9, ungated) is
+  **NOT STARTED** — design ready, solver **UNBUILT**, run **NO-GO**,
+  owner approval ungranted. Batch 37 finalised the measured Run B/C
+  tier table below, so those runs are now priceable; **no run is
+  authorised** and nothing has searched the real target.
+- **Author breakdown:** promised 2026-12-12 ("sometime next week");
+  intake had **not landed** on the public index at the batch-31 and
+  batch-33 checks (LR=1 schedule fact only).
+- **Prize:** re-verified unmoved 2026-12-12 (batch 33): 2,020,760
+  sats in two UTXOs, mempool 0.
+
+Measured fragment tiers (batch 37, truncated=0; F = F_unique):
+
+| Tier | L | F | Measured total / admission | Note |
+|---|---|---|---|---|
+| R1 | 37 | 348 | 2^27.7 | whole R1 tier cheaper than Run A |
+| R1 | 38 | 346 | 2^24.5 | |
+| R1 | 39 | 338 | 2^21.3 | |
+| R1 | 40 | 336 | 2^18.0 | |
+| R1b | 36 | 311 novel | 2^30.9 | union 471 minus R0 overlap 160 |
+| R2 | 41-44 | 0 | — | empty-by-supply, confirmed |
+| R3 | 35 | 479 | frozen <=32: 14 admitted / 465 deferred; tiled <=35: 218 / 261 | controls 388/393/477/476; real not control-beating |
+| R4 | 34 | 490 | qualifiers 143 | via D4-flagged post_text_token family; multiplicity>=2 route 0; QUALIFIERS_LOWER_BOUND |
+| R5 | 33-29 | 499..558 | — | range as measured; per-L values in batch-37 record |
```

Notes for the coordinator on 2a (not part of the diff):

- R5 is given as the batch-37 range only; do not invent per-L values
  in the top-level README.
- R3/R4 "measured total" cells are admission counts because the
  batch-37 verdict publishes no giant-step total for those tiers;
  do not back-fill estimates.
- If a shorter status line is preferred, the minimum true replacement
  for `README.md:3` alone is the `+` status paragraph above; the
  weights/MITM/breakdown/tier omissions would then remain open.

### 2b. Layout rows — replace `README.md:22`, `README.md:25`, `README.md:26`

```diff
-| `HINTS.md` | All 26 author posts / 31 hint records, dated |
+| `HINTS.md` | 29 dated author hint records, 2024-12-21 to 2026-12-12 |
-| `sources/` | Reading copies + screenshots of all 26 author posts |
+| `sources/` | Reading copies + screenshots of archived author posts |
-| `agents/ROSTER.md` | The 100-agent assignment roster (10 batches x 10) |
+| `agents/ROSTER*.md` | Assignment rosters; ROSTER4.md = Round 4 seats 301-400 (batches 31-40) |
```

## 3. HINTS.md header count correction — precise recount

The brief's shorthand "29 rows + 2026-12-12 promise row" does **not**
survive a recount: the promise row is row 29 itself, not a 30th row.
This matches batch 33 (seat 321: header stale "vs 29 rows") and
batch 36 (seat 354: "29 rows (HINTS header stale…)").

Recount of the table body, `HINTS.md:8`–`HINTS.md:36` inclusive
(36 − 8 + 1 = **29 rows**), grouped by date:

| Rows | Dates |
|---|---|
| 2 | 2024-12-21, 2024-12-22 |
| 11 | 2025-01-01, 2025-01-02, 2025-01-04 ×2, 2025-01-05 ×2, 2025-01-06, 2025-01-09, 2025-01-13 ×3 |
| 2 | 2026-02-13, 2026-03-01 |
| 7 | 2026-11-16 ×2, 2026-11-21 ×2, 2026-11-24 ×2, 2026-11-27 |
| 7 | 2026-12-08 ×3, 2026-12-09 ×2, 2026-12-11, **2026-12-12 (breakdown promise, row 29, `HINTS.md:36`)** |
| **29** | total |

So the header at `HINTS.md:1` — "(26 posts, 31 hint records)" — is
wrong on both numbers against its own table, and a post count cannot
be derived from the table (rows carry dates, not post IDs; same-date
rows may or may not be separate posts). The correction therefore
states the row count only and drops "all" (completeness unproven
while the X-replies leg is unrun, batch 33).

```diff
-# HINTS.md — all author posts (26 posts, 31 hint records)
+# HINTS.md — author hint records (29 dated rows, 2024-12-21 to 2026-12-12)
```

Knock-on at `HINTS.md:3` ("Full reading copies + screenshots in
`sources/`.") — same unverified-completeness problem as
`README.md:25`; recommended companion edit, coordinator's call:

```diff
-Full reading copies + screenshots in `sources/`. Wording/spelling as
+Archived reading copies + screenshots are in `sources/` where
+captured; this table is the dated record index. Wording/spelling as
```

## 4. What this draft deliberately does not do

- Does not increment the agent count for batch 38 (in progress;
  Law 3). When batch 38 closes, `README.md:3`'s "370 / batches 01-37
  / seats 301-370 closed / latest closed batch" figures move together
  — they are one coupled claim, update atomically.
- Does not assert a post count for `HINTS.md`/`sources/`, a per-L R5
  split, or R3/R4 giant-step totals: none is in the read record.
- Does not touch `PUZZLE.md`'s "every known fact" row (out of scope,
  unverified — see inventory).
- Candidates checked: 0. Hits: 0. NOT SOLVED.
