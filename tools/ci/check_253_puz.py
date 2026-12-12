#!/usr/bin/env python3
"""Seat 253, batch 26: brainwallet-native transcription formats (CI only).

Pre-registered in experiments/batch-26/agent-253.md. Phrase-first
brainwallet is already dead (seat 071: 1,343 visible-phrase rows under
SHA256; seat 182: KDF lanes over 10 author phrases; seat 184: encoding
tail over extracts/whole-grid concat+newline forms; seat 093: skip/
mirror/colour streams). The one unspent brainwallet-native slice is
FORMAT: how visible material is transcribed into a brainwallet box --
separator/unit/row-join choices for the grid, spaced colour streams,
whitespace variants of visible post/bio text, spaced token forms --
hashed through the lanes a common tool / paste accident produces:
SHA256(UTF-8) [bitaddress-style], SHA256(SHA256(UTF-8)),
SHA256(UTF-16LE), SHA256(UTF-16BE). No UTF-16 or spaced-pair lane
exists in any prior check script (grep, seat 253).

Families, deterministic order (strings x 4 lanes = offers):
  real_grid            12  sep {space,comma,tab} x unit {pair,char}
                            x row-join {newline,space}, whole grid
  real_streams         12  letter sets O / {M,G} / {M,G,N,O} x forms
                            {pairs spaced, pairs comma, digits spaced,
                            letters spaced}, grid order
  real_post            24  6 visible bases x whitespace variants
                            {trailing space, leading space, CRLF
                            suffix, widened first gap}
  real_token            4  spaced / repeated / newline / mask-grouped
  control_shuffled_grid 12 digit stream shuffled (seed 20261211, as
                            seats 182/184), letters unchanged, same 12
  control_streams      12  letter sets M / G / N, same 4 forms
  control_post          6  word-reversed visible bases, identity form
Total strings 82, offers <= 328 << cap 20,000; truncated must be 0.
Controls run the identical pipeline, reported separately, never merged.
Output counts/hits only (harness): no string, scalar or key printed.
Exit 0 = exhausted hits 0; 2 = bare HIT/RELATION_HIT from harness.
Not run locally by its author (workspace law: CI is the judge).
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
CAP = 20000
SHUFFLE_SEED = 20261211
TOKEN = "9vw04"
MASK = "******" + TOKEN + "*" * 20 + TOKEN

BASES = (
    "I love Bitcoin. I hope you enjoy my puzzle :)",
    "Today I wanted to do something special.",
    "Everything for the private key can be found within this message.",
    "I don't really like rainbows",
    "just your Brian",
    TOKEN,
)


def load_rows():
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), \
        "grid shape"
    return rows


ROWS = load_rows()
PAIRS = [(row[i], row[i + 1]) for row in ROWS for i in range(0, 50, 2)]
assert len(PAIRS) == 525, "pair count"


def grid_formats(rows):
    """12 transcription formats, pre-registered order."""
    out = []
    for sep in (" ", ",", "\t"):
        for unit in ("pair", "char"):
            for rowjoin in ("\n", " "):
                lines = []
                for row in rows:
                    if unit == "pair":
                        toks = [row[i:i + 2] for i in range(0, 50, 2)]
                    else:
                        toks = list(row)
                    lines.append(sep.join(toks))
                out.append(rowjoin.join(lines))
    assert len(out) == 12, "grid format count"
    return out


def shuffled_rows():
    digits = [d for _ltr, d in PAIRS]
    random.Random(SHUFFLE_SEED).shuffle(digits)
    pairs = [(PAIRS[i][0], digits[i]) for i in range(len(PAIRS))]
    return ["".join(ltr + d for ltr, d in pairs[r * 25:(r + 1) * 25])
            for r in range(21)]


def stream_formats(letters):
    """4 spaced-stream forms for one letter set, grid order."""
    sel = [(ltr, d) for ltr, d in PAIRS if ltr in letters]
    assert sel, "empty stream"
    return [
        " ".join(ltr + d for ltr, d in sel),
        ",".join(ltr + d for ltr, d in sel),
        " ".join(d for _ltr, d in sel),
        " ".join(ltr for ltr, _d in sel),
    ]


def widened_gap(text):
    if ". " in text:
        return text.replace(". ", ".  ", 1)
    if " " in text:
        return text.replace(" ", "  ", 1)
    return text  # token base: duplicate by construction, deduped


def post_variants():
    out = []
    for base in BASES:
        out.extend([base + " ", " " + base, base + "\r\n",
                    widened_gap(base)])
    assert len(out) == 24, "post variant count"
    return out


def token_forms():
    return [
        " ".join(TOKEN),
        TOKEN + " " + TOKEN,
        TOKEN + "\n" + TOKEN,
        MASK[:6] + " " + TOKEN + " " + MASK[11:31] + " " + TOKEN,
    ]


def lane_scalars(text):
    """4 tool/paste lanes, pre-registered order; BE scalars."""
    raw = text.encode("utf-8")
    digests = (
        hashlib.sha256(raw).digest(),
        hashlib.sha256(hashlib.sha256(raw).digest()).digest(),
        hashlib.sha256(text.encode("utf-16-le")).digest(),
        hashlib.sha256(text.encode("utf-16-be")).digest(),
    )
    return [int.from_bytes(d, "big") for d in digests]


def make_runner(strings, expected, family):
    assert len(strings) == expected, "family string count"

    def run(h):
        for text in strings:
            for scalar in lane_scalars(text):
                h.check_scalar(scalar, family)
    return run


def main():
    # Lane sanity on a public constant only; no candidate material.
    assert hashlib.sha256(b"").hexdigest().startswith("e3b0c442"), \
        "sha256 empty vector"
    assert len(" ".join(ltr + d for ltr, d in PAIRS)) == 1574, \
        "spaced-pair length"
    assert len(BASES[0].encode("utf-16-le")) == 2 * len(BASES[0]), \
        "utf16 length"

    families = OrderedDict()
    specs = (
        ("real_grid", grid_formats(ROWS), 12),
        ("real_streams",
         stream_formats({"O"}) + stream_formats({"M", "G"})
         + stream_formats({"M", "G", "N", "O"}), 12),
        ("real_post", post_variants(), 24),
        ("real_token", token_forms(), 4),
        ("control_shuffled_grid", grid_formats(shuffled_rows()), 12),
        ("control_streams",
         stream_formats({"M"}) + stream_formats({"G"})
         + stream_formats({"N"}), 12),
        ("control_post",
         [" ".join(base.split()[::-1]) for base in BASES], 6),
    )
    total_strings = 0
    for name, strings, expected in specs:
        families[name] = make_runner(strings, expected, name)
        total_strings += expected
    assert total_strings == 82, "total string count"
    assert total_strings * 4 <= CAP, "offer bound"
    print("strings=%d offers_bound=%d cap=%d"
          % (total_strings, total_strings * 4, CAP))
    return harness.Harness(cap=CAP).run(families)



if __name__ == "__main__":
    sys.exit(main())
