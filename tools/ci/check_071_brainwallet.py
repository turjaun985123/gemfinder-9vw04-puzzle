"""Seat 071 CI check: brainwallet passphrase lists v1 + v2.

Implements exactly the pre-registered generators in
experiments/batch-04/agent-032.md (v1, 592 generated rows) and
experiments/batch-05/agent-049.md (v2, 751 generated rows).

Construction: k = SHA256(UTF-8 bytes of candidate), interpreted
big-endian; a hit is pubkey_compressed(k) == TARGET_PUB, using
tools/verify.py in-process. Candidates are deduplicated by exact
UTF-8 bytes in generation order (v1 before v2, so v1 keeps priority
on duplicates, per agent 049).

Output discipline (seat 071 order, stricter than the earlier
hit-prints-ID rule): this script prints ONLY generated / unique /
hits counts, total and per group. It never prints a candidate
string, a digest, a scalar, or a candidate ID, hit or not. A hit
changes only the hits counts; follow-up is the owner's, in chat.

CI only: do not run locally (workspace law). Coordinator wires the
workflow.
"""

import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
ROOT = TOOLS.parent
sys.path.insert(0, str(TOOLS))

from verify import N, TARGET_PUB, pubkey_compressed  # noqa: E402

# Exact non-ASCII code points (agent 032 canonicalisation rule 2,
# agent 049 additions), written as escapes so no retyped glyph can
# silently differ: U+2019, U+2248, U+2B07+U+FE0F, U+1F60A, U+1F308,
# U+2026.
CURLY = "\u2019"
APPROX = "\u2248"
ARROW = "\u2b07\ufe0f"
SMILE = "\U0001f60a"
RAINBOW = "\U0001f308"
ELLIPSIS = "\u2026"


def strip_terminal_period(text):
    if text.endswith("."):
        return text[:-1]
    return text


def swap_apostrophes(text):
    # Simultaneous U+2019 <-> U+0027 swap (str.translate is one pass).
    return text.translate({0x2019: 0x0027, 0x0027: 0x2019})


def delete_apostrophes(text):
    return text.replace(CURLY, "").replace("'", "")


def mirror(text):
    # Reverse by Unicode code point (agent 032 transform T6).
    return text[::-1]


def phrase_transforms(base):
    """Transform set T: 9 rows per base, in pre-registered order."""
    return [
        base,                                            # T0 identity
        strip_terminal_period(base),                     # T1
        base.lower(),                                    # T2
        base.upper(),                                    # T3
        swap_apostrophes(base),                          # T4
        delete_apostrophes(base),                        # T5
        mirror(base),                                    # T6
        strip_terminal_period(base).lower(),             # T7 = T1 then T2
        strip_terminal_period(swap_apostrophes(base)),   # T8 = T4 then T1
    ]


def atom_transforms(base):
    """Transform set U: 5 rows per base, in pre-registered order."""
    return [
        base,           # identity
        base.lower(),   # lowercase
        base.upper(),   # uppercase
        mirror(base),   # mirror
        base + "\n",    # identity + LF
    ]


def expand(bases, transform):
    rows = []
    for base in bases:
        rows.extend(transform(base))
    return rows


# ---------------------------------------------------------------- v1
# Agent 032, groups G1-G5. Bases verbatim, in pre-registered order.

G1_BASES = [
    "9vw04",
    "9VW04",
    "9vwo4",
    "9vw049vw04",
    "9vw04 9vw04",
    "******9vw04********************9vw04",
    "0.02",
    "0.02 bitcoin",
    "0.02 Bitcoin",
    "$2,000.00",
    "2000",
    "2,000",
    "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v",
    "GemfinderOfX",
    "gemfinderofx",
    "@GemfinderOfX",
    "IrrationalLibs",
    "Bitcoin",
    "bitcoin",
]

G2_BASES = [
    "Today I wanted to do something special.",
    "I" + CURLY + "ve been in Bitcoin for many years now.",
    "And I" + CURLY + "ve loved it.",
    "I" + CURLY + "ve loved it.",
    "I want to have you all the chance to win 0.02 bitcoin " + APPROX
    + " $2,000.00 best of luck to you all.",
    "I want to have you all the chance to win",
    "best of luck to you all.",
    "Everything for the private key can be found within this message.",
    "Everything for the private key",
    "Address" + ARROW + " showing proof of funds.",
    "Address" + ARROW + " showing proof of funds. 9vw04",
    "Address showing proof of funds.",
    "showing proof of funds",
    "proof of funds",
    "private key",
    "do something special",
    "chance to win",
    "I love Bitcoin.",
    "I hope you enjoy my puzzle :)",
    "I love Bitcoin. I hope you enjoy my puzzle :)",
    "I want to have you all the chance to win 0.02 bitcoin"
    " $2,000.00 best of luck to you all.",
]


