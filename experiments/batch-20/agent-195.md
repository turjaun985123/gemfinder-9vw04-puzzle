# Agent 195 — Grey-map verdict: final adjudication (batches 11–14, 16, 19)

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
Synthesis only; no script, no local run. Sources: ROSTER2 cross-product
axes; batch READMEs 11–14, 16, 19; seats 130, 140, 157, 160, 183, 184,
190 (190 read for Q3). Facts taken as given by the brief and verified
against those sources: 960-combo cross-product exhausted (604 real
checked, batches 11–12 CI 48828011337 / 48828320151); scan semantics
incl. match-count (seat 157, batch-16 CI 48831647112) dead as
enumerated; mirror forms dead / imagery-only (160); KDF tail dead
(182/184); combined-class drivers + special-letter skip strides dead
(183); grey never beat M/G/N/shuffled controls anywhere.

## Verdict up front

**Grey-map as enumerated: DEAD. Grey-map as a claim: WEAK — not live,
not dead.** Every semantics anyone has stated in one by-eye sentence
and pre-registered has been oracle-checked and excluded exactly, not
probabilistically. What survives is a short list of plausible-author
cells nobody has run (§1A) plus an unbounded combinatorial residue
(§1B) that carries almost no prior mass and must not be swept. The
control record (§2) is routinely over-read: on hash lanes it is
evidence of almost nothing, because a wrong-semantics grey map and a
misdirecting grey sentence predict the identical all-zero outcome.
The one genuinely new route is seat 190's interior-36 fragment lane
(§3), which converts already-tested extracts into a direct search
that needs no encoding guess — it should be run before any new
semantics seat. Revival requires one author answer (§4): a worked
mini-example on dummy material.

## 1. What exact grey-map space remains untested

A grey-map mechanism is a point in six axes: **source sequence**
(which digit order), **pool**, **semantics** (predicate/state/
boundary/take), **length rule**, **transform**, **encoding**. Coverage
is per axis value, not per family name (seat 130 §1). The enumerated
core is: source = O digits in reading order (digit or pair
granularity, listed or stably-sorted); pools = grid-letters,
grid-pairs, post-text-alnum, alphabet-cycle, digit-stream (cursor
cube, ROSTER2) plus all-525-pairs for scan families; semantics =
cursor-advance (base 0/1), first-match scan (cont-fwd/back,
restart-per-anchor, take letter/pair/digit/next-letter), skip-count,
take-d runs, bucket/order, per-anchor local window (row / 26-cycle /
colour class), chunk index/coordinate/offset, match-count (157:
both directions, both states, all three zero rules, letter/pair),
mirror/dihedral pool readings, combined-class and skip-stride
non-grey drivers (183, as the misdirection control); transforms
T1–T4; encodings E1 sha256, E2 mask-frame, E3 sha256d, literal-WIF
gate, batch-14 hash/decoding variants, batch-17 iterated chains,
182/184 standard-KDF tail (PBKDF2/scrypt/WarpWallet-style, alt
hashes, direct payload). Everything below is outside that box.

### 1A. Plausible-author cells (one sentence, by eye, hint-compatible)

These are the only residual cells with meaningful prior mass. Ranked:

1. **Pool-restricted continuous next-matching** (130 §3 item 3, never
   run): first-match and match-count scans restricted to coloured
   pairs only, non-coloured (default-445) only, or same-colour-class
   as a continuous pool. Seat 127's colour-class cell is per-anchor
   window indexing — a different state model. "Look only at the
   coloured ones" is exactly the kind of restriction the grey
   sentence invites, and the control design never touched it: M/G/N
   controls ran in the all-pairs pool. Wrap rule must be stated
   (coloured pool is small); that is part of the spec.
2. **Seek-order variants of next-matching / match-count** (130 §3
   item 2, never run): grey digits sorted ascending/descending or
   reversed as the order of digits sought. Sorted order was tested
   for cursor-advance (11–12) and bucket (126), not for the match
   predicate. "Which characters, **in what order**" makes order a
   first-class unknown; this tests whether the map is a set to find
   rather than a sequence. Three lanes, cheap.
