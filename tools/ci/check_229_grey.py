"""Seat 229, batch 23: hybrid state/boundary scan variants.

Pre-registration: agent-195 section 1A cell 9 (from agent-130
section 2.4 / section 3 item 7): the three hybrid mutations of the
continuous forward next-matching scan that were never run --
advance further after a match, bounce boundary, no-repeat scan.
Each starts demoted (a second rule added to the grey sentence);
this seat runs them combined as one pre-registered seat, one
mutation at a time, not as a sweep and not in combination.

Base scan (seat 121, dead as enumerated): pairs = 525 grid pairs,
reading order; pointer starts at pair 0; for each source digit
(cycling), advance forward (wrapping) to the next pair whose digit
equals it, take that pair's letter, pointer moves past the match.
Lengths 20/36/40/52, each a prefix of the 52-pick extract.

Variants (exactly these four, definitions fixed here):
  adv_d     after a match at idx for sought digit d, pointer =
            idx + 1 + d (mod 525): advance d pairs further than
            the base past-the-match step. (idx + d without the
            past-the-match step is a different cell, not run.)
  adv_26    pointer = idx + 1 + 26 (mod 525): same letter column,
            next 26-cycle block, then seek.
  bounce    direction state starts +1 at pair 0; seeking steps in
            the current direction and reverses at either grid end
            instead of wrapping (ping-pong traversal, period 1048,
            endpoints visited once per pass). After a match the
            pointer takes one bounce step past it, flipping
            direction if that step crosses an end.
  no_repeat base wrap scan, but a matching pair whose letter was
            already taken in the current 20-pick block is skipped
            (seek the same digit onward). The taken set resets at
            picks 0/20/40, i.e. per pass through the 20 source
            digits: strict no-repeat past 26 picks is impossible
            (only 26 letters), so the reset is part of the stated
            rule, and the strict form is exactly the length-20
            lane. If a full 525-pair scan finds no match with an
            untaken letter, the extract stops there; longer
            lengths are counted incomplete, never rescued.

Overlap / degeneracy handling: the base extract per source is
computed for comparison only and never offered (seat 121 + 074
already ran every base lane for real/M/G/N/shuffled). Any variant
length whose extract prefix is identical to the base prefix has
all its shaped lanes excluded and counted
(excluded_identical_base), since those strings are already spent.
This matters most for bounce, which is identical to base until
the scan first reaches a grid end. E2 mask frames depend only on
the first 20 chars, so an E2 offer can still repeat a spent frame
when the first 20 picks are unchanged but a longer prefix
differs; harness dedupe counts within-seat repeats, and that
residual is stated, not hidden.

Canonical T/M/E axes reused verbatim from seat 121 / ROSTER2:
  Transform T1 identity; T2 lowercase; T3 lowercase + 0->o;
            T4 O->0 first, then swapcase.
  Mirror    M0 as-is; M1 reversed.
  Encoding  E1 sha256(shaped); E2 sha256(mask-frame: first 6 of
            shaped tiled + '9vw04' + shaped tiled/truncated to 20
            + '9vw04' = 36 chars); E3 sha256(sha256(shaped)).
  Plus literal-WIF lane at length 52 (gate-failed counted, not
  oracle-checked). No token-gate census: shaped strings are
  letters plus at most '0' (T4), so the full token can never
  appear; the census would be a constant.

Controls, identical pipeline, counts separate, never merged:
  control_M / control_G / control_N: that letter's pair digits,
  reading order. control_shuffled: random.Random(20261211).shuffle
  of the grey digit list (ROSTER2 convention).

Expected offers: 5 sources x 4 variants = 20 families; per family
at most 32 shaped strings (4 lengths x 4 transforms x 2 mirrors),
96 encoding offers, 8 literal gate evaluations, reduced by
identical-to-base exclusions and any no_repeat incompleteness.
Maximum total 1,920 encoding offers + 160 literal gate
evaluations, hard cap 20,000 oracle checks (real+controls),
harness-enforced.

CI-only (workspace law: no local runs). Output is counts/hits
only; candidate strings, scalars and keys are never printed.
Exit code is harness.run(...): 0 = exhausted, hits 0; 2 = hit or
relation hit (bare token, reproduced privately from the
deterministic order: source real, control_M, control_G,
control_N, control_shuffled; within a source variant adv_d,
adv_26, bounce, no_repeat; within a family length 20/36/40/52 x
transform T1-T4 x mirror M0/M1 x encoding E1-E3, then literal-WIF
gate at length 52).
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
LENGTHS = (20, 36, 40, 52)
TRANSFORMS = ("T1", "T2", "T3", "T4")
MIRRORS = ("M0", "M1")
ENCODINGS = ("E1", "E2", "E3")
VARIANTS = ("adv_d", "adv_26", "bounce", "no_repeat")
NPAIRS = 525
PICKS = 52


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


def digits_for(letter):
    """Digit sequence of one letter's pairs, reading order."""
    digits = [digit for ltr, digit in PAIRS if ltr == letter]
    assert len(digits) == 20, "digit count"
    return digits


def base_extract(digits):
    """Seat-121 continuous forward scan; comparison only."""
    out = []
    ptr = 0
    for k in range(PICKS):
        d = digits[k % len(digits)]
        for step in range(NPAIRS):
            idx = (ptr + step) % NPAIRS
            if PAIRS[idx][1] == d:
                break
        else:
            raise AssertionError("digit absent from grid")
        out.append(PAIRS[idx][0])
        ptr = (idx + 1) % NPAIRS
    extract = "".join(out)
    assert len(extract) == PICKS and extract.isalpha() \
        and extract.isupper(), "base extract shape"
    return extract


