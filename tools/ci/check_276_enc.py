"""Seat 276 (batch 28): phonetic/word encodings of grid pairs, CI only.

Pre-registered in experiments/batch-28/agent-276.md BEFORE any CI run.
Not run locally (workspace law). Counts/hits only via harness.py;
no candidate string/scalar is ever printed.

Families: NATO / letter-name / pronounceable-syllable renderings of
pair sequences (whole grid readings, rows, columns, colour-letter
subsets, 12/24-pair windows), brainwallet hash lanes, a BIP39-like
PBKDF2 seed lane, token phonetic spellings, and controls (shuffled
pairs, rotated wrong codebook, letter/digit +1 transforms).
Real BIP39/PGP/Diceware wordlists are NOT embedded and NOT tested.
Cap 20000 EC checks (harness-enforced).
"""
import hashlib
import hmac
import os
import random
from collections import OrderedDict

import harness

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..")

NATO = {
    "A": "alfa", "B": "bravo", "C": "charlie", "D": "delta",
    "E": "echo", "F": "foxtrot", "G": "golf", "H": "hotel",
    "I": "india", "J": "juliett", "K": "kilo", "L": "lima",
    "M": "mike", "N": "november", "O": "oscar", "P": "papa",
    "Q": "quebec", "R": "romeo", "S": "sierra", "T": "tango",
    "U": "uniform", "V": "victor", "W": "whiskey", "X": "xray",
    "Y": "yankee", "Z": "zulu",
}
LETTER_NAME = {
    "A": "ay", "B": "bee", "C": "cee", "D": "dee", "E": "ee",
    "F": "ef", "G": "gee", "H": "aitch", "I": "eye", "J": "jay",
    "K": "kay", "L": "el", "M": "em", "N": "en", "O": "oh",
    "P": "pee", "Q": "cue", "R": "ar", "S": "ess", "T": "tee",
    "U": "yoo", "V": "vee", "W": "double-u", "X": "ex",
    "Y": "why", "Z": "zee",
}
DIGIT_WORD = ("zero", "one", "two", "three", "four",
              "five", "six", "seven", "eight", "nine")
# Pronounceable syllable code, bijective on pair value 0..259:
# 260 = 20 consonants x 13 vowel/diphthong sounds.
CONS = "bcdfghjklmnpqrstvwxz"          # 20
VOW = ("a", "e", "i", "o", "u", "ai", "ei", "oi",
       "au", "ou", "ia", "io", "ua")   # 13
assert len(CONS) == 20 and len(VOW) == 13 and len(NATO) == 26


