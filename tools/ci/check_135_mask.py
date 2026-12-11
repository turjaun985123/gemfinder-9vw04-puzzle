#!/usr/bin/env python3
"""Seat 135, batch 14, Round 2: passphrase forms of the mask frame.

Pre-registration: agents/ROSTER2.md batch 14, agent 135
("Passphrase forms of frame: separators, spaces, case, reversed,
mirrored; sha256 lane cap 20k"), with middles admitted under
agent-130 section 4 (exact-20, identity middle, paired controls,
transforms/separators/reversal belong to this seat).

Frame (canonical E2 shape, ROSTER2 batches 11-12):
    head6 + "9vw04" + middle20 + "9vw04"          (36 chars)
where head6 is the first 6 chars of the middle. Seat 132 owns
head-slot variants and seat 134 owns placements/lengths, so the
head and placement are NOT varied here; only the passphrase
*spelling* of the whole frame is.

Middles: 8 exact-20 mechanisms per digit source, in this order:
  1 next-matching cont-fwd, take letter        (130 Tier 1.1)
  2 next-matching restart-per-anchor, letter   (130 Tier 1.2)
  3 next-matching cont-back, take letter       (130 Tier 1.3)
  4 next-matching cont-fwd, next letter after  (130 Tier 1.4)
  5 per-anchor +(d+1), take letter             (130 Tier 1.5)
  6 per-anchor +(d-1), take letter             (130 Tier 1.6)
  7 char-level skip-d after anchor digit       (130 Tier 1.7)
  8 cursor-advance grid-letters, base 0, take-order (130 Tier 1.13)
Mechanisms 1-7 use the 074 definitions verbatim; 8 uses the
ROSTER2 batches 11-12 cursor definition (cursor starts at pool
index 0, advances by v+base modulo pool length, take at cursor).
No tiling: every middle is naturally exactly 20 chars.

Sources (identical pipeline, counts separate, never merged):
  real = grey O digits/anchors; control_M/G/N = that letter's
  digits/anchors; control_shuffled = Random(20261211).shuffle of
  the grey digits on the grey anchors (ROSTER2 convention).

Passphrase forms: 66 generated per middle, categories A-H in
generation order (see forms_of). A separator-joined segments
(11), B char-separated spelling (3), C grouped chunks (10),
D leading/trailing space/tab/newline affixes (6), E internal
space placements (4), F case + 0/O repair of the whole frame
(9), G reversed/mirrored forms (10), H combined separator x
case and reversed/case forms (13). 11+3+10+6+4+9+10+13 = 66.

Excluded as spent (counted, never offered): any generated form
equal to the plain frame or to its lowercase. The plain frame
under sha256 is the canonical E2 lane already run for these
scan families (121-123, and 075/092 frame work on their picks),
and the lowercase frame is exactly the T2-then-E2 string; a
degenerate form (e.g. O->o on a frame with no O, or a
palindromic middle reversed) must not smuggle either back in.
Seat 131 owns hash variants of the *plain* frame; here the hash
variants apply only to these changed spellings.

Lanes per offered form, in order: sha256, sha256d (harness
derive), blake2s-256 (digest as big-endian scalar, as in 092).
Expected offers: 5 sources x 8 middles x 66 forms x 3 lanes
= 7,920 minus 3 per excluded-spent form; hard cap 20,000 oracle
checks (real+controls), harness-enforced, truncated must be 0.
Duplicates (same middle from two mechanisms, coinciding forms)
are counted by the harness, not suppressed silently.

CI-only (workspace law: no local runs). Output is counts/hits
only; candidate strings, scalars and keys are never printed.
Exit code is harness.run(...): 0 = exhausted, hits 0; 2 = hit
(bare "HIT", reproduced privately from the deterministic order:
source real, M, G, N, shuffled; within a source middle mechanism
1-8, form categories A-H as generated, lanes sha256, sha256d,
blake2s).
"""
import hashlib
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
TOKEN = "9vw04"
FORMS_PER_MIDDLE = 66


