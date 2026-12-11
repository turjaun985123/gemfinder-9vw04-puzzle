"""Seat 159, batch 16, Round 2: left/right face asymmetry hunt.

Roster line (agents/ROSTER2.md, batch 16): "Left/right face asymmetry
hunt in 2026-12-11 image (pixel diff of two grid blocks)".

ARCHIVAL STATE AT WRITE TIME (verified by directory census, seat 159):
the 2026-12-11 wikiHow-mirror image is NOT in this repo. sources/ has
27 .md reading copies but only 26 .png screenshots; the sole .md with
no matching .png is sources/gemfinderofx-2026-12-11.md. assets/ holds
only bingo.mp4, chains.jpg, puzzle.jpg, rainbow.mp4, shanks.jpg,
table.jpg. So this script has two modes:

  1. Image absent (current): print the census (file counts, header
     dimensions / segment-or-chunk counts for the existing JPEGs),
     run the synthetic self-test of the diff logic, print NOT_RUN
     loudly, exit 0. No pixel claim is made.
  2. Image present at one of CANDIDATES (coordinator archives the
     original post image there): locate the two black grid blocks,
     reduce each to a 21x25 grid of pair-cells (21 rows x 25 letter+
     digit pairs, matching data/grid.txt), and compare left vs right
     under identity / hflip / vflip / both. Report per-transform mean
     abs channel diff, count and (row, pair-col) positions of cells
     differing beyond threshold, block bbox sizes (scale check), and
     per-expected-colour-class mean RGB per block (recolour check
     against data/grid.txt: O=grey, M/G=blue, N=lavender, else
     white-letter/pink-digit). Metadata: counts only (info keys,
     EXIF tags, PNG text chunks); no metadata values printed.

Dependencies: stdlib only for mode 1 and the header census. Mode 2
needs Pillow (PIL) for JPEG/PNG decode; it is NOT in the current CI
workflow (setup-python only), so the coordinator must add
`pip install pillow` to this seat's CI step once the image is
archived. Without PIL the script prints PIL_MISSING + header census
and exits 0 without a pixel verdict. A pure-python PNG decoder was
rejected: X serves JPEG for post images, and a hand-rolled JPEG
decoder is exactly the kind of unverified machinery this programme
does not ship.

Operation cap (declared, <= 20,000): downscaled block-location mask
<= 120x120 = 14,400 cells visited once; cell comparisons
525 cells x 4 transforms = 2,100; colour-class census 2 x 525 =
1,050; synthetic self-test 3 x 525 = 1,575. Total <= 19,125.
No oracle candidates are constructed or checked; hits are 0 by
construction. Pixel counts/diffs and cell positions only are printed.
"""
import os
import struct
import sys
from collections import Counter, deque

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
CANDIDATES = [
    "sources/gemfinderofx-2026-12-11.png",
    "sources/gemfinderofx-2026-12-11.jpg",
    "sources/gemfinderofx-2026-12-11.jpeg",
    "assets/mirror.png",
    "assets/mirror.jpg",
    "assets/mirror.jpeg",
]
ROWS, PAIR_COLS = 21, 25
DIFF_THRESH = 25  # max per-channel mean-colour difference for a cell


def header_census(path):
    """Dimensions + segment/chunk type counts, stdlib only, no decode."""
    with open(path, "rb") as fh:
        data = fh.read()
    out = {"bytes": len(data)}
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        out["format"] = "png"
        chunks = Counter()
        i = 8
        while i + 8 <= len(data):
            length = struct.unpack(">I", data[i:i + 4])[0]
            ctype = data[i + 4:i + 8].decode("latin1")
            chunks[ctype] += 1
            if ctype == "IHDR" and length >= 8:
                out["width"], out["height"] = struct.unpack(
                    ">II", data[i + 8:i + 16])
            i += 12 + length
            if ctype == "IEND":
                break
        out["chunks"] = dict(sorted(chunks.items()))
        out["text_chunks"] = chunks.get("tEXt", 0) + chunks.get("iTXt", 0) \
            + chunks.get("zTXt", 0)
    elif data[:2] == b"\xff\xd8":
        out["format"] = "jpeg"
        segs = Counter()
        i = 2
        while i + 4 <= len(data) and data[i] == 0xFF:
            marker = data[i + 1]
            if marker == 0xDA:  # start of scan: entropy data follows
                segs["SOS"] += 1
                break
            if marker == 0x01 or 0xD0 <= marker <= 0xD9:
                i += 2
                continue
            length = struct.unpack(">H", data[i + 2:i + 4])[0]
            segs["APP%d" % (marker - 0xE0) if 0xE0 <= marker <= 0xEF
                 else "FF%02X" % marker] += 1
            if marker in (0xC0, 0xC1, 0xC2) and length >= 7:
                out["height"], out["width"] = struct.unpack(
                    ">HH", data[i + 5:i + 9])
            i += 2 + length
        out["segments"] = dict(sorted(segs.items()))
        out["app1_exif_or_xmp"] = segs.get("APP1", 0)
    else:
        out["format"] = "unknown"
    return out


