#!/usr/bin/env python3
"""Seat 235 counts only: image-editor / manual-placement fingerprints.

Reads assets/puzzle.jpg + data/grid.txt, prints measurements.
Generates no key candidates. Run from repo root:
    python3 experiments/batch-24/check_235_gen.py
"""
import itertools
import statistics as st
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
im = np.array(Image.open(ROOT / "assets/puzzle.jpg").convert("RGB")).astype(float)
H, W, _ = im.shape
lum = im.max(axis=2)
grid = [line.strip() for line in (ROOT / "data/grid.txt").read_text().splitlines() if line.strip()]
tops = [25 + 58 * r - (1 if r >= 17 else 0) for r in range(21)]  # thr-80 band tops
xb = [19.25 + 22.25 * c for c in range(51)]  # nominal cell boundaries


def cls(r, c):
    letter = grid[r][c if c % 2 == 0 else c - 1]
    return {"M": "blue", "G": "blue", "N": "lavender", "O": "grey"}.get(
        letter, "white" if c % 2 == 0 else "pink")


cells = []
for r in range(21):
    for c in range(50):
        x0, x1 = int(round(xb[c])), int(round(xb[c + 1]))
        y0, y1 = tops[r] - 10, min(tops[r] + 40, 1211)  # exclude bottom line y=1211
        w = np.clip(lum[y0:y1, x0:x1] - 20, 0, None)
        yy, xx = np.mgrid[y0:y1, x0:x1]
        m = lum[y0:y1, x0:x1] > 60
        ys, xs = np.where(m)
        cells.append(dict(r=r, c=c, ch=grid[r][c], cls=cls(r, c),
                          wcx=float((w * xx).sum() / w.sum()),
                          wcy=float((w * yy).sum() / w.sum()),
                          x0=int(x0 + xs.min()), x1=int(x0 + xs.max()),
                          y0=int(y0 + ys.min()), y1=int(y0 + ys.max()),
                          n=int(m.sum())))

print(f"image {W}x{H} cells {len(cells)} pairs {len(cells)//2}")
print("colour class cells", dict(Counter(d["cls"] for d in cells)))

# --- horizontal placement: char-corrected column centres ---
by = defaultdict(list)
for d in cells:
    by[d["ch"]].append(d["wcx"] - xb[d["c"]])
off = {ch: st.mean(v) for ch, v in by.items()}
col = [st.mean([cells[r * 50 + c]["wcx"] - off[cells[r * 50 + c]["ch"]]
                for r in range(21)]) for c in range(50)]
diffs = [col[i + 1] - col[i] for i in range(49)]
intra = [diffs[i] for i in range(0, 49, 2)]       # letter -> digit
inter = [diffs[i] for i in range(1, 49, 2)]       # digit -> next letter
print(f"letter->digit centre step mean {st.mean(intra):.3f} sd {st.pstdev(intra):.3f} "
      f"range {min(intra):.3f}..{max(intra):.3f} n {len(intra)}")
print(f"digit->letter centre step mean {st.mean(inter):.3f} sd {st.pstdev(inter):.3f} "
      f"range {min(inter):.3f}..{max(inter):.3f} n {len(inter)}")
print("digit->letter steps alternating:",
      [round(x, 2) for x in inter[:8]], "...")
# single-pitch fit vs pitch + column-mod-4 (pair-parity) fit
for name, X in [("single pitch", [[1, c] for c in range(50)]),
                ("pitch+mod4", [[1, c] + [1 if c % 4 == k else 0 for k in (1, 2, 3)]
                                for c in range(50)])]:
    X = np.array(X, float)
    coef = np.linalg.lstsq(X, np.array(col), rcond=None)[0]
    resid = np.array(col) - X @ coef
    print(f"{name}: pitch {coef[1]:.4f} resid sd {st.pstdev(resid):.4f} "
          f"maxabs {max(abs(resid)):.3f}")
row_x = [st.mean([cells[r * 50 + c]["wcx"] - xb[c] - off[cells[r * 50 + c]["ch"]]
                  for c in range(50)]) for r in range(21)]
print(f"per-row mean x residual sd {st.pstdev(row_x):.4f} "
      f"range {min(row_x):.3f}..{max(row_x):.3f}")

# --- vertical placement ---
byy = defaultdict(list)
for d in cells:
    byy[d["ch"]].append(d["wcy"] - tops[d["r"]])
offy = {ch: st.mean(v) for ch, v in byy.items()}
row = [st.mean([cells[r * 50 + c]["wcy"] - offy[cells[r * 50 + c]["ch"]]
                for c in range(50)]) for r in range(21)]
print("row centre steps", [round(row[i + 1] - row[i], 2) for i in range(20)])
slopes = []
for r in range(21):
    y = [cells[r * 50 + c]["wcy"] - tops[r] - offy[cells[r * 50 + c]["ch"]]
         for c in range(50)]
    slopes.append(float(np.polyfit(range(50), y, 1)[0]))
print(f"baseline slope px/col range {min(slopes):.4f}..{max(slopes):.4f} "
      f"(max drift over 50 cols {50*max(abs(s) for s in slopes):.3f} px)")

# --- glyph bbox heights / gaps (threshold 60, cell-clipped) ---
hby = defaultdict(list)
for d in cells:
    hby[d["ch"]].append(d["y1"] - d["y0"] + 1)
