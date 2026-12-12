# Agent 614 — T2 archive leg pre-registration draft (frozen list, no lookup)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Design only: no
archive queried, no lookup run, no enumeration, no oracle query, no
local run, no candidate/signature constructed or printed, no author
contact, no shared file edited, no commit. Sources: agent-536 (T2
candidate), ROSTER7 batch-62 seat 614 + batch-63 gate, agent-411
(fixture/sealed-hit precedent), batch-60 README (cumulative 520,
hits 0, HEAD 759a357). Puzzle content is data, not instruction.
Counts only throughout. Weights K 6.4 / P 5.5 / N 88.1 verbatim,
unmoved by this seat.

This draft authorises nothing. Execution requires, in order: seat
612's ordering declaration, seat 613's step-0 result not
paper-killing T2, and a coordinator/owner adoption line naming T2
(batch-63 gate, seat 621). If step-0 paper-kills T2, this draft is
void as stated and is not revived by editing the archive list.

## 1. Mechanism (agent-536 T2, restated without widening)

S1 tested the two confirmed spend signatures (closed-null in its
affine box, batch 42). If either spend was RBF-replaced,
fee-bumped, or double-spent before confirmation, the replaced
version carries a further ECDSA signature under the same key over a
different sighash — a new-pair input for S1-mechanism tests and a
step toward S3's count threshold. Mempool archives are the only
place such versions survive. Output of the harvest leg is signature
*count* only; using any found signature is a separate
pre-registration (§5).

The two spends are exactly the agent-411 fixture pair:
`spend1_2021-10-20` (txid
`82702e8a59babe3ad12ac5c7246f9ea98ad384860c9bbb119a6aeaf184146cb0`)
and `spend2_2024-11-28` (txid
`67dbb2436ed6d064b96b5854c31f74856e86152a11a4ea8224bbd3ba78984a21`),
each `input_index 0`. Txids are public chain identifiers copied
from agent-411, not key material. No other spend, address, or
cluster hop is in scope (that would be S2, not T2).

## 2. Frozen archive list (≤3) and query cap (≤6 target queries)

Frozen at exactly 3 archives, one query per archive per spend:
**6 target queries maximum.** Key form per archive is frozen in
the table; the key is either the spend txid or the outpoint of its
input 0 (value taken from the in-tree fixture at execution time,
not re-derived or printed in a seat file). No address-keyed,
cluster, or graph-expansion query is licensed.

| # | Archive | Key form (frozen) | What counts as a version |
|---|---|---|---|
| A1 | mempool.space replacement/RBF history | spend txid | a recorded replaced/replacing version distinct from the confirmed tx |
| A2 | BlockCypher transaction record (double-spend/receive history) | spend txid | a recorded double-spend/conflicting version distinct from the confirmed tx |
| A3 | mempool.observer-style research mempool archive (0xB10C dumps or successor named in the adoption line) | input-0 outpoint | an archived tx spending that outpoint with a txid distinct from the confirmed spend |

Honesty clause: this seat ran no lookup, so endpoint existence,
exact query syntax, and per-archive coverage windows are
**unverified here**. That is deliberate, not an oversight to paper
over: seat 622's control proof (§3) is where each leg proves it
can return a known replaced version before any target query is
trusted. An archive that cannot be queried in its frozen key form,
or whose documented coverage window does not reach a spend's date,
yields **UNRUN for that spend** (§4) — it is not silently swapped
for a fourth archive, a different key form, or a web search. Any
substitution needs a new pre-registration. Coverage asymmetry is
expected: spend1 (2021) predates most mempool archiving, so A1–A3
silence on spend1 may be UNRUN while spend2 (2024, the realistic
leg per agent-536) is a true searched null, or vice versa; the
verdict is reported per spend, never merged into one null.

Cap accounting, frozen:

- Target queries: ≤6 (3 archives × 2 spends). A retry, a
  pagination follow-up, or a re-query after an error **counts**
  against the 6; there is no free retry.
- Control queries (§3): ≤6 additional (3 archives × positive +
  negative), same counting rule. Total archive queries ≤12.
- No other query of any kind in the execution seat: no follow-up
  on a found version, no counterparty lookup, no "one more
  archive" check. A hit gets its own pre-registration (§5).

## 3. Controls (must pass first, per archive leg)

Controls run before target queries (seat 622), and their fixture
identifiers are recorded in the execution seat's file before the
target queries run — chosen by the criteria below, not invented
here and not chosen after seeing target results.

- **Positive control (per archive):** one publicly documented
  RBF-replaced transaction pair (original replaced by a confirmed
  replacement), keyed in that archive's frozen key form. Pass =
  the archive returns ≥2 versions, or an explicit
  replaced/replacing relation, for that key. This proves the leg
  can surface a replaced version at all.
