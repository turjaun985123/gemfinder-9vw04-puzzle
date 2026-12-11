# Batch 01 — Grid transcription

**Actual agents ran: 10/10 (cumulative 10/100). Candidates checked: 0. Hits: 0. NOT SOLVED.**

| Agent | Seat | Verdict |
|---|---|---|
| 001 | OCR grid rows 1-21 | promising (exact foundation) |
| 002 | Colour-per-pair census | dead as info channel |
| 003 | Letter-order from T | scaffold, no per-position info |
| 004 | Digit statistics per column | structured stream |
| 005 | Pair frequency table | P-restriction anomaly |
| 006 | Blue M/G pairs | marker signal only |
| 007 | Lavender N pairs | Nth-link plausible, unproven |
| 008 | Grey O pairs | pointer at O/0, weak as code |
| 009 | Crop/continuation | deliberate 21x50 |
| 010 | Metadata/stego | dead (re-encoded assets) |

## Coordinator synthesis

- Grid transcribed exactly (21x50, zero uncertain chars, multi-agent
  agreement) and pinned as `data/grid.txt` + `tests/test_grid.py` (CI).
- Letter layer is one fixed 26-cycle `TUVWYZROBMJKHLXQNPACDEFGIS`,
  contiguous across row breaks, NOT an alphabet rotation. Letters carry
  no information beyond phase.
- Colour is a pure function of letter (525/525): white/pink default
  445 pairs, blue M+G 40, lavender N 20, grey O 20. Zero extra bits;
  special set {G,M,N,O} still needs a joint explanation.
- Digit layer is the payload candidate: marginals near-uniform
  (chi2 4.96, df9) but decisively structured — no equal digits at
  lags 1, 2 or 3 (0 vs ~52 expected each), steps dominated by ±3/±4,
  and letter P pairs only with digits {0,1,6,7,8} (P8 x7; p~0.00023).
  W2 also x7. Looks like a generated low-discrepancy sequence.
- Image is a deliberate 21x50 (thin line = source-element border);
  no EXIF/LSB/appended stego in distributed (re-encoded) assets.

Next: Batch 02 (token 9vw04), with digit-generator modelling carried
into Batches 06-08.
