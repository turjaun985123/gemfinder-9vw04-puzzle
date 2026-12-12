# Agent 347 — BSGS vs "just your Brian" reconciliation (Batch 35)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Analysis only; no
local runs, no author contact, no shared-file edit, no commit.
Sources: `HINTS.md`, `agents/ROSTER4.md` (Batch 35), batch-29
README + seats 283/284 (algebra conditional-only, no interval).

## The contradiction, dated

Four author statements must be reconciled, not cherry-picked:

| Date | Statement |
|---|---|
| 2025-01-06 | Daniel Shanks meme: "THE FACE YOU MAKE WHEN PPL OVERLOOK THE OBVIOUS" |
| 2025-01-09 | "Nope just your Brian and everything in the post" (no software needed) |
| 2025-01-13 | Shanks / 'baby step giant step' "trust me that's very important here" |
| 2026-02-13 | "The Bitcoin is still there. All the clues are too. Grind" |
| 2026-11-24 | "a little bit of understanding with math would be helpful (ai can do it if you couldn't) but the main thing is utility of the repeated hints '🌈'" |

Key observation: "Brian" (Jan 9) sits *between* the Shanks meme
(Jan 6) and "very important" (Jan 13). The author saw no
contradiction within the same week, so at least one of the two
claims is non-literal in the author's own mind. "Grind" (2026) and
"ai can do it" (2026-11) later concede computation the Jan-2025
"Brian" claim denies. Any reconciliation must price all five.

## The arithmetic every class must pay

Batch 29 fixed the numbers; this seat re-derives nothing:

- BSGS/kangaroo needs a set `S` with width ≤ 2^90 (pre-registered
  ceiling; refuse > 2^110) **and** a containment argument `k ∈ S`
  (283). Feasibility at 2^100 already requires ≥ 156 bits of
  narrowing from the 256-bit scalar (284).
- Token lane (`9vw04` twice, repaired reading): residual 2^207.3,
  **117.3 bits short** of the ceiling, containment unproven and the
  literal reading impossible in Base58 (283).
- Metadata lane (dates/amounts/dimensions): < 70 bits even under
  generous fiction, **> 86 bits short**, and entails no bound (284).
- Fragment lane: an L=36 known fragment is a *rectangle* of measure
  2^45.113, +7.401 bits for the frozen F=169 union tax — width
  feasible, searchable by MITM, **not a BSGS interval**; its gap is
  containment ("is one of the 169 fragments correct"), and grey/
  encoding extractions never beat controls (283).
- No interval, bound, step size, or range has ever been stated;
  "No reduced key range has been published" (283/284).

So width is cheap and containment is the entire debt. Each class
below is scored on: implied interval/containment, bit shortfall,
prior (judgement, labelled), falsifier (public-record observable
only).

## The four author-plausible computation classes

Partition by three questions: does a scalar interval exist? are
tools intended? is the author's belief about the search size
accurate? The classes are exhaustive over those answers that keep
the author sincere; deliberate deception is out of scope (no
evidence, and it would make every hint LR=1).

### C1 — Author believes the search is small (belief inaccurate)

The author thinks the post leaves only a small unknown — a few
characters to fill in — and names BSGS as the generic "crack the
rest" step, possibly believing BSGS works on any pubkey or that
unknown characters *are* an interval. "Brian" is sincere: in his
model, a human who spots the extraction finishes by hand or with
trivial effort.

- **Implied interval/containment:** none in scalar space. The
  author's mental set is character-shaped (fragment + unknown
  chars), i.e. the 283 rectangle mislabelled as a BSGS interval.
  Containment exists only in the author's belief, which is exactly
  what 340 seats of nulls have failed to cash.
- **Bit shortfall:** if the author imagines ≤ 15 unknown WIF chars
  (58^15 ≈ 2^87.9, enumerable), he believes the shortfall is ~0.
  Measured reality: token lane 117.3 bits short; the only
  width-feasible set (L=36 rectangle, 2^52.5 after F-tax) has
  unevidenced containment. The gap between believed and evidenced
  narrowing is therefore ≥ 117 bits on the token reading.
- **Prior: 0.15** (judgement). Fits "100% possible", "small thing
  everybody has overlooked", and a first-puzzle author overclaiming
  (cf. literal `9vw04` in a Base58 WIF — already one proven
  author-model error). Weakened by "Grind"/"ai can do it": an
  author who believed it hand-solvable does not later prescribe
  grinding.
- **Falsifier:** a parameter-bearing author statement (range,
  bound, step, unknown-char count) that matches a real structure —
  that moves mass to C4/C3. Conversely, continued theme-only hints
  with rising compute language ("Grind", rainbow-table utility)
  drain C1 toward C3.

### C2 — Metaphor only (Shanks = "overlooked obvious")

The meme is the message: its caption is "PPL OVERLOOK THE
OBVIOUS", pairing with "the small thing everybody has overlooked"
(Jan 5) and "not taking things at face value" (2026-11-21).
"Baby step giant step" is a pun on small overlooked thing → big
payoff; "very important" grades the *pointer*, not an algorithm.
"Brian" is then literally true at the clue level.

- **Implied interval/containment:** none, and none intended.
  Containment claim is thematic ("everything in the post"), LR=1
  for any specific set (283 §certificate item 3).
- **Bit shortfall:** the full amount. This class supplies 0 of the
  ≥ 156 narrowing bits; it neither needs nor offers an interval,
  so BSGS is simply not part of the intended solve. Shortfall is
  not a debt here — it is a prediction that no interval will ever
  be evidenced from the Shanks hints.
