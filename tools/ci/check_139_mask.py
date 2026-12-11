"""Seat 139, batch 14, Round 2: controls separation test.

Pre-registration: agents/ROSTER2.md batch 14, agent 139 ("Controls:
same frame pipeline on M/G/N/shuffled middles; separation test"),
with agent-130 section 4 as the frozen batch-14 input contract:
exact-20 identity middles only (no tiling, no transforms/mirror --
those belong to seat 135), paired controls through the identical
pipeline, control counts reported separately, per-seat cap 20,000.

Question: does the grey (O) source separate from its controls on
cheap gate/token census statistics of the mask-frame pipeline, or
does it sit inside the control range like an ordinary digit
sequence? A grey value inside the M/G/N/shuffled range on every
metric is evidence the frame pipeline sees nothing special in grey;
a value outside the range is only a flag (with 4 controls, an
exchangeable grey falls outside the control range with probability
2/5 per independent continuous metric by chance alone), never a
significance claim.

Middle mechanisms (24, all natural exact-20, identity middle;
agent-130 Tier-1 items 1-13 subset that is self-contained here):
  scan_cont_fwd / scan_restart / scan_cont_back
      next-matching-digit scan, take letter (074 family A forms)
  scan_next_letter
      continuous forward scan, take letter of pair after the match
  skip_plus / skip_minus / char_skip
      per-anchor +(d+1) / +(d-1) take letter; char-level skip-d
      after the anchor digit, take next char (074 family B forms)
  local_row / local_block / local_colour
      digit as 0-based index within anchor row (25 pairs) /
      cycle-aligned 26-pair block / colour-special pair list,
      take letter (seat-127 window names, idx0 rule only)
  chunk_offset / chunk_absolute
      two-digit chunks: pair at anchor_i + chunk_i (i=0..9), and
      pair at absolute index chunk_i; 10 pairs = 20 chars
  cursor_<pool>_base<0|1>_<take|sort>  (12)
      batches 11-12 cursor-advance, digit granularity, pools
      grid-letters / alphabet-cycle / digit-stream

Sources, identical pipeline, counts separate, never merged:
  real            grey O digits, O anchors
  control_M/G/N   that letter's digits, that letter's anchors
  control_shuffled  random.Random(20261211).shuffle of grey digits,
                    O anchors (digit order is the only change)

Frame pipeline per middle (36 chars, identity middle):
  frame_canonical   middle[:6] + '9vw04' + middle + '9vw04'
                    (the canonical E2 mask frame of ROSTER2)
  frame_repaired    middle[:6] + '9vwo4' + middle + '9vwo4'
  frame_stars       '******' + '9vw04' + middle + '9vw04'
                    (the mask as literally printed)
Each frame is offered through sha256 and sha256d scalar lanes:
24 middles x 3 frames x 2 lanes = 144 offers per source, 720
total, hard cap 20,000 oracle checks (real+controls),
harness-enforced. Cross-seat overlap is declared, not hidden:
frame_canonical/sha256 coincides with the E2 lane earlier seats
ran on some of these middles; this seat's contribution is the
paired-control census and separation table, and the harness
dedupes within the run (real first, so a scalar shared with a
control is counted as a control duplicate).

Census (counts only, printed before the oracle grind): per source
over its 24 middles / 72 frames -- distinct/duplicate middles,
Base58 gate passes and Base58 char counts (middle and frame),
token gates (exact '9vw04', repaired '9vwo4', 'vw' bigram,
v-and-w present, token occurrences across frames), each-char-
twice and all-even-count middles (seat-133 filter shape),
palindromes, distinct-char sum/min/max, adjacent-repeat pairs,
vowel/digit/own-letter char sums, head-recurrence in the middle,
and middles shared with another source. Then a separation table:
per metric, grey value vs control min/max/mean and an
outside-control-range flag, plus the count of flagged metrics.

CI-only (workspace law: no local runs). Output is counts/hits
only; candidate strings, scalars and keys are never printed.
Exit code is harness.run(...): 0 = exhausted, hits 0; 2 = hit
(bare "HIT", reproduced privately from the deterministic order:
family real, control_M, control_G, control_N, control_shuffled;
within a family mechanism order as listed above, then frame
canonical/repaired/stars, then lane sha256/sha256d).
"""
import os
import random
import sys
from collections import Counter, OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..")
GREY_DIGITS = "10219675314392290314"
SHUFFLE_SEED = 20261211
ALPHABET_CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
COLOURED = frozenset("MGNO")
B58 = frozenset(
    "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz")
