#!/usr/bin/env python3
"""Seat 333: exact palette values vs tool-default palettes.

Counts/measurements only; 0 key candidates, 0 hits by construction.

Legs:
 1. Stdlib archived-centre leg (always runs): core-colour centres
    archived by seats 002/188/235 vs representative HTML-named,
    Google Docs/Sheets, Office, matplotlib and PIL-default palettes.
    Raw Euclidean distance plus a forward JPEG-attenuation fit
    (predicted = a*source + b*white_neighbour + (1-a-b)*bg5),
    in both sRGB-encoded space and Display-P3-encoded space
    (puzzle.jpg carries a stock Apple Display P3 ICC, seat 010/274,
    so encoded triplets may be P3 coordinates, not sRGB).
 2. Optional Pillow leg: re-measure per-class eroded-core
    median/mode/q90 from assets/puzzle.jpg. Prints PIL_MISSING and
    makes no pixel verdict if Pillow is absent (stock CI has no
    pip step; seats 159/169/176/274). A pure-stdlib JPEG decoder
    for this 10-scan progressive 4:2:0 file is not attempted:
    writing one unrun would risk a silently wrong measurement.

No assertion encodes the hypothesis verdict; assertions cover only
positive controls and (Pillow leg) cell/class counts, so CI green
means the measurement ran, whichever way the distances land.
"""
import collections
import math
import os
import statistics

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
BG = (5.0, 5.0, 5.0)  # archived background mode (seats 002/010/235)

# Archived core centres. 002: median of strongly classified core px.
# 235: mean of per-cell median of top-decile-luminance px (bright-
# biased by construction). 188: core approx (pink/white) / cell-mean
# approx (blue/lavender/grey), least precise, kept for spread only.
ARCHIVED = {
    "seat002_median": {
        "white": (247, 247, 247), "pink": (219, 135, 224),
        "blue": (171, 198, 233), "lavender": (200, 197, 234),
        "grey": (121, 121, 121), "background": (5, 5, 5)},
    "seat235_topdecile": {
        "white": (250.0, 249.9, 250.0), "pink": (225.6, 135.0, 231.9),
        "blue": (171.8, 200.4, 239.9), "lavender": (202.0, 198.9, 241.0),
        "grey": (126.5, 126.4, 126.6), "background": (5, 5, 5)},
    "seat188_approx": {
        "white": (254, 254, 254), "pink": (232, 133, 240),
        "blue": (162, 187, 221), "lavender": (191, 189, 225),
        "grey": (120, 120, 120), "background": (5, 5, 5)},
}
CLASSES = ["white", "pink", "blue", "lavender", "grey", "background"]
CHROMATIC = ["pink", "blue", "lavender"]


def hx(s):
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


