# Seat 646 — R6 F_unique + truncated; R2 empty-by-supply (Batch 65, ROSTER7)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Ledger/audit only: no search, no census, no local build/test, no
author contact, no shared-file edit, no commit. This file is the
seat's only write. Counts/hits only; no key material.
Weights K 6.4 / P 5.5 / N 88.1 verbatim; this audit is LR = 1.

Primary source read: `experiments/batch-59/agent-588.md`
(UNSET/deferred carry audit, Batch 59; itself resting on
`experiments/batch-53/README.md`, seats 521–530, CI 48936831325
GREEN, with `experiments/batch-54/README.md` checked there for a
superseding source — none). New-artefact check for this seat:
batches 60, 62 and 64 (61 and 63 GATE-CLOSED-SKIP per
`agents/ROSTER7.md`) were grepped for R6 / R2 / empty-by-supply;
every hit is a carry/restatement of the Batch 53/588 state
(e.g. seat 595: "R6: UNSET all cells (never censused), EXCLUDED";
seat 592: "R6 L24-28 | F_unique UNSET, not recoverable (never
censused)"; seat 595: "R2 L41–44: CLOSED empty-by-supply,
F_unique=0 measured"). No late-run output, CI log, detector or
intake artefact on record recovers any R6 cell or reopens R2.

**Verdict: R6 CARRIED UNSET (not recovered); R2 CLOSED
empty-by-supply RE-ASSERTED.** Nothing is zero-filled, estimated,
interpolated, or closed by silence. UNSET ≠ 0, ≠ closed,
≠ searched. No run is authorised by this seat.

## 1. R6 — evidence per cell

| Cell | State carried | Evidence |
|---|---|---|
| F_unique | **UNSET**, excluded, no price | Agent-588 §1: "R6 all cells (gross, F_unique, truncated, controls, distinct; deferred = F_unique) \| UNSET, excluded. Never censused; census script lengths start at L29; the 448 parenthetical overstates the record (seat 526)". Corroborated seat 592 (Batch 60): "F_unique UNSET, not recoverable (never censused)"; seat 595: "deferred = F_unique = UNSET" |
| truncated | **UNSET** — not 0 | Same agent-588 §1 row: truncated is named inside "R6 all cells … UNSET". Agent-588 §5: unstated truncated is UNSET, not 0 (batch-24/26 caution groups are "the same failure mode in weaker form"); the seat-361 lane's truncated = 0 is lane-qualified and does not extend to R6, which was never censused. Seat 592: "R6 truncated UNSET and not recoverable (batch 53 seat 526: R6 never censused)" |
| gross | **UNSET** | Agent-588 §1 row above; no census exists to take a gross from (script lengths start at L29, R6 is L24–28 per seat 592's tier row) |
| controls | **UNSET** | Agent-588 §1 row above; recovered controls are R1/R1b-union/R4/R5 only (agent-588 preamble) — R6 controls were never among them |
| distinct | **UNSET** | Agent-588 §1 row above |
| deferred | **UNSET (= F_unique)**, excluded; not 0 | Agent-588 §1 and §3 table: "R6 deferred \| UNSET (= F_unique, §1) \| Excluded; not 0". Deferred ≠ closed; searched = 0 |

Pricing/quoting impact, unchanged from agent-588 §1: R6 has no
price and "must not be quoted as 0, interpolated from R5, or
admitted by silence". The 448 parenthetical overstates the record
(seat 526) and must not be quoted as an R6 count.

What would recover these cells (none present): an authorised R6
census — agent-588 §6 item 4 names it a decision, not a seat
action ("An authorised R6 census, H2 gate decision + run, or
seat-211 uncapped enumeration — each a decision, not a seat
action"). Transcription cannot recover R6: unlike the seat-365
rows in CI 48933814407, no printed R6 row exists to transcribe,
because the tier was never censused. Elapsed batches (59 → 65)
and re-quotation in seats 592/595 are not sources.

## 2. R2 — closed empty-by-supply, re-asserted, evidence per cell

| Cell | State carried | Evidence |
|---|---|---|
| Tier state (L41–44) | **CLOSED empty-by-supply** | Agent-588 §1: "R2 itself stays CLOSED empty-by-supply, F_unique = 0 measured (seat 526)". Corroborated seat 595 (Batch 60) verbatim, and seat 592: "0 admitted supply, 0 survivors, 0 planned; F_unique=0 measured; L41-44 CLOSED empty-by-supply re-asserted batch 53 (seat 526)" |
| F_unique | **0, measured** — a measured zero, not UNSET | Agent-588 §1 (seat 526). This is a supply closure, not a search null (seat 595: "supply closure, not a search null"; seat 592: "Supply closure, measured zero, not UNSET; not a search null") |
| post-control rows (post_shuffled / post_word_shuffled, L41–44) | **UNSET**, no printed row | Agent-588 §1: "R2 post-control rows (post_shuffled / post_word_shuffled, L41–44) \| UNSET, no printed row". Seat 595: "R2 post-control rows UNSET — do not invert either" |
| subsumption / control-removal splits (R2 share) | **UNSET** | Agent-588 §1: "R0 / R2 / R5-L29 subsumption splits; control removal splits \| UNSET (seat 523)"; subsumption stays conditional and is never netted |

The two R2 facts must not be inverted (agent-588 §1): "the tier
is measured-zero, the post-control rows are UNSET; do not invert
either". The measured F_unique = 0 does not zero-fill the
post-control rows, and the UNSET post-control rows do not reopen
the tier. No artefact since Batch 53/588 (checked: batches 60,
62, 64) prints an R2 post-control row, admits R2 supply, or
otherwise disturbs the closure; seat 596 (Batch 60) still budgets
on "R2 L41–44 = 0 empty-by-supply". Reopening R2 would require
admitted supply on record, which does not exist; this seat
searches nothing and authorises no run.

## 3. Carry summary

- R6 F_unique: UNSET, excluded, no price — carried, not recovered.
- R6 truncated: UNSET, explicitly not 0 — carried, not recovered.
- R6 gross / controls / distinct / deferred (= F_unique): UNSET.
- R2 L41–44: CLOSED empty-by-supply, F_unique = 0 measured —
  re-asserted; post-control rows and splits stay UNSET.
- Batch 53 verdict PRICEABLE-WITH-UNSET-CELLS stands as restated
  by agent-588; this seat changes no cell in either direction.

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