def syllable(v):
    assert 0 <= v < 260
    return CONS[v // 13] + VOW[v % 13]


assert len({syllable(v) for v in range(260)}) == 260, "syllable code"


def load_pairs():
    with open(os.path.join(ROOT, "data", "grid.txt"),
              encoding="utf-8") as fh:
        rows = [ln.strip() for ln in fh if ln.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), "grid"
    grid = []
    for r in rows:
        row = []
        for i in range(0, 50, 2):
            assert r[i].isalpha() and r[i + 1].isdigit(), "pair shape"
            row.append((r[i], int(r[i + 1])))
        grid.append(row)
    return grid


GRID = load_pairs()
FLAT = [p for row in GRID for p in row]
assert len(FLAT) == 525, "pair count"


def sequences():
    """(name, pairs) whole-sequence readings; 10 core + rows + cols."""
    core = [
        ("row", FLAT),
        ("row_rev", FLAT[::-1]),
        ("col", [GRID[r][c] for c in range(25) for r in range(21)]),
        ("col_rev",
         [GRID[r][c] for c in range(24, -1, -1)
          for r in range(20, -1, -1)]),
        ("boust", [p for i, row in enumerate(GRID)
                   for p in (row if i % 2 == 0 else row[::-1])]),
        ("mirror", [p for row in GRID for p in row[::-1]]),
        ("grey_O", [p for p in FLAT if p[0] == "O"]),
        ("blue_MG", [p for p in FLAT if p[0] in "MG"]),
        ("lav_N", [p for p in FLAT if p[0] == "N"]),
        ("non_O", [p for p in FLAT if p[0] != "O"]),
    ]
    rows = [("row%d" % i, GRID[i]) for i in range(21)]
    cols = [("col%d" % c, [GRID[r][c] for r in range(21)])
            for c in range(25)]
    return core, rows + cols


CORE, ROWCOL = sequences()
WHOLE = CORE + ROWCOL
assert len(CORE) == 10 and len(WHOLE) == 56, "sequence census"


def render(pairs, kind, nato=None, digit_word=DIGIT_WORD):
    nato = NATO if nato is None else nato
    if kind == "nato_space":
        return " ".join("%s %s" % (nato[l], digit_word[d])
                        for l, d in pairs)
    if kind == "nato_hyphen_title":
        return "-".join("%s-%s" % (nato[l].title(),
                                   digit_word[d].title())
                        for l, d in pairs)
    if kind == "nato_digit_concat":
        return "".join("%s%d" % (nato[l].title(), d) for l, d in pairs)
    if kind == "nato_initials":
        return "".join(nato[l][0] + digit_word[d][0] for l, d in pairs)
    if kind == "digit_first":
        return " ".join("%s %s" % (digit_word[d], nato[l])
                        for l, d in pairs)
    if kind == "letter_name":
        return " ".join("%s %s" % (LETTER_NAME[l], digit_word[d])
                        for l, d in pairs)
    if kind == "pron_ld":      # value = letter*10 + digit
        return " ".join(syllable((ord(l) - 65) * 10 + d)
                        for l, d in pairs)
    if kind == "pron_dl":      # value = digit*26 + letter
        return " ".join(syllable(d * 26 + (ord(l) - 65))
                        for l, d in pairs)
    raise ValueError("render kind")  # our label, safe


RENDERINGS = ("nato_space", "nato_hyphen_title", "nato_digit_concat",
              "nato_initials", "digit_first", "letter_name",
              "pron_ld", "pron_dl")
SPACE_RENDERINGS = ("nato_space", "digit_first", "letter_name",
                    "pron_ld", "pron_dl")
WINDOW_RENDERINGS = ("nato_space", "pron_ld", "pron_dl")
LANES = ("sha256", "sha256d")


def bip39_like_scalars(text, salts):
    """PBKDF2-HMAC-SHA512 seed lane (BIP39-shaped, not a wordlist):
    seed[:32], seed[32:], BIP32 master left half, per salt."""
    for salt in salts:
        seed = hashlib.pbkdf2_hmac("sha512", text.encode(),
                                   salt.encode(), 2048, dklen=64)
        master = hmac.new(b"Bitcoin seed", seed,
                          hashlib.sha512).digest()
        for chunk in (seed[:32], seed[32:], master[:32]):
            yield int.from_bytes(chunk, "big")


def index_string(pairs, dl=False):
    """BIP39-like 11-bit indices: pack pair values base-260 into one
    integer, emit 11-bit groups (0..2047) as decimal words."""
    n = 0
    for l, d in pairs:
        v = d * 26 + (ord(l) - 65) if dl else (ord(l) - 65) * 10 + d
        n = n * 260 + v
    groups = []
    while n:
        groups.append(str(n & 0x7FF))
        n >>= 11
    return " ".join(groups[::-1] or ["0"])


def fam_whole(h):
    for _name, pairs in WHOLE:
        for kind in RENDERINGS:
            h.check_string(render(pairs, kind), "whole", LANES)


def fam_seed_lane(h):
    for _name, pairs in CORE:
        for kind in SPACE_RENDERINGS:
            text = render(pairs, kind)
            h.check_scalars(
                bip39_like_scalars(text, ("mnemonic",
                                          "mnemonic9vw04")),
                "seed_lane")


def fam_index(h):
    for _name, pairs in CORE:
        for dl in (False, True):
            h.check_string(index_string(pairs, dl), "index11", LANES)


def windows(pairs, step=1):
    for length in (12, 24):
        for start in range(0, len(pairs) - length + 1, step):
            yield pairs[start:start + length]


def fam_windows(h):
    for pairs in windows(FLAT):
        for kind in WINDOW_RENDERINGS:
            text = render(pairs, kind)
            h.check_string(text, "windows", ("sha256",))
            seed = hashlib.pbkdf2_hmac("sha512", text.encode(),
                                       b"mnemonic", 2048, dklen=64)
            h.check_scalar(int.from_bytes(seed[:32], "big"),
                           "windows")


def fam_token(h):
    choices = (("nine", "niner"), ("victor", "vee"),
               ("whiskey", "double-u", "doubleyou"),
               ("zero", "oh", "o"), ("four",))
    for a in choices[0]:
        for b in choices[1]:
            for c in choices[2]:
                for d in choices[3]:
                    for e in choices[4]:
                        words = (a, b, c, d, e)
                        for sep in (" ", "-", ""):
                            s = sep.join(words)
                            for form in (s, s.title()):
                                joiner = sep or " "
                                h.check_string(form, "token", LANES)
                                h.check_string(form + joiner + form,
                                               "token", LANES)


def fam_ctrl_shuffle(h):
    for i in range(10):
        pairs = list(FLAT)
        random.Random(2760 + i).shuffle(pairs)
        for kind in RENDERINGS:
            h.check_string(render(pairs, kind), "ctrl_shuffle", LANES)
        for win in windows(pairs, step=17):
            for kind in WINDOW_RENDERINGS:
                text = render(win, kind)
                h.check_string(text, "ctrl_shuffle", ("sha256",))
                seed = hashlib.pbkdf2_hmac("sha512", text.encode(),
                                           b"mnemonic", 2048,
                                           dklen=64)
                h.check_scalar(int.from_bytes(seed[:32], "big"),
                               "ctrl_shuffle")


def fam_ctrl_codebook(h):
    # Wrong codebook: each letter spoken as the NEXT letter's NATO
    # word, each digit as the next digit's word.
    nato_rot = {chr(65 + i): NATO[chr(65 + (i + 1) % 26)]
                for i in range(26)}
    digit_rot = tuple(DIGIT_WORD[(d + 1) % 10] for d in range(10))
    for _name, pairs in WHOLE:
        h.check_string(render(pairs, "nato_space", nato_rot,
                              digit_rot), "ctrl_codebook", LANES)
    for win in windows(FLAT):
        h.check_string(render(win, "nato_space", nato_rot, digit_rot),
                       "ctrl_codebook", ("sha256",))


def fam_ctrl_shift(h):
    for _name, pairs in WHOLE:
        shifted = [
            [(chr(65 + (ord(l) - 64) % 26), d) for l, d in pairs],
            [(l, (d + 1) % 10) for l, d in pairs],
        ]
        for sp in shifted:
            for kind in ("nato_space", "pron_ld"):
                h.check_string(render(sp, kind), "ctrl_shift", LANES)


def main():
    families = OrderedDict([
        ("whole", fam_whole),
        ("seed_lane", fam_seed_lane),
        ("index11", fam_index),
        ("windows", fam_windows),
        ("token", fam_token),
        ("ctrl_shuffle", fam_ctrl_shuffle),
        ("ctrl_codebook", fam_ctrl_codebook),
        ("ctrl_shift", fam_ctrl_shift),
    ])
    # Planned offers ~13.6k (see seat file); harness cap is the law.
    return harness.Harness(cap=20000).run(families)


if __name__ == "__main__":
    raise SystemExit(main())
