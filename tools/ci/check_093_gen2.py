"""Seat 093 (batch-10, FINAL): candidate generator v2, runner-up.

Grid-extracted passphrase -> SHA256 brainwallet hybrids NOT in the
seat-071 list (agent-071.md / check_071_brainwallet.py, 1,343 rows,
852 unique, hits 0 in batch-08 CI). Construction is unchanged from
071: k = int.from_bytes(SHA256(UTF-8 passphrase), "big"), rejected
(not wrapped) if k == 0 or k >= N; hit iff the compressed pubkey
equals the target in tools/verify.py. What is new is only where the
passphrase comes from:

  skip_primary   every-Nth extraction, stride N in {20, 21, 25, 26}
                 (batch-03 strongest skip parameters), all offsets,
                 over 10 source streams (whole / letters / digits /
                 column-major / swapped-pairs / mirror-whole /
                 row-mirror / rows-reversed / pair units /
                 swapped-pair units).
  skip_alt       "skip N, then take" reading: stride N+1. Strides
                 21 and 26 already occur as primary strides, so only
                 the genuinely new strides {22, 27} are generated.
  mirror         dihedral (8) readings of the whole / letter /
                 digit / pair grids plus boustrophedon readings.
                 071 had identity, mirror-whole, reversed rows,
                 mirrored rows, column-major and its mirror; the
                 remaining rotations/reflections and the snake
                 readings are new, and any exact overlap with 071
                 is dropped by the exclusion set below.
  colour         colour-class streams as passphrases: per class
                 subset (default / blue {M,G} / lavender {N} /
                 grey {O} / all special / special pairs), the
                 letters, digits, pairs and swapped pairs of that
                 class, plus class-label code streams and full
                 colour-name streams, with bounded affixes.

Bounded variants only (see agent-093.md for the exact enumeration
and counts): case/mirror transforms and token affixes
("9vw04" in the four placements 071 used for phrases, here applied
to grid extractions, which 071 never affixed); colour streams also
get "rainbow" / "Brian" spaced affixes. Generated total is asserted
to be 15,656, under the 20,000 cap, before any checking.

Disjointness from 071 is enforced, not assumed: the exact 1,343
strings of check_071_brainwallet.build_groups() are loaded as an
exclusion set and any generated candidate equal to one of them is
dropped before hashing (counted as excluded_071). Candidates are
then deduplicated by exact UTF-8 bytes in family order.

Checking uses Jacobian arithmetic (x-match, then parity confirmed
through the verify.py oracle on an x-match only), self-tested
against the oracle before any candidate is trusted. This script
prints counts/hits only: never a candidate, digest, scalar or ID,
on any path, hit or not. A hit changes only the hits counts;
identification is an owner-only follow-up outside CI logs.

CI only: do not run locally (workspace law). Coordinator wires the
workflow; no workflow edit is made by this seat.
"""

import hashlib
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
ROOT = TOOLS.parent
sys.path.insert(0, str(TOOLS))

from verify import G, N, P, TARGET_PUB, pubkey_compressed  # noqa: E402

CAP = 20000
TOKEN = "9vw04"

# ------------------------------------------------------------- Jacobian
# Point (X, Y, Z); affine x = X/Z^2, y = Y/Z^3. Infinity is None.
# Addend is always the affine generator G (mixed addition; Z3 factor
# as fixed in seat 079 after its batch-08 self-test failure).


def jac_double(pt):
    if pt is None:
        return None
    x, y, z = pt
    if y == 0:
        return None
    a = x * x % P
    b = y * y % P
    c = b * b % P
    d = 2 * ((x + b) * (x + b) - a - c) % P          # 4*x*y^2
    e = 3 * a % P
    f = e * e % P
    x3 = (f - 2 * d) % P
    y3 = (e * (d - x3) - 8 * c) % P
    z3 = 2 * y * z % P
    return (x3, y3, z3)


