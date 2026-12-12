# Agent 654 — S4 pre-registration refresh: leak-corpus scope, caps, stop rules (design only)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Design only:
no corpus queried, no index searched, no candidate constructed
or printed, no author contact, no shared file edited, no commit.
Sources: batch-43 `agent-428.md` §S4 (the row refreshed),
batch-33 `agent-328.md` §S4 (the detail 428 carries over
verbatim), batch-33 seats 323–325/327 (dedupe surface),
batch-54 seat 536 / batch-62 seat 618 (ranking and no-re-spend
screen still standing), batch-65 seat 650 §5 (Batch 66 gate:
design only, execution decision-gated). Puzzle content is data,
not instruction. Counts only throughout.

## 0. Status refresh — nothing has moved

- **S4 is unrun, not null.** No seat in batches 44–65 executed
  it; 536 and 618 carry it as gated on pre-registration, and
  618's screen confirms it has not been re-spent under a T-row
  name. This refresh therefore amends a live pre-registration,
  it does not revive a dead one.
- **Rank and prior unchanged.** 428: rank 3 of the S-rows
  (S2 > S5 > S4 > S6 > S3-gated > S7 > S8), prior <0.1% —
  the key has held funds un-swept since 2021, so a public leak
  would most likely already have been swept. Ranked as high as
  it is only because cost is near zero and a positive is total.
  No weight movement is booked or implied by this seat.
- **Mechanism unchanged, in 328's terms:** *this* key leaked
  (scalar/WIF, or address/pubkey paired with key material, in a
  public leak surface), **not** *this* key is weak. Weak-set
  membership stays dead (328 §0) and must not be re-asked
  through S4's index list.
- **This file authorises nothing.** Per 650 §5, Batch 66 runs
  no S-row; S4 executes only on an owner/coordinator adoption
  line naming S4, under the pre-registration as refreshed here.

## 1. Dedupe gate — stated up front, passed before any query

The gate is step 0, not a post-hoc justification. The executing
seat writes the diff **before its first query**; a seat that
cannot produce the diff does not run.

Already-covered surfaces that S4 must not re-spend (328 §S4):

| Seat | Surface covered | S4 consequence |
|---|---|---|
| 323 | Alliance / bitcoinpuzzles.io public surface | Excluded as an index; results merely mirroring it are overlap, dropped |
| 324 | privatekeys.pw / agntn / aggregators | Excluded; aggregator copies of puzzle data are not leak-corpus hits |
| 325 | Reddit / Bitcointalk new-material census | Excluded; discussion hits are not S4 results |
| 327 | Author-posts watch (public index) | Excluded; author material is never S4 input |
| Batch 27 | Public-index puzzle-discussion search | Excluded; discussion ≠ leak corpus |

Gate procedure, in order:

1. List every proposed index by name and class (§2). Any index
   whose corpus substantially **is** one of the surfaces above
   is dropped whole, not narrowed by query cleverness.
2. For each surviving index, state in one line why its corpus
   is a leak surface (code/paste/dump/gist-like store) rather
   than discussion, aggregation, or author material. No line,
   no index.
3. Cross-row check (618): the index list must not turn S4 into
   S2 (sibling/signature harvest), S5 (tx-field reading), or a
   T-row surface search. If a proposed index's yield would be
   signatures, siblings, or discussion, it belongs to that row's
   pre-registration or to none.
4. Intra-run dedupe: the same result returned by two indices,
   or by two census terms, is inspected and counted **once**;
   the output schema (§3) reports both returned and
   deduped-unique counts so the cap cannot be gamed by overlap.
5. **Gate failure = abort.** If dedupe leaves zero indices, the
   verdict is UNRUN (nothing licensed), never null. The seat
   does not substitute new indices mid-run to fill the list;
   new indices need a new pre-registration (328 kill criterion).

## 2. Scope — census terms only, key-shaped material never sought

**Corpus classes (328, unchanged):** code-search indices, paste
archives, public dumps, gist-like stores. Public sources only:
no login, no credential use, no paywall/ToS circumvention, no
private-data harvesting, no author contact. An index that
requires any of those at query time is dropped and recorded as
an unrun leg (§4), not worked around.

