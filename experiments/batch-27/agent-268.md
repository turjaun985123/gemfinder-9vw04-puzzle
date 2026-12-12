# Agent 268 — Prize wallet re-verification + raw tx discriminators (258 §5)

**Candidates checked: 0. Hits: 0. NOT SOLVED. Prize UNMOVED — no STOP.**
Public explorer fetch only, 2026-12-12 04:21–04:22 UTC, two independent
Esplora APIs (mempool.space + blockstream.info), identical answers.
No commit by this seat. Sources: `PUZZLE.md` on-chain section,
batch-26 agent-258 (biography / §5 discriminators this seat fetches).

## Verdict up front

Balance and UTXOs are **exactly** as recorded: **2,020,760 sats
(0.0202076 BTC) in 2 UTXOs**, 4 confirmed txs total, 0 mempool txs,
last activity the 2024-11-28 trim. The raw transactions settle
agent-258's §5.1–5.4 discriminators: self-change on **both** spends is
now confirmed (not inferred), both spends are single-input with no
co-spend, the 2021 counterparty is a high-volume address that is both
spend-1 destination and top-up source, and the 420,000-sat trim went to
a different high-volume address. Net: 258's reuse-old / single-address
reading stands and its B2 block is firmer; B4's "self-transfer" sub-
reading is dead, the trim-to-prize-size reading survives on timing +
roundness alone. No solving implication, no candidate cap to spend.

## 1. Re-verification (two explorers, byte-identical stats)

Address `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`:

```
GET https://mempool.space/api/address/bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v
GET https://blockstream.info/api/address/bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v
→ chain_stats:   funded_txo_count 4, funded_txo_sum 5,081,908
                 spent_txo_count 2,  spent_txo_sum 3,061,148, tx_count 4
  mempool_stats: all zero (no unconfirmed activity)
GET .../address/<addr>/utxo   (both explorers, identical)
```

Balance = 5,081,908 − 3,061,148 = **2,020,760 sats**. UTXOs:

| UTXO | Value (sats) | Block | Block time (UTC) |
|---|---|---|---|
| `9ca459e7e9172f68a17b6e9bbd418ed2f50479168ad2a3241821a2a8ba74e527:0` | 1,928,356 | 708029 | 1635947475 (2021-11-03) |
| `67dbb2436ed6d064b96b5854c31f74856e86152a11a4ea8224bbd3ba78984a21:1` | 92,404 | 872331 | 1732791285 (2024-11-28) |

Exactly agent-258's UTXO A + B. Nothing has moved since 2024-11-28;
the 4-tx record 258 conditioned on is complete (tx_count = 4), so its
B2/B4 caveat about an incomplete record is retired.

## 2. The four raw transactions

`GET https://mempool.space/api/address/<addr>/txs` — full vin/vout,
witnesses, fees, sequences. Chronological:

| # | Date | Txid | Structure |
|---|---|---|---|
| tx1 funding | 2021-01-05, blk 664605 | `6f2b30df09dacd79249bd16e014141bc9747eff9d39094334181942f3294a76b` | 2 vin, both `bc1qsqn97yqds2nj6fan267fxt536v30derhedcsnq` (2,010,375 + 550,769); **1 vout**: prize 2,547,616; fee 13,528 (≈76 sat/vB) |
| tx2 spend 1 | 2021-10-20, blk 705887 | `82702e8a59babe3ad12ac5c7246f9ea98ad384860c9bbb119a6aeaf184146cb0` | 1 vin prize 2,547,616; vout0 `1K43zifVJsNt4FGFiVUm7bi3dURvqe2J6n` 2,032,356; vout1 **prize self-change 513,532**; fee 1,728 (≈12.0 sat/vB) |
| tx3 top-up | 2021-11-03, blk 708029 | `9ca459e7e9172f68a17b6e9bbd418ed2f50479168ad2a3241821a2a8ba74e527` | 4 vin, all `1K43zifVJsNt4FGFiVUm7bi3dURvqe2J6n` (178,974 + 184,846 + 92,782 + 6,838,980); vout0 prize 1,928,356; vout1 change back to `1K43…` 5,364,926; fee 2,300 |
| tx4 spend 2 / trim | 2024-11-28, blk 872331 | `67dbb2436ed6d064b96b5854c31f74856e86152a11a4ea8224bbd3ba78984a21` | 1 vin prize 513,532 (the tx2 self-change; UTXO A untouched); vout0 `bc1qzcj46p0yevf22eaddu3w9g7ve7xj6tf3szqh34` 420,000; vout1 **prize self-change 92,404**; fee 1,128 (≈8.0 sat/vB) |