def jac_add_g(pt):
    """Jacobian point + affine generator G."""
    if pt is None:
        return (G[0], G[1], 1)
    x, y, z = pt
    zz = z * z % P
    u2 = G[0] * zz % P
    s2 = G[1] * z % P * zz % P
    h = (u2 - x) % P
    r = 2 * (s2 - y) % P
    if h == 0:
        return jac_double(pt) if r == 0 else None
    hh = h * h % P
    i = 4 * hh % P
    j = h * i % P
    v = x * i % P
    x3 = (r * r - j - 2 * v) % P
    y3 = (r * (v - x3) - 2 * y * j) % P
    z3 = 2 * z * h % P
    return (x3, y3, z3)


def jac_mul_g(k):
    """k*G by MSB double-and-add (addend is affine G)."""
    pt = None
    for bit in bin(k)[2:]:
        pt = jac_double(pt)
        if bit == "1":
            pt = jac_add_g(pt)
    return pt


def jac_to_compressed(pt):
    """Affine conversion; used by the self-test only."""
    x, y, z = pt
    z_inv = pow(z, P - 2, P)
    affine_x = x * z_inv % P * z_inv % P
    affine_y = y * z_inv % P * z_inv % P * z_inv % P
    prefix = "03" if affine_y & 1 else "02"
    return prefix + format(affine_x, "064x")


TARGET_X = int(TARGET_PUB[2:], 16)


def x_matches(pt):
    if pt is None:
        return False
    x, _y, z = pt
    return x == TARGET_X * (z * z % P) % P


def is_hit(k):
    """x-match first (cheap); parity confirmed by the oracle."""
    return x_matches(jac_mul_g(k)) and pubkey_compressed(k) == TARGET_PUB


def self_test():
    # Tie the Jacobian code to the oracle before trusting any result:
    # full compressed pubkey (x and parity) for fixed small scalars,
    # incremental addition vs double-and-add, and one digest-derived
    # scalar through the same SHA256 -> k path candidates take.
    for k in (1, 2, 3, 5, 17, 100, 12345):
        assert jac_to_compressed(jac_mul_g(k)) == pubkey_compressed(k)
    pt = None
    for k in range(1, 51):
        pt = jac_add_g(pt)
        assert jac_to_compressed(pt) == pubkey_compressed(k)
    digest_k = int.from_bytes(
        hashlib.sha256(b"seat-093 self-test").digest(), "big")
    assert 1 <= digest_k < N
    assert jac_to_compressed(jac_mul_g(digest_k)) == \
        pubkey_compressed(digest_k)
    print("self_test=ok")


# ------------------------------------------------------------------ grid


def load_grid():
    text = (ROOT / "data" / "grid.txt").read_text(encoding="utf-8")
    rows = text.splitlines()
    if len(rows) != 21:
        raise SystemExit("grid shape mismatch: row count")
    for row in rows:
        if len(row) != 50:
            raise SystemExit("grid shape mismatch: row length")
        for index, char in enumerate(row):
            if index % 2 == 0 and not char.isalpha():
                raise SystemExit("grid shape mismatch: alternation")
            if index % 2 == 1 and not char.isdigit():
                raise SystemExit("grid shape mismatch: alternation")
    if not rows[0].startswith("T9"):
        raise SystemExit("grid shape mismatch: first row prefix")
    return rows


def pair_grid(rows):
    """21x25 grid of (letter, digit) pairs."""
    return [[(row[2 * j], row[2 * j + 1]) for j in range(25)]
            for row in rows]


# Colour is a pure function of the pair's letter (batch-01 agent-002,
# 525/525): M/G blue, N lavender, O grey, everything else default
# (white letter, pink digit). Class counts are asserted in main().

def colour_class(letter):
    if letter in "MG":
        return "blue"
    if letter == "N":
        return "lavender"
    if letter == "O":
        return "grey"
    return "default"


# ------------------------------------------------------------ transforms


def token_affixed(base):
    """The four token placements 071 used for phrases (G5/E4)."""
    return [
        TOKEN + " " + base,
        base + " " + TOKEN,
        TOKEN + base,
        base + TOKEN,
    ]


