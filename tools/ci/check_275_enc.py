#!/usr/bin/env python3
"""Seat 275, batch 28: grid as QR/barcode-like matrix readings.

Pre-registered in experiments/batch-28/agent-275.md BEFORE any CI run.
CI only; not run locally by its author. Counts/hits only: no candidate,
bitstream, scalar or key is printed, logged, or put in an assertion.

Two legs:
  A. Structural QR audit (no oracle): every 21x21 crop of each
     binarization (pair-level 21x25 and char-level 21x50, both
     orientations) scored against the three QR finder patterns and
     the timing strips, both polarities, vs 20 density-preserving
     shuffled controls per binarization. Signal rule (frozen):
     real finder match >= 125/147 AND > control max + 0.10.
     Timing alone is never signal (char alternation fakes it).
  B. Raw matrix/barcode payload (oracle via harness): pair-level
     binarizations x 8 dihedral transforms x traversals (row, col,
     boustrophedon x2, spiral unmasked; QR zigzag 2-column strips
     skipping column 6, unmasked + QR masks 0-7), 4 scalar lanes per
     bitstream; plus 1D barcode lanes (row/column run-length strings,
     column-collapse any/majority/all). Identical pipeline on a
     shuffled-pairs control (seed 275001).

Caps (frozen): oracle offers per side = 12 bins x 8 dihedral x
(5 traversals + 9 zigzag variants) x 4 lanes = 5376, plus barcode
12x8x2 strings x 2 lanes = 384, plus collapse 12x8x3 x 1 lane = 288;
6048/side, 12096 total <= 20000 harness cap. Structural crop evals
= (12 pair bins x 10 crops + 3 char bins x 60 crops) x 21 (real +
20 controls) = 6300 <= 10000. Stdlib only.
"""
import hashlib
import os
import random
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..")
CAP = 20000
STRUCT_CAP = 10000
CONTROL_SEED = 275001
STRUCT_SEED_BASE = 275100
STRUCT_CONTROLS = 20
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"

# Pair-level binarizations: (letter, digit) -> 0/1. Letter/colour
# bins are position-periodic in the real grid (letter = CYCLE[i%26]);
# digit bins are the only ones that can carry payload entropy.
PAIR_BINS = [
    ("special_MGNO", lambda L, d: L in "MGNO"),
    ("blue_MG", lambda L, d: L in "MG"),
    ("lavender_N", lambda L, d: L == "N"),
    ("grey_O", lambda L, d: L == "O"),
    ("digit_odd", lambda L, d: d % 2 == 1),
    ("digit_ge5", lambda L, d: d >= 5),
    ("digit_prime", lambda L, d: d in (2, 3, 5, 7)),
    ("digit_zero", lambda L, d: d == 0),
    ("letter_vowel", lambda L, d: L in "AEIOU"),
    ("letter_le_M", lambda L, d: L <= "M"),
    ("cycle_idx_odd", lambda L, d: CYCLE.index(L) % 2 == 1),
    ("pair_sum_odd", lambda L, d: (ord(L) - 65 + d) % 2 == 1),
]
EXPECTED_DENSITY = {"special_MGNO": 80, "blue_MG": 40,
                    "lavender_N": 20, "grey_O": 20}


def load_pairs():
    with open(os.path.join(REPO, "data", "grid.txt"),
              encoding="utf-8") as fh:
        rows = [ln.strip() for ln in fh if ln.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), "shape"
    pairs = []
    for r in rows:
        for pc in range(25):
            letter, digit = r[2 * pc], r[2 * pc + 1]
            assert letter.isalpha() and digit.isdigit(), "pair shape"
            pairs.append((letter, int(digit)))
    assert len(pairs) == 525, "pair count"
    # Letter sequence is the fixed cycle, 0 mismatches (batch-01).
    assert all(pairs[i][0] == CYCLE[i % 26] for i in range(525)), \
        "letter cycle"
    for letter in "MGNO":
        assert sum(1 for L, _ in pairs if L == letter) == 20, "count20"
    return rows, pairs