def g3_rows():
    p1 = (
        "Today I wanted to do something special. I" + CURLY
        + "ve been in Bitcoin for many years now. And I" + CURLY
        + "ve loved it. I want to have you all the chance to win"
        " 0.02 bitcoin " + APPROX + " $2,000.00 best of luck to you"
        " all. Everything for the private key can be found within"
        " this message."
    )
    p1_straight = p1.replace(CURLY, "'")
    line2 = "Address" + ARROW + " showing proof of funds. 9vw04"
    line3 = "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v"
    full = p1 + "\n\n" + line2 + "\n\n" + line3
    return [
        full,
        full + "\n",
        p1_straight + "\n\n" + line2 + "\n\n" + line3,
        p1 + "\n" + line2 + "\n" + line3,
        p1 + " " + line2 + " " + line3,
        p1 + "\n\n" + line2,
        p1,
        p1_straight,
    ]


G4_BASES = [
    "I don't really like rainbows.",
    "I don't like rainbows.",
    "Everything else is in the post",
    "All the clues are in the post",
    "you just aren't looking hard enough.",
    "Every word is a clue",
    "look in the mirror",
    "sometimes you just need to look in the mirror",
    "It's there you just need to find the small thing everybody"
    " has overlooked so far",
    "just your Brian",
    "Nope just your Brian and everything in the post",
    "baby step giant step",
    "Daniel shanks",
    "Daniel Shanks",
    "Rainbow table my friend " + SMILE,
    "Rainbow table",
    "Rainbow table my friend",
    "I don't like rainbows is a hit",
    "the spelling is incorrect on purpose",
    "The main idea of this is not taking things at face value.",
    "Grind",
    "Brian",
    "brain",
    "WIF",
]


def g5_rows():
    rows = []
    for base in G2_BASES:
        rows.append("9vw04 " + base)
        rows.append(base + " 9vw04")
        rows.append("9vw04" + base)
        rows.append(base + "9vw04")
    return rows


# ---------------------------------------------------------------- v2
# Agent 049, groups E1-E4. Bases verbatim, in pre-registered order.


def e1_rows():
    grid_path = ROOT / "data" / "grid.txt"
    text = grid_path.read_text(encoding="utf-8")
    rows = text.splitlines()
    # Shape assertions required by agent 049: abort on mismatch
    # rather than generate from a different transcription. The
    # message carries no candidate material.
    if len(rows) != 21:
        raise SystemExit("grid shape mismatch: row count")
    for row in rows:
        if len(row) != 50:
            raise SystemExit("grid shape mismatch: row length")
        for index, char in enumerate(row):
            if index % 2 == 0 and not char.isalpha():
                raise SystemExit("grid shape mismatch: alternation")
            if index % 2 == 1 and not char.isdigit():
                raise SystemExit("grid shape mismatch: alternation")
    if not rows[0].startswith("T9"):
        raise SystemExit("grid shape mismatch: first row prefix")

    whole = "".join(rows)
    columns = ["".join(row[j] for row in rows) for j in range(50)]
    column_major = "".join(columns)
    letters = "".join(char for char in whole if char.isalpha())
    digits = "".join(char for char in whole if char.isdigit())
    swapped_pairs = "".join(
        whole[i + 1] + whole[i] for i in range(0, len(whole), 2)
    )
    distinct_letters = "".join(dict.fromkeys(letters))
    lf_joined = "\n".join(rows)

    generated = [
        whole,                                  # W01
        lf_joined,                              # W02
        lf_joined + "\n",                       # W03
        mirror(whole),                          # W04
        "".join(reversed(rows)),                # W05
        "".join(mirror(row) for row in rows),   # W06
        column_major,                           # W07
        mirror(column_major),                   # W08
        letters,                                # W09
        digits,                                 # W10
        mirror(letters),                        # W11
        mirror(digits),                         # W12
        whole.lower(),                          # W13
        letters.lower(),                        # W14
        swapped_pairs,                          # W15
        distinct_letters,                       # W16
        distinct_letters.lower(),               # W17
    ]
    for row in rows:
        generated.append(row)
        generated.append(row.lower())
        generated.append(mirror(row))
    for column in columns:
        generated.append(column)
        generated.append(column.lower())
        generated.append(mirror(column))
    return generated


E2_BASES = [
    "Remember everything and I mean everything",
    "Every word is a clue sometimes you just need to look in"
    " the mirror",
    "Remember everything and I mean everything. Every word is a"
    " clue sometimes you just need to look in the mirror",
    "THE FACE YOU MAKE WHEN PPL OVERLOOK THE OBVIOUS",
    "PPL OVERLOOK THE OBVIOUS",
    "All 5 of these numbers and letters appear 2 times in the"
    " private key example",
    "private key example",
    "Yes it is a WIF and it may not seem possible but I can assure"
    " you that it is 100% possible",
    "another hit was a imagine of Daniel shanks",
    "Daniel shanks the creator of 'baby step giant step'",
    "trust me that's very important here",
    "Also the last hint.",
    "The Bitcoin is still there. All the clues are too. Grind",
    "The Bitcoin is still there",
    "All the clues are too",
    "Every Nth character has something to say there could be a"
    " fixed interval skip cipher hidden in the sequence",
    "Every Nth character has something to say",
    "fixed interval skip cipher",
    "skip cipher",
    "Yes it is a 0 ( zero ) not a 'o' and yes it appears as is"
    " in the WIF",
    "it appears as is in the WIF",
    "Everything I've said and wrote has a reason even if"
    " technically not 'correct'",
    "not taking things at face value",
    "the main thing is utility of the repeated hints " + RAINBOW,
    "utility of the repeated hints " + RAINBOW,
    "a little bit of understanding with math would be helpful"
    " (ai can do it if you couldn't)",
    "the small thing everybody has overlooked so far",
    "All the clues are in the post" + ELLIPSIS
    + " you just aren't looking hard enough.",
]

