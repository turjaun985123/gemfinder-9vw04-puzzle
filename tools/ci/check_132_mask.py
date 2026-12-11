"""Seat 132, batch 14, Round 2: mask frame head-slot variants.

Roster line (agents/ROSTER2.md, batch 14): "Frame slot variants:
6-char head rules (token-derived, cycle, grey-derived) x token
9vw04/9vwo4 x middle sources". Middle admission follows agent
130's batch-14 pre-registration: identity (T1) 20-char middles
only, exact-20 or declared first-20, no tiling, no transforms /
reversal / case variants (those are seat 135's lanes), paired
M/G/N/shuffled controls through the identical pipeline, counts
separate, per-seat cap 20,000 (real + controls).

Frame (36 chars, sha256 lane only -- hash variants are seat 131,
placements seat 134, decoding lanes seat 136):

    head6 + token + middle20 + token

with token in {"9vw04", "9vwo4"} (the 0->o repair; Base58 has no
"0", and the author said the spelling is incorrect on purpose).
Both token slots always carry the same token form; mixed slots
are not generated (no hint names a mixed form, and it would
double the axis for an unmotivated cell).

Head rules (18 = 6 token-derived + 6 cycle + 6 grey-derived;
every head is exactly 6 chars, asserted):

  Token-derived (function of the token form in the slots):
    tok_plus_first    token + token[0]
    first_plus_tok    token[0] + token
    tok_plus_last     token + token[-1]
    last_plus_tok     token[-1] + token
    rev_plus_first    reversed(token) + reversed(token)[0]
    first_plus_rev    reversed(token)[0] + reversed(token)
  Cycle (function of the middle, tiling/rotation reading):
    cycle_offset0     middle[:6]          (canonical E2 head)
    cycle_offset5     middle[5:11]
    cycle_offset10    middle[10:16]
    cycle_offset15    middle[15:20] + middle[:1]
    cycle_last6       middle[-6:]
    cycle_rev_first6  reversed(middle[:6])
  Grey-derived (function of the source digit sequence; controls
  use their own digits, so the head is part of the pipeline):
    grey_first6       first 6 source digits as chars
    grey_last6        last 6 source digits as chars
    grey_rev_first6   reversed first 6 source digits
    grey_sorted_asc   6 smallest source digits, ascending
    grey_sorted_desc  6 largest source digits, descending
    grey_cycle_letters  letter-cycle[d] for the first 6 digits,
                      cycle = TUVWYZROBMJKHLXQNPACDEFGIS

Overlap exclusion: (cycle_offset0, token "9vw04") is exactly the
canonical E2 mask frame of batches 11-13 (head = first 6 of the
extract, middle = extract, token 9vw04 twice), already checked
for the scan/cursor middles below. That one cell is excluded and
counted per family, not re-offered. cycle_offset0 with "9vwo4"
and every other head with either token are new. Residual overlap
is possible only if some other head string happens to equal a
middle's first 6 chars under token "9vw04"; the harness dedupes
within this run, and any such cell is a duplicate of a prior E2
frame, never new evidence -- the coordinator's dedupe against
seat 092 (agent 130) applies to the counts as printed.

Middle sources (50 nominal per family, agent-130 tier order;
identity form, each exactly 20 chars or dropped and counted --
a source whose natural length is short is dropped, not tiled):

  Tier 1 items 1-12, canonical forms:
    cont_fwd            next-matching continuous fwd, take letter
    restart_anchor      next-matching restart per anchor, letter
    cont_back           next-matching continuous backward, letter
    cont_fwd_next       cont fwd, letter of pair after the match
    offset_plus_d1      per-anchor pair anchor+d+1, letter
    offset_plus_dm1     per-anchor pair anchor+d-1, letter
    char_skip_d         skip d chars after anchor digit, take next
    window_row          digit indexes within anchor's row, letter
    window_block        digit indexes within 26-cycle block, letter
    window_colour       digit indexes within own colour class,
                        letter (degenerate for O/N: constant
                        letter; kept because agent 130 admitted
                        it, judged accordingly)
    chunk_offset_pair   two-digit chunk as offset from its first
                        anchor, mod 525, take pair (10 x 2 = 20)
    chunk_abs_pair      two-digit chunk as absolute pair index,
                        take pair (chunk <= 99 < 525, no rescue)
  Tier 1 item 13, cursor-advance (batches 11-12 semantics:
  cursor starts 0, advance v+base mod pool, take element):
    cursor_{grid_letters,post_alnum,alphabet}_base{0,1}_{take,sort}
                        12 sources, digit granularity, 20 picks
  Tier 1 item 14, anchor starts (seat 129 canonical cell):
    anchor_start_00..19 cont fwd from that anchor (included),
                        digit sequence fixed from digit 0, letter
  Tier 2 declared first-20 / weaker closure:
    taked_chars         next d chars after anchor pair, first 20
    taked_pairs         next d pairs after anchor, first 20
    taked_row           first d chars of anchor's row, first 20
    bucket_all          bucket reading, first-appearance order,
                        all 525 pairs, letter, first 20
    bucket_special      same over the 80 special (M/G/N/O) pairs
    cont_fwd_digit      cont fwd, take digit of match (all-digit
                        middle; weakest Tier-2 admission)
  Not admitted here (agent-130 items 20, 21, 23, 24 and the
  pair-take / tiled / ascending-bucket exclusions): this seat's
  axis is the head slot, and the admitted list already spans
  every Tier-1 mechanism family; the omitted items remain
  available to seats 131/133-140 under the same pre-registration.

Controls, identical pipeline, counts separate, never merged:
  control_M / control_G / control_N: that letter's anchors and
  digits (own colour class follows the letter).
  control_shuffled: O anchors, grey digits shuffled with
  random.Random(20261211) (asserted a permutation).

Accounting (asserted in-script): per family at most 50 middles
x (18 heads x 2 tokens - 1 excluded cell) = 1,750 offers; five
families = 8,750 offers, under the hard cap of 20,000 oracle
checks (real + controls), harness-enforced, so truncated must
be 0. Middles are deduped only as a printed census (unique
count per family); offers are not suppressed, so harness
duplicates measure the collapse. No candidate string is ever
printed; output is family names and counters only.

CI-only (workspace law: no local runs). Exit code is
harness.run(...): 0 = exhausted, hits 0; 2 = hit (bare "HIT",
reproduced privately from the deterministic generation order:
family real, control_M, control_G, control_N, control_shuffled;
within a family middle in the order listed above, then token
"9vw04" then "9vwo4", then head rule in the order listed above,
skipping the excluded cell).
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
CAP = 20000
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
TOKENS = ("9vw04", "9vwo4")
NPAIRS = 525

# Post-text-alnum pool, binding definition of seat 109: alnum
# chars of the original post text in PUZZLE.md, length 267.
POST_POOL = (
    "TodayIwantedtodosomethingspecial"
    "IvebeeninBitcoinformanyyearsnow"
    "AndIvelovedit"
    "Iwanttohaveyouallthechancetowin"
    "002bitcoin200000"
    "bestoflucktoyouall"
    "Everythingfortheprivatekeycanbefoundwithinthismessage"
    "Addressshowingproofoffunds9vw04"
    "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v"
)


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
    assert len(pairs) == NPAIRS, "pair count"
    assert len(CYCLE) == 26 and len(set(CYCLE)) == 26, "cycle shape"
    for flat, (letter, _digit) in enumerate(pairs):
        assert letter == CYCLE[flat % 26], "letter cycle"
    assert len(POST_POOL) == 267, "post pool length"
    return rows, pairs


ROWS, PAIRS = load_grid()
FLAT = "".join(letter + str(digit) for letter, digit in PAIRS)
assert len(FLAT) == 1050, "flat length"
GRID_LETTERS = "".join(letter for letter, _digit in PAIRS)
SPECIAL = [pair for pair in PAIRS if pair[0] in "MGNO"]
assert len(SPECIAL) == 80, "special pair count"


def source_for(letter):
    """(digits, anchor pair indices, colour-class letters)."""
    digits = [d for ltr, d in PAIRS if ltr == letter]
    anchors = [i for i, (ltr, _d) in enumerate(PAIRS)
               if ltr == letter]
    assert len(digits) == 20 and len(anchors) == 20, "source size"
    if letter in "MG":
        colour = "MG"          # blue class
    elif letter == "N":
        colour = "N"           # lavender class
    else:
        colour = "O"           # grey class
    return digits, anchors, colour


def scan_cont(digits, start, direction, take):
    """Continuous next-matching scan, 20 picks, wrap mod 525.

    take: "letter" (match pair's letter), "next_letter" (letter
    of the pair after the match, forward), "digit" (match digit).
    Pointer moves one step past the match in scan direction.
    """
    out = []
    ptr = start
    for d in digits:
        for step in range(NPAIRS):
            idx = (ptr + direction * step) % NPAIRS
            if PAIRS[idx][1] == d:
                break
        else:
            raise AssertionError("digit absent from grid")
        if take == "letter":
            out.append(PAIRS[idx][0])
        elif take == "next_letter":
            out.append(PAIRS[(idx + 1) % NPAIRS][0])
        elif take == "digit":
            out.append(str(PAIRS[idx][1]))
        else:
            raise ValueError("unknown take")  # name is ours, safe
        ptr = (idx + direction) % NPAIRS
    return "".join(out)


def scan_restart(digits, anchors):
    """Restart per anchor: seek forward exclusive from the anchor."""
    out = []
    for anchor, d in zip(anchors, digits):
        for step in range(1, NPAIRS + 1):
            idx = (anchor + step) % NPAIRS
            if PAIRS[idx][1] == d:
                break
        else:
            raise AssertionError("digit absent from grid")
        out.append(PAIRS[idx][0])
    return "".join(out)


def bucket_first20(digits, pool):
    """Bucket reading, first-appearance order, letter, first 20."""
    order = []
    for d in digits:
        if d not in order:
            order.append(d)
    for d in range(10):
        if d not in order:
            order.append(d)
    out = []
    for d in order:
        out.extend(letter for letter, digit in pool if digit == d)
    return "".join(out)[:20]


def cursor_extract(digits, pool, base, order):
    """Batches 11-12 cursor-advance: advance v+base, take element."""
    values = sorted(digits) if order == "sort" else list(digits)
    cursor = 0
    out = []
    for v in values:
        cursor = (cursor + v + base) % len(pool)
        out.append(pool[cursor])
    return "".join(out)


def middles_for(digits, anchors, colour):
    """Ordered (name, middle-or-None) list; None = dropped short."""
    assert len(digits) == 20 and len(anchors) == 20, "source size"
    middles = []
    middles.append(("cont_fwd",
                    scan_cont(digits, 0, 1, "letter")))
    middles.append(("restart_anchor",
                    scan_restart(digits, anchors)))
    middles.append(("cont_back",
                    scan_cont(digits, NPAIRS - 1, -1, "letter")))
    middles.append(("cont_fwd_next",
                    scan_cont(digits, 0, 1, "next_letter")))
    middles.append(("offset_plus_d1", "".join(
        PAIRS[(a + d + 1) % NPAIRS][0]
        for a, d in zip(anchors, digits))))
    middles.append(("offset_plus_dm1", "".join(
        PAIRS[(a + d - 1) % NPAIRS][0]
        for a, d in zip(anchors, digits))))
    middles.append(("char_skip_d", "".join(
        FLAT[(2 * a + 2 + d) % len(FLAT)]
        for a, d in zip(anchors, digits))))
    middles.append(("window_row", "".join(
        PAIRS[(a // 25) * 25 + d][0]
        for a, d in zip(anchors, digits))))
    middles.append(("window_block", "".join(
        PAIRS[((a // 26) * 26 + d) % NPAIRS][0]
        for a, d in zip(anchors, digits))))
    colour_pool = [pair for pair in PAIRS if pair[0] in colour]
    middles.append(("window_colour", "".join(
        colour_pool[d][0] for d in digits)))
    chunks = [10 * digits[i] + digits[i + 1] for i in range(0, 20, 2)]
    assert len(chunks) == 10, "chunk count"
    middles.append(("chunk_offset_pair", "".join(
        PAIRS[(anchors[2 * i] + chunks[i]) % NPAIRS][0]
        + str(PAIRS[(anchors[2 * i] + chunks[i]) % NPAIRS][1])
        for i in range(10))))
    middles.append(("chunk_abs_pair", "".join(
        PAIRS[v][0] + str(PAIRS[v][1]) for v in chunks)))
    pools = (("grid_letters", GRID_LETTERS),
             ("post_alnum", POST_POOL),
             ("alphabet", CYCLE))
    for pool_name, pool in pools:
        for base in (0, 1):
            for order in ("take", "sort"):
                middles.append((
                    "cursor_{}_base{}_{}".format(pool_name, base, order),
                    cursor_extract(digits, pool, base, order)))
    for i, anchor in enumerate(anchors):
        middles.append(("anchor_start_{:02d}".format(i),
                        scan_cont(digits, anchor, 1, "letter")))
    taked_chars = "".join(
        FLAT[(2 * a + 2 + k) % len(FLAT)]
        for a, d in zip(anchors, digits) for k in range(d))
    middles.append(("taked_chars",
                    taked_chars[:20] if len(taked_chars) >= 20
                    else None))
    taked_pairs = "".join(
        PAIRS[(a + 1 + k) % NPAIRS][0]
        + str(PAIRS[(a + 1 + k) % NPAIRS][1])
        for a, d in zip(anchors, digits) for k in range(d))
    middles.append(("taked_pairs",
                    taked_pairs[:20] if len(taked_pairs) >= 20
                    else None))
    taked_row = "".join(ROWS[a // 25][:d]
                         for a, d in zip(anchors, digits))
    middles.append(("taked_row",
                    taked_row[:20] if len(taked_row) >= 20 else None))
    middles.append(("bucket_all", bucket_first20(digits, PAIRS)))
    middles.append(("bucket_special",
                    bucket_first20(digits, SPECIAL)))
    middles.append(("cont_fwd_digit",
                    scan_cont(digits, 0, 1, "digit")))
    assert len(middles) == 50, "middle source count"
    for _name, middle in middles:
        assert middle is None or len(middle) == 20, "middle length"
    return middles


def heads_for(digits, middle, token):
    """Ordered (name, head6) list: token / cycle / grey rules."""
    rev = token[::-1]
    digit_chars = "".join(str(d) for d in digits)
    heads = [
        ("tok_plus_first", token + token[0]),
        ("first_plus_tok", token[0] + token),
        ("tok_plus_last", token + token[-1]),
        ("last_plus_tok", token[-1] + token),
        ("rev_plus_first", rev + rev[0]),
        ("first_plus_rev", rev[0] + rev),
        ("cycle_offset0", middle[:6]),
        ("cycle_offset5", middle[5:11]),
        ("cycle_offset10", middle[10:16]),
        ("cycle_offset15", middle[15:20] + middle[:1]),
        ("cycle_last6", middle[-6:]),
        ("cycle_rev_first6", middle[:6][::-1]),
        ("grey_first6", digit_chars[:6]),
        ("grey_last6", digit_chars[-6:]),
        ("grey_rev_first6", digit_chars[:6][::-1]),
        ("grey_sorted_asc",
         "".join(str(d) for d in sorted(digits)[:6])),
        ("grey_sorted_desc",
         "".join(str(d) for d in sorted(digits, reverse=True)[:6])),
        ("grey_cycle_letters",
         "".join(CYCLE[d] for d in digits[:6])),
    ]
    assert len(heads) == 18, "head rule count"
    for _name, head in heads:
        assert len(head) == 6, "head length"
    return heads


def family_runner(digits, anchors, colour):
    """Callable(harness) running the full head x token x middle grid."""
    middles = middles_for(digits, anchors, colour)
    admitted = [(name, m) for name, m in middles if m is not None]
    dropped = len(middles) - len(admitted)
    unique = len(set(m for _name, m in admitted))

    def run(h, family):
        offers = 0
        excluded_overlap = 0
        for _mname, middle in admitted:
            for token in TOKENS:
                for hname, head in heads_for(digits, middle, token):
                    if hname == "cycle_offset0" and token == "9vw04":
                        excluded_overlap += 1
                        continue
                    frame = head + token + middle + token
                    assert len(frame) == 36, "frame length"
                    offers += 1
                    h.check_string(frame, family, lanes=("sha256",))
        assert offers == len(admitted) * 35, "offer count"
        assert excluded_overlap == len(admitted), "excluded count"
        print("family={} middles_nominal={} middles_admitted={} "
              "middles_unique={} middles_dropped={} offers={} "
              "excluded_overlap={}".format(
                  family, len(middles), len(admitted), unique,
                  dropped, offers, excluded_overlap))

    return run


def main():
    grey, grey_anchors, grey_colour = source_for("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"
    shuffled = list(grey)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey), "shuffled is a permutation"

    sources = OrderedDict([
        ("real", (grey, grey_anchors, grey_colour)),
        ("control_M", source_for("M")),
        ("control_G", source_for("G")),
        ("control_N", source_for("N")),
        ("control_shuffled", (shuffled, grey_anchors, grey_colour)),
    ])
    # Pre-registered bound, checked before any oracle work:
    # 5 families x 50 middles x 35 offered cells = 8,750 <= cap.
    assert len(sources) * 50 * 35 <= CAP, "cap bound"
    runners = {name: family_runner(digits, anchors, colour)
               for name, (digits, anchors, colour) in sources.items()}
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            runners[name], name))
        for name in sources)
    return harness.Harness(cap=CAP).run(families)


if __name__ == "__main__":
    sys.exit(main())
