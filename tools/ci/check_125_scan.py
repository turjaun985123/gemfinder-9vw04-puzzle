"""Seat 125, batch 13, Round 2: next-matching-digit scan, wrap policy.

Pre-registration: agents/ROSTER2.md batch 13, agent 125 ("Scan with
no-wrap (stop at grid end) and wrap-once semantics; length outcomes
census"), on agent-066's rank-1 mechanism (find-next-matching-digit
scan). Agent 074 family A tested this scan with UNLIMITED wrap
(pointer modulo 525); what a by-eye solver does at the end of the
grid -- stop, or go back to the top once -- is the untested axis
here. Backward / restart-per-anchor scans are seat 122, take
variants seat 123, start points seat 129; none are duplicated here.

Canonical semantics (fixed here, before any run):
  Scan       Pointer starts at pair 0 of the 525 grid pairs, reading
             order. For each sought digit, advance the pointer to
             the next pair at or after it whose digit equals the
             sought digit, take that pair, pointer moves past it.
  Wrap       NW: search only [pointer, 524]; if no match remains,
             stop (stop=grid-exhausted). W1: on the first such
             failure, wrap the pointer to 0 exactly once and retry
             the SAME sought digit (digit phase is NOT reset);
             pairs already taken or passed are eligible again
             (re-take allowed); on the second failure, stop
             (stop=wrap-budget-exhausted).
  Cycling    once: sought digits are the source's 20 digits, each
             once; stop after 20 picks (stop=seq-exhausted) or on
             grid/wrap exhaustion, whichever comes first.
             cycle: the 20-digit sequence repeats indefinitely;
             only grid/wrap exhaustion stops the scan, so the
             output length is whatever the grid yields -- the
             natural length this seat censuses.
  Take       letter: the matched pair's letter (1 char/pick).
             pair: letter+digit (2 chars/pick).
  Axes       wrap 2 x cycling 2 x take 2 = 8 maximal scans/source.

Length census (printed, counts/lengths only, never candidates):
per scan -- picks, output chars, wraps used, stop reason, and which
viable lengths {20, 36, 40, 51, 52} (mask middle / mask / 20 pairs /
WIF) the output reaches; per family -- how many of its 8 scans reach
each viable length. Invariants asserted in CI: W1 output extends NW
output (same cycling/take/source), and once output is a prefix of
cycle output (same wrap/take/source).

Candidates checked, per scan, in this order: each reachable viable
prefix (lengths ascending), then the full natural-length output if
its length is not itself viable (else it was already offered as that
prefix). Known overlap, declared: viable prefixes of the cycle scans
are the same strings agent 074 checked under E1 (continuous-forward)
and seat 121 may check under E1-E3; the new candidates are the full
natural lengths (and any once-mode output truncated below 20).
Encodings (ROSTER2 batches 11-12 canonical): E1 sha256(extract);
E2 sha256(mask-frame: first 6 of extract tiled + '9vw04' + extract
tiled/truncated to 20 + '9vw04' = 36 chars); E3 sha256(sha256(
extract)). Plus literal-WIF lane whenever a candidate is 51/52
chars (gate-failed counts printed, not oracle-checked). Note E2
depends only on the first 20 chars, so E2 duplicates across
prefix/full candidates of one scan are expected, not a signal.

Controls, identical pipeline, counts reported separately:
control_M / control_G / control_N (that letter's pair digits,
reading order) and control_shuffled (random.Random(20261211)
shuffle of the grey digit list).

Hard cap 20,000 oracle checks (real+controls), harness-enforced.
Upper bound by construction: 5 families x 8 scans x (<=5 viable
prefixes + 1 full) x 3 encodings = 720 offers, plus <=120 literal
offers; truncated must be 0. CI-only (workspace law: no local
runs). Output is census lengths and counts/hits only; candidate
strings, scalars and keys are never printed. Exit code is
harness.run(...): 0 = exhausted, hits 0; 2 = hit (bare "HIT",
reproduced privately from the deterministic generation order:
family real, control_M, control_G, control_N, control_shuffled;
within a family wrap NW,W1 x cycling once,cycle x take letter,pair;
within a scan viable prefixes ascending, then full length;
per candidate literal lane, then E1, E2, E3).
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
VIABLE = (20, 36, 40, 51, 52)
WRAPS = ("NW", "W1")
CYCLINGS = ("once", "cycle")
TAKES = ("letter", "pair")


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


def scan(digits, wrap, cycling, take):
    """One maximal next-matching-digit scan.

    Returns (output, picks, wraps_used, stop_reason). Semantics in
    the module docstring. Termination: every pick strictly advances
    the pointer within a pass, and there are at most two passes.
    """
    assert len(digits) == 20, "digit count"
    ptr = 0
    wraps_used = 0
    picks = 0
    out = []
    while True:
        if cycling == "once" and picks == len(digits):
            stop = "seq-exhausted"
            break
        sought = digits[picks % len(digits)]
        idx = None
        for i in range(ptr, len(PAIRS)):
            if PAIRS[i][1] == sought:
                idx = i
                break
        if idx is None:
            if wrap == "W1" and wraps_used == 0:
                wraps_used = 1
                ptr = 0
                continue  # retry the same sought digit from the top
            stop = ("grid-exhausted" if wrap == "NW"
                    else "wrap-budget-exhausted")
            break
        letter, digit = PAIRS[idx]
        out.append(letter if take == "letter"
                   else letter + str(digit))
        picks += 1
        ptr = idx + 1
        assert picks <= len(PAIRS) * (1 + wraps_used), "pick bound"
    output = "".join(out)
    assert len(output) == picks * (1 if take == "letter" else 2), \
        "output length"
    if cycling == "once":
        assert picks <= 20, "once pick bound"
    return output, picks, wraps_used, stop


def tile_to(s, length):
    reps = (length + len(s) - 1) // len(s)
    return (s * reps)[:length]


def mask_frame(extract):
    """36 chars: head6 + '9vw04' + middle20 + '9vw04'."""
    frame = tile_to(extract, 6) + "9vw04" + tile_to(extract, 20) \
        + "9vw04"
    assert len(frame) == 36, "mask frame length"
    return frame


def check_encoding(h, family, extract, encoding):
    if encoding == "E1":
        h.check_string(extract, family, lanes=("sha256",))
    elif encoding == "E2":
        h.check_string(mask_frame(extract), family, lanes=("sha256",))
    elif encoding == "E3":
        h.check_string(extract, family, lanes=("sha256d",))
    else:
        raise ValueError("unknown encoding")  # name is ours, safe


def family_runner(values):
    """Callable(harness) running all 8 scans for one digit source."""
    assert len(values) == 20, "value count"

    def run(h, family):
        outputs = {}
        scans = 0
        candidate_strings = 0
        literal_offered = 0
        literal_gate_failed = 0
        viable_reach = dict.fromkeys(VIABLE, 0)
        for wrap in WRAPS:
            for cycling in CYCLINGS:
                for take in TAKES:
                    output, picks, wraps_used, stop = scan(
                        values, wrap, cycling, take)
                    outputs[(wrap, cycling, take)] = output
                    scans += 1
                    reachable = [length for length in VIABLE
                                 if len(output) >= length]
                    for length in reachable:
                        viable_reach[length] += 1
                    # Length census: lengths/counts only.
                    print("census family={} wrap={} cycling={} "
                          "take={} picks={} chars={} wraps={} "
                          "stop={} viable={}".format(
                              family, wrap, cycling, take, picks,
                              len(output), wraps_used, stop,
                              ",".join(str(n) for n in reachable)
                              or "none"))
                    candidates = [output[:length]
                                  for length in reachable]
                    if len(output) not in VIABLE:
                        candidates.append(output)
                    for candidate in candidates:
                        candidate_strings += 1
                        # Literal-WIF lane, gated on 51/52 chars.
                        if len(candidate) in (51, 52):
                            literal_offered += 1
                            h.check_string(candidate, family,
                                           lanes=("wif",))
                        else:
                            literal_gate_failed += 1
                        for encoding in ("E1", "E2", "E3"):
                            check_encoding(h, family, candidate,
                                           encoding)
        assert scans == 8, "scan count"
        # Semantic invariants: wrap-once extends no-wrap; a single
        # digit pass is a prefix of the cycling scan.
        for cycling in CYCLINGS:
            for take in TAKES:
                assert outputs[("W1", cycling, take)].startswith(
                    outputs[("NW", cycling, take)]), "W1 extends NW"
        for wrap in WRAPS:
            for take in TAKES:
                assert outputs[(wrap, "cycle", take)].startswith(
                    outputs[(wrap, "once", take)]), \
                    "once prefix of cycle"
        print("family={} scans={} candidate_strings={} "
              "literal_offered={} literal_gate_failed={} "
              "viable_reach={}".format(
                  family, scans, candidate_strings, literal_offered,
                  literal_gate_failed,
                  ",".join("{}:{}".format(length, viable_reach[length])
                           for length in VIABLE)))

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
    runners = {name: family_runner(values)
               for name, values in sources.items()}

    # harness.run passes only the harness to each callable; bind the
    # family name per source, preserving insertion (generation) order.
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            runners[name], name))
        for name in sources)

    return harness.Harness(cap=20000).run(families)


if __name__ == "__main__":
    sys.exit(main())