def pair_matrix(pairs, fn):
    bits = [1 if fn(L, d) else 0 for L, d in pairs]
    return [bits[r * 25:(r + 1) * 25] for r in range(21)]


def char_matrices(rows):
    """Char-level 21x50 binarizations for the structural leg only."""
    is_digit, special, digit_ge5 = [], [], []
    for r in rows:
        d_row, s_row, g_row = [], [], []
        for pc in range(25):
            letter, digit = r[2 * pc], int(r[2 * pc + 1])
            d_row += [0, 1]
            s_row += [1, 1] if letter in "MGNO" else [0, 0]
            g_row += [0, 1 if digit >= 5 else 0]
        is_digit.append(d_row)
        special.append(s_row)
        digit_ge5.append(g_row)
    return [("char_is_digit", is_digit), ("char_special", special),
            ("char_digit_ge5", digit_ge5)]


def dihedral(m):
    R, C = len(m), len(m[0])
    out = [
        m,
        [[m[R - 1 - j][i] for j in range(R)] for i in range(C)],
        [[m[R - 1 - i][C - 1 - j] for j in range(C)] for i in range(R)],
        [[m[j][C - 1 - i] for j in range(R)] for i in range(C)],
        [[m[i][C - 1 - j] for j in range(C)] for i in range(R)],
        [[m[R - 1 - i][j] for j in range(C)] for i in range(R)],
        [[m[j][i] for j in range(R)] for i in range(C)],
        [[m[R - 1 - j][C - 1 - i] for j in range(R)] for i in range(C)],
    ]
    total = sum(sum(row) for row in m)
    for t in out:
        assert len(t) * len(t[0]) == R * C, "dihedral shape"
        assert sum(sum(row) for row in t) == total, "dihedral sum"
    return out


# --- Leg A: structural QR audit -------------------------------------

FINDER = [[1, 1, 1, 1, 1, 1, 1],
          [1, 0, 0, 0, 0, 0, 1],
          [1, 0, 1, 1, 1, 0, 1],
          [1, 0, 1, 1, 1, 0, 1],
          [1, 0, 1, 1, 1, 0, 1],
          [1, 0, 0, 0, 0, 0, 1],
          [1, 1, 1, 1, 1, 1, 1]]


def crop_scores(crop):
    """(finder matches /147, timing matches /10), best polarity."""
    best_f = best_t = 0
    for inv in (0, 1):
        f = 0
        for (r0, c0) in ((0, 0), (0, 14), (14, 0)):
            for i in range(7):
                for j in range(7):
                    f += (crop[r0 + i][c0 + j] ^ inv) == FINDER[i][j]
        # Timing strips between finders: row 6 cols 8-12, col 6
        # rows 8-12, alternating starting/ending dark.
        t = 0
        for k in range(5):
            want = 1 if k % 2 == 0 else 0
            t += (crop[6][8 + k] ^ inv) == want
            t += (crop[8 + k][6] ^ inv) == want
        best_f = max(best_f, f)
        best_t = max(best_t, t)
    return best_f, best_t


def all_crops(m):
    """Every 21x21 crop of m and of its transpose-orientation."""
    crops = []
    for mat in (m, dihedral(m)[6]):
        R, C = len(mat), len(mat[0])
        for r0 in range(R - 21 + 1):
            for c0 in range(C - 21 + 1):
                crops.append([row[c0:c0 + 21]
                              for row in mat[r0:r0 + 21]])
    return crops


