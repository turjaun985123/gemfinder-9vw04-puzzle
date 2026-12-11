# Agent 039 — Known rainbow tables / brainwallet & weak-key databases

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Web research only;
nothing downloaded, nothing checked locally (per seat orders).

## Hypothesis

The author's repeated rainbow hints ("I don't like rainbows",
"Rainbow table my friend", chain diagram H/R1–R3) plus the
deliberate misspelling "Brian" (batch-03: brain/rainbow/Shanks
puns) point at a classic brainwallet, `priv = SHA256(passphrase)`,
whose passphrase might already sit in a known weak-key set: a
published brainwallet address list, a cracked-passphrase corpus,
a generic SHA-256 rainbow table, or a procedural key directory
(directory.io / privatekeys.pw). If so, the target
`bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v` (pubkey
`039d7ce8…3475b`) could be found by lookup rather than by solving
the grid.

## Method

Read `PUZZLE.md`, `HINTS.md`, batch-01..03 READMEs (grid =
structured digit stream, token repair `9vwo4`, prose channels
dead, brainwallet hybrid = grid-extracted passphrase → SHA256).
Web-searched for: brainwallet databases and cracked-passphrase
lists, SHA-256 rainbow tables, directory.io/privatekeys.pw
mechanics, weak-key classes (Milk Sad, Randstorm, etc.), and
wordlist sizes for a future CI check. No datasets fetched.

## Evidence

### 1. There is no hash target for a rainbow table to look up

A rainbow table inverts a known hash output. Here the would-be
hash output *is* the private scalar, which is exactly what we do
not know: we know `k·G` (exposed pubkey) and HASH160 of the
compressed pubkey (the P2WPKH address), not `SHA256(passphrase)`.
So a generic SHA-256 rainbow table (which in any case only covers
short, charset-limited inputs; coverage collapses past ~8–10
chars) cannot be queried with anything we hold. A
brainwallet-adapted rainbow chain
(passphrase → SHA256 → scalar → pubkey/HASH160 → reduction →
passphrase) is constructible in principle, but building it costs
the same forward work as dictionary search and only pays off
across many targets; no published BTC-specific rainbow table was
found in this research. The real-world attack has always been
forward guessing: Brainflayer (Castellucci, DEF CON 23, 2015)
tests candidate passphrases against all funded addresses at once
(~130k passphrases/s/core reported at release)
— "brainwallets make the blockchain a public password hash
database." Vasek et al. (FC 2016) tested ~300 billion candidates
(RockYou, CrackStation, Wikipedia, lyrics, quotes, brute force…)
and found 884 used brainwallets, 98% drained, typically within
minutes–hours of funding.

### 2. Known weak-brainwallet sets that actually exist

| Source | What it is | Size |
|---|---|---|
| Milk Sad research data, `brainwallet` folder | Curated *addresses* of discovered weak brainwallets, by algorithm/coin; passphrases NOT published | BTC SHA256×1: **20,397 addresses** (3,606.59 BTC historical volume); SHA256×2: 75; plus BCH/LTC/ETH rows |
| BitcoinTalk thread (2018+) | Community list of weak brainwallets | **18.5k+** wallets |
| phrutis list (GitHub, linked by Milk Sad) | Raw discovered passphrases | not stated on landing pages found; record at fetch time |
| privatekeys.pw brainwallet collection | Passphrases/addresses of used brainwallets (also author-endorsed puzzle page) | not stated; record at fetch time |
| Vasek et al. corpus | 884 wallets / 845 passwords from 300B candidates (2011–2015 era) | paper only, no bulk download found |

Milk Sad explicitly points passphrase-seekers to the phrutis
list, privatekeys.pw, and the BitcoinTalk thread as foundations,
and notes its own search is a lower bound, not exhaustive.

### 3. directory.io / privatekeys.pw / keysfinder are not databases

directory.io (2013) procedurally enumerates scalars 0, 1, 2, …
page by page — a joke about keyspace size, not a stored list.
privatekeys.pw and keysfinder.net do the same (page number →
scalar range, generated on the fly; ~2^256 keys, 60–128 per
page). They help only if the scalar is small or its page is
known — i.e. they are the small-scalar/BSGS seats' territory,
not a lookup. PUZZLE.md: "No reduced key range has been
published."

### 4. Adjacent weak-key classes (for completeness)

Milk Sad (CVE-2023-39910, Libbitcoin `bx seed`, MT19937 seeded
with 32 bits of clock → ~4.3 billion seeds), Randstorm
(BitcoinJS browser wallets 2011–2015), Trust Wallet extension
(32-bit MT19937), Profanity vanity tool (32-bit seed), Debian
OpenSSL (~32k values), Android SecureRandom (2013). All are
seed-enumeration or address-list membership checks, none is a
rainbow table, and all affected wallets were swept years ago.
Target was first funded 2021-01-05 as P2WPKH — after every one
of these classes except Milk Sad/Trust Wallet was public, and
its spends (2021-10-20, 2024-11-28) show ordinary wallet use.

### 5. Survival argument (strongest evidence)

The address held 0.02547616 BTC from 2021, spent twice, and
still holds 0.0202076 BTC unmoved since 2024-11-28 — through
~5 years of automated brainwallet sweeping and a year of public
puzzle attention. Known weak brainwallets are drained within
minutes of funding (98% in Vasek et al.; Milk Sad's most recent
case: 5.26 BTC moved Feb 2025 from a passphrase in public weak
lists). If this scalar were `SHA256(common passphrase)` in any
published set, the coins would almost certainly be gone. Note
the encoding caveat: sweepers watch HASH160, so using P2WPKH
instead of legacy P2PKH would not have protected a known weak
key (compressed legacy, P2SH-P2WPKH and P2WPKH share HASH160).

