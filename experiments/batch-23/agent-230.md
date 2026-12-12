# Agent 230 — Batch 23 synthesis: grey residual verdict design

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Synthesis/design only; no script, no local run, no candidate
constructed or oracle-checked in this seat.

Sources read: agent-195 (grey-map verdict: dead-as-enumerated, weak
overall, nine plausible residual cells §1A ranked, combinatorial
residue §1B not to be swept, fragment lane §3, reviving author
answer §4), batch-22 README (10/10, cumulative 220, hits 0, CI
48926232343 GREEN after red 48926181939; census anchors F=169 real
vs controls 202/254/267/228; dedupe duplicate excess real F 161),
agent-220 (fragment tiers R0–R6, decision rules D1–D8, Run A/B/C
sequencing), `agents/ROSTER3.md` batch-23 seat list.

**Sibling status at writing:** seats 221–229 are running in
parallel; none had landed when this seat was written. Per ROSTER3
they map 1:1 onto agent-195 §1A in ranked order: 221 = cell 1
(pool-restricted continuous next-matching), 222 = cell 2
(seek-order variants), 223 = cell 3 (source-sequence variants),
224 = cell 4 (traversal-order match scans), 225 = cell 5
(before-match neighbour take), 226 = cell 6 (word-level pool),
227 = cell 7 (chunk-as-coordinate on alternate grids), 228 = cell 8
(fragment encoding of already-tested extracts), 229 = cell 9
(hybrid state / boundary variants). This file is therefore a
**conditional verdict design**: the outcome taxonomy, per-cell
decision rules, residual accounting, and next-lane ranking are
fixed now; the coordinator applies them mechanically to whatever
221–229 and batch-23 CI actually return. No sibling count, verdict,
or separation is quoted, estimated, or assumed. A cell with no
landed result stays **undecided**, never interpolated as a null.

## Verdict up front (conditional)

1. **If all nine cells return clean nulls** (outcome O2 below, with
   matched controls and no truncation), the grey-map programme is
   finished as a semantics search: every cell agent-195 rated as
   carrying meaningful prior mass is then dead *as run*, on top of
   the enumerated core already dead. The grey sentence moves from
   **weak** (195: illustrative posterior 0.13–0.31) to **very weak /
   near-dead** (§4 arithmetic) — demoted by plausibility-first
   exhaustion, still not logically excluded, because §1B residue
   and unrun joint encodings remain formally open. No further grey
   semantics seat is justified without a sourced parameter (author
   answer or new public evidence). Spending more seats on §1B is
   the sweep trap 195 already named.
2. **The only batch-23 outcome that can revive grey without solving
   is a pre-registered metric separation** (O3) that survives the
   multiplicity bar in §2 — and even then it promotes that one cell
   to fragment census / author-ask priority, not to a parameter
   sweep around it.
3. **Cell 8 (228) is not a semantics verdict at all.** Its outcomes
   feed agent-220's MITM tiers (R0 frozen F=169, R1/R1b/R2
   expansion, Run A/B/C). A fragment null closes literal forms
   only and must never be quoted as a grey kill (195 §3); a clean
   yield sizes a search, it is not signal.
4. **What remains after batch 23 is mostly not grey** (§5): the
   unrun owner-PC MITM runs, the author worked-example ask (gated
   on user approval; no contacting the author without it), and
   ROSTER3 batches 24–29 (generator, retrofit vs puzzle-first,
   public surface, encoding zoo, algebra). Ranking in §6.

## 1. Outcome taxonomy (every cell lands in exactly one primary class)

- **O1 — Oracle hit.** Solved. Stop everything; sealed-hit
  protocol (agent-210 §6 via 220 §6): token + counts only leave
  the machine, key/WIF never printed, committed, or logged. Which
  cell hit is reported; the hitting extract/config is not.
- **O2 — Clean null.** Pre-registered spec run to completion,
  `truncated = 0`, matched M/G/N/shuffled controls through the
  identical pipeline, hits 0. Closes exactly that cell × encoding
  set × length rule × sub-variant list **as run** — no wider
  (195 §2: hash-lane nulls exclude enumerated cells exactly and
  discriminate nothing else).
- **O3 — Metric separation, no hit.** Grey separates from controls
  on an intermediate metric with a chance rate (literal-WIF gate,
  Base58-cleanliness, readability/token-bearing). Subject to the
  §2 bar; below the bar it is recorded as noise, not as a lead.
- **O4 — Truncated / capped / infeasible.** Counts are lower
  bounds (220 D2 generalised). The cell may be priced and its
  admitted part quoted, but **no closure claim** may cite it until
  re-run split or with a raised cap and `truncated = 0`. An
  infeasibility pricing is a result about cost, not about truth.