TOKEN = "9vw04"
TOKEN_REPAIRED = "9vwo4"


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
    return rows, pairs


ROWS, PAIRS = load_pairs()
FLAT = "".join(ROWS)
assert len(FLAT) == 1050, "flat grid length"
assert len(ALPHABET_CYCLE) == 26, "alphabet cycle length"
assert sorted(ALPHABET_CYCLE) == \
    list("ABCDEFGHIJKLMNOPQRSTUVWXYZ"), "alphabet cycle permutation"
COLOUR_SPECIAL = [i for i, (ltr, _d) in enumerate(PAIRS)
                  if ltr in COLOURED]
assert len(COLOUR_SPECIAL) == 80, "colour-special count"


def source_data(letter):
    """(digits, anchor pair indices) for one source letter."""
    anchors = [i for i, (ltr, _d) in enumerate(PAIRS)
               if ltr == letter]
    digits = [PAIRS[i][1] for i in anchors]
    assert len(anchors) == 20, "anchor count"
    return digits, anchors


# --- Middle mechanisms: (digits, anchors) -> exact-20 string ------

def _scan_match(digit, ptr, step_sign):
    """Index of next pair matching digit; search starts at ptr
    (inclusive) and wraps the 525 pairs in step_sign direction."""
    for step in range(525):
        idx = (ptr + step_sign * step) % 525
        if PAIRS[idx][1] == digit:
            return idx
    raise AssertionError("digit absent from grid")


def mech_scan_cont_fwd(digits, anchors):
    out, ptr = [], 0
    for d in digits:
        idx = _scan_match(d, ptr, 1)
        out.append(PAIRS[idx][0])
        ptr = (idx + 1) % 525
    return "".join(out)


def mech_scan_restart(digits, anchors):
    out = []
    for d, anchor in zip(digits, anchors):
        idx = _scan_match(d, (anchor + 1) % 525, 1)
        out.append(PAIRS[idx][0])
    return "".join(out)


def mech_scan_cont_back(digits, anchors):
    out, ptr = [], 524
    for d in digits:
        idx = _scan_match(d, ptr, -1)
        out.append(PAIRS[idx][0])
        ptr = (idx - 1) % 525
    return "".join(out)


def mech_scan_next_letter(digits, anchors):
    out, ptr = [], 0
    for d in digits:
        idx = _scan_match(d, ptr, 1)
        out.append(PAIRS[(idx + 1) % 525][0])
        ptr = (idx + 1) % 525
    return "".join(out)


def mech_skip_plus(digits, anchors):
    return "".join(PAIRS[(a + d + 1) % 525][0]
                   for a, d in zip(anchors, digits))


def mech_skip_minus(digits, anchors):
    return "".join(PAIRS[(a + d - 1) % 525][0]
                   for a, d in zip(anchors, digits))


def mech_char_skip(digits, anchors):
    return "".join(FLAT[(2 * a + 2 + d) % 1050]
                   for a, d in zip(anchors, digits))


