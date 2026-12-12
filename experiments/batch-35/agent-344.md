# Agent 344 — Deliberate-spelling-error positions formalisation (Batch 35)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Formalisation only:
no local run, no candidate generated/checked/printed, no extraction
performed, no author contact, no shared file edited, no commit from
this seat. The optional script
`tools/ci/check_344_spelling.py` is pure-stdlib,
counts-only, capped, and is for CI; it was **not run locally**.
Counts in this file are hand counts / closed-form combinatorics.

Sources read: `HINTS.md`, `PUZZLE.md`, transcripts
`sources/gemfinderofx-2025-01-09.md`,
`sources/gemfinderofx-2025-01-13-1878634169410203733.md`,
`sources/gemfinderofx-2025-01-13-1878635172754788512.md`, the full
transcript corpus (for the anomaly background), seat 336
(typography), `agents/ROSTER4.md` Batch 35.

## 0. Null first

**H0: the errors carry no extractable payload.** They are some mix of
genuine informal typing/autocorrect, a joke the author then owned
("the spelling is incorrect on purpose 😉", 2025-01-13), and at most a
pointer saying "notice this / don't take spelling at face value".
Seat 336 already established the corpus baseline: one human typing
informally on a phone-like client, inconsistent terminal periods and
capitalisation, smart punctuation throughout — and warned that
declared deliberate misspellings contaminate any error-based
inference. This seat formalises what would have to be true for the
errors to be more than that, and prices it. Headline: **H0 in its
broad form (no payload) is the leading class; the declaration moves
weight from "pure accident" to "deliberate flavour / marker", not to
"signal".**

## 1. Catalogue: error tokens, types, positions

### 1.1 Tier 1 — author-salient errors (the named three types)

| # | Date | Observed → intended | Type | Locus in word | Word idx in sentence | Δlen |
|---|---|---|---|---|---|---|
| E1 | 2025-01-09 | `Brian` → `brain` | adjacent transposition (`a`/`i`, word positions 3–4) + capitalisation | 3 | 4 of 9 ("Nope just your **Brian** and everything in the post") | 0 (5→5) |
| E2 | 2025-01-13 | `hit` → `hint` | deletion of `n` (intended position 3) | 3 | 7 ("I don't like rainbows is a **hit**") | −1 (4→3) |
| E3 | 2025-01-13 | `hit` → `hint` | deletion of `n` (intended position 3) | 3 | 3 of its sentence ("And another **hit** was…") | −1 (4→3) |
| E4 | 2025-01-13 | `imagine` → `image` | insertion of `in` before final `e` (observed positions 5–6); also article `a imagine` for `an image` | 5 | 6 of its sentence ("…was a **imagine** of Daniel shanks…") | +2 (5→7) |

4 tokens, 3 types, 3 distinct intended words. Every intended word is
semantically recoverable with zero ambiguity in context — a solver
never has to guess what was meant. That transparency is itself
evidence about function (§3): payload encodings usually preserve the
surface or hide the locus; these advertise it.

Coincidences available for cherry-picking, recorded so they cannot
later be presented as discoveries: the deleted letter is `n` (×2),
the inserted letters are `in`, the transposed pair contains `i`;
`hit` is itself an English word, `Brian` a proper name, `imagine` an
English word. All three are also exactly the outputs autocorrect /
autocomplete produce for `brain` / `hint` / `image` on a phone —
the natural-error explanation needs no extra machinery.

### 1.2 Tier 2 — same-post orthographic anomalies (scope-ambiguous)

- E5: `Daniel shanks` — capitalised first name, lowercase surname,
  same sentence as E3/E4.
- E6: `the spelling is incorrect on purpose` — lowercase `the`
  immediately after a full stop, **in the declaration post itself**.
  Either a specimen of the claim, or proof the author's baseline
  really is this loose. The text cannot distinguish those.
- Missing commas / terminal periods in the same posts (seat 336
  catalogue): background rate, not countable as discrete errors.

### 1.3 Tier 3 — corpus background (not errors in scope)

`have you all the chance`, `Bitcoin`/`bitcoin` in one post,
`Address⬇️` with no space, `0 ( zero )` spacing, lowercase `ai`,
`so so close`, frequent omitted terminal periods (seat 336 §2). Any
formalisation that counts Tier 1 must state why Tier 3 is excluded;
"the author declared Tier 1" is the only non-circular reason, and it
depends on the scope question next.

### 1.4 Scope of the declaration — three readings, undecidable from text

"Also the last hint. the spelling is incorrect on purpose 😉" was
posted minutes after the E2–E4 post (archive captures 02:44 and
02:48 UTC, 2025-01-13) and four days after E1. Readings:

- **S1 (narrow):** refers to the immediately preceding post only
  (E2, E3, E4, maybe E5). `Brian` is then undeclared — possibly a
  genuine autocorrect the author later enjoyed.