# Representative palettes. HTML: hue-relevant subset of the 148 CSS
# named colours (other hues cannot be nearest to these classes).
# Google: grey row + cornflower/blue/purple/magenta columns of the
# Docs/Sheets picker. Office: standard row + 2013/2007 theme accents
# with RGB-mix tints/shades generated below (Office HSL tints differ
# by a few units; the Office leg is therefore approximate).
# matplotlib: tab10/tab20/Pastel1/Paired/Set3/Accent.
# PIL: ImageColor names are the CSS/X11 names and ImageDraw/Image.new
# defaults are white/black, so the PIL family collapses to HTML
# names + white/black and is not tabulated separately.
HTML = {
    "white": "FFFFFF", "snow": "FFFAFA", "ghostwhite": "F8F8FF",
    "whitesmoke": "F5F5F5", "lavenderblush": "FFF0F5",
    "black": "000000", "dimgray": "696969", "gray": "808080",
    "darkgray": "A9A9A9", "silver": "C0C0C0", "lightgray": "D3D3D3",
    "gainsboro": "DCDCDC",
    "pink": "FFC0CB", "lightpink": "FFB6C1", "hotpink": "FF69B4",
    "deeppink": "FF1493", "palevioletred": "DB7093",
    "orchid": "DA70D6", "violet": "EE82EE", "plum": "DDA0DD",
    "thistle": "D8BFD8", "lavender": "E6E6FA", "fuchsia": "FF00FF",
    "mediumorchid": "BA55D3", "darkorchid": "9932CC",
    "blueviolet": "8A2BE2", "mediumpurple": "9370DB",
    "rebeccapurple": "663399", "purple": "800080",
    "slateblue": "6A5ACD", "mediumslateblue": "7B68EE",
    "lightblue": "ADD8E6", "lightsteelblue": "B0C4DE",
    "powderblue": "B0E0E6", "skyblue": "87CEEB",
    "lightskyblue": "87CEFA", "cornflowerblue": "6495ED",
    "deepskyblue": "00BFFF", "dodgerblue": "1E90FF",
    "royalblue": "4169E1", "steelblue": "4682B4",
    "aliceblue": "F0F8FF", "blue": "0000FF",
}
GOOGLE = {
    "black": "000000", "dark_gray_4": "434343",
    "dark_gray_3": "666666", "dark_gray_2": "999999",
    "dark_gray_1": "B7B7B7", "gray": "CCCCCC",
    "light_gray_1": "D9D9D9", "light_gray_2": "EFEFEF",
    "light_gray_3": "F3F3F3", "white": "FFFFFF",
    "cornflower": "4A86E8", "light_cornflower_3": "C9DAF8",
    "light_cornflower_2": "A4C2F4", "light_cornflower_1": "6D9EEB",
    "dark_cornflower_1": "3C78D8", "dark_cornflower_2": "1155CC",
    "dark_cornflower_3": "1C4587",
    "blue": "0000FF", "light_blue_3": "CFE2F3",
    "light_blue_2": "9FC5E8", "light_blue_1": "6FA8DC",
    "dark_blue_1": "3D85C6", "dark_blue_2": "0B5394",
    "dark_blue_3": "073763",
    "purple": "9900FF", "light_purple_3": "D9D2E9",
    "light_purple_2": "B4A7D6", "light_purple_1": "8E7CC3",
    "dark_purple_1": "674EA7", "dark_purple_2": "351C75",
    "dark_purple_3": "20124D",
    "magenta": "FF00FF", "light_magenta_3": "EAD1DC",
    "light_magenta_2": "D5A6BD", "light_magenta_1": "C27BA0",
    "dark_magenta_1": "A64D79", "dark_magenta_2": "741B47",
    "dark_magenta_3": "4C1130",
}
OFFICE_BASE = {
    "std_dark_red": "C00000", "std_red": "FF0000",
    "std_orange": "ED7D31", "std_yellow": "FFC000",
    "std_light_green": "92D050", "std_green": "00B050",
    "std_light_blue": "00B0F0", "std_blue": "0070C0",
    "std_dark_blue": "002060", "std_purple": "7030A0",
    "theme2013_accent1": "4472C4", "theme2013_accent2": "ED7D31",
    "theme2013_accent3_grey": "A5A5A5", "theme2013_accent4": "FFC000",
    "theme2013_accent5": "5B9BD5", "theme2013_accent6": "70AD47",
    "theme2007_accent1": "4F81BD", "theme2007_accent2": "C0504D",
    "theme2007_accent3": "9BBB59", "theme2007_accent4": "8064A2",
    "theme2007_accent5": "4BACC6", "theme2007_accent6": "F79646",
    "black": "000000", "white": "FFFFFF", "grey_50pct": "808080",
}


def office_palette():
    pal = {}
    for name, code in OFFICE_BASE.items():
        rgb = hx(code)
        pal[name] = rgb
        for pct in (20, 40, 60, 80):  # tint: mix toward white
            pal["%s_tint%d" % (name, pct)] = tuple(
                round(c + (255 - c) * pct / 100.0) for c in rgb)
        for pct in (25, 50):  # shade: mix toward black
            pal["%s_shade%d" % (name, pct)] = tuple(
                round(c * (100 - pct) / 100.0) for c in rgb)
    return pal


MPL_HEX = (
    # tab10 (default cycle) + tab20 light partners
    "1F77B4 AEC7E8 FF7F0E FFBB78 2CA02C 98DF8A D62728 FF9896 "
    "9467BD C5B0D5 8C564B C49C94 E377C2 F7B6D2 7F7F7F C7C7C7 "
    "BCBD22 DBDB8D 17BECF 9EDAE5 "
    # Pastel1
    "FBB4AE B3CDE3 CCEBC5 DECBE4 FED9A6 FFFFCC E5D8BD FDDAEC F2F2F2 "
    # Paired
    "A6CEE3 1F78B4 B2DF8A 33A02C FB9A99 E31A1C FDBF6F FF7F00 "
    "CAB2D6 6A3D9A FFFF99 B15928 "
    # Set3
    "8DD3C7 FFFFB3 BEBADA FB8072 80B1D3 FDB462 B3DE69 FCCDE5 "
    "D9D9D9 BC80BD CCEBC5 FFED6F "
    # Accent
    "7FC97F BEAED4 FDC086 FFFF99 386CB0 F0027F BF5B17 666666 "
    # mpl defaults: figure white, text black, grey 0.5
    "FFFFFF 000000 7F7F7F"
).split()

PALETTES = {
    "html_named": {k: hx(v) for k, v in HTML.items()},
    "google_picker": {k: hx(v) for k, v in GOOGLE.items()},
    "office_approx": office_palette(),
    "matplotlib": {"mpl_" + c.lower(): hx(c) for c in MPL_HEX},
}