def grid_classes():
    """Expected colour class per pair-cell from data/grid.txt."""
    with open(os.path.join(ROOT, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == ROWS and all(len(r) == 50 for r in rows), \
        "grid.txt shape changed; seat 159 assumptions void"
    classes = []
    for r in rows:
        row = []
        for c in range(0, 50, 2):
            letter = r[c]
            if letter == "O":
                row.append("grey")
            elif letter in "MG":
                row.append("blue")
            elif letter == "N":
                row.append("lavender")
            else:
                row.append("white_pink")
        classes.append(row)
    return classes


def cell_diff(left, right):
    """left/right: 21x25 lists of (r,g,b) cell means.

    Returns (mean abs channel diff, [(row, pair_col), ...] differing).
    """
    total, differing = 0.0, []
    for r in range(ROWS):
        for c in range(PAIR_COLS):
            d = [abs(left[r][c][k] - right[r][c][k]) for k in range(3)]
            total += sum(d) / 3.0
            if max(d) > DIFF_THRESH:
                differing.append((r, c))
    return total / (ROWS * PAIR_COLS), differing


def transforms(cells):
    return {
        "identity": cells,
        "hflip": [list(reversed(row)) for row in cells],
        "vflip": list(reversed(cells)),
        "both": [list(reversed(row)) for row in reversed(cells)],
    }


def self_test():
    base = [[(r * 7 % 256, c * 11 % 256, 128)
             for c in range(PAIR_COLS)] for r in range(ROWS)]
    mean, diff = cell_diff(base, transforms(base)["identity"])
    assert mean == 0.0 and diff == [], "identical blocks must diff 0"
    mean, diff = cell_diff(base, transforms(base)["hflip"])
    assert len(diff) > 400, "mirrored synthetic must diff widely"
    altered = [row[:] for row in base]
    altered[3][7] = (255, 255, 255)
    mean, diff = cell_diff(base, altered)
    assert diff == [(3, 7)], "single altered cell must be located"
    print("self_test: PASS (identical=0, mirrored>400 cells, "
          "single-cell located)")


def find_block_bbox(mask, x0, x1):
    """Largest dark connected component with x in [x0, x1).

    mask: list of rows of bool. Returns (bbox, dark_count) in mask
    coordinates or (None, 0). Each cell visited once (cap accounting).
    """
    h, w = len(mask), len(mask[0])
    seen = [[False] * w for _ in range(h)]
    best, best_count = None, 0
    for sy in range(h):
        for sx in range(x0, x1):
            if not mask[sy][sx] or seen[sy][sx]:
                continue
            queue, seen[sy][sx] = deque([(sy, sx)]), True
            count, minx, maxx, miny, maxy = 0, sx, sx, sy, sy
            while queue:
                y, x = queue.popleft()
                count += 1
                minx, maxx = min(minx, x), max(maxx, x)
                miny, maxy = min(miny, y), max(maxy, y)
                for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    ny, nx = y + dy, x + dx
                    if 0 <= ny < h and x0 <= nx < x1 \
                            and mask[ny][nx] and not seen[ny][nx]:
                        seen[ny][nx] = True
                        queue.append((ny, nx))
            if count > best_count:
                best, best_count = (minx, miny, maxx + 1, maxy + 1), count
    return best, best_count


def analyse_image(path):
    try:
        from PIL import Image
    except ImportError:
        print("PIL_MISSING: Pillow not installed; header census only, "
              "no pixel verdict. Coordinator: pip install pillow.")
        return
    im = Image.open(path).convert("RGB")
    print("image: %s size=%dx%d" % (path, im.width, im.height))
    try:
        print("metadata_counts: info_keys=%d exif_tags=%d text_chunks=%d"
              % (len(im.info), len(im.getexif()),
                 len(getattr(im, "text", {}) or {})))
    except Exception as exc:  # counts only; never let metadata kill diff
        print("metadata_counts: unavailable (%s)" % type(exc).__name__)

    scale = min(120.0 / im.width, 120.0 / im.height, 1.0)
    sw, sh = max(2, int(im.width * scale)), max(2, int(im.height * scale))
    small = im.resize((sw, sh), Image.NEAREST)
    px = list(small.getdata())
    mask = [[max(px[y * sw + x]) < 48 for x in range(sw)]
            for y in range(sh)]
    print("mask: %dx%d cells=%d dark=%d"
          % (sw, sh, sw * sh, sum(sum(row) for row in mask)))

    boxes = []
    for label, x0, x1 in (("left", 0, sw // 2), ("right", sw // 2, sw)):
        bbox, count = find_block_bbox(mask, x0, x1)
        if bbox is None or count < 100:
            print("BLOCK_DETECTION_FAILED: %s half largest dark "
                  "component count=%d" % (label, count))
            return
        boxes.append(tuple(int(v / scale) for v in bbox))
        print("block %s: bbox=%s size=%dx%d dark_cells=%d"
              % (label, boxes[-1], boxes[-1][2] - boxes[-1][0],
                 boxes[-1][3] - boxes[-1][1], count))
    lw = boxes[0][2] - boxes[0][0]
    rw = boxes[1][2] - boxes[1][0]
    lh = boxes[0][3] - boxes[0][1]
    rh = boxes[1][3] - boxes[1][1]
    print("scale_ratio: width R/L=%.4f height R/L=%.4f"
          % (rw / lw, rh / lh))

    cells = []
    for bbox in boxes:
        block = im.crop(bbox).resize((PAIR_COLS, ROWS), Image.BOX)
        data = list(block.getdata())
        cells.append([data[r * PAIR_COLS:(r + 1) * PAIR_COLS]
                      for r in range(ROWS)])
    for name, right in transforms(cells[1]).items():
        mean, diff = cell_diff(cells[0], right)
        print("diff %-8s mean_abs=%.3f differing_cells=%d/525 "
              "positions=%s" % (name, mean, len(diff), diff[:60]))

    classes = grid_classes()
    for label, block_cells in (("left", cells[0]), ("right", cells[1])):
        sums, counts = {}, Counter()
        for r in range(ROWS):
            for c in range(PAIR_COLS):
                cls = classes[r][c]
                counts[cls] += 1
                acc = sums.setdefault(cls, [0, 0, 0])
                for k in range(3):
                    acc[k] += block_cells[r][c][k]
        for cls in sorted(counts):
            mean_rgb = tuple(round(sums[cls][k] / counts[cls], 1)
                             for k in range(3))
            print("class_mean %s %-10s n=%d rgb=%s"
                  % (label, cls, counts[cls], mean_rgb))


def main():
    print("seat159 mirror asymmetry: cap<=20000 ops, candidates=0")
    classes = grid_classes()
    print("grid.txt: 21x50, pair classes=%s"
          % dict(Counter(c for row in classes for c in row)))
    self_test()

    src = os.path.join(ROOT, "sources")
    mds = sorted(f for f in os.listdir(src) if f.endswith(".md"))
    pngs = sorted(f for f in os.listdir(src) if f.endswith(".png"))
    unpaired = [f for f in mds if f[:-3] + ".png" not in pngs]
    print("sources census: md=%d png=%d md_without_png=%s"
          % (len(mds), len(pngs), unpaired))
    assets = sorted(os.listdir(os.path.join(ROOT, "assets")))
    print("assets census: %s" % assets)
    for name in assets:
        if name.rsplit(".", 1)[-1].lower() in ("jpg", "jpeg", "png"):
            print("header %s: %s"
                  % (name, header_census(
                      os.path.join(ROOT, "assets", name))))

    found = [p for p in CANDIDATES
             if os.path.exists(os.path.join(ROOT, p))]
    if not found:
        print("NOT_RUN: 2026-12-11 mirror image absent from repo "
              "(looked for %s); pixel diff not performed, no pixel "
              "claim. Archive the original post image at "
              "sources/gemfinderofx-2026-12-11.png and add "
              "'pip install pillow' to this CI step to run it."
              % CANDIDATES)
        print("checked=0 hits=0")
        return 0
    path = os.path.join(ROOT, found[0])
    print("header %s: %s" % (found[0], header_census(path)))
    analyse_image(path)
    print("checked=0 hits=0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
