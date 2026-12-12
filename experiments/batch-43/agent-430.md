# Seat 430 — Batch 43 synthesis template (PRE-REGISTERED)

**Status: template only, written before sibling results were read.
Candidates checked by this seat: 0. Hits: 0. NOT SOLVED.**
No surface verdict is assigned by this file. The coordinator applies
§3 once seats 421–429 have landed; until then the batch-43 surface
state is **unassigned**, which for every downstream purpose behaves
as INCONCLUSIVE, never as null.

Sources read for this seat: `experiments/batch-42/README.md` and
ROSTER5 batches 43–44 only. No sibling batch-43 file was read.
Counts only; no key material, fragments, or scalars.

## 1. Carry-in from batch 42 (not reopened by batch 43)

- Batch 42 verdict **S1-CLOSED**, 10/10 seats, cumulative 420 agents,
  candidates 0, hits 0, CI 48935028346 GREEN first push.
- Pinned CI lines asserted by wrapper: `FIXTURES_OK=1`,
  `real_relations_tested 8196`, hits 0, no `RELATION_HIT`,
  `CONTROLS_416_PASS=1`. Affine nonce box a ∈ {-2,-1,1,2},
  b ∈ [-1024,1024] null on real signatures.
- Outside-box / S2 / S3 remain unlicensed. Batch 43 authorises no
  nonce, solver, or candidate work of any kind.
- Open carry: seat-418 permanent relation-blindness gate is still
  owed (coordinator shared edit); legacy 12 blind families re-run
  waived with reason. Batch 43/44 must not silently treat this as
  closed.
- Weights unchanged: K 6.4 / P 5.5 / N 88.1. No batch-43 outcome
  moves them without a named trigger (§3, rule 2).

## 2. The legs that must all be searched (ROSTER5 batch 43)

Batch 43 is TRIGGER-WATCH: no flip path without new material.
Each leg below is either **searched** or it is not; there is no
partial credit toward a null.

| Seat | Leg | "Searched" requires, at minimum |
|---|---|---|
| 421 | Prize wallet on-chain re-verify | Counts/amounts only, stated check time; moved vs unmoved stated explicitly |
| 422 | New author posts beyond breakdown | Stated sources/windows, dedupe vs HINTS.md, new-item count |
| 423 | X replies surface delta | Live-browser leg result as reported to parent, or explicit blocked/unrun record; no contact |
| 424 | Video metadata / close-claim method delta | Reconstructible-or-LR=1 disposition per item found, dedupe vs repo |
| 425 | Alliance/bitcoinpuzzles + aggregator delta since batch 33 | Stated window (since batch 33), dedupe vs repo, new-item count |
| 426 | Reddit/Bitcointalk new-material census | Stated sources/windows, dedupe, new-item count |
| 427 | privatekeys.pw / agntn delta since batch 33 | Stated window (since batch 33), dedupe vs repo, new-item count |
| 428 | Solver-theory census delta | Methods outside dead families recorded as pre-registration candidates only; nothing run |
| 429 | Surface-gap ledger update | Every unindexed/gated/unreachable leg named; none silently dropped |

A leg counts as searched only if its record shows the source(s),
the window, the dedupe basis where the roster requires one, and a
result count (including an explicit zero). A leg that is missing,
partial, blocked, gated, unreachable, unindexed, windowless, or
undeduped is **not searched** for verdict purposes — even if seat
429 correctly ledgers the gap. Naming a gap does not cure it.

Duplicates of already-known material are not new material, but the
dedupe that establishes that must be shown, not asserted.

## 3. Verdict template (fail-closed precedence; first match wins)

Apply in this exact order. Exactly one state is recorded for the
batch; the state is never averaged, split, or softened.

1. **STOP-AND-REPORT** — seat 421 reports the prize moved, or any
   leg reports a hit. Overrides everything below; programme stops
   and reports before any further seat launches. Key material is
   never committed or printed.
2. **SURFACE-NEW-MATERIAL** — any leg 422–428 finds ≥1 item that
   survives dedupe as genuinely new. Sub-disposition is mandatory:
   - parameter-bearing (names a mechanism/parameter): named trigger
     fired; per ROSTER5 header one bounded pre-registered batch
     sized to the mechanism pre-empts the roster, then resume.
   - theme-only / close-claim / non-reconstructible: LR = 1, watch
     entry only, no weight movement, no follow-up batch sized.
   - seat-428 method outside dead families: pre-registration
     candidate only; authorises no run.
   New material found on one leg does not excuse unsearched legs:
   record them as still-open alongside this state.
