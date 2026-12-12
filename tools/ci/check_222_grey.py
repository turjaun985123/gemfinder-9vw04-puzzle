"""Seat 222, batch 23: seek-order variants of the grey scan.

Pre-registration: agent-195 section 1A item 2 (never run): grey
digits sorted ascending/descending or reversed as the order of
digits sought, under the next-matching and match-count predicates.
Sorted order was tested for cursor-advance (batches 11-12) and
bucket (seat 126), never for the match predicate; reversed seek
order is not a backward scan and not a mirrored pool (seats
121/122/151-157 territory), and neither is varied here. Reading
order is NOT re-offered: it is the dead enumerated cell (seats
074/121/123 next-matching, seat 157 match-count).

Seek orders (the seat's axis), applied identically to every source:
  asc   sorted(digits)            -- the map as a set, low first
  desc  sorted(digits, reverse)   -- the map as a set, high first
  rev   digits[::-1]              -- sequence read back to front
Sources (5), identical pipeline, counts separate, never merged:
real grey O digits, control_M, control_G, control_N (that letter's
pair digits, reading order), control_shuffled
(random.Random(20261211).shuffle of the grey digit list, the
standing control). 5 sources x 3 orders = 15 families.

Declared degeneracy: shuffled is a permutation of grey, so
control_shuffled asc/desc seek sequences are identical to real
asc/desc; their extracts duplicate real's exactly and the harness
counts them as duplicates. They are kept so the control pipeline
is literally identical, but they are NOT independent controls for
the sorted orders -- only control_shuffled rev is. M/G/N sorted
orders are genuine controls (different digit multisets).

Semantics (16 configs per family, forward 525-pair pool, reading
order, pointer wraps modulo 525, seek digits cycle):
  next-matching (seat 123 fixed form): continuous pointer from
    pair 0; each pick advances to the next pair whose digit equals
    the next seek digit. Takes: letter, pair, next_a (letter after
    the match, resume after match), next_b (letter after the
    match, resume after taken pair). Digit-take excluded:
    degenerate, it returns the seek sequence itself (seat 123).
  match-count (seat 157 form, forward pool only): take the d-th
    pair whose digit equals seek digit d. State continuous /
    restart-from-0; zero rule first / tenth / nopick (d=0 skipped,
    cycling continues); take letter / pair. Direction (mirrored
    pool) is seat 157's axis, held fixed here to isolate seek
    order. Note the interaction this seat exists to probe: asc
    concentrates the zeros at the head of every cycle, desc at
    the tail, so the zero rule bites in a block, not scattered.

Extracts: 52 chars per config (52 letter/next picks, or 26 pair
picks); lengths 20/36/40/52 are prefixes (seat 123 lengths; the
prefix of the 52-char extract equals the shorter extract by
construction for every take here).

Transform / mirror / encoding (seat 123 canonical):
  T1 identity; T2 lowercase; T3 lowercase + 0->o;
  T4 O->0 first, then swapcase. M0 as extracted; M1 reversed
  (transform first, then mirror, as in 123).
  E1 sha256(extract); E3 sha256(sha256(extract)), at each length.
  E2 sha256(mask frame: head6 tiled + '9vw04' + middle20 +
  '9vw04' = 36 chars), offered once per shaping at length 20 --
  the frame depends only on the first 20 chars, so re-offering
  per length would be pure duplicates (seat 157 convention).
  Literal-WIF gate at length 52 only: gate-failed counted, never
  oracle-checked; gate-passed offered through the wif lane.

Counts (exact by construction, asserted in code):
  per extract: 4 transforms x 2 mirrors x (4 lengths x 2 + 1 E2)
    = 72 encoding offers; 8 literal gate evaluations.
  per family: 16 extracts, 1,152 encoding offers, 128 gates.
  total: 240 extracts, 17,280 encoding offers, 1,920 gates.
  Worst case (every gate passes) 19,200 offers <= cap 20,000, so
  truncated must be 0; duplicates (shuffled sorted families,
  T1=T2-type collapses) only lower the checked count.

Hard cap 20,000 oracle checks (real+controls), harness-enforced.
CI-only (workspace law: no local runs). Output is counts/hits
only; candidate strings, scalars and keys are never printed.
Exit code is harness.run(...): 0 = exhausted, hits 0; 2 = hit
(bare "HIT" / "RELATION_HIT", reproduced privately from the
deterministic order: sources real, control_M, control_G,
control_N, control_shuffled; within a source orders asc, desc,
rev; within a family next-matching takes letter/pair/next_a/
next_b, then match-count state continuous/restart x zero rule
first/tenth/nopick x take letter/pair; within an extract
transform T1-T4 x mirror M0/M1 x length 20/36/40/52, lanes E1,
E2 (length 20 only), E3, literal gate (length 52 only)).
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
ORDERS = ("asc", "desc", "rev")
NM_TAKES = ("letter", "pair", "next_a", "next_b")
TRANSFORMS = ("T1", "T2", "T3", "T4")
MIRRORS = ("M0", "M1")
CAP = 20000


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


def seek_order(digits, order):
    """The seat's axis: one reordering of a 20-digit source."""
    assert len(digits) == 20, "source digit count"
    if order == "asc":
        seek = sorted(digits)
    elif order == "desc":
        seek = sorted(digits, reverse=True)
    elif order == "rev":
        seek = digits[::-1]
    else:
        raise ValueError("unknown seek order")  # name is ours, safe
    assert sorted(seek) == sorted(digits), "seek order is a permutation"
    return seek


