"""Seat 164, batch 17, Round 2: 'I don't like rainbows' = grey only.

Reading under test (pre-registered in experiments/batch-17/
agent-164.md): the rainbow negation is a literal colour instruction
-- ignore the coloured (rainbow) pairs, extract only from the grey
O pairs: their digits, their positions, neighbouring characters at
grey anchors, and grey-position spacings/gaps as indices into pools.
Grey letters are all O, so the letter itself carries no information;
every lane below is driven by anchor digits / positions / gaps or by
grid characters neighbouring an anchor. No lane reads a non-anchor
pair except as a neighbour of an anchor or as a pool element named
by an anchor-derived index.

Exact extract grid per source (fixed before any run; 486 extracts):
  A direct (14): digit string listed / reversed / sorted asc / desc;
    pairs letter+digit listed, pairs in reversed anchor order,
    digit+letter listed; letters only; anchor flat positions
    unpadded, zero-padded to 3, char positions (2p) padded to 4;
    rows padded to 2; pair-columns padded to 2; wrap-inclusive gaps
    padded to 2.
  B fixed neighbour offsets (312): pair offset in -26..+26 excluding
    0 (one full 26-letter cycle each side; offset +-25 is the row
    above/below, +-26 the same letter one cycle away; single-char
    neighbours at any char offset are the letter/digit takes here,
    so char-offset lanes are subsumed), take letter / digit / pair
    of the pair at anchor+offset (wrap mod 525), anchors in listed
    and reversed order. 52 x 3 x 2.
  C digit-driven offsets (84): flat offset sign*(d+base), sign in
    {+1,-1}, base in {-1,0,+1} (6 rules; d=0 with base 0 is the
    anchor itself); 2D offset (dr,dc) in {(d,0),(-d,0),(0,d),(0,-d),
    (d,d),(-d,-d),(d,-d),(-d,d)} with rows wrapping mod 21 and
    pair-columns mod 25 (8 rules). Take letter / digit / pair,
    anchors listed and reversed. (6+8) x 3 x 2.
  D anchor-derived indices into pools (60): index sequences gaps
    (20, wrap-inclusive), gaps-1, anchor positions, anchor digits,
    two-digit digit chunks (10 values); selection absolute index
    mod pool length, or cursor-advance by value+base (base 0/1,
    ROSTER2 batches 11-12 rule); pools grid letters (525), grid
    pairs (525), grid digit stream (525), alphabet cycle (26).
    5 x 3 x 4.
  E digit-sorted anchors (16): anchors stably sorted by digit
    ascending / descending (ties keep listed order), take pair,
    digit, or letter/digit/pair at offset +1 or -1. 2 x 8.
    Listed/reversed orders of these units are already A/B cells.

Shaping/encoding: mirror M0 as-is, M1 string-reversed (972 shaped
per source); E1 sha256(shaped), E2 sha256(mask-frame: shaped tiled
to 6 + '9vw04' + shaped tiled/truncated to 20 + '9vw04', 36 chars),
E3 sha256(sha256(shaped)) (2,916 encoding offers per source).
Literal-WIF gate evaluated on every shaped string of length 51/52;
only gate survivors become offers. No T1-T4 transforms in this seat
(the seat axis is the grey restriction, not case shaping).

Controls, identical pipeline, counts separate, never merged:
  control_M / control_G / control_N: that letter's 20 anchors
    (positions and digits) through lanes A-E unchanged.
  control_shuffled: grey O anchors with digits permuted by
    random.Random(20261211).shuffle (ROSTER2 convention). Position
    and gap lanes are unchanged by construction and must duplicate
    the real source there; digit-driven lanes are the control.

Structural degeneracy, asserted not assumed: letters cycle with
period 26 over 525 pairs, so every 20-anchor source (O/M/G/N) has
positions p0+26i and gaps nineteen 26s plus one wrap gap of 31.
Gap/position lanes therefore encode only p0; they are run for
completeness and their control duplication is expected, not signal.

Overlap honesty: some cells repeat earlier seats under E1 (e.g.
digit-cursor pools from batches 11-12, +(d+-1) neighbour takes from
seat 074). This seat's claim is the exhaustive grey-restricted grid
under E1/E2/E3 x mirror with paired controls, not that every cell
is new. Within-run duplicates are counted by the harness.

Accounting: 486 extracts x 2 mirrors x 3 encodings = 2,916 offers
per source, 14,580 over 5 sources. Literal offers are bounded by
the 4,860 shaped strings, so total offers <= 19,440 < cap 20,000;
checked <= offers, hence truncated must be 0 by arithmetic.

CI-only (workspace law: no local runs). Output is counts/hits only;
candidate strings, scalars and keys are never printed. Exit code is
harness.run(...): 0 = exhausted, hits 0; 2 = hit (bare "HIT",
reproduced privately from the deterministic order: family real,
control_M, control_G, control_N, control_shuffled; within a family
lanes A-E in the order above, then mirror M0/M1, then E1/E2/E3,
then the literal-WIF gate).
"""
import os
import random
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..")
GREY_DIGITS = "10219675314392290314"
SHUFFLE_SEED = 20261211
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
ROWS, PAIR_COLS, NPAIRS = 21, 25, 525