def load_grid():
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
    return rows, pairs


ROWS, PAIRS = load_grid()
FLAT = "".join(ROWS)
PAIR_LETTERS = "".join(letter for letter, _d in PAIRS)


def source_data(letter):
    anchors = [i for i, (ltr, _d) in enumerate(PAIRS) if ltr == letter]
    digits = [PAIRS[i][1] for i in anchors]
    assert len(anchors) == 20, "anchor count"
    return digits, anchors


# ---------------------------------------------------------- middles
def scan_cont_fwd(digits, take_offset):
    out = []
    ptr = 0
    for d in digits:
        for step in range(525):
            idx = (ptr + step) % 525
            if PAIRS[idx][1] == d:
                break
        else:
            raise AssertionError("digit absent from grid")
        out.append(PAIRS[(idx + take_offset) % 525][0])
        ptr = (idx + 1) % 525
    return "".join(out)


def scan_restart(digits, anchors):
    out = []
    for anchor, d in zip(anchors, digits):
        for step in range(1, 526):
            idx = (anchor + step) % 525
            if PAIRS[idx][1] == d:
                break
        else:
            raise AssertionError("digit absent from grid")
        out.append(PAIRS[idx][0])
    return "".join(out)


def scan_cont_back(digits):
    out = []
    ptr = 524
    for d in digits:
        for step in range(525):
            idx = (ptr - step) % 525
            if PAIRS[idx][1] == d:
                break
        else:
            raise AssertionError("digit absent from grid")
        out.append(PAIRS[idx][0])
        ptr = (idx - 1) % 525
    return "".join(out)


def middles_of(digits, anchors):
    """The 8 exact-20 middles, mechanism order 1-8 (see docstring)."""
    assert len(digits) == 20 and len(anchors) == 20, "source shape"
    cursor = 0
    cursor_out = []
    for v in digits:  # mechanism 8: base 0, take-order, grid-letters
        cursor = (cursor + v) % 525
        cursor_out.append(PAIR_LETTERS[cursor])
    middles = [
        scan_cont_fwd(digits, 0),
        scan_restart(digits, anchors),
        scan_cont_back(digits),
        scan_cont_fwd(digits, 1),
        "".join(PAIRS[(a + d + 1) % 525][0]
                for a, d in zip(anchors, digits)),
        "".join(PAIRS[(a + d - 1) % 525][0]
                for a, d in zip(anchors, digits)),
        "".join(FLAT[(2 * a + 2 + d) % 1050]
                for a, d in zip(anchors, digits)),
        "".join(cursor_out),
    ]
    assert len(middles) == 8, "middle count"
    assert all(len(m) == 20 for m in middles), "middle length"
    return middles


# ------------------------------------------------------------- forms
def alternating(text, upper_first):
    out = []
    upper = upper_first
    for ch in text:
        if ch.isalpha():
            out.append(ch.upper() if upper else ch.lower())
            upper = not upper
        else:
            out.append(ch)
    return "".join(out)


