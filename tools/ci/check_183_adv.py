#!/usr/bin/env python3
"""Seat 183: grey-map hint as misdirection -- non-grey mechanisms (CI only).

Pre-registered, cap 20,000, counts/hits only. Not run locally by its
author (workspace law: CI is the judge).

Premise: the 2026-12-11 grey-map sentence is misdirection and the real
map driver is a non-grey colour class. Single-letter M/G/N drivers are
NOT re-run: they already ran as controls through the identical
pipelines in batches 11-14/16/17, hits 0. The unspent cells tested
here are (A) combined-class drivers -- blue M+G (40 anchors,
interleaved reading order) and non-grey special M+G+N (60) -- under
the established map semantics (cursor-advance, offset-from-anchor,
next-matching-digit), and (B) fixed-interval skip strides named by
the special letters' alphabet positions G=7, M=13, N=14 (grey O=15
as comparator), which seat 093's skip family (strides 20,21,25,26,
22,27) never touched.

Controls, identical pipeline, reported separately, never merged:
(A) default-colour anchor sets of matched length (A+B = 40,
A+B+C = 60, interleaved reading order) and shuffled-digit copies of
the two real drivers (seed 20261211, the roster convention);
(B) neighbour strides 8, 12, 16, which name no special letter.

Accounting (asserted in-script):
  A: 6 sources x 60 extracts x 8 shapings (T1-T4 x mirror) x 3
     encodings (E1 sha256, E2 mask-frame sha256, E3 sha256d)
     = 8,640 offers.
  B: strides {7,13,14,15,8,12,16} sum 85 offsets x 6 sources
     = 510 extracts x (4 shapings x 2 encodings + 4 token affixes)
     = 6,120 offers.
  Total 14,760 offers < cap 20,000, so truncated must be 0.
No shaped string in either family is 51/52 chars (A lengths
40/60/80/120; B extract lengths are ceil/floor of 1050 or 525 over
the listed strides, none 46-52 even after a 5-char affix), so no
literal-WIF lane is offered; that lane is covered by seat 134.
"""
import hashlib
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402

CAP = 20000
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
TOKEN = "9vw04"
GRID_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "..", "..", "data", "grid.txt")


def load_pairs():
    with open(GRID_PATH) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21, "grid rows"
    assert all(len(r) == 50 for r in rows), "grid cols"
    pairs = []
    for r in rows:
        for j in range(25):
            letter, digit = r[2 * j], r[2 * j + 1]
            assert letter.isalpha() and letter.isupper(), "letter cell"
            assert digit.isdigit(), "digit cell"
            pairs.append((letter, int(digit)))
    assert len(pairs) == 525, "pair count"
    for i, (letter, _d) in enumerate(pairs):
        assert letter == CYCLE[i % 26], "letter cycle"
    return rows, pairs


def anchors(pairs, letters):
    """(flat index, digit) for pairs whose letter is in `letters`,
    in reading order (combined classes stay interleaved)."""
    return [(i, d) for i, (letter, d) in enumerate(pairs)
            if letter in letters]


def take(pair, kind):
    letter, digit = pair
    if kind == "letter":
        return letter
    if kind == "digit":
        return str(digit)
    return letter + str(digit)          # pair


TAKES = ("letter", "digit", "pair")


def extracts_a(pairs, anch):
    """60 extracts: cursor 36 + offset 18 + next-matching 6."""
    out = []
    pools = ([pairs,
              [p for p in pairs if p[0] in "MGNO"],
              [p for p in pairs if p[0] not in "MGNO"]])
    assert [len(p) for p in pools] == [525, 80, 445], "pool sizes"
    # Cursor-advance over a pool: pos += d + base, then take.
    for pool in pools:
        for base in (0, 1):
            for start in (0, anch[0][0] % len(pool)):
                for kind in TAKES:
                    pos = start
                    chars = []
                    for _i, d in anch:
                        pos = (pos + d + base) % len(pool)
                        chars.append(take(pool[pos], kind))
                    out.append("".join(chars))
    # Offset from each anchor itself.
    for sign in (1, -1):
        for base in (-1, 0, 1):
            for kind in TAKES:
                out.append("".join(
                    take(pairs[(i + sign * (d + base)) % 525], kind)
                    for i, d in anch))
    # Next-matching-digit scan, continuous cursor, wrapping.
    for step in (1, -1):
        for kind in TAKES:
            pos = 0 if step == 1 else 524
            chars = []
            for _i, d in anch:
                while pairs[pos][1] != d:
                    pos = (pos + step) % 525
                chars.append(take(pairs[pos], kind))
                pos = (pos + step) % 525
            out.append("".join(chars))
    assert len(out) == 60, "family A extract count"
    return out


