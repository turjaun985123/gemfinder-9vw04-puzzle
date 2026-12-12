#!/usr/bin/env python3
"""Seat 371 leg A: seat-274 pixel leg, CI reproduction. Counts only.

Exact pre-registered measurements from agent-274 section 5:
  files   puzzle.jpg vs controls table.jpg / chains.jpg / shanks.jpg
  sample  first 30,000 pixels, RGB interleaved
  planes  bit-planes 0, 1, 2; first 8,192 extracted bytes;
          printable fraction (32 <= b < 127) and frac-1
  masked  LSB of pixels with max channel > 40 within the same first
          30,000 pixels; bytes capped at 8,192, bytes_used printed
          (274's table reports this column; check_274_enc.py did not
          implement it, so the denominator is stated here explicitly)
  bound   printable < 0.50 for every file/plane (random ~0.37,
          text > 0.9); a violation fails CI, it is not reinterpreted

Supplementary controls ordered for this seat (same statistic, same
bound, counts only; they do not replace the 274 controls):
  shuffled  puzzle first-30,000 pixels deterministically shuffled
            (seed 371371): identical marginals, destroyed order
  M/G/N/O   pair-cell pixel subsets from puzzle.jpg by pair letter,
            using seat-235 geometry (tops/xb) and data/grid.txt;
            reading order, capped at first 30,000 pixels per class.
            O (grey) is included beside M/G/N so the putative signal
            class is measured on the identical footing.

Positive control: synthetic pixels whose plane-0 LSBs encode a
repeated printable byte must score printable > 0.9, proving the
statistic can fire. No extracted bytes are ever printed.

If Pillow is absent: prints PIL_MISSING + PIXEL_LEG_UNRUN=1 and
exits 0 with no pixel verdict (the stock workflow has no pip step;
see agent-371.md for the exact pinned dependency the coordinator
must add). Candidates 0, hits 0 always: this leg measures, it does
not extract candidates.
"""
import os
import random
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
FILES = ["puzzle.jpg", "table.jpg", "chains.jpg", "shanks.jpg"]
SAMPLE_PX = 30000
SAMPLE_BYTES = 8192
BOUND = 0.50


def measure(px, label):
    """Planes 0-2 + masked LSB for one pixel list. Returns violations."""
    violations = 0
    px = px[:SAMPLE_PX]
    for plane in (0, 1, 2):
        bits = [(c >> plane) & 1 for rgb in px for c in rgb]
        nbytes = min(SAMPLE_BYTES, len(bits) // 8)
        by = bytes(sum(bits[i + j] << (7 - j) for j in range(8))
                   for i in range(0, nbytes * 8, 8))
        pr = sum(32 <= b < 127 for b in by) / len(by) if by else 0.0
        frac1 = sum(bits) / len(bits) if bits else 0.0
        print(label, "plane", plane, "px", len(px), "bytes", nbytes,
              "frac1 %.4f printable %.4f" % (frac1, pr))
        if pr >= BOUND:
            violations += 1
    masked = [rgb for rgb in px if max(rgb) > 40]
    bits = [c & 1 for rgb in masked for c in rgb]
    nbytes = min(SAMPLE_BYTES, len(bits) // 8)
    by = bytes(sum(bits[i + j] << (7 - j) for j in range(8))
               for i in range(0, nbytes * 8, 8))
    pr = sum(32 <= b < 127 for b in by) / len(by) if by else 0.0
    frac1 = sum(bits) / len(bits) if bits else 0.0
    print(label, "masked_lsb masked_px", len(masked), "bytes", nbytes,
          "frac1 %.4f printable %.4f" % (frac1, pr))
    if nbytes >= 256 and pr >= BOUND:
        violations += 1
    elif nbytes < 256:
        print(label, "masked_lsb_insufficient_bytes", nbytes)
    return violations


def main():
    try:
        from PIL import Image
    except Exception:
        print("PIL_MISSING")
        print("PIXEL_LEG_UNRUN=1")
        print("candidates 0 hits 0")
        return 0

    violations = 0
    cells = 0
    puzzle_px = None
    for name in FILES:
        path = os.path.join(ROOT, "assets", name)
        px = list(Image.open(path).convert("RGB").getdata())[:SAMPLE_PX]
        if name == "puzzle.jpg":
            puzzle_px = px
        violations += measure(px, name)
        cells += 4

    shuffled = list(puzzle_px)
    random.Random(371371).shuffle(shuffled)
    violations += measure(shuffled, "puzzle_shuffled")
    cells += 4

    # M/G/N/O pair-cell subsets, seat-235 geometry, PIL only.
    grid = [ln.strip() for ln in
            open(os.path.join(ROOT, "data", "grid.txt"))
            if ln.strip()]
    assert len(grid) == 21 and all(len(r) == 50 for r in grid), \
        "grid shape differs from 21x50"
    tops = [25 + 58 * r - (1 if r >= 17 else 0) for r in range(21)]
    xb = [19.25 + 22.25 * c for c in range(51)]
    im = Image.open(os.path.join(ROOT, "assets", "puzzle.jpg")) \
        .convert("RGB")
    width, height = im.size
    all_px = list(im.getdata())
    for letter in ("M", "G", "N", "O"):
        subset = []
        pairs = 0
        for r in range(21):
            for c in range(0, 50, 2):
                if grid[r][c] != letter:
                    continue
                pairs += 1
                x0 = int(round(xb[c]))
                x1 = int(round(xb[c + 2]))
                y0 = max(0, tops[r] - 10)
                y1 = min(tops[r] + 40, 1211, height)
                for y in range(y0, y1):
                    subset.extend(all_px[y * width + x0:
                                         y * width + x1])
        print("class", letter, "pairs", pairs, "px_collected",
              len(subset))
        assert pairs == 20, (letter, pairs)
        violations += measure(subset, "class_" + letter)
        cells += 4

    # Positive control: plane-0 LSBs encode one repeated printable
    # byte; the statistic must score it text-like. Bytes not printed.
    synth_bits = []
    for _ in range(SAMPLE_BYTES):
        synth_bits.extend((0x41 >> (7 - j)) & 1 for j in range(8))
    synth_px = []
    for i in range(0, len(synth_bits), 3):
        chunk = synth_bits[i:i + 3] + [0] * (3 - len(synth_bits[i:i + 3]))
        synth_px.append(tuple(chunk))
    bits = [c & 1 for rgb in synth_px for c in rgb]
    by = bytes(sum(bits[i + j] << (7 - j) for j in range(8))
               for i in range(0, SAMPLE_BYTES * 8, 8))
    pr = sum(32 <= b < 127 for b in by) / len(by)
    print("positive_control printable %.4f" % pr)
    assert pr > 0.9, "detector failed to fire on synthetic text LSBs"

    print("cells_measured", cells, "bound_violations", violations)
    print("PIXEL_LEG_RUN=1")
    print("candidates 0 hits 0")
    assert violations == 0, \
        "printable bound violated; report counts, do not reinterpret"
    return 0


if __name__ == "__main__":
    sys.exit(main())