def units_needed(length, take):
    return (length + 1) // 2 if take == "pair" else length


def next_matching_extract(digits, take):
    """52-char extract, seat 123 continuous forward scan form."""
    assert len(digits) == 20, "seek digit count"
    need = units_needed(52, take)
    out = []
    ptr = 0
    for k in range(need):
        sought = digits[k % len(digits)]
        idx = None
        for step in range(525):
            cand = (ptr + step) % 525
            if PAIRS[cand][1] == sought:
                idx = cand
                break
        assert idx is not None, "sought digit absent from grid"
        if take == "letter":
            out.append(PAIRS[idx][0])
            ptr = (idx + 1) % 525
        elif take == "pair":
            out.append(PAIRS[idx][0] + str(PAIRS[idx][1]))
            ptr = (idx + 1) % 525
        elif take == "next_a":
            out.append(PAIRS[(idx + 1) % 525][0])
            ptr = (idx + 1) % 525
        elif take == "next_b":
            out.append(PAIRS[(idx + 1) % 525][0])
            ptr = (idx + 2) % 525
        else:
            raise ValueError("unknown take")  # name is ours, safe
    extract = "".join(out)[:52]
    assert len(extract) == 52, "next-matching extract length"
    return extract


def match_count_extract(digits, state, zero_rule, take):
    """52-char extract, seat 157 form on the forward pool.

    Take the d-th pair whose digit equals seek digit d; the pool
    wraps while counting, so a d-th match always exists.
    Continuous state moves the pointer past each pick; restart
    rescans from pool index 0.
    """
    assert len(digits) == 20, "seek digit count"
    need = units_needed(52, take)
    picked = []
    ptr = 0
    k = 0
    guard = 0
    while len(picked) < need:
        guard += 1
        assert guard <= 10000, "match-count guard"
        d = digits[k % len(digits)]
        k += 1
        if d == 0 and zero_rule == "nopick":
            continue
        if d == 0 and zero_rule == "first":
            target = 1
        elif d == 0 and zero_rule == "tenth":
            target = 10
        else:
            target = d
        start = 0 if state == "restart" else ptr
        seen = 0
        idx = start
        for step in range(525 * 11):
            idx = (start + step) % 525
            if PAIRS[idx][1] == d:
                seen += 1
                if seen == target:
                    break
        else:
            raise AssertionError("match-count search bound")
        letter, digit = PAIRS[idx]
        picked.append(letter + str(digit) if take == "pair"
                      else letter)
        ptr = (idx + 1) % 525
    extract = "".join(picked)[:52]
    assert len(extract) == 52, "match-count extract length"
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


