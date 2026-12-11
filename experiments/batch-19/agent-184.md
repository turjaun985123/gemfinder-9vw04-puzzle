# Agent 184 — Assume the token is misdirection: strongest token-free mechanism

Seat 184/200, batch 19 (adversarial fresh eyes). Sources: README,
PUZZLE, HINTS, agents 091/097/099, agent 140 + batch-14 README,
batch 11–18 READMEs. No local run (CI only); script
`tools/ci/check_184_adv.py`, cap 20,000, counts/hits only.
Candidates checked by this seat locally: 0. Hits: 0 so far;
programme 180/200, hits 0, NOT SOLVED.

## Hypothesis (adversarial premise)

`9vw04` is a decoy: it cannot appear literally in a Base58 WIF
(`0` excluded), the 36-char mask is not a WIF, and batch 14 demoted
the mask-middle preimage (the only mechanism that *needs* the
token twice) to weak (agent 140; batch-14 CI 48829504424 green,
real 9,304 / controls 36,848, hits 0). Under this premise the
author's repeated token statements are the declared
misspelling/negation device pointed at solvers, and the real
pipeline uses only grid + grey map — the one hint (2026-12-11,
grey numbers are a map: which characters, in what order) that is
falsifiable, late, and token-free.

## Best case: the strongest token-free mechanism

**Grey-map extract → direct hash → scalar (brainwallet hybrid),
with the whole grid as passphrase as its degenerate form.** It is
the only token-free mechanism that simultaneously:

1. uses the author's latest, most specific hint as stated
   (selection + order, not shifts);
2. solves the length problem — 20 grey digits cannot naturally
   yield 51/52 WIF chars (agent 097 §D: principled lengths
   10/20/36/40/72/80), so a hash/KDF step is the only principled
   20→key route (agents 091 row 4, 099 hypothesis 1/3);
3. fits the hint vocabulary without the token: "Brian"
   (brainwallet), rainbow tables (they crack hashed passphrases),
   mirror (reversed extract), skip cipher (selection semantics);
4. is author-buildable with standard tools and solver-reproducible
   exactly — unlike a digit-payload/BSGS construction, which needs
   ≥~176 bits of contiguous constraint nobody has derived
   (agent 099; batch 18: Shanks NO-GO, ~117 bits short), and
   unlike a literal-WIF extract, which has never passed its gate
   (seat 074 literal_valid 0; batch 13 scan semantics hits 0).

The rival token-free mechanisms are weaker on their own terms:
digit payload (batch 15: generator unidentified, ciphertext/
fixed-width payload dead on shape, seat 149; a payload reading
also cannot explain why the author points at *grey* digits as a
map), grid passphrase from post vocabulary (852 listed passphrases
CI-dead, seat 071; survival un-swept since 2021 argues against
published weak sets), and direct scalar decodings of extracts
(no author vocabulary points at raw-integer readings).

## Census: what of the best case is already covered (proof of coverage)

| Lane | Covered by | Result |
|---|---|---|
| sha256(extract) E1, sha256d E3, cursor-advance pools×base×granularity×order×transform×mirror (960 combos) | batches 11–12 CI 48828011337 / 48828320151 | real 604, controls 2,198, hits 0 |
| Scan/next-matching/skip selection semantics → hash | batch 13 CI 48828781664 | real 6,035, controls 23,464, hits 0 |
| Mirror/dihedral readings → hash | batch 16 CI 48831647112 | ~37,565 checked, hits 0, mirror demoted imagery-only |
| Grey-only neighbour/index extracts → E1/E3 | seat 164 (batch 17 CI 48832907757) | hits 0 |
| Iterated sha256 chains 2..1000 on extracts | seat 165 (batch 17) | hits 0 |
| Whole-grid serialisations (10 forms) sha256/sha256d BE/LE; extended hashes on 3 forms | seat 072 (batch 08 CI) | 232 registered, hits 0 |
| Brainwallet wordlists, trivial/date/small scalars | seats 071/073/079 | 852 + 231,320, hits 0 |
| Literal-WIF extracts | seats 074/075/134 gates | gate_pass 0 / hits 0 |

