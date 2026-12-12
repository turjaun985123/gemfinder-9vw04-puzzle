# Agent 403 — Taxonomy dry-run on known posts (Batch 41)

Status: NOT SOLVED. **Candidates checked by this seat: 0. Hits: 0.**
Counts only. Desk analysis; no script run against candidates, no author
contact, no commit from this seat. Sources read:
`experiments/batch-31/agent-302.md` (frozen taxonomy) and `HINTS.md`
(29 dated rows, 2024-12-21 to 2026-12-12).

**Breakdown not assumed landed.** The only breakdown material coded is
the 2026-12-12 promise itself, as `TH` / C per agent-302 §6. No breakdown
content is coded, inferred, or awaited in the counts below. This is a
retrospective dry-run of the taxonomy on already-known posts, not an
intake verdict on any new post.

Unit note: agent-302 was frozen against an older ledger (26 posts /
31 records). `HINTS.md` now carries 29 dated rows. This dry-run codes
the current 29 rows. Per agent-302 §1 the unit is the statement, split
at independent claims; same-class clauses within a row are merged, and
artefacts with no proposition (grid image, address in the original post)
are excluded. That yields **36 statements from 29 rows** (+7 splits:
original post, 2025-01-04 mirror post, 2025-01-13 long post ×3,
2026-11-21 first post, both 2026-11-24 posts). `HINTS.md` notes 3 rows
are incomplete in `sources/`; coding here is from the `HINTS.md`
summaries, and ambiguous = `TH` (agent-302 §3) is applied where the
summary does not quote a parameter.

## 1. Statement table

