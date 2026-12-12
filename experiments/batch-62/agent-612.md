# Agent 612 — T2 step-0 ordering declaration (frozen before any leg)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Declaration only.
No sequence value read, no class count produced, no archive lookup,
no enumeration, no oracle query, no author contact, no shared file
edited, no commit. Source: agent-536 (T2). State at declaration:
HEAD 759a357, cumulative 520 agents, hits 0.

Structure inspected only, to write this declaration:
`data/tx_spend_fixtures.json` has top-level keys `fixtures` and
`provenance`; `fixtures` is a list of 2 records, each with fields
`input_index`, `label`, `prevout_amount_sats`, `raw_tx_hex`,
`source_urls`, `txid`. There is no sequence field: sequence class
must be parsed out of `raw_tx_hex`. No fixture value (raw tx, txid,
label, amount, URL, or any sequence) was read or is reproduced here.

## 1. Frozen ordering

The legs run in this order and no other; a later leg may not be
started, scoped, or have its archive list chosen before the earlier
leg's result is recorded and §3's gate applied:

1. **This declaration (612).** Definitions, extraction, controls,
   output schema, and the paper-kill/promotion rule are frozen here,
   before any sequence value is seen.
2. **Step 0 execution (613).** Parse the two in-tree fixtures,
   classify sequence, report counts only (§2). In-tree data only;
   no network, no archive, no lookup of any kind.
3. **Gate (§3).** Paper-kill, promotion, or UNRUN, applied exactly
   as written below to the step-0 counts. No discretion at the gate.
4. **Only if promoted:** a separate pre-registration freezing the
   archive list (≤3 named archives), queries keyed only on the
   promoted spend(s) (≤3 queries per promoted spend, ≤6 total),
   positive/negative controls, and the sealed-signature rule, all
   per agent-536 T2 — written and adopted before any archive query.
   Promotion authorises writing that pre-registration, not running
   a lookup.

## 2. Step-0 extraction, classification, output (frozen)

- **Parse.** For each fixture record, decode `raw_tx_hex` and parse
  the transaction: version; segwit marker/flag if present; input
  count; per input, prevout, scriptSig, and the 4-byte little-endian
  `nSequence`; outputs; witness if present; locktime. The parse
  must consume the byte string exactly (no trailing bytes).
- **Integrity control.** Recomputed txid (double-SHA256 of the
  non-witness serialisation, displayed byte-reversed) must match
  the record's `txid`, and `input_index` must be in range for the
  parsed input count. Report only the match count.
- **Classification (per input, BIP125).** Signalling:
  `nSequence ≤ 0xfffffffd`. Non-signalling: `0xfffffffe`.
  Final: `0xffffffff`. A spend transaction is *signalling* iff at
  least one of its inputs is signalling (tx-level rule; the
  prize input's class alone does not decide, and no per-input or
  per-spend breakdown may be substituted after the fact).
- **Parser controls, in CI, before the fixture counts are trusted:**
  synthetic transactions at each boundary (`0xfffffffd` signalling;
  `0xfffffffe` and `0xffffffff` non-signalling; `0x00000000`
  signalling), one legacy and one segwit serialisation, and one
  truncated serialisation that must fail to parse. Any control
  failure ⇒ step 0 is UNRUN, not null.
- **Output: counts only.** Exactly these aggregates, nothing else:
  fixtures examined; fixtures parsing cleanly; txid matches;
  inputs examined; inputs per class (signalling / non-signalling /
  final); spends signalling; spends non-signalling. No txid, label,
  raw sequence value, amount, or per-spend identification in the
  report. If promotion follows, the later leg re-derives which
  spend(s) signal by re-applying this section's rule to the
  fixtures; step 0 does not name them.
- **CI is the judge.** The parser, controls, and counts are asserted
  in CI; a local run, if any, is not evidence.

## 3. Paper-kill / promotion rule (frozen)

Applied to the step-0 counts exactly as written:

- **0 of 2 spends signalling ⇒ PAPER-KILL.** T2 as stated in
  agent-536 is dead on paper and no archive leg runs under this
  ordering. This is a prior decision, not a proof: non-signalling
  sequences do not logically exclude a replaced, fee-bumped, or
  double-spent version (e.g. full-RBF relay), and step 0 must not
  be reported as excluding one. Reviving T2 afterwards requires a
  new candidate and a new pre-registration stating what changed;
  it is not a continuation of this ordering, and no archive may be
  queried "just to check" under it.
- **1 or 2 of 2 spends signalling ⇒ PROMOTE, signalling spend(s)
  only.** The non-signalling spend, if any, is excluded from the
  archive leg's scope; it may not be re-added after archive results
  are seen. Promotion is not evidence that a replaced version
  exists; it only licenses the §1 step-4 pre-registration.
- **Any parse, integrity, or control failure ⇒ UNRUN.** Neither
  kill nor promotion. The parser may be repaired and step 0 re-run
  under this same declaration only if the repair changes no
  definition, threshold, or output field above; any such change
  needs a new declaration before re-execution.

No other outcome is available at the gate, and the thresholds above
may not be renegotiated after the counts are known.

## 4. What this declaration does not do

It executes nothing and authorises no lookup. T1/T3 (agent-536)
still need their own frozen lists; S2–S8, MITM Gate B, H2, and all
other standings are untouched; no weight moves. Any signature a
future archive leg might find remains sealed under agent-536's
rules, with relation tests needing their own pre-registration.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. Cumulative 520
agents, HEAD 759a357. Deliverable: this file only
(`experiments/batch-62/agent-612.md`); coordinator commits.

## Next step

Seat 613 executes step 0 exactly as §2 specifies — counts only,
CI-judged — and applies §3's gate to its own counts. Nothing else
is owed by this seat.
