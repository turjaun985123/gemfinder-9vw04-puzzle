"""Seat 245 (batch 25): colour-assignment simulation.

Question: why are M/G pairs blue, N pairs lavender, O pairs grey
(PUZZLE.md), with the other 22 letters default (white letter / pink
digit)?  Hypotheses tested as assignment-generating families, scored
against the observed labelled partition {blue:{G,M}, lavender:{N},
grey:{O}, default:rest} and against agent 239's two-block letter
cycle (alphabetical block ACDEFGISTUVWYZ, scrambled block
ROBMJKHLXQNP):

  * selection families: which 4 letters are special at all
    (intervals / interval3+extra / arithmetic progressions / modular
    residue sets in six orders; keypad groups; keyboard rows, columns,
    hands, fingers; Base58 / bech32 / rainbow-initial / WIF-class sets);
  * colour-given-the-set families: a categorical feature of the letter
    (alphabet/cycle/keyboard/Base58 position mod m, keypad digit,
    keyboard geometry, Scrabble, Morse/NATO length, Base58/bech32
    membership, primality, vowel) whose values partition the special
    four as {{G,M},{N},{O}};
  * full rainbow/modular colourings: consecutive residues
    blue,lavender,grey (either direction) at every period, in four
    orders -- a cyclic rainbow colouring of all 26 letters;
  * simulations: uniform random partitions of sizes 22/2/1/1 (null),
    interval3+isolated-extra selection with alphabet-mod-3 colouring,
    keypad-group+extra selection with random colouring, and
    3-from-scrambled-block + 1-from-alphabetical-block selection with
    random colouring.

No oracle candidate is constructed; there is no key material here.
Printed output is family names and integer counts only (feature names
are public letter properties).  Hard cap: at most 20000 generated
assignments in total, asserted.  Pure stdlib.
Not run locally (workspace law: CI is the judge).
"""
import math
import os
import random
import sys
from collections import OrderedDict

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
CAP = 20000

BLUE = frozenset("GM")
LAV = frozenset("N")
GREY = frozenset("O")
SPECIAL = BLUE | LAV | GREY
ALPHA_BLOCK = frozenset("ACDEFGISTUVWYZ")      # agent 239, 14 letters
SCRAMBLED_BLOCK = frozenset("ROBMJKHLXQNP")    # agent 239, 12 letters

TOTAL = [0]


def bump(n=1):
    TOTAL[0] += n
    assert TOTAL[0] <= CAP, "cap exceeded"


def complete(partial):
    rest = [c for c in ALPHA if c not in partial]
    return partial + "".join(rest)


ORDERS = OrderedDict([
    ("alpha", ALPHA),
    ("cycle", CYCLE),
    ("qwerty", "QWERTYUIOPASDFGHJKLZXCVBNM"),
    ("base58_upper_completed", "ABCDEFGHJKLMNPQRSTUVWXYZIO"),
    ("bech32_completed", complete("QPZRYXGFTVDWSJNKHCEMUAL")),
    ("frequency", "ETAOINSHRDLUCMFWYPVBGKQJXZ"),
])
for _name, _order in ORDERS.items():
    assert sorted(_order) == list(ALPHA), _name


def run3_linear(special):
    """True if the set contains 3 alphabet-consecutive letters."""
    pos = set(ord(c) - 64 for c in special)  # 1..26
    return any(s in pos and s + 1 in pos and s + 2 in pos
               for s in range(1, 25))


def score_selection_family(name, selections):
    """selections: iterable of frozensets, deduped inside the family."""
    seen = set()
    exact = 0
    overlap_ge3 = 0
    max_overlap = 0
    block_ge3 = 0
    run3 = 0
    for sel in selections:
        if sel in seen:
            continue
        seen.add(sel)
        bump()
        ov = len(sel & SPECIAL)
        if sel == SPECIAL:
            exact += 1
        if ov >= 3:
            overlap_ge3 += 1
        if ov > max_overlap:
            max_overlap = ov
        if len(sel & SCRAMBLED_BLOCK) >= 3:
            block_ge3 += 1
        if run3_linear(sel):
            run3 += 1
    print("family={} kind=selection generated={} exact_set={} "
          "overlap_ge3={} max_overlap={} scrambled_ge3={} "
          "contains_run3={}".format(name, len(seen), exact,
                                    overlap_ge3, max_overlap,
                                    block_ge3, run3))