All four: version 1, locktime 0. Both prize-spend witnesses carry the
recorded pubkey
`039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b`;
signature `r` values differ (`d546904c…` tx2 vs `d410ce84…` tx4) —
**no ECDSA nonce reuse** (agent-087 §5 check, via 258 §5.1, closed).

## 3. Discriminators vs agent-258 §5

**§5.1 Change/co-spend — settled, strongest result.** Both spends are
single-input, payment-first / change-second, change **back to the
prize address itself**. No co-spend with any other address ever.
Per 258's pre-registered reading this cements single-address handling
and kills `old_hd` and disciplined-HD-fresh jointly; B2 is confirmed
fact, no longer arithmetic inference. It does not by itself prove a
single imported WIF vs an HD wallet used with reuse — handling, not
key origin, as 258 §6 warned.

**§5.2 Trim destination — external, high-volume.** `bc1qzcj46…`:
6,482 funded outputs, 17,073,655,380 sats received, 6,501 txs
(mempool stats at fetch). That volume is a service/exchange-style
address, not an author savings address (no entity label found in
search; none asserted). 258's "self-transfer = prize adjustment"
reading is dead; its fallback — external payment weakening B4 —
applies only in part: a round 420,000 sats leaving 23 days pre-post,
landing the balance 20,760 sats above the advertised 0.02 BTC, still
reads as deliberate trim-to-prize-size, with the excess sent out
rather than parked. B4 weakens modestly, does not invert.

**§5.3 Funding sources — one personal-looking, one service.**
tx1 is a **sweep**: two UTXOs of `bc1qsqn97…` consolidated into a
single prize output, no change — wallet-migration shape, not an
exchange batch (which would pay many recipients). `bc1qsqn97…` itself
is small (9 funded / 11 txs, now empty) and shows the same handling:
later receives, then repeated spends to `1K43…` with self-change,
final sweep out 2022-04. Consistent with another single-address
wallet of the same owner; not proven, and not needed.
tx2/tx3 counterparty `1K43zifV…` is the opposite: 23,760 funded
outputs, 270,103,458,574 sats (≈2,701 BTC) received, 23,802 txs, now
empty — unambiguously high-volume service traffic. So 2021 biography
is: prize → service (2,032,356, Oct 20), service → prize (1,928,356,
Nov 3). A deposit-and-withdrawal round trip through a service,
14 days apart, amounts differing by 104,000 sats — ordinary
savings/trading use of the prize address, exactly the
"uses it as ordinary savings" trait 258 priced. Not segregated-prize
behaviour under any fresh-2021 steelman that keeps the wallet
untouched; the `fresh_sloppy` cell absorbs it, as priced.

**§5.4 Fingerprint — mostly consistent, one soft difference.**
Version 1 / locktime 0 / payment-first ordering / self-change in both
2021 and 2024 spends. Sequence differs: tx2 `0xfffffffe`, tx4
`0xffffffff` (neither signals BIP125 RBF); tx1's two inputs even mix
`0xfffffffd` + `0xfffffffe`. Weak evidence of different wallet
software/settings (or a re-import) in 2024 vs 2021 — 258's
"re-import of a kept WIF" branch — but sequence defaults also change
across versions of one wallet, so this is a nudge, not a date stamp
for grid construction.

## 4. Effect on agent-258's price

No new LR computed — the judgement cells are 258's to re-price. The
inputs move as: B2 confirmed at full strength (was inference), B4
destination sub-reading removed but trim timing/roundness intact, B1
early use now characterised as a service round trip (more
savings-like, less ambiguous), record-completeness caveat retired.
Directionally this firms up, and if anything slightly raises, 258's
order-10¹ reuse-old LR; it does not touch the secret-origin axis
(258 §6 stands: key-first vs puzzle-first moves only via assumed
row–column correlation). Fresh-2024 remains deterministically dead.

## Limits

Explorer data is a third-party index of the chain, cross-checked on
two independent APIs with identical results; no local node. Counterparty
characterisation is volume-based only — no entity identification was
found or is claimed. One hop only; no deeper tracing done or needed.

## Verdict

**NOT SOLVED; prize UNMOVED (2,020,760 sats, 2 UTXOs, 4 txs, empty
mempool, both explorers agree, 2026-12-12).** Raw structure confirms
single-address self-change handling on both spends, no co-spends, no
nonce reuse; 2021 activity is a service round trip, the 2024 trim went
to a high-volume external address. Agent-258's reuse-old conclusion
stands on firmer B1/B2 and a modestly weakened B4. Nothing here
narrows the key search; do not spend candidate cap on it.
