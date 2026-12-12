"""Seat 331 (batch 34): grid font identification vs tool defaults.

Pure stdlib. PIL is NOT used (not in CI) and no JPEG pixel decoding is
attempted: this script checks (a) artefact container counts (JPEG marker
walk to SOS, grid.txt shape), (b) a hand-coded, source-cited hard-feature
matrix for candidate faces (monospace / sans-not-slab / slashed zero),
with negative controls that must fail, (c) advance/cap metric ratios
where a published metric was sourced, and (d) the illustrative
class-posterior arithmetic stated in agent-331.md.

Counts only: integer counters and face/class names are printed. No key
candidate is constructed, checked, or printed. No extraction is claimed;
the glyph features themselves are hand-read from the image plus seat
235's measurements, and this script only verifies the bookkeeping.

Hard cap: at most 2000 comparisons/cells examined in total, asserted.
Not run locally (workspace law: CI is the judge); syntax-checked only.
"""
import os

CAP = 2000
ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
examined = 0


def jpeg_counts(path):
    """Walk JPEG segments until SOS; return integer container counts."""
    with open(path, "rb") as fh:
        data = fh.read()
    assert data[:2] == b"\xff\xd8", "not a JPEG"
    pos = 2
    segments = 0
    app2_icc = 0
    sof_marker = 0
    width = 0
    height = 0
    while pos + 4 <= len(data):
        assert data[pos] == 0xFF, "marker sync lost"
        marker = data[pos + 1]
        if marker == 0xDA:  # SOS: entropy data follows; stop the walk
            segments += 1
            break
        length = int.from_bytes(data[pos + 2:pos + 4], "big")
        assert length >= 2, "bad segment length"
        payload = data[pos + 4:pos + 2 + length]
        segments += 1
        if marker == 0xE2 and payload[:12] == b"ICC_PROFILE\x00":
            app2_icc += 1
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/1/2
            sof_marker = marker
            height = int.from_bytes(payload[1:3], "big")
            width = int.from_bytes(payload[3:5], "big")
        pos += 2 + length
    return segments, app2_icc, sof_marker, width, height


def grid_counts(path):
    with open(path, "r", encoding="ascii") as fh:
        rows = [line.strip() for line in fh if line.strip()]
    letters = digits = zeros = letter_o = alternating_bad = 0
    for row in rows:
        for i, ch in enumerate(row):
            if i % 2 == 0:
                letters += 1
                if not ch.isalpha():
                    alternating_bad += 1
                if ch == "O":
                    letter_o += 1
            else:
                digits += 1
                if not ch.isdigit():
                    alternating_bad += 1
                if ch == "0":
                    zeros += 1
    return len(rows), len(rows[0]) if rows else 0, letters, digits, zeros, letter_o, alternating_bad


# Hard-feature matrix, hand-coded from the sources cited in agent-331.md.
# Fields: name, monospace (1/0), sans_not_slab (1/0),
# zero style (1 = slashed by default, 0 = dotted/plain by default,
# -1 = not sourced here, not scored), advance/cap ratio per mille or -1.
# Negative controls (must fail >= 1 hard feature): Arial, Helvetica,
# Courier New, Liberation Mono, DejaVu Sans Mono, Cascadia Mono,
# JetBrains Mono, Source Code Pro, IBM Plex Mono, Ubuntu Mono.
FACES = [
    ("Menlo", 1, 1, 1, -1),
    ("SF Mono", 1, 1, 1, -1),
    ("Monaco", 1, 1, 1, -1),
    ("Consolas", 1, 1, 1, 862),          # AFM: WX 550, cap 638
    ("Roboto Mono", 1, 1, 1, 844),       # advance 0.600 em, cap 0.711 em
    ("Fira Code", 1, 1, 1, -1),
    ("Inconsolata", 1, 1, 1, -1),
    ("Noto Sans Mono", 1, 1, 1, -1),     # slashed since 2023 (see md)
    ("DejaVu Sans Mono", 1, 1, 0, 826),  # AFM: WX 602, cap 729; dotted
    ("Cascadia Mono", 1, 1, 0, -1),
    ("JetBrains Mono", 1, 1, 0, -1),
    ("Source Code Pro", 1, 1, 0, -1),
    ("IBM Plex Mono", 1, 1, 0, -1),
    ("Ubuntu Mono", 1, 1, 0, -1),
    ("Liberation Mono", 1, 0, 0, -1),
    ("Courier New", 1, 0, -1, -1),
    ("Arial", 0, 1, 0, -1),
    ("Helvetica", 0, 1, 0, -1),
]
CONTROLS = {
    "Arial", "Helvetica", "Courier New", "Liberation Mono",
    "DejaVu Sans Mono", "Cascadia Mono", "JetBrains Mono",
    "Source Code Pro", "IBM Plex Mono", "Ubuntu Mono",
}
OBSERVED_RATIO_MILLI = 856  # seat 235: advance 22.25 px / cap 26 px

# Illustrative class pricing from agent-331.md (per mille). Priors are
# stated judgement, not measurement; the script only checks arithmetic.
CLASSES = [
    ("apple_mono", 250, 900),
    ("windows_mono", 300, 350),
    ("linux_android_mono", 200, 300),
    ("chosen_coding_font", 150, 300),
    ("other_custom", 100, 400),
]


def main():
    global examined
    seg, icc, sof, width, height = jpeg_counts(
        os.path.join(ROOT, "assets", "puzzle.jpg"))
    examined += seg
    print("jpeg_segments_to_sos", seg)
    print("jpeg_app2_icc_segments", icc)
    print("jpeg_sof_marker", sof)  # 194 = SOF2 progressive
    print("jpeg_width", width)
    print("jpeg_height", height)

    rows, cols, letters, digits, zeros, letter_o, bad = grid_counts(
        os.path.join(ROOT, "data", "grid.txt"))
    examined += letters + digits
    print("grid_rows", rows)
    print("grid_cols", cols)
    print("grid_letters", letters)
    print("grid_digits", digits)
    print("grid_zero_digits", zeros)
    print("grid_letter_o", letter_o)
    print("grid_alternating_bad", bad)
    # The slashed-0 vs plain-O comparison must be instantiated in-grid.
    assert zeros > 0 and letter_o > 0
    assert bad == 0 and letters == digits == 525

    survivors = 0
    control_failures = 0
    for name, mono, sans, zero, ratio in FACES:
        examined += 3
        fails = (1 - mono) + (1 - sans) + (1 if zero == 0 else 0)
        if fails == 0:
            survivors += 1
        if name in CONTROLS:
            assert fails >= 1, "negative control passed: " + name
            control_failures += 1
        diff = abs(ratio - OBSERVED_RATIO_MILLI) if ratio > 0 else -1
        print("face", name, "hard_fails", fails, "ratio_diff_milli", diff)
    print("faces_total", len(FACES))
    print("faces_surviving_hard_features", survivors)
    print("negative_controls_failed_as_required", control_failures)
    assert control_failures == len(CONTROLS)

    assert sum(p for _, p, _ in CLASSES) == 1000
    weights = [(name, prior * like) for name, prior, like in CLASSES]
    total = sum(w for _, w in weights)
    examined += len(CLASSES)
    for name, weight in weights:
        print("class_posterior_milli", name, round(1000 * weight / total))

    examined += 0  # grid cells already counted above
    print("examined_total", examined)
    print("cap", CAP)
    assert examined <= CAP
    print("candidates_checked", 0)
    print("hits", 0)


if __name__ == "__main__":
    main()
