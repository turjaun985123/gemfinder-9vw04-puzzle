"""Seat 161, batch 17, Round 2: reduction function as grey map.

Pre-registration: agents/ROSTER2.md batch 17, agent 161; full
formalisation in experiments/batch-17/agent-161.md. Hints used:
rainbow table (repeated; chain diagram H, R1-R3, 2026-12-08) and
grey map (2026-12-11: grey digits 10219675314392290314 "tell you
which characters to take, and in what order"). Literal rainbow
lookup is impossible here: no target hash is published, so there
is no endpoint table to look up. This seat tests the only
forward form the metaphor supports: chains

    x0 --H--> h0 --R--> x1 --H--> h1 --R--> x2 ...

with H = SHA-256 and R a grey-digit reduction from hash to the
next candidate string, every iterate oracle-checked in CI.

REDUCTIONS. D = source digit sequence (length 20, cycled),
h = SHA-256(x) bytes, hex = hex(h) (64 chars), A = alphabet,
m = len(A), L = output length, d_j = D[j mod 20].
  R1 grey-position pick: stream s_i = A[int(hex[i],16) mod m]
     for i in 0..63; cursor c starts 0, c <- (c + d_j + 1)
     mod 64 per output position j; output char = s[c].
     (Grey digits select positions in the hash-derived stream.)
  R2 grey-shifted index: output char j =
     A[(h[j mod 32] + d_j) mod m].
     (Grey digits shift which alphabet character each hash
     byte selects.)
  R3 grey-order permutation: base b_j = A[h[j mod 32] mod m];
     output = b permuted by stable sort of positions j on
     key (d_j, j). (Grey digits give the order characters
     are taken in, per the hint wording.)
SCHEDULES (4): pure R1, pure R2, pure R3 (same R every column:
Hellman-style, merge-prone), and cycle R1->R2->R3->R1...
(column-dependent R, the textbook rainbow anti-merge device;
step t uses R[(t-1) mod 3]).

CHAINS. Per source: seeds 6 x schedules 4 x alphabets 2
(A-Z grid letters; Base58 WIF alphabet) x lengths 2
(20 = mask middle, 52 = WIF length) = 96 chains, each
T = 20 reduction steps (one per grey digit). A chain stops
early if an iterate repeats a string already seen in that
chain (cycle); stops are counted, never hidden.
Seeds (x0, offered once per source, not once per chain):
  seed_nextmatch20  continuous forward next-matching scan,
                    take letter, 20 picks (seat 074 A form)
  seed_cursor20     cursor-advance over grid letters,
                    advance d+1 mod 525, take letter, 20
  seed_digits20     the source digit sequence as a string
  seed_token        the public token from the post
  seed_rainbowtable the hint phrase, alnum-joined lowercase
  seed_dontlike     the author's repeated rainbow phrase,
                    alnum-joined, capital first letter
The three fixed seeds are identical across sources; sources
then differ only through D in R (and in the derived seeds),
which is exactly the control separation wanted.

SOURCES (5), identical pipeline, counts separate, never
merged: real grey O digits, control_M, control_G, control_N
(that letter's pair digits, reading order), control_shuffled
(random.Random(20261211).shuffle of the grey digit list).

LANES per iterate: E1 sha256(x) always; E2 sha256(mask frame)
only at L=20 (head6 + token + middle20 + token, 36 chars);
literal-WIF gate only at L=52 (gate-failed counted, never
oracle-checked; gate-passed offered through the wif lane).
No E3: iterated plain hashing without R is seat 165's lane,
and H(x_t) is already the next chain link here.

COUNTS (worst case by construction, asserted as bounds):
per source iterates <= 96*20 = 1,920; offers <= iterates
(E1) 1,920 + E2 (L=20 half) 960 + literal passes (L=52
half, if every gate passed) 960 + seed offers 9 = 3,849.
Total offers <= 5*3,849 = 19,245 <= cap 20,000, so
truncated must be 0; the cap is a backstop, not a plan.
Cycle stops only lower the counts. Merge census per source:
distinct iterate strings vs iterates (duplicates across
chains of the same source), printed as counts only.

CI-only (workspace law: no local runs). Output is counts/hits
only; candidate strings, scalars and keys are never printed.
Exit code is harness.run(...): 0 = exhausted, hits 0; 2 = hit
(bare "HIT", reproduced privately from the deterministic
order: family real, control_M, control_G, control_N,
control_shuffled; within a family: seed offers in seed order
above, then chains by seed, schedule pure_R1/pure_R2/
pure_R3/cycle, alphabet AZ/B58, length 20/52; within a
chain step t=1..20, lanes E1, then E2 or literal gate).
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
CAP = 20000
STEPS = 20
LENGTHS = (20, 52)
ALPHABETS = OrderedDict([
    ("AZ", "ABCDEFGHIJKLMNOPQRSTUVWXYZ"),
    ("B58", harness.verify.B58),
])
SCHEDULES = ("pure_R1", "pure_R2", "pure_R3", "cycle")


def load_pairs():
    """525 (letter, digit int) pairs, reading order."""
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
GRID_LETTERS = [letter for letter, _digit in PAIRS]


def digits_for(letter):
    """Digit sequence of one letter's pairs, reading order."""
    digits = [digit for ltr, digit in PAIRS if ltr == letter]
    assert len(digits) == 20, "digit count"
    return digits


