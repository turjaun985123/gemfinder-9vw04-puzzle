"""Seat 221, batch 23: pool-restricted continuous next-matching scan.

Residual cell 1 of agent 195 section 1A (ranked first, never run):
first-match and match-count scans restricted to coloured pairs only,
non-coloured (default/white) pairs only, or a single colour class as
a continuous pool. Seat 127's colour-class cell was per-anchor window
indexing, a different state model; seats 074/121/123 (first-match)
and 157 (match-count) ran only in the all-525-pairs pool, with
controls in that same pool. This seat changes only the pool axis.

Colour is a pure function of letter (agent 008 / seat 127):
M/G blue, N lavender, O grey, every other letter white (the
default/non-coloured class). Pools, reading order within each pool:
  coloured            80 pairs, letters M/G/N/O (blue+lavender+grey)
  noncoloured_white  445 pairs, all other letters
  blue                40 pairs, letters M/G
  lavender            20 pairs, letter N
  grey                20 pairs, letter O
The same-colour-class cell is the blue pool for the M/G controls,
the lavender pool for the N control, and the grey pool for the real
and shuffled sources; every class pool is run for every source so
controls stay symmetric, and the white class is the non-coloured
pool itself (not duplicated under a second name).

Semantics (continuous forward only; restart/backward are not this
seat), pointer starts at pool index 0, source digits (20) cycle:
  first_match        take the next pool pair whose digit equals the
                     sought digit d.
  match_count_first  take the d-th matching pair; d=0 reads as the
                     first match.
  match_count_tenth  take the d-th matching pair; d=0 reads as the
                     tenth match.
  match_count_nopick take the d-th matching pair; d=0 makes no pick
                     (source digit skipped, cycling continues).
Wrap rules, stated in full: the pointer wraps modulo the pool
length; match-count counting wraps around the pool repeatedly
(multiple laps allowed) until the target-th match is reached; the
pointer resumes immediately after the picked pair, modulo pool
length; the source digit sequence cycles. If a sought digit does
not occur anywhere in the pool at all (possible only for mismatched
source/pool pairings, e.g. a control digit absent from a 20-pair
class pool), that source digit is skipped with no pick and the skip
is counted (absent_skips); a 10,000 source-step guard bounds every
extract, and a cell exceeding it is counted invalid_extracts and
offered nothing (expected 0). Take unit: letter / pair (digit-take
excluded by construction: the matched digit is the sought digit).
Degeneracies, stated not hidden: letter-take from the lavender or
grey pool is a constant string, from blue M/G only; pair-take from
a single-letter pool is that letter alternating with the sought
digits. Harness dedupe counts these; they are not a signal.

Lengths 20/36/40/51/52 are prefixes of the 52-char extract (52
letter picks, or 26 pair picks). Shaping is the canonical scan
cross of seat 123: T1 identity; T2 lowercase; T3 lowercase + 0->o;
T4 O->0 first, then swapcase; M0 as extracted, M1 reversed.
Encodings, as briefed for this seat (no sha256d lane):
  sha256(extract) at every length;
  sha256(mask-frame) once per shaped length-20 extract: head6 +
    '9vw04' + middle20 + '9vw04' = 36 chars, head/middle tiled
    from the shaped length-20 extract (seat 123 convention; frames
    from longer lengths would be identical, so not re-offered);
  literal-WIF gate at lengths 51/52 via harness.literal_wif_scalar:
    gate-failed counted, gate-passed offered through the wif lane.

Controls, identical pipeline, counts separate, never merged:
control_M / control_G / control_N (that letter's 20 pair digits,
reading order), control_shuffled (random.Random(20261211).shuffle
of the grey digit list, asserted a permutation).

Accounting per family (asserted in code, in terms of valid
extracts): 5 pools x 4 semantics x 2 takes = 40 base extracts;
per extract 5 lengths x 4 transforms x 2 mirrors = 40 sha256
offers + 8 mask-frame offers (length 20 only) = 48 encoding
offers, and 2 lengths x 4 x 2 = 16 literal gate evaluations.
Per family 1,920 encoding offers + 640 literal evaluations;
five families 9,600 + 3,200, so even if every literal gate passed
total offers 12,800 <= cap 20,000 and truncated must be 0.

CI-only (workspace law: no local runs). Output is counts/hits
only; candidate strings, scalars and keys are never printed.
Exit code is harness.run(...): 0 = exhausted, hits 0; 2 = hit or
relation hit (bare "HIT" / "RELATION_HIT" from the harness,
reproduced privately from the deterministic generation order:
family real, control_M, control_G, control_N, control_shuffled;
within a family pool coloured, noncoloured_white, blue, lavender,
grey; then semantics first_match, match_count_first,
match_count_tenth, match_count_nopick; then take letter, pair;
then length 20/36/40/51/52, transform T1-T4, mirror M0/M1; per
shaped string literal gate (51/52 only), then sha256, then
mask-frame (length 20 only)).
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
LENGTHS = (20, 36, 40, 51, 52)
SEMANTICS = ("first_match", "match_count_first",
             "match_count_tenth", "match_count_nopick")
TAKES = ("letter", "pair")
TRANSFORMS = ("T1", "T2", "T3", "T4")
MIRRORS = ("M0", "M1")
CAP = 20000
GUARD = 10000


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
    assert len(pairs) == 525, "pair count"
    return pairs


PAIRS = load_pairs()


def colour_of(letter):
    if letter in "MG":
        return "blue"
    if letter == "N":
        return "lavender"
    if letter == "O":
        return "grey"
    return "white"


def build_pools():
    pools = OrderedDict()
    pools["coloured"] = [pair for pair in PAIRS
                         if colour_of(pair[0]) != "white"]
    pools["noncoloured_white"] = [pair for pair in PAIRS
                                  if colour_of(pair[0]) == "white"]
    for name in ("blue", "lavender", "grey"):
        pools[name] = [pair for pair in PAIRS
                       if colour_of(pair[0]) == name]
    assert len(pools["coloured"]) == 80, "coloured pool size"
    assert len(pools["noncoloured_white"]) == 445, "white pool size"
    assert len(pools["blue"]) == 40, "blue pool size"
    assert len(pools["lavender"]) == 20, "lavender pool size"
    assert len(pools["grey"]) == 20, "grey pool size"
    return pools


POOLS = build_pools()


def digits_for(letter):
    """Digit sequence of one letter's pairs, reading order."""
    digits = [digit for ltr, digit in PAIRS if ltr == letter]
    assert len(digits) == 20, "digit count"
    return digits