def interval_sets(order, length):
    for s in range(26):
        yield frozenset(order[(s + i) % 26] for i in range(length))


def interval3_extra_sets(order):
    for s in range(26):
        base = [order[(s + i) % 26] for i in range(3)]
        for extra in ALPHA:
            if extra not in base:
                yield frozenset(base + [extra])


def ap4_sets(order):
    for s in range(26):
        for step in range(1, 26):
            sel = frozenset(order[(s + step * i) % 26]
                            for i in range(4))
            if len(sel) == 4:
                yield sel


def mod_sets(order):
    for m in range(3, 14):
        for r in range(m):
            yield frozenset(c for i, c in enumerate(order)
                            if i % m == r)


# --- categorical selection sets ---------------------------------------

KEYPAD_GROUPS = ["ABC", "DEF", "GHI", "JKL", "MNO", "PQRS", "TUV",
                 "WXYZ"]
QWERTY_ROWS = ["QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"]
LEFT_HAND = frozenset("QWERTASDFGZXCVB")
FINGERS = {}
for _finger, _letters in enumerate(
        ["QAZ", "WSX", "EDC", "RFVTGB", "YUHJNM", "IK", "OL", "P"]):
    for _c in _letters:
        FINGERS[_c] = _finger
BASE58_UPPER = frozenset("ABCDEFGHJKLMNPQRSTUVWXYZ")
BECH32_LETTERS = frozenset("QPZRYXGFTVDWSJNKHCEMUAL")


def categorical_selection_sets():
    for group in KEYPAD_GROUPS:
        for extra in ALPHA:
            if extra not in group:
                yield frozenset(group + extra)
    for group in KEYPAD_GROUPS:
        yield frozenset(group)
    for row in QWERTY_ROWS:
        yield frozenset(row)
    for col in range(10):
        yield frozenset(row[col] for row in QWERTY_ROWS
                        if col < len(row))
    yield LEFT_HAND
    yield frozenset(ALPHA) - LEFT_HAND
    for finger in range(8):
        yield frozenset(c for c in ALPHA if FINGERS[c] == finger)
    yield frozenset("IO")                       # Base58-excluded upper
    yield BASE58_UPPER                          # Base58-included upper
    yield frozenset(ALPHA) - BECH32_LETTERS     # bech32-excluded
    yield BECH32_LETTERS
    yield frozenset("ROYGBIV")                  # rainbow initials
    yield frozenset("BLGPW")                    # colour-name initials
    yield frozenset("AEIOU")                    # vowels
    yield frozenset("IVXLCDM")                  # roman numerals
    yield frozenset("HBCNOFPSKVYUWI")           # 1-letter elements
    yield frozenset("KL")                       # compressed-WIF first
    yield frozenset("VW")                       # token 9vw04, uppercased
    yield frozenset("GMN")                      # special minus grey O


# --- colour-given-the-set features ------------------------------------

SCRABBLE = {}
for _letters, _score in [("AEIOULNRST", 1), ("DG", 2), ("BCMP", 3),
                         ("FHVWY", 4), ("K", 5), ("JX", 8),
                         ("QZ", 10)]:
    for _c in _letters:
        SCRABBLE[_c] = _score

MORSE_LEN = {}
for _c, _code in [("A", ".-"), ("B", "-..."), ("C", "-.-."),
                  ("D", "-.."), ("E", "."), ("F", "..-."),
                  ("G", "--."), ("H", "...."), ("I", ".."),
                  ("J", ".---"), ("K", "-.-"), ("L", ".-.."),
                  ("M", "--"), ("N", "-."), ("O", "---"),
                  ("P", ".--."), ("Q", "--.-"), ("R", ".-."),
                  ("S", "..."), ("T", "-"), ("U", "..-"),
                  ("V", "...-"), ("W", ".--"), ("X", "-..-"),
                  ("Y", "-.--"), ("Z", "--..")]:
    MORSE_LEN[_c] = len(_code)

NATO_LEN = {}
for _c, _word in [("A", "ALFA"), ("B", "BRAVO"), ("C", "CHARLIE"),
                  ("D", "DELTA"), ("E", "ECHO"), ("F", "FOXTROT"),
                  ("G", "GOLF"), ("H", "HOTEL"), ("I", "INDIA"),
                  ("J", "JULIETT"), ("K", "KILO"), ("L", "LIMA"),
                  ("M", "MIKE"), ("N", "NOVEMBER"), ("O", "OSCAR"),
                  ("P", "PAPA"), ("Q", "QUEBEC"), ("R", "ROMEO"),
                  ("S", "SIERRA"), ("T", "TANGO"), ("U", "UNIFORM"),
                  ("V", "VICTOR"), ("W", "WHISKEY"), ("X", "XRAY"),
                  ("Y", "YANKEE"), ("Z", "ZULU")]:
    NATO_LEN[_c] = len(_word)