def skip_variants(base):
    """8 rows per skip extraction: identity / lower / mirror /
    mirror+lower unaffixed, plus identity with the 4 token affixes.
    Lower+affix and mirror+affix are deliberately out of bound."""
    mirror = base[::-1]
    return [base, base.lower(), mirror, mirror.lower()] \
        + token_affixed(base)


def mirror_variants(base):
    """10 rows per mirror reading: identity/lower x (unaffixed +
    4 token affixes). Mirror-of-reading is another dihedral reading
    already in the family, so no mirror transform here."""
    rows = []
    for form in (base, base.lower()):
        rows.append(form)
        rows.extend(token_affixed(form))
    return rows


def colour_variants(base):
    """18 rows per colour stream: identity/lower x (unaffixed +
    4 token affixes + spaced rainbow/Brian prefix and suffix).
    Reverse orderings are generated as bases, so no mirror here."""
    rows = []
    for form in (base, base.lower()):
        rows.append(form)
        rows.extend(token_affixed(form))
        rows.append("rainbow " + form)
        rows.append(form + " rainbow")
        rows.append("Brian " + form)
        rows.append(form + " Brian")
    return rows


# -------------------------------------------------------------- families


def skip_sources(rows):
    """10 source streams as unit lists (chars, or pair strings)."""
    whole = "".join(rows)
    columns = ["".join(row[j] for row in rows) for j in range(50)]
    pairs = [pair for row in pair_grid(rows) for pair in row]
    return [
        list(whole),                                   # whole
        [c for c in whole if c.isalpha()],             # letters
        [c for c in whole if c.isdigit()],             # digits
        list("".join(columns)),                        # column-major
        [unit for letter, digit in pairs
         for unit in (digit, letter)],                 # swapped pairs
        list(whole[::-1]),                             # mirror whole
        list("".join(row[::-1] for row in rows)),      # row-mirror
        list("".join(reversed(rows))),                 # rows reversed
        [letter + digit for letter, digit in pairs],   # pair units
        [digit + letter for letter, digit in pairs],   # swapped units
    ]


def skip_family(rows, strides):
    generated = []
    for source in skip_sources(rows):
        for stride in strides:
            for offset in range(stride):
                base = "".join(source[offset::stride])
                generated.extend(skip_variants(base))
    return generated


def dihedral(grid):
    """8 readings of a rectangular grid of strings, row-major:
    identity, flip-horizontal, flip-vertical, rotate-180, transpose,
    rotate-90, rotate-270, anti-transpose. Several coincide with
    071 E1 strings and are dropped by the exclusion set."""
    flipped_h = [list(reversed(row)) for row in grid]
    flipped_v = list(reversed(grid))
    rotated_180 = [list(reversed(row)) for row in reversed(grid)]
    transposed = [list(column) for column in zip(*grid)]
    readings = [
        grid,
        flipped_h,
        flipped_v,
        rotated_180,
        transposed,
        [list(reversed(row)) for row in reversed(transposed)],
        list(reversed(transposed)),
        [list(reversed(row)) for row in transposed],
    ]
    return ["".join(unit for row in reading for unit in row)
            for reading in readings]


def boustrophedon(grid):
    """4 snake readings: rows L->R first, rows R->L first, columns
    top-down first, columns bottom-up first."""
    rows_lr = []
    rows_rl = []
    for index, row in enumerate(grid):
        forward = list(row)
        backward = list(reversed(row))
        rows_lr.extend(forward if index % 2 == 0 else backward)
        rows_rl.extend(backward if index % 2 == 0 else forward)
    columns = [list(column) for column in zip(*grid)]
    cols_td = []
    cols_bu = []
    for index, column in enumerate(columns):
        forward = list(column)
        backward = list(reversed(column))
        cols_td.extend(forward if index % 2 == 0 else backward)
        cols_bu.extend(backward if index % 2 == 0 else forward)
    return ["".join(units)
            for units in (rows_lr, rows_rl, cols_td, cols_bu)]