SOURCE_LETTER = {
    "real": "O",
    "control_M": "M",
    "control_G": "G",
    "control_N": "N",
}
FAMILIES = ("real", "control_M", "control_G", "control_N",
            "control_shuffled")
EXTRACTS_PER_SOURCE = 486
ENCODING_OFFERS_PER_SOURCE = 2916


def load_pairs():
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == ROWS and all(len(r) == 50 for r in rows), \
        "grid shape"
    pairs = []
    for row in rows:
        for i in range(0, 50, 2):
            letter, digit = row[i], row[i + 1]
            assert letter.isalpha() and digit.isdigit(), "pair shape"
            pairs.append((letter, int(digit)))
    assert len(pairs) == NPAIRS, "pair count"
    assert all(pairs[i][0] == CYCLE[i % 26] for i in range(NPAIRS)), \
        "letter cycle"
    return pairs


PAIRS = load_pairs()


def anchors_for(family):
    """20 (flat position, digit) anchors for one source."""
    letter = SOURCE_LETTER.get(family, "O")
    anchors = [(i, digit) for i, (ltr, digit) in enumerate(PAIRS)
               if ltr == letter]
    assert len(anchors) == 20, "anchor count"
    # Period-26 letter cycle: arithmetic positions, degenerate gaps.
    assert all(anchors[i][0] == anchors[0][0] + 26 * i
               for i in range(20)), "anchor spacing"
    if family == "control_shuffled":
        digits = [digit for _pos, digit in anchors]
        shuffled = list(digits)
        random.Random(SHUFFLE_SEED).shuffle(shuffled)
        assert sorted(shuffled) == sorted(digits), "shuffle permutes"
        anchors = [(pos, shuffled[i])
                   for i, (pos, _digit) in enumerate(anchors)]
    if family == "real":
        assert "".join(str(d) for _p, d in anchors) == GREY_DIGITS, \
            "grey digits"
    return anchors


def gaps_of(anchors):
    """20 wrap-inclusive spacings between consecutive anchors."""
    pos = [p for p, _d in anchors]
    gaps = [pos[i + 1] - pos[i] for i in range(19)]
    gaps.append(pos[0] + NPAIRS - pos[19])
    assert len(gaps) == 20 and sum(gaps) == NPAIRS, "gap census"
    assert sorted(gaps) == [26] * 19 + [31], "gap degeneracy"
    return gaps


def take_at(flat_pos, unit):
    letter, digit = PAIRS[flat_pos % NPAIRS]
    if unit == "letter":
        return letter
    if unit == "digit":
        return str(digit)
    return letter + str(digit)


