#!/usr/bin/env python3
"""Seat 169: '#' plate / rainbow-table image census (CI only, not run locally).

Verifies, within a declared cap of 20,000 operations:
  1. assets/table.jpg exists; JPEG header segment census (counts only,
     no metadata values), dimensions, EOI-at-end check.
  2. data/grid.txt shape / pair-class census and '#' count, for the
     image-vs-grid comparison in experiments/batch-17/agent-169.md.
  3. Synthetic self-test of the sampled-pixel classifier.
  4. If Pillow is available: stride-10 sampled pixel census
     (<= 141x113 = 15,933 samples): near-white / near-black / saturated
     counts, near-black sample bbox (the '#' glyph), and mean hue in
     7 left-to-right column bands (gradient-order check).
     Without Pillow prints PIL_MISSING and makes no pixel verdict.
Candidates checked: 0 by construction. Counts/positions only.
"""
import colorsys
import os
import struct
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
TABLE = os.path.join(ROOT, "assets", "table.jpg")
GRID = os.path.join(ROOT, "data", "grid.txt")
OPS = 0
CAP = 20000


def tick(n=1):
    global OPS
    OPS += n
    assert OPS <= CAP, f"op cap exceeded: {OPS} > {CAP}"


def header_census(path):
    """Pre-SOS JPEG segment census, counts only."""
    data = open(path, "rb").read()
    assert data[:2] == b"\xff\xd8", "not a JPEG (no SOI)"
    counts, dims, i = {}, None, 2
    while i < len(data) - 1:
        tick()
        assert data[i] == 0xFF, f"marker expected at {i}"
        marker = data[i + 1]
        name = {0xE0: "APP0", 0xE1: "APP1", 0xE2: "APP2", 0xDB: "DQT",
                0xC2: "SOF2", 0xC4: "DHT", 0xFE: "COM",
                0xDA: "SOS"}.get(marker, f"M{marker:02X}")
        counts[name] = counts.get(name, 0) + 1
        if marker == 0xDA:  # SOS: entropy data follows; stop census
            break
        (length,) = struct.unpack(">H", data[i + 2:i + 4])
        if marker == 0xC2:
            h, w = struct.unpack(">HH", data[i + 5:i + 9])
            dims = (w, h)
        i += 2 + length
    print(f"table.jpg bytes={len(data)} dims={dims} segments={counts} "
          f"eoi_at_end={data[-2:] == bytes([0xFF, 0xD9])}")
    assert counts.get("APP1", 0) == 0, "APP1 (EXIF/XMP) present: finding!"
    assert counts.get("COM", 0) == 0, "COM segment present: finding!"
    return dims


def grid_census():
    rows = [ln.rstrip("\n") for ln in open(GRID)]
    tick(len(rows))
    assert len(rows) == 21 and all(len(r) == 50 for r in rows)
    pairs = [r[i:i + 2] for r in rows for i in range(0, 50, 2)]
    tick(len(pairs))
    cls = {"blue_MG": 0, "lavender_N": 0, "grey_O": 0, "default": 0}
    for p in pairs:
        key = {"M": "blue_MG", "G": "blue_MG", "N": "lavender_N",
               "O": "grey_O"}.get(p[0], "default")
        cls[key] += 1
    hashes = sum(r.count("#") for r in rows)
    print(f"grid 21x50 pairs={len(pairs)} classes={cls} hash_chars={hashes}")
    assert cls == {"blue_MG": 40, "lavender_N": 20, "grey_O": 20,
                   "default": 445} and hashes == 0


def classify(r, g, b):
    """Return 'white' | 'black' | hue-degrees float for saturated px."""
    if r > 240 and g > 240 and b > 240:
        return "white"
    if r < 40 and g < 40 and b < 40:
        return "black"
    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    if s > 0.5 and v > 0.3:
        return h * 360.0
    return "other"


def self_test():
    cases = [((254, 254, 254), "white"), ((0, 0, 0), "black"),
             ((255, 0, 0), 0.0), ((0, 255, 0), 120.0),
             ((0, 0, 255), 240.0), ((128, 128, 128), "other")]
    for rgb, want in cases:
        tick()
        got = classify(*rgb)
        ok = abs(got - want) < 1 if isinstance(want, float) else got == want
        assert ok, f"classify{rgb}={got} want {want}"
    print("self-test OK (6 classifier cases)")


def pixel_census(dims):
    try:
        from PIL import Image
    except ImportError:
        print("PIL_MISSING: no pixel verdict (coordinator: pip install pillow)")
        return
    im = Image.open(TABLE).convert("RGB")
    assert im.size == dims, f"dims mismatch {im.size} vs header {dims}"
    w, h = im.size
    stride = 10
    counts = {"white": 0, "black": 0, "other": 0, "saturated": 0}
    black_bbox = [w, h, -1, -1]
    band_hues = [[] for _ in range(7)]  # 7 left-to-right column bands
    px = im.load()
    for y in range(0, h, stride):
        for x in range(0, w, stride):
            tick()
            c = classify(*px[x, y])
            if isinstance(c, float):
                counts["saturated"] += 1
                band_hues[min(6, x * 7 // w)].append(c)
            else:
                counts[c] += 1
                if c == "black":
                    black_bbox = [min(black_bbox[0], x), min(black_bbox[1], y),
                                  max(black_bbox[2], x), max(black_bbox[3], y)]
    means = [round(sum(b) / len(b), 1) if b else None for b in band_hues]
    print(f"sampled counts={counts} black_sample_bbox={black_bbox}")
    print(f"band mean hues L->R (deg)={means} band_n={[len(b) for b in band_hues]}")
    # Pre-registered expectations (agent-036 / visual read): exactly one
    # central '#' glyph -> black samples cluster near image centre x;
    # gradient order red->violet -> band hues broadly increasing
    # (band 0 red wraps near 0/360, so compare bands 1..6 monotonic-ish).
    assert counts["black"] > 50, "near-black glyph samples missing"
    cx = (black_bbox[0] + black_bbox[2]) / 2
    assert abs(cx - w / 2) < 0.05 * w, f"glyph not centred: cx={cx}"
    assert all(means[i] is not None for i in range(7))
    assert means[1] < means[3] < means[5], f"gradient order broken: {means}"
    print("pixel census consistent with single centred '#' + L->R rainbow")


def main():
    if not os.path.exists(TABLE):
        print("NOT_RUN: assets/table.jpg absent (archival gap)")
        return 0
    dims = header_census(TABLE)
    grid_census()
    self_test()
    pixel_census(dims)
    print(f"ops={OPS} cap={CAP} candidates=0 hits=0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