- **S2 (retrospective):** covers all spelling so far, including E1.
- **S3 (general licence):** "spelling" as a standing rule — nothing
  orthographic is at face value, including the token `9vw04` and its
  lowercase/`0`. The author re-posted a screenshot of this note on
  2026-11-21 in reply to the Base58 objection, with "not taking
  things at face value" — that reuse supports S3 as the author's
  *later* framing, whatever the original scope was.

No extraction claim may silently pick the scope that makes it work;
scope is a free parameter and counts in the multiplicity budget (§4).

## 2. Formal classes

Four classes, mutually exclusive by *primary* function. (A marker
that also encodes a number is class A; flavour that happens to sit
on an important word is still D unless the placement is systematic.)

### Class A — Signal positions (payload in the locus/type)

The error's position or type encodes a value: locus in word (3,3,3,5),
word index, character offset, Δlen (0,−1,−1,+2), deleted/inserted
letter identity, transposition-vs-deletion-vs-insertion as an
instruction (swap / drop / insert — e.g. an operation to apply to
grid, token, or WIF text), or case change as a bit. Requires: a
pre-stated mapping from one uniformly-defined observable per token
to a target domain (grid row/column, WIF position, skip N, shift),
applied to all tokens in a stated order and scope. Sub-variants
(A-num: numeric locus; A-op: operation type; A-letter: missing/
inserted letter) are separate hypotheses for multiplicity purposes,
not one hypothesis with three chances.

### Class B — Acrostic / extraction (payload in the letters)

Letters taken from the error words (first, last, locus, missing,
inserted, capitalised) in some order spell or select something.
Requires: pre-stated slot rule (same slot for every token), order,
subset, and target check, plus matched controls (§5). With 4 tokens
the raw material is at most a 4–8 letter string — too short to be a
key fragment by itself, so B is only meaningful as a selector/index
into another structure, which multiplies its free parameters.

### Class C — Error-as-marker (pointer, no payload)

The deliberate error flags *which* word/hint/post matters, or flags
the meta-lesson "spelling is not literal here". Placement is the
whole signal: `Brian` marks the no-software claim, `hit` marks the
two sentences the author calls hints, `imagine` marks the Shanks
image. Note the self-referential neatness: the word for "hint" is
itself misspelled in the sentences identifying the hints — exactly
what a marker/joke design produces, and unnecessary machinery for a
payload design. C predicts errors on semantically load-bearing
words, transparent intended readings, and a declaration drawing
attention to them — all observed.

### Class D — Pure flavour / author error (no function)

Genuine typos/autocorrect, retroactively claimed as deliberate
(face-saving, humour, anti-literal theme), or deliberate silliness
with no pointer or payload function. D predicts: errors of the
autocorrect-shaped kinds observed, Tier-2/3 anomalies at similar
rates in non-hint posts, no positional regularity beyond chance,
and a declaration that is itself sloppily typed (E6 — observed).

## 3. Priors (judgement, stated so they can be audited)

| Class | Prior | Reasoning |
|---|---|---|
| D flavour / author error | **45%** | Base rate: informal phone typing (seat 336) + autocorrect-shaped errors + E6 in the declaration itself. The declaration is cheap to make after the fact and the author has form for reframing ("not at face value", 2026-11-21). |
| C error-as-marker | **30%** | The declaration calls itself "the last hint" — noticing is presented as progress. Errors sit on load-bearing words and `hit` repeats consistently, which pure accident explains less well. C needs no hidden machinery. |
| A signal positions | **15%** | Possible in a puzzle that also claims skip ciphers and maps, but: only 4 tokens, loci are mostly forced by the word (`hint`→`hit` has one natural deletion), no worked example, and every numeric reading needs a chosen target domain. |
| B acrostic / extraction | **10%** | Shortest payload, most free parameters (slot × order × subset × scope), and the letters on offer (`B`, `h`, `h`, `i`, `n`, `in`…) are exactly the cherry-pickable kind §4 prices. |

Sensitivity: even doubling A+B at D's expense (D 25 / C 30 / A 27 /
B 18) leaves "no payload" (C+D) at 55%. The declaration mainly
transfers weight D→C; treating it as evidence *for payload* is the
error this seat exists to prevent. These priors move no
construction-direction weight (K/P/N): spelling function is
orthogonal to how the key was made. LR = 1 there.

## 4. Multiplicity control — how much cherry-picking is available

Closed-form counts (script asserts these in CI; caps in script):

- Non-empty subsets of Tier-1 tokens: 2⁴−1 = **15** (Tier 1+2, 6
  tokens: 2⁶−1 = **63**). Orderings: 4! = **24** (6! = 720).
