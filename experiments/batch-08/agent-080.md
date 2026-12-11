# Agent 080 — Address HASH160 relations to map outputs

**Candidates checked: 0 locally (CI script written, not run). Hits: 0
known. NOT SOLVED.** Per seat orders the check runs in CI only:
`tools/ci/check_080_hash160.py`, counts/hits output only.

## Hypothesis

The lay model behind the rainbow hints (agent 031, reading 3: "address
= hash of the private key / of the post") in its most literal form:
some string already in hand — a grid stream, the token `9vw04`, a post
line, a colour-class sequence, or a grey-map output — is a HASH160
preimage of the witness program, i.e.
`RIPEMD160(SHA256(x)) == witness`, where `witness` is the 20-byte
program inside `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`. Weaker
forms: a lay variant (`RIPEMD160(x)`, `SHA256(x)[:20]`,
`SHA256d(x)[:20]`, reversed witness), or a direct byte relation
between the witness bytes and the grey digits / token / grid streams
that an author could have ground a key for.

## Why a full hit is a priori near-impossible — and would not spend

1. **Second-preimage bound.** The witness program is already fully
   explained: `HASH160(compressed pubkey 039d7ce8…3475b) == witness`
   (the script re-verifies this as its sanity gate; the raw pubkey is
   deliberately excluded from candidates so it cannot mask the
   prefix statistics). Any *other* `x` with the same HASH160 is a
   second preimage of a 160-bit hash: probability ≈ N/2^160 for N
   candidates tried. The author could not have crafted the grid/post
   to satisfy it after generating the key, and could not have chosen
   the key to satisfy it for a fixed grid string either — both
   directions are ~2^160 work.
2. **Even a hit would not give the key.** A P2WPKH spend needs a
   pubkey `P` with `HASH160(P) == witness` *and* a signature from
   `d` with `P = dG`. An arbitrary string preimage `x` is not a curve
   point and carries no `d`. It would prove authorial construction
   (and break HASH160), nothing more. The only preimage that matters
   is a candidate *pubkey*, and for those HASH160 equality is a
   strictly weaker, redundant oracle next to the exact pubkey
   comparison in `tools/verify.py` (agent 031, census row 1).
3. **What remains genuinely possible: partial relations.** Grinding
   keys until the witness program's first k bytes/nibbles match a
   chosen pattern (grey digits, token bytes) costs ~2^(8k)/2^(4k).
   A 2–3 byte or ~6-nibble prefix relation is author-feasible; a
   full 20-byte one is not. Hence the script reports best prefix/
   suffix byte and nibble match over all candidates, and direct
   substring relations — those, not the full hit, are the live test.

## Method (`tools/ci/check_080_hash160.py`, unrun locally)

- Decodes the bech32 address in pure Python (checksum verified),
  extracts version + 20-byte witness program; sanity-checks
  `HASH160(known pubkey) == witness` and exits nonzero if that fails,
  since every hit would then be meaningless.
- RIPEMD160 availability handled gracefully: uses `hashlib` if it
  passes the `abc` test vector; otherwise a pure-Python RIPEMD-160
  fallback, itself verified against three published vectors
  (`""`, `"a"`, `"abc"`) before use; if both fail it reports
  `ripemd160: unavailable`, checked 0, and exits nonzero rather than
  silently reporting zero hits. The source actually used is printed.
- Candidate preimages (deduplicated; per-category unique counts
  printed, no preimages printed):
  - `grid_streams`: flattened grid, rows/columns joined, letter-only,
    digit-only, pair streams — each as-is/lower/upper/reversed/
    space-stripped/+newline;
  - `grid_rows`, `grid_cols`, `grid_pairs`, `grid_chars`;
  - `grid_windows`: sliding windows of lengths 5/10/20/32/33/36/51/52
    over flat, letter-only and digit-only streams;
  - `letter_class`: for every letter, its digit sequence, pair
    sequence, digit-bytes, and pair-position encodings — this covers
    grey `O` (digits `10219675314392290314`), blue `M`/`G`, lavender
    `N`, and every other class uniformly;
  - `grey_map`: grey digits as-is/reversed, as raw bytes, packed
    nibbles and two-digit byte values; grey digits as indices into
    the grid letter cycle (from `T`), the flat grid, the pair list,
    rows and columns; cumulative-index walks over flat/pairs/letters/
    digits; grey sequence repeated/truncated to 52 chars;
  - `token`: `9vw04` variants, doubled, reversed, the 36-char mask
    example, address, pubkey hex, and the witness bytes themselves;
  - `post`: exact post lines, bio, and key hint phrases (mirror,
    rainbow, Brian, grey-map wording), joined variants;
  - `byte_encodings`: digit stream as byte values, letters as A=1 /
    A=0 bytes; `pubkey_like`: `02‖`/`03‖` + 32 bytes sliced from the
    digit-byte and letter-byte streams (HASH160 as pubkey-hash
    directly, the seat's literal question).
- Per candidate: full HASH160 hit, the four lay variants counted
  separately as `variant_hits`, and best common prefix (bytes and
  nibbles) / suffix (bytes) against the witness.
- Direct relations (12 boolean checks, count reported): grey digit
  sequence (and reversed) inside witness nibbles; witness nibble and
  decimal-digit sequences inside grid digits; token/grey ASCII inside
  witness bytes; witness head/tail bytes equal to grey digit values;
  witness bytes mapped through the grid letter cycle occurring in the
  letter stream; grey sequence equal to witness nibble head/tail.

## Interpretation guide for the CI output

- `hits: 0`, `variant_hits: 0` — the expected result; falsifies the
  literal "address = HASH160 of something in the post/grid" model for
  every string class above. Probability of a chance full hit is
  negligible, so any `hits ≥ 1` is a five-alarm result to report to
  the owner, not commit around.
- `best_prefix_bytes` 0–1 / `best_prefix_nibbles` ≤ ~4: consistent
  with chance over ~10^4 candidates (expected best nibble prefix
  ≈ log16(N) ≈ 3–4). `best_prefix_bytes ≥ 3` or nibbles ≥ 7 would
  exceed chance and suggest author grinding — escalate.
- `relation_hits`: short-pattern relations (5-byte token/grey inside
  20 witness bytes, decimal substrings in a 525-digit stream) can hit
  by chance; only a long relation (grey 20-digit sequence inside the
  40 witness nibbles, or witness nibbles inside grid digits) would be
  meaningful. The count alone does not say which fired — if
  `relation_hits > 0`, a follow-up seat should identify it before
  anyone reads meaning into it.
- `ripemd160: pure-python-fallback` is not a failure; results are
  identical, just slower. `unavailable` invalidates the run.

## Candidates / hits

Checked locally: **0** (script not run, per orders). Hits: **0**.
CI will print `checked_unique`, per-category counts, `hits`,
`variant_hits`, prefix/suffix maxima, and relation counts.

## Verdict

**Theory: dead as a key-recovery path, live only as falsification.**
HASH160 of grid/token/post strings equalling the witness program is
a 160-bit second-preimage event that would not yield `d` even if
found; the pubkey oracle already subsumes the pubkey-shaped case.
The seat's real value is (a) closing the lay-model reading of the
rainbow/address hints with an explicit check, and (b) the partial-
relation statistics, the one form of witness↔grid relation an author
could actually have engineered. Pending CI numbers; no conclusion
claimed until they exist.

## Next

- Run `tools/ci/check_080_hash160.py` in CI; record its JSON here.
- If prefix/relation statistics exceed chance, identify the exact
  candidate/relation in a follow-up seat before theorising.
- Otherwise close the HASH160-preimage line; effort belongs on
  forward candidate generation against the pubkey oracle (grey-map
  selection/order, skip cipher), where a hit actually spends.
