#!/usr/bin/env python3
"""Seat 272, batch 28: pair->byte encodings (CI only, capped, controls).

Pre-registered in experiments/batch-28/agent-272.md. Seat 078 already
checked single-byte mod-256 pair values (pair_a1/pack/etc.), base-B
packing for B in {26,27,36,100,256}, hashes of pair-string / mod-256
byte representations, and sliding windows over a1/cyc byte streams,
over grey/special/full/rev/colmajor/mirror selectors. Its named gaps:
pair values as two bytes (16-bit BE/LE) with head/tail readings, and
M/G/N colour streams. Seat 077 explicitly excluded digit-pairs-as-
bytes. This seat closes exactly that residue, plus the exact-alphabet
packing seat 078 omitted (base 260 = 26*10, since pack=26*d+cyc is a
bijection onto 0..259 and one byte is lossy for values 256..259):

  15 byte streams per selector: u16 BE/LE of pack and of pair_a1,
  interleaved [cyc,d] / [d,cyc] / [a1,d], BCD digit-pairs (offset
  0/1), nibble-packed digit-pairs (offset 0/1), nibble pair forms
  ((cyc&15)<<4|d, d<<4|(cyc&15)), complement of pack mod 256, and
  ASCII pair bytes read directly as a scalar (seat 078 hashed the
  pair string; it did not read it as bytes).
  8 readings per stream: full BE/LE mod n, head-32 BE/LE, tail-32
  BE/LE, SHA-256(stream), double SHA-256(stream).
  + base-260 Horner packing of pack values, BE and LE order.
  = 15*8 + 2 = 122 offers per selector.

Selectors (11): real O (20 pairs), real special {M,G,N,O} (80),
real long full/reversed/column-major/mirror (525 each); controls
M, G, N (20 each, identical pipeline), shuffled-full and
shuffled-O (digits shuffled across the grid, seed 272272, letters
fixed -- the letter cycle is phase, so digits are the only entropy
a shuffle can destroy). Main offers: 11 * 122 = 1,342.

Windows: sliding 32-byte big-endian windows, stride 1, over the
three 1,050-byte streams (u16be_pack, inter_cyc_d, ascii_pair) of
the four real long selectors and shuffled-full:
3 streams * 5 selectors * (1050-32+1) = 15,285 offers.

Total offer bound 1,342 + 15,285 = 16,627 <= cap 20,000; truncated
must print 0. Dedupe/invalid only lower the checked count. Controls
are reported as their own families, never merged with real.
Output counts/hits only (harness): no candidate, scalar or key is
printed; a hit/relation hit is the harness's bare marker, exit 2.
Exit 0 = exhausted, hits 0. Not run locally (workspace law).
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
SHUFFLE_SEED = 272272
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
CYC = {letter: i for i, letter in enumerate(CYCLE)}
GREY_DIGITS = [1, 0, 2, 1, 9, 6, 7, 5, 3, 1,
               4, 3, 9, 2, 2, 9, 0, 3, 1, 4]


def load_pairs():
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), \
        "grid shape"
    pairs = [(row[i], int(row[i + 1]))
             for row in rows for i in range(0, 50, 2)]
    assert len(pairs) == 525, "pair count"
    assert len(CYCLE) == 26, "cycle length"
    assert all(pairs[i][0] == CYCLE[i % 26] for i in range(525)), \
        "letter cycle"
    return pairs


PAIRS = load_pairs()


def by_letter(letters):
    return [p for p in PAIRS if p[0] in letters]


def shuffled_pairs():
    digits = [d for _letter, d in PAIRS]
    random.Random(SHUFFLE_SEED).shuffle(digits)
    return [(PAIRS[i][0], digits[i]) for i in range(525)]


def selectors():
    """Ordered (family, [selector, ...]); selector = [(letter, d)]."""
    shuffled = shuffled_pairs()
    long_real = [
        list(PAIRS),
        list(reversed(PAIRS)),
        [PAIRS[r * 25 + c] for c in range(25) for r in range(21)],
        [PAIRS[r * 25 + (24 - c)]
         for r in range(21) for c in range(25)],
    ]
    fams = OrderedDict()
    fams["real_O"] = [by_letter({"O"})]
    fams["real_special"] = [by_letter({"M", "G", "N", "O"})]
    fams["real_long"] = long_real
    fams["control_M"] = [by_letter({"M"})]
    fams["control_G"] = [by_letter({"G"})]
    fams["control_N"] = [by_letter({"N"})]
    fams["control_shuffled"] = [
        shuffled,
        [p for p in shuffled if p[0] == "O"],
    ]
    return fams, long_real, shuffled


def streams(sel):
    """15 pre-registered pair->byte streams, fixed order."""
    pack = [26 * d + CYC[letter] for letter, d in sel]
    paira1 = [10 * (ord(letter) - 64) + d for letter, d in sel]
    digits = [d for _letter, d in sel]
    out = [
        b"".join(v.to_bytes(2, "big") for v in pack),      # u16be_pack
        b"".join(v.to_bytes(2, "little") for v in pack),   # u16le_pack
        b"".join(v.to_bytes(2, "big") for v in paira1),    # u16be_a1
        b"".join(v.to_bytes(2, "little") for v in paira1),  # u16le_a1
        bytes(x for letter, d in sel
              for x in (CYC[letter], d)),                  # inter_cyc_d
        bytes(x for letter, d in sel
              for x in (d, CYC[letter])),                  # inter_d_cyc
        bytes(x for letter, d in sel
              for x in (ord(letter) - 64, d)),             # inter_a1_d
        bytes(10 * digits[i] + digits[i + 1]
              for i in range(0, len(digits) - 1, 2)),      # bcd_digits0
        bytes(10 * digits[i] + digits[i + 1]
              for i in range(1, len(digits) - 1, 2)),      # bcd_digits1
        bytes((digits[i] << 4) | digits[i + 1]
              for i in range(0, len(digits) - 1, 2)),      # nib_digits0
        bytes((digits[i] << 4) | digits[i + 1]
              for i in range(1, len(digits) - 1, 2)),      # nib_digits1
        bytes(((CYC[letter] & 15) << 4) | d
              for letter, d in sel),                       # nib_pair_cd
        bytes((d << 4) | (CYC[letter] & 15)
              for letter, d in sel),                       # nib_pair_dc
        bytes(255 - (v % 256) for v in pack),              # complement
        "".join(letter + str(d)
                for letter, d in sel).encode("ascii"),     # ascii_pair
    ]
    assert len(out) == 15, "stream count"
    return out


def readings(raw):
    """8 scalar readings of one byte stream, fixed order."""
    n = harness.N
    return [
        int.from_bytes(raw, "big") % n,
        int.from_bytes(raw, "little") % n,
        int.from_bytes(raw[:32], "big"),
        int.from_bytes(raw[-32:], "big"),
        int.from_bytes(raw[:32], "little"),
        int.from_bytes(raw[-32:], "little"),
        int.from_bytes(hashlib.sha256(raw).digest(), "big"),
        int.from_bytes(
            hashlib.sha256(hashlib.sha256(raw).digest()).digest(),
            "big"),
    ]


def base260(sel):
    """Exact-alphabet packing: pack values are digits in base 260."""
    pack = [26 * d + CYC[letter] for letter, d in sel]
    out = []
    for seq in (pack, list(reversed(pack))):
        acc = 0
        for v in seq:
            acc = (acc * 260 + v) % harness.N
        out.append(acc)
    return out


def make_main_runner(sels, family):
    def run(h):
        for sel in sels:
            for raw in streams(sel):
                for scalar in readings(raw):
                    h.check_scalar(scalar, family)
            for scalar in base260(sel):
                h.check_scalar(scalar, family)
    return run


def make_window_runner(sels, family):
    # Stream indices 0 (u16be_pack), 4 (inter_cyc_d), 14 (ascii_pair):
    # the three 1,050-byte streams of a 525-pair selector.
    def run(h):
        for sel in sels:
            assert len(sel) == 525, "window selector length"
            all_streams = streams(sel)
            for idx in (0, 4, 14):
                raw = all_streams[idx]
                assert len(raw) == 1050, "window stream length"
                for off in range(len(raw) - 32 + 1):
                    h.check_scalar(
                        int.from_bytes(raw[off:off + 32], "big"),
                        family)
    return run


def main():
    # Sanity on structure/public constants only; no candidate material.
    assert [d for _l, d in by_letter({"O"})] == GREY_DIGITS, "grey"
    for letter in "MGNO":
        assert len(by_letter({letter})) == 20, "colour count"
    assert len(by_letter({"M", "G", "N", "O"})) == 80, "special count"
    assert len({26 * d + c for d in range(10)
                for c in range(26)}) == 260, "pack bijection"
    full = streams(PAIRS)
    assert [len(s) for s in full] == [
        1050, 1050, 1050, 1050, 1050, 1050, 1050,
        262, 262, 262, 262, 525, 525, 525, 1050,
    ], "full stream lengths"

    fams, long_real, shuffled = selectors()
    n_selectors = sum(len(sels) for sels in fams.values())
    assert n_selectors == 11, "selector count"
    main_bound = n_selectors * (15 * 8 + 2)
    window_bound = 3 * 5 * (1050 - 32 + 1)
    assert main_bound == 1342, "main bound"
    assert window_bound == 15285, "window bound"
    assert main_bound + window_bound <= CAP, "offer bound vs cap"
    print("selectors=%d main_bound=%d window_bound=%d "
          "offers_bound=%d cap=%d"
          % (n_selectors, main_bound, window_bound,
             main_bound + window_bound, CAP))

    families = OrderedDict()
    for name, sels in fams.items():
        families[name] = make_main_runner(sels, name)
    families["windows_real"] = make_window_runner(
        long_real, "windows_real")
    families["windows_control_shuffled"] = make_window_runner(
        [shuffled], "windows_control_shuffled")
    return harness.Harness(cap=CAP).run(families)


if __name__ == "__main__":
    sys.exit(main())
