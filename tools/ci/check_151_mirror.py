"""Seat 151, batch 16, Round 2: mirrored grid readings as pool/order.

Pre-registration: agents/ROSTER2.md batch 16, agent 151. Mirror
readings are pair-level flips of the 21x25 pair grid (pair structure
preserved; char-level row-string reversal, which would put digits
before letters, is excluded and belongs to seats 153/154):
  rows_rev  row order reversed, within-row pair order unchanged
            (mirror across the horizontal axis)
  cols_rev  within-row pair order reversed, row order unchanged
            (mirror across the vertical axis; seat 092's ROWMIRROR)
  both180   both flips (180-degree rotation; flat pair list reversed)
Identity reading is excluded: cursor-advance over identity pools is
batches 11-12, identity next-matching scan is seats 074/121/123.

Exact variant grid (fixed before any run):
  Reading    rows_rev, cols_rev, both180                     (3)
  Map order  listed: source digits in original reading order
             traversal: source digits re-read in the mirrored
             reading's order (the map as seen in the mirror)  (2)
  Semantics  cursor-advance (ROSTER2 batches 11-12 canonical):
               pool letters (525) or pairs (525 x 2 chars),
               base 0 or 1; cursor starts at pool index 0, for
               each of the 20 digit values advance by value+base
               modulo 525 and take the pool element.
               Extracts: 20 chars (letters) / 40 chars (pairs).
             scan-next-matching (batch 13 / seat 121 canonical):
               continuous forward scan in the mirrored reading
               order, pointer starts at pair 0, wraps modulo 525,
               moves past each match, digit sequence cycles.
               Take letter at 20 and 52 picks (20/52 chars) or
               take pair at 20 and 26 picks (40/52 chars).
  Transform  T1 identity; T2 lowercase; T3 lowercase + 0->o;
             T4 O->0 first, then swapcase (ROSTER2 canonical). (4)
  Mirror     M0 shaped as-is; M1 shaped reversed.             (2)
  Encoding   E1 sha256(shaped); E2 sha256(mask-frame: first 6 of
             shaped + '9vw04' + first 20 of shaped + '9vw04',
             36 chars); E3 sha256(sha256(shaped)).            (3)
  Literal    WIF lane only where shaped is 52 chars (no 51-char
             extract exists in this grid) and passes the harness
             Base58/shape/checksum gate; gate failures counted,
             not oracle-checked.
Excluded axes, deliberately: digit-stream pool / digit take (cannot
carry token letters, transforms degenerate), pair granularity and
sorted map order (author stressed which characters and in what
order; the 20 listed digits are the map), restart-per-anchor scan
(seats 074/122 partition), scan lengths other than the natural
20-pick and the literal-52 continuation, transposes/diagonals
(seat 153 dihedral partition).

Controls, identical pipeline, counts separate, never merged:
  control_M / control_G / control_N: that letter's 20 pair digits,
  listed or traversal order exactly as the real grey source.
  control_shuffled: random.Random(20261211).shuffle of the
  corresponding grey sequence (listed grey for listed, traversal
  grey for traversal), seed per ROSTER2 batches 11-12 convention.

Overlap exclusions (audited against prior scripts, counted as
excluded_overlap, never offered):
  X1 both180 scan, take letter, map listed (any source) or map
     traversal (real/M/G/N only, where traversal digits are exactly
     the reversed listed digits): this is seat 122's continuous-
     backward scan (CB, and CB-RD for the traversal case), which
     offered E1/E3 at 20/52 picks and E2 at 20 picks under
     T1/T2/T4 x M0/M1 plus the 52-char literal gate. T3 strings
     equal T2 strings on letter extracts, and E2 at 52 picks M0
     repeats the E2-at-20 M0 frame, so those scalars are excluded
     too. Only E2 at 52 picks M1 is new and offered.
     Shuffled traversal is NOT seat 122's reversed shuffled
     sequence (shuffle of reversed grey != reverse of shuffled
     grey), so shuffled traversal is offered in full.
  X2 real only, cols_rev scan, take letter, map listed: seat 092's
     per-row-mirror traversal offered, at 20 picks, E1/E3 of the
     T1/M0, T2/M0 and T1/M1 strings (T3/M0 equals T2/M0), and at
     52 picks E1 of the same strings plus the T1/M0 literal gate.
     Those exact offers are excluded; everything else (controls,
     traversal map, pair take, E2, remaining transforms) is new.
     Seat 092's frame36 lane used its own 24 leading-six sources,
     not first-6-of-extract, so E2 here is not excluded; a
     coincidental head match would make that one scalar a repeat,
     which the counts cannot distinguish.
  X3 both180 scan, take pair, map listed, real/M/G/N only: seat
     074's continuous-backward pair take at lengths 40/52 is this
     cell's 20/26 picks under T1/M0/E1 plus the 52-char literal
     gate. Those offers are excluded.
Seat 129's mirror starts (backward scan from mirrored anchor
positions) are a different traversal/start/direction and do not
overlap any cell here. Cursor-advance over a mirrored pool has no
prior coverage (batches 11-12 reversed extracts, never pools).

Accounting: per family 48 extracts (3 readings x 2 map orders x
(4 cursor + 4 scan)), 384 shaped strings, 1,152 encoding offers
and 96 literal gate evaluations before exclusions. After X1-X3:
encoding offers real 1,050, control_M/G/N 1,062 each,
control_shuffled 1,108; total 5,344. Literal gate evaluations
real 78, control_M/G/N 79 each, control_shuffled 88; total 403,
of which only gate passes become offers. Total offers therefore
<= 5,747, under the hard cap of 20,000 oracle checks
(real+controls), harness-enforced; truncated must be 0 by
arithmetic (checked <= offers < cap). Known in-run degeneracies,
counted by the harness as duplicates, not signal: T3 == T2 on
letter extracts; E2/M0 frame depends only on the first 20 chars,
so 52-char continuations repeat the 20-pick frame per transform.

CI-only (workspace law: no local runs). Output is counts/hits
only; candidate strings, scalars and keys are never printed.
Exit code is harness.run(...): 0 = exhausted, hits 0; 2 = hit
(bare "HIT", reproduced privately from the deterministic order:
family real, control_M, control_G, control_N, control_shuffled;
within a family reading rows_rev, cols_rev, both180 x map order
listed, traversal x cursor (pool letters, pairs x base 0, 1) then
scan (take letter picks 20, 52; take pair picks 20, 26) x
transform T1-T4 x mirror M0/M1 x encoding E1-E3, then the
literal-WIF gate at 52 chars; excluded combos skipped).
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

READINGS = ("rows_rev", "cols_rev", "both180")
MAP_ORDERS = ("listed", "traversal")
POOLS = ("letters", "pairs")
BASES = (0, 1)
SCAN_TAKES = (("letter", (20, 52)), ("pair", (20, 26)))
TRANSFORMS = ("T1", "T2", "T3", "T4")
MIRRORS = ("M0", "M1")
ENCODINGS = ("E1", "E2", "E3")

# (encoding offers, literal gate evaluations) after X1-X3 exclusions.
EXPECTED = {
    "real": (1050, 78),
    "control_M": (1062, 79),
    "control_G": (1062, 79),
    "control_N": (1062, 79),
    "control_shuffled": (1108, 88),
}
SOURCE_LETTER = {
    "real": "O",
    "control_M": "M",
    "control_G": "G",
    "control_N": "N",
}


def load_pair_grid():
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), \
        "grid shape"
    grid = []
    for row in rows:
        pair_row = []
        for i in range(0, 50, 2):
            letter, digit = row[i], row[i + 1]
            assert letter.isalpha() and digit.isdigit(), "pair shape"
            pair_row.append((letter, int(digit)))
        assert len(pair_row) == 25, "pair row length"
        grid.append(pair_row)
    return grid


GRID = load_pair_grid()
PAIRS = [pair for pair_row in GRID for pair in pair_row]
assert len(PAIRS) == 525, "pair count"
assert all(PAIRS[i][0] == CYCLE[i % 26] for i in range(525)), \
    "letter cycle"


def reading_pairs(name):
    """The 525 pairs in one mirrored reading order."""
    if name == "rows_rev":
        pairs = [GRID[20 - r][c] for r in range(21) for c in range(25)]
    elif name == "cols_rev":
        pairs = [GRID[r][24 - c] for r in range(21) for c in range(25)]
    elif name == "both180":
        pairs = [GRID[20 - r][24 - c]
                 for r in range(21) for c in range(25)]
    else:
        raise ValueError("unknown reading")  # name is ours, safe
    assert len(pairs) == 525, "reading length"
    assert sorted(pairs) == sorted(PAIRS), "reading is a permutation"
    return pairs


READING_PAIRS = {name: reading_pairs(name) for name in READINGS}
# Structural facts the overlap exclusions X1/X3 rest on.
assert READING_PAIRS["both180"] == PAIRS[::-1], "both180 is flat reverse"


def digits_in_order(pairs, letter):
    digits = [digit for ltr, digit in pairs if ltr == letter]
    assert len(digits) == 20, "digit count"
    return digits


def source_digits(family, reading, map_order):
    """The 20 map digits for one family/reading/map-order cell."""
    if family == "control_shuffled":
        base = source_digits("real", reading, map_order)
        shuffled = list(base)
        random.Random(SHUFFLE_SEED).shuffle(shuffled)
        assert sorted(shuffled) == sorted(base), "shuffled permutation"
        return shuffled
    letter = SOURCE_LETTER[family]
    if map_order == "listed":
        return digits_in_order(PAIRS, letter)
    return digits_in_order(READING_PAIRS[reading], letter)


# both180 traversal digits are the reversed listed digits (X1 basis),
# for every letter source; shuffled is exempt by construction.
for _family in SOURCE_LETTER:
    assert source_digits(_family, "both180", "traversal") == \
        source_digits(_family, "both180", "listed")[::-1], \
        "both180 traversal digits"
assert "".join(str(d) for d in
               source_digits("real", "rows_rev", "listed")) == \
    GREY_DIGITS, "grey digits"


def cursor_extract(pairs, values, pool, base):
    """Cursor-advance over the mirrored pool (batches 11-12 rule)."""
    if pool == "letters":
        elements = [letter for letter, _digit in pairs]
    else:
        elements = [letter + str(digit) for letter, digit in pairs]
    assert len(elements) == 525, "pool size"
    cursor = 0
    out = []
    for v in values:
        cursor = (cursor + v + base) % 525
        out.append(elements[cursor])
    return "".join(out)


def scan_extract(pairs, values, take, picks):
    """Continuous forward next-matching scan in the reading order."""
    out = []
    ptr = 0
    for k in range(picks):
        d = values[k % len(values)]
        for step in range(525):
            idx = (ptr + step) % 525
            if pairs[idx][1] == d:
                break
        else:
            raise AssertionError("digit absent from grid")
        letter, digit = pairs[idx]
        out.append(letter if take == "letter"
                   else letter + str(digit))
        ptr = (idx + 1) % 525
    return "".join(out)


def transform(s, name):
    if name == "T1":
        return s
    if name == "T2":
        return s.lower()
    if name == "T3":
        return s.lower().replace("0", "o")
    if name == "T4":
        return s.replace("O", "0").swapcase()
    raise ValueError("unknown transform")  # name is ours, safe


def mask_frame(shaped):
    """36 chars: first6 + '9vw04' + first20 + '9vw04'."""
    assert len(shaped) >= 20, "frame input length"
    frame = shaped[:6] + "9vw04" + shaped[:20] + "9vw04"
    assert len(frame) == 36, "mask frame length"
    return frame


def check_encoding(h, family, shaped, encoding):
    if encoding == "E1":
        h.check_string(shaped, family, lanes=("sha256",))
    elif encoding == "E2":
        h.check_string(mask_frame(shaped), family, lanes=("sha256",))
    elif encoding == "E3":
        h.check_string(shaped, family, lanes=("sha256d",))
    else:
        raise ValueError("unknown encoding")  # name is ours, safe


def is_excluded(family, reading, map_order, semantics, take, picks,
                tname, mirror, lane):
    """True iff this exact offer was already run by seats 074/092/122.

    lane is an encoding name or "LITERAL". See X1-X3 in the module
    docstring; take/picks are None for cursor extracts, which are
    never excluded.
    """
    if semantics != "scan":
        return False
    # X1: both180 letter scan == seat 122 continuous-backward.
    if reading == "both180" and take == "letter" and (
            map_order == "listed"
            or (map_order == "traversal"
                and family != "control_shuffled")):
        return not (lane == "E2" and picks == 52 and mirror == "M1")
    # X2: seat 092 per-row-mirror letter scan, real/listed only.
    if family == "real" and reading == "cols_rev" \
            and map_order == "listed" and take == "letter":
        shaped_cell = (tname, mirror) in (
            ("T1", "M0"), ("T2", "M0"), ("T3", "M0"), ("T1", "M1"))
        if lane == "LITERAL":
            return (tname, mirror) == ("T1", "M0")
        if picks == 20:
            return shaped_cell and lane in ("E1", "E3")
        return shaped_cell and lane == "E1"
    # X3: both180 pair scan, listed, == seat 074 cont-back pair take.
    if family != "control_shuffled" and reading == "both180" \
            and map_order == "listed" and take == "pair":
        if lane == "LITERAL":
            return (tname, mirror) == ("T1", "M0")
        return (tname, mirror) == ("T1", "M0") and lane == "E1"
    return False


def family_extracts(family):
    """All 48 extracts for a family, in deterministic order.

    Yields (reading, map_order, semantics, take, picks, extract);
    take/picks are None for cursor extracts.
    """
    for reading in READINGS:
        pairs = READING_PAIRS[reading]
        for map_order in MAP_ORDERS:
            values = source_digits(family, reading, map_order)
            assert len(values) == 20, "value count"
            for pool in POOLS:
                for base in BASES:
                    extract = cursor_extract(pairs, values, pool, base)
                    assert len(extract) == \
                        (20 if pool == "letters" else 40), \
                        "cursor extract length"
                    yield (reading, map_order, "cursor", None, None,
                           extract)
            for take, pick_counts in SCAN_TAKES:
                for picks in pick_counts:
                    extract = scan_extract(pairs, values, take, picks)
                    assert len(extract) == \
                        (picks if take == "letter" else 2 * picks), \
                        "scan extract length"
                    yield (reading, map_order, "scan", take, picks,
                           extract)


def family_runner(family):
    """Callable(harness) running the full grid for one source."""

    def run(h, fam):
        assert fam == family, "family binding"
        extracts = 0
        shaped_count = 0
        encoding_offers = 0
        excluded_encoding = 0
        literal_gate_evals = 0
        excluded_literal = 0
        literal_gate_failed = 0
        literal_gate_passed = 0
        for reading, map_order, semantics, take, picks, extract \
                in family_extracts(family):
            extracts += 1
            for tname in TRANSFORMS:
                shaped0 = transform(extract, tname)
                for mirror in MIRRORS:
                    shaped = shaped0 if mirror == "M0" \
                        else shaped0[::-1]
                    shaped_count += 1
                    for encoding in ENCODINGS:
                        if is_excluded(family, reading, map_order,
                                       semantics, take, picks,
                                       tname, mirror, encoding):
                            excluded_encoding += 1
                            continue
                        encoding_offers += 1
                        check_encoding(h, family, shaped, encoding)
                    if len(shaped) == 52:
                        if is_excluded(family, reading, map_order,
                                       semantics, take, picks,
                                       tname, mirror, "LITERAL"):
                            excluded_literal += 1
                        else:
                            literal_gate_evals += 1
                            if harness.literal_wif_scalar(shaped) \
                                    is None:
                                literal_gate_failed += 1
                            else:
                                literal_gate_passed += 1
                                h.check_string(shaped, family,
                                               lanes=("wif",))
        assert extracts == 48, "extract count"
        assert shaped_count == 384, "shaped count"
        assert (encoding_offers, literal_gate_evals) == \
            EXPECTED[family], "offer accounting"
        assert encoding_offers + excluded_encoding == 1152, \
            "encoding accounting"
        assert literal_gate_evals + excluded_literal == 96, \
            "literal accounting"
        assert literal_gate_failed + literal_gate_passed == \
            literal_gate_evals, "literal gate accounting"
        print("family={} extracts={} shaped={} encoding_offers={} "
              "excluded_encoding={} literal_gate_evals={} "
              "excluded_literal={} literal_gate_failed={} "
              "literal_gate_passed={}".format(
                  family, extracts, shaped_count, encoding_offers,
                  excluded_encoding, literal_gate_evals,
                  excluded_literal, literal_gate_failed,
                  literal_gate_passed))

    return run


def main():
    assert sum(v[0] for v in EXPECTED.values()) == 5344, \
        "total encoding offers"
    assert sum(v[1] for v in EXPECTED.values()) == 403, \
        "total literal gate evaluations"
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            family_runner(name), name))
        for name in EXPECTED)
    return harness.Harness(cap=20000).run(families)


if __name__ == "__main__":
    sys.exit(main())
