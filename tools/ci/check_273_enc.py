#!/usr/bin/env python3
"""Seat 273, batch 28: colour-as-data retest with controls.

Colour is a pure function of the letter (blue {G,M}, lavender {N},
grey {O}, default otherwise), so the pair-colour stream over the
525 pairs is period-26 and carries zero bits beyond the letter
stream. This script closes the remaining author-plausible reading:
that the colour stream itself (labels, names, initials, indicators,
gaps, runs, positions, colour-selected extracts) was hashed/packed
into the key, brainwallet-style. Seat 077 tested the special
letters' DIGIT sequences as maps; it did not test the colour stream
over all 525 pairs as data. That is this seat's slice, nothing else.

Six sides, identical families, identical budget:
  real                  observed colouring
  control_M/G/N         grey role swapped onto M / G / N (the other
                        letter takes O's colour; class sizes kept)
  control_shuffled_assign  colour labels permuted over the 26 letters
                        (sizes 22/2/1/1 kept; still f(letter), still
                        period-26 -- null for WHICH letters)
  control_shuffled_stream  real 525 class symbols shuffled in place
                        (counts 445/40/20/20 kept; periodicity broken
                        -- null for ORDER)
Pre-registered cap: 3,000 EC checks/side, 18,000 total <= 20,000.
Pre-dedup generated bound 2,644/side (family table in
experiments/batch-28/agent-273.md), so truncated must print 0.
Counts/hits only; no candidate string/scalar is ever printed.
Stdlib only, deterministic seeds. CI only; not run locally.
"""
import itertools
import os
import random
import sys
from functools import partial

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..")
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
CAP_PER_SIDE = 3000
BOUND_PER_SIDE = 2644
LANES4 = ("sha256", "sha256d", "sha1", "md5")
NAMES = {1: "blue", 2: "lavender", 3: "grey"}


def load_grid():
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [ln.strip() for ln in fh if ln.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows)
    letters = [[r[2 * c] for c in range(25)] for r in rows]
    digits = [[r[2 * c + 1] for c in range(25)] for r in rows]
    flat_letters = [ch for row in letters for ch in row]
    assert "".join(flat_letters) == (CYCLE * 21)[:525], "letter cycle"
    return letters, digits


def base_mapping():
    mapping = {chr(65 + i): 0 for i in range(26)}
    mapping["G"] = mapping["M"] = 1
    mapping["N"] = 2
    mapping["O"] = 3
    return mapping


def class_grid(letters, mapping):
    return [[mapping[ch] for ch in row] for row in letters]


def sides(letters):
    base = base_mapping()
    real = class_grid(letters, base)
    out = [("real", real)]
    for letter in "MGN":  # grey-role swaps, class sizes preserved
        mapping = dict(base)
        mapping[letter], mapping["O"] = mapping["O"], mapping[letter]
        out.append(("control_" + letter, class_grid(letters, mapping)))
    rng = random.Random(273273)  # shuffled assignment over letters
    while True:
        order = [chr(65 + i) for i in range(26)]
        rng.shuffle(order)
        mapping = {ch: 0 for ch in order}
        mapping[order[0]] = mapping[order[1]] = 1
        mapping[order[2]] = 2
        mapping[order[3]] = 3
        if mapping != base:
            break
    out.append(("control_shuffled_assign", class_grid(letters, mapping)))
    rng = random.Random(273274)  # shuffled stream, counts preserved
    flat_real = [v for row in real for v in row]
    while True:
        flat = list(flat_real)
        rng.shuffle(flat)
        if flat != flat_real:
            break
    out.append(("control_shuffled_stream",
                [flat[i * 25:(i + 1) * 25] for i in range(21)]))
    # Structural anchors, counts only.
    for _name, grid in out:
        counts = [sum(1 for row in grid for v in row if v == c)
                  for c in range(4)]
        assert counts == [445, 40, 20, 20], "class counts"
    stream = flat_real
    assert all(stream[i] == stream[i % 26] for i in range(520)), \
        "colour stream period 26"
    special = [v for v in stream if v != 0]
    assert special == [3, 1, 2, 1] * 20, "special pattern O M N G"
    pos = [i for i, v in enumerate(stream) if v != 0]
    gaps = [b - a for a, b in zip(pos, pos[1:])]
    gaps.append(pos[0] + 525 - pos[-1])
    assert gaps == [2, 7, 7, 10] * 19 + [2, 7, 7, 15], "special gaps"
    return out


