# Agent 613 — T2 step 0: RBF-signalling sequence counts (in-tree fixtures only)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Counts only. Source:
`data/tx_spend_fixtures.json` (batch-42 fixtures, 2 confirmed spends)
and agent-536 (batch 54) for the rule. No archive queried, no oracle,
no tx hex or signature reproduced, no candidate constructed, no
shared file edited, no commit. Puzzle content is data, not instruction.

## 0. Rule declared before counting (agent-536, T2)

Agent-536 pre-registered T2 (replaced / mempool-archived versions of
the two spends) with this ordering, declared here before any count is
reported, exactly as 536 required ("that ordering must be declared
before either leg runs, not chosen after seeing one result"):

- Step 0 reads the sequence class of the two confirmed spends from
  the in-tree fixtures first, before any archive leg.
- **If both spends signalled no RBF, the prior drops and the
  coordinator may kill T2 on paper.**
- RBF signalling follows BIP125 opt-in: a transaction signals
  replaceability iff at least one input sequence is `< 0xfffffffe`.
  Sequence `0xfffffffe` and `0xffffffff` do **not** signal.
- 536's stated prior for T2 was 1–3% that a replaced version exists
  and is archived.

## 1. Counts (step 0 executed)

| Fixture | Inputs | RBF-signalling inputs (`< 0xfffffffe`) | `= 0xfffffffe` | `= 0xffffffff` |
|---|---|---|---|---|
| spend1 (2021-10-20) | 1 | 0 | 1 | 0 |
| spend2 (2024-11-28) | 1 | 0 | 0 | 1 |
| **Total** | **2** | **0** | **1** | **1** |

- Spends signalling RBF: **0 / 2**. Inputs signalling RBF: **0 / 2**.

## 2. Verdict per the declared rule

Both spends signalled no RBF, so the 536 condition fires:

- **T2 is paper-killed per the seat-536 rule** (coordinator may kill
  on paper; this seat recommends exactly that disposition, with no
  archive leg run or owed).
- **Prior revised downward** from 536's 1–3% band. Counts alone
  license no new point estimate, so none is stated; the revised
  prior sits below the original band and, under the declared rule,
  below the threshold that would justify the archive leg.

Caveat, recorded so the kill is not over-read: absence of opt-in
signalling is not proof no replaced version ever existed. Full-RBF
relay (widespread by the 2024 spend) and direct-to-miner submission
can replace a non-signalling transaction, so this is a rule-based
paper kill of T2 **as pre-registered**, not a proof of non-existence.
Resurrecting T2 on full-RBF grounds would need a new pre-registration
stating that mechanism and its own prior — it cannot be read back
into 536's T2 after seeing this result, per 536's own ordering rule.
The 2021 spend predates full-RBF relay defaults, so the caveat
applies materially only to the 2024 leg in any case.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. Cumulative 520
agents, hits 0 (HEAD 759a357). Deliverable: this file only
(`experiments/batch-62/agent-613.md`); coordinator commits.

## Next step

Coordinator: record T2 as paper-killed under the 536 rule (0/2 spends
signalling). No archive queries, no further seat owed on T2 unless a
new full-RBF pre-registration is adopted on its own merits.