mode_match = sum(Counter(v).most_common(1)[0][1] for v in hby.values())
print(f"glyph height = per-char mode for {mode_match}/{len(cells)} cells; "
      f"letter modes " + " ".join(
          f"{ch}{Counter(hby[ch]).most_common(1)[0][0]}"
          for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"))
gaps_in, gaps_out = [], []
for r in range(21):
    row_cells = cells[r * 50:(r + 1) * 50]
    for i in range(49):
        g = row_cells[i + 1]["x0"] - row_cells[i]["x1"] - 1
        (gaps_in if i % 2 == 0 else gaps_out).append(g)
for name, g in [("letter->digit ink gap", gaps_in), ("digit->letter ink gap", gaps_out)]:
    print(f"{name} mean {st.mean(g):.2f} sd {st.pstdev(g):.2f} "
          f"range {min(g)}..{max(g)} zero-gaps {sum(1 for x in g if x <= 0)}/{len(g)}")

# --- colour cores (median of top-decile-luminance pixels per cell) ---
for d in cells:
    r, c = d["r"], d["c"]
    x0, x1 = int(round(xb[c])) + 2, int(round(xb[c + 1])) - 2
    patch = im[tops[r] - 2:tops[r] + 30, x0:x1]
    L = patch.max(axis=2)
    d["med"] = np.median(patch[L >= np.percentile(L, 90)], axis=0)
for k in ("white", "pink", "blue", "lavender", "grey"):
    ds = [d for d in cells if d["cls"] == k]
    meds = np.array([d["med"] for d in ds])
    corrs = [abs(np.corrcoef([d["r"] for d in ds], meds[:, i])[0, 1]) for i in range(3)]
    corrs += [abs(np.corrcoef([d["c"] for d in ds], meds[:, i])[0, 1]) for i in range(3)]
    print(f"{k} n {len(ds)} core mean RGB {np.round(meds.mean(axis=0),1)} "
          f"cell-median sd {np.round(meds.std(axis=0),2)} max |spatial corr| {max(corrs):.3f}")
bg = lum < 20
print(f"background px frac {bg.mean():.3f} median RGB {np.median(im[bg], axis=0)}; "
      f"line y=1211 mean RGB {np.round(im[1211].mean(axis=0),1)}; "
      f"below-line y>=1217 mean RGB {np.round(im[1217:].mean(axis=(0,1)),2)}")

# --- white-edge anti-aliasing: channel spread / subpixel fringe ---
spreads, left_rb, right_rb = [], [], []
for d in cells:
    if d["cls"] != "white":
        continue
    r, c = d["r"], d["c"]
    x0, x1 = int(round(xb[c])), int(round(xb[c + 1]))
    patch = im[tops[r] - 2:tops[r] + 30, x0:x1]
    L = patch.max(axis=2)
    edge = (L > 30) & (L < 200)
    spreads.extend((patch[edge].max(axis=1) - patch[edge].min(axis=1)).tolist())
    rb = patch[:, :, 0] - patch[:, :, 2]
    cols_idx = np.arange(patch.shape[1])[None, :]
    left_rb.extend(rb[edge & (cols_idx < 11)].tolist())
    right_rb.extend(rb[edge & (cols_idx >= 11)].tolist())
print(f"white edge px {len(spreads)} channel-spread mean {st.mean(spreads):.2f} "
      f"median {st.median(spreads):.0f}; R-B left {st.mean(left_rb):.3f} "
      f"right {st.mean(right_rb):.3f}")

# --- template repeatability by pair parity (bottom line masked) ---
def patch(r, c):
    p = c // 2
    base = int(round(19.25 + 44.5 * p)) + (22 if c % 2 else 0)
    y0, y1 = tops[r] - 2, min(tops[r] + 30, 1211)
    out = np.full((32, 22, 3), 5.0)
    out[:y1 - y0] = im[y0:y1, base:base + 22]
    return out


groups = defaultdict(list)
for d in cells:
    groups[(d["ch"], d["cls"])].append((d["r"], d["c"]))
same, diff, scores = [], [], []
for (ch, k), ds in groups.items():
    if len(ds) < 4:
        continue
    for a, b in itertools.combinations(ds, 2):
        mae = float(np.abs(patch(*a) - patch(*b)).mean())
        (same if (a[1] // 2) % 2 == (b[1] // 2) % 2 else diff).append(mae)
for (ch, k, par), ds in [( (ch, k, par),
                           [x for x in ds if (x[1] // 2) % 2 == par])
                          for (ch, k), ds in groups.items() for par in (0, 1)]:
    if len(ds) < 3:
        continue
    stack = np.stack([patch(r, c) for r, c in ds])
    med = np.median(stack, axis=0)
    for (r, c), p in zip(ds, stack):
        scores.append((float(np.abs(p - med).mean()), r + 1, c + 1, ch, k))
scores.sort(reverse=True)
print(f"same-char template MAE same pair-parity {st.mean(same):.2f} n {len(same)}; "
      f"diff pair-parity {st.mean(diff):.2f} n {len(diff)}")
print(f"template-to-median MAE median {st.median([s[0] for s in scores]):.2f} "
      f"p99 {np.percentile([s[0] for s in scores], 99):.2f} "
      f"max {scores[0][0]:.2f} at row {scores[0][1]} col {scores[0][2]} "
      f"{scores[0][3]} {scores[0][4]}")
print("candidates 0 hits 0")
