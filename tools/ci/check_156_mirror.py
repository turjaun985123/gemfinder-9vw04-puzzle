"""Seat 156, batch 16, Round 2: reversed pools and passphrases.

Pre-registration: agents/ROSTER2.md batch 16, agent 156 (reversed
post text / reversed token / reversed address as pools and
passphrases), extended in the seat brief to reversed grid strings.
Mirror hint: 2025-01-04; grey-map hint: 2026-12-11. This seat tests
reversal of the *pool / passphrase itself*, not reversal of an
extract (the M1 axis of batches 11-12, deliberately not re-run).

Reversed pools, in generation order (each is forward[::-1]):
  rev_post267       post-text-alnum pool of seats 109-112 reversed
  rev_token5        "40wv9"   (token "9vw04" reversed)
  rev_token_rep5    "4owv9"   (repaired token "9vwo4" reversed;
                    plain form spent by seat 072, excluded in passphrase lane)
  rev_address42     prize address reversed
  rev_grid_flat1050 grid rows joined, whole string reversed
  rev_grid_pairs1050 grid pairs in reverse order, pair intact
  rev_grid_letters525 pair letters reversed
  rev_grid_digits525  pair digits reversed

(a) Grey-map lane, per digit source (real grey O, control_M/G/N,
    control_shuffled = Random(20261211).shuffle of grey digits):
    Cursor (all 8 pools): cursor starts at pool index 0; for each
      value v advance by v+base modulo pool length, take pool
      element. Axes: granularity digit (20 values) / pair (10
      two-digit chunk values) x base 0/1 x order take/sorted x
      transform T1-T4 x encoding E1-E3 (canonical batches 11-12
      definitions; T4 = O->0 then swapcase, as in check_109).
      Extract length 20 (digit) or 10 (pair). No mirror axis:
      pool reversal is this seat's axis, and M1-of-reversed would
      blur into the spent forward-pool mirror cells.
    Scan (rev_post267 and rev_address42 only): pointer starts at
      index 0; for each source digit d (order take/sorted), advance
      forward wrapping to the next index i with pool[i] == str(d);
      take pool[i+1] (take_after, pointer -> i+2) or pool[i-1]
      (take_before, pointer -> i+1), indices modulo pool length.
      Extract length 20. If any sought digit is absent from the
      pool the extract is unavailable: counted, never offered, no
      rescue rule (rev_address42 has no "0", so sources containing
      0, incl. grey and shuffled, are unavailable there).
      Scan is not run on the grid pools: forward scan of the
      reversed grid string is seat 122's continuous-backward scan
      under another name, and the token/letter pools lack the
      digits the predicate needs. Declared, not silently dropped.
    Encoding E1 sha256(extract), E2 sha256(mask-frame: extract
      tiled to 6 + "9vw04" + extract tiled/truncated to 20 +
      "9vw04"), E3 sha256d(extract). No literal-WIF lane (extracts
      are 10/20 chars).
    Offers: cursor 8 pools x 2 x 2 x 2 x 4 x 3 = 768 per source;
      scan at most 2 x 2 x 2 x 4 x 3 = 192 per source (rev_post267
      always available, so at least 96). Five sources: at most
      4,800 map offers.
    Spent-cell exclusion: batches 11-12 ran the *forward*
      post-text pool (and forward grid-letters / digit-stream)
      cursor cube incl. mirror. Every pool here is reversed, so
      no cell coincides at mechanism level; coincidental extract
      equality with a spent string is not excluded and would
      surface only as an ordinary duplicate-class check.

(b) Passphrase lane: 12 base strings, in order: reversed raw post
    text, rev_post267, rev_token5, rev_token_rep5, rev_address42,
    rev_address42+rev_token5, rev_token5+rev_address42,
    rev_address42+rev_token_rep5, rev_grid_flat1050,
    rev_grid_pairs1050, rev_grid_letters525, rev_grid_digits525.
    Forms per base (28): case identity/lower/upper/swapcase, each
    as plain, 5-char chunks joined by space/dash/underscore,
    10-char chunks joined by space, plain with 0->o, plain with
    O->0. Lanes sha256 and sha256d per form: at most 672 offers.
    Control: shuffled-text equivalent of each base (characters
    shuffled with a fresh Random(20261211) per base) through the
    identical form pipeline: at most 672 offers. There is no
    digit source in this lane, so M/G/N controls do not apply;
    the shuffled-text control is the declared equivalent.
    Spent-form exclusion: a generated form exactly equal to
    "40wv9", the reversed address, or the reversed grid-flat
    string is counted as excluded_spent and not offered (seat 072
    already hashed those three plain strings under sha256 and
    sha256d). Case/repair variants that collapse onto one of
    those strings are excluded by the same string equality.
    Degeneracies (chunk joins on a 5-char base, repairs with
    nothing to repair, case variants of an already-lower string)
    are offered and counted as harness duplicates, not hidden.

Total offers at most 4,800 + 1,344 = 6,144, under the hard cap
20,000, so truncated must be 0. CI-only (workspace law: no local
runs). Output is counts/hits only; candidate strings, scalars and
keys are never printed (public token/address/grid/post text in
this docstring and code are puzzle data, not candidates). Exit
code is harness.run(...): 0 = exhausted, hits 0; 2 = hit (bare
"HIT", reproduced privately from the deterministic generation
order: map_real, map_control_M, map_control_G, map_control_N,
map_control_shuffled, pass_real, pass_control_shuffled_text;
within a map family pool order above, cursor axes then scan axes
as listed; within a passphrase family base order, case order,
form order, lanes sha256 then sha256d).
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
TOKEN = "9vw04"
TOKEN_REPAIRED = "9vwo4"
ADDRESS = "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v"

# Raw original post text exactly as in check_109 (public text).
RAW_POST = (
    "Today I wanted to do something special. I've been in Bitcoin "
    "for many years now. And I've loved it. I want to have you all "
    "the chance to win 0.02 bitcoin \u2248 $2,000.00 best of luck "
    "to you all. Everything for the private key can be found "
    "within this message. Address\u2b07\ufe0f showing proof of "
    "funds. 9vw04 bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v"
)
POOL = (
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

TRANSFORMS = ("T1", "T2", "T3", "T4")
ENCODINGS = ("E1", "E2", "E3")
CASES = ("identity", "lower", "upper", "swapcase")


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
GRID_FLAT = "".join(ROWS)
GRID_PAIRS = "".join(letter + str(digit) for letter, digit in PAIRS)
GRID_LETTERS = "".join(letter for letter, _d in PAIRS)
GRID_DIGITS = "".join(str(digit) for _l, digit in PAIRS)
GRID_PAIRS_REV = "".join(
    letter + str(digit) for letter, digit in reversed(PAIRS))

POOLS = OrderedDict([
    ("rev_post267", POOL[::-1]),
    ("rev_token5", TOKEN[::-1]),
    ("rev_token_rep5", TOKEN_REPAIRED[::-1]),
    ("rev_address42", ADDRESS[::-1]),
    ("rev_grid_flat1050", GRID_FLAT[::-1]),
    ("rev_grid_pairs1050", GRID_PAIRS_REV),
    ("rev_grid_letters525", GRID_LETTERS[::-1]),
    ("rev_grid_digits525", GRID_DIGITS[::-1]),
])
SCAN_POOLS = ("rev_post267", "rev_address42")


def digits_for(letter):
    digits = [digit for ltr, digit in PAIRS if ltr == letter]
    assert len(digits) == 20, "digit count"
    return digits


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


def mask_frame(extract):
    frame = tile_to(extract, 6) + "9vw04" + tile_to(extract, 20) \
        + "9vw04"
    assert len(frame) == 36, "mask frame length"
    return frame


def offer_extract(h, family, extract):
    """T1-T4 x E1-E3 for one extract; return offers made (12)."""
    offers = 0
    for tname in TRANSFORMS:
        shaped = transform(extract, tname)
        for encoding in ENCODINGS:
            if encoding == "E1":
                h.check_string(shaped, family, lanes=("sha256",))
            elif encoding == "E2":
                h.check_string(mask_frame(shaped), family,
                               lanes=("sha256",))
            else:
                h.check_string(shaped, family, lanes=("sha256d",))
            offers += 1
    return offers


def cursor_extract(pool, values, base):
    cursor = 0
    out = []
    for v in values:
        cursor = (cursor + v + base) % len(pool)
        out.append(pool[cursor])
    return "".join(out)


def scan_extract(pool, digits, take):
    """Next-matching-digit scan; None if a sought digit is absent."""
    if any(str(d) not in pool for d in digits):
        return None
    ptr = 0
    out = []
    for d in digits:
        for step in range(len(pool)):
            idx = (ptr + step) % len(pool)
            if pool[idx] == str(d):
                break
        else:
            return None
        if take == "after":
            out.append(pool[(idx + 1) % len(pool)])
            ptr = (idx + 2) % len(pool)
        else:
            out.append(pool[(idx - 1) % len(pool)])
            ptr = (idx + 1) % len(pool)
    extract = "".join(out)
    assert len(extract) == len(digits), "scan extract length"
    return extract


def map_runner(digits):
    assert len(digits) == 20, "value count"
    chunk_values = [digits[i] * 10 + digits[i + 1]
                    for i in range(0, 20, 2)]

    def run(h, family):
        offers = 0
        scan_unavailable = 0
        for pool_name, pool in POOLS.items():
            for granularity in ("digit", "pair"):
                values = digits if granularity == "digit" \
                    else chunk_values
                for base in (0, 1):
                    for order in ("take", "sort"):
                        ordered = values if order == "take" \
                            else sorted(values)
                        extract = cursor_extract(pool, ordered, base)
                        assert len(extract) == len(values), \
                            "cursor extract length"
                        offers += offer_extract(h, family, extract)
            if pool_name in SCAN_POOLS:
                for order in ("take", "sort"):
                    ordered = digits if order == "take" \
                        else sorted(digits)
                    for take in ("after", "before"):
                        extract = scan_extract(pool, ordered, take)
                        if extract is None:
                            scan_unavailable += 1
                            continue
                        offers += offer_extract(h, family, extract)
        assert offers <= 960, "map offer bound"
        print("family={} map_offers={} scan_unavailable={}".format(
            family, offers, scan_unavailable))

    return run


def passphrase_bases():
    return [
        ("rev_raw_post", RAW_POST[::-1]),
        ("rev_post267", POOLS["rev_post267"]),
        ("rev_token5", POOLS["rev_token5"]),
        ("rev_token_rep5", POOLS["rev_token_rep5"]),
        ("rev_address42", POOLS["rev_address42"]),
        ("rev_address_plus_rev_token",
         POOLS["rev_address42"] + POOLS["rev_token5"]),
        ("rev_token_plus_rev_address",
         POOLS["rev_token5"] + POOLS["rev_address42"]),
        ("rev_address_plus_rev_token_rep",
         POOLS["rev_address42"] + POOLS["rev_token_rep5"]),
        ("rev_grid_flat1050", POOLS["rev_grid_flat1050"]),
        ("rev_grid_pairs1050", POOLS["rev_grid_pairs1050"]),
        ("rev_grid_letters525", POOLS["rev_grid_letters525"]),
        ("rev_grid_digits525", POOLS["rev_grid_digits525"]),
    ]


def case_variant(s, case):
    if case == "identity":
        return s
    if case == "lower":
        return s.lower()
    if case == "upper":
        return s.upper()
    return s.swapcase()


def chunk_join(s, size, sep):
    return sep.join(s[i:i + size] for i in range(0, len(s), size))


def forms_of(base):
    """28 forms: 4 cases x (plain, chunk5 x3 seps, chunk10 space,
    0->o plain, O->0 plain), in that order."""
    forms = []
    for case in CASES:
        t = case_variant(base, case)
        forms.append(t)
        forms.append(chunk_join(t, 5, " "))
        forms.append(chunk_join(t, 5, "-"))
        forms.append(chunk_join(t, 5, "_"))
        forms.append(chunk_join(t, 10, " "))
        forms.append(t.replace("0", "o"))
        forms.append(t.replace("O", "0"))
    assert len(forms) == 28, "form count"
    return forms


SPENT_FORMS = frozenset([
    "40wv9", "4owv9", ADDRESS[::-1], GRID_FLAT[::-1],
])


def passphrase_runner(bases):
    assert len(bases) == 12, "base count"

    def run(h, family):
        offers = 0
        excluded_spent = 0
        for _name, base in bases:
            for form in forms_of(base):
                if form in SPENT_FORMS:
                    excluded_spent += 1
                    continue
                h.check_string(form, family,
                               lanes=("sha256", "sha256d"))
                offers += 2
        assert offers <= 672, "passphrase offer bound"
        print("family={} pass_offers={} excluded_spent={}".format(
            family, offers, excluded_spent))

    return run


def main():
    assert "".join(c for c in RAW_POST if c.isalnum()) == POOL, \
        "pool projection"
    assert len(POOL) == 267 and POOL.isalnum(), "pool shape"
    assert TOKEN[::-1] == "40wv9", "reversed token"
    assert TOKEN_REPAIRED[::-1] == "4owv9", "reversed repaired token"
    assert len(ADDRESS) == 42, "address length"
    assert GRID_PAIRS == GRID_FLAT, "pair string is flat grid"
    assert len(GRID_FLAT) == 1050, "grid flat length"
    expected_lengths = {
        "rev_post267": 267, "rev_token5": 5, "rev_token_rep5": 5,
        "rev_address42": 42, "rev_grid_flat1050": 1050,
        "rev_grid_pairs1050": 1050, "rev_grid_letters525": 525,
        "rev_grid_digits525": 525,
    }
    for pool_name, pool in POOLS.items():
        assert len(pool) == expected_lengths[pool_name], "pool length"
    assert POOLS["rev_post267"] != POOL, "reversal is not identity"
    assert "0" not in POOLS["rev_address42"], "address has no zero"
    assert all(str(d) in POOLS["rev_post267"] for d in range(10)), \
        "post pool digit coverage"

    grey = digits_for("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"
    shuffled = list(grey)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey), "shuffled permutation"

    map_sources = OrderedDict([
        ("map_real", grey),
        ("map_control_M", digits_for("M")),
        ("map_control_G", digits_for("G")),
        ("map_control_N", digits_for("N")),
        ("map_control_shuffled", shuffled),
    ])
    families = OrderedDict()
    for name, digits in map_sources.items():
        runner = map_runner(digits)
        families[name] = (lambda r, fam: lambda h: r(h, fam))(
            runner, name)

    bases = passphrase_bases()
    shuffled_bases = []
    for name, base in bases:
        chars = list(base)
        random.Random(SHUFFLE_SEED).shuffle(chars)
        shuffled_base = "".join(chars)
        assert sorted(shuffled_base) == sorted(base), \
            "shuffled text is a permutation"
        shuffled_bases.append((name, shuffled_base))
    for name, base_list in (
            ("pass_real", bases),
            ("pass_control_shuffled_text", shuffled_bases)):
        runner = passphrase_runner(base_list)
        families[name] = (lambda r, fam: lambda h: r(h, fam))(
            runner, name)

    return harness.Harness(cap=20000).run(families)


if __name__ == "__main__":
    sys.exit(main())
