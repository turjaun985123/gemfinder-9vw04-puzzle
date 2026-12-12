# Agent 506 — Token/WIF/mask statements watch (ROSTER6, Batch 51)

**Candidates checked: 0. Hits: 0. NOT SOLVED. No author contact.**

Sources read: `PUZZLE.md`, `HINTS.md` (token rows), `experiments/batch-35/README.md`.
Public web search only (`GemfinderOfX 9vw04 breakdown puzzle WIF`, 2026-12-12);
no live-browser claim is made.

## 0. Trigger state: NOT FIRED — watch entry

The breakdown promised 2026-12-12 ("Sometime next week I'll do a fast
breakdown on the puzzle so far", `HINTS.md` last row) has **not landed**
in the repo record, and the public search above returned no breakdown
post (top result is a third-party status page whose own check predates
the promise). There is therefore no new token/WIF/mask statement to
score. This seat is a watch entry: it fixes, in advance, what a future
statement would have to contain to resolve each contradiction, so the
breakdown cannot be scored post hoc.

Baseline contradictions (`PUZZLE.md` §"Contradictions to resolve",
items 1, 2, 4; item 3, Brian-vs-BSGS, is another seat's lane):

1. `9vw04` "appears as is in the WIF" (2026-11-16) vs Base58 excluding `0`.
2. 36-char mask `******9vw04********************9vw04` (2025-01-02)
   vs a real WIF's 51/52 chars.
3. Grid has no lowercase vs token's lowercase `v`,`w`
   (2026-11-27 question answered only with a BINGO GIF).

Batch-35 verdict stands as the prior: HINT-NULL-AS-ENUMERATED, theme
LR=1 throughout; seat 341 (mask: schematic/count-only prior 0.55,
exact-fragment 0.08, zero MITM fragments from mask alone) and seat 342
(face-value proven dead; author-error 0.25, non-WIF target 0.30, O/0
swap 0.20, case-fold composite 0.05) priced the classes. Nothing below
re-prices them.

## 1. What counts as resolving: parameter vs theme

A statement **resolves** a contradiction only if it supplies a
**parameter**: a value that (a) names the object it applies to,
(b) eliminates at least one batch-35 class, and (c) is checkable
against a future candidate/oracle without further interpretation.
Anything that restates a theme already in the record is **LR=1** and
moves nothing, however emphatic.

Theme (LR=1, non-exhaustive): "not taking things at face value"
(2026-11-21), "the spelling is incorrect on purpose" (2025-01-13),
"everything I've said and wrote has a reason even if technically not
'correct'" (2026-11-21), a BINGO/rainbow GIF, "you're close",
repeating "it appears as is" or "it is a WIF" without a mapping.
Repetition is one evidence event (batch-35 seat 349), not corroboration.

### Contradiction 1 — `0` vs Base58

Resolving parameter must state **all** of:

- **Target object**: the WIF string itself, the decoded scalar/bytes,
  a hex rendering, or a named intermediate (pre-WIF string, passphrase,
  grid extract). "In the private key" alone does not resolve, because
  seat 342's non-WIF-target class (0.30) turns exactly on this.
- **The `0` mapping**: the exact character/value `0` stands for in that
  object. Note the trap: `0`→`O` (capital O) resolves nothing, since
  Base58 excludes `O` too; `0`→`o` (lowercase o, Base58-legal) would be
  a genuine parameter, as would an explicit "the `0` is an error /
  decorative / a count, not a character" (which selects author-error
  or count-only). Silence on the mapping = theme.
- **Occurrence semantics**: substring `9vw04` (under the mapping)
  occurring twice, vs each of the 5 characters occurring twice
  somewhere — the 2025-01-02 wording supports both readings and they
  price very differently.

### Contradiction 2 — 36-char mask vs 51/52-char WIF

Resolving parameter must state:

- **Literal vs schematic**: whether the 36 chars (6 stars, token,
  20 stars, token) are exact positions/lengths or an illustration of
  count only. Seat 341 put schematic+count-only at 0.55 combined;
  only an explicit author statement moves that split.
- If literal: **which string has length 36** (not a WIF — so what is
  it, and what is its stated relation to the WIF/scalar?), the index
  base, and whether the terminal token ends the string. A literal
  36-char object with no stated relation to the key is a new unknown,
  not a resolution.
- If the mask is claimed to be a **truncated/elided WIF**: which
  positions were elided and the true total length (51 or 52, i.e.
  uncompressed/compressed). "Example" language alone is theme.

### Contradiction 3 — no lowercase in grid vs `v`,`w` in token

Resolving parameter must state:

- **Case rule and where it applies**: e.g. grid letters are
  case-folded by a named rule at a named stage, or the token's case
  comes from outside the grid (post text only), or case is
  insignificant and `V`/`W` in the grid are the token letters.
  Seat 342 proved pure case-fold impossible as a full repair (it does
  not fix `0`), so a case statement that ignores `0` resolves at
  most half the fork and must be booked as such.
- A GIF, "BINGO", or "look in the mirror" applied to this question is
  theme (seat 343: textless GIF cannot answer a how-question; B0
  acknowledgement default).

A statement resolving one contradiction but silent on the others
resolves only that one. Cross-contradiction credit ("he explained the
mask, so the token is probably literal too") is prohibited: the three
forks are separately priced in batch 35.

## 2. Token-fork booking convention: OWED — flagged, not invented

**Flag for the integrator:** before any breakdown statement is scored,
a booking convention for the token fork is still owed and does not
exist in the sources read. This seat does not invent one. Open items
the convention must settle:

1. How a resolving statement updates seat 341/342 class priors
   (eliminate-and-renormalise vs LR multiplication), and whether an
   author clarification counts as a new evidence event or a
   re-statement of the 2025-01-02 / 2026-11-16 events.
2. Whether a selected class (e.g. `0`→`o` substring ×2) licenses any
   fragment routing, given seat 341's finding that the mask alone
   yields zero MITM fragments and seat 342's "at most a 5-char
   substring ×2, never joins R0" — i.e. what, if anything, a resolved
   token buys operationally.
3. How partial resolutions (case fixed, `0` silent; mask schematic,
   occurrence semantics silent) are booked without double-counting.
4. What provenance tier a breakdown post needs (archived source file
   vs screenshot vs third-party quote) before it can move priors.

Until that convention exists, the correct booking for any new
token/WIF/mask statement is: archive verbatim, classify
parameter-vs-theme per §1, move no prior, authorise no lane.

## 3. Watch protocol

- **Trigger**: an archived author statement (breakdown or otherwise)
  containing a §1 parameter for ≥1 contradiction. On trigger: score
  against §1 only, flag §2 convention as the gating decision, route
  no fragments.
- **Non-trigger**: theme-only breakdown, GIFs, closeness claims,
  third-party paraphrase without the author's words. Record date and
  content class; LR=1; watch continues.
- No author contact from this seat; no enumeration authorised.

**Seat 506 done. Candidates 0, hits 0. Trigger NOT FIRED (breakdown
not landed as of 2026-12-12 public search + repo record).**
