# Agent 342 — `0`/lowercase-vs-Base58 formal classes (Batch 35)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Formalisation only: no
search, no grind, no candidate constructed or oracle-checked, no author
contact, no shared-file edits, no commit from this seat. Optional CI
script `tools/ci/check_342_contra.py` (pure stdlib, counts only, cap
5,000; **not run locally** — coordinator wires it into the batch-35 CI
step; green would verify only the arithmetic/census below).

Sources: `PUZZLE.md`, `HINTS.md`, `agents/ROSTER4.md` (batch 35),
batch-28 README + agent-280 (ENC-NULL-AS-ENUMERATED), and the prior
token catalogue (agent-020, with 011/013/016/017/019) for the duplicate
ledger in §6.

## 0. The two contradictions are different kinds of object

Conflating them is the main error this seat exists to prevent.

- **Contradiction A (`0` vs Base58) is a hard impossibility.**
  Base58 excludes `0`, `O`, `I`, `l`. Token `9vw04` is valid at 4/5
  positions; only the `0` (index 3) is impossible. Author
  2026-11-16: "Yes it is a 0 (zero) not a 'o' and yes it appears as is
  in the WIF", then, conceding the objection, "not taking things at
  face value" (2026-11-21) and "technically not 'correct'". At least
  one premise among {glyphs exact, target is a literal Base58Check
  WIF string, containment is contiguous} is false. No prior mass may
  sit on all three.
- **Contradiction B (lowercase vs grid) is a source mismatch, not an
  impossibility.** A WIF legitimately contains lowercase `v`, `w`
  (and `o`). The grid contains 0 lowercase in 1,050 chars (525
  uppercase + 525 digits; script census). B only bites under the
  extra premise {WIF glyphs are lifted case-preservingly from the
  grid}. If the grid encodes data (bytes/numbers) and Base58 encoding
  assigns case afterwards, B dissolves with no repair at all. The
  2026-11-27 BINGO GIF replied to the B question; its semantics are
  seat 343's, and here it is priced **LR = 1** to avoid double-counting
  whatever 343 concludes.

Hence a two-axis partition: Axis A resolves the `0`; Axis B resolves
the case/source. Classes within an axis are disjoint by construction
(first denied premise, in the order stated); joint cells are products.
Any future claim must name its cell (e.g. A3×B3) — a claim that drifts
between cells after a null is a new, demoted claim (agent-280 §1).

## 1. Axis A — resolutions of `0` vs Base58

Priors are **judgement priors conditional on the contradiction being
resolved somehow**, for routing/filter decisions only. They are not
evidence, do not move K 6.4 / P 5.5 / N 88.1, and must not be
multiplied into direction weights (that would double-count the
author-statement record already inside N). Ranges are the sensitivity
band; the point value is for arithmetic convenience.

| Class | Definition (disjoint) | Prior (range) | Falsifier (pre-registered) |
|---|---|---|---|
| **A0 Face value** | `9vw04` contiguous, twice, in a literal 51/52-char Base58Check WIF | **0** (proven) | Already falsified a priori; no test needed or possible |
| **A1 Author error / no recoverable role** | Statement mistaken, illustrative, or deliberate misdirection with no transform to recover; token need not appear anywhere in repaired form | 0.25 (0.15–0.40) | A hit whose WIF/preimage contains the token or a named repair twice; or a parameter-bearing author worked example. *Not* falsified by close calls, BINGO, or theme hints (LR = 1) |
| **A2 Non-WIF target** | Token verbatim, but "WIF" is loose: passphrase/brainwallet preimage, decoded scalar bytes, hex/Base64/bech32 layer, rainbow-table plaintext, xprv/BIP38/mini-key (last three Base58 — dead sub-cells), address layer | 0.30 (0.20–0.45) | A hit reached via a literal-WIF route with no verbatim token in any preimage layer; or author naming the literal WIF string as target with a worked example. Weakly falsifiable — price that weakness, do not hide it |
| **A3 O/0 swap only** | Literal WIF contains `9vwo4` (`0`→lowercase `o`) twice, contiguously; no other change. `0`→uppercase `O` is a dead sub-cell (`O` also excluded) | 0.20 (0.10–0.30) | A hit WIF not containing `9vwo4` twice; author example showing a different repair. Absence from searched *fragments* falsifies nothing (fragment ≠ WIF) |
| **A4 Case-fold composite** | Literal WIF contains a case variant of the token twice **and** the `0` is repaired (pure case-fold keeping `0` is impossible: 0/4 case combos clean). Clean forms: `9{v,V}{w,W}o4`, exactly 4 | 0.05 (0.02–0.10) | As A3, per named form; the class is falsified only when all 4 forms are excluded by a hit/example, not by one form failing |
| **A5 Other transform** | Literal WIF contains T(`9vw04`) twice for a named T outside A3/A4: reverse/mirror, cipher (ROT/Atbash/Caesar), deletion (`9vw4`, the only clean deletion), wildcard `9vw?4` (58 completions), numeric re-encoding | 0.10 (0.05–0.20) | Per named T only. Unnamed-T A5 is unfalsifiable and earns no filter, no tier entry, no follow-up seat |
| **A6 Non-contiguous** | Token chars appear in order but spaced (skip/subsequence) in the WIF, with `0` necessarily repaired — spacing alone cannot save a `0` | 0.10 (0.03–0.15) | A hit WIF failing the named spacing pattern; unnamed spacing is unfalsifiable as A5 |

