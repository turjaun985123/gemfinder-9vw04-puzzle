# Agent 025 — "Brian" = brain: brainwallet vs grid-construction

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.

## Hypothesis

Agent 015 established that "Brian" (2025-01-09, "Nope just your Brian
and everything in the post", answering that no software is needed) is
a deliberate one-edit pun on "brain", one of exactly three distinct
deliberate misspellings (`Brian`, `hit` x2, `imagine`), later covered
by "the spelling is incorrect on purpose" (2025-01-13). In Bitcoin
vocabulary "brain" + the repeatedly hinted rainbow table suggests a
**brainwallet**: private key = SHA256(passphrase) (the classic
bitaddress-style construction), where the passphrase is material
found in the post, per "Everything for the private key can be found
within this message" (2024-12-21). Rainbow tables are classically a
password/brainwallet-cracking tool, and Daniel Shanks / baby-step
giant-step (BSGS) was called "very important here" (2025-01-13).

This seat tests coherence only: does the full author hint set fit
(a) a brainwallet whose passphrase is in the post, better than
(b) a grid-construction, where the 21x50 grid (Batch 01: fixed
26-letter cycle, structured digit layer, colour a pure function of
letter) encodes the key or an intermediate form of it? No candidate
passphrase was hashed or checked in this seat; that is for a later
CI seat with a pre-registered list.

## Method

Read `README.md`, `PUZZLE.md`, `HINTS.md`, every transcript in
`sources/` (26 posts), `experiments/batch-01/README.md`,
`experiments/batch-02/README.md`, and `agent-015.md` in full.
Each hint was scored for fit under both hypotheses, with mechanism
(not just vocabulary) as the criterion: what operation the hint
names, what input that operation needs, and whether the puzzle
supplies that input. Passphrase material was inventoried from the
post text only, without constructing or testing any candidate key.

## Evidence

### 1. The two mechanisms, stated precisely

- **Brainwallet.** `k = SHA256(passphrase bytes)`, WIF is then just
  the Base58Check encoding of `k`. Solving = guessing the exact
  passphrase bytes. A dictionary/rainbow attack enumerates candidate
  passphrases, hashes each, derives the pubkey/address, compares.
- **Grid-construction.** The grid's digit layer (525 digits,
  near-uniform marginals but decisively structured: no equal digits
  at lags 1-3, steps dominated by +/-3/+/-4, letter P restricted to
  digits {0,1,6,7,8} — Batch 01) encodes the scalar, the WIF, or an
  intermediate string, possibly via the hinted fixed-interval skip
  cipher (2026-03-01). Solving = finding the extraction rule.

### 2. Hint-by-hint fit

