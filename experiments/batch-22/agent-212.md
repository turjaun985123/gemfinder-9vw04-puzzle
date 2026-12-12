# Agent 212 — Census: M/G/N/shuffled control extracts, lengths 29–40 (mandatory controls for seat 211)

**Status: NOT SOLVED. Candidates oracle-checked: 0. Hits: 0**
(no oracle contact in this seat; census objects are counted
separately by the script). Script: `tools/ci/check_212_census.py`,
cap 20,000 distinct census objects, counts only, no string printed,
not run locally — CI is the judge, coordinator wires it. Sources
read: `agents/ROSTER3.md` (batch-22 seat list), agent 211 +
`tools/ci/check_211_census.py` (the families this seat matches),
agent 196 + `tools/ci/check_196_synth.py` (capture method, control
definitions; census outcome at length 36: controls equal or higher
than real, pre-registered as not signal), batch-20 README.

## Hypothesis

Seat 211 censuses grey extracts at every length 29–40 and recounts
`F_clean` (distinct Base58-clean count). A grey `F_clean` means
nothing without the same families run on controls: Base58-cleanliness
is a charset gate with a substantial pass rate on letter/digit
extracts, so clean passers are expected in bulk at every length
(seat 196 measured exactly that at length 36: real tier-1+2
`F = 66/746`, controls M80 G114 N99 shuffled73 — equal or higher).
Seat 211 captures controls too, but its cap admission runs tier A
before B and real before controls, so under a binding 20,000 cap
the controls — shuffled last, tier B last — can be starved or
truncated away (agent 211 states this itself). This seat is the
dedicated control census the roster mandates: identical families,
the whole cap serving the four controls, `F_clean` per control per
length 29–40, so seat 211's grey counts can be read as rates
against a same-length, same-tier, same-family control distribution
rather than as raw numbers. Lengths start at 29 because a ≥29-char
true fragment is the minimal sufficient information that makes the
MITM finisher decisive (agent 197, via batch-20 README); lengths
above 36 price the longer-fragment frontier (seats 216/218).

**Pre-registered reading, fixed before any count exists:**

- `F_clean > 0` in every control × length cell (combined A+B) is
  the expected outcome and is **not signal** for or against any
  source. It only confirms the charset gate passes at background
  rate.
- The comparison that matters is **clean rate at matched length,
  tier and scope** (grey from seat 211 vs the four control rates
  here), not raw `F_clean`, especially where either census
  truncates at its cap — the two seats admit under different orders
  by design, so denominators will differ. Grey inside or below the
  control range = no separation, the seat-196 outcome repeated
  across lengths. Grey rate materially above all four controls at
  several lengths would be the first charset-level separation in
  the programme and would need a family-mix audit (group/transform/
  take composition) before any interpretation — it still would not
  be a solve or evidence a fragment is true; only the MITM search
  decides that.
- Clean rate should broadly decline as length grows 29→40 within a
  fixed family mix (each added character is another charset gate),
  but distinct-count `F_clean` need not be monotone in length:
  several clean length-(L+1) prefixes can share one clean length-L
  prefix. Nested prefixes of one extract are not independent
  evidence at any length.
- A control cell with `F_clean = 0` (combined A+B, non-trivial
  denominator) while grey has passers at the same length would be
  surprising given seat 196 and should be treated as a capture or
  admission artifact to audit, not as separation.

## Method

Families and tiers match seat 211 **exactly as declared** in
`check_211_census.py` — matching means matching its inclusions as
well as its exclusions:

- **Groups:** cross (seats 101–120, batches 11–12 cursor
  cross-product), scan (seats 121–129, batch-13 scan/selection
  semantics), mask (seats 131–136 and 139, batch-14 mask
  frames/middles). Excluded, as in 211 and printed in the output:
  mirror seats 151–159 (seat 214's partition), post-text /
  token-frame extracts (seat 215), pre-harness seats
  074/075/092/093. No new semantics are invented.
- **Capture:** each declaring seat script's own `main()` runs with
  its harness class replaced by a capture stub with the same
  interface surface as seat 211's stub (seat-196 method), so the
  declared configs, transforms, mirrors, lanes and control-source
  constructions generate the strings; nothing is oracle-checked.
  The real/grey source is captured only to assert every declaring
  seat offers it (the family match); it is **not** censused and no
  grey count is printed — grey is seat 211's seat. Unknown family
  names, if any seat offers them, are counted and printed, never
  silently dropped. Scalar offers are counted and ignored.
- **Controls, separate, never merged:** `control_M`, `control_G`,
  `control_N` (those letters' digit sequences/anchors) and
  `control_shuffled` (grey digits shuffled on O anchors, seed as
  declared by each seat), exactly as the declaring seats and
  seat 211 define them.
- **Tier A, exact:** strings offered at length 29–40 exactly as
  offered, deduped per group/control/length. Declared lengths
  concentrate at 32/36/40, so other lengths may be empty in this
  tier; that emptiness prints, it is not filled in.
- **Tier B, prefix:** length-L prefixes (29 ≤ L ≤ 40, L < len) of
  distinct captured strings of length 36–64 — seat 211's
  nested-prefix reading of the declared semantics. Tiling a
  20-char extract up to 29–40 is not generalised; it enters only
  where a seat itself offered the tiled length.
- **No E2 exclusion:** unlike seat 196, literal-token mask frames
  are not excluded, because seat 211 does not exclude them. The
  literal token contains `0`, never Base58, so such frames can
  never be clean and dilute rates identically in grey and
  controls; excluding them here would unmatch the families.
- **Cap and admission:** 20,000 distinct census objects total
  (tier, control, length, string) across the four controls.
  Admission is balanced round-robin across the 96 tier × control ×
  length cells — one next distinct object per cell per round, cells
  in tier-then-control-then-length order, objects in first-seen
  generation order — so if the cap binds, no control, tier or
  length is starved and clean rates remain comparable across cells
  and against seat 211. This deliberately differs from 211's
  real-first admission; that difference is the point of a dedicated
  control seat, and it is why rates, not raw counts, are the
  comparison. `distinct_generated`, `distinct_censused` and
  `truncated` print per cell.
- **Output:** counts only throughout — per tier × group × control ×
  length rows (non-empty), headline `F_clean` and `clean_rate` per
  tier × control × length for all lengths 29–40, combined A+B per
  control × length, offer counts, and totals with
  `oracle_checked=0 hits=0`. No candidate string appears in output,
  logs or assertion messages.

## Evidence

No counts exist yet: the script has not run (CI is the judge), so
this seat claims no measured `F_clean` value. What is already in
evidence and bounds the reading:

- Seat 196 / batch-20 CI (run `48837408523`, GREEN): at length 36,
  controls equal or higher than real in both scopes (tier-1+2
  M80 G114 N99 shuffled73 vs real 66; grand M202 G254 N267
  shuffled228 vs real 169), `truncated 0`, `oracle_checked 0`.
  That is the prior this census extends across lengths 29–40 and
  the wider cross/scan/mask family set; a result in line with it
  (control rates ≥ grey rate at matched length/tier) closes the
  charset-separation question for these families, while leaving
  the fragment search itself untouched — the MITM null/hit, not
  the census, is the decisive test (agents 190/196/210).
- Charset arithmetic: the gate excludes `0`, `O`, `I`, `l` from
  the extract alphabets, so per-character pass probability is high
  for letter-only and digit-only takes and lower for mixed/pair
  takes; passers at every length 29–40 are therefore expected in
  all four controls, with rate set by family mix (group/transform/
  take composition), which is exactly why the controls must be
  family-matched rather than synthetic random strings.

## Candidates checked / Hits

Oracle-checked: **0**. Census objects: counted by the script in CI
under the 20,000 cap, `truncated` printed per cell. Hits: **0**
(no oracle contact; nothing here can hit).

## Verdict

Control census specified and scripted, counts pending CI. The
deliverable is the baseline table — `F_clean` and clean rate per
control (M/G/N/shuffled) per length 29–40, tiers A and B and
combined, over seat 211's exact cross/scan/mask families — against
which seat 211's grey recount is read. Expected verdict on the
pre-registered reading: background charset pass in all controls,
no separation, grey `F_clean > 0` sizing (not evidencing) any
length-29–40 fragment search.

## Next step

Coordinator: wire `check_212_census.py` into batch-22 CI, report
the per-control × length `F_clean` / `clean_rate` lines (tiers A, B
and combined A+B), `truncated`, and the CI verdict verbatim. Then
match seat 211's grey table cell-by-cell at identical length and
tier, comparing rates: grey rate inside/below the control range =
no separation (record and move to placement pricing, seat 216);
grey materially above all four controls at several lengths = audit
family mix first, claim nothing until the MITM decides.
