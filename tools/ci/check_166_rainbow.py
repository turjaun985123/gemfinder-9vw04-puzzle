"""Seat 166, batch 17, Round 2: rainbow table as lookup/index table.

Roster line (agents/ROSTER2.md, batch 17): "Rainbow table as lookup
of grey digits in grid (index table reading)". The rainbow-table
hint is read literally as a TABLE: the grid is an indexable array
and each grey digit is a key/index into it. No hash, no reduction
function on extracts (seat 161 partition), no cursor state, no
scan state: every pick is a direct table lookup determined by the
digit, its position i (0..19), its anchor, or the next digit.

Pre-registered coordinate systems (exact; bases and wrap stated).
Grid: 21 rows x 25 pair-cols (50 char-cols), pair (letter, digit).
Source: 20 digits d[0..19] with 20 anchors (the source letter's
pair positions, reading order; anchor row/col per pick i).
next(i) = d[(i+1) mod 20]. All families make exactly 20 picks.

Pair-target systems (30; each yields letter-20, pair-40, digit-20):
  Single index, positional second axis:
    row_d_col_i        GRID[d][i]              row base0, col = i
    row_d1_col_i       GRID[(d-1) mod 21][i]   row base1, 0 wraps
    col_d_row_i        GRID[i][d]              col base0, row = i
    col_d1_row_i       GRID[i][(d-1) mod 25]   col base1, 0 wraps
  Single index, anchor second axis:
    row_d_col_anchor   GRID[d][anchor_col]
    row_d1_col_anchor  GRID[(d-1) mod 21][anchor_col]
    col_d_row_anchor   GRID[anchor_row][d]
    col_d1_row_anchor  GRID[anchor_row][(d-1) mod 25]
  Sliding digit-pair coordinates (20 cyclic coords, NOT seat 128's
  10 non-overlapping chunks; a = d[i], b = next(i)):
    coord_slide_ab     GRID[a][b]
    coord_slide_ba     GRID[b][a]     (transpose-table reading)
    coord_slide_ab1    GRID[(a-1) mod 21][(b-1) mod 25]
    coord_slide_ba1    GRID[(b-1) mod 21][(a-1) mod 25]
  Digit-th occurrence tables. OccD[x] = pairs with digit x in
  reading order; OccL[L] = pairs with letter L in reading order;
  prev(i) = count of d[j] == d[i] for j < i:
    occ_digit_by_i         OccD[d][i mod len]
    occ_digit_by_next      OccD[d][next mod len]
    occ_digit_by_d0        OccD[d][d]            (0-based d-th)
    occ_digit_by_d1        OccD[d][(d-1) mod len] (1-based d-th,
                                                  0 wraps to last)
    occ_digit_by_prev      OccD[d][prev mod len]
    occ_digit_by_prev1     OccD[d][(prev+1) mod len]
    occ_digit_last_by_i    OccD[d][-1-(i mod len)]  (from table end)
    occ_letter_alpha_by_i  OccL[chr(65+d)][i mod len]
    occ_letter_alpha_next  OccL[chr(65+d)][next mod len]
    occ_letter_cycle_by_i  OccL[CYCLE[d]][i mod len]
    occ_letter_cycle_next  OccL[CYCLE[d]][next mod len]
    occ_anchorletter_by_d  OccL[source_letter][d]
    first_occurrence_digit OccD[d][0]
    last_occurrence_digit  OccD[d][-1]
  Rainbow chain lookup (table keyed by digit; the looked-up pair's
  digit is the next key; final pair of the chain is the pick):
    chain_first_2 / chain_first_3   first-occurrence table, 2/3 hops
    chain_last_2  / chain_last_3    last-occurrence table, 2/3 hops
Char-target systems (6; each yields one 20-char extract; char table
21 rows x 50 char-cols):
    char_row_d_col_i   CHAR[d][i]
    char_col_d_row_i   CHAR[i][d]
    char_slide_ab      CHAR[a][b]
    char_slide_ba      CHAR[b][a]
    char_slide_ab1     CHAR[(a-1) mod 21][(b-1) mod 50]
    char_slide_ba1     CHAR[(b-1) mod 21][(a-1) mod 50]

Transposes (declared degenerate, asserted in code, never double-
offered): pair-table transpose T (25x21) row=d,col=i is GRID[i][d]
= col_d_row_i; T row=i,col=d is row_d_col_i; T coordinate (a,b)
is coord_slide_ba; char-table transpose swaps the char systems
likewise; occurrence-table transpose [k][d] is occ_digit_by_i at
k=i. A transpose therefore adds zero new extracts beyond the
swapped-axis systems above, which are offered once each.

Overlap declarations (spent cells excluded, not re-offered):
  * Cursor-advance (batches 11-12): cumulative cursor += v+base
    mod 525 over five pools. No system here has cumulative state;
    mechanism-disjoint. Coincidental extract equality with a spent
    cursor extract cannot be detected from counts and is not
    claimed either way; dedupe is within this run only.
  * Chunk-absolute (seat 128): 10 non-overlapping chunks as
    absolute pair index / (a,b) or (b,a) char or pair-col
    coordinate, base0/base1, divmod and mod-rescue forms, and
    offset-from-anchor. All excluded. Sliding coordinates differ:
    20 cyclic coords (even positions reuse chunk coordinate
    values, but the extract sequence and length differ).
  * Next-matching scan (seats 074/121-123): continuous/restart
    seek state. occ_digit_by_d0/d1 is the table form of agent
    130's ranked "take the d-th match" cell (restart-from-start
    occurrence count, no pointer carried between picks); it is
    offered here once and closes that cell under these lanes.
  * Whole-row / whole-column reads (row d or column d copied
    whole) excluded: no length closure at 20 picks without an
    invented truncation.

Axes per extract (batches 11-12 canonical, for comparability):
  Transform T1 identity; T2 lowercase; T3 lowercase + 0->o;
            T4 O->0 first, then swapcase.
  Mirror    M0 as-is; M1 reversed.
  Encoding  E1 sha256(shaped); E2 sha256(mask-frame first6 +
            '9vw04' + first20 + '9vw04', 36 chars; every extract
            is >= 20 chars, no tiling); E3 sha256(sha256(shaped)).
  Literal-WIF lane: no extract is 51/52 chars (20 or 40), so the
  lane never applies; gate evaluations 0 by construction.

Controls, identical pipeline, counts separate, never merged:
  control_M / control_G / control_N: that letter's 20 digits and
  its own 20 anchors. control_shuffled: random.Random(20261211)
  shuffle of the grey digits, keeping the grey (O) anchors and
  source letter (seat 128 convention), breaking digit-anchor
  pairing. Real source: grey O digits 10219675314392290314.

Accounting (asserted): per source 30 pair systems x 3 takes + 6
char systems = 96 extracts; x T1-T4 x M0/M1 = 768 shaped; x E1-E3
= 2,304 encoding offers. Five sources: 480 extracts, 11,520
offers, under the hard cap of 20,000 oracle checks (real +
controls), harness-enforced; truncated must be 0 by arithmetic
(checked <= offers < cap). Known in-run degeneracies, counted by
the harness as duplicates, not signal: T3 == T2 on letter-only
extracts; E2 depends only on the first 20 chars.

CI-only (workspace law: no local runs). Output is counts/hits
only; candidate strings, scalars and keys are never printed.
Exit code is harness.run(...): 0 = exhausted, hits 0; 2 = hit
(bare "HIT", reproduced privately from the deterministic order:
family real, control_M, control_G, control_N, control_shuffled;
within a family pair systems in the order listed above, each
letter/pair/digit take, then char systems in listed order; then
transform T1-T4 x mirror M0/M1 x encoding E1-E3).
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
CAP = 20000

TRANSFORMS = ("T1", "T2", "T3", "T4")
MIRRORS = ("M0", "M1")
ENCODINGS = ("E1", "E2", "E3")
SOURCE_LETTER = {
    "real": "O",
    "control_M": "M",
    "control_G": "G",
    "control_N": "N",
    "control_shuffled": "O",
}
EXPECTED_EXTRACTS = 96
EXPECTED_OFFERS = 2304


def load_grid():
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
    return rows, grid


CHAR_ROWS, GRID = load_grid()
PAIRS = [pair for pair_row in GRID for pair in pair_row]
assert len(PAIRS) == 525, "pair count"
assert all(PAIRS[i][0] == CYCLE[i % 26] for i in range(525)), \
    "letter cycle"

# Occurrence tables: digit-keyed and letter-keyed, reading order.
OCC_DIGIT = {x: [p for p in PAIRS if p[1] == x] for x in range(10)}
OCC_LETTER = {chr(65 + k): [p for p in PAIRS if p[0] == chr(65 + k)]
              for k in range(26)}
assert all(len(OCC_DIGIT[x]) > 9 for x in range(10)), \
    "digit occurrence table depth"
assert all(len(OCC_LETTER[chr(65 + k)]) >= 20 for k in range(26)), \
    "letter occurrence table depth"
FIRST_OCC = {x: OCC_DIGIT[x][0] for x in range(10)}
LAST_OCC = {x: OCC_DIGIT[x][-1] for x in range(10)}

# Transpose degeneracy, asserted once for the whole table:
# T[c][r] = GRID[r][c], so T[d][i] == GRID[i][d] (col_d_row_i) and
# T[i][d] == GRID[d][i] (row_d_col_i) for every digit d, pick i.
TRANSPOSE = [[GRID[r][c] for r in range(21)] for c in range(25)]
assert len(TRANSPOSE) == 25 and all(len(t) == 21 for t in TRANSPOSE)
for dgt in range(10):
    for i in range(20):
        assert TRANSPOSE[dgt][i] == GRID[i][dgt], "transpose swap A"
        assert TRANSPOSE[i][dgt] == GRID[dgt][i], "transpose swap B"


def source_data(family):
    """(digits, anchors) for one family; anchors are (row, col)."""
    letter = SOURCE_LETTER[family]
    anchors = [(idx // 25, idx % 25)
               for idx, pair in enumerate(PAIRS) if pair[0] == letter]
    assert len(anchors) == 20, "anchor count"
    digits = [PAIRS[r * 25 + c][1] for r, c in anchors]
    if family == "control_shuffled":
        digits = [int(ch) for ch in GREY_DIGITS]
        random.Random(SHUFFLE_SEED).shuffle(digits)
        assert sorted(digits) == sorted(int(c) for c in GREY_DIGITS), \
            "shuffled permutation"
    assert len(digits) == 20, "digit count"
    return digits, anchors


assert "".join(str(d) for d in source_data("real")[0]) == GREY_DIGITS, \
    "grey digits"


def chain_pick(table, start_digit, hops):
    pair = table[start_digit]
    for _ in range(hops - 1):
        pair = table[pair[1]]
    return pair


def pair_systems(family):
    """30 systems, each a list of 20 picked pairs, in fixed order."""
    digits, anchors = source_data(family)
    letter = SOURCE_LETTER[family]
    prev = [sum(1 for j in range(i) if digits[j] == digits[i])
            for i in range(20)]

    def picks(fn):
        out = [fn(i, digits[i], digits[(i + 1) % 20], anchors[i])
               for i in range(20)]
        assert len(out) == 20, "pick count"
        return out

    systems = [
        ("row_d_col_i",
         picks(lambda i, d, n, a: GRID[d][i])),
        ("row_d1_col_i",
         picks(lambda i, d, n, a: GRID[(d - 1) % 21][i])),
        ("col_d_row_i",
         picks(lambda i, d, n, a: GRID[i][d])),
        ("col_d1_row_i",
         picks(lambda i, d, n, a: GRID[i][(d - 1) % 25])),
        ("row_d_col_anchor",
         picks(lambda i, d, n, a: GRID[d][a[1]])),
        ("row_d1_col_anchor",
         picks(lambda i, d, n, a: GRID[(d - 1) % 21][a[1]])),
        ("col_d_row_anchor",
         picks(lambda i, d, n, a: GRID[a[0]][d])),
        ("col_d1_row_anchor",
         picks(lambda i, d, n, a: GRID[a[0]][(d - 1) % 25])),
        ("coord_slide_ab",
         picks(lambda i, d, n, a: GRID[d][n])),
        ("coord_slide_ba",
         picks(lambda i, d, n, a: GRID[n][d])),
        ("coord_slide_ab1",
         picks(lambda i, d, n, a: GRID[(d - 1) % 21][(n - 1) % 25])),
        ("coord_slide_ba1",
         picks(lambda i, d, n, a: GRID[(n - 1) % 21][(d - 1) % 25])),
        ("occ_digit_by_i",
         picks(lambda i, d, n, a:
               OCC_DIGIT[d][i % len(OCC_DIGIT[d])])),
        ("occ_digit_by_next",
         picks(lambda i, d, n, a:
               OCC_DIGIT[d][n % len(OCC_DIGIT[d])])),
        ("occ_digit_by_d0",
         picks(lambda i, d, n, a: OCC_DIGIT[d][d])),
        ("occ_digit_by_d1",
         picks(lambda i, d, n, a:
               OCC_DIGIT[d][(d - 1) % len(OCC_DIGIT[d])])),
        ("occ_digit_by_prev",
         picks(lambda i, d, n, a:
               OCC_DIGIT[d][prev[i] % len(OCC_DIGIT[d])])),
        ("occ_digit_by_prev1",
         picks(lambda i, d, n, a:
               OCC_DIGIT[d][(prev[i] + 1) % len(OCC_DIGIT[d])])),
        ("occ_digit_last_by_i",
         picks(lambda i, d, n, a:
               OCC_DIGIT[d][-1 - (i % len(OCC_DIGIT[d]))])),
        ("occ_letter_alpha_by_i",
         picks(lambda i, d, n, a:
               OCC_LETTER[chr(65 + d)][
                   i % len(OCC_LETTER[chr(65 + d)])])),
        ("occ_letter_alpha_next",
         picks(lambda i, d, n, a:
               OCC_LETTER[chr(65 + d)][
                   n % len(OCC_LETTER[chr(65 + d)])])),
        ("occ_letter_cycle_by_i",
         picks(lambda i, d, n, a:
               OCC_LETTER[CYCLE[d]][i % len(OCC_LETTER[CYCLE[d]])])),
        ("occ_letter_cycle_next",
         picks(lambda i, d, n, a:
               OCC_LETTER[CYCLE[d]][n % len(OCC_LETTER[CYCLE[d]])])),
        ("occ_anchorletter_by_d",
         picks(lambda i, d, n, a: OCC_LETTER[letter][d])),
        ("first_occurrence_digit",
         picks(lambda i, d, n, a: FIRST_OCC[d])),
        ("last_occurrence_digit",
         picks(lambda i, d, n, a: LAST_OCC[d])),
        ("chain_first_2",
         picks(lambda i, d, n, a: chain_pick(FIRST_OCC, d, 2))),
        ("chain_first_3",
         picks(lambda i, d, n, a: chain_pick(FIRST_OCC, d, 3))),
        ("chain_last_2",
         picks(lambda i, d, n, a: chain_pick(LAST_OCC, d, 2))),
        ("chain_last_3",
         picks(lambda i, d, n, a: chain_pick(LAST_OCC, d, 3))),
    ]
    assert len(systems) == 30, "pair system count"
    return systems


def char_systems(family):
    """6 char-table systems, each a 20-char extract, fixed order."""
    digits, _anchors = source_data(family)

    def picks(fn):
        out = "".join(fn(i, digits[i], digits[(i + 1) % 20])
                      for i in range(20))
        assert len(out) == 20, "char pick count"
        return out

    systems = [
        ("char_row_d_col_i",
         picks(lambda i, d, n: CHAR_ROWS[d][i])),
        ("char_col_d_row_i",
         picks(lambda i, d, n: CHAR_ROWS[i][d])),
        ("char_slide_ab",
         picks(lambda i, d, n: CHAR_ROWS[d][n])),
        ("char_slide_ba",
         picks(lambda i, d, n: CHAR_ROWS[n][d])),
        ("char_slide_ab1",
         picks(lambda i, d, n: CHAR_ROWS[(d - 1) % 21][(n - 1) % 50])),
        ("char_slide_ba1",
         picks(lambda i, d, n: CHAR_ROWS[(n - 1) % 21][(d - 1) % 50])),
    ]
    assert len(systems) == 6, "char system count"
    return systems


def family_extracts(family):
    """96 extracts in deterministic order (name, extract)."""
    for name, picked in pair_systems(family):
        yield name + "_letter", "".join(p[0] for p in picked)
        yield name + "_pair", "".join(p[0] + str(p[1]) for p in picked)
        yield name + "_digit", "".join(str(p[1]) for p in picked)
    for name, extract in char_systems(family):
        yield name, extract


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


def family_runner(family):
    """Callable(harness) running the full lookup grid for a source."""

    def run(h, fam):
        assert fam == family, "family binding"
        extracts = 0
        shaped_count = 0
        encoding_offers = 0
        for _name, extract in family_extracts(family):
            assert len(extract) in (20, 40), "extract length"
            extracts += 1
            for tname in TRANSFORMS:
                shaped0 = transform(extract, tname)
                for mirror in MIRRORS:
                    shaped = shaped0 if mirror == "M0" \
                        else shaped0[::-1]
                    shaped_count += 1
                    for encoding in ENCODINGS:
                        encoding_offers += 1
                        check_encoding(h, family, shaped, encoding)
        assert extracts == EXPECTED_EXTRACTS, "extract count"
        assert shaped_count == EXPECTED_EXTRACTS * 8, "shaped count"
        assert encoding_offers == EXPECTED_OFFERS, "offer accounting"
        print("seat166_family={} extracts={} shaped={} "
              "encoding_offers={} literal_gate_evals=0".format(
                  family, extracts, shaped_count, encoding_offers))

    return run


def main():
    print("seat166 rainbow lookup-table: systems=36 extracts_per_"
          "source=96 sources=5 offers=11520 cap=20000 "
          "transpose_degenerate_systems=4")
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            family_runner(name), name))
        for name in ("real", "control_M", "control_G", "control_N",
                     "control_shuffled"))
    return harness.Harness(cap=CAP).run(families)


if __name__ == "__main__":
    sys.exit(main())
