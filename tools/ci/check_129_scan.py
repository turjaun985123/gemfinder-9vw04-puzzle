"""Seat 129, batch 13, Round 2: scan starting points.

Question: holding the scan rule fixed, does WHERE the continuous
scan starts matter? Agent 074 tested continuous forward from pair 0,
continuous backward from the last pair, and restart-per-anchor
(each pick re-seeking from its own anchor). This seat instead runs
ONE continuous scan per start configuration, varying only the start:

  A anchor starts   each of the source letter's 20 anchors as start,
                    digit sequence rotated to that anchor or fixed
                    from digit 0, start pair included or excluded
                    (20 x 2 x 2 = 80 configs, forward)
  B token starts    each V pair and each W pair (uppercase repair of
                    token 9vw04's v/w; grid has no lowercase), the
                    mask token slots as flat pair indices 6 and 31,
                    and the first pair carrying digit 9, 0, 4
                    (21 + 21 + 2 + 3 = 47 configs, forward, fixed
                    digit sequence, start included)
  C mirror starts   flat mirror (524 - anchor), row mirror and
                    column mirror of each anchor, scanned backward
                    (3 x 20 = 60 configs, fixed digit sequence,
                    start included)
  ref               pair 0 forward and pair 524 backward, the two
                    074 continuous starts, as reference anchors
                    (2 configs; deliberate overlap with 074)

Total 189 start configs per source. Scan variants (pointer = pair
index where the scan currently sits; all movement wraps mod 525;
digit sequence cycles):

  S1 next-matching, take letter: advance to the next pair whose
     digit equals the next sequence digit, take its letter, pointer
     moves one step past it.
  S2 next-matching, take pair: as S1, take letter+digit (pair chars
     in grid order even when scanning backward).
  S3 skip-d: move d steps from pointer, take that pair's letter,
     pointer moves one step past it (d = 0 takes the pointer pair).
  S4 skip-(d+1): move d+1 steps, take letter (skip d, take next).

Each config x variant generates one 52-char extract; lengths 20, 36
and 52 are its nested prefixes. Encodings: E1 sha256(extract) at
every length; E2 sha256(mask-frame) at length 20 only (head6 tiled
+ '9vw04' + extract tiled/truncated to 20 + '9vw04' = 36 chars);
literal-WIF lane gated at length 52 (gate failures counted and
printed, never oracle-checked). No transforms and no E3 in this
seat: the axis under test is the start point, and 074/121 cover
the canonical-start encodings.

Controls, identical pipeline, counts reported separately:
control_M / control_G / control_N (that letter's anchors and digit
sequence; token starts unchanged, mirror starts derived from that
letter's anchors) and control_shuffled (O anchors, grey digits
shuffled with random.Random(20261211)).

Accounting per source: 189 configs x 4 variants = 756 extracts;
offers = 756 x (3 lengths E1 + 1 E2) = 3,024; x 5 sources =
15,120 encoding offers, plus 756 literal-WIF gate attempts per
source. Hard cap 20,000 oracle checks (real + controls),
harness-enforced; truncated must be 0. Many starts are expected to
collapse to identical extracts (a next-matching scan only sees the
pointer's position relative to the next sought digit); the script
prints a unique-extract census per family/class/variant (counts
only) so that collapse is measured, and harness duplicates count
the redundant offers.

CI-only (workspace law: no local runs). Output is counts/hits only;
candidate strings, scalars and keys are never printed. Exit code
is harness.run(...): 0 = exhausted, hits 0; 2 = hit (bare "HIT",
reproduced privately from the deterministic generation order:
family real, control_M, control_G, control_N, control_shuffled;
within a family start class A, B, C, ref in config order as built
below, variant S1-S4, length 20/36/52, E1 then E2/literal gate).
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
NPAIRS = 525
LENGTHS = (20, 36, 52)
VARIANTS = ("S1", "S2", "S3", "S4")
CLASSES = ("A", "B", "C", "ref")


def load_pairs():
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), \
        "grid shape"
    pairs = []
    for row in rows:
        for i in range(0, 50, 2):
            letter, digit = row[i], row[i + 1]
            assert letter.isalpha() and digit.isdigit(), "pair shape"
            pairs.append((letter, int(digit)))
    assert len(pairs) == NPAIRS, "pair count"
    return pairs


PAIRS = load_pairs()
LETTERS = [letter for letter, _digit in PAIRS]
DIGITS = [digit for _letter, digit in PAIRS]
assert set(DIGITS) == set(range(10)), "every digit occurs in grid"


def anchors_for(letter):
    anchors = [i for i, ltr in enumerate(LETTERS) if ltr == letter]
    return anchors


def digits_for(letter):
    digits = [DIGITS[i] for i in anchors_for(letter)]
    assert len(digits) == 20, "digit count"
    return digits


# Token starts are grid positions, identical for every source.
V_ANCHORS = anchors_for("V")
W_ANCHORS = anchors_for("W")
assert len(V_ANCHORS) == 21 and len(W_ANCHORS) == 21, "token anchors"
FIRST_DIGIT_POS = [next(i for i, d in enumerate(DIGITS) if d == t)
                   for t in (9, 0, 4)]
TOKEN_STARTS = V_ANCHORS + W_ANCHORS + [6, 31] + FIRST_DIGIT_POS
assert len(TOKEN_STARTS) == 47, "token start count"


def mirror_positions(anchor):
    row, col = divmod(anchor, 25)
    return (NPAIRS - 1 - anchor,          # flat mirror
            row * 25 + (24 - col),        # row mirror
            (20 - row) * 25 + col)        # column mirror


def build_configs(letter, digits):
    """189 (class, pointer, direction, digit-sequence) start configs."""
    anchors = anchors_for(letter)
    assert len(anchors) == 20, "anchor count"
    assert len(digits) == 20, "digit count"
    configs = []
    # A: each anchor, rotated/fixed sequence, included/excluded.
    for k, anchor in enumerate(anchors):
        rotated = digits[k:] + digits[:k]
        for seq in (rotated, digits):
            for exclusive in (False, True):
                configs.append(("A", anchor + (1 if exclusive else 0),
                                1, seq))
    # B: token positions, forward, fixed sequence, included.
    for pos in TOKEN_STARTS:
        configs.append(("B", pos, 1, digits))
    # C: mirror of each anchor, backward, fixed sequence, included.
    for anchor in anchors:
        for pos in mirror_positions(anchor):
            configs.append(("C", pos, -1, digits))
    # ref: the two 074 continuous starts.
    configs.append(("ref", 0, 1, digits))
    configs.append(("ref", NPAIRS - 1, -1, digits))
    assert len(configs) == 189, "config count"
    return configs


def extract52(pointer, direction, seq, variant):
    """One continuous scan from the start; 52 chars, wrap mod 525."""
    out = []
    p = pointer % NPAIRS
    i = 0
    while len(out) < 52:
        d = seq[i % len(seq)]
        i += 1
        if variant in ("S1", "S2"):
            while DIGITS[p] != d:
                p = (p + direction) % NPAIRS
        elif variant == "S3":
            p = (p + direction * d) % NPAIRS
        elif variant == "S4":
            p = (p + direction * (d + 1)) % NPAIRS
        else:
            raise ValueError("unknown variant")  # name is ours, safe
        if variant == "S2":
            out.append(LETTERS[p] + str(DIGITS[p]))
        else:
            out.append(LETTERS[p])
        p = (p + direction) % NPAIRS
    return "".join(out)[:52]


def tile_to(s, length):
    reps = (length + len(s) - 1) // len(s)
    return (s * reps)[:length]


def mask_frame(extract):
    """36 chars: head6 + '9vw04' + middle20 + '9vw04'."""
    frame = tile_to(extract, 6) + "9vw04" + tile_to(extract, 20) \
        + "9vw04"
    assert len(frame) == 36, "mask frame length"
    return frame


def family_runner(letter, digits):
    """Callable(harness) running all 189 configs x 4 variants."""
    configs = build_configs(letter, digits)

    def run(h, family):
        unique = dict(((cls, var), set())
                      for cls in CLASSES for var in VARIANTS)
        generated = dict(((cls, var), 0)
                         for cls in CLASSES for var in VARIANTS)
        literal_gate_failed = 0
        offers = 0
        for cls, pointer, direction, seq in configs:
            for variant in VARIANTS:
                extract = extract52(pointer, direction, seq, variant)
                assert len(extract) == 52, "extract length"
                unique[(cls, variant)].add(extract)
                generated[(cls, variant)] += 1
                for length in LENGTHS:
                    shaped = extract[:length]
                    h.check_string(shaped, family, lanes=("sha256",))
                    offers += 1
                    if length == 20:
                        h.check_string(mask_frame(shaped), family,
                                       lanes=("sha256",))
                        offers += 1
                    if length == 52:
                        scalar = harness.literal_wif_scalar(shaped)
                        if scalar is None:
                            literal_gate_failed += 1
                        else:
                            h.check_scalar(scalar, family)
        assert offers == 3024, "offer count"
        for cls in CLASSES:
            for variant in VARIANTS:
                print("family={} class={} variant={} generated={} "
                      "unique52={}".format(
                          family, cls, variant,
                          generated[(cls, variant)],
                          len(unique[(cls, variant)])))
        print("family={} literal_gate_failed={}".format(
            family, literal_gate_failed))

    return run


def main():
    grey = digits_for("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"
    assert anchors_for("O") == [7 + 26 * k for k in range(20)], \
        "O anchor positions"

    shuffled = list(grey)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey), "shuffled is a permutation"

    sources = OrderedDict([
        ("real", ("O", grey)),
        ("control_M", ("M", digits_for("M"))),
        ("control_G", ("G", digits_for("G"))),
        ("control_N", ("N", digits_for("N"))),
        ("control_shuffled", ("O", shuffled)),
    ])
    runners = {name: family_runner(letter, digits)
               for name, (letter, digits) in sources.items()}

    # harness.run passes only the harness to each callable; bind the
    # family name per source, preserving insertion (generation) order.
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            runners[name], name))
        for name in sources)

    return harness.Harness(cap=20000).run(families)


if __name__ == "__main__":
    sys.exit(main())
