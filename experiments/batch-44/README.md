# Batch 44 — Maintenance + provenance closure round 2 (seats 431-440)

Actual 10/10 ran (cumulative 440). Candidates checked 0, hits 0,
NOT SOLVED. Verdict: **MAINTENANCE-CARRIED** (seat 440 template:
all seats seat-complete, open items named below, none dropped).
Weights K 6.4 / P 5.5 / N 88.1 verbatim, no movement (LEDGER,
no flip path). Gross oracle-lane workload unchanged 660,133,
no unique total exists. CI: 48935520090 GREEN (all steps:
unit, relation behavioural + static, census assets 6 /
sources 55 / experiments 484, inventory PASS, seat-317
proof, seat-438 reconciliation gross_seats_1_430=660133,
D1 state=corrected). Temporary 438 step removed in verdict
commit; permanent gates stay.

## Ledger (seat-complete vs item-closed, per seat 440)

- 431 Mirror PNG: seat-complete, item OPEN. Still missing;
  sources 28 .md / 26 .png, 0 files for the 2026-12-11 status;
  public fetch blocked by tool policy, search 0 relevant.
  Parent leg: live-browser download of the original image.
- 432 Promise copy: seat-complete, item PARTIAL. Verbatim copy
  recovered from HINTS row 29 into
  sources/gemfinderofx-2026-12-12-2131453014422716899.md,
  provenance labelled coordinator-record, not screenshot.
  Rows with .md 28/29, .png 26/29, fully landed 26/29.
  Promise screenshot still OPEN (parent live-browser leg).
- 433 HINTS row12: seat-complete, item OPEN. 2025-01-13 gloss
  has 0 .md, 0 .png, 0 status ID; 10 public queries 0/10;
  aggregators omit it. Parent leg: live-browser replies check
  around 2025-01-13, else mark gloss-only.
- 434 Census + relation gates: seat-complete, item OPEN until
  negative controls observed. Coordinator landed seat 434 YAML
  in .github/workflows/verify.yml this commit: behavioural
  relation gate (check_376_oracle.py permanent), static gate
  (frozen 12-file allowlist + 202/376 one-file exemptions),
  census gate (floors assets 6 / sources 55 / experiments 474,
  anchored hit-marker scan, filenames only). Negative controls
  A/B/C not run; gate items stay OPEN per seat 434 §4.
- 435 Exit codes: seat-complete, item CLOSED (CI 48935520090
  GREEN on the amendment commit, seat-317 proof step green). Ruling 210 table + 209's 5 applied:
  209 banner + numerals corrected, 210 banner, 320 G8 now
  0/2/3/4/5 + §5 amendment, check_317_mitm.py EXIT refused 3 /
  paused 4, wired permanently in CI. G8 henceforth reads
  0/2/3/4/5. No owner ruling owed for the table; G11 separate.
- 436 Batch-29 count: seat-complete, item CLOSED. Headline
  corrected 38930 (seat sum), 808 point checks separate lane,
  synthetic 31164; cumulative 660,133 unchanged.
- 437 Negative ledger v5: seat-complete, item CLOSED. Per-lane
  states, gross only, lanes never summed; S1 closed-null
  scope-bound (real relations 8196, batch 42); surface
  SURFACE-INCONCLUSIVE carried; gates A/B unchanged.
- 438 Counts reconciliation 1-430: seat-complete, item CLOSED
  as reconciliation, discrepancies carried named. Gross 660,133
  (275,629 + 207,557 + 176,947 + 0 batches 30-43), split
  337,826 / 90,930 / 231,377, unique total none (D7), seat
  census 430 exact. D1 corrected by 436 (coordinator fixed the
  D1 regex in check_438_counts.py to accept the corrected
  headline); D2-D8, D10 carried; D9 root README stale fixed
  this commit (440 agents). Script wired temporarily, removed
  in verdict commit; figures CI-verified 48935520090.
- 439 Artefact inventory: seat-complete, item CLOSED
  (inventory_gate PASS in CI 48935520090). Violations 0; fixtures file classified public chain data
  (txid match 2/2); seat-378 findings both closed. Coordinator
  wired check_378_inventory.py as permanent CI gate this commit.
- 440 Synthesis template: seat-complete, closes no item.

## Batch 45 readiness

READY-WITH-CARRIED-ITEMS: artefact gate clean; count
discrepancies D2-D8/D10 named for carry-in; gate negative
controls outstanding (CI-dependent pricing states the limit);
provenance 431-433 open, non-blocking, not citable as sourced;
Batch 45 scope priceable only, no run authorised; weights
unchanged. Next: Batch 45 seats 441-450 (deferred tiers +
hash/tail pricing). Gates A/B still UNAPPROVED / NO-GO;
breakdown INTAKE-NOT-LANDED; prize unmoved 2026-12-12.
