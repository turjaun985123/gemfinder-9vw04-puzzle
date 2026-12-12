#!/usr/bin/env python3
"""Seat 334 pair-unit layout geometry vs seat-235 machine.

Pure stdlib, counts/derived-geometry only, 0 candidates, no PIL.
Inputs: data/grid.txt (archived transcription), assets/puzzle.jpg
dimensions parsed from the JPEG SOF segment (no pixel decode), and
archived pixel measurements from seats 009/235 as named constants
(cited inline; this script does not re-measure pixels).
Coordinator: add to the batch-34 CI step. Green = arithmetic and
transcription/dimension assertions below stand as written.
"""
import os
import struct

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")

# Archived measurements (seat 009 tops/margins/border; seat 235 pitch).
ROW_TOPS = [25, 83, 141, 199, 257, 315, 373, 431, 489, 547, 605,
            663, 721, 779, 837, 895, 953, 1010, 1068, 1126, 1184]
INK_H = 26            # 009: main glyph body height, every row
INK_LEFT = 21         # 009: first column ink x 21..41
INK_RIGHT = 1130      # 009: last column ink ends x=1130
BORDER_Y = 1211       # 009/235: 1px bottom border, full width
PAIR_PITCH = 44.5     # 235: alternating 44/45 snapped pair origins
CHAR_ADV = 22.25      # 235: intra-pair letter->digit step, sd 0.025
CYCLE = "TUVWY ZROBMJKHLXQNPACDEFGIS".replace(" ", "")  # 009 order


def jpeg_dims(data):
    """(width, height) from the first SOF segment; None if absent."""
    if data[:2] != b"\xff\xd8":
        return None
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            return None
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/1/2
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return width, height
        if marker == 0xDA:  # SOS before SOF: malformed for our purpose
            return None
        length = struct.unpack(">H", data[i + 2:i + 4])[0]
        i += 2 + length
    return None


def main():
    with open(os.path.join(ROOT, "assets", "puzzle.jpg"), "rb") as f:
        dims = jpeg_dims(f.read())
    assert dims == (1155, 1224), dims
    width, height = dims
    print("image", width, height)

    with open(os.path.join(ROOT, "data", "grid.txt")) as f:
        rows = [line.strip() for line in f if line.strip()]
    assert len(rows) == 21, len(rows)
    assert all(len(r) == 50 for r in rows)
    pairs = [r[j:j + 2] for r in rows for j in range(0, 50, 2)]
    assert len(pairs) == 525
    letters = [p[0] for p in pairs]
    mismatches = sum(1 for k, ch in enumerate(letters)
                     if ch != CYCLE[k % 26])
    assert mismatches == 0, mismatches
    assert letters[0] == "T" and letters[-1] == "Y"
    print("rows 21 cols 50 pairs 525 cycle_mismatches 0 "
          "first_letter T last_letter Y full_cycles", 525 // 26,
          "remainder", 525 % 26)

    # Horizontal pair-unit geometry (235 machine).
    advance_w = 25 * PAIR_PITCH                 # 1112.5
    side_pad_total = width - advance_w          # 42.5
    pair_pitches = [44 if k % 2 == 0 else 45 for k in range(24)]
    assert sum(pair_pitches) == 1068            # first->last pair origin
    assert pair_pitches.count(44) == pair_pitches.count(45) == 12
    col51_ink_left = INK_LEFT + 50 * CHAR_ADV   # 1133.5, fits, absent (009)
    col0_ink_left = INK_LEFT - CHAR_ADV         # -1.25, would show, absent
    print("pair_pitch_mean", PAIR_PITCH, "pitch44 12 pitch45 12",
          "advance_width", advance_w, "side_pad_total", side_pad_total,
          "ink_margins", INK_LEFT, width - INK_RIGHT - 1,
          "col51_ink_left", col51_ink_left, "col0_ink_left", col0_ink_left)

    # Vertical geometry (009 tops; 235 row steps agree).
    steps = [b - a for a, b in zip(ROW_TOPS, ROW_TOPS[1:])]
    assert steps.count(58) == 19 and steps.count(57) == 1
    assert steps.index(57) == 16                # between rows 17 and 18
    span = ROW_TOPS[-1] - ROW_TOPS[0]           # 1159
    element_h = BORDER_Y + 1                    # 1212, bg (5,5,5) to border
    strip = height - element_h                  # 12 px pure black (009)
    symmetric_h = ROW_TOPS[0] + span + INK_H + ROW_TOPS[0]  # 1235
    row22_top = ROW_TOPS[-1] + 58               # 1242
    row0_bottom = ROW_TOPS[0] - 58 + INK_H - 1  # -8
    gap = row22_top - (ROW_TOPS[-1] + INK_H)    # 32 blank px
    print("row_steps_58 19 row_steps_57 1 span", span,
          "mean_pitch", span / 20, "element_h", element_h,
          "black_strip", strip, "symmetric_canvas_h", symmetric_h,
          "shortfall_vs_element", symmetric_h - element_h,
          "row22_top", row22_top, "row22_below_canvas", row22_top - height,
          "row0_bottom", row0_bottom, "interrow_gap", gap,
          "border_into_gap", BORDER_Y - (ROW_TOPS[-1] + INK_H) + 1)

    # Phase non-identifiability control: removing whole pairs/rows from
    # a larger sheet and re-zeroing at the first visible unit yields the
    # same relative pitch sequence up to the unknown sheet origin, so
    # phase alone cannot count removed units (LR = 1 in the report).
    def rel_pitches(start_index, count):
        # Sheet origin fractional part 0.75 reproduces the observed
        # 44,45,... alternation; the true origin is unknown.
        origins = [round(0.75 + 44.5 * (start_index + k))
                   for k in range(count)]
        return [b - a for a, b in zip(origins, origins[1:])]
    assert rel_pitches(0, 25) == pair_pitches
    assert rel_pitches(2, 25) == pair_pitches   # 2 pairs removed: same
    assert rel_pitches(1, 25) != pair_pitches   # 1 removed: phase flips,
    # but sheet origin parity is unknown, so neither outcome is evidence.
    print("phase_control even_removal_same 1 odd_removal_flips 1 "
          "origin_known 0")

    # Judgement-LR arithmetic from the report (inputs labelled there;
    # bottom-edge observables counted once, dependence-adjusted).
    lr_null_vs_crop_geometry = 5.0              # central, range 3..8
    lr_screenshot_vs_exact = 6.0                # central, range 4..10
    for prior_crop in (0.3, 0.5):
        post = prior_crop / (prior_crop
                             + (1 - prior_crop) * lr_null_vs_crop_geometry)
        print("prior_crop", prior_crop, "posterior_crop_geometry_only",
              round(post, 4))
    print("lr_null_vs_crop_geometry_central", lr_null_vs_crop_geometry,
          "lr_screenshot_vs_exact_central", lr_screenshot_vs_exact)

    # Positive controls: detectors must fire on mutated inputs.
    assert jpeg_dims(b"\xff\xd8\xff\xda") is None
    assert jpeg_dims(b"not a jpeg") is None
    bad = list(rows)
    bad[0] = bad[0][:-1]
    assert not all(len(r) == 50 for r in bad)
    print("mutation_controls_flagged 3")
    print("candidates 0 hits 0")


if __name__ == "__main__":
    main()