def extract52(digits, pool, semantics, take):
    """52-char continuous pool-restricted scan extract, or None.

    Returns (extract_or_None, absent_skips). See module docstring
    for the wrap, zero-rule and absent-digit rules.
    """
    assert len(digits) == 20, "source digit count"
    pool_digits = set(digit for _letter, digit in pool)
    need = 26 if take == "pair" else 52
    picked = []
    absent_skips = 0
    ptr = 0
    k = 0
    steps = 0
    while len(picked) < need:
        steps += 1
        if steps > GUARD:
            return None, absent_skips
        d = digits[k % len(digits)]
        k += 1
        if semantics == "first_match":
            target = 1
        elif d == 0 and semantics == "match_count_nopick":
            continue
        elif d == 0 and semantics == "match_count_first":
            target = 1
        elif d == 0 and semantics == "match_count_tenth":
            target = 10
        else:
            target = d
        if d not in pool_digits:
            absent_skips += 1
            continue
        seen = 0
        idx = ptr
        # Counting wraps the pool repeatedly; target <= 10 and the
        # digit occurs at least once, so 10 laps always suffice.
        for step in range(len(pool) * 10):
            idx = (ptr + step) % len(pool)
            if pool[idx][1] == d:
                seen += 1
                if seen == target:
                    break
        else:
            raise AssertionError("match search bound")
        letter, digit = pool[idx]
        picked.append(letter + str(digit) if take == "pair"
                      else letter)
        ptr = (idx + 1) % len(pool)
    extract = "".join(picked)[:52]
    assert len(extract) == 52, "extract length"
    return extract, absent_skips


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


def tile_to(s, length):
    reps = (length + len(s) - 1) // len(s)
    return (s * reps)[:length]


def mask_frame(shaped20):
    """36 chars: head6 + '9vw04' + middle20 + '9vw04'."""
    assert len(shaped20) == 20, "frame input length"
    frame = tile_to(shaped20, 6) + "9vw04" + shaped20 + "9vw04"
    assert len(frame) == 36, "mask frame length"
    return frame


def family_runner(family, digits):
    def run(h):
        extracts = 0
        invalid_extracts = 0
        absent_skips = 0
        encoding_offers = 0
        literal_gate_evals = 0
        literal_gate_failed = 0
        literal_gate_passed = 0
        for _pool_name, pool in POOLS.items():
            for semantics in SEMANTICS:
                for take in TAKES:
                    extract, skips = extract52(
                        digits, pool, semantics, take)
                    absent_skips += skips
                    if extract is None:
                        invalid_extracts += 1
                        continue
                    extracts += 1
                    for length in LENGTHS:
                        raw = extract[:length]
                        for tname in TRANSFORMS:
                            shaped = transform(raw, tname)
                            for mirror in MIRRORS:
                                final = shaped if mirror == "M0" \
                                    else shaped[::-1]
                                if length in (51, 52):
                                    literal_gate_evals += 1
                                    if harness.literal_wif_scalar(
                                            final) is None:
                                        literal_gate_failed += 1
                                    else:
                                        literal_gate_passed += 1
                                        h.check_string(
                                            final, family,
                                            lanes=("wif",))
                                h.check_string(final, family,
                                               lanes=("sha256",))
                                encoding_offers += 1
                                if length == 20:
                                    h.check_string(
                                        mask_frame(final), family,
                                        lanes=("sha256",))
                                    encoding_offers += 1
        assert extracts + invalid_extracts == 40, "extract cells"
        assert encoding_offers == extracts * 48, "encoding offers"
        assert literal_gate_evals == extracts * 16, "literal evals"
        assert literal_gate_failed + literal_gate_passed == \
            literal_gate_evals, "literal gate split"
        print("family={} extracts={} invalid_extracts={} "
              "absent_skips={} encoding_offers={} "
              "literal_gate_evals={} literal_gate_failed={} "
              "literal_gate_passed={}".format(
                  family, extracts, invalid_extracts, absent_skips,
                  encoding_offers, literal_gate_evals,
                  literal_gate_failed, literal_gate_passed))

    return run


def main():
    grey = digits_for("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"

    shuffled = list(grey)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey), \
        "shuffled is a permutation"

    families = OrderedDict([
        ("real", family_runner("real", grey)),
        ("control_M", family_runner("control_M", digits_for("M"))),
        ("control_G", family_runner("control_G", digits_for("G"))),
        ("control_N", family_runner("control_N", digits_for("N"))),
        ("control_shuffled",
         family_runner("control_shuffled", shuffled)),
    ])
    return harness.Harness(cap=CAP).run(families)


if __name__ == "__main__":
    sys.exit(main())