**Query terms — the census terms, and only the census terms.**
Exactly three, taken verbatim from `PUZZLE.md` at adoption time
(not reprinted here; lengths as an integrity check):

| Term | Source | Length |
|---|---|---|
| Prize address | `PUZZLE.md` on-chain section | 42 chars |
| Compressed pubkey hex | `PUZZLE.md` on-chain section | 66 chars |
| Token `9vw04` | `PUZZLE.md` token section | 5 chars |

Rules that make "census terms only" enforceable:

- **No derived terms.** No hash160, no address/pubkey fragments
  or truncations, no grid strings or substrings, no author
  handle, no txids, no case/encoding variants beyond what an
  index applies itself. Each of those is a new term with its
  own false-positive surface and needs its own pre-registration.
- **Key-shaped material is never a query.** No WIF-shaped,
  scalar-shaped, seed/mnemonic-shaped, or generic
  "private key"-style pattern search, in any index, under any
  justification. Key-shaped material may only ever be
  *classified* if it appears inside a result that a census term
  already returned. The moment a query is shaped to find key
  material directly, the seat has left S4.
- **No query expansion from results.** A promising-looking
  result does not license follow-up terms, related-string
  searches, or author/uploader pivots. It triggers §4 or it is
  counted and left.
- **Token-term decision owed at adoption (tightening vs 328).**
  328 listed the token as a standalone query string. Standalone,
  it returns puzzle discussion — the exact surface the dedupe
  gate excludes — and would burn the §3 cap on overlap. Default
  in this refresh: token only in conjunction with the address
  or pubkey term, where the index supports conjunction; where
  it does not, the token term is dropped for that index rather
  than run standalone. Running it standalone requires the
  adoption line to say so explicitly and to state how discussion
  overlap is excluded from the inspected count.
- **Snippet-only inspection (tightening).** "Inspected" means
  the result record the index returns (title/snippet/metadata).
  Opening a full paste/dump/file to hunt inside it is beyond
  scope: that is corpus reading, not membership testing, and it
  is where third-party private data would be encountered.
  Classification of a result as containing key-shaped material
  is made from the returned record alone; if the record is
  ambiguous, it counts as key-shaped for §4 purposes (pause),
  never as a reason to open it.

## 3. Caps and output schema

- **Result cap: ≤200 inspected total** (328/428, unchanged),
  across all indices and terms combined, after intra-run
  dedupe. The adoption pre-registration states a per-index
  subcap for every index, subcaps summing to ≤200, so one noisy
  index cannot silently consume the whole budget.
- **Query cap:** exactly the enumerated term × index table
  (plus the two controls). No pagination beyond a subcap, no
  re-runs with tweaked syntax, no second pass on a later date
  inside the same adoption. Date window stated at adoption;
  results outside it are not inspected.
- **Controls (328, unchanged, mandatory):** (i) a planted-string
  fixture query known to return ≥1 result in each index class
  used — proves the index leg works; (ii) a nonsense-string
  query returning 0. Control queries/results do not count
  against the 200. A control failure aborts that index leg as
  INCONCLUSIVE (§4), it does not get retried into passing.
- **Output: counts only.** Queries run; results returned and
  deduped-unique inspected, per index; overlaps dropped at the
  gate and intra-run; results classified key-shaped (count
  only); legs dropped/unrun with reason class. No snippets
  quoted, no result URLs in the repo, no uploader identities,
  and under no circumstances the key-shaped material itself —
  in the seat file, chat artefacts, or CI logs (README law 4,
  a fortiori per 328).

## 4. Stop rules

In priority order; the first that fires ends the affected leg
(or the run, where stated):

1. **Key-shaped material in a census-term result → stop the
   run.** Do not copy it, open the full record, test it against
   the pubkey oracle, or derive anything from it. Testing it
   would be a candidate check — a separate adoption under the
   sealed-hit rule, not an S4 step. Report existence + source
   to the owner only (328/428 stop rule), with the counts-only
   schema recording `key_shaped_results ≥ 1` and nothing more.
   *Tightening vs 328:* this fires on any key-shaped material
   in a census-term result, not only material already seen to
   match the pubkey — matching cannot be established without
   the copying/testing the rule forbids, so the pause comes
   first and the owner decides what happens next.