Point priors sum to 1.00. Note what the arithmetic forbids: A4-pure
(case only), A6-pure (spacing only), and A3-uppercase are not
low-prior classes, they are A0-dead. Any seat proposing them is
proposing a proven impossibility, not a long shot.

Class cardinalities (script, counts only): edit-1 substitutions of
the token that are Base58-clean number exactly **58**, all at index 3
(any alphabet char replacing `0`); the look-alike subset has exactly
1 valid member (`o`) and 1 invalid (`O`). Case combos with o/O: 8
forms, 4 clean. Clean deletions: 1. Wildcard completions: 58 — i.e.
A5-wildcard *is* the edit-1 class, and quoting A3's plausibility for
a wildcard hit after the fact is multiplicity fraud; the 58 must be
paid if the wildcard was the search.

## 2. Axis B — resolutions of lowercase vs grid

| Class | Definition | Prior (range) | Falsifier |
|---|---|---|---|
| **B1 Grid is not the glyph source** | Token/WIF chars come from elsewhere (author's key, passphrase, external string); grid is data or decoration for this purpose | 0.35 (0.20–0.50) | A construction, control-beating per agent-280 §2.2, extracting WIF glyphs case-preservingly from the grid |
| **B2 Case assigned post-extraction** | Grid supplies letters; a stated rule lowercases some/all (e.g. token positions, colour-marked pairs) | 0.15 (0.05–0.25) | Hit/example whose case pattern contradicts the named rule; unnamed rule = unfalsifiable |
| **B3 Encoding assigns case** | Grid encodes bytes/numbers; Base58 encoding of the scalar produces mixed case, including `v`,`w`,`o`, with no grid-case constraint | 0.35 (0.20–0.50) | A hit demonstrably built by glyph-lifting rather than encoding; in practice only an author worked example separates B3 from B1 |
| **B4 Author error / bait** | Lowercase is incidental or a deliberate red herring; BINGO rewards noticing, not solving | 0.15 (0.05–0.30) | Parameter-bearing author statement tying case to a mechanism (seat 343/305 territory; GIF alone does not falsify B4) |

B1 and B3 are observationally near-identical from outside; they are
kept separate because they route differently (§4): B3 keeps
grid-as-data constructions alive, B1 does not. Collapsing them to
inflate a prior is prohibited; splitting them to claim two
confirmations from one observation is equally prohibited.

## 3. Controls (mandatory; a class claim without them is design-only)

1. **Repair-uniqueness control.** "Exactly one look-alike repair
   exists" feels like design; it is generic. Analytic control: of
   676,000 shape-D-l-l-D-D lowercase tokens, 151,875 (22.5%) share the
   token's profile (exactly one zero, other digits nonzero, letters
   Base58-clean), and *every one* has the same unique `0`→`o` repair.
   Uniqueness therefore carries LR ≈ 1 for A3 over A1/A2. Any A3
   argument must come from elsewhere (grey `O` pairs, spelling
   hints) and pay for those separately — grey is demoted and may not
   be resurrected via A3 (agent-280 §0).
2. **Case control.** Case-folding any uppercase extract produces
   lowercase trivially; a lowercase extract matching `vw` after
   folding is compatibility, not separation. B2 claims need the
   agent-280 §2.2 bar against shuffled-pair and colour-permutation
   controls, batch-wide multiplicity paid.