def forms_of(middle):
    """66 passphrase spellings of the frame, categories A-H in order."""
    head = middle[:6]
    segments = [head, TOKEN, middle, TOKEN]
    frame = "".join(segments)
    assert len(frame) == 36, "frame length"
    forms = []

    # A: separator between the 4 segments (11).
    for sep in (" ", "-", "_", ".", "/", ":", "|", "#", "*",
                "\t", "\n"):
        forms.append(sep.join(segments))

    # B: spelled out char by char (3).
    for sep in (" ", "-", "_"):
        forms.append(sep.join(frame))

    # C: grouped chunks of the flat frame (5 sizes x 2 joiners).
    for size in (4, 5, 6, 9, 12):
        chunks = [frame[i:i + size]
                  for i in range(0, len(frame), size)]
        for joiner in (" ", "-"):
            forms.append(joiner.join(chunks))

    # D: leading/trailing whitespace affixes (6).
    for prefix, suffix in ((" ", ""), ("", " "), (" ", " "),
                           ("\n", ""), ("", "\n"), ("\t", "")):
        forms.append(prefix + frame + suffix)

    # E: internal space placements (4).
    forms.append("  ".join(segments))                 # double spaces
    forms.append(head + " " + TOKEN + middle + TOKEN)
    forms.append(head + TOKEN + " " + middle + " " + TOKEN)
    forms.append(head + " " + TOKEN + " " + middle + TOKEN)

    # F: case and 0/O repair of the whole frame (9).
    forms.append(frame.upper())
    forms.append(frame.swapcase())
    forms.append("".join(seg.capitalize() for seg in segments))
    forms.append(head.lower() + TOKEN.upper() + middle.lower()
                 + TOKEN.upper())
    forms.append(alternating(frame, True))
    forms.append(alternating(frame, False))
    forms.append(frame.replace("0", "o"))
    forms.append(frame.replace("O", "o"))
    forms.append(frame.replace("0", "o").replace("O", "o"))

    # G: reversed / mirrored (10). Segment-order-reversed with each
    # segment also reversed would equal frame[::-1], so it is not
    # generated as a separate form.
    rev_token = TOKEN[::-1]
    forms.append(frame[::-1])
    forms.append(TOKEN + middle + TOKEN + head)
    forms.append("".join(seg[::-1] for seg in segments))
    forms.append(frame + frame[::-1])                 # mirror double
    forms.append(frame[::-1] + frame)
    forms.append(head + TOKEN + middle[::-1] + TOKEN)
    forms.append(head[::-1] + TOKEN + middle + TOKEN)
    forms.append(head + rev_token + middle + rev_token)
    forms.append(head + rev_token + middle + TOKEN)
    forms.append(head + TOKEN + middle + rev_token)

    # H: combined forms (9 separator x case + 4 reverse/case).
    for sep in (" ", "-", "_"):
        joined = sep.join(segments)
        forms.append(joined.upper())
        forms.append(joined.swapcase())
        forms.append(joined.lower())
    forms.append(" ".join(segments)[::-1])
    forms.append("-".join(segments)[::-1])
    forms.append(frame[::-1].upper())
    forms.append(frame[::-1].lower())

    assert len(forms) == FORMS_PER_MIDDLE, "form count"
    return frame, forms


# -------------------------------------------------------------- run
def family_runner(digits, anchors):
    middles = middles_of(digits, anchors)

    def run(h, family):
        forms_offered = 0
        excluded_spent = 0
        for middle in middles:
            frame, forms = forms_of(middle)
            spent = (frame, frame.lower())
            for form in forms:
                if form in spent:
                    excluded_spent += 1
                    continue
                forms_offered += 1
                h.check_string(form, family,
                               lanes=("sha256", "sha256d"))
                scalar = int.from_bytes(
                    hashlib.blake2s(form.encode(),
                                    digest_size=32).digest(), "big")
                h.check_scalar(scalar, family)
        assert forms_offered + excluded_spent == \
            len(middles) * FORMS_PER_MIDDLE, "form accounting"
        print("family={} middles={} unique_middles={} "
              "forms_offered={} excluded_spent={} "
              "lane_offers={}".format(
                  family, len(middles), len(set(middles)),
                  forms_offered, excluded_spent, 3 * forms_offered))

    return run


def main():
    grey_digits, grey_anchors = source_data("O")
    assert "".join(str(d) for d in grey_digits) == GREY_DIGITS, \
        "grey digits"
    shuffled = list(grey_digits)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey_digits), \
        "shuffled is a permutation"

    sources = OrderedDict([
        ("real", (grey_digits, grey_anchors)),
        ("control_M", source_data("M")),
        ("control_G", source_data("G")),
        ("control_N", source_data("N")),
        ("control_shuffled", (shuffled, grey_anchors)),
    ])
    runners = {name: family_runner(digits, anchors)
               for name, (digits, anchors) in sources.items()}
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            runners[name], name))
        for name in sources)
    return harness.Harness(cap=20000).run(families)


if __name__ == "__main__":
    sys.exit(main())