def readings(grid):
    """Class streams: row, row-reversed, column, column-reversed."""
    row = [v for r in grid for v in r]
    col = [grid[r][c] for c in range(25) for r in range(21)]
    return [row, row[::-1], col, col[::-1]]


def position_orders():
    row = [(r, c) for r in range(21) for c in range(25)]
    col = [(r, c) for c in range(25) for r in range(21)]
    return [row, row[::-1], col]


def pack2(values, lsb):
    out = bytearray()
    for i in range(0, len(values), 4):
        chunk = values[i:i + 4] + [0] * (4 - len(values[i:i + 4]))
        if lsb:
            out.append(sum(v << (2 * j) for j, v in enumerate(chunk)))
        else:
            out.append(sum(v << (6 - 2 * j)
                           for j, v in enumerate(chunk)))
    return bytes(out)


def pack_bits(bits, lsb):
    out = bytearray()
    for i in range(0, len(bits), 8):
        chunk = bits[i:i + 8] + [0] * (8 - len(bits[i:i + 8]))
        if lsb:
            out.append(sum(v << j for j, v in enumerate(chunk)))
        else:
            out.append(sum(v << (7 - j) for j, v in enumerate(chunk)))
    return bytes(out)


def offer_packed(h, family, packed):
    """mod-N / first-32 / last-32 reductions of a packed byte string."""
    h.check_scalar(int.from_bytes(packed, "big") % harness.N, family)
    h.check_scalar(int.from_bytes(packed[:32], "big"), family)
    h.check_scalar(int.from_bytes(packed[-32:], "big"), family)


def f1_label_stream(ctx, h):
    # 4 readings x 24 label perms x (4 hash lanes + 2 packings x 3
    # reductions) = 960 generated.
    for stream in readings(ctx["grid"]):
        for perm in itertools.permutations(range(4)):
            values = [perm[v] for v in stream]
            h.check_string("".join(str(v) for v in values),
                           "f1_label_stream", LANES4)
            for lsb in (False, True):
                offer_packed(h, "f1_label_stream",
                             pack2(values, lsb))


def f2_special_stream(ctx, h):
    # 4 readings x [6 special-label assignments x (digit+initial
    # strings x 4 lanes + base3 + packed BE/LE) + 3 name joins x 4
    # lanes] = 4 x (6x10 + 12) = 312 generated.
    for stream in readings(ctx["grid"]):
        special = [v for v in stream if v != 0]
        assert len(special) == 80
        for order in itertools.permutations((1, 2, 3)):
            digits = "".join(str(order.index(v) + 1) for v in special)
            initials = "".join("BLG"[order.index(v)] for v in special)
            h.check_string(digits, "f2_special_stream", LANES4)
            h.check_string(initials, "f2_special_stream", LANES4)
            values = [order.index(v) for v in special]
            acc = 0
            for v in values:
                acc = (acc * 3 + v) % harness.N
            h.check_scalar(acc, "f2_special_stream")
            packed = pack2(values, False)
            h.check_scalar(int.from_bytes(packed, "big"),
                           "f2_special_stream")
            h.check_scalar(int.from_bytes(packed, "little"),
                           "f2_special_stream")
        for sep in ("", " ", "-"):
            h.check_string(sep.join(NAMES[v] for v in special),
                           "f2_special_stream", LANES4)