3. **Source-sequence variants**: the digit order itself was only ever
   reading-order, sorted, or shuffled-control. Untested: O anchors
   read column-major, mirror-order, or sorted by partner letter;
   two-digit chunks offset by one (021, 967, …) or overlapping;
   chunk digits reversed. An author who generated the grid
   programmatically (188) could plausibly have emitted the O digits
   in any traversal; the sentence does not state reading order.
4. **Traversal-order match scans**: column-major and serpentine
   (boustrophedon) scan order under the match/match-count predicate.
   Batch 16 ran dihedral readings as pools for cursor-style
   extraction; dihedral/column order under the match predicate is a
   distinct cell (130 §2.4) unless 151–153 stated it, which the
   batch-16 README does not record.
5. **Before-match neighbour take** (130 §3 item 4): letter/pair
   immediately preceding each match, completing seat 123's
   after-match cell. By-eye equally simple; demoted only on wording
   fit ("take the character before the one the number names").
6. **Word-level pool**: grey digit indexes words (or lines/sentences)
   of the post text — take the d-th word, its first letter, or the
   d-th character of successive words. The post-text pool was only
   ever alnum-character granularity (109/110/124). A non-expert author
   (182's model) pointing at "characters" in a post could mean this;
   no seat has run it.
7. **Chunk-as-coordinate on alternate grids**: two-digit chunk as
   (row, col) on the transposed 25×21 pair grid or the 21×50
   character grid, and chunk-as-count (skip-count / match-count with
   counts to 96). Seat 128's coordinate form was the 21×25 reading;
   the transposed/char-grid forms are distinct and need no modulus
   rescue if ranges close — if they don't close, they are demoted
   per 066, not rescued.
8. **Fragment encoding of already-tested extracts** (seat 190): not a
   new semantics but a new encoding axis value — 36-char extracts and
   repaired mask frames as interior WIF fragments. See §3. This is
   the highest-value residual cell because it reuses spent extracts.
9. **Hybrid state / boundary variants** (130 §3 item 7): advance by
   `d` or by 26 after a match before seeking the next digit; bounce
   boundary (reverse at grid end) instead of wrap/stop; no-repeat
   scan (skip a match whose letter was already taken). Each adds a
   second rule to the sentence, so each starts demoted — but they
   are one seat combined, not a sweep.

### 1B. Combinatorial residue (recorded for completeness; do not sweep)

- **Pools**: standard A–Z alphabet (only the 26-cycle was run),
  Base58/WIF charset, keyboard order, colour-name stream, token/
  mask/address-derived pools, hints-text pool, image-caption text.
- **Semantics**: transformed target digit (`d±1 mod 10`),
  inequality/anti-match scans (hint-hostile: author denied shift
  instructions), local windows beyond 127 (column, diagonal, 3×3),
  two-level baby/giant-step map (175's reading, priced in batch 18),
  reduction-function iteration (161), grey digits as a permutation
  ordering rows/words/anchors beyond bucket forms.
- **Transforms**: ROT13/Caesar (denied by the author), Atbash,
  A1Z26 numeric, Morse, case patterns beyond T1–T4, separator/space
  forms beyond seat 135's list.
- **Encodings**: nonstandard KDF parameters/salts (salt = token,
  name, email — unbounded, 184's stated limit), BIP39-mnemonic
  construction from extracts, Base58/hex decoding of bare extracts
  beyond batch-14 frame forms, domain-string affixes beyond those
  tried, hash-of-frame variants. Each is a free parameter with no
  hint naming it; a hit found by sweeping these would be
  indistinguishable from multiplicity until it oracle-verifies, and
  the sweep itself is the trap seats 060/075/092/140 flagged.
- **Length rules**: continuation past 52 with state carry vs cycle
  restart, tiling variants beyond E2's frame. Length must close
  without invention (066); most of these don't.

Honest summary of §1: the residual *plausible* space is roughly nine
named cells, each one pre-registrable seat or less. The residual
*combinatorial* space is effectively infinite and evidentially
worthless. Any future grey seat that is not in §1A (or the §3
fragment census) is spending checks on residue.

## 2. Does "grey ≤ controls everywhere" argue misdirection, or wrong semantics?

Mostly the latter — and on the dominant lanes it argues almost
nothing at all. Quantified:

**Hash lanes (the bulk of all checks): likelihood ratio ≈ 1.**
Batches 11–14 alone: ~15,943 real vs 62,510 control checks, hits
0/0 (183's census); batches 16–17 add ~90k more, hits 0. But a hash
oracle hit is deterministic given the exact mechanism and
~2^-256-per-candidate otherwise. Under H1 "grey sentence true,
semantics not yet guessed," P(all-zero) = 1. Under H2 "grey sentence
is misdirection/post-hoc," P(all-zero) = 1. The nulls therefore do
not discriminate H1 from H2 *at all*; they exclude, exactly, the
enumerated cells and nothing else. Seat 183 states this correctly:
"the nulls alone do not discriminate." Seat 190 adds the general
form: hash lanes cannot separate by construction, and the
syntheses' demotions are label demotions, not proofs of absence.
Anyone quoting "grey never beat controls in ~150k checks" as
evidence of misdirection is counting checks that had no power to
separate under either hypothesis.

**Metric lanes (gate/readability/token-bearing): real but narrow
evidence.** Where an intermediate metric has a chance rate — literal
-WIF gate passes, Base58-cleanliness (~2–6% per config, 190),
each-char-twice (133, type-constrained), readable/token-bearing
extracts — grey scoring at or below M/G/N/shuffled *is* informative:
it kills the sub-hypothesis "enumerated semantics produce WIF-like
or readable output," which is the literal-fragment and
passphrase-readability forms of those semantics. It does not touch
hash/KDF forms (hashing destroys readability by design, so a true
grey extract is *expected* to look like a control extract) and it
does not touch unenumerated semantics. Note also the asymmetry seat
139 quantified: with four controls, grey falls outside the control
range with probability 2/5 per metric by chance, so single-metric
"separations" either way are near-noise; only the consistent
absence across many metrics means anything, and what it means is
bounded as above.

**What the nulls actually do: concentrate posterior mass.** The
correct update is over semantics space, not over the sentence.
Illustrative Bayes, assumptions stated: prior P(grey sentence names
a real operation) = 0.6 (latest, most specific, corrective hint —
183's prior argument; seat 186's author models put flawed-but-fixed
construction at ~50% overall). If the enumerated semantics covered
fraction *f* of the plausible-author semantics mass, posterior =
0.6(1−f) / [0.6(1−f) + 0.4]. The enumerated set was chosen
plausibility-first (066 ranking, 130 tiers), so *f* is high in mass
terms even though §1B is infinite in cell terms: f = 0.7 → posterior
0.31; f = 0.8 → 0.23; f = 0.9 → 0.13. So the sentence is demoted
from "probably true" to "probably not, but far from excluded" —
exactly **weak**. Two further considerations keep it off the floor:
(a) misdirection has its own burden — 183's control trap shows every
single-letter non-grey driver was already oracle-checked as a
control through every grey pipeline, and 183's combined-class/
skip-stride cells (the only hint-backed non-grey cells controls
never touched) are now dead too, so H2 currently has *no stated
mechanism either*; a misdirection with no mechanism behind it is
not simpler than a true sentence with unguessed semantics.
(b) Post-hoc rationalisation (author retrofitting hints to an old
wallet, 182's P2 / 189's key-first model) predicts something
stronger than nulls: it predicts the grey digits themselves carry
no designed structure. That is batch 15's fingerprint question, not
this seat's; if the digit stream is generator-ordinary, H2 gains
independently of anything here.

## 3. Seat 190's reopened 36-char fragment lane: grey gains or loses?

**Gains — it is the only residual lane that tests grey extracts
without guessing an encoding.** The correction: splitting the
interval index as well as the offset (MITM) prices a known 36-char
fragment at centred placement p=8 at ~2^23.556 group ops (table
2^22.556), cheaper than the prefix route, with **no attainability
gate** — Base58-cleanliness only (~2–6% per config), versus seat
138's prefix census (expected attainable passers ≈0.17) which
wrongly gated the lane. Consequences for grey specifically:

- **Encoding guess removed.** Every dead grey lane died jointly with
  an encoding (E1/E2/E3, KDF tail, frame rules). The fragment lane
  asks only: is a grey extract (or repaired mask frame) literally a
  substring of the WIF at p=2..9? The author's sentence — "which
  characters to take, and in what order" — fits literal taking at
  least as well as hash-input taking; arguably better, since it
  never mentions hashing. Natural 36-char sources exist: letter
  scans continued to 36, pair-take truncated, mask frame exactly 36.
- **Controls become attribution, not a gate.** A union-MITM hit is
  decisive regardless of control census (union measure
  8·F·2^45.113 ≪ 2^256); a null closes every censused extract as a
  scalar-zone fragment at all placements — strictly stronger than
  138's prefix-only null. The "grey never beat controls" objection
  (§2) does not apply to a direct search.
- **Costs/losses, stated plainly.** (i) Most extracts die at the
  Base58-clean gate (digits `0` and letters `O`/`I`/`l` are invalid);
  pair-pattern extracts pass at only ~3.6%, and the mask frame needs
  the `9vw04`→`9vwo4` repair, which is itself an assumption.
  (ii) It tests only the literal-fragment form: if grey is true but
  the encoding is a hash/KDF, a fragment null says nothing — the
  lane's null must not be quoted as a grey kill. (iii) It needs the
  owner-PC MITM (never CI) and seat 179's relation-reporting fix
  first (190 §3). (iv) No extract is known true; this prices testing,
  it does not manufacture a fragment.

Net: grey-as-fragment-source **gains** a cheap, decisive, encoding-
free test that reuses batches 13–14 extracts; grey-as-hash-input is
unchanged. Run the CI Base58-clean census (cap 20,000 objects, real
+ controls, counts only) before any new semantics seat from §1A,
because its result re-prices all of them: a hit ends the programme,
a null removes the literal reading from every §1A cell's motivation.

## 4. Verdict and the one reviving answer

- **Dead as enumerated:** cursor cube (960 combos, 604 real),
  scan family incl. match-count, mirror/dihedral forms, mask-middle
  preimage forms (140: weak shape, dead instances), standard-KDF
  tail, combined-class/skip-stride non-grey rivals. No re-runs under
  renamed axes.
- **Weak overall:** the grey sentence itself. Posterior roughly
  0.13–0.31 under the stated illustrative priors — demoted by
  plausibility-first exhaustion, not by control nulls, and kept
  alive by §1A's nine cells, the §3 fragment lane, and H2's own
  lack of a stated mechanism.
- **Not live:** nothing grey has ever separated from controls on any
  metric with power to separate, and no residual cell may be
  promoted without pre-registration and matched controls.

**The one author answer that would revive it:** a worked
mini-example on dummy material — "here are three grey-style numbers
and a small grid; watch which characters I take, in what order, and
what I do with them" (seat 186's best ask). One example pins pool,
semantics, source order, and encoding simultaneously, which no
yes/no parameter question does: pool identity alone still leaves
semantics × encoding open, and semantics alone still leaves pool ×
encoding open. Short of that, the single most informative parameter
is the pool ("characters from where?"), because §1A items 1, 4, 6, 7
are pool questions and the semantics family is already heavily
exhausted within the all-pairs pool. If the author instead confirms
the sentence was misdirection, the follow-up that matters is 183's:
which colour class, if any, is the map — since single-letter rivals
are control-exhausted and combined classes are now dead, that answer
would have to name a cell nobody has stated.

## Candidates / hits

Checked: 0. Hits: 0. Puzzle NOT SOLVED.

## Next

1. Coordinator: run seat 190's fragment census design (CI, counts
   only) + 179 relation fix; owner-PC union MITM on F ≥ 1.
2. If grey seats continue: §1A in ranked order, one pre-registered
   seat each, M/G/N/shuffled controls identical pipeline; §1B is
   not to be swept without a sourced parameter.
3. Decision pack (198): carry the worked-example ask as the grey
   question; do not ask parameter questions the example subsumes.
