"""Seat 122, batch 13, Round 2: next-matching-digit scan, backward +
restart-per-anchor variants BEYOND seat 074's enumeration.

Pre-registration: agents/ROSTER2.md batch 13, seat 122. Mechanism
(agent 066 #1/A, author 2026-12-11 grey-map hint): read the source
digit sequence in order (cycling); each pick is the letter of the
next pair, in the scan direction, whose digit equals the next
source digit. Take = letter only (pair/digit/next-letter take
semantics are seat 123's partition; pair take was already run by
074). Continuous-forward is seat 121's partition and is not run.

Modes (6):
  CB      continuous backward from pair 524, digits forward
          (074 mode; only new lanes below are offered for it)
  CB-RD   continuous backward from pair 524, digits reversed (new)
  RF      restart-per-anchor forward, exclusive of the anchor,
          anchors/digits forward, cycling (074 mode; new lanes only)
  RB      restart-per-anchor backward, exclusive of the anchor (new;
          mirror of RF)
  RF-RA   restart-per-anchor forward, exclusive, anchors in reverse
          order, digits forward (new)
  RB-RA   restart-per-anchor backward, exclusive, anchors in reverse
          order, digits forward (new)
Inclusive restart-per-anchor is deliberately excluded as degenerate:
anchor k carries digit digits[k] by construction, so an inclusive
seek for digits[k] from anchor k always self-picks the anchor.
Restart extracts are period-20 (pick k depends only on k mod 20);
lengths >20 are tile-prefixes of the 20-pick base, distinct strings
but not independent evidence. Continuous-backward extracts are
nested prefixes across lengths, likewise not independent.

New lanes beyond 074 (which ran CB/RF x letter/pair x lengths
20/36/40/51/52 x exact-uppercase sha256 + literal-WIF gate only;
seat 092's transforms/frame covered forward mutations only, never
CB/RF/RB):
  Lengths    10, 20, 26, 32, 36, 40, 51, 52, 64 (10/26/32/64 new)
  Transform  T1 identity; T2 lowercase; T4 O->0 then swapcase
             (ROSTER2 canonical). T3 (lowercase + 0->o) is dropped:
             on a letter-only extract it is exactly T2.
  Mirror     M0 as-is; M1 reversed.
  Encoding   E1 sha256(extract); E3 sha256(sha256(extract)), at
             every length; E2 sha256(mask-frame: extract tiled to
             6 + '9vw04' + extract tiled/truncated to 20 + '9vw04')
             at length 20 only (at any length >=20 the frame uses
             the same first 6/20 chars, so other lengths would be
             exact duplicates). Plus literal-WIF gate at 51/52
             (gate failures counted and printed, not oracle-checked).
  Excluded   the exact 074 scalars: modes CB/RF x lengths
             20/36/40/51/52 x T1 x M0 x E1, and the same combo's
             literal-WIF gate. Everything else offered is new.

Controls, identical pipeline, counts reported separately:
  control_M / control_G / control_N
      that letter's 20 pair digits and anchors, reading order
  control_shuffled
      random.Random(20261211).shuffle of the grey digit list,
      anchors = the grey O anchors (digits shuffled, anchors fixed)

Accounting per family: 6 modes x 9 lengths x 6 transform/mirror x
2 encodings (E1/E3) = 648, + E2 6 modes x 6 at length 20 = 36,
- 10 excluded 074 scalars = 674 encoding offers; literal-WIF gate
attempts 6 x 2 lengths x 6 - 4 excluded = 68 (offers only on a
valid-shape pass, expected 0). Five families: 3,370 encoding
offers, far under the hard cap of 20,000 oracle checks
(real+controls), harness-enforced; truncated must be 0.

CI-only (workspace law: no local runs). Output is counts/hits only;
candidate strings, scalars and keys are never printed. Exit code
is harness.run(...): 0 = exhausted, hits 0; 2 = hit (bare "HIT",
reproduced privately from the deterministic generation order:
family real, control_M, control_G, control_N, control_shuffled;
within a family mode CB, CB-RD, RF, RB, RF-RA, RB-RA x length
ascending x transform T1/T2/T4 x mirror M0/M1 x encoding E1/E2/E3
(E2 at length 20 only), literal-WIF gate before encodings at
51/52, 074-excluded combos skipped).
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

MODES = ("CB", "CB-RD", "RF", "RB", "RF-RA", "RB-RA")
OLD_MODES = frozenset(("CB", "RF"))       # modes seat 074 already ran
LENGTHS = (10, 20, 26, 32, 36, 40, 51, 52, 64)
OLD_LENGTHS = frozenset((20, 36, 40, 51, 52))  # lengths 074 ran
TRANSFORMS = ("T1", "T2", "T4")           # T3 == T2 on letters, dropped
MIRRORS = ("M0", "M1")
ENCODINGS = ("E1", "E2", "E3")            # E2 at length 20 only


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


def source_data(letter):
    """(digits list[int], anchor pair indices), reading order."""
    anchors = [i for i, (ltr, _d) in enumerate(PAIRS) if ltr == letter]
    digits = [PAIRS[i][1] for i in anchors]
    assert len(anchors) == 20 and len(digits) == 20, "source size"
    return digits, anchors


def extract(mode, digits, anchors, length):
    """Letter-only next-matching-digit scan, `length` picks.

    Digits and anchors cycle with period 20. Restart seeks are
    exclusive of the anchor (step 1..525, wrapping); continuous
    backward starts at pair 524 and moves the pointer past each
    taken pair. Every digit 0-9 occurs in the grid, so a match
    always exists within one full loop.
    """
    if mode == "CB-RD":
        seq = digits[::-1]
    else:
        seq = digits
    anchor_seq = anchors[::-1] if mode in ("RF-RA", "RB-RA") else anchors
    out = []
    if mode in ("CB", "CB-RD"):
        ptr = 524
        for k in range(length):
            d = seq[k % len(seq)]
            for step in range(525):
                idx = (ptr - step) % 525
                if PAIRS[idx][1] == d:
                    break
            else:
                raise AssertionError("digit absent from grid")
            out.append(PAIRS[idx][0])
            ptr = (idx - 1) % 525
    else:
        direction = 1 if mode in ("RF", "RF-RA") else -1
        for k in range(length):
            d = seq[k % len(seq)]
            start = anchor_seq[k % len(anchor_seq)]
            for step in range(1, 526):
                idx = (start + direction * step) % 525
                if PAIRS[idx][1] == d:
                    break
            else:
                raise AssertionError("digit absent from grid")
            out.append(PAIRS[idx][0])
    result = "".join(out)
    assert len(result) == length and result.isalpha(), "extract shape"
    return result


def transform(s, name):
    if name == "T1":
        return s
    if name == "T2":
        return s.lower()
    if name == "T4":
        return s.replace("O", "0").swapcase()
    raise ValueError("unknown transform")  # name is ours, safe


def tile_to(s, length):
    reps = (length + len(s) - 1) // len(s)
    return (s * reps)[:length]


def mask_frame(extract20):
    """36 chars: head6 + '9vw04' + middle20 + '9vw04' (E2)."""
    frame = tile_to(extract20, 6) + "9vw04" + tile_to(extract20, 20) \
        + "9vw04"
    assert len(frame) == 36, "mask frame length"
    return frame


def is_074_exact(mode, length, tname, mirror):
    """True iff seat 074 already offered this exact string/lane."""
    return mode in OLD_MODES and length in OLD_LENGTHS \
        and tname == "T1" and mirror == "M0"


def family_runner(digits, anchors):
    """Callable(harness) running all modes/lanes for one source."""
    assert len(digits) == 20 and len(anchors) == 20, "source size"

    def run(h, family):
        offers = 0
        excluded_074 = 0
        literal_gate_failed = 0
        for mode in MODES:
            for length in LENGTHS:
                base = extract(mode, digits, anchors, length)
                for tname in TRANSFORMS:
                    shaped = transform(base, tname)
                    for mirror in MIRRORS:
                        s = shaped if mirror == "M0" else shaped[::-1]
                        old = is_074_exact(mode, length, tname, mirror)
                        # Literal-WIF lane, gated on 51/52 chars;
                        # the 074-exact combo's gate is not re-run.
                        if length in (51, 52):
                            if old:
                                excluded_074 += 1
                            elif harness.derive(s, "wif") is not None:
                                h.check_string(s, family, lanes=("wif",))
                            else:
                                literal_gate_failed += 1
                        for encoding in ENCODINGS:
                            if encoding == "E2" and length != 20:
                                continue
                            if old and encoding == "E1":
                                excluded_074 += 1
                                continue
                            offers += 1
                            if encoding == "E1":
                                h.check_string(s, family,
                                               lanes=("sha256",))
                            elif encoding == "E2":
                                h.check_string(mask_frame(s), family,
                                               lanes=("sha256",))
                            else:  # E3
                                h.check_string(s, family,
                                               lanes=("sha256d",))
        assert offers == 674, "encoding offer count"
        assert excluded_074 == 14, "074 exclusion count"
        print("family={} encoding_offers={} excluded_074={} "
              "literal_gate_failed={}".format(
                  family, offers, excluded_074, literal_gate_failed))

    return run


def main():
    grey, grey_anchors = source_data("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"

    shuffled = list(grey)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey), "shuffled is a permutation"

    sources = OrderedDict([
        ("real", (grey, grey_anchors)),
        ("control_M", source_data("M")),
        ("control_G", source_data("G")),
        ("control_N", source_data("N")),
        ("control_shuffled", (shuffled, grey_anchors)),
    ])
    runners = {name: family_runner(digits, anchors)
               for name, (digits, anchors) in sources.items()}

    # harness.run passes only the harness to each callable; bind the
    # family name per source, preserving insertion (generation) order.
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            runners[name], name))
        for name in sources)

    return harness.Harness(cap=20000).run(families)


if __name__ == "__main__":
    sys.exit(main())