3. **INCONCLUSIVE** — no stop condition and no new material, but
   **any** leg 421–429 is not searched as defined in §2, or seat
   429's gap ledger is incomplete, or two legs contradict each
   other unresolved, or any leg's window/dedupe basis is unstated.
   This is the default state: it is what the batch is until rule 4
   is affirmatively established.
4. **SURFACE-NULL** — permitted **only** when every leg 421–429
   is searched per §2, seat 421 reports the prize unmoved, every
   delta leg reports zero new material after dedupe, and seat 429
   names no remaining unsearched leg. If even one leg was blocked,
   gated, unreachable, or skipped, SURFACE-NULL is forbidden and
   rule 3 applies instead, however clean the other eight legs are.

Template line for the batch-43 README (coordinator fills counts):

```
Batch 43 verdict: <STOP-AND-REPORT | SURFACE-NEW-MATERIAL |
  INCONCLUSIVE | SURFACE-NULL> — legs searched <n>/9 (421–429),
  legs not searched: <seat list or "none">, new material after
  dedupe: <count>, prize: <unmoved | moved>, candidates 0, hits 0,
  weights K 6.4 / P 5.5 / N 88.1 <unchanged | trigger: name>.
```

A SURFACE-NULL or INCONCLUSIVE outcome moves no weights, closes no
lane beyond the surface actually searched, and authorises no run,
no author contact, and no candidate checking.

## 4. Batch 44 readiness (ROSTER5: LEDGER, no flip path)

Batch 44 (seats 431–440, maintenance + provenance closure round 2)
is launchable after batch 43 closes under **any** §3 state except
STOP-AND-REPORT, subject to the carry rules below. It has no flip
path and authorises no run and no author contact.

Readiness checklist for the coordinator:

- [ ] Batch-43 verdict recorded as exactly one §3 state, with the
      legs-searched count and any not-searched seats named.
- [ ] If the state is INCONCLUSIVE or SURFACE-NEW-MATERIAL with
      still-open legs, those legs are carried into batch 44
      explicitly (seats 437/438 inputs) — never rewritten as null.
- [ ] If SURFACE-NEW-MATERIAL is parameter-bearing, batch 44 waits:
      the bounded mechanism batch pre-empts the roster first.
- [ ] Cumulative agent count updated counting only seats that
      actually ran (420 at batch-42 close; 430 only if all of
      421–430 ran).
- [ ] Seat-418 permanent-gate carry (§1) still named open or
      closed with evidence; not assumed.

Per-seat dependencies inside batch 44:

- 431 mirror PNG, 432 promise-copy, 433 HINTS row12
  (2025-01-13) source recovery or still-missing record —
  independent of batch 43; a still-missing record is a valid close,
  silence is not.
- 434 census-gate fix (gate that can fail, or waived with reason)
  and 435 exit-code 209-vs-210 ruling implementation or
  owner-ruling-owed record — independent; waiver/owed records must
  name the reason/owner, not just the state.
- 436 batch-29 count correction (1,000 gap) applied or discrepancy
  carried explicitly — feeds 438; must land or be carried before
  438 reconciles.
- 437 negative ledger v5 (per-lane closed/deferred/unrun/
  conditional, gross workload only, never summed) — takes the
  batch-43 §3 state as an input line verbatim.
- 438 counts reconciliation seats 1–430 (gross vs unique, dedupe
  artefacts, discrepancies named) — requires batch-43 seat counts
  final; cannot close on assumed counts.
- 439 artefact inventory re-run (no key material, fragments, or
  scalars in repo) — independent; counts-only report.
- 440 batch-44 synthesis — only after 431–439 land; maintenance
  ledger closed/open per item, no weight movement. Same
  fail-closed discipline as §3: an item is closed only on
  evidence, otherwise it is open or carried, never implied closed.

## 5. This seat

- Candidates checked: 0. Hits: 0. NOT SOLVED.
- Wrote only this file; no commit.
- No sibling batch-43 file read; verdict intentionally unassigned
  pending seats 421–429.