| Hint | Brainwallet fit | Grid fit |
|---|---|---|
| "just your Brian", no software (2025-01-09) | Strong pun fit: key held in the brain / memorised passphrase. But literally false: nobody computes SHA256 by brain; deriving WIF/address from a passphrase needs software. | Weaker pun fit ("just think"), but literally closer: a skip/extraction rule can be applied by eye and paper. |
| Rainbows / rainbow table, repeated, "main thing is utility of the repeated hints 🌈" (2024-12-22 … 2026-12-08, chain diagram H/R1-R3) | Strong vocabulary fit: rainbow tables crack password hashes, brainwallets are the Bitcoin instance. **Mechanism mismatch:** a rainbow table inverts a known hash output via hash/reduction chains. Here no hash of anything is exposed — the target is a pubkey `039d7ce8…3475b` / P2WPKH address. `k = SHA256(p)` is itself secret; there is no hash value to look up, and no reduction function defined on an EC point. What actually attacks a brainwallet given only an address is a dictionary enumeration (hash each guess, EC-multiply, compare) — calling that a rainbow table is loose. | Also loose, differently: a precomputed baby-step table (below) is a lookup table, and the grid itself is literally a coloured table. Neither is a hash/reduction chain either. |
| Daniel Shanks / BSGS "very important here" (2025-01-06, 2025-01-13) | **Incoherent.** BSGS solves `P = kG` in O(sqrt N) only when `k` is known to lie in an interval of size N. A brainwallet scalar is a hash output, uniform over ~2^256; hashing destroys any interval structure in the passphrase. BSGS against it is ~2^128 work — no better than generic discrete log. There is no layer of a pure brainwallet for BSGS to act on. | Coherent in principle: if the grid fixes most of the scalar/WIF and leaves a contiguous unknown chunk, `k` lies in a known interval and BSGS (with its baby-step lookup table — a possible source of the "table" language) is exactly the tool. No reduced range has been published (`PUZZLE.md`), so this needs the grid to supply the bounds. |
| "Every word is a clue… look in the mirror" (2025-01-04) | Good fit: the post's words are the passphrase material; mirror = reversed passphrase/reading. | Partial: mirror fits reading the grid backwards; "every word" does not — the grid has no words. |
| Skip cipher: "Every Nth character… fixed interval skip cipher hidden in the sequence" (2026-03-01) | Poor fit for a text passphrase. Only fits a hybrid (below) where the passphrase is extracted from a sequence. "The sequence" most naturally names the grid. | Strong fit: the grid is the only long character sequence in the post. |
| Token `9vw04`, each of 5 chars twice in the "private key example", `0` "appears as is in the WIF" (2025-01-02, 2026-11-16), BINGO on lowercase-vs-grid (2026-11-27) | Unexplained. Under a brainwallet the WIF is whatever the hash gives; the author could only have noticed the twice-each property after the fact (Batch 02/017: P ≈ 9.4e-5 for each-char-twice — noticeable, not designable without searching passphrases for it), and `0` cannot appear in a Base58 WIF at all, so the author's claim is simply wrong/loose. | Partially explained: `0` and lowercase are native to an intermediate form (grid digits + derived lowercase) before WIF encoding. Notably, when asked on 2026-12-08 whether the `0` sits in the final WIF or an intermediate form, the author answered "Rainbow table my friend 😊" — deflecting, but the intermediate-form question is at least askable under grid-construction and meaningless under a brainwallet. |
| "Grind" (2026-02-13); "a little bit of understanding with math would be helpful (ai can do it…)" (2026-11-24) | Fits dictionary grinding over passphrase variants. Contradicts "no software" under both hypotheses. | Fits grinding extraction parameters / BSGS. Same contradiction. |
| "the small thing everybody has overlooked" (2025-01-05); Shanks meme "PPL OVERLOOK THE OBVIOUS" | Fits: the overlooked thing is that the passphrase is sitting in the post. | Fits equally: overlooked lowercase/`0`/colour set {G,M,N,O}. Non-discriminating. |
| Spelling puns flag brain + rainbow-hint + Shanks-image together (015) | The trio brain/rainbow/hit is password-cracking vocabulary; this is the brainwallet hypothesis's best evidence — as vocabulary. | The same trio reads as generic search vocabulary (a "hit" is what any table/BSGS search produces). |
| Address funded 2021-01-05, spends 2021/2024, puzzle posted 2024-12-21 (`PUZZLE.md`) | Slight fit: a long-held brainwallet later turned into a puzzle. But then the passphrase predates the post, so post-specific phrases ("Today I wanted to do something special") cannot be it; only generic material ("I love Bitcoin", bio) could. | Also fits: author encodes an existing key into a grid in 2024. Encoding a known scalar into structured digits is straightforward; no pre-dating constraint on the grid. |
| Elaborate structured grid itself | Unexplained cost: under a pure text-passphrase brainwallet the grid is a decoy, yet its digits are generated with real structure (lag/step/P-restriction anomalies, Batch 01). Decoys can be generated, but structure that specific usually means a generator with a payload or a seed. | Explained: structure is the payload or its generator fingerprint. |

### 3. The BSGS problem is the discriminator