KEYPAD_DIGIT = {}
for _digit, _letters in enumerate(KEYPAD_GROUPS, start=2):
    for _c in _letters:
        KEYPAD_DIGIT[_c] = _digit

BASE58_INDEX = {}
for _i, _c in enumerate(
        "123456789ABCDEFGHJKLMNPQRSTUVWXYZ"
        "abcdefghijkmnopqrstuvwxyz"):
    BASE58_INDEX[_c] = _i
# O and I are absent from Base58; give them a sentinel category.
BASE58_INDEX["O"] = -1
BASE58_INDEX["I"] = -2

QWERTY_ROW = {}
QWERTY_COL = {}
for _r, _row in enumerate(QWERTY_ROWS):
    for _col, _c in enumerate(_row):
        QWERTY_ROW[_c] = _r
        QWERTY_COL[_c] = _col

PRIME_POS = frozenset(c for c in ALPHA
                      if ord(c) - 64 in
                      (2, 3, 5, 7, 11, 13, 17, 19, 23))


def features():
    """Yield (name, dict letter->value)."""
    for order_name in ("alpha", "cycle", "qwerty",
                       "base58_upper_completed", "frequency"):
        order = ORDERS[order_name]
        index = dict((c, i + 1) for i, c in enumerate(order))
        for m in range(2, 14):
            yield ("{}_pos_mod{}".format(order_name, m),
                   dict((c, index[c] % m) for c in ALPHA))
    for m in range(2, 14):
        yield ("base58_index_mod{}".format(m),
               dict((c, BASE58_INDEX[c] % m if BASE58_INDEX[c] >= 0
                     else BASE58_INDEX[c]) for c in ALPHA))
    yield ("keypad_digit", KEYPAD_DIGIT)
    yield ("qwerty_row", QWERTY_ROW)
    yield ("qwerty_col", QWERTY_COL)
    yield ("qwerty_hand",
           dict((c, 0 if c in LEFT_HAND else 1) for c in ALPHA))
    yield ("qwerty_finger", FINGERS)
    yield ("scrabble_score", SCRABBLE)
    yield ("morse_length", MORSE_LEN)
    yield ("nato_length", NATO_LEN)
    yield ("base58_member",
           dict((c, 1 if c in BASE58_UPPER else 0) for c in ALPHA))
    yield ("bech32_member",
           dict((c, 1 if c in BECH32_LETTERS else 0) for c in ALPHA))
    yield ("vowel",
           dict((c, 1 if c in "AEIOU" else 0) for c in ALPHA))
    yield ("prime_alpha_pos",
           dict((c, 1 if c in PRIME_POS else 0) for c in ALPHA))
    yield ("two_block",
           dict((c, 1 if c in SCRAMBLED_BLOCK else 0)
                for c in ALPHA))


def score_features():
    generated = 0
    exact = 0
    blue_same = 0
    for name, feat in features():
        bump()
        generated += 1
        same_blue = feat["G"] == feat["M"]
        distinct_rest = (feat["N"] != feat["O"]
                         and feat["N"] != feat["G"]
                         and feat["O"] != feat["G"])
        is_exact = 1 if (same_blue and distinct_rest) else 0
        exact += is_exact
        blue_same += 1 if same_blue else 0
        print("feature={} exact_special_partition={} "
              "blue_pair_same_value={}".format(
                  name, is_exact, 1 if same_blue else 0))
    print("family=colour_features kind=feature generated={} "
          "exact_special_partition={} blue_pair_same_value={}".format(
              generated, exact, blue_same))


# --- full rainbow / modular colourings --------------------------------