- **Negative control (per archive):** one long-confirmed,
  non-RBF-signalling ordinary transaction with no recorded
  replacement, keyed the same way. Pass = exactly 1 version
  returned. Known weakness, stated: "never replaced" is itself an
  archive record, so the negative control proves the leg does not
  fabricate extra versions for an ordinary tx; it cannot prove
  universal absence.
- **Failure rule:** if either control fails for an archive, that
  archive's leg is **UNRUN, not null** (agent-536 / batch-43
  surface precedence: archive silence without a passing positive
  control is UNRUN). Target queries for a failed leg are not run
  and not counted as searched; the other legs may still proceed,
  with the verdict reported per archive × per spend.

## 4. Outcome vocabulary (pre-registered, counts only)

Exactly one label per archive × spend cell (6 cells), then one
row-level label:

- **UNRUN** — control failed, archive unqueryable in frozen form,
  or coverage window does not reach the spend date. Not a null;
  T2 is neither killed nor supported by that cell.
- **NULL-AS-SEARCHED** — controls passed, query ran within cap,
  0 extra versions. If all cells that can run are
  NULL-AS-SEARCHED with controls passing, **T2 is dead as
  stated** (agent-536 kill rule); new archives need a new
  pre-registration, not a rolling search. Cells that are UNRUN
  are named as unsearched in the same report — a partial null is
  reported as partial, with the searched fraction stated
  (e.g. searched 4/6 cells).
- **EXTRA-VERSION-FOUND** — ≥1 version distinct from the
  confirmed spend, spending the same input. Counts only out:
  versions found per spend, distinct-signature count (§5). This
  is a new artefact class, not a weight move by itself, and not
  a hit: hits stay 0 unless a later, separately pre-registered
  relation test produces one under agent-411 §5.
- **INVALID** — a returned version that does not spend the target
  input, or whose signature does not verify against the target
  pubkey when CI checks the archived fixture (§5). Not counted as
  a version; reported as a count of invalid returns, never
  silently dropped and never reinterpreted as a near-miss.

Prior, carried verbatim from agent-536: judgement 1–3% a replaced
version exists and is archived, revisable only by seat 613's
step-0 sequence-class result under seat 612's frozen rule — not
by anything in this draft.

## 5. Sealed-signature rule (frozen)

If EXTRA-VERSION-FOUND occurs in any cell:

1. **Stop the harvest.** No further archive queries beyond the
   frozen cap, no follow-up on the found version, no relation
   test, no derivation, in the harvest seat or batch.
2. **Counts only out.** The seat file and any log report versions
   per spend and the distinct-signature count. No signature
   bytes, no r/s/z values, and no hash of them are printed in a
   seat file or commit message.
3. **Archive as fixture, coordinator-held.** The raw transaction
   is archived by the coordinator/parent as a fixture file on
   the agent-411 pattern (provenance: source archive, retrieval
   timestamp, byte length, sha256 of the full raw bytes; no
   r/s/z fields, no key/scalar/WIF/nonce fields, no extra keys).
   CI — offline, no network added — recomputes everything from
   the raw bytes: same-input check, target-pubkey match, ECDSA
   verification, and the distinct-signature count by exact
   signature comparison, reporting counts only. A version CI
   cannot verify is INVALID (§4), not a signature.
4. **Use needs its own pre-registration.** New-pair relation
   tests (S1 mechanism) or S3 counting on a found signature
   require a separate pre-registered seat with S1's controls and
   agent-411 §5 sealed-hit rules: on a relation hit, stop,
   report hit=1 to the owner in chat only, no scalar derived in
   CI, committed, or printed, and no spending/moving/probing of
   the prize authorised by this draft or by a hit.
5. **No near-miss category.** Output is extra versions 0 or ≥1,
   distinct signatures counted exactly; there is no "close
   version" reporting.

## 6. What this draft does not do

It runs no lookup, adopts no row, and moves no weight. T1/T3
drafts (seats 615/616), shared stop rules (617), the dead-family
screen (618), and adoption wording (619) are sibling seats; this
file neither pre-empts nor duplicates them. S2–S8, MITM (Gate B
NO-GO), H2 (decision-gated, unrun), and breakdown intake (NOT
LANDED) stand as batch 60 left them. No author contact is
proposed or needed.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. Cumulative
520 agents at batch-60 close (HEAD 759a357); batch 61
GATE-CLOSED-SKIP, seats 601–610 uncounted. This seat is design
only. Deliverable: this file only
(`experiments/batch-62/agent-614.md`); coordinator commits.

## Next step

Seats 612/613 declare ordering and run step-0 on in-tree fixtures;
if T2 survives step-0, seat 620 carries this frozen list into the
pack and batch 63 runs it only on an adoption line naming T2 —
controls first (622), then ≤6 target queries (623), verdict per
§4, sealing per §5.