def structural_leg(rows, pairs):
    matrices = [(name, pair_matrix(pairs, fn))
                for name, fn in PAIR_BINS]
    matrices += char_matrices(rows)
    evals = 0
    signals = 0
    for idx, (name, m) in enumerate(matrices):
        density = sum(sum(row) for row in m)
        if name in EXPECTED_DENSITY:
            assert density == EXPECTED_DENSITY[name], "density anchor"
        real = [crop_scores(c) for c in all_crops(m)]
        evals += len(real)
        real_f = max(f for f, _ in real)
        real_t = max(t for _, t in real)
        flat = [b for row in m for b in row]
        R, C = len(m), len(m[0])
        ctrl_f = ctrl_t = 0
        for rep in range(STRUCT_CONTROLS):
            shuffled = list(flat)
            random.Random(STRUCT_SEED_BASE + idx * 100 + rep) \
                .shuffle(shuffled)
            assert sum(shuffled) == density, "control density"
            cm = [shuffled[r * C:(r + 1) * C] for r in range(R)]
            scores = [crop_scores(c) for c in all_crops(cm)]
            evals += len(scores)
            ctrl_f = max(ctrl_f, max(f for f, _ in scores))
            ctrl_t = max(ctrl_t, max(t for _, t in scores))
        signal = real_f >= 125 and real_f > ctrl_f + 0.10 * 147
        signals += 1 if signal else 0
        print("struct bin=%s density=%d crops=%d finder_real=%d/147 "
              "finder_ctrl_max=%d/147 timing_real=%d/10 "
              "timing_ctrl_max=%d/10 signal=%d"
              % (name, density, len(real), real_f, ctrl_f,
                 real_t, ctrl_t, 1 if signal else 0))
    assert evals <= STRUCT_CAP, "structural cap"
    print("struct_evals=%d struct_cap=%d struct_signals=%d"
          % (evals, STRUCT_CAP, signals))
    return signals


# --- Leg B: raw matrix / barcode payload ----------------------------

def traversals(m):
    R, C = len(m), len(m[0])
    row = [b for r in m for b in r]
    col = [m[r][c] for c in range(C) for r in range(R)]
    boust_r = []
    for r in range(R):
        boust_r += m[r] if r % 2 == 0 else m[r][::-1]
    boust_c = []
    for c in range(C):
        column = [m[r][c] for r in range(R)]
        boust_c += column if c % 2 == 0 else column[::-1]
    spiral = []
    top, bottom, left, right = 0, R - 1, 0, C - 1
    while top <= bottom and left <= right:
        spiral += [m[top][c] for c in range(left, right + 1)]
        spiral += [m[r][right] for r in range(top + 1, bottom + 1)]
        if bottom > top:
            spiral += [m[bottom][c]
                       for c in range(right - 1, left - 1, -1)]
        if right > left:
            spiral += [m[r][left]
                       for r in range(bottom - 1, top, -1)]
        top += 1
        bottom -= 1
        left += 1
        right -= 1
    for bits in (row, col, boust_r, boust_c, spiral):
        assert len(bits) == R * C, "traversal length"
    return [row, col, boust_r, boust_c, spiral]


def qr_zigzag(m):
    """QR data placement: 2-column strips right-to-left, first strip
    upward from bottom-right, right column of each strip first,
    timing column 6 skipped entirely."""
    R, C = len(m), len(m[0])
    cols = [c for c in range(C) if c != 6]
    strips = []
    i = len(cols)
    while i > 0:
        strips.append(cols[max(0, i - 2):i][::-1])
        i -= 2
    bits = []
    for s_idx, strip in enumerate(strips):
        rows = range(R - 1, -1, -1) if s_idx % 2 == 0 else range(R)
        for r in rows:
            for c in strip:
                bits.append(m[r][c])
    assert len(bits) == R * (C - 1), "zigzag length"
    return bits