def score_rainbow(order_name, order):
    """Blue/lavender/grey = three consecutive residues mod p, either
    direction; every other letter default.  Exact needs class sizes
    2/1/1, so periods below 14 are structurally excluded -- the counts
    show that rather than asserting it."""
    generated = 0
    exact = 0
    max_matches = 0
    size_pattern = 0
    for p in range(3, 27):
        for start in range(p):
            for direction in (1, -1):
                bump()
                generated += 1
                residues = dict(
                    (c, i % p) for i, c in enumerate(order))
                want = {start % p: "blue",
                        (start + direction) % p: "lav",
                        (start + 2 * direction) % p: "grey"}
                assign = dict((c, want.get(residues[c], "default"))
                              for c in ALPHA)
                observed = dict(
                    (c, "blue" if c in BLUE else
                        "lav" if c in LAV else
                        "grey" if c in GREY else "default")
                    for c in ALPHA)
                matches = sum(1 for c in ALPHA
                              if assign[c] == observed[c])
                if matches > max_matches:
                    max_matches = matches
                sizes = sorted(
                    [sum(1 for c in ALPHA if assign[c] == k)
                     for k in ("blue", "lav", "grey")])
                if sizes == [1, 1, 2]:
                    size_pattern += 1
                if matches == 26:
                    exact += 1
    print("family=rainbow_mod_{} kind=full generated={} exact={} "
          "max_matches={} size_pattern_211={}".format(
              order_name, generated, exact, max_matches, size_pattern))


# --- simulations --------------------------------------------------------

def partition_metrics(blue, lav, grey):
    special = blue | lav | grey
    return {
        "exact": 1 if (blue == BLUE and lav == LAV
                       and grey == GREY) else 0,
        "exact_set": 1 if special == SPECIAL else 0,
        "run3": 1 if run3_linear(special) else 0,
        "block_ge3": 1 if len(special & SCRAMBLED_BLOCK) >= 3 else 0,
        "block_pattern": 1 if (
            len(blue & ALPHA_BLOCK) == 1
            and len(blue & SCRAMBLED_BLOCK) == 1
            and lav <= SCRAMBLED_BLOCK
            and grey <= SCRAMBLED_BLOCK) else 0,
        "matches": (len(blue & BLUE) + len(lav & LAV)
                    + len(grey & GREY)
                    + len((frozenset(ALPHA) - special)
                          & (frozenset(ALPHA) - SPECIAL))),
    }


def score_simulation(name, trials):
    generated = 0
    sums = dict(exact=0, exact_set=0, run3=0, block_ge3=0,
                block_pattern=0, run3_and_block=0, matches_ge24=0)
    max_matches = 0
    for blue, lav, grey in trials:
        bump()
        generated += 1
        met = partition_metrics(blue, lav, grey)
        for key in ("exact", "exact_set", "run3", "block_ge3",
                    "block_pattern"):
            sums[key] += met[key]
        if met["run3"] and met["block_ge3"]:
            sums["run3_and_block"] += 1
        if met["matches"] >= 24:
            sums["matches_ge24"] += 1
        if met["matches"] > max_matches:
            max_matches = met["matches"]
    print("family={} kind=sim generated={} exact={} exact_set={} "
          "run3={} scrambled_ge3={} run3_and_scrambled_ge3={} "
          "block_pattern={} matches_ge24={} max_matches={}".format(
              name, generated, sums["exact"], sums["exact_set"],
              sums["run3"], sums["block_ge3"],
              sums["run3_and_block"], sums["block_pattern"],
              sums["matches_ge24"], max_matches))


def sim_random_partition(rng, n):
    letters = list(ALPHA)
    for _ in range(n):
        rng.shuffle(letters)
        yield (frozenset(letters[:2]), frozenset(letters[2:3]),
               frozenset(letters[3:4]))


def interval3_isolated_sets():
    """All alphabet run-3 + isolated extra sets (linear, no wrap)."""
    out = []
    for s in range(1, 25):
        run = [ALPHA[s - 1], ALPHA[s], ALPHA[s + 1]]
        neighbours = set()
        if s > 1:
            neighbours.add(ALPHA[s - 2])
        if s + 2 < 26:
            neighbours.add(ALPHA[s + 2])
        for extra in ALPHA:
            if extra not in run and extra not in neighbours:
                out.append(frozenset(run + [extra]))
    return out


def sim_interval_mod3(rng, n, sets):
    """Selection from the fitted family; colour = alphabet position
    mod 3 with the observed residue->colour mapping (1 blue, 2
    lavender, 0 grey).  A run-3 always holds one of each residue, so
    the extra letter always duplicates exactly one colour."""
    for _ in range(n):
        sel = sets[rng.randrange(len(sets))]
        by_residue = dict((r, frozenset(
            c for c in sel if (ord(c) - 64) % 3 == r))
            for r in range(3))
        yield (by_residue[1], by_residue[2], by_residue[0])