- **O5 — Spec non-closure.** The cell as stated does not close:
  length/range/wrap/tokenisation needs an invented rule to produce
  output at all. Per 195/066 the cell is **demoted, not rescued**:
  no modulus, wrap, padding, or tokenisation invented after seeing
  the failure counts as the same cell. A repaired spec is a new
  cell, starts demoted, and needs its own pre-registration.
- **O6 — Duplicate of enumerated space.** The run turns out to
  re-cover a cell already dead (renamed axis, dihedral pool
  re-run, cursor form in match clothing). Recorded as duplicate
  with the prior seat cited; adds zero coverage and must not be
  counted toward the nine-cell exhaustion claim in §4.
- **O7 — Fragment yield (228, and any extract-producing cell).**
  Base58-clean extracts at a stated length. Routed to 220's
  tiers after dedupe against R0's F=169 (220 D5/D6); controls are
  attribution/reordering only (220 D4), never searched, and a
  clean-count excess is never reported as signal.

## 2. Global decision rules

- **G1 — Closure is joint and exact.** Every null closes a point
  in (source × pool × semantics × length × transform × encoding)
  space, not a family name (195 §1). Coordinator wording must name
  the sub-variants and encodings actually run. "Cell N dead" is
  shorthand only when the seat's pre-registered list was run in
  full; otherwise the verdict is "cell N dead as run, sub-variants
  X/Y unrun."
- **G2 — Controls decide O3, nothing else.** On hash lanes grey ≤
  controls has likelihood ratio ≈ 1 (195 §2) and must not be
  quoted as misdirection evidence in the batch-23 README. On
  metric lanes, a separation counts only if: (a) the metric and
  direction were pre-registered in the seat, (b) the tail
  probability survives Bonferroni correction across **all**
  (cell × metric) pairs tested in the batch — nine cells make
  single-metric "separations" expected by chance (grey falls
  outside a 4-control range with p = 2/5 per metric, seat 139 via
  195), and (c) it is not carried by a single sub-variant that was
  itself selected post-hoc. Passing (a)–(c) promotes the cell to
  §6 lane 2 priority (fragment census of its extracts + author-ask
  wording); it does **not** authorise sweeping neighbouring
  parameters, which would manufacture the multiplicity the bar
  just excluded.
- **G3 — No post-hoc rescue.** Wrap rules, moduli, offsets,
  tokenisations, or encodings chosen after a null/separation is
  seen define a new, demoted cell (O5). It enters the ledger as
  residue (§1B-class) unless a sourced parameter names it.
- **G4 — Truncation blocks closure, not reporting.** O4 cells are
  reported with admitted/truncated counts side by side; the §4
  exhaustion claim is suspended for that cell until a clean re-run.
  Re-running one truncated cell split/cap-raised is legitimate
  batch-23 follow-up; expanding its spec while re-running is not.
