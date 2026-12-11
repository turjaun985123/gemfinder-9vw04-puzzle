# Agent 032 — Hash candidates: post-text variants (SHA256), pre-registered list

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.

This seat designs the bounded candidate list only. Nothing was hashed
or checked locally (CI-only law); checking is for a later CI seat,
exactly as specified here.

## Hypothesis

Pure text-passphrase brainwallet (agent 025, hybrid 3): the private
key scalar is `k = SHA256(UTF-8 bytes of a passphrase)`, and the
passphrase is text from the original 2024-12-21 post (per "Everything
for the private key can be found within this message"), its bio/handle,
or — as a separately labelled extension — a later hint phrase.
Agent 025 ranked this below the grid hybrids (BSGS has no interval to
act on for a hash output; a rainbow table has no hash target to
invert), but it is cheap to falsify for a *fixed* list. This file
freezes that list so a negative CI result kills exactly this list,
no more and no less, and cannot be evaded by post-hoc variant claims.

Prior caveat recorded up front: the address was funded 2021-01-05,
~3 years before the post (`PUZZLE.md`). A passphrase coined for the
2024 post therefore cannot be the original brainwallet passphrase
unless the author reused an older phrase. Generic material (bio,
"I love Bitcoin", token, handle) carries what prior there is;
post-specific sentences are included because they are the literal
reading of "within this message" and cost almost nothing to check,
not because the chronology favours them.

## Method

- Sources: `README.md`, `PUZZLE.md`, `HINTS.md`,
  `sources/gemfinderofx-2024-12-21.md` (transcript checked against
  X API text per its provenance note), `experiments/batch-03/agent-025.md`
  (Tier 1 / Tier 2 inventory, which this list operationalises).
- Construction rule: enumerate base strings verbatim from the post /
  bio / hints, then apply a small, fixed, uniformly-defined transform
  set. No other strings. Grammar and spelling are kept as posted
  ("I want to have you all the chance to win", "Brian", "Daniel
  shanks") — correcting them would invent material the author never
  wrote; the author said the spelling is incorrect on purpose
  (2025-01-13).
- Freeze rule: this list is version 1. Any addition after a negative
  result is a new version in a new seat file, never an edit to this
  one. That is what makes the check a test rather than a grind.

### Canonicalisation (binding for the CI seat)

1. Encoding: UTF-8, no BOM, no trailing newline except where a
   transform/template explicitly adds LF (`\n`, U+000A). No trimming,
   no whitespace collapsing, no Unicode normalisation (no NFC/NFD)
   beyond the bytes as written here.
2. Non-ASCII characters are exactly: `’` U+2019 (curly apostrophe,
   as transcribed), `≈` U+2248, `⬇️` = U+2B07 + U+FE0F, `😊` U+1F60A.
   The CI generator must use these code points, not retyped glyphs
   that merely look the same; if the source transcript bytes differ,
   report the deviation instead of silently adding a variant.
3. Hash: single SHA256 over the candidate bytes;
   `k = int.from_bytes(digest, "big")`. Reject/report `k == 0` or
   `k >= n` (secp256k1 order) rather than wrapping. A hit is
   `pubkey_compressed(k)` (via `tools/verify.py`) equal to
   `039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b`.
4. Deduplicate by exact UTF-8 bytes before hashing, keeping the
   first ID. Report generated rows, unique candidates checked, hits.
5. Never print candidate strings or digests in CI logs. On a hit,
   print only the candidate ID and stop; the key/WIF goes to the
   owner in chat only (README law 4).

### Transforms

Phrase transform set **T** (9 rows per base, applied in this order):

| ID | Rule |
|---|---|
| T0 | identity |
| T1 | strip one terminal `.` if present (only `.`; `:)` untouched) |
| T2 | Unicode lowercase (Python `str.lower`) |
| T3 | Unicode uppercase (Python `str.upper`) |
| T4 | apostrophe swap: every U+2019 ↔ U+0027 |
| T5 | delete every apostrophe (U+2019 and U+0027) |
| T6 | mirror: reverse by Unicode code point (the 2025-01-04 mirror hint; code-point, not grapheme, reversal — one deterministic rule; this detaches U+FE0F in B10/B11, accepted and recorded) |
| T7 | T1 then T2 |
| T8 | T4 then T1 |

Atom transform set **U** (5 rows per base): identity, lowercase,
uppercase, mirror (code-point reversal), identity + LF. The LF row
covers the common "echo passphrase | sha256sum" accident for short
strings only; extending it to phrases would double the list for a
much weaker story.

Justification of the set: case, terminal punctuation, and apostrophe
form are the three ways a human re-typing the same passphrase most
plausibly differs from the post; mirror is hinted explicitly.
Anything beyond this (leet, synonym, word-order, spacing variants)
is the combinatorial explosion agent 025 warned about and is
excluded below.

## Evidence

- "Brian" + rainbow-table + "hit" is password-cracking vocabulary
  and the misspellings are deliberate (agents 015, 025) — enough to
  spend one bounded CI check, not enough to grind variants.
- "Every word is a clue" (2025-01-04) and "Everything for the
  private key can be found within this message" (2024-12-21) name
  the post text as the material; the mirror clause of the same hint
  motivates T6.
- Against: BSGS/skip-cipher/grid-structure incoherence and the
  2021-funding chronology (agent 025 §2–3, caveat above). A negative
  result here is the expected outcome under the grid hypotheses and
  would raise their relative standing; a hit would settle everything.
- The token `9vw04` cannot appear in a Base58 WIF (`0` excluded), so
  under this hypothesis the author's twice-each claim is post-hoc
  observation or loose talk (agent 025). The token is still included
  as passphrase material (A01–A06, group G5): a passphrase is not a
  WIF and may contain `0` and lowercase freely.

## Candidate list (pre-registered, version 1)

### G1 — Atoms: token, amounts, address, handle (19 bases × U = 95 rows)

```
A01 9vw04
A02 9VW04
A03 9vwo4
A04 9vw049vw04
A05 9vw04 9vw04
A06 ******9vw04********************9vw04
A07 0.02
A08 0.02 bitcoin
A09 0.02 Bitcoin
A10 $2,000.00
A11 2000
A12 2,000
A13 bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v
A14 GemfinderOfX
A15 gemfinderofx
A16 @GemfinderOfX
A17 IrrationalLibs
A18 Bitcoin
A19 bitcoin
```

Notes: A03 is the `0`→`o` repair (Base58-confusion reading);
A04/A05 encode "appears 2 times" (2025-01-02); A06 is the author's
36-char mask verbatim; A17 is the Jan-2025 handle from the source
provenance note. Several rows duplicate under U (e.g. lowercase of
A01) — dedup handles it; 95 is the generated-row count.

### G2 — Original-post sentences/phrases + bio (21 bases × T = 189 rows)

```
B01 Today I wanted to do something special.
B02 I’ve been in Bitcoin for many years now.
B03 And I’ve loved it.
B04 I’ve loved it.
B05 I want to have you all the chance to win 0.02 bitcoin ≈ $2,000.00 best of luck to you all.
B06 I want to have you all the chance to win
B07 best of luck to you all.
B08 Everything for the private key can be found within this message.
B09 Everything for the private key
B10 Address⬇️ showing proof of funds.
B11 Address⬇️ showing proof of funds. 9vw04
B12 Address showing proof of funds.
B13 showing proof of funds
B14 proof of funds
B15 private key
B16 do something special
B17 chance to win
B18 I love Bitcoin.
B19 I hope you enjoy my puzzle :)
B20 I love Bitcoin. I hope you enjoy my puzzle :)
B21 I want to have you all the chance to win 0.02 bitcoin $2,000.00 best of luck to you all.
```

Notes: B01–B11 are the post's sentences/lines verbatim (curly
apostrophes as transcribed; T4/T5 generate the straight/dropped
forms). B12 and B21 are the two symbol-drop variants: the only
sentences containing a non-ASCII symbol (`⬇️`, `≈`) also appear
without it, single-spaced — a typist reproducing the passphrase
would plausibly drop a decorative arrow/approx sign, whereas the
curly apostrophe is already covered by T4. B04, B06, B09, B13–B17
are the natural sub-phrases (clause boundaries only — no arbitrary
substrings). B18–B20 are the bio and its halves; B18/B20 are the
chronologically most plausible passphrases in the whole list.

### G3 — Full-post templates (8 rows, no transforms)

Definitions (exact strings; `P1'` is P1 with U+2019→U+0027):

```
P1 = Today I wanted to do something special. I’ve been in Bitcoin for many years now. And I’ve loved it. I want to have you all the chance to win 0.02 bitcoin ≈ $2,000.00 best of luck to you all. Everything for the private key can be found within this message.
L2 = Address⬇️ showing proof of funds. 9vw04
L3 = bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v
F01 = P1 + "\n\n" + L2 + "\n\n" + L3
F02 = F01 + "\n"
F03 = P1' + "\n\n" + L2 + "\n\n" + L3
F04 = P1 + "\n" + L2 + "\n" + L3
F05 = P1 + " " + L2 + " " + L3
F06 = P1 + "\n\n" + L2
F07 = P1
F08 = P1'
```

The whole message as passphrase is the most literal reading of the
post's claim; only paragraph-joining and apostrophe form vary.
Mirror/case transforms are excluded here: nobody memorises a
reversed or uppercased 300-char post as a brainwallet passphrase,
and including them would pretend otherwise.

### G4 — Hint phrases, extension tier (24 bases × T = 216 rows)

Labelled separately so the CI report can distinguish "original post
only" (G1+G2+G3+G5) from "including later hints" (G4). These
phrases postdate the key's 2021 funding by even more than G2, so
their prior is lowest; they are included because "Brian"/rainbow
vocabulary is the hypothesis's main evidence and the phrases are
its natural passphrase candidates.

```
C01 I don't really like rainbows.
C02 I don't like rainbows.
C03 Everything else is in the post
C04 All the clues are in the post
C05 you just aren't looking hard enough.
C06 Every word is a clue
C07 look in the mirror
C08 sometimes you just need to look in the mirror
C09 It's there you just need to find the small thing everybody has overlooked so far
C10 just your Brian
C11 Nope just your Brian and everything in the post
C12 baby step giant step
C13 Daniel shanks
C14 Daniel Shanks
C15 Rainbow table my friend 😊
C16 Rainbow table
C17 Rainbow table my friend
C18 I don't like rainbows is a hit
C19 the spelling is incorrect on purpose
C20 The main idea of this is not taking things at face value.
C21 Grind
C22 Brian
C23 brain
C24 WIF
```

Apostrophes here are straight (U+0027) as recorded in `HINTS.md`;
T4 generates the curly forms. C17 is the emoji-drop variant of C15,
mirroring the B12/B21 rule. C13 keeps the author's lowercase
"shanks"; C14 is the corrected form, included once because a name
is the one place an author might have typed it correctly in a
passphrase while posting it lowercase.

### G5 — Token concatenations (4 templates × 21 B-bases = 84 rows)

For each B01–B21 identity string `B`, exactly:
`9vw04 B`, `B 9vw04`, `9vw04B`, `B9vw04` (single space where shown).
Justification: the token sits in the post as a separate element;
if the passphrase combines phrase + token, these are the four
placements. No transforms, no G4 concatenations, no other pairings
— arbitrary concatenation is where boundedness dies.

### Exclusions (deliberate, with reasons)

- **Grid-derived strings** (rows, digit layer, skip subsequences):
  that is hybrid 1 (agent 025), a different hypothesis with its own
  seats; mixing it in would make a negative result uninterpretable.
- **Other hashes/KDFs** (double-SHA256, SHA256 of hex, PBKDF2,
  scrypt, Electrum/BIP39 derivations, salts): the classic
  brainwallet construction is single SHA256; each extra KDF
  multiplies the list and blurs which claim was tested. A later
  seat may pre-register one KDF variant as its own list.
- **Dictionary/wordlist passphrases, leet, synonyms, corrected
  grammar, word permutations, arbitrary substrings/concatenations:**
  unbounded; a failure against them proves nothing and a search
  through them is the "Grind" the pre-registration exists to prevent.
- **Metadata** (post ID `1870319691295764655`, URL, dates): not
  "within this message"; the author pointed at the message text.
- **Address/handle variants** beyond A13–A17 (checksummed-case,
  `x.com/...` forms): no textual basis in the post.

## Count

| Group | Bases/templates | Rows |
|---|---|---|
| G1 atoms | 19 × 5 (U) | 95 |
| G2 post phrases + bio | 21 × 9 (T) | 189 |
| G3 full-post templates | 8 | 8 |
| G4 hint phrases (extension) | 24 × 9 (T) | 216 |
| G5 token concatenations | 21 × 4 | 84 |
| **Total generated rows** | | **592** |

Unique candidates after exact-byte dedup: **≤ 592** (duplicates are
expected, e.g. lowercase of A01/A15/A19, T1 of bases without a
terminal period). The CI seat reports the exact unique count; that
count, not 592, is "candidates checked". Either way this is a
trivial single CI job — the bound is epistemic, not computational.

## Candidates checked

0. No candidate was hashed or checked in this seat, per assignment
and the CI-only law.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

The pure text-passphrase brainwallet is now falsifiable in one
bounded CI run: 592 generated rows (≤592 unique) covering the
post's atoms, sentences, sub-phrases, full text, token
concatenations, and a separately-labelled hint-phrase extension,
under a fixed 9-transform canonicalisation (case, terminal period,
apostrophe form, mirror) with exact Unicode code points specified.
Inclusions follow the author's own pointers ("within this
message", "every word is a clue", mirror, token-twice, bio);
exclusions (grid strings, other KDFs, dictionary/grind space,
metadata) keep the test interpretable. Expected outcome, given
agent 025's BSGS/chronology objections, is negative — which would
kill this list only, demote the pure brainwallet further, and
leave the grid hybrids as the live hypotheses.

## Next step

1. CI seat: implement the generator exactly as specified
   (canonicalisation §1–5), dedup by bytes, check
   `SHA256(candidate)` against the pubkey oracle, and report
   generated rows (592), unique candidates checked, and hits —
   split G4 from G1+G2+G3+G5 in the report. No candidate strings
   or digests in logs; a hit prints only its ID and goes to the
   owner in chat.
2. If negative: do not extend this list ad hoc. Any follow-up
   (e.g. one alternative KDF, or grid-extracted passphrases from
   the skip-cipher seats) gets its own pre-registered seat file.