def seed_nextmatch(digits):
    """Continuous forward next-matching scan, take letter, 20."""
    picked = []
    ptr = 0
    for k in range(20):
        d = digits[k % len(digits)]
        for step in range(525):
            idx = (ptr + step) % 525
            if PAIRS[idx][1] == d:
                break
        else:
            raise AssertionError("next-match search bound")
        picked.append(PAIRS[idx][0])
        ptr = (idx + 1) % 525
    return "".join(picked)


def seed_cursor(digits):
    """Cursor-advance over grid letters, advance d+1, take, 20."""
    picked = []
    cursor = 0
    for k in range(20):
        cursor = (cursor + digits[k % len(digits)] + 1) % 525
        picked.append(GRID_LETTERS[cursor])
    return "".join(picked)


def seeds_for(digits):
    """Ordered seed name -> seed string x0 for one source."""
    seeds = OrderedDict([
        ("seed_nextmatch20", seed_nextmatch(digits)),
        ("seed_cursor20", seed_cursor(digits)),
        ("seed_digits20", "".join(str(d) for d in digits)),
        ("seed_token", "9vw04"),
        ("seed_rainbowtable", "rainbowtable"),
        ("seed_dontlike", "Idontlikerainbows"),
    ])
    assert len(seeds) == 6, "seed count"
    return seeds


def reduce_step(x, digits, variant, alphabet, length):
    """R_variant(SHA-256(x); D) -> next candidate string.

    Deterministic; output length and alphabet membership are
    asserted, the string itself is never printed.
    """
    assert len(digits) == 20, "source digit count"
    digest = hashlib.sha256(x.encode()).digest()
    m = len(alphabet)
    if variant == "R1":
        stream = [alphabet[int(ch, 16) % m] for ch in digest.hex()]
        assert len(stream) == 64, "R1 stream length"
        cursor = 0
        out = []
        for j in range(length):
            cursor = (cursor + digits[j % 20] + 1) % 64
            out.append(stream[cursor])
        result = "".join(out)
    elif variant == "R2":
        result = "".join(
            alphabet[(digest[j % 32] + digits[j % 20]) % m]
            for j in range(length))
    elif variant == "R3":
        base = [alphabet[digest[j % 32] % m]
                for j in range(length)]
        order = sorted(range(length),
                       key=lambda j: (digits[j % 20], j))
        result = "".join(base[j] for j in order)
    else:
        raise ValueError("unknown reduction")  # name is ours, safe
    assert len(result) == length, "reduction length"
    assert all(ch in alphabet for ch in result), "reduction alphabet"
    return result


def variant_at(schedule, step):
    """Reduction variant for 1-based chain step under a schedule."""
    if schedule == "cycle":
        return ("R1", "R2", "R3")[(step - 1) % 3]
    return schedule[len("pure_"):]