def qr_mask(m, mask_id):
    def hit(r, c):
        if mask_id == 0:
            return (r + c) % 2 == 0
        if mask_id == 1:
            return r % 2 == 0
        if mask_id == 2:
            return c % 3 == 0
        if mask_id == 3:
            return (r + c) % 3 == 0
        if mask_id == 4:
            return (r // 2 + c // 3) % 2 == 0
        if mask_id == 5:
            return (r * c) % 2 + (r * c) % 3 == 0
        if mask_id == 6:
            return ((r * c) % 2 + (r * c) % 3) % 2 == 0
        return ((r + c) % 2 + (r * c) % 3) % 2 == 0
    return [[b ^ (1 if hit(r, c) else 0) for c, b in enumerate(row)]
            for r, row in enumerate(m)]


def offer_bitstream(h, bits, family):
    packed = bytearray()
    for i in range(0, len(bits), 8):
        byte = 0
        for b in bits[i:i + 8]:
            byte = (byte << 1) | b
        packed.append(byte << (8 - len(bits[i:i + 8])))
    packed = bytes(packed)
    bitstring = "".join(str(b) for b in bits)
    h.check_scalar(int.from_bytes(packed[:32], "big"), family)
    h.check_scalar(int.from_bytes(packed[:32], "little"), family)
    h.check_scalar(int.from_bytes(
        hashlib.sha256(packed).digest(), "big"), family)
    h.check_scalar(int.from_bytes(
        hashlib.sha256(bitstring.encode()).digest(), "big"), family)


def run_lengths(lines):
    parts = []
    for line in lines:
        run = 1
        for prev, cur in zip(line, line[1:]):
            if cur == prev:
                run += 1
            else:
                parts.append(str(run))
                run = 1
        parts.append(str(run))
        parts.append("0")  # line separator, run lengths are >= 1
    return "-".join(parts)


def payload_family(pairs):
    def run(h):
        for _name, fn in PAIR_BINS:
            for m in dihedral(pair_matrix(pairs, fn)):
                for bits in traversals(m):
                    offer_bitstream(h, bits, h._family_name)
                offer_bitstream(h, qr_zigzag(m), h._family_name)
                for mask_id in range(8):
                    offer_bitstream(h, qr_zigzag(qr_mask(m, mask_id)),
                                    h._family_name)
    return run


def barcode_family(pairs):
    def run(h):
        for _name, fn in PAIR_BINS:
            for m in dihedral(pair_matrix(pairs, fn)):
                R, C = len(m), len(m[0])
                cols = [[m[r][c] for r in range(R)] for c in range(C)]
                h.check_string(run_lengths(m), h._family_name,
                               lanes=("sha256", "sha256d"))
                h.check_string(run_lengths(cols), h._family_name,
                               lanes=("sha256", "sha256d"))
                for mode in ("any", "majority", "all"):
                    bits = []
                    for column in cols:
                        s = sum(column)
                        bits.append(1 if (s > 0 if mode == "any" else
                                          s * 2 > R
                                          if mode == "majority"
                                          else s == R) else 0)
                    h.check_string("".join(str(b) for b in bits),
                                   h._family_name, lanes=("sha256",))
    return run


def named(family_name, fn):
    def run(h):
        h._family_name = family_name
        fn(h)
    return run


def main():
    rows, pairs = load_pairs()
    # Frozen offer bound, asserted before any oracle work.
    per_side = 12 * 8 * (5 + 9) * 4 + 12 * 8 * 2 * 2 + 12 * 8 * 3
    assert per_side == 6048 and 2 * per_side <= CAP, "offer bound"
    print("offers_per_side_bound=%d cap=%d" % (per_side, CAP))
    structural_leg(rows, pairs)
    control = list(pairs)
    random.Random(CONTROL_SEED).shuffle(control)
    assert sorted(control) == sorted(pairs), "control permutation"
    families = OrderedDict([
        ("real_matrix", named("real_matrix", payload_family(pairs))),
        ("real_barcode", named("real_barcode", barcode_family(pairs))),
        ("control_matrix",
         named("control_matrix", payload_family(control))),
        ("control_barcode",
         named("control_barcode", barcode_family(control))),
    ])
    return harness.Harness(cap=CAP).run(families)


if __name__ == "__main__":
    sys.exit(main())