def lane_a_direct(anchors, letter):
    digits = [d for _p, d in anchors]
    pos = [p for p, _d in anchors]
    digit_str = "".join(str(d) for d in digits)
    pair_strs = [letter + str(d) for d in digits]
    yield digit_str
    yield digit_str[::-1]
    yield "".join(sorted(digit_str))
    yield "".join(sorted(digit_str, reverse=True))
    yield "".join(pair_strs)
    yield "".join(pair_strs[::-1])
    yield "".join(str(d) + letter for d in digits)
    yield letter * 20
    yield "".join(str(p) for p in pos)
    yield "".join("%03d" % p for p in pos)
    yield "".join("%04d" % (2 * p) for p in pos)
    yield "".join("%02d" % (p // PAIR_COLS) for p in pos)
    yield "".join("%02d" % (p % PAIR_COLS) for p in pos)
    yield "".join("%02d" % g for g in gaps_of(anchors))


def lane_b_fixed_offsets(anchors):
    for offset in list(range(-26, 0)) + list(range(1, 27)):
        for unit in ("letter", "digit", "pair"):
            for ordered in (anchors, anchors[::-1]):
                yield "".join(take_at(p + offset, unit)
                              for p, _d in ordered)


def lane_c_digit_offsets(anchors):
    # Flat: offset = sign * (d + base).
    for sign in (1, -1):
        for base in (-1, 0, 1):
            for unit in ("letter", "digit", "pair"):
                for ordered in (anchors, anchors[::-1]):
                    yield "".join(
                        take_at(p + sign * (d + base), unit)
                        for p, d in ordered)
    # 2D: (dr, dc) as a multiple pattern of d.
    for dr_mul, dc_mul in ((1, 0), (-1, 0), (0, 1), (0, -1),
                           (1, 1), (-1, -1), (1, -1), (-1, 1)):
        for unit in ("letter", "digit", "pair"):
            for ordered in (anchors, anchors[::-1]):
                chars = []
                for p, d in ordered:
                    row = (p // PAIR_COLS + dr_mul * d) % ROWS
                    col = (p % PAIR_COLS + dc_mul * d) % PAIR_COLS
                    chars.append(take_at(row * PAIR_COLS + col, unit))
                yield "".join(chars)


def lane_d_index_pools(anchors):
    digits = [d for _p, d in anchors]
    gaps = gaps_of(anchors)
    sequences = (
        gaps,
        [g - 1 for g in gaps],
        [p for p, _d in anchors],
        digits,
        [10 * digits[i] + digits[i + 1] for i in range(0, 20, 2)],
    )
    pools = (
        [letter for letter, _d in PAIRS],
        [letter + str(d) for letter, d in PAIRS],
        [str(d) for _l, d in PAIRS],
        list(CYCLE),
    )
    for values in sequences:
        for mode in ("absolute", "cursor0", "cursor1"):
            for pool in pools:
                if mode == "absolute":
                    yield "".join(pool[v % len(pool)] for v in values)
                else:
                    base = 0 if mode == "cursor0" else 1
                    cursor = 0
                    chars = []
                    for v in values:
                        cursor = (cursor + v + base) % len(pool)
                        chars.append(pool[cursor])
                    yield "".join(chars)


def lane_e_sorted_anchors(anchors):
    orders = (
        sorted(anchors, key=lambda a: a[1]),
        sorted(anchors, key=lambda a: -a[1]),
    )
    units = (
        ("pair", 0), ("digit", 0),
        ("pair", 1), ("pair", -1),
        ("letter", 1), ("letter", -1),
        ("digit", 1), ("digit", -1),
    )
    for ordered in orders:
        for unit, offset in units:
            if offset == 0 and unit == "digit":
                yield "".join(str(d) for _p, d in ordered)
            elif offset == 0:
                # Anchor pair itself: letter is the source letter,
                # digit is the anchor digit (not the grid digit at
                # a shuffled position, which differs for controls).
                yield "".join(PAIRS[p][0] + str(d) for p, d in ordered)
            else:
                yield "".join(take_at(p + offset, unit)
                              for p, _d in ordered)


def family_extracts(family):
    anchors = anchors_for(family)
    letter = SOURCE_LETTER.get(family, "O")
    lanes = (
        ("A_direct", lane_a_direct(anchors, letter)),
        ("B_fixed_offsets", lane_b_fixed_offsets(anchors)),
        ("C_digit_offsets", lane_c_digit_offsets(anchors)),
        ("D_index_pools", lane_d_index_pools(anchors)),
        ("E_sorted_anchors", lane_e_sorted_anchors(anchors)),
    )
    expected = {"A_direct": 14, "B_fixed_offsets": 312,
                "C_digit_offsets": 84, "D_index_pools": 60,
                "E_sorted_anchors": 16}
    for name, gen in lanes:
        count = 0
        for extract in gen:
            count += 1
            yield name, extract
        assert count == expected[name], "lane extract count"


def tile_to(s, length):
    assert s, "tile input nonempty"
    return (s * (length // len(s) + 1))[:length]


def mask_frame(shaped):
    frame = tile_to(shaped, 6) + "9vw04" + tile_to(shaped, 20) \
        + "9vw04"
    assert len(frame) == 36, "mask frame length"
    return frame


def family_runner(family):
    def run(h, fam):
        assert fam == family, "family binding"
        anchors = anchors_for(family)
        print("family={} anchors={} first_pos={} gaps_distinct={}"
              .format(family, len(anchors), anchors[0][0],
                      len(set(gaps_of(anchors)))))
        extracts = 0
        shaped_count = 0
        encoding_offers = 0
        literal_evals = 0
        literal_failed = 0
        literal_ok = 0
        for _lane, extract in family_extracts(family):
            extracts += 1
            for mirror in ("M0", "M1"):
                shaped = extract if mirror == "M0" else extract[::-1]
                shaped_count += 1
                h.check_string(shaped, family, lanes=("sha256",))
                h.check_string(mask_frame(shaped), family,
                               lanes=("sha256",))
                h.check_string(shaped, family, lanes=("sha256d",))
                encoding_offers += 3
                if len(shaped) in (51, 52):
                    literal_evals += 1
                    if harness.literal_wif_scalar(shaped) is None:
                        literal_failed += 1
                    else:
                        literal_ok += 1
                        h.check_string(shaped, family, lanes=("wif",))
        assert extracts == EXTRACTS_PER_SOURCE, "extract count"
        assert shaped_count == 2 * EXTRACTS_PER_SOURCE, "shaped count"
        assert encoding_offers == ENCODING_OFFERS_PER_SOURCE, \
            "encoding offer count"
        assert literal_failed + literal_ok == literal_evals, \
            "literal gate accounting"
        print("family={} extracts={} shaped={} encoding_offers={} "
              "literal_evals={} literal_failed={} literal_ok={}"
              .format(family, extracts, shaped_count, encoding_offers,
                      literal_evals, literal_failed, literal_ok))

    return run


def main():
    total_encoding = ENCODING_OFFERS_PER_SOURCE * len(FAMILIES)
    offer_bound = total_encoding + 2 * EXTRACTS_PER_SOURCE \
        * len(FAMILIES)
    assert total_encoding == 14580, "total encoding offers"
    assert offer_bound == 19440 and offer_bound < 20000, \
        "offer bound under cap"
    print("seat164 grey-only: sources={} extracts_per_source={} "
          "encoding_offers={} offer_bound={} cap=20000"
          .format(len(FAMILIES), EXTRACTS_PER_SOURCE,
                  total_encoding, offer_bound))
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            family_runner(name), name))
        for name in FAMILIES)
    return harness.Harness(cap=20000).run(families)


if __name__ == "__main__":
    sys.exit(main())
