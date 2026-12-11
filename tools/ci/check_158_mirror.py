#!/usr/bin/env python3
"""Seat 158, batch 16, Round 2: mirror + colour classes.

Census of special-pair (M/G/N/O) positions under pair-level mirror
transforms, symmetry statistics against permutation nulls, and
extraction lanes built from mirrored special positions. Oracle
checking goes through tools/ci/harness.py; this script prints only
counts/statistics/hits, never an extract, candidate, scalar or key.
On a hit the harness prints counters plus a bare HIT line and this
script exits 2 without naming the family or candidate.

Grid model (asserted, from data/grid.txt): 21 rows x 25 pairs = 525
letter+digit pairs. Colour is a pure function of the letter:
M/G blue (20+20), N lavender (20), O grey (20), all other letters
default white/pink (445). Grey O digits in row-major order are the
published map sequence (asserted, not printed as a candidate).

Mirror transforms on pair coordinates (r, c), r in 0..20, c in 0..24:
  flip_cols  (r, 24-c)      left-right mirror, 21 fixed pairs
  flip_rows  (20-r, c)      top-bottom mirror, 25 fixed pairs
  rot180     (20-r, 24-c)   both; identical to flat-index reversal
                            i -> 524-i, 1 fixed pair
Identity is used only as a baseline pool for colour-class orderings.

Pre-registered budget (asserted before any checking):
  permutation-null replicates 4000 (position) + 4000 (digit) = 8000
  oracle offers = extracts x 3 encodings (E1/E2/E3), planned <= 6000
  combined <= 20000, truncated must be 0 (asserted after the grind).

Encodings (ROSTER2 canonical): E1 sha256(extract); E2 sha256 of the
36-char mask frame (first 6 of extract tiled + token + extract
tiled/truncated to 20 + token); E3 sha256(sha256(extract)).

Controls, identical pipeline, reported as separate families and never
merged into real totals: M, G and N digit sequences / classes in place
of grey O, plus one shuffled grey sequence (seed 20261211). Census
controls: position-permutation null (letter labels shuffled over
fixed positions, counts preserved, digits fixed) and digit-
permutation null (digits shuffled, letters/positions fixed).

Usage (CI): python3 tools/ci/check_158_mirror.py [path/to/grid.txt]
"""

import itertools
import random
import statistics
import sys
from collections import Counter, OrderedDict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from harness import Harness  # noqa: E402

ROWS, COLS = 21, 25
NPAIRS = ROWS * COLS
CAP = 20000
NULL_REPS_EACH = 4000
TOKEN = "9vw04"
GREY_DIGITS = "10219675314392290314"
SHUFFLE_SEED = 20261211
SPECIAL = ("M", "G", "N", "O")
COLOUR = {"M": "blue", "G": "blue", "N": "lavender", "O": "grey"}
COLOURS = ("default", "blue", "lavender", "grey")


def colour_of(letter):
    return COLOUR.get(letter, "default")


def load_pairs(path):
    lines = [ln.strip() for ln in Path(path).read_text(
        encoding="utf-8").splitlines() if ln.strip()]
    assert len(lines) == ROWS, "expected 21 grid rows"
    pairs = []
    for ln in lines:
        assert len(ln) == 2 * COLS, "expected 50 chars per grid row"
        for c in range(COLS):
            letter, digit = ln[2 * c], ln[2 * c + 1]
            assert letter.isalpha() and letter.isupper(), "pair letter"
            assert digit.isdigit(), "pair digit"
            pairs.append((letter, int(digit)))
    assert len(pairs) == NPAIRS
    counts = Counter(letter for letter, _ in pairs)
    for letter in SPECIAL:
        assert counts[letter] == 20, "special letter count"
    colour_counts = Counter(colour_of(letter) for letter, _ in pairs)
    assert colour_counts["default"] == 445, "default pair count"
    assert colour_counts["blue"] == 40, "blue pair count"
    assert colour_counts["lavender"] == 20, "lavender pair count"
    assert colour_counts["grey"] == 20, "grey pair count"
    grey = "".join(str(d) for letter, d in pairs if letter == "O")
    assert grey == GREY_DIGITS, "grey digit sequence drift"
    return pairs