def sim_keypad_random_colour(rng, n):
    for _ in range(n):
        group = KEYPAD_GROUPS[rng.randrange(len(KEYPAD_GROUPS))]
        extras = [c for c in ALPHA if c not in group]
        sel = list(group) + [extras[rng.randrange(len(extras))]]
        rng.shuffle(sel)
        yield (frozenset(sel[:2]), frozenset(sel[2:3]),
               frozenset(sel[3:4]))


def sim_block_random_colour(rng, n):
    scrambled = sorted(SCRAMBLED_BLOCK)
    alpha = sorted(ALPHA_BLOCK)
    for _ in range(n):
        sel = rng.sample(scrambled, 3) + rng.sample(alpha, 1)
        rng.shuffle(sel)
        yield (frozenset(sel[:2]), frozenset(sel[2:3]),
               frozenset(sel[3:4]))


def verify_grid():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "..", "..", "data", "grid.txt")
    letters = []
    with open(path, "r") as fh:
        for line in fh:
            row = line.strip()
            if not row:
                continue
            assert len(row) == 50, "grid row width"
            letters.extend(row[0::2])
    assert len(letters) == 525, "grid letter count"
    for i, c in enumerate(letters):
        assert c == CYCLE[i % 26], "grid letter cycle"
    # Colour is not in grid.txt; PUZZLE.md gives the letter->colour
    # mapping asserted in the constants above.  Each special letter
    # occurs 20 times (525 = 20*26 + 5, extras are T,U,V,W,Y).
    for c in sorted(SPECIAL):
        assert letters.count(c) == 20, "special letter count"
    return len(letters)


def main():
    grid_letters = verify_grid()
    assert ALPHA_BLOCK | SCRAMBLED_BLOCK == frozenset(ALPHA)
    assert not (ALPHA_BLOCK & SCRAMBLED_BLOCK)
    # Agent 239 two-block decomposition, re-asserted.
    rotated = CYCLE[CYCLE.index("A"):] + CYCLE[:CYCLE.index("A")]
    assert rotated[:14] == "ACDEFGISTUVWYZ", "alpha block"
    assert rotated[14:] == "ROBMJKHLXQNP", "scrambled block"
    assert BLUE <= set(ALPHA) and len(SPECIAL) == 4

    # Exact null combinatorics (counts, no floats).
    partitions = math.comb(26, 2) * 24 * 23
    special_sets = math.comb(26, 4)
    block_ge3_sets = (math.comb(12, 3) * math.comb(14, 1)
                      + math.comb(12, 4))
    block_pattern_partitions = 14 * 12 * 11 * 10
    isolated = interval3_isolated_sets()
    print("observed grid_letters={} partitions_22_2_1_1={} "
          "special_sets={} scrambled_ge3_sets={} "
          "block_pattern_partitions={} "
          "interval3_isolated_sets={}".format(
              grid_letters, partitions, special_sets, block_ge3_sets,
              block_pattern_partitions, len(isolated)))

    for order_name, order in ORDERS.items():
        score_selection_family(
            "interval4_" + order_name, interval_sets(order, 4))
        score_selection_family(
            "interval3_extra_" + order_name,
            interval3_extra_sets(order))
        score_selection_family(
            "ap4_" + order_name, ap4_sets(order))
        score_selection_family(
            "mod_residue_" + order_name, mod_sets(order))
    score_selection_family("categorical_sets",
                           categorical_selection_sets())

    score_features()

    for order_name in ("alpha", "cycle", "qwerty",
                       "base58_upper_completed"):
        score_rainbow(order_name, ORDERS[order_name])

    score_simulation("sim_random_partition",
                     sim_random_partition(random.Random(245001), 2000))
    score_simulation("sim_interval3_isolated_alpha_mod3",
                     sim_interval_mod3(random.Random(245002), 1000,
                                       isolated))
    score_simulation("sim_keypad_group_extra_random_colour",
                     sim_keypad_random_colour(
                         random.Random(245003), 1000))
    score_simulation("sim_block_3scr_1alpha_random_colour",
                     sim_block_random_colour(
                         random.Random(245004), 1000))

    assert TOTAL[0] <= CAP, "cap exceeded"
    print("total generated={} cap={} truncated=0".format(
        TOTAL[0], CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
