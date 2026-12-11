"""Seat 121, batch 13, Round 2: next-matching-digit scan, new lanes only.

Pre-registration: agents/ROSTER2.md batch 13, agent 121; mechanism
agent-066 family A1 (continuous forward scan, take letter).

Scan semantics (fixed): pairs = 525 grid pairs, reading order.
Pointer starts at pair 0; for each digit of the source sequence
(cycling), advance forward (wrapping) to the next pair whose digit
equals it, take that pair's letter, pointer moves past the match.
Lengths 20/36/40/52 (each length is a prefix of the 52 extract).

Canonical T/M/E axes reused verbatim from ROSTER2 batches 11-12:
  Transform T1 identity; T2 lowercase; T3 lowercase + 0->o;
            T4 O->0 first, then swapcase.
  Mirror    M0 as-is; M1 reversed.
  Encoding  E1 sha256(shaped); E2 sha256(mask-frame: first 6 of
            shaped tiled + '9vw04' + shaped tiled/truncated to 20
            + '9vw04' = 36 chars); E3 sha256(sha256(shaped)).
  Plus literal-WIF lane at length 52 (gate-failed counted, not
  oracle-checked), and token gates counted per shaped string
  (full token / repaired token / 'vw' bigram / v-and-w present;
  counts only, never used to suppress an oracle check).

OVERLAP AUDIT -- lanes deliberately NOT regenerated:
  check_074_greymap.py family A cont-fwd take-letter already ran,
  for sources O/M/G/N at lengths 20/36/40/52, sha256 of the exact
  uppercase unmirrored extract (= T1/M0/E1 here), and the literal
  WIF lane at 52 T1/M0. Those two lanes are EXCLUDED below for
  real/control_M/control_G/control_N (counted as excluded_overlap).
  074 had no shuffled source, so shuffled keeps them (its only
  asymmetry: +4 E1 offers, +1 literal gate evaluation).
  check_092_gen1.py explicitly did NOT regenerate the base scan:
  its standalone/frame36/extend52 lanes run on single-mutation
  scans (column-major, row-mirror traversal, reversed digit order,
  inclusive/restart pointer, take-offset, start-at-O, eligibility
  filters), agent-066 E/B/C/D picks -- never on this extract, at
  any length. Its transform/hash types on other strings are not
  overlap. 074's restart-fwd/cont-back/pair-take and 092's
  mutations belong to seats 122/123 and are not touched here.
  Everything generated below is therefore new: E2/E3 at T1/M0,
  E1/E2/E3 under T2-T4 and/or M1, literal WIF at 52 under
  T2-T4 and/or M1, the whole shuffled pipeline, token-gate census.

Known degeneracies (counted by harness as duplicates, not signal):
  T3 == T2 exactly on letter-only extracts (no '0' to repair);
  E2/M0 mask frame depends only on the first 20 chars, so lengths
  36/40/52 repeat the length-20 frame per transform; T4 == T2 on
  any extract containing no 'O'.

Controls, identical pipeline, counts separate, never merged:
  control_M / control_G / control_N: that letter's pair digits,
  reading order. control_shuffled: random.Random(20261211).shuffle
  of the grey digit list (ROSTER2 batches 11-12 convention).

Expected offers: per family 32 shaped strings (4 lengths x 4
transforms x 2 mirrors); encoding offers 92 (real/M/G/N, after
exclusion) or 96 (shuffled); literal gate evaluations 7 or 8.
Total encoding offers 464, literal offers <= 36, hard cap 20,000
oracle checks (real+controls), harness-enforced.

CI-only (workspace law: no local runs). Output is counts/hits
only; candidate strings, scalars and keys are never printed.
Exit code is harness.run(...): 0 = exhausted, hits 0; 2 = hit
(bare "HIT", reproduced privately from the deterministic order:
family real, control_M, control_G, control_N, control_shuffled;
within a family length 20/36/40/52 x transform T1-T4 x mirror
M0/M1 x encoding E1-E3, then literal-WIF gate at length 52).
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


def digits_for(letter):
    """Digit sequence of one letter's pairs, reading order."""
    digits = [digit for ltr, digit in PAIRS if ltr == letter]
    assert len(digits) == 20, "digit count"
    return digits