def dist(a, b):
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def forward_fit(obs, src, cls):
    """Best (residual, a, b) for obs ~ a*src + b*white + (1-a-b)*BG.

    a in [0.80, 1.00]: stroke-core attenuation toward background
    (3px strokes, 8x8 DCT, 4:2:0 chroma). b in [0, 0.12] only for
    pink, whose digit sits beside a white letter (chroma bleed
    raises all channels, G most in relative terms); other classes
    neighbour same-colour/background, absorbed into a.
    """
    if cls == "background":
        # Flat field: no stroke attenuation; obs 5 vs black 0 is a
        # lift or a #050505 literal, scored as raw distance.
        return dist(obs, src), 1.0, 0.0
    best = (1e18, 1.0, 0.0)
    bs = [i / 100.0 for i in range(0, 13)] if cls == "pink" else [0.0]
    for ai in range(80, 101):
        a = ai / 100.0
        for b in bs:
            if a + b > 1.0:
                continue
            pred = tuple(a * s + b * 255.0 + (1 - a - b) * g
                         for s, g in zip(src, BG))
            r = dist(obs, pred)
            if r < best[0]:
                best = (r, a, b)
    return best


# --- sRGB -> Display P3 encoded-space conversion (D65, sRGB TRC) ---
SRGB_TO_XYZ = [[0.4124, 0.3576, 0.1805],
               [0.2126, 0.7152, 0.0722],
               [0.0193, 0.1192, 0.9505]]
P3_TO_XYZ = [[0.4866, 0.2657, 0.1982],
             [0.2290, 0.6917, 0.0793],
             [0.0000, 0.0451, 1.0439]]