- **Prior: 0.35** (judgement). The Jan-6 artefact is a meme image,
  not a parameter; the Jan-13 gloss repeats the name, still with no
  numbers. Weakened by repetition-with-emphasis ("very important",
  rainbow-table diagrams 2026-12-08): pure metaphor usually does
  not keep acquiring algorithmic furniture.
- **Falsifier:** any author statement attaching a number to Shanks
  (range width, step count, "search between X and Y"), or a
  control-beating extraction whose residual is genuinely
  interval-shaped. Either kills C2 outright.

### C3 — Tools expected despite "Brian" (Brian = clue phase only)

"Just your Brian" scopes to *finding* the clues; computation after
extraction is expected and was always expected. BSGS is the
author's (loose) name for meet-in-the-middle algebra over the
structured residual — the fragment rectangle — and rainbow tables
are the lookup half of the same idea. This is seat 283's closing
reading: "Shanks remains pointer-only… pointing at that fragment
algebra" (284 likewise).

- **Implied interval/containment:** no scalar interval; containment
  = "one of the extracted fragments is correct at its placement",
  the frozen F=169 question. The set is a rectangle (measure
  2^45.113 at L=36, 2^52.5 after the union tax), MITM-searchable,
  not BSGS-searchable as an interval.
- **Bit shortfall:** width shortfall ≈ 0 conditional on a correct
  fragment (2^52.5 ≪ 2^90 ceiling); the entire debt is containment
  evidence, currently negative-leaning (grey never beat controls,
  batches 22/23/28). Priced honestly: this class needs one
  control-beating extraction, not more bits.
- **Prior: 0.40** (judgement, highest). It is the only class that
  makes all five dated statements true at once: Brian for clues
  (Jan 9), Shanks/rainbow as computation pointers (Jan 13,
  2026-12), "Grind" (2026-02), "math… ai can do it" (2026-11).
  The author's own later words supply the tools his earlier words
  seemed to deny.
- **Falsifier:** an author statement that no computation/lookup is
  needed at any stage (re-asserting literal Brian over the whole
  solve), or a solve-path disclosure showing a pure hand derivation
  with no search step. A control-beating fragment would not falsify
  C3 — it would confirm it.

### C4 — A real interval exists in the author's mind (unpublished)

The author generated or chose `k` inside a reduced range (small
scalar, bounded seed, timestamp-like value) and BSGS is literal.
"Brian" is then false, modest, or means "Brian finds the range
clue". "Grind" fits perfectly.

- **Implied interval/containment:** a true interval `[a, a+W)`,
  containment certain *if* the class holds — but `a` and `W` are
  entirely unspecified in the public record. An unspecified
  interval is not a search plan: a guessed width-2^90 interval
  covers a fraction 2^-166 of the keyspace, so guessing is
  indistinguishable from not searching.
- **Bit shortfall:** total. Evidenced narrowing toward any interval
  is 0 bits; ≥ 156 bits must come from a statement that has never
  been made. Batch 29 priced the only candidate sources: metadata
  > 86 bits short even as fiction (284), token 117.3 bits short
  with containment unproven (283). C4 therefore requires the author
  to be withholding the one parameter that makes his own "very
  important" hint usable.
- **Prior: 0.10** (judgement, lowest). Against it: the wallet was
  funded 2021-01-05, years before the puzzle (284) — a reduced-range
  key guarding a pre-existing funded wallet is a strange design;
  all other hint furniture (token, mask, grey map, rainbow) is
  character/lookup-shaped, not scalar-shaped; and "everything in
  the post" leaves nowhere for a range to hide that 340 seats
  missed. For it: "Grind" and the sheer emphasis on Shanks.
- **Falsifier:** none available from the public record — and that
  is the pricing point. C4 as stated is unfalsifiable without the
  withheld parameter, so it earns no search budget. It is revived
  only by a parameter-bearing author statement (range/bound/step)
  or a control-beating extraction that is interval-shaped; a null
  on any guessed interval falsifies only that guess, never C4.

## Reconciliation verdict

Priors (judgement, sum 1.00): **C3 0.40, C2 0.35, C1 0.15,
C4 0.10.** The contradiction dissolves once "Brian" is read as
clue-phase and Shanks/rainbow/"Grind" as compute-phase (C3), or
Shanks as pure metaphor (C2); together those hold 0.75 and both
predict **no BSGS interval exists to run**. The two classes that
would license an interval search (C1's believed-small search, C4's
withheld range) hold 0.25 combined and, crucially, neither
supplies the interval itself: C1's set is character-shaped with
≥ 117 bits of believed-vs-evidenced gap, C4's is unspecified and
unfalsifiable. In every class, the binding constraint is the one
batch 29 located: containment, not width.

**No BSGS run is licensed by any class.** The gate remains seat
283's five-field containment certificate: closed-form set, width
≤ 2^90 after the log2 F tax, containment citing an author
statement or control-beating extraction (theme hints are LR=1),
matched control null, failure reading fixed in advance. Nothing in
the Shanks/"Brian"/"Grind" record fills field (3).

## Next

1. Seat 350 synthesis: carry priors C3 0.40 / C2 0.35 / C1 0.15 /
   C4 0.10 as judgement-labelled; route fragment-yield work under
   C3 (containment evidence), not interval search.
2. Revival conditions only: a parameter-bearing author statement
   (moves mass to C4, reopens the certificate) or a pre-registered
   control-beating extraction (confirms C3's rectangle). Theme
   repetition, closeness claims, and narrower paper widths change
   no prior here.
3. No owner-PC interval scan, no kangaroo/BSGS budget, under any
   current class weighting.