def mirror_family(rows):
    pairs = pair_grid(rows)
    grids = [
        [list(row) for row in rows],                            # whole
        [[letter for letter, _digit in row] for row in pairs],  # letters
        [[digit for _letter, digit in row] for row in pairs],   # digits
    ]
    pair_grids = [
        [[letter + digit for letter, digit in row] for row in pairs],
        [[digit + letter for letter, digit in row] for row in pairs],
    ]
    bases = []
    for grid in grids:
        bases.extend(dihedral(grid))            # 3 grids x 8 = 24
    for grid in pair_grids:
        bases.extend(dihedral(grid))            # 2 grids x 8 = 16
    for grid in grids + pair_grids[:1]:
        bases.extend(boustrophedon(grid))       # 4 grids x 4 = 16
    generated = []
    for base in bases:                          # 56 bases x 10
        generated.extend(mirror_variants(base))
    return generated


def colour_family(rows):
    pairs = pair_grid(rows)
    # Pair orderings: row-major, its reverse, column-major, its
    # reverse. Column-major pairs are read down the 25 pair columns.
    row_major = [pair for row in pairs for pair in row]
    col_major = [pairs[i][j] for j in range(25) for i in range(21)]
    orderings = [row_major, row_major[::-1],
                 col_major, col_major[::-1]]

    subsets = [
        {"default"},
        {"blue"},
        {"lavender"},
        {"grey"},
        {"blue", "lavender", "grey"},          # all special
        {"blue", "lavender"},
        {"blue", "grey"},
        {"lavender", "grey"},
    ]
    complements = [
        {"default", "lavender", "grey"},        # not blue
        {"default", "blue", "grey"},            # not lavender
        {"default", "blue", "lavender"},        # not grey
    ]

    def class_streams(class_sets):
        streams = []
        for class_set in class_sets:
            for ordering in orderings:
                chosen = [(letter, digit) for letter, digit in ordering
                          if colour_class(letter) in class_set]
                streams.append("".join(l for l, _d in chosen))
                streams.append("".join(d for _l, d in chosen))
                streams.append("".join(l + d for l, d in chosen))
                streams.append("".join(d + l for l, d in chosen))
        return streams

    bases = []
    bases.extend(class_streams(subsets))        # 8 x 4 x 4 = 128
    bases.extend(class_streams(complements))    # 3 x 4 x 4 = 48

    # Class-label code streams over all 525 pairs, three alphabets:
    # pair class D/B/L/G, letter colour W/B/L/G, digit colour
    # P/B/L/G (default pair = white letter + pink digit).
    label_maps = [
        {"default": "D", "blue": "B", "lavender": "L", "grey": "G"},
        {"default": "W", "blue": "B", "lavender": "L", "grey": "G"},
        {"default": "P", "blue": "B", "lavender": "L", "grey": "G"},
    ]
    for label_map in label_maps:
        for ordering in orderings:              # 3 x 4 = 12
            bases.append("".join(
                label_map[colour_class(letter)]
                for letter, _digit in ordering))
    for label_map in label_maps:
        for ordering in orderings:              # special only, 3 x 4
            bases.append("".join(
                label_map[colour_class(letter)]
                for letter, _digit in ordering
                if colour_class(letter) != "default"))

    # Full colour-name streams (525 names), letter colours and digit
    # colours, three separators, row-major and reversed only.
    letter_names = {"default": "white", "blue": "blue",
                    "lavender": "lavender", "grey": "grey"}
    digit_names = {"default": "pink", "blue": "blue",
                   "lavender": "lavender", "grey": "grey"}
    for names in (letter_names, digit_names):
        for separator in ("", "-", " "):
            for ordering in (row_major, row_major[::-1]):
                bases.append(separator.join(    # 2 x 3 x 2 = 12
                    names[colour_class(letter)]
                    for letter, _digit in ordering))

    generated = []
    for base in bases:                          # 212 bases x 18
        generated.extend(colour_variants(base))
    return generated


