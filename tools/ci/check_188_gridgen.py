#!/usr/bin/env python3
"""Seat 188 census: grid rendering geometry / colour classes.

Statistics/census only. Oracle candidates: 0. Cap: 1,000 glyph cells
(rows 1-20; row 21 Q-tails split column components) + 21 row bands.
Reproduces the local image-reading census reported in
experiments/batch-19/agent-188.md under CI. Not run locally by author.
"""
import collections
import math
import statistics as st
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"


def main():
    grid = [ln.strip() for ln in (ROOT / "data/grid.txt").read_text().splitlines() if ln.strip()]
    assert len(grid) == 21 and all(len(r) == 50 for r in grid), "grid shape"
    letters = [r[i] for r in grid for i in range(0, 50, 2)]
    assert all(letters[i] == CYCLE[i % 26] for i in range(525)), "letter cycle"
    cls_count = collections.Counter(
        {"M": "blue", "G": "blue", "N": "lav", "O": "grey"}.get(ch, "default")
        for ch in letters)
    assert cls_count == {"default": 445, "blue": 40, "lav": 20, "grey": 20}, cls_count
    print("grid 21x50 pairs=525 cycle=exact classes=", dict(cls_count))

    try:
        from PIL import Image, ImageChops
    except ImportError:
        print("PIL_MISSING no pixel verdict")
        return 0

    im = Image.open(ROOT / "assets/puzzle.jpg").convert("RGB")
    w, h = im.size
    assert (w, h) == (1155, 1224), (w, h)
    r, g, b = im.split()
    lum = ImageChops.lighter(ImageChops.lighter(r, g), b)
    mask = lum.point(lambda v: 255 if v > 60 else 0)
    bbox = mask.getbbox()
    print("dims", w, h, "bright_bbox", bbox,
          "margins_LRTB", bbox[0], w - bbox[2], bbox[1], h - bbox[3])

    bands, start = [], None
    for y in range(h):
        lit = mask.crop((0, y, w, y + 1)).getbbox() is not None
        if lit and start is None:
            start = y
        if not lit and start is not None:
            bands.append((start, y - 1)); start = None
    if start is not None:
        bands.append((start, h - 1))
    assert len(bands) == 21, bands
    pitches = [bands[i + 1][0] - bands[i][0] for i in range(20)]
    heights = [y1 - y0 + 1 for y0, y1 in bands]
    print("row_bands=21 pitches", collections.Counter(pitches),
          "heights", collections.Counter(heights))
    assert st.median(pitches) == 58 and min(pitches) >= 57
    assert all(27 <= x <= 29 for x in heights)

    px = im.load()
    starts_all, centres_all = [], []
    colour = collections.defaultdict(list)
    widths = collections.defaultdict(list)
    for row in range(20):  # row 21 excluded: Q tails split components
        y0, y1 = bands[row]
        data = list(mask.crop((0, y0, w, y1 + 1)).getdata())
        cols = [0] * w
        for i, v in enumerate(data):
            if v:
                cols[i % w] += 1
        comps, s = [], None
        for x, v in enumerate(cols):
            if v and s is None:
                s = x
            if not v and s is not None:
                comps.append((s, x - 1)); s = None
        assert len(comps) == 50, (row + 1, len(comps))
        starts_all.append([a for a, _ in comps])
        centres_all.append([(a + b) / 2 for a, b in comps])
        for i in range(25):
            letter = grid[row][2 * i]
            cls = {"M": "blue", "G": "blue", "N": "lav", "O": "grey"}.get(letter, "default")
            for j, role in ((2 * i, "letter"), (2 * i + 1, "digit")):
                a, bb = comps[j]
                widths[grid[row][j]].append(bb - a + 1)
                vals = []
                for y in range(y0, y1 + 1):
                    for x in range(a, bb + 1):
                        p = px[x, y]
                        if cls == "grey":
                            if max(p) > 90 and max(p) - min(p) < 25:
                                vals.append(p)
                        elif max(p) > 150:
                            vals.append(p)
                if vals:
                    colour[(cls, role)].append(
                        tuple(sum(p[k] for p in vals) / len(vals) for k in range(3)))

    def fit(rows):
        slopes, resid = [], []
        xs = list(range(50)); mx = st.mean(xs)
        for row in rows:
            my = st.mean(row)
            slope = sum((x - mx) * (v - my) for x, v in zip(xs, row)) / \
                sum((x - mx) ** 2 for x in xs)
            inter = my - slope * mx
            slopes.append(slope)
            resid += [v - (inter + slope * x) for x, v in zip(xs, row)]
        return st.median(slopes), math.sqrt(st.mean([e * e for e in resid])), max(abs(e) for e in resid)

    s_slope, s_sd, s_max = fit(starts_all)
    c_slope, c_sd, c_max = fit(centres_all)
    print(f"mono_fit slope={c_slope:.3f} centre_resid_sd={c_sd:.2f} max={c_max:.2f} "
          f"start_resid_sd={s_sd:.2f} max={s_max:.2f}")
    # Monospace/cell-grid prediction: one advance, sub-pixel centre residuals.
    assert 22.0 < c_slope < 22.5 and c_sd < 1.0 and s_sd < 1.2
    print("ink_width_median I/W/0/1 =",
          st.median(widths["I"]), st.median(widths["W"]),
          st.median(widths["0"]), st.median(widths["1"]))

    means = {}
    for key in sorted(colour):
        v = colour[key]
        means[key] = tuple(st.mean(p[k] for p in v) for k in range(3))
        print("colour", key, "n=", len(v),
              "meanRGB=", tuple(round(x, 1) for x in means[key]))
    # Colour = f(letter class, role), tight pastel clusters on near-black.
    assert means[("default", "letter")][0] > 220
    assert means[("default", "digit")][0] - means[("default", "digit")][1] > 50  # pink
    assert means[("blue", "letter")][2] - means[("blue", "letter")][0] > 40
    assert means[("lav", "letter")][2] - means[("lav", "letter")][0] > 20
    assert abs(means[("grey", "letter")][0] - means[("grey", "letter")][2]) < 10
    assert 100 < means[("grey", "letter")][0] < 140
    print("candidates_checked=0 hits=0 verdict=mono_cell_rendering_colour_by_letter")
    return 0


if __name__ == "__main__":
    sys.exit(main())
