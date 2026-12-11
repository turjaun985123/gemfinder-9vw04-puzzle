"""Seat 152, batch 16, Round 2: mirror doubling of grey picks.

Pre-registration: agents/ROSTER2.md batch 16 agent 152 (mirror
doubling of grey picks: forward+reverse, reverse+forward,
interleavings; mask frame), scoped by the seat brief: best
extraction families (cursor/scan per agent-130 sources), lengths
20/40, lanes sha256/sha256d of the extract, mask-frame with
20-char middle variants, literal-WIF gate if 51/52, controls
M/G/N/shuffled(seed 20261211) identical, cap <= 20,000,
truncated = 0.

Base extracts (18 per family, each exactly 20 chars, identity
form; agent-130 section 4 numbering):
  scan cont-fwd take letter (item 1), scan restart-per-anchor
  take letter (item 2), scan cont-back take letter (item 3),
  per-anchor offset +(d+1) / +(d-1) take letter (items 5/6),
  two-digit chunk as absolute pair index take pair (item 12),
  cursor-advance digit granularity (item 13): pools
  grid-letters(525) / post-text-alnum(267) / alphabet-cycle(26)
  x base 0/1 x take-order/sorted-order = 12.
Controls use that letter's anchors+digits (M/G/N); shuffled uses
O anchors with grey digits shuffled by random.Random(20261211).
Identical pipeline for every family; counts separate.

Mirror forms per base extract X (R = reverse(X); 16 forms):
  length 40: X+R, R+X (both are exact palindromes, i.e. the
    even palindrome completions), block interleavings of X and
    R at block sizes 1/2/5/10, each starting with X and with R
    (8 forms);
  length 20: first 20 chars of the block-1 interleavings
    (X-first and R-first), and four half-palindrome completions
    X[:10]+reverse(X[:10]), reverse(X[:10])+X[:10],
    X[10:]+reverse(X[10:]), reverse(X[10:])+X[10:].
Odd palindrome completions (39 chars) are excluded by the
seat's length-20/40 scope, not silently added.

Lanes per unique form: sha256 and sha256d of the form itself.
Mask-frame lane: 20-char middle variants are, for a length-20
form, the form itself; for a length-40 form, its first 20,
last 20, even-position chars and odd-position chars. Frame is
canonical E2: middle[:6] + '9vw04' + middle + '9vw04' (36
chars), hashed sha256 and sha256d. Literal-WIF gate: no form
or frame is 51/52 chars (lengths are 20/40/36 by construction),
so gate evaluations = 0, asserted and printed, not assumed.

Overlap exclusion (exact repeats, counted, never re-offered):
bare X and bare R direct hashes are spent (074/121-129 scan
lanes, batches 11-12 cursor M0/M1 x E1/E3) and are not
generated. Frame middles equal to any base X or R are spent
(E2 frames of X and of reversed X in batches 11-13; batch-14
mask-middle work, demoted weak per agent-140 / batch-14
README) and are excluded as middles_excluded_spent. All other
forms/middles are new strings: prior mirror work reversed a
whole extract (M1) or framed X/R; it never hashed a doubled,
interleaved or half-palindromic string, nor framed an
even/odd-position or interleaving-derived middle. Within-seat
duplicate forms and middles are deduped in generation order
and counted. Residual overlap with seats outside the sources
above cannot be excluded by construction and is not claimed.

Accounting bound (truncated = 0 by construction): per family
forms generated 18 x 16 = 288, direct offers <= 576; middle
instances <= 18 x (6 + 10 x 4) = 828, frame offers <= 1,656;
total offers <= 2,232 per family, <= 11,160 over 5 families,
under the 20,000 cap (duplicates/invalid do not consume cap),
so the harness cannot truncate.

CI-only (workspace law: no local runs). Output is counts/hits
only; candidate strings, scalars and keys are never printed.
Exit code is harness.run(...): 0 = exhausted, hits 0; 2 = hit
(bare "HIT", reproduced privately from the deterministic order:
family real, control_M, control_G, control_N,
control_shuffled; within a family unique forms in generation
order x sha256/sha256d, then unique offered middles in
generation order x frame sha256/sha256d).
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
TOKEN = "9vw04"
# Post pool exactly as asserted in check_109_cross.py / used in 131.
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
BLOCK_SIZES = (1, 2, 5, 10)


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
    assert len(CYCLE) == 26 and len(set(CYCLE)) == 26, "cycle shape"
    for flat, (letter, _digit) in enumerate(pairs):
        assert letter == CYCLE[flat % 26], "letter cycle"
    assert len(POST_POOL) == 267, "post pool size"
    return pairs


PAIRS = load_pairs()
PAIR_STRINGS = [letter + str(digit) for letter, digit in PAIRS]
GRID_LETTERS = "".join(letter for letter, _digit in PAIRS)


def source_data(letter):
    """(digits, anchor pair indices) for one letter, reading order."""
    anchors = [i for i, (ltr, _d) in enumerate(PAIRS) if ltr == letter]
    digits = [PAIRS[i][1] for i in anchors]
    assert len(anchors) == 20 and len(digits) == 20, "source size"
    return digits, anchors


def scan_letter(digits, start, direction):
    """Next-matching scan, take letter, 20 picks, wrap mod 525."""
    out = []
    ptr = start % 525
    for k in range(20):
        d = digits[k % len(digits)]
        for step in range(525):
            idx = (ptr + direction * step) % 525
            if PAIRS[idx][1] == d:
                break
        else:
            raise AssertionError("digit absent from grid")
        out.append(PAIRS[idx][0])
        ptr = (idx + direction) % 525
    return "".join(out)


def cursor_extract(pool, digits, base, order_name):
    """ROSTER2 canonical cursor-advance, digit granularity, 20 picks."""
    values = digits if order_name == "take" else sorted(digits)
    cursor = 0
    out = []
    for v in values:
        cursor = (cursor + v + base) % len(pool)
        out.append(pool[cursor])
    result = "".join(out)
    assert len(result) == 20, "cursor extract length"
    return result


def base_extracts(digits, anchors):
    """The 18 pre-registered base extracts, in fixed order."""
    assert len(digits) == 20 and len(anchors) == 20, "source size"
    out = []
    # Agent-130 items 1/2/3: scan cont-fwd / restart / cont-back.
    out.append(scan_letter(digits, 0, 1))
    restart = []
    for k in range(20):
        d = digits[k]
        for step in range(1, 526):
            idx = (anchors[k] + step) % 525
            if PAIRS[idx][1] == d:
                break
        else:
            raise AssertionError("digit absent from grid")
        restart.append(PAIRS[idx][0])
    out.append("".join(restart))
    out.append(scan_letter(digits, 524, -1))
    # Items 5/6: per-anchor offset +(d+1) / +(d-1), take letter.
    for delta in (1, -1):
        out.append("".join(
            PAIRS[(a + d + delta) % 525][0]
            for a, d in zip(anchors, digits)))
    # Item 12: two-digit chunk as absolute pair index, take pair.
    chunks = [10 * digits[i] + digits[i + 1] for i in range(0, 20, 2)]
    assert all(0 <= v < 525 for v in chunks), "chunk index range"
    out.append("".join(PAIR_STRINGS[v] for v in chunks))
    # Item 13: cursor-advance, 3 pools x base 0/1 x take/sorted.
    for pool in (GRID_LETTERS, POST_POOL, CYCLE):
        for base in (0, 1):
            for order_name in ("take", "sort"):
                out.append(cursor_extract(pool, digits, base,
                                          order_name))
    assert len(out) == 18, "base extract count"
    assert all(len(x) == 20 for x in out), "base extract length"
    return out


def interleave(first, second, block):
    """Alternating blocks of `block` chars, first string leading."""
    assert len(first) == len(second) == 20, "interleave inputs"
    assert 20 % block == 0, "block divides 20"
    parts = []
    for i in range(0, 20, block):
        parts.append(first[i:i + block])
        parts.append(second[i:i + block])
    result = "".join(parts)
    assert len(result) == 40, "interleave length"
    return result


def mirror_forms(x):
    """The 16 pre-registered mirror forms of one base extract."""
    assert len(x) == 20, "mirror input length"
    r = x[::-1]
    forms = [x + r, r + x]
    for block in BLOCK_SIZES:
        forms.append(interleave(x, r, block))
        forms.append(interleave(r, x, block))
    forms.append(interleave(x, r, 1)[:20])
    forms.append(interleave(r, x, 1)[:20])
    forms.append(x[:10] + x[:10][::-1])
    forms.append(x[:10][::-1] + x[:10])
    forms.append(x[10:] + x[10:][::-1])
    forms.append(x[10:][::-1] + x[10:])
    assert len(forms) == 16, "mirror form count"
    assert all(len(f) == 40 for f in forms[:10]), "length-40 forms"
    assert all(len(f) == 20 for f in forms[10:]), "length-20 forms"
    # X+R and R+X are exact palindromes (even completions).
    assert forms[0] == forms[0][::-1], "fwd_rev palindrome"
    assert forms[1] == forms[1][::-1], "rev_fwd palindrome"
    return forms


def middle_variants(form):
    """20-char middle variants of one form, in fixed order."""
    if len(form) == 20:
        return [form]
    assert len(form) == 40, "middle variant input length"
    middles = [form[:20], form[20:], form[::2], form[1::2]]
    assert all(len(m) == 20 for m in middles), "middle length"
    return middles


def mask_frame(middle):
    """36 chars: head6 (first 6 of middle) + token + middle + token."""
    assert len(middle) == 20, "middle length"
    frame = middle[:6] + TOKEN + middle + TOKEN
    assert len(frame) == 36, "mask frame length"
    return frame


def family_runner(digits, anchors):
    bases = base_extracts(digits, anchors)
    # Spent frame middles: every base extract and its reversal.
    spent_middles = set(bases) | {x[::-1] for x in bases}
    generated_forms = []
    for x in bases:
        generated_forms.extend(mirror_forms(x))
    unique_forms = list(dict.fromkeys(generated_forms))
    assert len(generated_forms) == 288, "forms generated per family"
    assert all(len(f) in (20, 40) for f in unique_forms), \
        "form lengths 20/40 only"

    middle_instances = 0
    middles_excluded_spent = 0
    middles_duplicates = 0
    offered_middles = []
    offered_set = set()
    for form in unique_forms:
        for middle in middle_variants(form):
            middle_instances += 1
            if middle in spent_middles:
                middles_excluded_spent += 1
            elif middle in offered_set:
                middles_duplicates += 1
            else:
                offered_set.add(middle)
                offered_middles.append(middle)
    assert middle_instances <= 828, "middle instance bound"
    # Literal-WIF gate is vacuous: nothing here is 51/52 chars.
    literal_gate_evaluations = sum(
        1 for f in unique_forms if len(f) in (51, 52))
    assert literal_gate_evaluations == 0, "literal gate vacuous"

    def run(h, family):
        print("family={} bases={} forms_generated={} "
              "forms_unique={} forms_duplicates={} "
              "direct_offers={} middle_instances={} "
              "middles_excluded_spent={} middles_duplicates={} "
              "middles_offered={} frame_offers={} "
              "literal_gate_evaluations={}".format(
                  family, len(bases), len(generated_forms),
                  len(unique_forms),
                  len(generated_forms) - len(unique_forms),
                  2 * len(unique_forms), middle_instances,
                  middles_excluded_spent, middles_duplicates,
                  len(offered_middles), 2 * len(offered_middles),
                  literal_gate_evaluations))
        for form in unique_forms:
            h.check_string(form, family,
                           lanes=("sha256", "sha256d"))
        for middle in offered_middles:
            h.check_string(mask_frame(middle), family,
                           lanes=("sha256", "sha256d"))

    return run


def main():
    grey, grey_anchors = source_data("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"
    shuffled = list(grey)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey), \
        "shuffled is a permutation"

    sources = OrderedDict([
        ("real", (grey, grey_anchors)),
        ("control_M", source_data("M")),
        ("control_G", source_data("G")),
        ("control_N", source_data("N")),
        ("control_shuffled", (shuffled, grey_anchors)),
    ])
    runners = {name: family_runner(digits, anchors)
               for name, (digits, anchors) in sources.items()}
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            runners[name], name))
        for name in sources)
    return harness.Harness(cap=CAP).run(families)


if __name__ == "__main__":
    sys.exit(main())
