# Agent 066 — Grey-map selection rules ranked by author-plausibility (by-eye / "just your Brian")

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
No oracle check, no candidate constructed, no builds/tests/keys in this seat.
This is a ranking + pre-registration seat: which map rules would a
non-expert author plausibly invent and expect a human to do by hand,
which of those batch 06 already killed, and which simple ones remain
untested (within the scope read: `PUZZLE.md`, `HINTS.md` all,
`sources/gemfinderofx-2026-12-11.md`, batch-01..06 READMEs, plus the
batch-06 agent files 051–060 for exact mechanism boundaries).

Grey digits (agent 008, reading order): `10219675314392290314`
(20 digits, two `0`s, no `8`, repeats: 1×4, 2/3/9×3, 0/4×2, 5/6/7×1;
sum 72, agent 055).

## Hypothesis

The author is not designing like a cryptographer. Evidence profile:
deliberate-misspelling puns ("Brian", "hit", "imagine"), stock images
(rainbow chain diagram is unmodified Wikipedia stock, batch 04),
`9vw04` claimed to appear "as is in the WIF" despite Base58 having no
`0`, a 36-char mask for a 51/52-char WIF, "no software, just your
Brian" alongside BSGS + rainbow table + "Grind" + "a little bit of
understanding with math would be helpful (ai can do it if you
couldn't)". BSGS/rainbow are most plausibly borrowed prestige terms
for "small steps / lookup / grind" (batches 04–05: literal versions
dead), and the endorsed privatekeys.pw page is an orientation/oracle
workflow, not a range.

Therefore the intended grey-map extraction is probably **one rule,
statable in one sentence, executable by eye with counting/scanning/
copying only** — no modular arithmetic, no toroidal wrap, no
tie-breaking convention, no invented scale factor, no state beyond
"where my finger is". The 2026-12-11 wording is the best guide to
that sentence: "Those grey numbers aren't shift instructions —
they're a map. They tell you **which characters to take, and in what
order**." Selection + order, explicitly not shifting.

Design constraints that follow, and that batch 06's dead families
mostly violate:

1. **`0` must mean something natural.** A hand rule where 0 is
   invalid (1-based column, 0th occurrence, A1Z26), needs a rescue
   (`0=10`, mod), or self-selects the grey `O0` pair (offset `+0`,
   Base58-poisoned) is unlikely to be the author's rule. Rules where
   0 is ordinary — *find a 0*, *skip none and take the next*, *take
   none*, *the 0 bucket first* — fit the data as given.
2. **Missing `8` and repeated digits must be ordinary.** They are
   fatal-ish for permutation/rank readings (agent 053: 9 groups,
   20,736 tie variants) and irrelevant for find/count/take readings.
   An author designing a rank key would not omit 8; an author whose
   digits are values-to-find or counts would not notice.
3. **Length must close without invention.** 20 picks = 20 chars
   (40 as pairs) ≠ 36/51/52. Either the map yields a 20-char core
   (the mask segments 6+5+**20**+5, agent 056 — the single best
   length clue), or the rule *naturally repeats/continues* to 36/52
   (keep scanning, keep counting), or it yields a passphrase/fragment
   finished by a tool (hash/BSGS/grind lane, batches 03–05). Mirror
   doubling to 40 + unsourced 11/12 does not close (agent 056).
4. **Lowercase `v`/`w` cannot come from the grid.** No extraction
   yields literal `9vw04`; the BINGO reply + misspelling device
   (batch 02) say the token is a marker/filter (`9vwo4` repair) or
   the output is an intermediate stage. So token-fragment absence
   demotes a mechanism but does not alone kill it; conversely a
   mechanism whose letter stream *cannot* contain V/W at all
   (cycle-forced offsets) is weaker than one where any letter can
   be selected.

## Method

Ranked every selection rule in batches 01–06 plus hand-rule
candidates a puzzle-book author might invent, by: (a) hand steps —
rules to state, decisions/free parameters the author must expect the
solver to guess, operations per output character; (b) fit to
constraints 1–4 above; (c) batch-06 evidence (posterior demotion
where tested dead). Simplicity rank and current plausibility are
kept separate: a simple rule already tested dead stays simple but
drops out of contention.

## Evidence

### Ranking (simplest hand rule first; status after batch 06)

| # | Mechanism (one-sentence form) | Hand cost / guessed decisions | 0 / no-8 / repeats | Length | Status |
|---|---|---|---|---|---|
| 1 | **Find-next-matching-digit scan**: read grey digits in order; scanning the grid forward, each time you find a pair whose digit equals the next grey digit, take its letter (or pair); keep scanning, repeat the grey sequence if more is needed | 1 rule, 0 arithmetic; scan+copy per char; decisions: start point, letter vs pair, when to stop | 0 = find a 0 ✓; 8 never searched ✓; repeats = find another ✓ | 20, or continue to 36/52 naturally ✓ | **UNTESTED** — not among 051–059 |
| 2 | **Skip-d-take-next from each grey O**: at each grey pair, skip `d` pairs, take the next one | 1 rule; count ≤10, copy; 20 picks | skip 0 = take immediate next ✓; no-8/repeats ✓ | 20 chars / 40 pairs; core-only | **UNTESTED exact variant** — 052 tested `±d` (0 self-selects `O0`), 055 tested cumulative `d+1` walk, neither is per-O `+(d+1)` |
| 3 | **Take-d run**: at each grey pair (or row start), copy the next `d` characters/pairs, concatenate | 1 rule; copy runs; total 72 chars (sum of grey) | take 0 = copy none ✓; ✓/✓ | 72 → truncate 52/36, or 20-row core | **UNTESTED** — 051/052 take exactly 1 per O |
| 4 | Offset `±d` pairs/chars from own O (flat/row/column/diagonal) | 1 rule; count ≤9 | 0 self-selects `O0` ✗ | 20/40 | TESTED DEAD (052): letter stream cycle-forced, no `VW`, Base58 ceiling 36/40 |
| 5 | Same-row column `d` (char/pair, L/R/mirror) | 1 rule; count along row | 0 invalid 1-based ✗, edge strip only | 20/40 | TESTED DEAD (051): zero token bigrams |
| 6 | Variable skip walk: advance `d`/`d+1` through stream, take, repeat | 1 rule + start point guess; cumulative counting | 0 = forced repeat (`d`) or step 1 (`d+1`) ~ | repeats to 52 ✓ | TESTED UNSUPPORTED (055): 138 walks, no signal; also conflicts "fixed interval" hint |
| 7 | **Bucket reading**: take all pairs with digit 0, then 1, then 2… (or buckets in grey first-appearance order 1,0,2,9,6,7,5,3,4), letters only, first 52; or coloured pairs only | 10 scans of grid; tedious but no arithmetic; decisions: bucket order, pool, stop | 0 bucket ✓; missing 8 = empty/last bucket ~; repeats in grey order need first-appearance rule ~ | hundreds → first 52 ✓ | **UNTESTED whole-grid/coloured form** — 053 sorted 20-sets only; grey's role weak (why grey digits set bucket order?) |
| 8 | **Nth occurrence**: for letters A–T (or first 20 cycle letters) in order, take the paired digit of the `d`-th occurrence of that letter | needs a letter list + counting occurrences; 20 lookups | 0th occurrence ✗ (`0=10` rescue); no-8 ✓ | 20 digits | **UNTESTED**; zero problem demotes it |
| 9 | **Cumulative alphabet/cycle skip**: start at A/O/T, repeatedly move `d` (or skip `d`, take next) along alphabet/cycle strip, write letter, continue from there; repeat grey to 52 | alphabet strip + counting; state = current letter | 0 = stay/repeat or move 1 ~; ✓/✓ | repeats to 52 ✓, letters only | **UNTESTED cumulative form** — 057 reset to `cycle[d]`/`O±d` each time; but author said "not shift instructions", and this *is* shift-like → demoted |
| 10 | Digit = index into cycle/alphabet (`cycle[d]`, `alpha[d]`, A1Z26 pairs) | lookup table | A1Z26 pairs 6/10 out of range ✗; alphabet can't reach V/W ✗ | 20 letters | TESTED MOSTLY DEAD (057); `cycle[d-1]` Base58-clean intermediate at best |
| 11 | Coordinates: digit pairs = row/column or flat index | pair digits, count row+col | values 96/75/92 out of range ✗, mod rescue invented | 10/20 | TESTED DEAD (054) |
| 12 | Sort 20 things by grey digit (columnar transposition) | copy, sort, tie convention guessed | ties + missing 8 ✗✗ | 20/40, multiset preserved | TESTED DEAD (053) on all natural 20-sets |
| 13 | Grey indexes/orders/selects M/G/N colour sequences | index/sort/mod-3 colour choice guessed | half of each sequence unreachable ✗ | 20–80 digits only | TESTED WEAK (058) |
| 14 | Mirror doubling / chaining / repeating the map | flip or iterate; combine rule guessed | — | 40 + unsourced remainder ✗ | TESTED DEGENERATE (056, 059): only 2 digit orders; attractors, zero absorbing |
| 15 | Grey digits index/skip into post text or address (non-grid target) | count words/letters in prose | 0th word ✗; prose channels dead in batch 03 | 20 | UNTESTED grey-specific form, but batch-03 prose null + "map" image shows grid on both faces → low |
| 16 | Phone-keypad / bingo-card / direction-steps readings | extra apparatus (keypad, card, compass) not in post | 0/1 have no keypad letters ✗ | — | UNTESTED, no hint support; BINGO GIF is better read as affirmation (batch 02) or as flavour for #1/#7 (called numbers → mark/take) |

Dead by structure, do not spend a seat: **counting letters/pairs
between O pairs** — O pairs sit at flat pair indices `7+26k`
(agent 052), so the gap is a constant 26 pairs (25 between); it
carries no information. Likewise each 26-pair block between O's
contains every letter exactly once, so "which letter in the block"
is just an offset variant (#2/#4 with a shifted anchor), not a new
mechanism — the block framing is also not by-eye obvious, though
the author may have constructed it that way (baby step `d`, giant
step to next O is exactly the BSGS pun a non-expert might literalise;
that raises #2's prior despite #4's death).

### Why #1–#3 lead

- **Phrase fit.** "Which characters to take, and in what order" is
  almost a literal description of #1: the grey numbers name, in
  order, which numbered characters to take. #2/#3 fit "map" as
  counting instructions from the grey landmarks. Coordinate/sort
  readings (#11/#12) fit the word "map" but not the numbers as
  given (out-of-range values, ties, missing 8).
- **Zero/missing-8/repeat fit.** #1–#3 are the only families where
  all three quirks of the actual digit string are unremarkable.
  Every tested-dead family needed a rescue for at least one quirk.
  This is the strongest single discriminator available without
  computing outputs.
- **Selection freedom.** #1 can select any letter (whichever pair
  carries the sought digit), so readable text, V/W, and Base58-clean
  fragments are all possible — a designed extraction *could* hide
  there. #2's letters are cycle-forced (`cycle[8+d]`: only
  B/M/J/K/H/L/X/Q/N, no V/W ever), so its payload would be the
  taken pairs' digits; #3 copies raw alternating grid text, which
  cannot contain `9vwo4` as a substring (agent 060 alternation
  argument) and is Base58-clean only ~0.8% at 52 chars — both are
  therefore core/fragment/passphrase-stage readings, not literal
  WIF. #1 taking letters only escapes alternation entirely.
- **By-eye feasibility.** #1 is one forward scan with a finger,
  checking one digit at a time — exactly "just your Brian" work,
  and repeatable to 52 without a new rule. #2 is 20 short counts.
  #3 is copying 72 chars in 20 runs. All three are easier than
  anything in #10–#14, which need tables, sorting, or arithmetic
  the author elsewhere shows no command of.

### Pre-registered specs for the untested shortlist (next seat computes; nothing computed here)

Score all under agent 060's scheme (stage declaration, hard gates,
token tiers, multiplicity, N/M/G + shuffled-grey controls). No
variant shopping beyond this list without amending first.

- **A. Next-matching-digit scan (#1).** Stream = 525 pairs reading
  order. Pointer starts at pair 0; for each grey digit in order
  (cyclically repeated), advance pointer to the next pair whose
  digit equals it, take (A1) its letter / (A2) the pair, pointer
  moves past it. Stop at 20 / 36 / 52 letters (18/26 pairs for
  36/52 chars). Variants: A3 restart scan after each grey O in turn
  (seek that O's digit forward from itself, exclusive); A4 backward
  scan (mirror). Controls: same with N, M, G digit sequences and
  shuffled grey.
- **B. Per-O skip/count (#2).** Target = own O flat pair index
  `+(d+1)` (skip d, take next), `+(d-1)` (count O as first; 0 =
  pair before O), and row-wise `+(d+1)` strict; take letter /
  digit / pair. Char-level: skip `d` chars after the grey digit,
  take next char. Note in advance: letters are cycle-forced, so
  judge digit/pair streams and stage-F/H only.
- **C. Take-d runs (#3).** Concatenate, per grey O in order: (C1)
  next `d` chars after the grey pair, (C2) next `d` pairs after
  it, (C3) first `d` chars of its row. Report full 72-char (C1/C3)
  string shape and 36/52 truncations; stage F/H only (alternation).
- **D. Bucket reading (#7).** Pool = all pairs / coloured pairs
  only; bucket order = 0–9 ascending and grey first-appearance
  order; take letters, first 52. Grey-specificity must beat the
  ascending-order and control-sequence versions to count.
- **E. Nth occurrence (#8) and cumulative alphabet skip (#9)** —
  only if A–D are null; both carry a stated demotion (zero rescue;
  shift-denial) that any positive must overcome. E1: letters A–T
  and cycle[0:20], `d=0→10`, take paired digit. E2: start A/O/T ×
  alphabet/cycle × advance `d`/`d+1`, repeat grey to 52 letters.

## Candidates checked

0. No candidate was constructed or checked; untested mechanisms
above are specified, not computed, in this seat.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

By author-plausibility, the grey map is most likely a **find/count/
take rule a human does with a finger**, not a coordinate, sort,
index, or chaining construction — batch 06 killed the latter
families, and they were always the ones needing rescues for the
two `0`s, the missing `8`, and the repeats. The leading untested
rule is the **next-matching-digit scan** (#1/A): it is the simplest
reading of "which characters to take, and in what order", treats
every quirk of `10219675314392290314` as ordinary, escapes grid
alternation, and extends to WIF length by simply continuing.
Per-O skip-d-take-next (#2/B) and take-d runs (#3/C) are nearly as
simple and also untested in exact form, but their outputs are
structurally constrained (cycle-forced letters; raw alternation),
so they can only be a 20-char core or passphrase stage. Nothing
here is evidence of a solve — it is a prior ranking plus exact
specs, and A–D could all come back gibberish like 051–059 did.

## Next

1. One seat computes A–D exactly as pre-registered, scored per
   agent 060 with colour/shuffle controls; report stage, token
   tier, and net bits, candidates 0 unless a stage-L gate-passer
   emerges (then masked, oracle in CI only).
2. If A yields readable/V-W-bearing letters at any length, that
   family — not further coordinate/sort variants — gets the
   follow-up (start-point and letter/pair variants already bounded
   above).
3. If A–D are all null, E1/E2 next, then re-open the non-grid
   target question (batch-06 open item) before inventing new
   grid geometry.