def bounce_step(pos, direction):
    """One ping-pong step; return (pos, direction, flipped)."""
    nxt = pos + direction
    if 0 <= nxt < NPAIRS:
        return nxt, direction, 0
    return pos - direction, -direction, 1


def variant_extract(digits, variant):
    """52 picks under one hybrid mutation.

    Returns (extract, skips, reversals). Extract is shorter than
    52 only for no_repeat exhaustion (counted by the caller);
    every other variant wraps or bounces over the whole grid, so
    a match for any digit present in the grid is guaranteed.
    """
    assert variant in VARIANTS, "variant name"
    out = []
    ptr = 0
    direction = 1
    taken = set()
    skips = 0
    reversals = 0
    for k in range(PICKS):
        d = digits[k % len(digits)]
        if variant == "no_repeat" and k % len(digits) == 0:
            taken = set()
        found = None
        if variant == "bounce":
            pos = ptr
            # Ping-pong period 2*(525-1) visits every pair.
            for _step in range(2 * (NPAIRS - 1)):
                if PAIRS[pos][1] == d:
                    found = pos
                    break
                pos, direction, flipped = bounce_step(pos, direction)
                reversals += flipped
            assert found is not None, "bounce digit absent"
            out.append(PAIRS[found][0])
            ptr, direction, flipped = bounce_step(found, direction)
            reversals += flipped
            continue
        for step in range(NPAIRS):
            idx = (ptr + step) % NPAIRS
            if PAIRS[idx][1] != d:
                continue
            if variant == "no_repeat" and PAIRS[idx][0] in taken:
                skips += 1
                continue
            found = idx
            break
        if found is None:
            # no_repeat exhaustion: stop, do not rescue.
            assert variant == "no_repeat", "wrap digit absent"
            break
        out.append(PAIRS[found][0])
        taken.add(PAIRS[found][0])
        if variant == "adv_d":
            ptr = (found + 1 + d) % NPAIRS
        elif variant == "adv_26":
            ptr = (found + 1 + 26) % NPAIRS
        else:  # no_repeat
            ptr = (found + 1) % NPAIRS
    extract = "".join(out)
    assert extract.isalpha() and extract.isupper(), "extract shape"
    if variant != "no_repeat":
        assert len(extract) == PICKS, "extract length"
    return extract, skips, reversals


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


def mask_frame(shaped):
    """36 chars: head6 + '9vw04' + middle20 + '9vw04'."""
    frame = tile_to(shaped, 6) + "9vw04" + tile_to(shaped, 20) \
        + "9vw04"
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


def family_runner(values, variant):
    """Callable(harness) running one variant for one digit source."""
    assert len(values) == 20, "value count"
    base = base_extract(values)
    extract, skips, reversals = variant_extract(values, variant)

    def run(h, family):
        shaped_count = 0
        encoding_offers = 0
        excluded_identical = 0
        incomplete_lengths = 0
        distinct_lengths = 0
        literal_gate_failed = 0
        literal_gate_passed = 0
        literal_expected = 0
        for length in LENGTHS:
            if length > len(extract):
                incomplete_lengths += 1
                continue
            if extract[:length] == base[:length]:
                # Already spent by seat 121 / 074; count, skip.
                excluded_identical += 1
                continue
            distinct_lengths += 1
            for tname in TRANSFORMS:
                shaped0 = transform(extract[:length], tname)
                for mirror in MIRRORS:
                    shaped = shaped0 if mirror == "M0" \
                        else shaped0[::-1]
                    shaped_count += 1
                    for encoding in ENCODINGS:
                        encoding_offers += 1
                        check_encoding(h, family, shaped, encoding)
                    if length == 52:
                        literal_expected += 1
                        if harness.literal_wif_scalar(shaped) \
                                is None:
                            literal_gate_failed += 1
                        else:
                            literal_gate_passed += 1
                            h.check_string(shaped, family,
                                           lanes=("wif",))
        assert shaped_count == 8 * distinct_lengths, "shaped count"
        assert encoding_offers == 3 * shaped_count, "offer count"
        assert distinct_lengths + excluded_identical \
            + incomplete_lengths == len(LENGTHS), "length census"
        assert literal_gate_failed + literal_gate_passed == \
            literal_expected, "literal count"
        print("family={} picks={} distinct_lengths={} "
              "excluded_identical_base={} incomplete_lengths={} "
              "shaped={} encoding_offers={} "
              "literal_gate_failed={} literal_gate_passed={} "
              "no_repeat_skips={} bounce_reversals={}".format(
                  family, len(extract), distinct_lengths,
                  excluded_identical, incomplete_lengths,
                  shaped_count, encoding_offers,
                  literal_gate_failed, literal_gate_passed,
                  skips, reversals))

    return run


def main():
    grey = digits_for("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"

    shuffled = list(grey)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey), "shuffled is a permutation"

    sources = OrderedDict([
        ("real", grey),
        ("control_M", digits_for("M")),
        ("control_G", digits_for("G")),
        ("control_N", digits_for("N")),
        ("control_shuffled", shuffled),
    ])
    families = OrderedDict()
    for source_name, values in sources.items():
        for variant in VARIANTS:
            family = "{}_{}".format(source_name, variant)
            runner = family_runner(values, variant)
            # Bind family name per runner, preserving order.
            families[family] = (
                lambda runner, fam: lambda h: runner(h, fam))(
                    runner, family)
    assert len(families) == 20, "family count"
    return harness.Harness(cap=20000).run(families)


if __name__ == "__main__":
    sys.exit(main())