| # | Date | Statement (short form) | Primary | Grade | Notes |
|---|---|---|---|---|---|
| 1 | 2024-12-21 | Everything for the private key is in this message | `TH` | C | Scope claim, no slot value |
| 2 | 2024-12-21 | Token `9vw04` given in the message | `TL-LOCUS` | B | Weakest B; see §4 |
| 3 | 2024-12-22 | "I don't really like rainbows" | `TH` | C | Theme; not an exclusion (see §3) |
| 4 | 2025-01-01 | All clues in the post; not looking hard enough | `TH` | C | Scope + effort, merged |
| 5 | 2025-01-02 | Token chars appear 2× in private-key example + mask | `TL-LOCUS` | B | Agent-302 §6 calibration |
| 6 | 2025-01-04 | Everything / every word is a clue | `TH` | C | `REPEAT` of scope (#1, #4) |
| 7 | 2025-01-04 | "Look in the mirror" | `TH` | C | No referent slot; fails `OP-DIR` |
| 8 | 2025-01-04 | Don't like rainbows; everything else in post | `TH` | C | `REPEAT` of #3 + scope |
| 9 | 2025-01-05 | Small overlooked thing | `TH` | C | Emphasis |
| 10 | 2025-01-05 | "WIF" | `TL-LOCUS` | B | Format/locus; `TL` precedes `OP` (§4) |
| 11 | 2025-01-06 | Shanks meme, overlooked obvious | `TH` | C | Imagery, no inputs |
| 12 | 2025-01-09 | "Just your Brian", no software needed | `TG-NEG` | B | Agent-302 §6 calibration |
| 13 | 2025-01-13 | Yes WIF, 100% possible | `TL-LOCUS` | C | `REPEAT` of #10; immuniser secondary `TH` |
| 14 | 2025-01-13 | "I don't like rainbows" is a hit | `TH` | C | Theme confirmation, no inputs |
| 15 | 2025-01-13 | Shanks / baby-step giant-step "very important" | `TH` | C | Algorithm name, no interval/hash/space |
| 16 | 2025-01-13 | "He's close" (video overview) | `TH` | C | Closeness, no method quoted |
| 17 | 2025-01-13 | Spelling incorrect on purpose | `TH` | C | Immuniser, no positions named |
| 18 | 2026-02-13 | BTC and clues still there; "Grind" | `TH` | C | Status / engagement |
| 19 | 2026-03-01 | Every Nth character, fixed-interval skip cipher | `TH` | C | N unstated; fails `OP` slot test (§6) |
| 20 | 2026-11-16 | Rainbow GIF confirmed as hint | `TH` | C | Endorsed imagery, no parameter |
| 21 | 2026-11-16 | `0` not `o`, appears as is in the WIF | `TL-LOCUS` | B | Locus asserted, legality open (§6) |
| 22 | 2026-11-21 | Puzzle, many clues, 1 person really close | `TH` | C | Recap + closeness |
| 23 | 2026-11-21 | Everything has a reason, even if not "correct" | `TH` | C | Immuniser |
| 24 | 2026-11-21 | Not taking things at face value | `TH` | C | Directive / immuniser |
| 25 | 2026-11-24 | Good luck; handful making leeway | `TH` | C | Closeness |
| 26 | 2026-11-24 | Rainbow-table / `#` plate image | `TH` | C | Algorithm imagery, no inputs |
| 27 | 2026-11-24 | Math helpful; AI can do it | `TH` | C | Solver-aid suggestion; not `TG` (no production mechanism named) |
| 28 | 2026-11-24 | Main thing is utility of repeated 🌈 hints | `TH` | C | Emphasis; repetition does not upgrade |
| 29 | 2026-11-27 | BINGO reply re `9vw04` in WIF vs grid case | `TH` | C | Ambiguous endorsement → `TH` (§6) |
| 30 | 2026-12-08 | Few making good headway | `TH` | C | Closeness |
| 31 | 2026-12-08 | "Rainbow table my friend" | `TH` | C | `REPEAT` of algorithm name (#26) |
| 32 | 2026-12-08 | Rainbow chain diagram (H, R1–R3), no text | `TH` | C | Generic labels, no values; fails `OP` |
| 33 | 2026-12-09 | Few "so so close" | `TH` | C | Closeness |
| 34 | 2026-12-09 | privatekeys.pw is a good starting place | `TH` | C | Venue pointer (§6) |
| 35 | 2026-12-11 | Grey numbers aren't shifts; they're a map, which chars and in what order | `GS-SEM` | B | `GS-NEG` + `RK` secondary (§6) |
| 36 | 2026-12-12 | Breakdown promised sometime next week | `TH` | C | Promissory; content not coded |

## 2. Classification counts

Primary class (exactly one per statement; sums to 36):

| Class | Count |
|---|---|
| `OP` operational | 0 |
| `RK` rival-killing | 0 |
| `TH` theme / closeness | 29 |
| `TL` timeline / token | 5 |
| `TG` tool / generator | 1 |
| `GS` grey-semantics | 1 |
| **Total** | **36** |

Actionability grade (orthogonal; sums to 36):

| Grade | Count | Rows |
|---|---|---|
| A trigger candidate | 0 | — |
| B constraint | 6 | #2, #5, #10, #21 (`TL`), #12 (`TG`), #35 (`GS`) |
| C no constraint | 30 | all 29 `TH` + #13 (`TL` repeat) |

`REPEAT`-flagged: 4 (#6, #8, #13, #31), all grade C, counted as zero
new evidence. Secondary tags create no second count: `RK` appears once
as secondary (#35), `TH` once as secondary (#13). Class counts and
grade counts are not summed into any operationality score (agent-302
§7).

This reproduces agent-302 §6's calibration verdict on the enlarged
ledger: **no grade-A statement exists in the known record**, and the
grey map sentence (#35, `GS-SEM` / B) remains the strongest author
content. The six B rows are exactly the subject-class rows
(`TL`/`TG`/`GS`) minus the one repeat.

## 3. Theme LR = 1 rule check

**Pass.** All 29 `TH` statements are grade C and carry LR = 1 under
agent-302 §§2, 5. No `TH` row supplies a quotable slot value, so none
upgrades; warmth, repetition, and solver enthusiasm were not used to
raise any grade. Partition of the 29 `TH` rows by flavour (disjoint,
sums to 29):

| `TH` flavour | Count | Rows |
|---|---|---|
| Algorithm name / theme imagery, no inputs | 10 | #3, #8, #11, #14, #15, #20, #26, #28, #31, #32 |
| Closeness without method | 5 | #16, #22, #25, #30, #33 |
| Immuniser / unanchored directive | 4 | #7, #17, #23, #24 |
| Scope, emphasis, pointer, promise, other | 10 | #1, #4, #6, #9, #18, #19, #27, #29, #34, #36 |

Specific rule stresses, all held at LR = 1:

- **Repetition:** rainbow theme recurs across #3, #8, #14, #20, #26,
  #28, #31, #32 (8 rows) and closeness across 5 rows; counts of
  repeats move no weight. #28 explicitly claims utility for the
  repetition itself — still `TH` / C, because it names no input.
- **Algorithm names:** "rainbow table" (#26, #31), chain diagram with
  H/R1–R3 labels (#32), and baby-step giant-step (#15) fail the `OP`
  slot test for lack of hash, interval, space, or chain parameters.
  Labels are not values.
- **Near-`OP` families:** skip cipher with N unstated (#19) and mirror
  directive with no referent (#7) fail `OP-PARAM`/`OP-DIR` exactly as
  agent-302 §3 requires; either would need the missing value quoted to
  upgrade.
- **Endorsements:** BINGO (#29) and the confirmed rainbow GIF (#20)
  anchor no claim in the `HINTS.md` record, so ambiguous = `TH` applies
  rather than coding the replied-to question as endorsed content.
- **Negations are not automatically `RK`:** 5 rows bear negations
  (#3, #8, #12, #21, #35) yet primary `RK` = 0 — "don't like rainbows"
  excludes no method (later confirmed a hit, #14), "no software" routes
  to `TG-NEG` by precedence, "`0` not `o`" to `TL-LOCUS`, and the grey
  shift denial to `GS` with `RK` secondary only. The zero is a
  precedence consequence, not an absence of negative statements.

## 4. Dry-run findings (taxonomy behaviour, not new evidence)

1. **`TH` count is split-sensitive; the verdict is not.** Merging or
   splitting same-class clauses moves the `TH` total (29 here) without
   touching grade A = 0 or any LR. Report `TH` counts only with the
   splitting convention attached; never compare `TH` totals across
   coders who split differently.
2. **Weakest B is #2** (token given in the original message). A coder
   downgrading it to `TH` / C would give `TL` = 4, `TH` = 30, B = 5.
   No conclusion changes. It is retained as `TL-LOCUS` / B because the
   token's locus-in-message is the fact later rows (#5, #21, #29)
   contest for the WIF.
3. **`WIF` rows are the main `OP` trap.** Output type is an `OP` slot,
   but subject precedence (`TL` before `OP`, agent-302 §4) plus no
   bounded test as stated keeps #10 at `TL-LOCUS` / B and its repeat
   #13 at C. Coding either as `OP-PARAM` / A would contradict
   agent-302 §6's no-grade-A calibration; the precedence rule is what
   prevents that double-count.
4. **Grey row kept whole.** #35 follows agent-302 §6 as one
   `GS-SEM` / B statement with `GS-NEG` secondary, rather than splitting
   negation from semantics into two B rows. Splitting would inflate B
   to 7 with no new information; the §5 cap (B Δ at most once per
   batch) exists for exactly this.
5. **Intake vocabulary does not transfer retrospectively.** With no A
   and no `RK-NEW`, agent-302 §7 would call a *new* post with this
   profile theme-only — but the historical B rows (#5, #12, #21, #35)
   are real constraints already in the ledger. "Theme-only" must only
   be pronounced on new intake, never on the accumulated record.
6. **Ledger drift is visible and harmless here:** 29 dated rows now vs
   agent-302's 26 posts / 31 records. The added rows (through the
   2026-12-12 promise) all code `TH` / C or repeat, so the calibration
   conclusion survives the enlargement unchanged.

## Verdict

Dry-run complete on the 29 known dated rows: 36 statements —
`TH` 29, `TL` 5, `TG` 1, `GS` 1, `OP` 0, `RK` 0; grades A 0, B 6,
C 30; repeats 4, all C. Theme LR = 1 rule **holds** under repetition,
closeness, algorithm naming, endorsement, and immuniser stress: every
`TH` row is grade C with no quotable parameter, and no secondary tag
or repeat created a second count. Breakdown content was not assumed,
coded, or needed; its promise is row #36, `TH` / C. Candidates
checked: **0**. Hits: **0**. NOT SOLVED.

## Next

1. On actual breakdown landing, code it under agent-302 §§1–7 as
   written, with the splitting convention and repeat definition stated
   alongside the counts (finding 1).
2. Seat pricing LR (agent-302's seat 303 lane) needs no change from
   this dry-run: `TH` inputs remain LR = 1, B rows remain capped.