def mech_local_row(digits, anchors):
    return "".join(PAIRS[(a // 25) * 25 + d][0]
                   for a, d in zip(anchors, digits))


def mech_local_block(digits, anchors):
    # Seat-127 semantics: cycle-aligned block [26t, 26t+25]; every
    # M/G/N/O anchor sits in a full block (asserted, not rescued).
    out = []
    for a, d in zip(anchors, digits):
        start = (a // 26) * 26
        assert start + 26 <= 525, "cycle block in grid"
        out.append(PAIRS[start + d][0])
    return "".join(out)


def mech_local_colour(digits, anchors):
    return "".join(PAIRS[COLOUR_SPECIAL[d]][0] for d in digits)


def _chunks(digits):
    return [10 * digits[2 * i] + digits[2 * i + 1]
            for i in range(10)]


def mech_chunk_offset(digits, anchors):
    out = []
    for chunk, anchor in zip(_chunks(digits), anchors):
        letter, digit = PAIRS[(anchor + chunk) % 525]
        out.append(letter + str(digit))
    return "".join(out)


def mech_chunk_absolute(digits, anchors):
    out = []
    for chunk in _chunks(digits):
        assert 0 <= chunk < 100, "chunk range"
        letter, digit = PAIRS[chunk]
        out.append(letter + str(digit))
    return "".join(out)


POOLS = OrderedDict([
    ("grid_letters", "".join(ltr for ltr, _d in PAIRS)),
    ("alphabet_cycle", ALPHABET_CYCLE),
    ("digit_stream", "".join(str(d) for _ltr, d in PAIRS)),
])


def _cursor_mechanism(pool, base, order):
    def mech(digits, anchors):
        values = list(digits) if order == "take" \
            else sorted(digits)
        cursor, out = 0, []
        for v in values:
            cursor = (cursor + v + base) % len(pool)
            out.append(pool[cursor])
        return "".join(out)
    return mech


MECHANISMS = OrderedDict([
    ("scan_cont_fwd", mech_scan_cont_fwd),
    ("scan_restart", mech_scan_restart),
    ("scan_cont_back", mech_scan_cont_back),
    ("scan_next_letter", mech_scan_next_letter),
    ("skip_plus", mech_skip_plus),
    ("skip_minus", mech_skip_minus),
    ("char_skip", mech_char_skip),
    ("local_row", mech_local_row),
    ("local_block", mech_local_block),
    ("local_colour", mech_local_colour),
    ("chunk_offset", mech_chunk_offset),
    ("chunk_absolute", mech_chunk_absolute),
])
for _pool_name, _pool in POOLS.items():
    for _base in (0, 1):
        for _order in ("take", "sort"):
            MECHANISMS["cursor_{}_base{}_{}".format(
                _pool_name, _base, _order)] = \
                _cursor_mechanism(_pool, _base, _order)
assert len(MECHANISMS) == 24, "mechanism count"


def frames_of(middle):
    """The three 36-char frames, fixed order."""
    assert len(middle) == 20, "middle length"
    frames = (middle[:6] + TOKEN + middle + TOKEN,
              middle[:6] + TOKEN_REPAIRED + middle
              + TOKEN_REPAIRED,
              "******" + TOKEN + middle + TOKEN)
    for frame in frames:
        assert len(frame) == 36, "frame length"
    return frames


# --- Census ---------------------------------------------------------

def census(middles, own_letter, other_middle_sets):
    """Gate/token statistics for one source. Counts only."""
    assert len(middles) == 24, "middle count"
    frames = [frame for middle in middles
              for frame in frames_of(middle)]
    assert len(frames) == 72, "frame count"
    lowered = [middle.lower() for middle in middles]
    distinct_counts = [len(set(middle)) for middle in middles]
    metrics = OrderedDict()
    metrics["middles"] = len(middles)
    metrics["distinct_middles"] = len(set(middles))
    metrics["duplicate_middles"] = \
        len(middles) - len(set(middles))
    metrics["shared_with_other_source"] = sum(
        1 for middle in middles
        if any(middle in others for others in other_middle_sets))
    metrics["middle_b58_gate"] = sum(
        1 for middle in middles
        if all(c in B58 for c in middle))
    metrics["middle_b58_chars"] = sum(
        sum(1 for c in middle if c in B58) for middle in middles)
    metrics["frame_b58_gate"] = sum(
        1 for frame in frames if all(c in B58 for c in frame))
    metrics["frame_b58_chars"] = sum(
        sum(1 for c in frame if c in B58) for frame in frames)
    metrics["token_exact_middle"] = sum(
        1 for low in lowered if TOKEN in low)
    metrics["token_repaired_middle"] = sum(
        1 for low in lowered if TOKEN_REPAIRED in low)
    metrics["vw_bigram_middle"] = sum(
        1 for low in lowered if "vw" in low)
    metrics["v_and_w_middle"] = sum(
        1 for low in lowered if "v" in low and "w" in low)
    metrics["token_occurrences_frames"] = sum(
        frame.lower().count(TOKEN)
        + frame.lower().count(TOKEN_REPAIRED) for frame in frames)
    metrics["each_char_twice_middle"] = sum(
        1 for middle in middles
        if all(n == 2 for n in Counter(middle).values()))
    metrics["all_even_counts_middle"] = sum(
        1 for middle in middles
        if all(n % 2 == 0 for n in Counter(middle).values()))
    metrics["palindrome_middle"] = sum(
        1 for middle in middles if middle == middle[::-1])
    metrics["distinct_chars_sum"] = sum(distinct_counts)
    metrics["distinct_chars_min"] = min(distinct_counts)
    metrics["distinct_chars_max"] = max(distinct_counts)
    metrics["adjacent_repeat_pairs"] = sum(
        sum(1 for i in range(19) if middle[i] == middle[i + 1])
        for middle in middles)
    metrics["vowel_chars"] = sum(
        sum(1 for c in middle if c in "AEIOUaeiou")
        for middle in middles)
    metrics["digit_chars"] = sum(
        sum(1 for c in middle if c.isdigit())
        for middle in middles)
    metrics["own_letter_chars"] = sum(
        middle.count(own_letter) for middle in middles)
    metrics["head_recurs_in_middle"] = sum(
        1 for middle in middles if middle[:6] in middle[6:])
    return metrics


def print_census_and_separation(all_metrics):
    for family, metrics in all_metrics.items():
        print("census family={} {}".format(
            family,
            " ".join("{}={}".format(k, v)
                     for k, v in metrics.items())))
    grey = all_metrics["real"]
    controls = [metrics for name, metrics in all_metrics.items()
                if name != "real"]
    assert len(controls) == 4, "control count"
    flagged = 0
    for metric, grey_value in grey.items():
        values = [metrics[metric] for metrics in controls]
        outside = 1 if grey_value < min(values) \
            or grey_value > max(values) else 0
        flagged += outside
        print("separation metric={} grey={} control_min={} "
              "control_max={} control_mean_x100={} "
              "outside_control_range={}".format(
                  metric, grey_value, min(values), max(values),
                  sum(values) * 100 // len(values), outside))
    print("separation_summary metrics={} "
          "grey_outside_control_range={}".format(
              len(grey), flagged))


# --- Oracle grind ---------------------------------------------------

def family_runner(middles):
    def run(h, family):
        offers = 0
        for middle in middles:
            for frame in frames_of(middle):
                for lane in ("sha256", "sha256d"):
                    offers += 1
                    h.check_string(frame, family, lanes=(lane,))
        assert offers == 144, "offer count"
        print("family={} frame_offers={}".format(family, offers))
    return run


def main():
    grey_digits, grey_anchors = source_data("O")
    assert "".join(str(d) for d in grey_digits) == GREY_DIGITS, \
        "grey digits"
    shuffled = list(grey_digits)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey_digits), \
        "shuffled is a permutation"

    # (digits, anchors, own letter) per source, fixed order.
    sources = OrderedDict([
        ("real", (grey_digits, grey_anchors, "O")),
        ("control_M", source_data("M") + ("M",)),
        ("control_G", source_data("G") + ("G",)),
        ("control_N", source_data("N") + ("N",)),
        ("control_shuffled", (shuffled, grey_anchors, "O")),
    ])

    middles_by_source = OrderedDict()
    for name, (digits, anchors, _own) in sources.items():
        assert len(digits) == 20 and len(anchors) == 20, \
            "source shape"
        middles = [mech(digits, anchors)
                   for mech in MECHANISMS.values()]
        for middle in middles:
            assert len(middle) == 20, "exact-20 middle"
        middles_by_source[name] = middles

    all_metrics = OrderedDict()
    for name, (_digits, _anchors, own) in sources.items():
        others = [set(middles)
                  for other, middles in middles_by_source.items()
                  if other != name]
        all_metrics[name] = census(
            middles_by_source[name], own, others)
    print_census_and_separation(all_metrics)

    runners = {name: family_runner(middles)
               for name, middles in middles_by_source.items()}
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            runners[name], name))
        for name in sources)
    return harness.Harness(cap=20000).run(families)


if __name__ == "__main__":
    sys.exit(main())