## Could the target be in a known weak set?

Almost certainly not in a *published* one. Remaining brainwallet
possibility is the batch-03 hybrid: a puzzle-specific passphrase
(grid-extracted or post-derived) that is in no wordlist — which
is a grid-solving problem, not a lookup problem, and gives the
rainbow hints a thematic (brain + table) rather than literal
reading. The cheap membership check below is still worth one CI
run to close the question with evidence instead of argument.

## How to check in CI later (proposed, not run here)

All fetching/compute in GitHub Actions only; pin every source by
commit/URL + SHA-256 of the fetched file in the run log; check
**only** against this target; never log or upload a hitting
passphrase/key (repo law: never commit a hitting WIF/privkey) —
on a hit, fail the job with a bare `HIT` marker and stop.

1. **Address-list membership (trivial, minutes).** Fetch Milk
   Sad `brainwallet` lists (20,397 BTC SHA256×1 + 75 SHA256×2
   addresses, a few MB of text). Compare by **HASH160**, not
   address string: decode target P2WPKH to its 20-byte program,
   decode each listed legacy/P2SH/bech32 address to HASH160,
   intersect. Also grep the raw target string as a sanity leg.
2. **Known-passphrase corpora (small).** phrutis list +
   privatekeys.pw brainwallet passphrases + BitcoinTalk 18.5k
   thread extraction (sizes unknown until fetched — record line
   counts; expect 10^4–10^5 lines, MBs). Forward-check each:
   `SHA256(p)` and `SHA256(SHA256(p))` as scalar → compressed
   pubkey → compare to `039d7ce8…3475b` (exact oracle). Use
   libsecp256k1 batching (Brainflayer or Milk Sad's
   `rust-brainwallet-search`), not naive Python EC.
3. **Generic wordlists (bounded).** RockYou: 14,344,392 lines,
   ~133 MB uncompressed — at Brainflayer's reported ~130k/s/core
   that is ~2 min/core ideal, comfortably one CI job even 10×
   slower; benchmark on 100k lines first and extrapolate in the
   log. CrackStation full (15 GB, ~1.5B) and Weakpass/RockYou2024
   (85–150 GB, 7–10B) exceed sane CI limits — skip or shard
   deliberately; expected value is low given §5. Add mangling
   rules only if a seat pre-registers them (batch-03 discipline).
4. **Adjacent weak sets (only if a seat claims them).** Milk Sad
   2^32 seed sweep is GPU-hours, not a CI job; Debian ~32k and
   small-scalar ranges are trivial but belong to other seats.
   Do not download multi-GB datasets into the repo; fetch in-job,
   cache nothing, commit only counts + verdict.

## Sources

- Milk Sad Update #16, weak brainwallets (20,397 addresses;
  phrutis/privatekeys.pw/BitcoinTalk pointers):
  https://milksad.info/posts/research-update-16/
- Vasek et al., *The Bitcoin Brain Drain* (FC 2016; 300B
  candidates, 884 wallets, 98% drained):
  https://cs.unm.edu/~vasek/papers/vasekfc16pres.pdf
- Castellucci DEF CON 23 brainwallet slides / Brainflayer:
  https://www.peterbassill.com/files/Mirrors/defcon/DEF%20CON%2023/DEF%20CON%2023%20presentations/DEF%20CON%2023%20-%20Ryan-Castellucci-Cracking-Cryptocurrency-Brainwallets.pdf
  and https://raw.githubusercontent.com/ryancdotorg/brainflayer/master/README.md
- directory.io mechanics (procedural enumeration):
  https://www.coindesk.com/ja/markets/2013/12/02/directoryio-prank-proves-bitcoin-protocols-strength
- privatekeys.pw mechanics (dynamic generation, brainwallet
  collection): https://tg4g.com/en/listing/privatekeys-pw
- keysfinder mechanics (128 keys/page, generated on the fly):
  https://keysfinder.net/
- Brainwallet overview / drain evidence:
  https://bitcoinwiki.org/wiki/Brainwallet and
  https://www.learnbitcoin.com/glossary/brain-wallet
- Wordlist sizes (RockYou 14.3M; CrackStation 15 GB/~1.5B;
  Weakpass up to 85.44 GB/7B):
  https://cryptokait.com/2020/09/02/taking-password-cracking-to-the-next-level/
  and https://hackerdna.com/blog/rockyou-txt
- Weak-key classes (Milk Sad 2^32, Randstorm, Trust Wallet):
  https://www.weex.com/news/detail/bitcoin-poorly-generated-keys-exposed-106-million-to-thieves-fpxulox6kh3yqxb6wyfypq4e

## Verdict

**Dead as a lookup; cheap to close formally.** No rainbow table
can be queried (no hash target), directory sites store nothing,
and 5 years of un-swept funds argue decisively against membership
in any published weak set. Rainbow/Brian hints most plausibly
signal the *theme* (brainwallet-style derivation from puzzle
material), per batch-03's hybrid, not an existing table.

## Next

1. One CI job: Milk Sad address-list HASH160 membership +
   phrutis/privatekeys.pw/BitcoinTalk passphrase forward-check +
   RockYou forward-check, counts and verdict committed, no
   datasets committed. Expected: 0 hits, closing this seat with
   evidence.
2. Brainwallet effort, if any, belongs to grid/post-derived
   passphrase candidates (batch-03 tiers), checked with the same
   forward oracle — not to bigger generic wordlists.