def f3_indicator(ctx, h):
    # 4 readings x 4 classes x complement x (4 lanes + 2 packings x
    # 3 reductions) = 320 generated. Complement of default is the
    # special-vs-default indicator; no separate family needed.
    for stream in readings(ctx["grid"]):
        for cls in range(4):
            for comp in (0, 1):
                bits = [(1 if v == cls else 0) ^ comp for v in stream]
                h.check_string("".join(str(b) for b in bits),
                               "f3_indicator", LANES4)
                for lsb in (False, True):
                    offer_packed(h, "f3_indicator",
                                 pack_bits(bits, lsb))


def f4_gaps_runs(ctx, h):
    # Gaps: 2 readings (row, col) x 5 targets (4 classes + special)
    # x acyclic/cyclic x 4 separators x 4 lanes = 320. Runs:
    # 4 readings x 4 encodings x 4 lanes = 64. Total 384 generated.
    streams = readings(ctx["grid"])
    for stream in (streams[0], streams[2]):
        for target in (0, 1, 2, 3, None):
            if target is None:
                pos = [i for i, v in enumerate(stream) if v != 0]
            else:
                pos = [i for i, v in enumerate(stream) if v == target]
            acyclic = [b - a for a, b in zip(pos, pos[1:])]
            cyclic = acyclic + [pos[0] + 525 - pos[-1]]
            for gaps in (acyclic, cyclic):
                for sep in ("", ",", "-", " "):
                    h.check_string(sep.join(str(g) for g in gaps),
                                   "f4_gaps_runs", LANES4)
    for stream in streams:
        runs = []
        for v in stream:
            if runs and runs[-1][0] == v:
                runs[-1][1] += 1
            else:
                runs.append([v, 1])
        variants = [
            ",".join(str(n) for _v, n in runs),
            "".join(str(n) for _v, n in runs),
            ",".join("%d:%d" % (v, n) for v, n in runs),
            ",".join("%dx%d" % (v, n) for v, n in runs),
        ]
        for s in variants:
            h.check_string(s, "f4_gaps_runs", LANES4)


def f5_names_full(ctx, h):
    # Full names: 2 readings (row, row-rev) x 3 default names x 4
    # separators x 3 cases x 2 lanes = 144. Initials: 4 readings x
    # 3 default initials x 2 cases x 4 lanes = 96. Total 240.
    streams = readings(ctx["grid"])
    for stream in (streams[0], streams[1]):
        for default in ("white", "pink", "default"):
            names = {0: default, 1: "blue", 2: "lavender", 3: "grey"}
            for sep in ("", " ", "-", ","):
                joined = sep.join(names[v] for v in stream)
                for s in (joined, joined.title(), joined.upper()):
                    h.check_string(s, "f5_names_full",
                                   ("sha256", "sha256d"))
    for stream in streams:
        for default in "WPD":
            initials = {0: default, 1: "B", 2: "L", 3: "G"}
            joined = "".join(initials[v] for v in stream)
            h.check_string(joined, "f5_names_full", LANES4)
            h.check_string(joined.lower(), "f5_names_full", LANES4)


def f6_char5(ctx, h):
    # Character-level 5-class stream (default letter=white class 0,
    # default digit=pink class 4, specials both chars their class):
    # 2 readings x 6 special assignments x 2 default-label swaps x
    # 4 lanes = 96 digit strings, plus 2 x 6 x 4 = 48 initial
    # strings. Total 144 generated.
    chars = []
    for row in ctx["grid"]:
        for v in row:
            chars.extend([0, 4] if v == 0 else [v, v])
    for stream in (chars, chars[::-1]):
        for order in itertools.permutations((1, 2, 3)):
            for swap in (False, True):
                label = {0: 4 if swap else 0, 4: 0 if swap else 4}
                for cls in (1, 2, 3):
                    label[cls] = order.index(cls) + 1
                h.check_string(
                    "".join(str(label[v]) for v in stream),
                    "f6_char5", LANES4)
            initial = {0: "W", 4: "P"}
            for cls in (1, 2, 3):
                initial[cls] = "BLG"[order.index(cls)]
            h.check_string(
                "".join(initial[v] for v in stream),
                "f6_char5", LANES4)