def shape(s, transform, mirror):
    if transform == "T2":
        s = s.lower()
    elif transform == "T3":
        s = s.lower().replace("0", "o")
    elif transform == "T4":
        s = s.replace("O", "0").swapcase()
    return s[::-1] if mirror else s


def tile(s, n):
    return (s * (n // len(s) + 1))[:n]


def offer_a(h, family, extracts):
    for extract in extracts:
        for transform in ("T1", "T2", "T3", "T4"):
            for mirror in (False, True):
                s = shape(extract, transform, mirror)
                assert len(s) in (40, 60, 80, 120), "A shaped length"
                h.check_string(s, family, lanes=("sha256",))       # E1
                frame = tile(s, 6) + TOKEN + tile(s, 20) + TOKEN   # E2
                h.check_scalar(
                    int.from_bytes(hashlib.sha256(
                        frame.encode()).digest(), "big"), family)
                h.check_string(s, family, lanes=("sha256d",))      # E3


def sources_b(rows, pairs):
    whole = "".join(rows)
    letters = "".join(letter for letter, _d in pairs)
    digits = "".join(str(d) for _l, d in pairs)
    swapped = "".join(str(d) + letter for letter, d in pairs)
    column = "".join(rows[r][c] for c in range(50) for r in range(21))
    return [whole, letters, digits, swapped, column, whole[::-1]]


def offer_b(h, family, sources, stride):
    for source in sources:
        for offset in range(stride):
            extract = source[offset::stride]
            assert extract, "empty skip extract"
            assert len(extract) not in (46, 47, 51, 52), "B length"
            for variant in (extract, extract.lower(),
                            extract[::-1], extract.lower()[::-1]):
                h.check_string(variant, family, lanes=("sha256",))
                h.check_string(variant, family, lanes=("sha256d",))
            for affixed in (TOKEN + " " + extract,
                            extract + " " + TOKEN,
                            TOKEN + extract, extract + TOKEN):
                h.check_string(affixed, family, lanes=("sha256",))


def main():
    rows, pairs = load_pairs()
    blue = anchors(pairs, "MG")
    nongrey = anchors(pairs, "MGN")
    default40 = anchors(pairs, "AB")
    default60 = anchors(pairs, "ABC")
    assert [len(a) for a in (blue, nongrey, default40, default60)] \
        == [40, 60, 40, 60], "anchor census"
    assert len(anchors(pairs, "O")) == 20, "grey census"
    assert len(anchors(pairs, "N")) == 20, "lavender census"

    def shuffled(anch):
        digits = [d for _i, d in anch]
        random.Random(20261211).shuffle(digits)
        assert sorted(digits) == sorted(d for _i, d in anch), \
            "shuffle is a permutation"
        return [(i, digits[k]) for k, (i, _d) in enumerate(anch)]

    families_a = [
        ("real_blue40", blue),
        ("real_nongrey60", nongrey),
        ("control_default40", default40),
        ("control_default60", default60),
        ("control_blue40_shuffled", shuffled(blue)),
        ("control_nongrey60_shuffled", shuffled(nongrey)),
    ]
    sources = sources_b(rows, pairs)
    assert [len(s) for s in sources] == [1050, 525, 525, 1050, 1050,
                                         1050], "B source lengths"
    strides = [(7, "skip_real_g7"), (13, "skip_real_m13"),
               (14, "skip_real_n14"), (15, "skip_grey_o15"),
               (8, "skip_control_8"), (12, "skip_control_12"),
               (16, "skip_control_16")]
    offers = 6 * 60 * 8 * 3 + sum(s for s, _n in strides) * 6 * 12
    assert offers == 14760 and offers < CAP, "offer accounting"
    print("pre_registered_offers={} cap={}".format(offers, CAP))

    h = harness.Harness(cap=CAP)
    families = {}
    for name, anch in families_a:
        extracts = extracts_a(pairs, anch)
        families[name] = (lambda ex, nm: lambda hh: offer_a(hh, nm, ex))(
            extracts, name)
    for stride, name in strides:
        families[name] = (lambda st, nm:
                          lambda hh: offer_b(hh, nm, sources, st))(
            stride, name)
    return h.run(families)


if __name__ == "__main__":
    sys.exit(main())
