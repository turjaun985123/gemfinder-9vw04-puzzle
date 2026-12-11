"""Seat 133, batch 14, Round 2: each-char-twice filter on middles/frames.

Question: agent 017 priced "each of the 5 token chars exactly twice"
in a uniform 52-char Base58 string (P=9.44e-5, 13.37 bits); agent 070
showed that price does not transfer to type-constrained extractions
(digit slots 1/10, letter slots 1/26, case folded). Agent 130 froze
the admissible 20-char middle mechanisms for batch 14. This seat
applies the each-char-twice filter at BOTH levels it could mean, and
censuses pass rates against type-constrained chance, per family:

  middle level   each token char exactly twice (and >= twice) inside
                 the 20-char middle alone;
  frame level    each token char exactly twice inside the whole
                 36-char mask frame head6 + token + middle20 + token.
                 The two token copies already supply each char twice,
                 so frame-exactly-twice is EQUIVALENT to head+middle
                 containing ZERO token chars (asserted in CI below),
                 and frame-at-least-twice is vacuous (true by
                 construction, never counted as a pass). Middle-twice
                 and frame-twice are mutually exclusive: a middle with
                 each char twice pushes every frame count to >= 4.

Forms (pre-declared, all censused, none shopped after the fact):
  literal   token 9vw04, case-folded counts (middle lowercased first;
            grid middles are uppercase, so unfolded v/w can never
            occur in them -- the case-sensitive census is printed
            separately to make that structural zero visible);
  repaired  token 9vwo4 (0->o, agent 017/070), case-folded;
  case      literal token, case-sensitive counts on the raw middle /
            raw canonical frame (uppercase V/W/O are then distinct
            glyphs from v/w/o and do not count).

Chance accounting (agent 070 null, conditioned on each candidate's
realised type counts nL letter slots + nD digit slots = 20, values
uniform within type, case folded): expected pass counts are summed
per candidate from the exact formulas
  P(exactly twice each) =
      [nL!/(2!^a (nL-2a)!) (1/26)^(2a) ((26-a)/26)^(nL-2a)]
    * [nD!/(2!^b (nD-2b)!) (1/10)^(2b) ((10-b)/10)^(nD-2b)]
  P(zero token chars) = ((26-a)/26)^nL * ((10-b)/10)^nD
with (a, b) = (2, 3) literal, (3, 2) repaired; zero when the type
counts cannot hold the required copies (e.g. letters-only middles
can never pass middle-exactly-twice: no digit slots). Expected
counts are summed over UNIQUE middles per family (first occurrence
only; generated/pass counts are over all generated, duplicates
included, and the unique count is printed beside them), so a
mechanism family that collapses to few distinct middles does not
inflate its own chance accounting. The null is a
reference, not a claim about the deterministic mechanisms; the
M/G/N/shuffled controls through the identical pipeline are the
empirical calibration, reported separately, never merged.

Middle mechanisms (agent 130 tiers 1-2 subset, exact-20 or declared
first-20 marked in the agent file; identity middle, no transforms):
next-matching fwd/back/restart/next-letter, per-anchor offsets
+(d+1)/+(d-1), char-level skip-d, cursor-advance (digit granularity,
base 0/1, take/sorted) over grid-letters / alphabet-cycle /
digit-stream / grid-pairs(first-20) / post-text-alnum pools,
two-digit-chunk offset-from-first-anchor take-pair, bucket
first-appearance (all / coloured) first-20, take-d runs
(chars/pairs/row) first-20, and next-matching fwd from each of the
20 anchors as start. At most 53 middles per source, 5 sources
(real O grey, control_M/G/N, control_shuffled seed 20261211).

Oracle checks (filter ranks, never vetoes -- agent 070): EVERY
middle's canonical literal frame and repaired frame are sha256
checked regardless of filter outcome (head6 = first 6 of middle,
the ROSTER2 E2 convention; seat 132 owns head-rule variants).
Filter passers (folded middle-exactly-twice or folded zero-token,
either form) additionally get sha256(middle) and sha256d(literal
frame). Offers <= 265 * 4 = 1,060; hard cap 20,000 oracle checks
(real + controls), harness-enforced; truncated must be 0.

CI-only (workspace law: no local runs). Output is counts/hits and
expected-count arithmetic only; candidate strings, scalars and keys
are never printed. Exit code is harness.run(...): 0 = exhausted,
hits 0; 2 = hit (bare "HIT", reproduced privately from the
deterministic order: family real, control_M, control_G, control_N,
control_shuffled; within a family mechanism order as built below,
literal frame then repaired frame, then passer extras).
"""
import math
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
NPAIRS = 525
COLOURED = frozenset("MGNO")
ALPHABET_POOL = "TUVWYZROBMJKHLXQNPACDEFGIS"
# Post-text alnum pool, binding definition from seat 109 (public post
# text in PUZZLE.md, alnum projection, 267 chars).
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
assert len(POST_POOL) == 267, "post pool size"
assert sorted(ALPHABET_POOL) == list(
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ"), "alphabet pool permutation"

# (form name, token, letter targets a, digit targets b)
FORMS = (("lit", "9vw04", 2, 3), ("rep", "9vwo4", 3, 2))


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
    assert len(pairs) == NPAIRS, "pair count"
    return pairs


PAIRS = load_pairs()
LETTERS = [letter for letter, _digit in PAIRS]
DIGITS = [digit for _letter, digit in PAIRS]
FLAT = "".join(letter + str(digit) for letter, digit in PAIRS)
assert len(FLAT) == 1050, "flat length"
assert set(DIGITS) == set(range(10)), "every digit occurs in grid"


def anchors_for(letter):
    return [i for i, ltr in enumerate(LETTERS) if ltr == letter]


def digits_for(letter):
    digits = [DIGITS[i] for i in anchors_for(letter)]
    assert len(digits) == 20, "digit count"
    return digits


# --- Middle mechanisms: each returns an exact-20 string ----------------

def scan_letter(digits, direction, start, take_next=False):
    """Continuous next-matching scan, 20 picks, wrap mod 525."""
    out = []
    p = start % NPAIRS
    for d in digits:
        while DIGITS[p] != d:
            p = (p + direction) % NPAIRS
        pick = (p + direction) % NPAIRS if take_next else p
        out.append(LETTERS[pick])
        p = (p + direction) % NPAIRS
    return "".join(out)


def restart_letter(digits, anchors):
    """Per pick, seek forward exclusive from that pick's own anchor."""
    out = []
    for anchor, d in zip(anchors, digits):
        p = (anchor + 1) % NPAIRS
        while DIGITS[p] != d:
            p = (p + 1) % NPAIRS
        out.append(LETTERS[p])
    return "".join(out)


def cursor(pool, digits, base, order):
    """ROSTER2 cursor-advance: advance by v+base mod pool, take."""
    values = digits if order == "take" else sorted(digits)
    pos = 0
    out = []
    for v in values:
        pos = (pos + v + base) % len(pool)
        out.append(pool[pos])
    return "".join(out)


def bucket_letter(digits, coloured_only):
    """First-appearance bucket order, take letter, first 20."""
    order = []
    for d in digits:
        if d not in order:
            order.append(d)
    order.extend(d for d in range(10) if d not in order)
    out = []
    for d in order:
        for letter, digit in PAIRS:
            if digit == d and (not coloured_only
                               or letter in COLOURED):
                out.append(letter)
    assert len(out) >= 20, "bucket pool too small"
    return "".join(out[:20])


def middles_for(digits, anchors):
    """(mechanism, middle20) list in deterministic generation order.

    A take-d mechanism whose natural concatenation is under 20 chars
    is dropped (returned in the dropped list), never tiled up:
    agent 130's exact-20 rule.
    """
    assert len(digits) == 20 and len(anchors) == 20, "source shape"
    out = []
    dropped = []

    def add(name, middle):
        assert len(middle) == 20, "middle length"
        out.append((name, middle))

    add("scan_fwd_letter", scan_letter(digits, 1, 0))
    add("scan_back_letter", scan_letter(digits, -1, NPAIRS - 1))
    add("scan_restart_letter", restart_letter(digits, anchors))
    add("scan_nextletter", scan_letter(digits, 1, 0, take_next=True))
    add("anchor_off_p1", "".join(
        LETTERS[(a + d + 1) % NPAIRS]
        for a, d in zip(anchors, digits)))
    add("anchor_off_m1", "".join(
        LETTERS[(a + d - 1) % NPAIRS]
        for a, d in zip(anchors, digits)))
    add("char_skip", "".join(
        FLAT[(a * 2 + 1 + d + 1) % len(FLAT)]
        for a, d in zip(anchors, digits)))

    pools = OrderedDict([
        ("cursor_gridletters", "".join(LETTERS)),
        ("cursor_alphabet", ALPHABET_POOL),
        ("cursor_digitstream", "".join(str(d) for d in DIGITS)),
        ("cursor_gridpairs20",
         [letter + str(digit) for letter, digit in PAIRS]),
        ("cursor_posttext", POST_POOL),
    ])
    for pool_name, pool in pools.items():
        for base in (0, 1):
            for order in ("take", "sort"):
                # Grid-pairs takes yield 40 chars; declared first-20.
                add("{}_{}_{}".format(pool_name, base, order),
                    cursor(pool, digits, base, order)[:20])

    chunk = []
    for i in range(10):
        v = 10 * digits[2 * i] + digits[2 * i + 1]
        letter, digit = PAIRS[(anchors[2 * i] + v) % NPAIRS]
        chunk.append(letter + str(digit))
    add("chunk_offset_pair", "".join(chunk))

    add("bucket_firstapp", bucket_letter(digits, False))
    add("bucket_firstapp_coloured", bucket_letter(digits, True))

    take_chars = "".join(
        FLAT[(a + 1) * 2 + k] if (a + 1) * 2 + k < len(FLAT)
        else FLAT[((a + 1) * 2 + k) % len(FLAT)]
        for a, d in zip(anchors, digits) for k in range(d))
    take_pairs = "".join(
        LETTERS[(a + 1 + k) % NPAIRS]
        + str(DIGITS[(a + 1 + k) % NPAIRS])
        for a, d in zip(anchors, digits) for k in range(d))
    take_row = "".join(
        FLAT[(a // 25) * 50:(a // 25) * 50 + d]
        for a, d in zip(anchors, digits))
    for name, natural in (("taked_chars20", take_chars),
                          ("taked_pairs20", take_pairs),
                          ("taked_row20", take_row)):
        if len(natural) >= 20:
            add(name, natural[:20])
        else:
            dropped.append(name)

    for anchor in anchors:
        add("anchorstart_scan_fwd", scan_letter(digits, 1, anchor))

    assert len(out) + len(dropped) == 53, "mechanism count"
    return out, dropped


# --- Filter + chance accounting ----------------------------------------

def prob_exactly_twice(n_letters, n_digits, a, b):
    """Type-constrained P(each of a letter + b digit targets twice)."""
    if n_letters < 2 * a or n_digits < 2 * b:
        return 0.0
    p_letters = (math.factorial(n_letters)
                 / (2 ** a * math.factorial(n_letters - 2 * a))
                 * (1.0 / 26) ** (2 * a)
                 * ((26 - a) / 26.0) ** (n_letters - 2 * a))
    p_digits = (math.factorial(n_digits)
                / (2 ** b * math.factorial(n_digits - 2 * b))
                * (1.0 / 10) ** (2 * b)
                * ((10 - b) / 10.0) ** (n_digits - 2 * b))
    return p_letters * p_digits


def prob_zero(n_letters, n_digits, a, b):
    """Type-constrained P(no token char at all): frame compatibility."""
    return (((26 - a) / 26.0) ** n_letters
            * ((10 - b) / 10.0) ** n_digits)


def census_row(middle):
    """Filter outcomes + expected counts for one middle (no printing
    of the middle itself anywhere)."""
    folded = middle.lower()
    n_letters = sum(1 for c in middle if c.isalpha())
    n_digits = sum(1 for c in middle if c.isdigit())
    assert n_letters + n_digits == 20, "middle type counts"
    row = {}
    for form, token, a, b in FORMS:
        counts = [folded.count(c) for c in token]
        row[form + "_exact_mid"] = all(c == 2 for c in counts)
        row[form + "_ge2_mid"] = all(c >= 2 for c in counts)
        row[form + "_zero_mid"] = all(c == 0 for c in counts)
        # Canonical frame: head6 is a slice of the middle, so folded
        # frame-exactly-twice must equal zero-token in the middle.
        frame = (middle[:6] + token + middle + token).lower()
        frame_counts = [frame.count(c) for c in token]
        assert all(c == 2 for c in frame_counts) == \
            row[form + "_zero_mid"], "frame/middle equivalence"
        assert all(c >= 2 for c in frame_counts), \
            "frame at-least-twice is vacuous"
        row["exp_" + form + "_exact"] = prob_exactly_twice(
            n_letters, n_digits, a, b)
        row["exp_" + form + "_zero"] = prob_zero(
            n_letters, n_digits, a, b)
    # Case-sensitive literal census on the raw middle.
    raw_counts = [middle.count(c) for c in "9vw04"]
    row["case_exact_mid"] = all(c == 2 for c in raw_counts)
    row["case_zero_mid"] = all(c == 0 for c in raw_counts)
    row["passer"] = any(row[form + suffix] for form, _t, _a, _b
                        in FORMS
                        for suffix in ("_exact_mid", "_zero_mid"))
    return row


COUNT_KEYS = ("lit_exact_mid", "lit_ge2_mid", "lit_zero_mid",
              "rep_exact_mid", "rep_ge2_mid", "rep_zero_mid",
              "case_exact_mid", "case_zero_mid", "passer")
EXP_KEYS = ("exp_lit_exact", "exp_lit_zero",
            "exp_rep_exact", "exp_rep_zero")


def family_runner(digits, anchors):
    def run(h, family):
        middles, dropped = middles_for(digits, anchors)
        per_mech = OrderedDict()
        family_unique = set()
        offers = 0
        for mech, middle in middles:
            st = per_mech.setdefault(mech, {
                "generated": 0, "unique": set(),
                "counts": dict.fromkeys(COUNT_KEYS, 0),
                "expected": dict.fromkeys(EXP_KEYS, 0.0)})
            st["generated"] += 1
            st["unique"].add(middle)
            is_new = middle not in family_unique
            family_unique.add(middle)
            row = census_row(middle)
            for key in COUNT_KEYS:
                st["counts"][key] += 1 if row[key] else 0
            if is_new:
                for key in EXP_KEYS:
                    st["expected"][key] += row[key]
            # Oracle: every canonical frame, filter never vetoes.
            literal_frame = middle[:6] + "9vw04" + middle + "9vw04"
            repaired_frame = middle[:6] + "9vwo4" + middle + "9vwo4"
            assert len(literal_frame) == 36, "frame length"
            h.check_string(literal_frame, family, lanes=("sha256",))
            h.check_string(repaired_frame, family, lanes=("sha256",))
            offers += 2
            if row["passer"]:
                h.check_string(middle, family, lanes=("sha256",))
                h.check_string(literal_frame, family,
                               lanes=("sha256d",))
                offers += 2
        assert offers <= 4 * 53, "offer bound"
        total_counts = dict.fromkeys(COUNT_KEYS, 0)
        total_expected = dict.fromkeys(EXP_KEYS, 0.0)
        for mech, st in per_mech.items():
            for key in COUNT_KEYS:
                total_counts[key] += st["counts"][key]
            for key in EXP_KEYS:
                total_expected[key] += st["expected"][key]
            print("family={} mech={} generated={} unique={} "
                  "lit_exact={} lit_ge2={} lit_zero={} "
                  "rep_exact={} rep_ge2={} rep_zero={} "
                  "case_exact={} case_zero={} passer={} "
                  "exp_lit_exact={:.6g} exp_lit_zero={:.6g} "
                  "exp_rep_exact={:.6g} exp_rep_zero={:.6g}".format(
                      family, mech, st["generated"], len(st["unique"]),
                      st["counts"]["lit_exact_mid"],
                      st["counts"]["lit_ge2_mid"],
                      st["counts"]["lit_zero_mid"],
                      st["counts"]["rep_exact_mid"],
                      st["counts"]["rep_ge2_mid"],
                      st["counts"]["rep_zero_mid"],
                      st["counts"]["case_exact_mid"],
                      st["counts"]["case_zero_mid"],
                      st["counts"]["passer"],
                      st["expected"]["exp_lit_exact"],
                      st["expected"]["exp_lit_zero"],
                      st["expected"]["exp_rep_exact"],
                      st["expected"]["exp_rep_zero"]))
        print("family={} census generated={} unique={} dropped={} "
              "lit_exact={} lit_ge2={} lit_zero={} rep_exact={} "
              "rep_ge2={} rep_zero={} case_exact={} case_zero={} "
              "passer={} exp_lit_exact={:.6g} exp_lit_zero={:.6g} "
              "exp_rep_exact={:.6g} exp_rep_zero={:.6g} "
              "offers={}".format(
                  family, len(middles), len(family_unique),
                  len(dropped),
                  total_counts["lit_exact_mid"],
                  total_counts["lit_ge2_mid"],
                  total_counts["lit_zero_mid"],
                  total_counts["rep_exact_mid"],
                  total_counts["rep_ge2_mid"],
                  total_counts["rep_zero_mid"],
                  total_counts["case_exact_mid"],
                  total_counts["case_zero_mid"],
                  total_counts["passer"],
                  total_expected["exp_lit_exact"],
                  total_expected["exp_lit_zero"],
                  total_expected["exp_rep_exact"],
                  total_expected["exp_rep_zero"],
                  offers))

    return run


def main():
    grey = digits_for("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"
    assert anchors_for("O") == [7 + 26 * k for k in range(20)], \
        "O anchor positions"

    shuffled = list(grey)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey), "shuffled is a permutation"

    sources = OrderedDict([
        ("real", (grey, anchors_for("O"))),
        ("control_M", (digits_for("M"), anchors_for("M"))),
        ("control_G", (digits_for("G"), anchors_for("G"))),
        ("control_N", (digits_for("N"), anchors_for("N"))),
        ("control_shuffled", (shuffled, anchors_for("O"))),
    ])
    for _name, (_digits, anchors) in sources.items():
        assert len(anchors) == 20, "anchor count"
    runners = {name: family_runner(digits, anchors)
               for name, (digits, anchors) in sources.items()}
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            runners[name], name))
        for name in sources)
    return harness.Harness(cap=20000).run(families)


if __name__ == "__main__":
    sys.exit(main())