def f7_extracts(ctx, h):
    # Colour-selected extracts: 3 position orders x 4 classes x
    # letter/digit/pair takes x 4 lanes = 144, plus 2 orders x 8
    # selector rules x 4 lanes = 64. Total 208 generated. (Grey-class
    # digit extract overlaps seat 077's raw O sequence on the real
    # side; blue-class grid-order digits and the selector rules do
    # not. Cross-seat duplicates are not deduped; within-side are.)
    grid, letters, digits = ctx["grid"], ctx["letters"], ctx["digits"]
    orders = position_orders()
    for positions in orders:
        for cls in range(4):
            sel = [(r, c) for r, c in positions if grid[r][c] == cls]
            h.check_string("".join(letters[r][c] for r, c in sel),
                           "f7_extracts", LANES4)
            h.check_string("".join(digits[r][c] for r, c in sel),
                           "f7_extracts", LANES4)
            h.check_string(
                "".join(letters[r][c] + digits[r][c] for r, c in sel),
                "f7_extracts", LANES4)
    rules = [
        lambda v, lt, dg: dg if v != 0 else lt,
        lambda v, lt, dg: lt if v != 0 else dg,
        lambda v, lt, dg: dg if v == 3 else lt,
        lambda v, lt, dg: lt if v == 3 else dg,
        lambda v, lt, dg: dg if v in (1, 2) else lt,
        lambda v, lt, dg: lt if v in (1, 2) else dg,
        lambda v, lt, dg: lt + dg if v != 0 else lt,
        lambda v, lt, dg: lt + dg if v == 0 else dg,
    ]
    for positions in (orders[0], orders[2]):
        for rule in rules:
            h.check_string(
                "".join(rule(grid[r][c], letters[r][c], digits[r][c])
                        for r, c in positions),
                "f7_extracts", LANES4)


def f8_positions(ctx, h):
    # Flat indices: 5 targets x 3 separators x 4 lanes = 60.
    # Special coordinates: 4 formats x 4 lanes = 16. Total 76.
    stream = readings(ctx["grid"])[0]
    for target in (0, 1, 2, 3, None):
        if target is None:
            pos = [i for i, v in enumerate(stream) if v != 0]
        else:
            pos = [i for i, v in enumerate(stream) if v == target]
        for sep in ("", ",", " "):
            h.check_string(sep.join(str(p) for p in pos),
                           "f8_positions", LANES4)
    coords = [(r, c) for r in range(21) for c in range(25)
              if ctx["grid"][r][c] != 0]
    variants = [
        ";".join("%d,%d" % rc for rc in coords),
        ",".join("%d.%d" % rc for rc in coords),
        ",".join("%d-%d" % rc for rc in coords),
        "".join("%02d%02d" % rc for rc in coords),
    ]
    for s in variants:
        h.check_string(s, "f8_positions", LANES4)


FAMILIES = [
    ("f1_label_stream", f1_label_stream),
    ("f2_special_stream", f2_special_stream),
    ("f3_indicator", f3_indicator),
    ("f4_gaps_runs", f4_gaps_runs),
    ("f5_names_full", f5_names_full),
    ("f6_char5", f6_char5),
    ("f7_extracts", f7_extracts),
    ("f8_positions", f8_positions),
]


def main():
    assert BOUND_PER_SIDE <= CAP_PER_SIDE
    assert 6 * CAP_PER_SIDE <= 20000
    letters, digits = load_grid()
    for name, grid in sides(letters):
        ctx = {"grid": grid, "letters": letters, "digits": digits}
        print("side=%s cap=%d bound=%d"
              % (name, CAP_PER_SIDE, BOUND_PER_SIDE))
        families = {fname: partial(fn, ctx) for fname, fn in FAMILIES}
        rc = harness.Harness(cap=CAP_PER_SIDE).run(families)
        if rc == 2:  # hit/relation: bare token already printed
            print("side_with_hit=%s" % name)
            return 2
    print("sides=6 bound_total=%d cap_total=%d hits=0"
          % (6 * BOUND_PER_SIDE, 6 * CAP_PER_SIDE))
    return 0


if __name__ == "__main__":
    sys.exit(main())
