# Agent 031 — Rainbow table theory applied: hash of what?

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Theory seat only; no
candidates generated, no grind, no builds/tests.

## Hypothesis

The repeated rainbow hints ("I don't really like rainbows" 2024-12-22
and 2025-01-04; rainbow GIF confirmed 2026-11-16; rainbow-gradient
table + `#` plate 2026-11-24; "utility of the repeated hints 🌈"
2026-11-24; "Rainbow table my friend 😊" + textbook H/R1–R3 chain
diagram 2026-12-08) instruct a literal rainbow-table lookup. Test:
is there any hash value in this puzzle that a rainbow table could
invert, and would the recovered plaintext be (or yield) the private
key?

## Method

Formal requirements of a rainbow table, then an exhaustive census of
every hash (or hash-like) value the puzzle exposes, checking each
against those requirements. Sources: README, PUZZLE.md, HINTS.md,
batch-01/02/03 coordinator syntheses. No computation performed.

A rainbow table (Hellman 1980; Oechslin 2003) inverts `H` by
precomputing chains `p0 -H-> h0 -R1-> p1 -H-> h1 -R2-> ...` over a
defined plaintext space, storing only chain endpoints. Lookup
requires **all four** of:

1. a known hash function `H`;
2. a known, feasibly coverable plaintext space (charset/length/
   distribution — this is what the reduction functions `R1..Rk`
   map back into);
3. **the target hash value `h*` in hand** to look up;
4. the recovered plaintext being the secret sought (or yielding it).

It is a time–memory trade-off for *repeated* inversion of the same
`H` over the same space. For a **single** target, building the table
costs at least as much as enumerating the space directly; it only
pays if a suitable table already exists or many targets share it.

## Evidence

### Census of hash targets in this puzzle

Exposed values are only: the P2WPKH address
`bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`, the compressed pubkey
`039d7ce8…3475b` (exposed by pre-puzzle spends), the token `9vw04`,
the 21x50 grid, and the post text. The key chain is
`d -> P = dG -> HASH160(P) -> bech32 address`. Every candidate `H`:

| # | Candidate hash | Target value in hand? | Plaintext | Rainbow applicable? |
|---|---|---|---|---|
| 1 | `HASH160(P) = RIPEMD160(SHA256(P))`, the witness program inside the address | Yes — decodable from the address | 33-byte compressed pubkey `P` | **No.** `P` is already known exactly; inverting yields what we have, not `d`. Plaintext space is ~2^256 anyway. The address contains strictly less information than the pubkey. |
| 2 | `SHA256(P)`, inner step of HASH160 | No — only `RIPEMD160` of it is exposed | Known `P` | **No.** No target value; plaintext known regardless. |
| 3 | `SHA256(passphrase) = d` (brainwallet) | **No** — the hash output *is* the unknown secret; we hold only `dG` | A phrase from post/grid | **No, not as lookup.** Requirement 3 fails fatally: there is no `h*` to look up. The only attack is *forward* dictionary search: hash candidate phrases, derive pubkey, compare to `039d7ce8…`. A precomputed phrase->hash table adds nothing, because each entry still needs an EC multiplication and a pubkey comparison; regenerating phrases is cheaper than storing them. |
| 4 | `SHA256(WIF)`, `SHA256(d)`, `SHA256d(d)`, hash of any key encoding | No — none published | The key itself | **No.** No target value exists anywhere in the post, hints, or chain data. |
| 5 | WIF Base58Check checksum: first 4 bytes of `SHA256d(0x80‖d‖0x01)` | No — the WIF is the unknown | 34-byte payload | **No.** Checksum unknown; and a 32-bit truncation is many-to-one (~2^240 payloads per checksum), so "inversion" is meaningless. At most the checksum is a *verification oracle* when completing a partially known WIF — forward checking, not lookup. |
| 6 | Bech32 address checksum (BCH polymod) | Yes | Known witness program | **No.** Not a cryptographic hash; plaintext known. |
| 7 | Txids / block hashes of the funding and spend transactions | Yes, on-chain | Public transaction serialisations | **No.** Preimages are public and contain no key material. |
| 8 | `SHA256(post text / grid / image / token / address)` as key material | We can compute these — plaintexts known | Known strings | **Not inversion.** This is forward hashing of known inputs (seats 032/033). If one equals `d`, that is a brainwallet hit found by guessing the input, not by table lookup. |
| 9 | BIP39 mnemonic checksum / PBKDF2 seed; BIP38 encrypted key | No mnemonic or encrypted key given | — | **No.** Nothing to look up; and BIP38's scrypt is specifically anti-table. |
| 10 | Token `9vw04` as a hash fragment/prefix | It is 5 chars, contains `0` | — | **No.** Not a hash output in any encoding; batch-02 already showed it cannot even appear literally in a Base58 WIF. |
| 11 | ECDLP itself, `P = dG`, treated as a "hash" | Yes — `P` | Scalar `d` | **No.** Point multiplication is not a hash function and admits no reduction-function chains of the H/R form. The correct time–memory / square-root attack here is BSGS / Pollard kangaroo (the author's *other* repeated hint), and only if `d` lies in a feasibly small interval — none published. Batch-02 (agent 017): the token constraint alone still leaves ≥197 bits. Full-range TMTO needs ~2^128 work/storage. |

**Result of census: zero applicable targets.** Every hash whose
value we hold has a known or public plaintext (rows 1, 2, 6, 7);
every hash whose plaintext is the secret has no exposed value
(rows 3, 4, 5, 9). That is not a coincidence of this puzzle — it is
how Bitcoin key/address derivation is built. A competent puzzle
*intending* a literal rainbow lookup would have to publish a hash
value (e.g. `SHA256(WIF)`) plus enough to define the plaintext
space. The author published neither, and never named `H`, a charset,
or a length — all three parameters a rainbow table needs are absent.
"What the table should look up was never said" (PUZZLE.md) because,
literally, there is nothing to look up.

### What the author most likely means

Ranked by fit with the hint record, including its demonstrated
technical imprecision (`0` "appears as is in the WIF" despite
Base58; "even if technically not 'correct'", 2026-11-21; "spelling
is incorrect on purpose"; Brian/hit/imagine puns; "no software,
just your Brian" vs BSGS + rainbow + "Grind"):

1. **Loose synonym for "build a lookup table / brute-force
   candidates."** I.e. generate candidate keys or passphrases from
   the post/grid, compute their addresses, and look the prize
   address up in that table. That is a forward-built hash *table*
   in the everyday sense, not Hellman/Oechslin chains. Fits
   "Rainbow table my friend 😊" as encouragement to grinders and
   the 2026-02-13 "Grind".
2. **Brainwallet signal.** Rainbow tables are the famous tool for
   cracking *hashed passwords*; invoking them may flag "the key is
   `SHA256(something guessable)`" (batch-03's coherent-vocabulary
   finding: Brian/rainbow/hit). The operative attack would still be
   forward dictionary search (row 3), not lookup.
3. **Non-expert model of addresses.** The common lay belief is
   "address = hash of the private key," from which "rainbow table
   inverts address -> WIF" follows naturally — and the author would
   see no need to say *hash of what*, since to them it is obviously
   the address. The `0`-in-WIF error shows this level of imprecision
   is in character. Under this reading the hint is simply wrong
   about the mechanism while pointing at "search for the key."
4. **Colour/spectrum wordplay.** The earliest hints (2024-12-22,
   2025-01-04) are just "I don't like rainbows"; the explicit
   technical apparatus (GIF confirmation, gradient table with `#`
   plate, H/R1–R3 diagram) all arrives ~2 years later,
   2026-11-16 to 2026-12-08. That timeline is consistent with a
   pun/colour clue (grid colours, spectrum sort — seat 037) later
   amplified into, or retrofitted with, the textbook term —
   possibly after solvers raised rainbow tables. The chain diagram
   looks copied from a reference, not drawn from a design spec.
5. **TMTO family resemblance to BSGS.** Rainbow tables and
   baby-step giant-step are the two famous square-root-ish
   "crack it with a big table" techniques in BTC-puzzle culture
   (cf. privatekeys.pw, the author-endorsed starting place, which
   is organised around interval/BSGS puzzles). The author may be
   gesturing at "the key space is reduced/structured, use a table
   attack" with BSGS as the operative half and rainbow as
   decoration. If so, the real content is: *find the reduced
   space* (grid-bounded scalar — batch-03 hybrid 2), then BSGS.

Readings 1–3 and 5 all converge on the same actionable content:
**forward search over a structured candidate space derived from
the post/grid, checked against the pubkey oracle** — differing only
in whether the space is passphrases (hash them) or scalars
(BSGS them). None of them licenses building an actual rainbow
table.

## Candidates / hits

Candidates checked: **0**. Hits: **0**. (Theory seat; nothing to
run through `tools/verify.py`.)

## Verdict

**Literal rainbow-table lookup: dead — inapplicable to every value
this puzzle exposes.** There is no target hash with a secret
plaintext, and single-target precomputation would be strictly worse
than direct enumeration even if there were. The hint survives only
in translated form: forward dictionary/table search over
post/grid-derived candidates (brainwallet passphrases or bounded
scalars), which is already the programme's working direction from
batches 02–03. Do not build a rainbow table (cf. seat 095) unless a
future seat produces an actual published hash value — none is known
to exist.

## Next

- Seat 032/033: forward-hash candidates (post text, address, pubkey,
  token variants) — the only hash direction that can hit.
- Seat 034: if R1–R3 are read as mapping into a WIF charset, note it
  still lacks an `H` and an `h*`; treat as charset evidence at most.
- Seat 037/038: colour-order and negation readings remain live
  precisely because the literal reading is dead.
- Seat 039: existing rainbow tables (MD5/NTLM password tables) are
  for the wrong `H` and wrong plaintext space; expected dead, but
  confirm no BTC-brainwallet table with EC-checked entries exists.
- Batch 05 (BSGS): the only table attack that formally applies to
  `P = dG`; its precondition — a bounded interval for `d` — is the
  real open problem the rainbow hints may be gesturing at.
