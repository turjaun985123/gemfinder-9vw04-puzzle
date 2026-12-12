#!/usr/bin/env python3
"""Seat 278, batch 28: musical/keyboard encodings (CI only).

Pre-registered in experiments/batch-28/agent-278.md. No author hint
mentions music, piano, typing, or a keyboard layout; this is a capped
residual sweep of the casual-author-plausible forms only:

  musical   note+octave pairs (A-G subsequence; all letters mod 7),
            note-name / MIDI-number / solfege / interval text forms,
            one SHA256-of-MIDI-bytes scalar per stream. Control:
            every note rotated one step in A-G (matched counts).
  vpiano    two common computer-keyboard piano mappings (home-row
            chromatic; top-row white keys + digit black keys),
            note-name / MIDI text forms. Controls: +1 semitone
            transpose (matched) and shuffled-digit grid (top row).
  keyboard  QWERTY neighbour shift (left/right/up/down, edge keys
            unchanged) of grid/token/mask/rainbow phrase/bio, plus
            shift-key symbol/case toggle of token/mask/grid.
            Controls: Colemak + Dvorak layouts, shuffled-digit grid,
            unshifted originals.
  windows   every 51/52-char window of the shifted-grid and
            note-name streams offered as a literal WIF (shape and
            checksum gated inside the harness before any EC work).

Non-window offers: 133 strings (SHA256 lane) + 4 byte-hash scalars
= 137, far under the 20,000 EC cap; truncated must be 0. Window
offers are bounded by WINDOW_CAP and printed as counts only; only
checksum-valid WIF windows consume EC checks. Output is counts/hits
only via the harness. Not run locally by its author (workspace law:
CI is the judge). Exit 0 = exhausted hits 0; 2 = bare HIT /
RELATION_HIT from the harness.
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
WINDOW_CAP = 60000
SHUFFLE_SEED = 20261211
TOKEN = "9vw04"
MASK = "******" + TOKEN + "*" * 20 + TOKEN
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"


def load_rows():
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), \
        "grid shape"
    return rows


ROWS = load_rows()
PAIRS = [(row[i], row[i + 1]) for row in ROWS for i in range(0, 50, 2)]
assert len(PAIRS) == 525, "pair count"
assert "".join(ltr for ltr, _d in PAIRS[:26]) == CYCLE, "letter cycle"
GRID_FLAT = "".join(ROWS)
GRID_NL = "\n".join(ROWS)


def shuffled_pairs():
    digits = [d for _ltr, d in PAIRS]
    random.Random(SHUFFLE_SEED).shuffle(digits)
    return [(PAIRS[i][0], digits[i]) for i in range(len(PAIRS))]


SHUF_PAIRS = shuffled_pairs()
SHUF_FLAT = "".join(ltr + d for ltr, d in SHUF_PAIRS)
SHUF_NL = "\n".join(
    "".join(ltr + d for ltr, d in SHUF_PAIRS[r * 25:(r + 1) * 25])
    for r in range(21))

# --- Musical note+octave streams -----------------------------------
NOTES = "ABCDEFG"
SEMITONE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
SOLFEGE = {"C": "do", "D": "re", "E": "mi", "F": "fa", "G": "sol",
           "A": "la", "B": "ti"}


def midi_of(note, digit):
    return 12 * (int(digit) + 1) + SEMITONE[note]  # C4 = 60, A4 = 69


assert midi_of("C", "4") == 60 and midi_of("A", "4") == 69, "midi anchor"


def note_stream(kind, rotate):
    """List of (note, digit). rotate=1 is the matched control."""
    out = []
    for ltr, d in PAIRS:
        if kind == "subseq":
            if ltr not in NOTES:
                continue
            note = ltr
        else:  # mod7: every letter folds onto A-G
            note = NOTES[(ord(ltr) - 65) % 7]
        if rotate:
            note = NOTES[(NOTES.index(note) + 1) % 7]
        out.append((note, d))
    return out


def musical_forms(stream):
    """8 text forms, pre-registered order."""
    names = [n + d for n, d in stream]
    midis = [midi_of(n, d) for n, d in stream]
    sol = [SOLFEGE[n] + d for n, d in stream]
    ivals = [(midis[i + 1] - midis[i]) % 12
             for i in range(len(midis) - 1)]
    return [
        "".join(names),
        " ".join(names),
        " ".join(str(m) for m in midis),
        "".join(str(m) for m in midis),
        "".join(sol),
        " ".join(sol),
        "".join(str(v) for v in ivals),
        " ".join(str(v) for v in ivals),
    ]


MUS_STREAMS = [
    ("mus_subseq_real", note_stream("subseq", 0)),
    ("mus_mod7_real", note_stream("mod7", 0)),
    ("mus_subseq_control", note_stream("subseq", 1)),
    ("mus_mod7_control", note_stream("mod7", 1)),
]
assert len(MUS_STREAMS[1][1]) == 525, "mod7 stream length"
assert len(MUS_STREAMS[0][1]) == len(MUS_STREAMS[2][1]) > 0, \
    "subseq control matched"

# --- Virtual-piano keyboard mappings -------------------------------
HOME_PIANO = {"A": 60, "W": 61, "S": 62, "E": 63, "D": 64, "F": 65,
              "T": 66, "G": 67, "Y": 68, "H": 69, "U": 70, "J": 71,
              "K": 72, "O": 73, "L": 74, "P": 75}
TOP_PIANO = {"Q": 60, "2": 61, "W": 62, "3": 63, "E": 64, "R": 65,
             "5": 66, "T": 67, "6": 68, "Y": 69, "7": 70, "U": 71,
             "I": 72, "9": 73, "O": 74, "0": 75, "P": 76}
NOTE_NAMES = ("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A",
              "A#", "B")


def vp_home(pairs):
    return [HOME_PIANO[ltr] for ltr, _d in pairs if ltr in HOME_PIANO]


def vp_top(flat):
    return [TOP_PIANO[c] for c in flat if c in TOP_PIANO]


def vp_forms(midis):
    names = [NOTE_NAMES[m % 12] + str(m // 12 - 1) for m in midis]
    return ["".join(names), " ".join(names),
            " ".join(str(m) for m in midis)]


VP_STREAMS = [
    ("vp_home_real", vp_home(PAIRS)),
    ("vp_top_real", vp_top(GRID_FLAT)),
    ("vp_home_control", [m + 1 for m in vp_home(PAIRS)]),
    ("vp_top_control", [m + 1 for m in vp_top(GRID_FLAT)]),
    ("vp_top_shuffled_control", vp_top(SHUF_FLAT)),
]
assert all(len(s) > 0 for _n, s in VP_STREAMS), "vp streams nonempty"

# --- Keyboard neighbour shift --------------------------------------
LAYOUTS = {
    "qwerty": ["`1234567890-=", "qwertyuiop[]\\",
               "asdfghjkl;'", "zxcvbnm,./"],
    "colemak": ["1234567890-=", "qwfpgjluy;[]\\",
                "arstdhneio'", "zxcvbkm,./"],
    "dvorak": ["1234567890[]", "',.pyfgcrl/=",
               "aoeuidhtns-", ";qjkxbmwvz"],
}
DIRECTIONS = ("left", "right", "up", "down")


def shift_char(ch, rows, direction):
    low = ch.lower()
    for r, row in enumerate(rows):
        c = row.find(low)
        if c < 0:
            continue
        tr, tc = r, c
        if direction == "left":
            tc = c - 1
        elif direction == "right":
            tc = c + 1
        elif direction == "up":
            tr = r - 1
        else:
            tr = r + 1
        if not (0 <= tr < len(rows)) or not (0 <= tc < len(rows[tr])):
            return ch  # edge key: unchanged, length preserved
        out = rows[tr][tc]
        return out.upper() if ch.isupper() and out.isalpha() else out
    return ch


def shift_text(text, layout, direction):
    rows = LAYOUTS[layout]
    return "".join(shift_char(ch, rows, direction) for ch in text)


# Public anchor from seat 020: QWERTY left-shift of the token.
assert shift_text(TOKEN, "qwerty", "left") == "8cq93", "shift anchor"

KB_SOURCES = [GRID_FLAT, GRID_NL, TOKEN, MASK,
              "I don't really like rainbows",
              "I love Bitcoin. I hope you enjoy my puzzle :)"]


def kb_strings(layouts, sources):
    return [shift_text(src, layout, direction)
            for layout in layouts for src in sources
            for direction in DIRECTIONS]


SHIFT_SYMBOLS = dict(zip("1234567890", "!@#$%^&*()"))


def shift_key(text):
    return "".join(SHIFT_SYMBOLS.get(ch, ch.swapcase()) for ch in text)


# --- Family assembly ------------------------------------------------
def string_family(strings, expected):
    assert len(strings) == expected, "family string count"

    def run(h):
        h.check_strings(strings, run.family, lanes=("sha256",))
    return run


def window_family(texts):
    """Offer every 51/52-char window as a literal WIF; counts only."""

    def run(h):
        offered = 0
        for text in texts:
            for length in (51, 52):
                for i in range(len(text) - length + 1):
                    offered += 1
                    h.check_string(text[i:i + length], run.family,
                                   lanes=("wif",))
        print("windows family=%s offered=%d" % (run.family, offered))
    return run


def window_bound(texts):
    return sum(max(0, len(t) - 50) + max(0, len(t) - 51)
               for t in texts)


def main():
    families = OrderedDict()

    def add(name, runner):
        runner.family = name
        families[name] = runner

    # Musical: 4 streams x 8 forms = 32 strings + 4 byte-hash scalars.
    mus_strings = []
    for _name, stream in MUS_STREAMS:
        mus_strings.extend(musical_forms(stream))
    add("musical_strings", string_family(mus_strings, 32))

    def mus_bytes(h):
        for _name, stream in MUS_STREAMS:
            raw = bytes(midi_of(n, d) for n, d in stream)
            scalar = int.from_bytes(hashlib.sha256(raw).digest(),
                                    "big")
            h.check_scalar(scalar, "musical_bytes")
    add("musical_bytes", mus_bytes)

    # Virtual piano: 5 streams x 3 forms = 15 strings.
    vp_strings = []
    for _name, midis in VP_STREAMS:
        vp_strings.extend(vp_forms(midis))
    add("vpiano_strings", string_family(vp_strings, 15))

    # Keyboard shift: QWERTY real 24; layout controls 48;
    # shuffled-digit grid control 8.
    add("kb_qwerty_real",
        string_family(kb_strings(["qwerty"], KB_SOURCES), 24))
    add("kb_layout_controls",
        string_family(kb_strings(["colemak", "dvorak"], KB_SOURCES),
                      48))
    add("kb_shuffled_control",
        string_family(kb_strings(["qwerty"], [SHUF_FLAT, SHUF_NL]), 8))

    # Shift-key toggle: 3 real + 3 unshifted controls.
    add("kb_shiftkey_real",
        string_family([shift_key(t) for t in (TOKEN, MASK, GRID_FLAT)],
                      3))
    add("kb_shiftkey_control",
        string_family([TOKEN, MASK, GRID_FLAT], 3))

    # Literal-WIF windows over shifted grids and note-name streams.
    kb_grid_real = [shift_text(GRID_FLAT, "qwerty", d)
                    for d in DIRECTIONS]
    kb_grid_ctrl = [shift_text(GRID_FLAT, layout, d)
                    for layout in ("colemak", "dvorak")
                    for d in DIRECTIONS]
    mus_names_real = ["".join(n + d for n, d in s)
                      for _n, s in MUS_STREAMS[:2]]
    mus_names_ctrl = ["".join(n + d for n, d in s)
                      for _n, s in MUS_STREAMS[2:]]
    vp_names_real = [vp_forms(m)[0] for _n, m in VP_STREAMS[:2]]
    vp_names_ctrl = [vp_forms(m)[0] for _n, m in VP_STREAMS[2:]]
    window_sets = [
        ("win_kb_real", kb_grid_real),
        ("win_kb_control", kb_grid_ctrl),
        ("win_musical_real", mus_names_real),
        ("win_musical_control", mus_names_ctrl),
        ("win_vpiano_real", vp_names_real),
        ("win_vpiano_control", vp_names_ctrl),
    ]
    bound = sum(window_bound(texts) for _n, texts in window_sets)
    assert bound <= WINDOW_CAP, "window cap"
    print("strings=133 byte_scalars=4 offers=137 cap=%d "
          "window_bound=%d window_cap=%d" % (CAP, bound, WINDOW_CAP))
    for name, texts in window_sets:
        add(name, window_family(texts))

    return harness.Harness(cap=CAP).run(families)


if __name__ == "__main__":
    sys.exit(main())
