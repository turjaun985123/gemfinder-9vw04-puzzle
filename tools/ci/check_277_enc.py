#!/usr/bin/env python3
"""Seat 277, batch 28: coordinate encodings -- (row, col) streams (CI only).

Distinct from the dead coordinate lanes: seats 054/128/227 used digit
values AS coordinates to pick cells; seat 078 encoded letter-position
(A1Z26/cycle) values of selected pairs; seat 158 used mirror transforms
of pair coordinates for extraction. This seat encodes the selected
cells' OWN coordinates as the data stream: positions of each symbol
class (26 letters, 10 digits), the special union {M,G,N,O}, and
shuffled controls, under 11 coordinate variants (pair/char column,
swapped, 1-based, row/col mirrored, reversed order), then decimal /
hex / byte / base-B packing, battleship / spreadsheet / letter-pair /
base58-char spellings, and SHA256 / SHA256d of separator spellings.
Extras per selector: flat pair-index stream and signed delta stream.

Controls are mandatory and reported separately, never merged:
  control_M/G/N       same pipeline on the other colour classes
  control_shuffled_*  O coordinates permuted (8 seeds), and 20 random
                      pair positions in sampled order (8 seeds)
Real family is letter_O (grey) plus token digits 9/0/4 and V/W are
inside letter_other/digit_token as labelled below.

Counts/hits only (harness): no coordinate stream, string, scalar or
key is ever printed. Cap 20,000; offer bound asserted below.
Exit 0 = exhausted hits 0; 2 = bare HIT/RELATION_HIT from harness.
Not run locally by its author (workspace law: CI is the judge).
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
N = harness.N
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def load_rows():
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), \
        "grid shape"
    return rows


ROWS = load_rows()
# Item = (row 0..20, paircol 0..24, charcol 0..49 of the symbol).
LETTER_POS = {}
DIGIT_POS = {}
for r, row in enumerate(ROWS):
    for cp in range(25):
        LETTER_POS.setdefault(row[2 * cp], []).append((r, cp, 2 * cp))
        DIGIT_POS.setdefault(row[2 * cp + 1], []).append(
            (r, cp, 2 * cp + 1))
assert sorted(LETTER_POS) == [chr(c) for c in range(65, 91)], "letters"
assert sorted(DIGIT_POS) == [str(d) for d in range(10)], "digits"
assert sum(len(v) for v in LETTER_POS.values()) == 525, "letter total"
assert sum(len(v) for v in DIGIT_POS.values()) == 525, "digit total"
for sym in "MGNO":
    assert len(LETTER_POS[sym]) == 20, "colour class size"
# Structural fact (asserted, CI-verified): every letter class is an
# arithmetic progression in flat pair index with step 26 (fixed cycle),
# so its coordinate stream carries only the starting offset.
for sym, pos in LETTER_POS.items():
    idx = [r * 25 + cp for r, cp, _cc in pos]
    assert all(b - a == 26 for a, b in zip(idx, idx[1:])), \
        "letter progression"


def selectors():
    """(family, items) in deterministic pre-registered order."""
    out = []
    out.append(("real_O", LETTER_POS["O"]))
    for sym in "MGN":
        out.append(("control_" + sym, LETTER_POS[sym]))
    for sym in sorted(LETTER_POS):
        if sym not in "MGNO":
            out.append(("letter_other", LETTER_POS[sym]))
    for sym in "904":
        out.append(("digit_token", DIGIT_POS[sym]))
    for sym in sorted(DIGIT_POS):
        if sym not in "904":
            out.append(("digit_other", DIGIT_POS[sym]))
    union = sorted(LETTER_POS[s] for s in "MGNO")
    merged = sorted(item for pos in union for item in pos)
    assert len(merged) == 80, "special union size"
    out.append(("special_union", merged))
    for seed in range(27701, 27709):
        pos = list(LETTER_POS["O"])
        random.Random(seed).shuffle(pos)
        out.append(("control_shuffled_order", pos))
    all_pairs = [(r, cp, 2 * cp) for r in range(21) for cp in range(25)]
    for seed in range(27711, 27719):
        pos = random.Random(seed).sample(all_pairs, 20)
        out.append(("control_shuffled_select", pos))
    assert len(out) == 53, "selector count"
    return out


def variants(items):
    """11 coordinate readings of one selector, pre-registered order."""
    base = [(r, cp) for r, cp, _cc in items]
    char = [(r, cc) for r, _cp, cc in items]
    return [
        base,
        [(cp, r) for r, cp in base],
        [(r + 1, cp + 1) for r, cp in base],
        [(cp + 1, r + 1) for r, cp in base],
        [(20 - r, 24 - cp) for r, cp in base],
        [(r, 24 - cp) for r, cp in base],
        [(20 - r, cp) for r, cp in base],
        char,
        [(cc, r) for r, cc in char],
        base[::-1],
        [(cp, r) for r, cp in base][::-1],
    ]


def sha_scalars(text):
    raw = text.encode("utf-8")
    return [
        int.from_bytes(hashlib.sha256(raw).digest(), "big"),
        int.from_bytes(
            hashlib.sha256(hashlib.sha256(raw).digest()).digest(),
            "big"),
    ]


def pack(values, base):
    acc = 0
    for v in values:
        acc = (acc * base + v) % N
    return acc


def variant_scalars(coords):
    """<=25 scalars per coordinate variant; counts only ever leave."""
    flat = [v for pair in coords for v in pair]
    unpadded = "".join(str(v) for v in flat)
    pad2 = "".join("%02d" % v for v in flat)
    out = [int(unpadded) % N, int(pad2) % N, int(pad2, 16) % N]
    raw = bytes(flat)
    out.append(int.from_bytes(raw, "big") % N)
    out.append(int.from_bytes(raw, "little") % N)
    for base in (21, 25, 50, 100):
        out.append(pack(flat, base))
    forms = [
        ";".join("%d,%d" % pair for pair in coords),
        "".join("(%d,%d)" % pair for pair in coords),
        " ".join(str(v) for v in flat),
        ",".join(str(v) for v in flat),
        unpadded,
        pad2,
    ]
    for form in forms:
        out.extend(sha_scalars(form))
    if all(a < 26 for a, _b in coords):
        out.append(sha_scalars(
            "".join(chr(65 + a) + str(b + 1) for a, b in coords))[0])
    if all(b < 26 for _a, b in coords):
        out.append(sha_scalars(
            "".join(chr(65 + b) + str(a + 1) for a, b in coords))[0])
    if all(a < 26 and b < 26 for a, b in coords):
        out.append(sha_scalars(
            "".join(chr(65 + a) + chr(65 + b) for a, b in coords))[0])
    out.append(sha_scalars(
        "".join(B58[v % 58] for v in flat))[0])
    assert len(out) <= 25, "variant scalar bound"
    return out


def extra_scalars(items):
    """<=15 scalars: flat pair-index stream + signed delta streams."""
    idx = [r * 25 + cp for r, cp, _cc in items]
    pad3 = "".join("%03d" % v for v in idx)
    out = [int(pad3) % N, int(pad3, 16) % N,
           pack(idx, 525), pack(idx, 26)]
    raw = bytes(v % 256 for v in idx)
    out.append(int.from_bytes(raw, "big") % N)
    out.append(int.from_bytes(raw, "little") % N)
    out.append(sha_scalars(",".join(str(v) for v in idx))[0])
    out.append(sha_scalars(" ".join(str(v) for v in idx))[0])
    out.append(sha_scalars("".join(B58[v % 58] for v in idx))[0])
    for swapped in (False, True):
        pts = [(cp, r) if swapped else (r, cp) for r, cp, _cc in items]
        deltas = [(b[0] - a[0], b[1] - a[1])
                  for a, b in zip(pts, pts[1:])]
        out.append(sha_scalars(
            ";".join("%d,%d" % d for d in deltas))[0])
        shifted = [v + 24 for pair in deltas for v in pair]
        out.append(int.from_bytes(bytes(shifted), "big") % N)
        out.append(int("".join("%02d" % v for v in shifted)) % N)
    assert len(out) <= 15, "extra scalar bound"
    return out


def main():
    sels = selectors()
    offer_bound = len(sels) * (11 * 25 + 15)
    assert offer_bound == 15370 and offer_bound <= CAP, "offer bound"
    print("selectors=%d offers_bound=%d cap=%d"
          % (len(sels), offer_bound, CAP))

    grouped = OrderedDict()
    for family, items in sels:
        grouped.setdefault(family, []).append(items)

    families = OrderedDict()
    for family, group in grouped.items():
        def run(h, group=group, family=family):
            for items in group:
                for coords in variants(items):
                    h.check_scalars(variant_scalars(coords), family)
                h.check_scalars(extra_scalars(items), family)
        families[family] = run
    return harness.Harness(cap=CAP).run(families)


if __name__ == "__main__":
    sys.exit(main())