def scan(digits, length):
    """Continuous forward next-matching-digit scan, take letter."""
    out = []
    ptr = 0
    for k in range(length):
        d = digits[k % len(digits)]
        for step in range(525):
            idx = (ptr + step) % 525
            if PAIRS[idx][1] == d:
                break
        else:
            raise AssertionError("digit absent from grid")
        out.append(PAIRS[idx][0])
        ptr = (idx + 1) % 525
    extract = "".join(out)
    assert len(extract) == length, "extract length"
    assert extract.isalpha() and extract.isupper(), "extract shape"
    return extract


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


def family_runner(values, exclude_overlap):
    """Callable(harness) running all new lanes for one value source.

    exclude_overlap drops the T1/M0/E1 and 52-char T1/M0 literal
    lanes already run by check_074 for O/M/G/N sources.
    """
    assert len(values) == 20, "value count"
    extracts = {length: scan(values, length) for length in LENGTHS}
    assert extracts[52].startswith(extracts[20]), "prefix property"

    def run(h, family):
        shaped_count = 0
        encoding_offers = 0
        excluded_overlap = 0
        literal_gate_failed = 0
        literal_gate_passed = 0
        token_full = 0      # '9vw04' or repaired '9vwo4', any case
        token_bigram = 0    # 'vw', any case
        token_v_and_w = 0   # both letters present, any case
        for length in LENGTHS:
            for tname in TRANSFORMS:
                shaped0 = transform(extracts[length], tname)
                for mirror in MIRRORS:
                    shaped = shaped0 if mirror == "M0" \
                        else shaped0[::-1]
                    shaped_count += 1
                    lowered = shaped.lower()
                    if "9vw04" in lowered or "9vwo4" in lowered:
                        token_full += 1
                    if "vw" in lowered:
                        token_bigram += 1
                    if "v" in lowered and "w" in lowered:
                        token_v_and_w += 1
                    for encoding in ENCODINGS:
                        if exclude_overlap and tname == "T1" \
                                and mirror == "M0" \
                                and encoding == "E1":
                            excluded_overlap += 1
                            continue
                        encoding_offers += 1
                        check_encoding(h, family, shaped, encoding)
                    if length == 52:
                        if exclude_overlap and tname == "T1" \
                                and mirror == "M0":
                            excluded_overlap += 1
                        elif harness.literal_wif_scalar(shaped) \
                                is None:
                            literal_gate_failed += 1
                        else:
                            literal_gate_passed += 1
                            h.check_string(shaped, family,
                                           lanes=("wif",))
        assert shaped_count == 32, "shaped count"
        assert encoding_offers == (92 if exclude_overlap else 96), \
            "encoding offer count"
        assert literal_gate_failed + literal_gate_passed == \
            (7 if exclude_overlap else 8), "literal gate count"
        print("family={} shaped={} encoding_offers={} "
              "excluded_overlap={} literal_gate_failed={} "
              "literal_gate_passed={} token_full_gate={} "
              "token_bigram_gate={} token_v_and_w_gate={}".format(
                  family, shaped_count, encoding_offers,
                  excluded_overlap, literal_gate_failed,
                  literal_gate_passed, token_full, token_bigram,
                  token_v_and_w))

    return run


def main():
    grey = digits_for("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"

    shuffled = list(grey)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey), "shuffled is a permutation"

    # (values, exclude 074 overlap?) -- shuffled was never in 074.
    sources = OrderedDict([
        ("real", (grey, True)),
        ("control_M", (digits_for("M"), True)),
        ("control_G", (digits_for("G"), True)),
        ("control_N", (digits_for("N"), True)),
        ("control_shuffled", (shuffled, False)),
    ])
    runners = {name: family_runner(values, exclude)
               for name, (values, exclude) in sources.items()}

    # harness.run passes only the harness to each callable; bind the
    # family name per source, preserving insertion (generation) order.
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            runners[name], name))
        for name in sources)

    return harness.Harness(cap=20000).run(families)


if __name__ == "__main__":
    sys.exit(main())