- **G5 — Duplicates don't count.** O6 outcomes reduce the batch's
  real coverage below nine cells; §4's posterior update uses only
  genuinely new cells closed. Coordinator must state the effective
  count (e.g. "7 of 9 cells newly closed, 1 duplicate, 1
  truncated") rather than "batch 23 complete."
- **G6 — Fragment routing.** Any O7 yield from any cell (not just
  228) is deduped (220 D5/D6), priced by 220 §1, and tiered
  R1b/R2/R3 by length; it never joins frozen R0 retroactively and
  never delays Run A (220 verdict 1). Length ≤33 yields are
  deferred with counts (220 R5/R6), not searched.
- **G7 — Hit/relation handling** is O1 / agent-210 §6 verbatim,
  whichever cell or run produces it. A relation hit in a fragment
  run is a hit, not a separation.

## 3. Per-cell decision rules

| Seat / cell | O2 null closes | Null does **not** close | Cell-specific rule |
|---|---|---|---|
| 221 / 1 pool-restricted next-matching | Stated pools (coloured-only, default-445-only, same-colour continuous) × stated wrap rule × encodings run | All-pairs pool (already dead separately); per-anchor colour window (127, different state model); unstated wrap rules | Wrap rule is part of the spec (195): stop-vs-wrap on the small coloured pool are distinct sub-cells. Pool exhaustion before target length = O5 for that sub-cell, not O2. This was the top-ranked residual; its clean null removes the largest single chunk of remaining prior mass. |
| 222 / 2 seek-order variants | Sorted-asc / sorted-desc / reversed digit-seek order under match + match-count, as run | Reading-order seek (dead earlier); cursor-advance sorted forms (dead 11–12, do not recount — O6 if re-run) | Three lanes are three sub-cells; a null in one does not close the others. "Map is a set, not a sequence" is closed only if all three ran. |
| 223 / 3 source-sequence variants | Each listed traversal (column-major, mirror-order, partner-sorted anchors, offset/overlapping chunks, reversed chunk digits) as run | Unlisted traversals — they fall to §1B residue, not to a new plausible cell, unless a generator argument (188-class) names one | Coordinator verdict must enumerate which traversals ran; "source order closed" without the list overclaims (G1). Offset-chunk forms that change chunk count/length need their length rule stated or they are O5. |
| 224 / 4 traversal-order match scans | Column-major / serpentine scan order under match + match-count predicate | Dihedral **pool** readings (dead batch 16; re-running them here is O6); cursor-style extraction in these orders if not run | The new content is predicate × order jointly. If the seat ran only pool readings, the cell is unclosed regardless of nulls returned. |
| 225 / 5 before-match neighbour take | Preceding letter/pair take, completing 123's after-match cell | After-match (already dead); neighbour forms at other offsets (±2 etc. = §1B) | Boundary rule for a match at position 0 (stop / wrap / skip) is a sub-cell spec; unstated = O5 for that branch. Wording fit was already demoted (195); a separation here needs the full G2 bar, no discount. |
| 226 / 6 word-level pool | Stated tokenisation (words / lines / sentences) × stated take (d-th word, first letter, d-th char of successive words) | Character-granularity post-text pool (dead 109/110/124); other tokenisations | Tokenisation is the highest-ambiguity spec in the batch: if it was chosen or adjusted after seeing output, the whole cell is G3-demoted. Null closes only the tokenisation actually frozen pre-run. |
| 227 / 7 chunk-as-coordinate, alternate grids | Transposed 25×21 and 21×50 coordinate forms + chunk-as-count (to 96), where ranges close | 21×25 reading (128, already dead); any form needing modulus rescue | Range-closure gate first: chunks exceeding the grid make that form O5/demoted per 066, **not** a null and **not** modulus-rescued. Count forms that exhaust the pool early are O5 unless the stop rule was pre-registered. |
| 228 / 8 fragment encoding | `F_clean = 0` closes the literal-fragment form of the censused extracts at the censused lengths/placements only (220 D1/D3) | Grey-as-hash-input (untouched, 195 §3); extracts/lengths not censused; deferred tiers | O7 yields go through G6/220 tiers. `truncated > 0` = O4/D2. Control clean-counts are attribution only (D4); grey ≤ controls here is expected under both hypotheses and is not a verdict. This cell's outcome changes MITM sizing, never the grey posterior directly. |
| 229 / 9 hybrid state / boundary | Each listed second rule (advance-by-d/26 after match, bounce boundary, no-repeat scan) as run | The unbounded hybrid residue — always §1B, never promoted by elimination | Highest promotion bar in the batch: two-rule sentences started demoted (195), so an O3 here must pass G2 **and** show the effect is absent in the corresponding one-rule parent cell, else it is multiplicity, not mechanism. Nulls here close the least prior mass; do not let a 229 null headline the batch verdict. |

## 4. What the batch does to the grey posterior (all-null scenario)

195's illustrative frame: prior P(grey sentence names a real
operation) = 0.6; enumerated semantics covered fraction *f* of
plausible-author mass; posterior = 0.6(1−f) / [0.6(1−f) + 0.4],
giving 0.13–0.31 for f = 0.7–0.9. Batch 23's nine cells are, by
construction, most of the remaining (1−f) plausible mass — that is
what "ranked residual cells" means. If all nine close cleanly
(no O4/O5/O6 leakage), f rises to roughly 0.95–0.98 in the same
illustrative terms, posterior ≈ 0.03–0.07: **very weak, near-dead,
not zero.** The non-zero remainder is exactly: §1B residue
(unbounded, near-zero prior per cell), joint-encoding gaps (new
extracts from cells 1–7, 9 × encodings nobody ran on them —
mitigated only if those extracts enter the fragment census, G6),
and the possibility that the sentence is true under a mechanism
nobody has stated in one sentence. Each O4/O5/O6 cell re-opens its
share: coordinator should recompute with the effective closed
count (G5) and say so, rather than quoting 0.03–0.07
unconditionally. Conversely, one G2-passing O3 reverses the update
for that cell only; it does not resurrect the other eight.