So the *canonical* token-free mechanism — extract → SHA256 — is
dead as enumerated, with M/G/N/shuffled controls never beaten.
What remains unspent is exactly the encoding tail earlier seats
excluded by name: agent 033 excluded PBKDF2/scrypt/bcrypt as
"unbounded salt/parameter space, no hint"; agents 032/049 carried
"other hashes/KDFs, Electrum/BIP39 derivations, salts" as
untouched; agent 168 (batch 17) named salted/stretched
WarpWallet-style variants a surviving brainwallet shape. If the
token is decoy and the author used a *standard wallet tool* rather
than raw SHA256, this tail is where the key sits. That is the
testable residue; everything else token-free is either covered
above or unconstrained invention.

## Test (pre-registered, this seat's script)

`tools/ci/check_184_adv.py`, cap 20,000, no token/mask/repair
anywhere (post-text pool excluded precisely because it contains
the token):

- **Extracts/source (38 base → 152 shaped):** direct 6 (grey digit
  string, reversed, sorted asc/desc, O+digit pairs, digit+O pairs)
  + canonical cursor-advance 32 (pools grid-letters/pairs/digits/
  alphabet-cycle × base 0/1 × granularity digit/pair × order
  listed/sorted — batches 11–12 semantics, so extracts are the
  already-canonical set, only the encodings are new); shaping
  identity/lowercase × mirror M0/M1.
- **Whole-grid forms (12):** concatenated, newline-joined, digits,
  letters, pair-swap, column-major, per-row reversed, whole
  reversed, lowercase, digits/letters reversed, rows reversed.
- **Unspent encodings (≤24 offers/string):** sha512 halves,
  sha3-256, blake2s, blake2b-32, shake128/256-32; direct payload
  (utf8 BE/LE, decimal, hex, base36, base58 integer where valid);
  PBKDF2-HMAC-SHA512/2048 dklen-64 with salts `mnemonic` /
  `electrum` / empty → both halves + BIP32 master IL
  (HMAC-SHA512 "Bitcoin seed"); PBKDF2-HMAC-SHA256/10000;
  scrypt n=16384,r=8,p=1. WarpWallet construction (scrypt 2^18
  XOR PBKDF2-HMAC-SHA256/65536) on 4 core inputs/source with
  empty-email salts — labelled nonstandard, since the real
  construction salts with an email nobody has published.
- **Controls, identical pipeline, counts separate:** M, G, N anchor
  digits and shuffled grey (seed 20261211) for extracts;
  digit-shuffled grid (same seed) for whole-grid forms.
- **Accounting:** 152×5×≤24 + 12×2×≤24 + 20 WarpWallet
  = ≤18,836 offers < cap 20,000; truncated must be 0. Overlap
  honesty: extracts repeat batches 11–12 by design; novelty is
  solely the encoding lanes, and within-run duplicates are counted
  by the harness, never merged into a uniqueness claim.

## Reading rules (fixed before CI)

- **Hit in `real`/`grid_real`:** token-free mechanism confirmed;
  stop, report hit exists only, never print/commit the key
  (README law 4). Token statements reclassify as decoy/device.
- **Hit only in a control:** pipeline artefact or coincidence at
  ~2^-256-per-candidate odds — treat as harness bug until proven
  otherwise; do not claim a solve path.
- **Hits 0 everywhere (expected):** the token-free best case is
  dead in its canonical *and* standard-KDF forms. Remaining
  token-free space is then only (a) an extraction semantics
  outside batches 11–13/16/164, (b) nonstandard KDF parameters/
  salts (unbounded, untestable as a class), or (c) digit-payload
  constructions batch 15 already weakened. Under the adversarial
  premise that is near-fatal: a decoy token plus a standard-tool
  author leaves no specified mechanism standing, which itself is
  evidence *against* the premise — i.e. the token probably does
  carry information (filter/repair readings, agent 091 row 2),
  or the extraction function (agent 099's single unknown) is
  nonstandard in a way no seat has guessed.
- No post-hoc widening: other salts, iteration counts, or hash
  functions after a null are the multiplicity trap (seats
  060/075/092); revival requires a sourced parameter, not a sweep.

## Candidates / hits

- Checked locally: 0 (CI only). Registered offer bound: ≤18,836.
- Hits: 0 pending CI. Puzzle NOT SOLVED.

## Next

Coordinator: wire `check_184_adv.py` into batch-19 CI, report
real/control counts and verdict verbatim; apply reading rules
above. If null, batch 20 synthesis should record token-free
direct-hash as dead-as-enumerated including standard KDFs, and
the token-decoy premise as weakened by its own best case failing.