def mask_frame(middle20):
    """36 chars: head6 + token + middle20 + token."""
    assert len(middle20) == 20, "frame input length"
    frame = middle20[:6] + "9vw04" + middle20 + "9vw04"
    assert len(frame) == 36, "mask frame length"
    return frame


def new_counters():
    return {"seed_offers": 0, "chains": 0, "iterates": 0,
            "cycle_stops": 0, "encoding_offers": 0,
            "literal_gate_evals": 0, "literal_gate_failed": 0,
            "literal_gate_passed": 0, "distinct_iterates": 0}


def source_runner(family, digits):
    def run(h):
        counters = new_counters()
        seeds = seeds_for(digits)
        # x0 offered once per source: E1, plus E2 at length 20.
        for _name, seed in seeds.items():
            h.check_string(seed, family, lanes=("sha256",))
            counters["seed_offers"] += 1
            if len(seed) == 20:
                h.check_string(mask_frame(seed), family,
                               lanes=("sha256",))
                counters["seed_offers"] += 1
        assert counters["seed_offers"] == 9, "seed offer count"

        seen_iterates = set()
        for _seed_name, seed in seeds.items():
            for schedule in SCHEDULES:
                for _alpha_name, alphabet in ALPHABETS.items():
                    for length in LENGTHS:
                        counters["chains"] += 1
                        x = seed
                        in_chain = {seed}
                        for step in range(1, STEPS + 1):
                            x = reduce_step(
                                x, digits,
                                variant_at(schedule, step),
                                alphabet, length)
                            if x in in_chain:
                                counters["cycle_stops"] += 1
                                break
                            in_chain.add(x)
                            seen_iterates.add(x)
                            counters["iterates"] += 1
                            h.check_string(x, family,
                                           lanes=("sha256",))
                            counters["encoding_offers"] += 1
                            if length == 20:
                                h.check_string(
                                    mask_frame(x), family,
                                    lanes=("sha256",))
                                counters["encoding_offers"] += 1
                            if length == 52:
                                counters["literal_gate_evals"] += 1
                                if harness.literal_wif_scalar(x) \
                                        is None:
                                    counters["literal_gate_failed"] \
                                        += 1
                                else:
                                    counters["literal_gate_passed"] \
                                        += 1
                                    h.check_string(
                                        x, family, lanes=("wif",))
        counters["distinct_iterates"] = len(seen_iterates)
        assert counters["chains"] == 96, "chain count"
        assert counters["iterates"] <= 1920, "iterate bound"
        assert counters["encoding_offers"] <= 2880, "offer bound"
        assert counters["literal_gate_evals"] <= 960, "gate bound"
        total_offers = (counters["seed_offers"]
                        + counters["encoding_offers"]
                        + counters["literal_gate_passed"])
        assert total_offers <= 3849, "per-source offer bound"
        print("family={} seed_offers={} chains={} iterates={} "
              "distinct_iterates={} cycle_stops={} "
              "encoding_offers={} literal_gate_evals={} "
              "literal_gate_failed={} literal_gate_passed={} "
              "total_offers={}".format(
                  family, counters["seed_offers"],
                  counters["chains"], counters["iterates"],
                  counters["distinct_iterates"],
                  counters["cycle_stops"],
                  counters["encoding_offers"],
                  counters["literal_gate_evals"],
                  counters["literal_gate_failed"],
                  counters["literal_gate_passed"], total_offers))

    return run


def main():
    grey = digits_for("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"

    shuffled = list(grey)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey), "shuffled is a permutation"

    families = OrderedDict([
        ("real", source_runner("real", grey)),
        ("control_M", source_runner("control_M", digits_for("M"))),
        ("control_G", source_runner("control_G", digits_for("G"))),
        ("control_N", source_runner("control_N", digits_for("N"))),
        ("control_shuffled",
         source_runner("control_shuffled", shuffled)),
    ])
    return harness.Harness(cap=CAP).run(families)


if __name__ == "__main__":
    sys.exit(main())