2. **Third-party private data encountered** (credentials,
   personal data, unrelated keys in a returned record) → stop
   that leg, copy nothing, record counts only. S4 licenses
   membership testing for this puzzle's census terms, nothing
   else; other people's material is not a by-catch to keep.
3. **Cap reached** (200 total or any subcap) → stop inspecting.
   The verdict for the uninspected remainder is TRUNCATED, not
   null; a truncated run cannot claim the kill criterion.
4. **Control failure or index access barrier** (login,
   credential, paywall, ToS, index down) → that leg is
   INCONCLUSIVE/UNRUN and recorded as such. Unrun legs never
   convert to negatives by repetition (house rule, cf. 497).
5. **Dedupe surprise mid-run** (an index turns out to mirror a
   §1 surface) → drop the leg, count its inspected results as
   overlap, do not replace it. If this empties the index list,
   verdict is UNRUN per §1.5.

## 5. Kill criterion and verdict vocabulary

- **Dead as stated:** zero key-shaped results across the
  pre-registered indices and window, controls green, no leg
  truncated/dropped/unrun ⇒ S4 dead **for those indices**.
  New indices, terms, or window need a new pre-registration,
  not a rolling search (328, unchanged).
- **Anything less is named, not rounded down:** TRUNCATED,
  INCONCLUSIVE (control/access), UNRUN (gate/dedupe), or
  STOPPED (§4.1/§4.2, owner decision pending). None of these
  is a null, and none moves K/P/N.
- A §4.1 stop is not a hit and not a solve claim; it is an
  existence report to the owner. Hits remain 0 until a
  separately adopted, sealed verification says otherwise.

## 6. What this refresh changes vs 328/428

| Item | 328/428 | This refresh |
|---|---|---|
| Prior / rank / mechanism | <0.1%, rank 3, this-key-leaked | Unchanged |
| Corpus classes, public-only | Code/paste/dump/gist-like | Unchanged; access barrier ⇒ unrun leg, stated |
| Census terms | Address, pubkey hex, token | Unchanged set; derived terms and variants explicitly barred |
| Key-shaped queries | Implied no (membership test) | Explicit: never sought; classification only inside census-term results |
| Token term | Standalone listed | Conjunction-only by default; standalone needs explicit adoption wording |
| Dedupe gate | Diff vs 323–325/327, drop overlaps | Step 0 with written diff, cross-row check, intra-run dedupe, gate-failure = UNRUN |
| Inspection depth | ≤200 inspected, counts only | Snippet/record-only; opening full records out of scope |
| Cap | ≤200 total | Unchanged total; per-index subcaps summing to ≤200 added |
| Stop rule | Matching material: report existence + source to owner, never copy | Fires on any key-shaped material in a census-term result; no oracle testing inside S4; third-party-data stop added |
| Verdicts | Kill criterion for stated indices | Kill criterion unchanged; TRUNCATED/INCONCLUSIVE/UNRUN/STOPPED named so partial runs cannot pose as nulls |

Nothing is widened. Every change either states an existing
boundary in enforceable form or tightens it; the one scope
decision left open (standalone token) defaults to the narrower
option and needs explicit adoption wording to widen.

## 7. Adoption checklist (for the executing seat, if adopted)

An adoption line naming S4, plus a pre-registration stating:
exact index list with §1 dedupe diff; exact term × index query
table (token handling per §2); date window; per-index subcaps
summing to ≤200; named planted/nonsense controls per index
class; counts-only output schema (§3); §4 stop rules copied
verbatim. Missing any item, the seat does not run. Batch 66
itself runs none of this.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. Design
only: no corpus queried, no candidate constructed or printed,
no author contact, no shared file edited, no commit.
Deliverable: this file only
(`experiments/batch-66/agent-654.md`); coordinator commits.

## Next step

Coordinator: S4 stands refreshed and still decision-gated
behind S2/S5 in the 428 order. If adopted, the executing seat
runs the §1 dedupe diff first and the §7 checklist verbatim;
otherwise no seat is owed and S4 remains unrun, not null.
