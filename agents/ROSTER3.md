# ROSTER3 — Round 3, seats 201-300 (batches 21-30), standing order 2026-12-12
# "Don't stop untill you solve it" — continuous programme; Round 4+ follows if unsolved.
# Count only agents that actually ran. Hits 0 at round start (200/200 prior).

## Batch 21 — MITM fragment solver + synthetic proof + RELATION_HIT fix
- [x] 201 MITM core: interval-split solver design + synthetic proof script
- [x] 202 RELATION_HIT harness fix per seat 199 spec + self-test
- [x] 203 Baby-table builder (capped slice) + memory/IO pricing
- [x] 204 Giant-step engine + residue-class factor R verification (synthetic)
- [x] 205 Fragment->interval arithmetic audit (placements p=2..9, checksum tail)
- [x] 206 Synthetic end-to-end: planted fragment recovery at reduced size
- [x] 207 Solver performance model: ops/sec classes, owner-PC runtime table
- [x] 208 Negative-control MITM: wrong fragment must return null (synthetic)
- [x] 209 Checkpoint/resume + hit-handling protocol for owner-PC run
- [x] 210 Batch21 synthesis: solver readiness verdict + exact owner-PC command spec

## Batch 22 — Fragment census expansion
- [x] 211 Census: grey extracts all lengths 29-40, F_clean recount
- [x] 212 Census: M/G/N/shuffled control extracts (mandatory controls)
- [x] 213 Census: scan-semantics extracts as fragments
- [x] 214 Census: mirror/dihedral reading extracts
- [x] 215 Census: post-text + token-frame extracts
- [x] 216 Placement pricing per extract family (p=0..16)
- [x] 217 Shorter fragments 24-28 chars: MITM cost frontier
- [x] 218 Longer fragments 37-44 chars: attainability + cost
- [x] 219 Fragment dedupe/overlap across all rounds (unique census)
- [x] 220 Batch22 synthesis: ranked fragment list for MITM (counts only)

## Batch 23 — Grey residual 9 cells (seat 195)
- [ ] 221 Residual cell 1 (per agent-195 ranking)
- [ ] 222 Residual cell 2
- [ ] 223 Residual cell 3
- [ ] 224 Residual cell 4
- [ ] 225 Residual cell 5
- [ ] 226 Residual cell 6
- [ ] 227 Residual cell 7
- [ ] 228 Residual cell 8
- [ ] 229 Residual cell 9
- [ ] 230 Batch23 synthesis: grey residual verdict with controls

## Batch 24 — Digit generator identification round 2
- [ ] 231 RNG family: Python random / Mersenne fingerprints
- [ ] 232 RNG family: JS Math.random / V8 xorshift128+
- [ ] 233 RNG family: numpy / PCG / legacy RandomState
- [ ] 234 Author-tool reconstruction: spreadsheet generation fingerprints
- [ ] 235 Author-tool: image-editor/manual placement fingerprints
- [ ] 236 Seed-space: date/time seeds around 2024-12-21
- [ ] 237 Seed-space: small integer seeds, capped CI scan
- [ ] 238 Digit constraints: no-equal-lag structure generative models
- [ ] 239 Letter-cycle order provenance (TUV... permutation source?)
- [ ] 240 Batch24 synthesis: generator verdict

## Batch 25 — Key-first retrofit simulation
- [ ] 241 Simulate random WIF -> grid embedding A, fingerprint compare
- [ ] 242 Simulate embedding B (token twice forced)
- [ ] 243 Simulate embedding C (grey map retrofit)
- [ ] 244 Fingerprint metrics: real vs simulated distributions
- [ ] 245 Colour assignment simulation (why M/G/N/O?)
- [ ] 246 Grid size/crop simulation (21 rows choice)
- [ ] 247 Digit distribution under retrofit vs real
- [ ] 248 Letter-cycle under retrofit vs real
- [ ] 249 Retrofit likelihood ratio synthesis (simulation only)
- [ ] 250 Batch25 synthesis: key-first verdict

## Batch 26 — Puzzle-first construction simulation
- [ ] 251 Passphrase->grid simulation A
- [ ] 252 Passphrase->grid simulation B (skip cipher native)
- [ ] 253 Brainwallet-native grid simulation
- [ ] 254 Fingerprint compare puzzle-first vs real
- [ ] 255 Author by-eye construction simulation (manual map)
- [ ] 256 Hint-generation simulation: hints a puzzle-first author writes
- [ ] 257 Token-first construction simulation
- [ ] 258 Address-first (vanity/proof-of-funds) simulation
- [ ] 259 Construction-direction likelihood synthesis
- [ ] 260 Batch26 synthesis: puzzle-first verdict

## Batch 27 — Community/author surface (public only, NO contacting author)
- [ ] 261 New author posts since 2026-12-11 check (public record)
- [ ] 262 privatekeys.pw / agntn record updates check
- [ ] 263 YouTube overview claims re-mining
- [ ] 264 Alliance/bitcoinpuzzles public surface
- [ ] 265 X replies to author hints (public solver theories)
- [ ] 266 Reddit/Bitcointalk threads census
- [ ] 267 Close-call method reconstruction from public claims
- [ ] 268 Author other puzzles/posts pattern
- [ ] 269 Prize wallet on-chain re-verify
- [ ] 270 Batch27 synthesis: surface verdict

## Batch 28 — Encoding zoo round 2
- [ ] 271 Base conversions of digit stream (capped, controls)
- [ ] 272 Pair->byte encodings (capped, controls)
- [ ] 273 Colour-as-data retest with controls
- [ ] 274 Stego round 2: image LSB/palette/metadata
- [ ] 275 Grid as QR/barcode-like matrix readings
- [ ] 276 Phonetic/word encodings of pairs
- [ ] 277 Coordinate encodings (row,col) streams
- [ ] 278 Musical/keyboard encodings (author-plausible?)
- [ ] 279 Encoding likelihood ranking (author-plausibility prior)
- [ ] 280 Batch28 synthesis: encoding verdict

## Batch 29 — Algebraic lanes
- [ ] 281 Pubkey relation hunt round 2
- [ ] 282 Fragment algebra: checksum constraints
- [ ] 283 BSGS interval derivation attempt A
- [ ] 284 BSGS interval derivation attempt B
- [ ] 285 Kangaroo distinguished-point plan (conditional)
- [ ] 286 Scalar structure: small factors / smooth parts test
- [ ] 287 WIF prefix/suffix constraint algebra
- [ ] 288 Hash160 preimage structure lanes
- [ ] 289 Algebraic MITM variants (split-scalar)
- [ ] 290 Batch29 synthesis: algebra verdict

## Batch 30 — Synthesis v3 + Round 4 design
- [ ] 291 Ranking v3
- [ ] 292 Negative ledger v3 (unique vs gross honesty)
- [ ] 293 Hint cross-check v3
- [ ] 294 Generator/construction verdict v3
- [ ] 295 Grey/fragment verdict v3
- [ ] 296 MITM readiness final gate
- [ ] 297 Gap v3 (unknowns update)
- [ ] 298 Decision pack v3
- [ ] 299 Reproducibility v3
- [ ] 300 Round 4 roster design (seats 301-400) from ranked gaps