def mask_frame(shaped20):
    """36 chars: head6 + '9vw04' + middle20 + '9vw04'."""
    assert len(shaped20) == 20, "frame input length"
    frame = tile_to(shaped20, 6) + "9vw04" + shaped20 + "9vw04"
    assert len(frame) == 36, "mask frame length"
    return frame


def offer_extract(h, family, extract52, counters):
    """Offer one extract through T1-T4 x M0/M1 x lengths x E1/E2/E3
    plus the literal-WIF gate at length 52. Counts only."""
    assert len(extract52) == 52, "offer extract length"
    counters["extracts"] += 1
    for tname in TRANSFORMS:
        shaped = transform(extract52, tname)
        for mirror in MIRRORS:
            full = shaped if mirror == "M0" else shaped[::-1]
            for length in LENGTHS:
                prefix = full[:length]
                h.check_string(prefix, family,
                               lanes=("sha256",))          # E1
                counters["encoding_offers"] += 1
                if length == 20:
                    h.check_string(mask_frame(prefix), family,
                                   lanes=("sha256",))      # E2
                    counters["encoding_offers"] += 1
                h.check_string(prefix, family,
                               lanes=("sha256d",))         # E3
                counters["encoding_offers"] += 1
                if length == 52:
                    counters["literal_gate_evals"] += 1
                    if harness.literal_wif_scalar(prefix) is None:
                        counters["literal_gate_failed"] += 1
                    else:
                        counters["literal_gate_passed"] += 1
                        h.check_string(prefix, family,
                                       lanes=("wif",))


def family_runner(family, seek):
    """Callable(harness): 4 next-matching + 12 match-count configs."""

    def run(h):
        counters = {"extracts": 0, "encoding_offers": 0,
                    "literal_gate_evals": 0,
                    "literal_gate_failed": 0,
                    "literal_gate_passed": 0}
        for take in NM_TAKES:
            offer_extract(h, family,
                          next_matching_extract(seek, take),
                          counters)
        for state in ("continuous", "restart"):
            for zero_rule in ("first", "tenth", "nopick"):
                for take in ("letter", "pair"):
                    offer_extract(
                        h, family,
                        match_count_extract(seek, state, zero_rule,
                                            take),
                        counters)
        assert counters["extracts"] == 16, "family extract count"
        assert counters["encoding_offers"] == 1152, "family offers"
        assert counters["literal_gate_evals"] == 128, "family gates"
        print("family={} extracts={} encoding_offers={} "
              "literal_gate_evals={} literal_gate_failed={} "
              "literal_gate_passed={}".format(
                  family, counters["extracts"],
                  counters["encoding_offers"],
                  counters["literal_gate_evals"],
                  counters["literal_gate_failed"],
                  counters["literal_gate_passed"]))

    return run


def main():
    grey = digits_for("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"

    shuffled = list(grey)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey), "shuffled is a permutation"

    # Real seek orders are three distinct sequences, none of them
    # the already-dead reading order.
    real_seeks = [seek_order(grey, order) for order in ORDERS]
    assert len({tuple(s) for s in real_seeks}) == 3, \
        "real seek orders distinct"
    assert all(s != grey for s in real_seeks), \
        "real seek orders differ from reading order"
    # Declared degeneracy: shuffled sorted == real sorted.
    assert seek_order(shuffled, "asc") == real_seeks[0], \
        "shuffled asc duplicates real asc"
    assert seek_order(shuffled, "desc") == real_seeks[1], \
        "shuffled desc duplicates real desc"

    sources = OrderedDict([
        ("real", grey),
        ("control_M", digits_for("M")),
        ("control_G", digits_for("G")),
        ("control_N", digits_for("N")),
        ("control_shuffled", shuffled),
    ])
    families = OrderedDict()
    for name, digits in sources.items():
        for order in ORDERS:
            family = name + "_" + order
            families[family] = family_runner(
                family, seek_order(digits, order))
    assert len(families) == 15, "family count"
    return harness.Harness(cap=CAP).run(families)


if __name__ == "__main__":
    sys.exit(main())