3. **Statement control.** Author statements in this record include
   admitted technical incorrectness ("technically not 'correct'",
   deliberate misspelling). A1's prior floor (0.15) is set by that
   base rate; no class may argue "the author said it, so A1 ≈ 0"
   without pricing the author's own retractions.
4. **Filter control.** Any pipeline using a repaired token as a
   filter must run the identical pipeline with control tokens
   (same profile, §3.1) and report both pass counts. Control yields
   are attribution only: never searched, never tiered (agent-280 §1).

## 4. Fragment-yield routing per class

The token, in every Axis-A class, yields at most a **5-char known
substring (×2)** or a hash-input — never a fragment at MITM tier
length. Routing is therefore mostly *refusal*, stated in advance so
no later seat improvises:

| Class | Yield | Routing |
|---|---|---|
| A1 | None | **Remove** token filters from candidate pipelines. Keeping an A3 filter under A1 is near-total false exclusion: a random 52-char WIF contains a given 5-char string twice with probability ≈ 946/58¹⁰ ≈ 2.2×10⁻¹⁵ (51-char: 903 pairs, ≈2.1×10⁻¹⁵; script). A filter is a bet at the class prior, not a free check |
| A2 passphrase | Hash-input | Hit-only class (agent-280 §2.1): no near-miss signal, no fragment, no tier. Enumerable only inside a named construction with declared cap |
| A2 scalar-bytes | Known-bytes constraint | Not a Base58 fragment; does not enter R0/R1 tiers. Usable only by a future interval/BSGS design with containment argument (agent-280 §7 gate) |
| A3 / A4 | 5-char substring ×2 (4 forms under A4) | Filter on candidate WIFs produced by *other* constructions, at stated prior; length 5 ≪ 33, deferred as fragment (agent-280 §4). Never joins frozen R0 (F = 169, L = 36), never delays Run A |
| A5 named T / A6 named spacing | 5-char (or 4-char deletion) filter | As A3, with multiplicity paid for every T/spacing tried, including the 58 if wildcard. Unnamed T: no routing at all |
| B-axis yields | Case-pattern only | No fragment. B2/B3 yields enter tiers only if the underlying construction independently produces a ≥ tier-length extract, deduped and priced by length alone (agent-280 §4) |

Gross-vs-unique: A3/A4/A5 filters overlap (e.g. `9vwo4` is in A3, in
A4's 4 forms, and in A5-wildcard's 58). Pass counts across classes
must never be summed as unique coverage; the dedupe artefact rule
(agent-280 §4) applies to filters exactly as to fragments.

## 5. What would move these priors

Only the standing flip instruments: a hit (sealed protocol), a
parameter-bearing author answer/worked example (breakdown post,
seat 305/343 intake), or a pre-registered control-beating separation
(agent-280 §2.2) for a named cell. Theme hints, closeness claims,
GIFs, and repair-uniqueness (§3.1) are LR = 1 here. A completed MITM
Run A null would *not* falsify A3/A4 (it closes 169 declared
extracts, not the WIF); a Run A hit would falsify every class whose
named form the hitting WIF lacks — which is why forms must be named
now, before any hit exists to fit them to.

## 6. Duplicate ledger (zero new coverage claimed)

Agent-020 already catalogued the transform families (its A2 = A3
here, B2 = A4, C/D ≈ A2, D4 ≈ A1); 011/013/016/017/019 cover the
`0`→`o` repair, radix readings, and bech32 layer; batch-28 closed
the encoding zoo as enumerated (ENC-NULL-AS-ENUMERATED, CI
48930753420) and none of it is re-run here. This seat's only new
content is the disjoint two-axis partition, A0-dead sub-cells named
as proven (not merely unlikely), judgement priors with ranges,
pre-registered falsifiers, the §3 controls, and §4 routing/refusal
rules. Any future seat re-enumerating transforms without a named
cell + control + cap is E6 duplicate, zero coverage.

## Candidates checked

0. No candidate, fragment, or scalar was constructed, checked, or
printed. The script counts alphabet/class/control/grid quantities
only and was not run locally.

## Hits

0. Puzzle remains NOT SOLVED.

## Next step

Seat 350 (synthesis): adopt the A×B cell naming and §4 routing, or
record dissent with reasons; seat 349 audits these priors against
341–348 for double-counting (especially BINGO via 343 and mask
arithmetic via 341 — the 36-char mask is 341's, and nothing here
prices it). Coordinator: wire `check_342_contra.py` into batch-35 CI
and report the verdict at job level. No author contact; MITM Run A
and author-ask owner decisions remain parallel and ungated on this
seat.
