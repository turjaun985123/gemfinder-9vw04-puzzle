# Agent 087 — Prize wallet history: key reuse / related addresses

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Archive + public web
search snippets only; no live browsing, no balance checks, no local
runs, no keys. Address
`bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v` (P2WPKH), compressed
pubkey
`039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b`.

## Hypothesis

The prize key predates the puzzle (funded 2021-01-05, ~4 years
before the 2024-12-21 post), so its on-chain history might leak
what the post does not: (a) related addresses via co-spends,
counterparties, or change patterns; (b) the same pubkey used under
other script types (legacy P2PKH, nested P2SH-P2WPKH, other
chains); (c) wallet-software fingerprints from tx structure
pointing at a generation method (HD seed vs imported single WIF
vs brainwallet tool); (d) ECDSA nonce reuse across the two spends,
which would expose the scalar outright.

## Method

Read `PUZZLE.md`, `data/puzzle.json`,
`experiments/batch-04/README.md`, plus batch-04 agent-039
(weak-key survival) and batch-08 agent-080 (HASH160 relations)
for cross-reference. Web-searched (snippets only, no page opens):
the exact address, the exact pubkey, address + `9vw04` +
privatekeys.pw, and the four truncated txid prefixes from the
agntn record snippet. No explorer was visited, no derived address
was balance-checked, nothing was computed locally — derived
encodings below are stated as constructions, not printed strings,
because printing them would require a local run this seat forbids.

## Evidence

### 1. Archived history is thinner than the snippet record

`PUZZLE.md` records: funded 2021-01-05 (0.02547616 BTC); spends
2021-10-20 and 2024-11-28 exposing the pubkey; balance
0.0202076 BTC = 1,928,356 + 92,404 sats, unmoved since 2024-11-28.
`data/puzzle.json` agrees (`utxos_sats: [1928356, 92404]`).