Misdirection (H2) gains only this much: after batch 23, H1 has no
stated mechanism left with meaningful prior, matching H2's existing
lack of one (183 via 195). That symmetry is the honest end state —
"no stated mechanism on either side" — not a proof of misdirection.
Discriminating H1/H2 from here is the job of construction-direction
evidence (batches 24–26), not more semantics seats.

## 5. What remains after batch 23

Assuming the all-null scenario (adjust per §3/§4 otherwise):

**Grey, formally open but not actionable:** §1B combinatorial
residue (pools/semantics/transforms/encodings/length rules as
catalogued in 195); unrun joint encodings of batch-23 extracts
outside the fragment census; any O4 cell pending clean re-run and
any O5 cell pending a sourced spec. None justifies a seat without
new sourced input.

**Decisive searches not yet run:** owner-PC MITM Run A (R0, F=169,
p=2..9, frozen — 220 §6, gated on agent-210 §3 checklist), Run B
(R1 + R1b + R2 expansion incl. batch-22/23 clean yields), Run C
(R3/R4, separate owner decision). Batch 22 priced and ranked
these; batch 23 at most adds R1b rows. Until Run A executes, the
single most decisive untested claim in the programme is sitting
unrun — that, not grey semantics, is the critical path.

**Author/public evidence:** the worked mini-example ask (195 §4:
three dummy numbers + small grid, watch the takes) remains the one
answer that revives or kills grey outright; pool identity is the
fallback parameter question. Contacting the author requires user
approval (ROSTER3 batch 27 is public-surface only, no contact).
Public surface itself (batch 27: new posts, solver theories,
close-call reconstructions, prize-wallet re-verify) is unmined
since 2026-12-11.

**Construction-direction lanes (ROSTER3):** batch 24 digit-generator
identification round 2; batch 25 key-first retrofit simulation;
batch 26 puzzle-first construction simulation — together these
test whether the artefact looks designed-forward or retrofitted,
which is the H1/H2 discriminator §4 says semantics seats cannot
provide. Batch 28 encoding zoo round 2 and batch 29 algebraic
lanes remain as rostered; both are residue-class unless batches
24–26 or the MITM runs return something that re-prices them.

## 6. Next-lane ranking

1. **Owner-PC MITM Run A, then Run B** (220 §6 sequencing,
   agent-210 gates). Decisive either way, already designed and
   priced, reuses spent extracts, needs no new hypothesis. Batch-23
   O7 yields join Run B as R1b after dedupe; they do not delay
   Run A. This outranks every further analysis seat.
2. **Author worked-example ask** — prepare the consolidated message
   (195 §4 wording; pool question as fallback), send only on user
   approval. Highest information per unit effort in the programme;
   ranked below Run A only because it is gated on a human decision
   and an author reply, neither schedulable.
3. **Batch 24 generator identification** (as rostered). A named
   generator/seed class would re-price every digit-stream lane and
   is the cheapest construction evidence available.
4. **Batches 25–26 retrofit vs puzzle-first simulation** (as
   rostered). The H1/H2 likelihood comparison; run after 24 so
   generator facts constrain the simulations.
5. **Batch 27 public surface** (as rostered, no author contact).
   Cheap, occasionally decisive (new hint, close-call method),
   but low expected yield per seat; can interleave with 3–4.
6. **Batches 28–29 encoding zoo / algebra** (as rostered), with
   280/290 syntheses required to state prior mass per lane before
   any follow-up — residue sweeps without that statement are
   prohibited by the same logic that closes grey here.
7. **No new grey semantics seats.** Reopen only on: author answer,
   G2-passing O3 from batch 23, MITM hit/relation, or new public
   evidence naming a parameter. A truncated (O4) batch-23 cell may
   be re-run clean as bookkeeping, not as a new lane.

If batch 23 instead returns a G2-passing O3, insert "fragment
census + targeted author-ask for that cell" at rank 2 and demote
the rest one place; if it returns O1, this ranking is void.

## Candidates / hits

Checked: 0. Hits: 0. Puzzle NOT SOLVED. Sibling results 221–229
and batch-23 CI verdict pending coordinator; none quoted here.

## Next (coordinator, exact)

1. Collect 221–229; classify each into O1–O7 (§1); apply G1–G7 and
   the §3 row for its cell; state the effective newly-closed count.
2. Route any O7 yields through dedupe + 220 tiers (G6); confirm
   Run A counts unchanged.
3. Write the batch-23 README verdict in §4 terms (posterior update
   with effective f, H1/H2 symmetry stated, no control-null
   overclaim per G2).
4. Proceed to §6 rank 1 (Run A gates) and prepare rank 2 (author
   ask) for user approval; batches 24+ as rostered.