Rainbow-table language is loose under both hypotheses (no hash
target exists; a baby-step table is not a rainbow chain). "Brian"
is a pun under both. But BSGS is a precise algorithm with a precise
precondition — a bounded interval for `k` — and the author named
its creator, called it "very important", and separately shows
textbook-level awareness (the H/R1-R3 chain diagram, 2026-12-08).
A brainwallet scalar provably has no interval. Either (i) BSGS is
mechanism and the key is interval-structured, which kills the pure
brainwallet; or (ii) the author's hint vocabulary is pun/metaphor
throughout ("not taking things at face value", "even if technically
not 'correct'", 2026-11-21), in which case BSGS carries no
mechanistic weight and neither, by the same licence, does "rainbow
table" or "Brian". The brainwallet reading needs (ii) for BSGS but
(i)-style literalness for rainbow/Brian. That selective literalness
is its main incoherence. The grid reading needs the reverse
selection (BSGS/skip literal, Brian/rainbow metaphorical), which is
at least consistent with which hints are repeated most mechanically
(skip cipher, table images) vs. which arrive as jokes (Brian, hit,
imagine, BINGO).

### 4. Hybrids that reconcile more of the set

1. **Grid-extracted passphrase -> SHA256 -> key.** Skip cipher over
   the grid (or post text) yields a passphrase string; brainwallet
   hash gives `k`. Reconciles Brian, rainbow-as-dictionary, skip,
   grid structure, "everything in the post". BSGS still dead.
2. **Grid-encoded scalar with an unknown interval chunk + BSGS.**
   Reconciles BSGS, table-as-baby-steps, skip, grid, `0` in an
   intermediate form. Brian/rainbow demoted to puns.
3. **Pure text passphrase, grid as decoy/seeded filler.** Reconciles
   Brian/rainbow/every-word; leaves grid structure, skip, BSGS
   unexplained.
4. **Pure grid WIF extraction.** Leaves Brian/rainbow/every-word as
   decoration.

### 5. Passphrase material present in the post (inventory only)

Tier 1 — in the original 2024-12-21 post itself, so covered by
"everything… within this message":

- Full post text as transcribed, and its byte-level variants
  (curly `I’ve` vs straight apostrophe, `≈`, `⬇️` emoji, line
  breaks, trailing periods) — each variant is a distinct passphrase.
- Individual sentences/phrases: "Today I wanted to do something
  special", "I've been in Bitcoin for many years now", "And I've
  loved it", "I want to have you all the chance to win",
  "best of luck to you all", "Everything for the private key can be
  found within this message", "Address showing proof of funds"
  (with/without the arrow emoji).
- Short strings: `9vw04` (also repeated, and the Batch 02 repair
  `9vwo4`), `0.02 bitcoin`, `$2,000.00`, `0.02`, `2000`, the prize
  address `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v` itself.
- Bio: "I love Bitcoin. I hope you enjoy my puzzle :)" and its
  halves; handle `GemfinderOfX` (and the Jan-2025 handle
  `IrrationalLibs` noted in `sources/` provenance).
- Grid-derived strings as passphrase material: rows, columns,
  letter-cycle string, digit string, skip subsequences — unbounded
  until an extraction rule is fixed (hybrid 1).

Tier 2 — in later hint posts, so only usable if "everything in the
post" is read loosely: "I don't really like rainbows" /
"I don't like rainbows", "Daniel shanks", "baby step giant step",
"Brian" / "brain", "look in the mirror", "Grind", "WIF", the mask
`******9vw04********************9vw04`.

Warning for the checking seat: Tier 1 alone explodes combinatorially
once case/punctuation/apostrophe/emoji variants and concatenations
are allowed. An unbounded variant space makes the brainwallet
hypothesis unfalsifiable — any failure can be met with "wrong
variant". The list and its canonicalisation rules must be
pre-registered and bounded before any CI check, and a negative
result then only kills that list, not the hypothesis.

## Candidates checked

0. No passphrase was hashed, no candidate key constructed or tested
in this seat, per assignment.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

The brainwallet hypothesis is coherent as a vocabulary/pun layer —
Brian + rainbow table + "hit" + "every word is a clue" is exactly
password-cracking language, and agent 015 showed the puns are
deliberate — but incoherent as a literal mechanism: a rainbow table
has no hash target to invert here, BSGS has no interval to act on
for a hash-derived scalar, the skip-cipher hint names a sequence
the text-passphrase reading doesn't have, and the structured grid
becomes an unexplained decoy. Grid-construction explains more hints
mechanically (skip cipher, digit structure, `0`/lowercase in an
intermediate form, BSGS if the grid bounds the scalar) at the cost
of demoting Brian/rainbow to metaphor. Best reconciliation is a
hybrid — grid-extracted passphrase hashed brainwallet-style, or
grid-bounded scalar finished with BSGS — not a pure text-passphrase
brainwallet. Pure brainwallet: plausible, ranked below both
hybrids; not killable by reasoning alone, only by a bounded
pre-registered candidate check.

## Next step

1. A CI seat checks a **pre-registered, bounded** Tier-1 passphrase
   list (exact strings above, with a fixed small set of
   apostrophe/case/punctuation canonicalisations declared in
   advance) as `SHA256(passphrase)` against the pubkey oracle in
   `tools/verify.py`; report list size, candidates, hits. No
   open-ended variant grinding.
2. In parallel, skip-cipher seats should report whether any
   extraction yields a readable passphrase-like string (hybrid 1)
   vs. a scalar-like digit string (hybrid 2) — that output type is
   the cleanest discriminator between the hybrids.
3. A later seat should record what the author-endorsed
   privatekeys.pw puzzle page actually says, since its framing
   (enumerated keys vs. brainwallets) may discriminate; not checked
   here.