# ------------------------------------------------------------- exclusion


def exclusion_set():
    """Exact seat-071 candidate strings (1,343 generated rows).
    Importing the module only defines its generator; nothing is
    hashed or checked by the import."""
    spec = importlib.util.spec_from_file_location(
        "check_071_brainwallet", HERE / "check_071_brainwallet.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    excluded = set()
    generated = 0
    for _label, rows, _expected in module.build_groups():
        generated += len(rows)
        for candidate in rows:
            excluded.add(candidate.encode("utf-8"))
    if generated != 1343:
        raise SystemExit("exclusion count mismatch: seat 071 rows")
    return excluded


# ---------------------------------------------------------------- driver

# (label, builder, expected generated count)
# skip_primary: 10 sources x (20+21+25+26) offsets x 8 variants
# skip_alt:     10 sources x (22+27) offsets x 8 variants
# mirror:       56 bases x 10 variants
# colour:       212 bases x 18 variants
EXPECTED = [
    ("skip_primary", 7360),
    ("skip_alt", 3920),
    ("mirror", 560),
    ("colour", 3816),
]


def build_families(rows):
    return [
        ("skip_primary", skip_family(rows, (20, 21, 25, 26))),
        ("skip_alt", skip_family(rows, (22, 27))),
        ("mirror", mirror_family(rows)),
        ("colour", colour_family(rows)),
    ]


def main():
    self_test()
    rows = load_grid()

    # Colour census guard (agent-002): if the transcription or the
    # colour rule were wrong, these counts would move.
    counts = {"default": 0, "blue": 0, "lavender": 0, "grey": 0}
    for row in pair_grid(rows):
        for letter, _digit in row:
            counts[colour_class(letter)] += 1
    if counts != {"default": 445, "blue": 40,
                  "lavender": 20, "grey": 20}:
        raise SystemExit("colour census mismatch")

    families = build_families(rows)
    generated_total = 0
    for (label, generated), (expected_label, expected) in \
            zip(families, EXPECTED):
        if label != expected_label or len(generated) != expected:
            raise SystemExit("generated count mismatch: " + label)
        generated_total += len(generated)
    if generated_total != 15656 or generated_total > CAP:
        raise SystemExit("generated count mismatch: total")

    excluded = exclusion_set()
    seen = set()
    totals = {"generated": 0, "excluded_071": 0, "duplicates": 0,
              "unique": 0, "invalid": 0, "hits": 0}

    for label, generated in families:
        stats = {"generated": len(generated), "excluded_071": 0,
                 "duplicates": 0, "unique": 0, "invalid": 0,
                 "hits": 0}
        for candidate in generated:
            encoded = candidate.encode("utf-8")
            if encoded in excluded:
                stats["excluded_071"] += 1
                continue
            if encoded in seen:
                stats["duplicates"] += 1
                continue
            seen.add(encoded)
            stats["unique"] += 1
            scalar = int.from_bytes(
                hashlib.sha256(encoded).digest(), "big")
            if scalar == 0 or scalar >= N:
                stats["invalid"] += 1
                continue
            if is_hit(scalar):
                stats["hits"] += 1
        for key in totals:
            totals[key] += stats[key]
        # Counts only; no candidate material on any path.
        print(label
              + " generated=" + str(stats["generated"])
              + " excluded_071=" + str(stats["excluded_071"])
              + " duplicates=" + str(stats["duplicates"])
              + " unique=" + str(stats["unique"])
              + " invalid=" + str(stats["invalid"])
              + " hits=" + str(stats["hits"]))

    print("total"
          + " generated=" + str(totals["generated"])
          + " excluded_071=" + str(totals["excluded_071"])
          + " duplicates=" + str(totals["duplicates"])
          + " unique=" + str(totals["unique"])
          + " invalid=" + str(totals["invalid"])
          + " hits=" + str(totals["hits"]))
    print("cap=" + str(CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
