# Batch 19 — Adversarial fresh eyes (seats 181-190)

Actual 10/10 ran (cumulative 190/200). CI scripts 181,182,183,184,
188 (Pillow pixel census, 0 candidates),190 (synthetic/arithmetic
verifier, 0 real candidates); 185,186,187,189 analysis. Caps
<=20,000 offers/seat pre-registered; counts/hits only.

Pre-CI verdicts:
- 181 fresh eyes: mask unknowns total 26 = alphabet cycle; cycle
  template-fill + token splice + hash lane pre-registered (<=11,232
  real + 3,744 shuffled controls). Lag-28/29 digit-equality peak and
  two length-7 digit repeats at distance 29 recorded.
- 182 hints-only author model: wordplay-first non-expert; ranked
  P1 brainwallet passphrase (mask = passphrase, grey map = middle),
  P2 retrofitted old wallet / hints improvised (null). KDF/import
  lanes (Electrum, BIP39->BIP32, PBKDF2, scrypt, Base64,
  WarpWallet-style) pre-registered, <=390 offers.
- 183 grey-as-misdirection: control trap — M/G/N drivers already
  oracle-checked as controls through every grey pipeline, hits 0.
  Unspent cells only: combined blue-40 / non-grey-60 drivers and
  special-letter skip strides 7/13/14; 14,760 offers.
- 184 token-as-misdirection: best token-free case grey-map extract
  -> hash; canonical forms already dead; standard-KDF tail
  (PBKDF2/scrypt/WarpWallet-style, alt hashes, direct payload)
  pre-registered, <=18,836 offers.
- 185 community mining: no public solver progress/close-call since
  round 1; prize UNSOLVED re-verified; public chronicles stale;
  agent-100 reopen trigger not fired.
- 186 author behaviour v2: two hint bursts, precise questions never
  get the parameter asked, ~15/28 rows unfalsifiable; models:
  flawed-but-fixed construction ~50%, no fixed solution ~30%,
  expert metering ~20%. Best ask: worked grey-map mini-example on
  dummy material.
- 187 solvability audit: no unconditional by-hand pipeline;
  obstruction is exactly the extraction rule. Two coherent models:
  brainwallet-origin frame+hash; known-WIF retrofit reversible grid.
- 188 grid generation: two programmatic stages, monospace/cell
  renderer proven (advance 22.25px, residual SD 0.50px), colour =
  f(letter class) exactly; columns are wrap artefact; pixel channel
  closed.
- 189 key generation: key-first random single WIF best fit
  (2021 savings wallet repurposed 2024); puzzle-first structured
  brainwallet live second; fork discriminator = did 9vw04 predate
  the grid or come from the key?
- 190 red-team: ONE WRONG KILL corrected — fragmentation tax
  (agents 050/067/096/173s1b onward). Splitting interval index too:
  36-char fragment at centred p=8 costs ~2^23.556, not 2^38.249,
  and has NO attainability gate (Base58-cleanliness only, ~2-6%).
  "Feasible only as prefix" is false; agent 138 census tested only
  the prefix gate. Reopened lane: CI Base58-clean census of all
  batch-13 36-char extracts + batch-14 mask frames, then owner-PC
  union MITM (never CI). 20-char/token/preimage verdicts unchanged.
  Seat 179 harness parity hole verified still open.

CI: commit 312f29b, first run 48834655214 RED (seat 181 positive
control bytes vs hex-string), fix 1c953d5, run 48834764671 GREEN.
Checked: 181 real 7488 + control 3744; 182 total 355; 183 checked
9701; 184 checked 10149; 188 census 0 candidates; 190 synthetic 141.
Truncated 0, hits 0. NOT SOLVED.