- Position definitions per token, all defensible a priori: (1) word
  index in sentence, (2) word index in post, (3) character offset in
  post, (4) character offset in sentence, (5) error locus in word,
  (6) observed word length, (7) intended word length, (8) Δlen,
  (9) sentence index, (10) post ordinal. Choosing **one definition
  uniformly** for all tokens = 10 candidate sequences. Choosing a
  definition **per token** (the cherry-pick) = 10⁴ = **10,000**
  sequences (10⁶ = 1,000,000 with Tier 2). The gap between 10 and
  10,000 is the whole multiplicity problem in one line.
- Class-A upper-bound search space: subsets × orderings ×
  per-token definitions = 15 × 24 × 10,000 = **3,600,000**
  combinations, before choosing a target domain (grid row, grid
  column, WIF position, skip N, shift amount, …; ≥6 plausible) and
  before scope S1/S2/S3 (×3). Any "the positions give X" claim that
  searched this space and reports only X has ~10⁷ implicit trials;
  a match needs to beat that, not merely exist.
- Class-B: 6 defensible letter slots per token (first observed, last
  observed, locus observed, first intended, last intended,
  missing/inserted/transposed letter) → 6⁴ = **1,296** slot
  assignments, ×24 orderings = **31,104**, before subset/scope/case
  choices. With that many 4-letter strings on offer, some will look
  like initials, fragments, or pronounceable codes by chance; a
  readable output is the null expectation, not a discovery.
- Repeated `hit` (E2=E3) is not two independent data points for
  type/locus purposes: effective distinct types = 3. Claims must
  state whether they count tokens (4) or types (3) and not switch.

**Rule:** an extraction/signal claim is admissible only if it
pre-registers scope (S1/S2/S3), token set, one uniform observable
definition, order, and target domain — i.e. it spends from the "10
sequences" budget, not the "3.6M combinations" budget — or it
corrects for the full space it actually searched.

## 5. Matched controls (mandatory for any A/B claim)

No A/B claim from this material is valid without all of:

1. **Corrected-text control:** same rule applied to the same posts
   with errors corrected (`brain`, `hint`, `image`). If it "works"
   there too, the errors contributed nothing.
2. **Permutation control:** error types/loci shuffled among the same
   words (preserving counts), rule re-applied; report the null
   distribution of the claimed statistic, not one shuffle.
3. **Corpus control:** same rule on Tier-3 anomalies / other author
   posts with matched anomaly counts. If non-hint posts yield
   equally good "signals", the hint-post result is base rate.
4. **Statistic defined before looking:** what counts as a hit
   (exact string? pronounceable? lands on a named grid feature?)
   fixed in advance, with the §4 trial count as the denominator.

This seat makes no extraction claim, so no control was run; the
controls are the gate for any future seat that does.

## 6. Falsifiers / discriminators per class

| Class | Would falsify or strongly downgrade | Would upgrade |
|---|---|---|
| A signal | Author breakdown describing the misspellings as joke/marker only; a pre-registered uniform rule failing its §5 controls; same error types at same loci in clearly non-hint author text | Author worked example using an error locus; pre-registered rule beating all controls at the §4-corrected threshold |
| B acrostic | As A; plus any readable output also arising under permutation control at comparable rate | As A, with the output independently naming a structure (not merely being readable) |
| C marker | Errors shown to sit on semantically empty words as often as load-bearing ones across a larger author corpus; author stating a positional payload | Author breakdown confirming "notice the spelling" as the point; future deliberate errors again on load-bearing words only |
| D flavour | Author worked example of payload/marker function; positional regularity surviving §5 controls (which would move weight to A/B, not merely dent D) | Author admitting a typo; identical autocorrect errors (`Brian` for `brain`) in the author's non-puzzle writing |

Non-falsifiers, recorded to prevent misuse: silence in the promised
breakdown (absence of mention ≠ denial, unless the breakdown
explicitly covers spelling); the mere existence of a readable
acrostic or a neat number sequence (§4 shows both are expected
under H0); the 2026-11-21 repost of the declaration (supports S3
framing, discriminates C/D from pure accident, says nothing for
A/B specifically).

## 7. Verdict

Catalogue: 4 Tier-1 tokens / 3 types (`Brian` transposition+case,
`hit`×2 deletion of `n`, `imagine` insertion of `in`), 2 Tier-2
same-post anomalies, Tier-3 background per seat 336; declaration
scope S1/S2/S3 undecidable, later author framing favours S3.
Priors: **D 45 / C 30 / A 15 / B 10** — no-payload (C+D) 75%.
Cherry-pick space is ~3.6M combinations for class A and ~31k for
class B before domain/scope choices, so unregistered extractions
from this material are worthless by construction; admissible claims
must pre-register a uniform rule and pass the four matched controls
in §5. No candidate was generated or checked; hits remain 0.