E3_BASES = [
    "just your brain",
    "Nope just your brain and everything in the post",
    "brain and everything in the post",
    "Brian and everything in the post",
    "brainwallet",
    "brain wallet",
    "Brianwallet",
    "Brian wallet",
    "I don't like rainbows is a hint",
    "another hint was a imagine of Daniel shanks",
    "another hit was an image of Daniel shanks",
    "another hint was an image of Daniel shanks",
    "an image of Daniel shanks",
    "a image of Daniel shanks",
    "image of Daniel shanks",
    "imagine of Daniel shanks",
    "baby-step giant-step",
    "baby-step giant step",
    "BSGS",
    "THE FACE YOU MAKE WHEN PEOPLE OVERLOOK THE OBVIOUS",
]

E4_ATOM_BASES = [
    "rainbow",
    "rainbows",
    RAINBOW,
    "BINGO",
    "#",
]

E4_PARTNERS = [
    "rainbow",
    "rainbows",
    "Rainbow",
    "Rainbows",
    "rainbow table",
    "Rainbow table",
    "I don't like rainbows",
    "I don't really like rainbows",
    RAINBOW,
    "Brian",
    "brain",
    "brainwallet",
    "WIF",
    "mirror",
    "Grind",
    "BINGO",
]


def e4_rows():
    rows = expand(E4_ATOM_BASES, atom_transforms)
    for partner in E4_PARTNERS:
        rows.append("9vw04 " + partner)
        rows.append(partner + " 9vw04")
        rows.append("9vw04" + partner)
        rows.append(partner + "9vw04")
    return rows


# ------------------------------------------------------------- driver

# (group label, generated rows, expected generated count)
# Generation order is the dedup priority order: v1 groups first,
# then v2 groups, each in pre-registered order.
def build_groups():
    return [
        ("v1_g1", expand(G1_BASES, atom_transforms), 95),
        ("v1_g2", expand(G2_BASES, phrase_transforms), 189),
        ("v1_g3", g3_rows(), 8),
        ("v1_g4", expand(G4_BASES, phrase_transforms), 216),
        ("v1_g5", g5_rows(), 84),
        ("v2_e1", e1_rows(), 230),
        ("v2_e2", expand(E2_BASES, phrase_transforms), 252),
        ("v2_e3", expand(E3_BASES, phrase_transforms), 180),
        ("v2_e4", e4_rows(), 89),
    ]


def main():
    groups = build_groups()

    generated_total = 0
    for label, rows, expected in groups:
        if len(rows) != expected:
            raise SystemExit("generated count mismatch: " + label)
        generated_total += len(rows)
    if generated_total != 1343:
        raise SystemExit("generated count mismatch: total")

    seen = set()
    unique_total = 0
    hits_total = 0
    per_group = []

    for label, rows, _expected in groups:
        unique_group = 0
        hits_group = 0
        for candidate in rows:
            encoded = candidate.encode("utf-8")
            if encoded in seen:
                continue
            seen.add(encoded)
            unique_group += 1
            digest = hashlib.sha256(encoded).digest()
            scalar = int.from_bytes(digest, "big")
            if scalar == 0 or scalar >= N:
                # Rejected per canonicalisation rule 3; never
                # wrapped, never printed. Counts as unique,
                # cannot count as a hit.
                continue
            if pubkey_compressed(scalar) == TARGET_PUB:
                hits_group += 1
        per_group.append((label, len(rows), unique_group, hits_group))
        unique_total += unique_group
        hits_total += hits_group

    # Counts only. No candidate, digest, scalar, or candidate ID
    # is printed on any path, hit or not.
    print("generated_total=" + str(generated_total))
    print("unique_total=" + str(unique_total))
    print("hits_total=" + str(hits_total))
    generated_v1 = sum(item[1] for item in per_group[:5])
    unique_v1 = sum(item[2] for item in per_group[:5])
    hits_v1 = sum(item[3] for item in per_group[:5])
    generated_v2 = sum(item[1] for item in per_group[5:])
    unique_v2 = sum(item[2] for item in per_group[5:])
    hits_v2 = sum(item[3] for item in per_group[5:])
    print("generated_v1=" + str(generated_v1))
    print("unique_v1=" + str(unique_v1))
    print("hits_v1=" + str(hits_v1))
    print("generated_v2=" + str(generated_v2))
    print("unique_v2=" + str(unique_v2))
    print("hits_v2=" + str(hits_v2))
    for label, generated, unique, hits in per_group:
        print("generated_" + label + "=" + str(generated))
        print("unique_" + label + "=" + str(unique))
        print("hits_" + label + "=" + str(hits))
    return 0


if __name__ == "__main__":
    sys.exit(main())