def partner_index(name, r, c):
    if name == "identity":
        return r * COLS + c
    if name == "flip_cols":
        return r * COLS + (COLS - 1 - c)
    if name == "flip_rows":
        return (ROWS - 1 - r) * COLS + c
    if name == "rot180":
        return (ROWS - 1 - r) * COLS + (COLS - 1 - c)
    raise ValueError("unknown transform")


TRANSFORMS = ("flip_cols", "flip_rows", "rot180")
PARTNER = {
    name: [partner_index(name, i // COLS, i % COLS) for i in range(NPAIRS)]
    for name in TRANSFORMS + ("identity",)
}


# --- Census -----------------------------------------------------------

def census(pairs):
    letters = [letter for letter, _ in pairs]
    digits = [d for _, d in pairs]
    print("census: directed counts exclude fixed points "
          "(reported separately); sources are special pairs")
    for name in TRANSFORMS:
        partner = PARTNER[name]
        fixed = [i for i in range(NPAIRS) if partner[i] == i]
        fixed_special = Counter(letters[i] for i in fixed
                                if letters[i] in SPECIAL)
        print("transform=%s fixed_points=%d fixed_special=%d "
              "fixed_special_by_letter=%s"
              % (name, len(fixed), sum(fixed_special.values()),
                 dict(sorted(fixed_special.items()))))
        # Unordered mirror pairs (i < partner[i]).
        unordered = Counter()
        for i in range(NPAIRS):
            j = partner[i]
            if i < j:
                a = "special" if letters[i] in SPECIAL else "default"
                b = "special" if letters[j] in SPECIAL else "default"
                unordered[tuple(sorted((a, b)))] += 1
        print("  unordered_pairs special_special=%d "
              "special_default=%d default_default=%d"
              % (unordered[("special", "special")],
                 unordered[("default", "special")],
                 unordered[("default", "default")]))
        for source in SPECIAL + ("ALL_SPECIAL",):
            src = [i for i in range(NPAIRS)
                   if partner[i] != i
                   and (letters[i] in SPECIAL if source == "ALL_SPECIAL"
                        else letters[i] == source)]
            pcolour = Counter(colour_of(letters[partner[i]]) for i in src)
            pletter = Counter(letters[partner[i]] for i in src)
            diffs = [(digits[partner[i]] - digits[i]) % 10 for i in src]
            print("  source=%s n=%d partner_colour=%s "
                  "same_letter=%d same_colour=%d digit_eq=%d "
                  "digit_sum9=%d mean_abs_digit_diff=%.4f "
                  "mean_source_digit=%.4f mean_partner_digit=%.4f"
                  % (source, len(src),
                     {k: pcolour[k] for k in COLOURS},
                     sum(1 for i in src
                         if letters[partner[i]] == letters[i]),
                     sum(1 for i in src
                         if colour_of(letters[partner[i]])
                         == colour_of(letters[i])),
                     sum(1 for i in src
                         if digits[partner[i]] == digits[i]),
                     sum(1 for i in src
                         if digits[partner[i]] + digits[i] == 9),
                     statistics.fmean(
                         abs(digits[partner[i]] - digits[i]) for i in src),
                     statistics.fmean(digits[i] for i in src),
                     statistics.fmean(digits[partner[i]] for i in src)))
            print("    partner_letters=%s diff_mod10_counts=%s"
                  % (dict(sorted(pletter.items())),
                     [diffs.count(k) for k in range(10)]))
        # Analytic position-permutation expectations (directed,
        # non-fixed): P(both ends in a set of size s) per directed
        # non-fixed slot is s*(s-1)/(525*524) summed over classes.
        slots = NPAIRS - len(fixed)
        denom = NPAIRS * (NPAIRS - 1)
        print("  analytic_position_null_expected directed_nonfixed: "
              "special_special=%.4f same_colour=%.4f same_letter=%.4f "
              "grey_grey=%.4f blue_blue=%.4f"
              % (slots * 80 * 79 / denom,
                 slots * (40 * 39 + 20 * 19 + 20 * 19) / denom,
                 slots * 4 * 20 * 19 / denom,
                 slots * 20 * 19 / denom,
                 slots * 40 * 39 / denom))


# --- Permutation nulls --------------------------------------------------

METRICS = ("special_special", "same_colour", "same_letter",
           "grey_grey", "blue_blue", "digit_eq_special",
           "digit_sum9_special", "mean_abs_digit_diff_special")
DIGIT_METRICS = METRICS[5:]


def metrics_for(letters, digits):
    """Per-transform symmetry metrics; directed, fixed points excluded."""
    out = {}
    for name in TRANSFORMS:
        partner = PARTNER[name]
        src = [i for i in range(NPAIRS)
               if partner[i] != i and letters[i] in SPECIAL]
        n = len(src)
        out[name] = {
            "special_special": sum(
                1 for i in src if letters[partner[i]] in SPECIAL),
            "same_colour": sum(
                1 for i in src
                if colour_of(letters[partner[i]]) == colour_of(letters[i])),
            "same_letter": sum(
                1 for i in src if letters[partner[i]] == letters[i]),
            "grey_grey": sum(
                1 for i in src
                if letters[i] == "O" and letters[partner[i]] == "O"),
            "blue_blue": sum(
                1 for i in src
                if colour_of(letters[i]) == "blue"
                and colour_of(letters[partner[i]]) == "blue"),
            "digit_eq_special": sum(
                1 for i in src if digits[partner[i]] == digits[i]),
            "digit_sum9_special": sum(
                1 for i in src if digits[partner[i]] + digits[i] == 9),
            "mean_abs_digit_diff_special": (
                statistics.fmean(
                    abs(digits[partner[i]] - digits[i]) for i in src)
                if n else 0.0),
        }
    return out


def run_null(label, pairs, real, shuffle_letters, seed, metric_names):
    letters0 = [letter for letter, _ in pairs]
    digits0 = [d for _, d in pairs]
    rng = random.Random(seed)
    samples = {name: {m: [] for m in metric_names} for name in TRANSFORMS}
    for _ in range(NULL_REPS_EACH):
        letters = list(letters0)
        digits = list(digits0)
        if shuffle_letters:
            rng.shuffle(letters)
        else:
            rng.shuffle(digits)
        got = metrics_for(letters, digits)
        for name in TRANSFORMS:
            for m in metric_names:
                samples[name][m].append(got[name][m])
    print("null=%s reps=%d seed=%d "
          "(pctile_le = fraction of replicates <= real; "
          "*** = pctile <=0.005 or >=0.995, descriptive, uncorrected)"
          % (label, NULL_REPS_EACH, seed))
    for name in TRANSFORMS:
        for m in metric_names:
            values = samples[name][m]
            pctile = sum(1 for v in values if v <= real[name][m]) / len(values)
            flag = " ***" if pctile <= 0.005 or pctile >= 0.995 else ""
            print("  transform=%s metric=%s real=%.4f null_mean=%.4f "
                  "null_sd=%.4f pctile_le=%.4f%s"
                  % (name, m, real[name][m], statistics.fmean(values),
                     statistics.pstdev(values), pctile, flag))


# --- Extraction lanes ---------------------------------------------------

def tile(text, n):
    assert text, "empty extract"
    return (text * (n // len(text) + 1))[:n]


def mask_frame(extract):
    frame = tile(extract, 6) + TOKEN + tile(extract, 20) + TOKEN
    assert len(frame) == 36
    return frame


def represent(pair_list, mode):
    if mode == "letters":
        return "".join(letter for letter, _ in pair_list)
    if mode == "digits":
        return "".join(str(d) for _, d in pair_list)
    if mode == "pairs":
        return "".join(letter + str(d) for letter, d in pair_list)
    raise ValueError("unknown representation")


def cursor_extract(pool_pairs, map_digits, base, order, mode):
    """Canonical grey-map cursor: advance by v+base mod pool, take."""
    values = list(map_digits)
    if order == "sorted":
        values = sorted(values)
    elif order != "listed":
        raise ValueError("unknown order")
    cursor = 0
    taken = []
    for v in values:
        cursor = (cursor + v + base) % len(pool_pairs)
        taken.append(pool_pairs[cursor])
    return represent(taken, mode)


def build_extracts(pairs):
    """Ordered (family, extract) list; extracts never leave memory."""
    letters = [letter for letter, _ in pairs]
    by_letter = {letter: [i for i in range(NPAIRS) if letters[i] == letter]
                 for letter in SPECIAL}
    groups = {
        "O": by_letter["O"], "N": by_letter["N"],
        "M": by_letter["M"], "G": by_letter["G"],
        "blue": sorted(by_letter["M"] + by_letter["G"]),
        "special": sorted(i for letter in SPECIAL for i in by_letter[letter]),
        "default": [i for i in range(NPAIRS) if letters[i] not in SPECIAL],
    }
    class_digits = {
        letter: [pairs[i][1] for i in by_letter[letter]]
        for letter in SPECIAL
    }
    shuffled_grey = list(class_digits["O"])
    random.Random(SHUFFLE_SEED).shuffle(shuffled_grey)
    map_sequences = OrderedDict([
        ("real_greymap", class_digits["O"]),
        ("control_M", class_digits["M"]),
        ("control_G", class_digits["G"]),
        ("control_N", class_digits["N"]),
        ("control_shuffled", shuffled_grey),
    ])
    modes = ("letters", "digits", "pairs")
    out = []

    def partner_pairs(name, indices):
        partner = PARTNER[name]
        return [pairs[partner[i]] for i in indices]

    # A. Partner sequences per group, forward/reverse source order.
    #    O/blue/special/default are the real colour hypothesis;
    #    M/G/N single classes are controls.
    for name in TRANSFORMS:
        for group, indices in groups.items():
            if group in ("M", "G", "N"):
                family = "control_%s_partner" % group
            else:
                family = "real_partner_seq"
            for direction in ("fwd", "rev"):
                ordered = indices if direction == "fwd" else indices[::-1]
                plist = partner_pairs(name, ordered)
                for mode in modes:
                    out.append((family, represent(plist, mode)))

    # B. Digit-ordered partner sequences: source positions stably
    #    sorted by their own digit, ascending/descending. Grey is
    #    real; M/G/N are controls; one shuffled-O ordering control.
    for name in TRANSFORMS:
        for letter in SPECIAL:
            family = ("real_grey_ordered" if letter == "O"
                      else "control_%s_ordered" % letter)
            for reverse in (False, True):
                ordered = sorted(by_letter[letter],
                                 key=lambda i: pairs[i][1],
                                 reverse=reverse)
                plist = partner_pairs(name, ordered)
                for mode in modes:
                    out.append((family, represent(plist, mode)))
        shuffled_idx = list(by_letter["O"])
        random.Random(SHUFFLE_SEED).shuffle(shuffled_idx)
        plist = partner_pairs(name, shuffled_idx)
        for mode in modes:
            out.append(("control_shuffled_ordered",
                        represent(plist, mode)))

    # C. Grey map applied at mirror partners: cursor over the pool
    #    of mirror partners of special positions (80) and of grey
    #    positions (20), map = grey digits (real) or M/G/N/shuffled
    #    digits (controls), base 0/1, listed/sorted, take
    #    letter/digit/pair.
    for name in TRANSFORMS:
        pools = (partner_pairs(name, groups["special"]),
                 partner_pairs(name, groups["O"]))
        for pool in pools:
            for family, seq in map_sequences.items():
                fam = ("real_greymap_mirror" if family == "real_greymap"
                       else family + "_greymap_mirror")
                for base in (0, 1):
                    for order in ("listed", "sorted"):
                        for mode in modes:
                            out.append((fam, cursor_extract(
                                pool, seq, base, order, mode)))

    # D. Colour-class orderings: every permutation of the four
    #    special classes, and of (blue, N, O) with blue merged,
    #    partner sequences under each mirror plus identity baseline,
    #    within-class forward/reverse.
    class_blocks = {letter: by_letter[letter] for letter in SPECIAL}
    class_blocks["blue"] = groups["blue"]
    orderings = list(itertools.permutations(SPECIAL))
    orderings += list(itertools.permutations(("blue", "N", "O")))
    for name in TRANSFORMS + ("identity",):
        for ordering in orderings:
            for direction in ("fwd", "rev"):
                indices = []
                for block in ordering:
                    idx = class_blocks[block]
                    indices.extend(idx if direction == "fwd" else idx[::-1])
                plist = partner_pairs(name, indices)
                for mode in modes:
                    out.append(("real_colour_order",
                                represent(plist, mode)))

    # E. Partner-digit map sequences: digits sitting at the mirror
    #    partners of grey positions, used as the map over the full
    #    grid-pair pool and the special-pair pool. Controls: partner
    #    digits of M/G/N positions, shuffled grey digits.
    special_pool = [pairs[i] for i in groups["special"]]
    for name in TRANSFORMS:
        partner = PARTNER[name]
        seqs = OrderedDict()
        seqs["real_partnerdigit_map"] = [
            pairs[partner[i]][1] for i in by_letter["O"]]
        for letter in ("M", "G", "N"):
            seqs["control_%s_partnerdigit" % letter] = [
                pairs[partner[i]][1] for i in by_letter[letter]]
        seqs["control_shuffled_partnerdigit"] = shuffled_grey
        for pool in (pairs, special_pool):
            for family, seq in seqs.items():
                for base in (0, 1):
                    for order in ("listed", "sorted"):
                        for mode in modes:
                            out.append((family, cursor_extract(
                                pool, seq, base, order, mode)))
    return out


def main(argv):
    if len(argv) > 1:
        grid_path = argv[1]
    else:
        grid_path = str(Path(__file__).resolve().parents[2]
                        / "data" / "grid.txt")
    pairs = load_pairs(grid_path)
    letters = [letter for letter, _ in pairs]
    digits = [d for _, d in pairs]

    # Algebra sanity (derived in agent-158.md): rot180 sends flat
    # index i to 524-i, phase (4 - phase) mod 26 in the letter cycle,
    # so every grey O partner is G and every G partner is O, M
    # partners are E, N partners are X. Counts only in the message.
    partner = PARTNER["rot180"]
    for source, expected in (("O", "G"), ("G", "O"),
                             ("M", "E"), ("N", "X")):
        got = Counter(letters[partner[i]] for i in range(NPAIRS)
                      if letters[i] == source)
        assert got == Counter({expected: 20}), "rot180 partner algebra"

    print("agent-158 mirror + colour classes: census, nulls, extraction")
    census(pairs)
    real = metrics_for(letters, digits)
    run_null("position_permutation", pairs, real,
             shuffle_letters=True, seed=158001, metric_names=METRICS)
    run_null("digit_permutation", pairs, real,
             shuffle_letters=False, seed=158002,
             metric_names=DIGIT_METRICS)

    extracts = build_extracts(pairs)
    planned_offers = 3 * len(extracts)  # E1 + E2 + E3 per extract
    null_reps = 2 * NULL_REPS_EACH
    print("planned_extracts=%d planned_oracle_offers=%d "
          "null_replicates=%d combined=%d cap=%d"
          % (len(extracts), planned_offers, null_reps,
             planned_offers + null_reps, CAP))
    assert planned_offers + null_reps <= CAP, "pre-registered cap exceeded"

    families = OrderedDict()
    for family, extract in extracts:
        families.setdefault(family, []).append(extract)

    def make_runner(family, family_extracts):
        def run_family(harness):
            for extract in family_extracts:
                # E1 sha256 + E3 sha256d on the extract itself.
                harness.check_string(extract, family,
                                     lanes=("sha256", "sha256d"))
                # E2 sha256 of the 36-char mask frame.
                harness.check_string(mask_frame(extract), family,
                                     lanes=("sha256",))
        return run_family

    runners = OrderedDict()
    for family, family_extracts in families.items():
        runners[family] = make_runner(family, family_extracts)

    harness = Harness(cap=CAP)
    result = harness.run(runners)
    if result == 2:
        return 2
    truncated = sum(st["truncated"] for st in harness.stats.values())
    print("done truncated=%d hits=0" % truncated)
    assert truncated == 0, "truncation must be zero"
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