The exact-pubkey search snippet (agntn record,
https://puzzles.agntn.dev/collections/9vw04) lists **four**
transactions, one more than `PUZZLE.md` mentions:

| # | Date | Kind | Amount (BTC) | Txid (truncated in snippet) |
|---|---|---|---|---|
| 1 | 2021-01-05 | funding | 0.02547616 | `6f2b30df09…94a76b` |
| 2 | 2021-10-20 | decrease | 0.02032356 | `82702e8a59…146cb0` |
| 3 | 2021-11-03 | increase | 0.01928356 | `9ca459e7e9…74e527` |
| 4 | 2024-11-28 | decrease | 0.0042 | `67dbb2436e…984a21` |

Tx 3 is the missing piece: 0.01928356 BTC = 1,928,356 sats,
exactly the larger surviving UTXO. It was received *after* the
first spend — i.e. **receive-address reuse**: the address was
spent from (exposing the pubkey) and then funded again two weeks
later. Coordinator note: `PUZZLE.md` should gain tx 3; this seat
does not edit it.

### 2. Arithmetic implies change returned to the same address, twice

In sats: funding 2,547,616; tx2 decrease 2,032,356; tx3 increase
1,928,356 (= surviving UTXO A); tx4 decrease 420,000; surviving
UTXO B = 92,404. The chain closes exactly:

- 2,547,616 − 2,032,356 = 515,260 (residue of the funding UTXO
  after tx2, if the snippet amount is the external payment then
  minus tx2's fee).
- 92,404 + 420,000 + 2,856 = 515,260. So tx4 spending the tx2
  residue, paying out a round 420,000 sats and returning 92,404
  sats **to this same address** as change, accounts for every sat,
  with 2,856 sats left for fees (tx4's fee alone if tx2's amount
  is net-of-fee; tx2+tx4 fees combined if both snippet amounts
  are external payments — the snippet does not say which).
- UTXO A (tx3) was never touched by tx4: the 2024 spend
  deliberately/accidentally spent the older, smaller residue and
  left the 1,928,356-sat UTXO intact, landing the balance at
  2,020,760 sats — just above the advertised 0.02 BTC, 23 days
  before the post. The round 420,000-sat payout reads as a manual
  trim to prize size, not a payment of an invoice amount.

Caveat: this reconstruction assumes the 4-tx record is complete
and each spend's only input from this address is as described.
Co-spends (other addresses' UTXOs joined as inputs to tx2/tx4)
cannot be excluded or confirmed from archive + snippets — no
input/output lists are archived, and searches on the four
truncated txid prefixes returned only unrelated explorer noise.
**No related/counterparty address is identified by this seat.**
Funding sources for tx1/tx3 (own wallet vs exchange withdrawal
vs third party) are likewise unknown.

### 3. Wallet fingerprint: single-address behaviour, software unknown

What the structure does show:

- Native SegWit P2WPKH with a compressed pubkey already in
  Jan 2021 — a then-modern wallet or a deliberately generated
  single key; not a legacy-era artifact.
- Receive reuse after a spend (tx3), and inferred self-change on
  both spends. Default HD wallets (BIP84 etc.) do the opposite:
  fresh receive addresses, fresh change addresses, and the prize
  address would have gone quiet after tx2. The observed pattern
  fits a **single-key / single-address setup**: an imported WIF
  in a wallet, a single-address-mode wallet, a paper/brainwallet
  key spent from directly, or manual change-address override.
  It argues against the key living as one leaf of an actively
  used HD seed — which weakly supports the puzzle framing that
  this one WIF is the whole secret.
- It does not distinguish *how* the scalar was generated.
  Random single key, brainwallet hash, and vanity/derived key all
  produce identical history at this resolution.

What is **not** archived, so no finer fingerprint is possible:
tx version, locktime, input sequences (RBF signalling), output
ordering (change position), exact fees/fee rates, input counts,
counterparty script types, signature `r`/`s` values. Any claim
naming specific software (Core/Electrum/mobile/exchange) from
current data would be invention.

### 4. Same pubkey, other address types — deterministic, unused-or-unknown

For compressed pubkey `P` above, with `H = HASH160(P)` (the
20-byte witness program inside the prize address; agent-080):

- **P2WPKH** (the prize): bech32 `bc1q…` over `H`. Known used.
- **Legacy P2PKH (compressed)**: Base58Check(`0x00 ‖ H`), a `1…`
  address. Same `H`, so any weak-key sweeper watching HASH160
  already covers it (agent-039 §5: P2WPKH gave no protection
  against a known weak key; ~5 years un-swept argues the scalar
  is in no published weak set).
- **Nested P2SH-P2WPKH**: Base58Check(`0x05 ‖ HASH160(0x0014 ‖ H)`),
  a `3…` address. Deterministic from `P` alone.
- **Uncompressed P2PKH**: Base58Check(`0x00 ‖ HASH160(P_uncompressed)`)
  — same curve point, different hash; also deterministic from
  `P` (prefix `03` fixes odd y), but a different `1…` address.
- **P2TR** would tweak the key, so the on-chain output key would
  not equal `P`; **other chains** (BCH/LTC/etc.) reuse the same
  scalar under their own encodings. All are constructions, not
  evidence of use.

Archive and snippets contain **no evidence any of these were ever
funded or spent from**, and this seat did not check balances
(per orders; also a grind-adjacent lookup with no puzzle payoff:
even a funded sibling address contains the same scalar and
reveals nothing new unless its spends add signatures — see §5).
Exact-address search returned no relevant explorer/puzzle page
(unrelated Blockchair/validator noise); exact-pubkey search
returned only the agntn record; the privatekeys.pw search
returned unrelated `3…` directory pages, none of them this key.

### 5. The one real key-reuse risk: ECDSA nonce reuse — untested, no data

Two spends from one key = two ECDSA signatures. If both used the
same nonce `k` (same `r`), the scalar falls out of the two
signatures algebraically; biased nonces leak it more slowly.
Nothing archived contains the signatures, and snippets do not
expose them, so this is **untested**, not negative. Prior is low:
mainstream wallets have used RFC6979 deterministic nonces for a
decade, and the 2021 and 2024 spends may not even share software.
But it is the only history-based path that could end the puzzle
without solving the grid, and it is a two-value comparison once
raw txs are in hand.

## Candidates / hits

Candidates checked: **0**. Hits: **0**. No derived address was
looked up, no signature compared, no candidate generated.

## Verdict

**History is consistent with a lone, deliberately kept single
key — and leaks nothing usable yet.** Proven: pre-puzzle funding,
receive reuse after first spend, a second receive (tx3) missing
from `PUZZLE.md`, and a 2024 manual trim to just above 0.02 BTC.
Inferred (arithmetic, conditional on the 4-tx record): self-change
on both spends, i.e. single-address wallet behaviour rather than
default HD. Unknown: counterparties, co-spends, funding sources,
wallet software, sibling-address use, signature nonces. The
deterministic P2PKH/P2SH-P2WPKH siblings exist as encodings but
carry no information beyond the pubkey already held.

## Next step

One owner-approved raw-tx fetch (CI or coordinator, not this
seat) for the four txids, recording only: full txids, input
address list (co-spend check), output list (change position /
counterparty script types), version/locktime/sequences, fees,
and the two signature `r` values. That single record closes
related-addresses, wallet fingerprinting, and the nonce-reuse
question at once; expected outcome is RFC6979-distinct `r` values
and no co-spends, after which wallet history is exhausted and
effort belongs back on the grid/grey-map derivation.
