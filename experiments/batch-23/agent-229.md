# Agent 229 — Hybrid state/boundary scan variants (agent-195 cell 9)

Status: NOT SOLVED. Candidates checked locally: **0** (CI only, per
law; script not run locally). Hits: **0 pending CI** — no hit is
claimed before the CI verdict. Script:
`tools/ci/check_229_grey.py`, `harness.Harness(cap=20000)`,
counts/hits only.

## Hypothesis and prior

Agent-195 §1A cell 9 (origin: agent-130 §2.4 / §3 item 7), the last
of the nine plausible-author grey cells: hybrid state/boundary
mutations of the continuous forward next-matching scan. Each adds a
second rule to the grey sentence ("which characters to take, and in
what order"), so each starts demoted below the plain scan seat 121
already killed; they are run as **one pre-registered seat, one
mutation at a time**, not as a sweep and not in combination with
each other. A null closes exactly the four forms below under the
canonical lanes; it does not revive or further kill the grey
sentence itself (195 §2: hash-lane nulls do not discriminate
misdirection from wrong semantics).

Base scan (seat 121, unchanged): 525 grid pairs in reading order,
pointer at pair 0; per source digit (cycling), advance forward
wrapping to the next pair whose digit equals it, take its letter,
pointer moves past the match. Lengths 20/36/40/52, each a prefix of
the 52-pick extract.

## The four variants (definitions fixed in code)

| Variant | Rule after / during a match |
|---|---|
| `adv_d` | Pointer = match index + 1 + `d` (mod 525): advance `d` pairs further than the base past-the-match step, where `d` is the digit just sought (`d=0` = base step for that pick). |
| `adv_26` | Pointer = match index + 1 + 26 (mod 525): same letter column, next 26-cycle block, then seek. |
| `bounce` | Direction state starts +1 at pair 0; seeking steps in the current direction and reverses at either grid end instead of wrapping (ping-pong traversal, period 1048, endpoints once per pass). After a match, one bounce step past it, flipping direction if that step crosses an end. |
| `no_repeat` | Base wrap scan, but a matching pair whose letter was already taken in the current 20-pick block is skipped; seek the same digit onward. Taken set resets at picks 0/20/40. |

Length-closure notes, stated before any run:

- **No-repeat cannot be strict past 26 picks** (only 26 letters), so
  the strict form is exactly the length-20 lane (the mask-middle
  length, agent-066's best length clue); lengths 36/40/52 use the
  declared reset-per-20-digit-pass continuation. If a full
  525-pair scan finds no match with an untaken letter, the extract
  stops there and longer lengths are counted `incomplete_lengths`,
  never rescued by relaxing the rule.
- **Bounce may degenerate**: it is identical to the base scan until
  the scan first reaches a grid end. The script computes the base
  extract per source for comparison only (never offered — seats
  074/121 already ran every base lane) and excludes, counting
  `excluded_identical_base`, any variant length whose prefix equals
  the base prefix, for every variant. So a bounce family that never
  bounces offers 0 and proves its own degeneracy in the counts
  instead of re-spending dead lanes.
- Residual stated, not hidden: E2 mask frames depend only on the
  first 20 chars, so an E2 offer at length 36/40/52 can repeat a
  spent frame when the first 20 picks match base but the longer
  prefix differs. Harness dedupe counts within-seat repeats.

## Overlap audit

No earlier check script implements bounce, no-repeat-letter, or
advance-after-match: searched `tools/ci/` for those mechanisms —
the only hits are seat 125's no-wrap/wrap-once boundary (a
different boundary rule; its "already taken" is pair eligibility
under wrap-once, not letter no-repeat) and the generator
simulation. Agent-195 lists cell 9 as never run. Seat 121's lanes
are reused as the *pipeline* (transforms/mirrors/encodings), not
regenerated on base strings, per the identical-prefix exclusion
above. Known degeneracies counted as duplicates by the harness,
not signal: T3 = T2 on letter-only extracts; E2 repeats across
lengths sharing the first 20 chars; T4 = T2 when no `O` is present.

## Method and counts

- Sources, identical pipeline, counts separate, never merged:
  `real` (grey `O` digits), `control_M`, `control_G`, `control_N`,
  `control_shuffled` (`random.Random(20261211)` shuffle of the grey
  digits, ROSTER2 convention). 5 sources × 4 variants = 20 harness
  families (`real_adv_d`, …, `control_shuffled_no_repeat`).
- Per family: lengths 20/36/40/52 × transforms T1–T4 (identity /
  lowercase / lowercase+`0->o` / `O->0` then swapcase) × mirrors
  M0/M1 × encodings E1 `sha256`, E2 `sha256(mask-frame)`, E3
  `sha256d`, plus the literal-WIF gate at length 52 (gate-failed
  counted, not oracle-checked). No token-gate census: shaped
  strings are letters plus at most `0`, so the full token can never
  appear.
- Maximum offers: 20 families × 96 encoding offers = **1,920**, plus
  ≤160 literal gate evaluations, reduced by identical-to-base
  exclusions and any no-repeat incompleteness. Hard cap **20,000**
  oracle checks (real+controls), harness-enforced; duplicates and
  gate failures do not consume it.
- Diagnostics printed per family (counts only): picks completed,
  distinct / excluded-identical / incomplete lengths, shaped and
  encoding offers, literal gate pass/fail, no-repeat skips, bounce
  reversals. No candidate, scalar, or key is printed or recorded.
- Deterministic order for private reproduction of any hit: source
  real, M, G, N, shuffled; within a source `adv_d`, `adv_26`,
  `bounce`, `no_repeat`; within a family length × transform ×
  mirror × encoding, then literal gate at 52. Exit 0 = exhausted,
  hits 0; exit 2 = bare hit/relation token from the harness.

## What a null would and would not close

Closes: these four state/boundary forms, at these definitions,
under T1–T4 × M0/M1 × E1–E3 + literal-WIF, for the grey source
(controls are attribution only). Does not close: advance by `d`
without the past-the-match step (`idx + d`), other advance
constants, bounce starting backward or from an anchor, no-repeat
on pairs/digits instead of letters, no-repeat without reset past
26 (impossible as stated), or any combination of two hybrids —
each would be a new, further-demoted cell needing its own
pre-registration, and 195's ranking says cell 9 was already the
last plausible one: after this seat, grey semantics work should
stop absent an author answer (195 §4) or the fragment lane.

## Candidates / hits

Checked locally: 0. Expected in CI: ≤1,920 encoding offers +
≤160 literal gate evaluations under cap 20,000. Hits: 0 pending
CI. Puzzle NOT SOLVED.