def inv3(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    det = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    return [[(e * i - f * h) / det, (c * h - b * i) / det,
             (b * f - c * e) / det],
            [(f * g - d * i) / det, (a * i - c * g) / det,
             (c * d - a * f) / det],
            [(d * h - e * g) / det, (b * g - a * h) / det,
             (a * e - b * d) / det]]


XYZ_TO_P3 = inv3(P3_TO_XYZ)


def srgb_to_p3_encoded(rgb):
    lin = []
    for v in rgb:
        x = v / 255.0
        lin.append(x / 12.92 if x <= 0.04045
                   else ((x + 0.055) / 1.055) ** 2.4)
    xyz = [sum(SRGB_TO_XYZ[r][k] * lin[k] for k in range(3))
           for r in range(3)]
    p3lin = [sum(XYZ_TO_P3[r][k] * xyz[k] for k in range(3))
             for r in range(3)]
    out = []
    for x in p3lin:
        x = min(1.0, max(0.0, x))
        y = 12.92 * x if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055
        out.append(255.0 * y)
    return tuple(out)


def nearest(obs, palette, cls, space):
    """Return (raw_name, raw_dist, fit_name, fit_resid, a, b)."""
    raw = min(palette.items(), key=lambda kv: dist(obs, kv[1]))
    best = None
    for name, rgb in palette.items():
        src = srgb_to_p3_encoded(rgb) if space == "p3" else rgb
        resid, a, b = forward_fit(obs, src, cls)
        if best is None or resid < best[1]:
            best = (name, resid, a, b)
    return raw[0], dist(obs, raw[1]), best[0], best[1], best[2], best[3]


def report_centres(label, centres):
    print("== centres:", label)
    for fam, palette in sorted(PALETTES.items()):
        fits = {}
        for cls in CLASSES:
            obs = centres[cls]
            for space in ("srgb", "p3"):
                rn, rd, fn, fr, a, b = nearest(obs, palette, cls, space)
                if space == "srgb":
                    fits[cls] = fr
                print("%s %s %s raw_nearest=%s raw_dist=%.1f "
                      "fit_nearest=%s fit_resid=%.1f a=%.2f b=%.2f"
                      % (fam, cls, space, rn, rd, fn, fr, a, b))
        chrom = [fits[c] for c in CHROMATIC]
        print("%s coherent_srgb chromatic_fit_le6=%d/3 "
              "chromatic_plus_grey_le6=%d/4 sum_resid=%.1f"
              % (fam, sum(r <= 6 for r in chrom),
                 sum(fits[c] <= 6 for c in CHROMATIC + ["grey"]),
                 sum(fits[c] for c in CHROMATIC + ["grey"])))


def controls():
    # Positive control 1: a centre equal to a palette entry fits 0.
    violet = PALETTES["html_named"]["violet"]
    assert forward_fit(violet, violet, "pink")[0] < 0.01
    # Positive control 2: synthetic attenuated+bleeded violet is
    # recovered by the forward fit (residual ~0 at the planted a, b).
    a, b = 0.85, 0.08
    synth = tuple(a * s + b * 255.0 + (1 - a - b) * g
                  for s, g in zip(violet, BG))
    resid, fa, fb = forward_fit(synth, violet, "pink")
    assert resid < 0.6 and abs(fa - a) <= 0.01 and abs(fb - b) <= 0.01, \
        (resid, fa, fb)
    # Positive control 3: P3 conversion is near-identity for neutrals
    # and moves a saturated colour by a bounded amount.
    assert dist(srgb_to_p3_encoded((128, 128, 128)), (128, 128, 128)) < 2
    shift = dist(srgb_to_p3_encoded(violet), violet)
    assert 1 < shift < 60, shift
    print("controls_ok violet_p3_shift=%.1f" % shift)
    # Multiplicity control: channel-permuted palettes (hue-rotated
    # decoys) scored identically on seat-002 centres; counts of
    # chromatic classes fitting <=6 under decoys price how ordinary
    # a single-class near-match is. Counts only, no verdict assert.
    centres = ARCHIVED["seat002_median"]
    for perm in ((1, 2, 0), (2, 0, 1)):
        hits = 0
        total = 0
        for palette in PALETTES.values():
            decoy = {k: tuple(v[perm[i]] for i in range(3))
                     for k, v in palette.items()}
            for cls in CHROMATIC:
                total += 1
                if nearest(centres[cls], decoy, cls, "srgb")[3] <= 6:
                    hits += 1
        print("decoy_perm=%s chromatic_fit_le6=%d/%d"
              % (perm, hits, total))


def pillow_leg():
    try:
        from PIL import Image
    except Exception:
        print("PIL_MISSING: pixel leg skipped, no pixel verdict")
        return
    grid = [ln.strip() for ln in
            open(os.path.join(ROOT, "data", "grid.txt")).read().splitlines()
            if ln.strip()]
    assert len(grid) == 21 and all(len(r) == 50 for r in grid)
    im = Image.open(os.path.join(ROOT, "assets", "puzzle.jpg")) \
        .convert("RGB")
    px = im.load()
    width, height = im.size
    print("image %dx%d" % (width, height))
    top_colours = collections.Counter(im.getdata()).most_common(5)
    print("global_top_colours", [(c, n) for c, n in top_colours])
    tops = [25 + 58 * r - (1 if r >= 17 else 0) for r in range(21)]
    xb = [19.25 + 22.25 * c for c in range(51)]

    def cls_of(r, c):
        letter = grid[r][c if c % 2 == 0 else c - 1]
        return {"M": "blue", "G": "blue", "N": "lavender",
                "O": "grey"}.get(letter,
                                 "white" if c % 2 == 0 else "pink")

    # Eroded core: bright pixels whose 4-neighbours are also bright
    # (max channel > 60), i.e. >=1px inside a stroke, away from the
    # anti-aliased/JPEG edge ramp. Per class: median, mode, q90.
    core = {c: [] for c in CLASSES[:-1]}
    cell_counts = collections.Counter()
    for r in range(21):
        for c in range(50):
            cls = cls_of(r, c)
            cell_counts[cls] += 1
            x0 = int(round(xb[c])) + 1
            x1 = int(round(xb[c + 1])) - 1
            y0 = max(1, tops[r] - 2)
            y1 = min(tops[r] + 30, 1211, height - 1)
            for y in range(y0, y1):
                for x in range(x0, x1):
                    if max(px[x, y]) <= 60:
                        continue
                    if min(max(px[x - 1, y]), max(px[x + 1, y]),
                           max(px[x, y - 1]), max(px[x, y + 1])) <= 60:
                        continue
                    core[cls].append(px[x, y])
    assert cell_counts == {"white": 445, "pink": 445, "blue": 80,
                           "lavender": 40, "grey": 40}, cell_counts
    centres = {"background": (5, 5, 5)}
    for cls in CLASSES[:-1]:
        vals = core[cls]
        med = tuple(statistics.median(v[i] for v in vals)
                    for i in range(3))
        mode = collections.Counter(vals).most_common(1)[0]
        q90 = tuple(sorted(v[i] for v in vals)[int(0.9 * len(vals))]
                    for i in range(3))
        centres[cls] = med
        print("%s cells=%d core_px=%d median=%s mode=%s q90=%s"
              % (cls, cell_counts[cls], len(vals),
                 tuple(round(m, 1) for m in med), mode, q90))
    report_centres("pillow_eroded_core_median", centres)


def main():
    for fam, palette in sorted(PALETTES.items()):
        print("palette %s entries=%d" % (fam, len(palette)))
    print("pil_family collapses to html_named plus white/black "
          "defaults; not tabulated separately")
    controls()
    for label, centres in ARCHIVED.items():
        report_centres(label, centres)
    pillow_leg()
    print("candidates 0 hits 0")


if __name__ == "__main__":
    main()
