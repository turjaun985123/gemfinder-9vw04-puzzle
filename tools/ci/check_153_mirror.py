#!/usr/bin/env python3
"""Seat 153, batch 16, Round 2: dihedral D4 readings of the grid.

Pre-registration: agents/ROSTER2.md batch 16, agent 153; full spec in
experiments/batch-16/agent-153.md. Grey-map hint 2026-12-11 (grey
numbers are a map: which characters, in what order) + mirror hint
2025-01-04. Programme state at writing: 150/200, hits 0, NOT SOLVED.

GEOMETRY (verified from data/grid.txt by assertion below, in CI):
  char-grid: 21 rows x 50 chars = 1,050 cells.
  pair-grid: 21 rows x 25 pairs = 525 cells (pair = letter+digit,
             the colour unit; letters follow the 26-cycle
             TUVWYZROBMJKHLXQNPACDEFGIS in reading order).
D4 is the symmetry group of a square; this grid is a non-square
rectangle, so rot90/rot270 and both transposes are NOT symmetries of
the rectangle -- they are bijections onto the transposed rectangle.
No padding, no cropping: every transform preserves all 525 pairs /
1,050 chars. Dimensions after transform:
  identity, rot180, flipH, flipV:  pair 21x25, char 21x50 (unchanged)
  rot90, rot270, transpose, anti:  pair 25x21, char 50x21 (swapped)
Reading order is row-major over the transformed grid in all cases.
Equivalently (pair-grid): transpose = original columns top-down,
left-to-right; rot90 CW = columns bottom-up, left-to-right;
rot270 CW = columns top-down, right-to-left; anti-transpose =
columns bottom-up, right-to-left.

Pair-grid vs char-grid are different operations, not two spellings:
  * Pair-grid transforms move whole pairs; letter-digit adjacency
    and orientation inside a pair always survive.
  * Char-grid transforms move single chars. flipH/rot180 reverse
    within-pair order (digit before letter). Transposes/rotations
    break pair adjacency entirely: transformed rows are original
    columns, which are all-letter (even columns) or all-digit (odd
    columns), so rows alternate all-letter / all-digit.

OVERLAP DECLARATION (seat 151 territory, dedupe by declaration):
  identity  = batches 11-13 baseline reading order.
  flipV     = row-order reversed          (seat 151)
  flipH     = column-order reversed       (seat 151; exact at pair
              level; char-level flipH also reverses within pairs,
              so char flipH is not the same stream as pair flipH)
  rot180    = both reversed               (seat 151; same char-level
              caveat as flipH)
These four are run for completeness and as an internal comparison,
in families suffixed _overlap, and must NOT be counted as new
transform coverage; cross-seat candidate duplication against seat
151 cannot be deduped inside this script, so the coordinator must
not double-count _overlap offers. The novel transforms are rot90,
rot270, transpose, anti-transpose (families suffixed _novel).
Exact duplicate scalars within this script (e.g. char-scan identity
extract equals pair-scan identity extract) are deduped by the
harness and reported as duplicates, never as new checks.

EXTRACTIONS (fixed before any run; per source, per transform):
  Pair-grid, pool = transformed pair list in reading order:
    cursor over letters, digit values, base 0 and 1   (20 chars)
    cursor over letters, chunk values, base 0 and 1   (10 chars)
    cursor over pairs,   digit values, base 0 and 1   (40 chars)
    cursor over pairs,   chunk values, base 0 and 1   (20 chars)
    next-matching scan (pair digit = sought digit, continuous
      forward, wrap, pointer past match), take letter (20 chars)
    same scan picks, take pair                        (40 chars)
  Char-grid, pool = transformed char stream in reading order:
    cursor over chars, digit values, base 0 and 1     (20 chars)
    cursor over chars, chunk values, base 0 and 1     (10 chars)
    next-matching scan (char = sought digit char, continuous
      forward, wrap), take preceding char (wrapping at stream
      start), pointer past match                      (20 chars)
  Cursor semantics are the batches 11-12 canonical ones: cursor
  starts at pool index 0; per value v, cursor += v + base (mod pool
  length); take element at cursor. Digit values = the 20 source
  digits in order; chunk values = 10 two-digit chunks of that
  sequence. Scan uses the 20 digits once, in order (no cycling to
  longer lengths; natural length only). Extracts are used as-is:
  no T2-T4 case transforms, no reversal of the extract (seat 152
  territory). No literal-WIF lane: extracts are 10/20/40 chars,
  never 51/52.

ENCODINGS (canonical E1-E3):
  E1 sha256(extract); E2 sha256(mask-frame: first 6 of extract
  tiled + '9vw04' + extract tiled/truncated to 20 + '9vw04');
  E3 sha256(sha256(extract)).

SOURCES (identical pipeline, counts separate, never merged):
  real = grey O digits 10219675314392290314 (asserted against grid);
  control_M / control_G / control_N = that letter's pair digits in
  original reading order; control_shuffled = grey digits shuffled
  with random.Random(20261211) (batches 11-12 convention). Source
  digit sequences are always taken from the ORIGINAL grid; only the
  pool/order is transformed.

EXPECTED OFFERS: 15 extracts x 8 transforms x 3 encodings = 360 per
source (180 _novel + 180 _overlap); 5 sources = 1,800 offers total.
Hard cap 20,000 oracle checks (real+controls), harness-enforced;
truncated must be 0 -- if CI reports truncated > 0 the seat is
invalid as pre-registered, not silently re-capped.

CI-only (workspace law: no local runs). Output is counts/hits only;
candidate strings, scalars and keys are never printed. Exit code is
harness.run(...): 0 = exhausted, hits 0; 2 = hit (bare "HIT",
reproduced privately from the deterministic order: families real,
control_M, control_G, control_N, control_shuffled, each _novel then
_overlap; within a family transforms in canonical order filtered to
the family, then methods in METHODS order, then E1, E2, E3).
On a hit: stop, report that a hit exists without any key material.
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
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
SHUFFLE_SEED = 20261211
CAP = 20000

# Canonical transform order. Novel = dimension-swapping transforms;
# overlap = identity + seat-151 row/column/both reversals.
TRANSFORMS = ("identity", "rot90", "rot180", "rot270",
              "flipH", "flipV", "transpose", "anti")
NOVEL = ("rot90", "rot270", "transpose", "anti")
OVERLAP = ("identity", "rot180", "flipH", "flipV")

# (method name, expected extract length), in generation order.
METHODS = (
    ("pair_cursor_letter_digit_b0", 20),
    ("pair_cursor_letter_digit_b1", 20),
    ("pair_cursor_letter_chunk_b0", 10),
    ("pair_cursor_letter_chunk_b1", 10),
    ("pair_cursor_pair_digit_b0", 40),
    ("pair_cursor_pair_digit_b1", 40),
    ("pair_cursor_pair_chunk_b0", 20),
    ("pair_cursor_pair_chunk_b1", 20),
    ("pair_scan_letter", 20),
    ("pair_scan_pair", 40),
    ("char_cursor_digit_b0", 20),
    ("char_cursor_digit_b1", 20),
    ("char_cursor_chunk_b0", 10),
    ("char_cursor_chunk_b1", 10),
    ("char_scan_preceding", 20),
)


def load_grid():
    """Return (char_rows, pair_rows) with shape/cycle assertions."""
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21, "char-grid row count"
    assert all(len(r) == 50 for r in rows), "char-grid row width"
    pair_rows = []
    flat_letters = []
    for row in rows:
        pairs = []
        for i in range(0, 50, 2):
            letter, digit = row[i], row[i + 1]
            assert letter.isalpha() and letter.isupper(), "pair letter"
            assert digit.isdigit(), "pair digit"
            pairs.append((letter, int(digit)))
            flat_letters.append(letter)
        assert len(pairs) == 25, "pairs per row"
        pair_rows.append(pairs)
    assert sum(len(r) for r in pair_rows) == 525, "pair count"
    for idx, letter in enumerate(flat_letters):
        assert letter == CYCLE[idx % 26], "letter cycle order"
    char_rows = [list(r) for r in rows]
    return char_rows, pair_rows


def transform(matrix, name):
    """D4 transform of a rectangular matrix; returns a new matrix.

    Cell (r, c) of an R x C matrix maps to:
      identity (r, c)            rot90     (c, R-1-r)
      rot180   (R-1-r, C-1-c)    rot270    (C-1-c, r)
      flipH    (r, C-1-c)        flipV     (R-1-r, c)
      transpose (c, r)           anti      (C-1-c, R-1-r)
    Dimension-swapping transforms return C x R.
    """
    rows = len(matrix)
    cols = len(matrix[0])
    if name in ("identity", "rot180", "flipH", "flipV"):
        out_rows, out_cols = rows, cols
    elif name in ("rot90", "rot270", "transpose", "anti"):
        out_rows, out_cols = cols, rows
    else:
        raise ValueError("unknown transform")  # name is ours, safe
    out = [[None] * out_cols for _ in range(out_rows)]
    for r in range(rows):
        for c in range(cols):
            if name == "identity":
                nr, nc = r, c
            elif name == "rot90":
                nr, nc = c, rows - 1 - r
            elif name == "rot180":
                nr, nc = rows - 1 - r, cols - 1 - c
            elif name == "rot270":
                nr, nc = cols - 1 - c, r
            elif name == "flipH":
                nr, nc = r, cols - 1 - c
            elif name == "flipV":
                nr, nc = rows - 1 - r, c
            elif name == "transpose":
                nr, nc = c, r
            else:  # anti
                nr, nc = cols - 1 - c, rows - 1 - r
            assert out[nr][nc] is None, "transform not bijective"
            out[nr][nc] = matrix[r][c]
    assert all(cell is not None for row in out for cell in row), \
        "transform left a hole"
    return out


def flatten(matrix):
    return [cell for row in matrix for cell in row]


def self_test_geometry(char_rows, pair_rows):
    """Dimension table + group identities, counts/verdict only."""
    for name in TRANSFORMS:
        p = transform(pair_rows, name)
        ch = transform(char_rows, name)
        if name in NOVEL:
            assert (len(p), len(p[0])) == (25, 21), "pair swapped dims"
            assert (len(ch), len(ch[0])) == (50, 21), "char swapped dims"
        else:
            assert (len(p), len(p[0])) == (21, 25), "pair kept dims"
            assert (len(ch), len(ch[0])) == (21, 50), "char kept dims"
        assert len(flatten(p)) == 525, "pair cell count preserved"
        assert len(flatten(ch)) == 1050, "char cell count preserved"
    # Group identities on the pair matrix (equality of matrices).
    m = pair_rows
    for _ in range(4):
        m = transform(m, "rot90")
    assert m == pair_rows, "rot90^4 = identity"
    assert transform(transform(pair_rows, "transpose"),
                     "transpose") == pair_rows, "transpose^2 = identity"
    assert transform(transform(pair_rows, "anti"),
                     "anti") == pair_rows, "anti^2 = identity"
    assert transform(transform(pair_rows, "flipH"),
                     "flipH") == pair_rows, "flipH^2 = identity"
    assert transform(transform(pair_rows, "flipV"),
                     "flipV") == pair_rows, "flipV^2 = identity"
    assert transform(transform(pair_rows, "flipH"), "flipV") == \
        transform(pair_rows, "rot180"), "rot180 = flipH then flipV"
    assert transform(pair_rows, "rot270") == \
        transform(transform(transform(pair_rows, "rot90"), "rot90"),
                  "rot90"), "rot270 = rot90^3"
    print("geometry=self_test_ok pair_grid=21x25 char_grid=21x50 "
          "swapped_pair=25x21 swapped_char=50x21 transforms=8 "
          "novel=4 overlap=4")


def digits_for(pair_rows, letter):
    digits = [d for row in pair_rows for (ltr, d) in row if ltr == letter]
    assert len(digits) == 20, "source digit count"
    return digits


def chunks_of(digits):
    assert len(digits) == 20, "chunk source length"
    return [digits[i] * 10 + digits[i + 1] for i in range(0, 20, 2)]


def cursor_extract(pool, values, base):
    """Canonical cursor: advance by v+base mod pool, take element.

    Pool elements are strings (1 char for letters/chars, 2 for pairs).
    """
    cursor = 0
    out = []
    for v in values:
        cursor = (cursor + v + base) % len(pool)
        out.append(pool[cursor])
    return "".join(out)


def scan_pair_picks(pairs, digits):
    """Next-matching scan over transformed pair list; returns picks."""
    picks = []
    ptr = 0
    for d in digits:
        for step in range(len(pairs)):
            idx = (ptr + step) % len(pairs)
            if pairs[idx][1] == d:
                break
        else:
            raise AssertionError("digit absent from pair pool")
        picks.append(pairs[idx])
        ptr = (idx + 1) % len(pairs)
    assert len(picks) == 20, "scan pick count"
    return picks


def scan_char_preceding(chars, digits):
    """Next-matching digit char in stream; take preceding char."""
    out = []
    ptr = 0
    for d in digits:
        target = str(d)
        for step in range(len(chars)):
            idx = (ptr + step) % len(chars)
            if chars[idx] == target:
                break
        else:
            raise AssertionError("digit absent from char pool")
        out.append(chars[(idx - 1) % len(chars)])
        ptr = (idx + 1) % len(chars)
    assert len(out) == 20, "char scan length"
    return "".join(out)


def extracts_for(pair_rows, char_rows, digits):
    """All extracts for one source: {(transform, method): extract}."""
    chunk_values = chunks_of(digits)
    result = {}
    for name in TRANSFORMS:
        pairs = flatten(transform(pair_rows, name))
        chars = flatten(transform(char_rows, name))
        letters = [ltr for (ltr, _d) in pairs]
        pair_strs = [ltr + str(d) for (ltr, d) in pairs]
        picks = scan_pair_picks(pairs, digits)
        made = {
            "pair_cursor_letter_digit_b0":
                cursor_extract(letters, digits, 0),
            "pair_cursor_letter_digit_b1":
                cursor_extract(letters, digits, 1),
            "pair_cursor_letter_chunk_b0":
                cursor_extract(letters, chunk_values, 0),
            "pair_cursor_letter_chunk_b1":
                cursor_extract(letters, chunk_values, 1),
            "pair_cursor_pair_digit_b0":
                cursor_extract(pair_strs, digits, 0),
            "pair_cursor_pair_digit_b1":
                cursor_extract(pair_strs, digits, 1),
            "pair_cursor_pair_chunk_b0":
                cursor_extract(pair_strs, chunk_values, 0),
            "pair_cursor_pair_chunk_b1":
                cursor_extract(pair_strs, chunk_values, 1),
            "pair_scan_letter": "".join(ltr for (ltr, _d) in picks),
            "pair_scan_pair":
                "".join(ltr + str(d) for (ltr, d) in picks),
            "char_cursor_digit_b0":
                cursor_extract(chars, digits, 0),
            "char_cursor_digit_b1":
                cursor_extract(chars, digits, 1),
            "char_cursor_chunk_b0":
                cursor_extract(chars, chunk_values, 0),
            "char_cursor_chunk_b1":
                cursor_extract(chars, chunk_values, 1),
            "char_scan_preceding": scan_char_preceding(chars, digits),
        }
        for method, want_len in METHODS:
            extract = made[method]
            assert len(extract) == want_len, "extract length"
            result[(name, method)] = extract
    assert len(result) == 8 * len(METHODS), "extract census"
    return result


def tile_to(s, length):
    reps = (length + len(s) - 1) // len(s)
    return (s * reps)[:length]


def mask_frame(extract):
    frame = tile_to(extract, 6) + "9vw04" + tile_to(extract, 20) \
        + "9vw04"
    assert len(frame) == 36, "mask frame length"
    return frame


def check_extract(h, family, extract):
    """E1, E2, E3 in that order."""
    h.check_string(extract, family, lanes=("sha256",))
    h.check_string(mask_frame(extract), family, lanes=("sha256",))
    h.check_string(extract, family, lanes=("sha256d",))


def family_runner(extracts, transform_names):
    def run(h, family):
        offers = 0
        for name in TRANSFORMS:
            if name not in transform_names:
                continue
            for method, _want_len in METHODS:
                check_extract(h, family, extracts[(name, method)])
                offers += 3
        assert offers == 180, "family offer count"
        print("family={} encoding_offers={}".format(family, offers))
    return run


def main():
    char_rows, pair_rows = load_grid()
    self_test_geometry(char_rows, pair_rows)

    grey = digits_for(pair_rows, "O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"
    shuffled = list(grey)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey), "shuffled permutation"

    sources = OrderedDict([
        ("real", grey),
        ("control_M", digits_for(pair_rows, "M")),
        ("control_G", digits_for(pair_rows, "G")),
        ("control_N", digits_for(pair_rows, "N")),
        ("control_shuffled", shuffled),
    ])

    families = OrderedDict()
    total_offers = 0
    for source_name, digits in sources.items():
        extracts = extracts_for(pair_rows, char_rows, digits)
        distinct = len(set(extracts.values()))
        print("source={} extracts={} distinct_extracts={} "
              "duplicate_extracts={}".format(
                  source_name, len(extracts), distinct,
                  len(extracts) - distinct))
        for suffix, names in (("novel", NOVEL), ("overlap", OVERLAP)):
            family = "{}_{}".format(source_name, suffix)
            runner = family_runner(extracts, names)
            families[family] = (lambda r, fam: lambda h: r(h, fam))(
                runner, family)
            total_offers += 180
    assert total_offers == 1800, "total offer count"
    assert total_offers <= CAP, "pre-registered cap"
    print("pre_registered_offers={} cap={}".format(total_offers, CAP))
    return harness.Harness(cap=CAP).run(families)


if __name__ == "__main__":
    sys.exit(main())
