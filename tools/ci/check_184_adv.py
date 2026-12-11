"""Seat 184, batch 19, Round 2: token assumed misdirection.

Token-free mechanism under test (pre-registered in
experiments/batch-19/agent-184.md): a grey-map extract (or the whole
grid) is itself the passphrase / payload, converted to a scalar with
NO token, NO mask frame, NO 0->o repair anywhere in the pipeline.

Already covered elsewhere and deliberately NOT re-run here:
E1 sha256(extract) and E3 sha256(sha256(extract)) over the canonical
cursor-advance cross-product (batches 11-12, 960 combos), scan
semantics (batch 13), mirror readings (batch 16), hash chains
(seat 165), whole-grid sha256/sha256d BE/LE (seat 072), mask-frame
E2 (batch 14, demoted weak). This seat spends its cap only on the
unspent encoding tail those seats excluded by name (agent 033:
PBKDF2/scrypt excluded as unbounded; agent 168: salted/stretched
variants a surviving shape): standard wallet KDFs and direct scalar
decodings applied to canonical extracts and whole-grid forms.

Extracts per source (38 base): direct 6 (digit string, reversed,
sorted asc/desc, letter+digit pairs, digit+letter pairs) + cursor-
advance 32 (pools grid-letters / grid-pairs / grid-digits / alphabet
cycle x base 0/1 x granularity digit/pair x order as-listed/sorted;
ROSTER2 batches 11-12 semantics, post-text pool excluded because it
contains the token). Shaping: identity / lowercase x mirror M0/M1
= 152 shaped strings per source. Sources: real (grey O), controls
M / G / N anchors and shuffled grey digits (seed 20261211), all
through the identical pipeline, counts separate, never merged.

Encodings per shaped string (<=23 offers; inapplicable direct lanes
are not offered):
  cheap hashes (7): sha512 first/second half, sha3-256, blake2s-256,
    blake2b-32, shake128-32, shake256-32 (all BE scalar).
  direct payload (<=5): utf8 BE / LE integer, decimal integer
    (digit strings), hex integer (hex strings), base36 integer
    (alphanumeric; subsumes a base58-integer reading numerically
    only where digits/letters coincide -- it does not, so base58
    integer is a 6th lane when every char is Base58).
  wallet KDFs (10): PBKDF2-HMAC-SHA512, 2048 iterations, dklen 64,
    salts "mnemonic" / "electrum" / "" -> first half, second half,
    and BIP32 master IL = HMAC-SHA512("Bitcoin seed", seed)[:32]
    (9); PBKDF2-HMAC-SHA256, 10000 iterations, salt "", dklen 32 (1).
  scrypt (1): n=16384, r=8, p=1, salt "", dklen 32.
WarpWallet lane (4 inputs/source: digit string, pair string, first
two cursor extracts in generation order): scrypt n=2^18,r=8,p=1
salt b"\\x01" XOR PBKDF2-HMAC-SHA256 65536 salt b"\\x02" -- the
standard construction with empty email salt, labelled nonstandard
in the seat file; 20 offers total.
Whole-grid forms (12): concatenated, newline-joined, digits only,
letters only, digit-letter pair swap, column-major, per-row
reversed, whole reversed, lowercase, digits reversed, letters
reversed, rows reversed; same <=23 encodings. Control: identical
forms of a grid with the digit stream shuffled (seed 20261211),
letters unchanged (letters-only forms duplicate by construction
and are counted as duplicates by the harness).

Accounting: extracts 152 x 5 sources x <=24 offers (23 + base58)
= <=18,240; whole-grid 12 x 2 x <=24 = <=576; WarpWallet 20.
Total offers <=18,836 < cap 20,000, so truncated must be 0.

CI-only (workspace law: no local runs). Counts/hits only; candidate
strings, scalars and keys are never printed. Exit code is
harness.run(...): 0 = exhausted hits 0; 2 = hit (bare "HIT",
reproduced privately from deterministic order: families real,
control_M, control_G, control_N, control_shuffled, grid_real,
grid_control_shuffled; within a family extracts in generation
order, shaping identity/lowercase x M0/M1, encodings in the order
listed above, WarpWallet last).
"""
import hashlib
import hmac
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
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
ROWS, PAIR_COLS, NPAIRS = 21, 25, 525
SOURCE_LETTER = {"real": "O", "control_M": "M", "control_G": "G",
                 "control_N": "N", "control_shuffled": "O"}
FAMILIES = ("real", "control_M", "control_G", "control_N",
            "control_shuffled", "grid_real", "grid_control_shuffled")
BASE_EXTRACTS = 38
SHAPED_PER_SOURCE = 152
MAX_OFFERS_PER_STRING = 24
OFFER_BOUND = SHAPED_PER_SOURCE * 5 * MAX_OFFERS_PER_STRING \
    + 12 * 2 * MAX_OFFERS_PER_STRING + 20


def load_rows():
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == ROWS and all(len(r) == 50 for r in rows), \
        "grid shape"
    return rows


ROWS_TEXT = load_rows()
PAIRS = [(row[i], int(row[i + 1])) for row in ROWS_TEXT
         for i in range(0, 50, 2)]
assert len(PAIRS) == NPAIRS, "pair count"
assert all(PAIRS[i][0] == CYCLE[i % 26] for i in range(NPAIRS)), \
    "letter cycle"


def source_digits(family):
    letter = SOURCE_LETTER[family]
    digits = [d for ltr, d in PAIRS if ltr == letter]
    assert len(digits) == 20, "anchor count"
    if family == "real":
        assert "".join(str(d) for d in digits) == GREY_DIGITS, \
            "grey digits"
    if family == "control_shuffled":
        shuffled = list(digits)
        random.Random(SHUFFLE_SEED).shuffle(shuffled)
        assert sorted(shuffled) == sorted(digits), "shuffle permutes"
        digits = shuffled
    return digits


def base_extracts(family):
    letter = SOURCE_LETTER[family]
    digits = source_digits(family)
    digit_str = "".join(str(d) for d in digits)
    extracts = [digit_str, digit_str[::-1],
                "".join(sorted(digit_str)),
                "".join(sorted(digit_str, reverse=True)),
                "".join(letter + str(d) for d in digits),
                "".join(str(d) + letter for d in digits)]
    pools = ([ltr for ltr, _d in PAIRS],
             [ltr + str(d) for ltr, d in PAIRS],
             [str(d) for _ltr, d in PAIRS],
             list(CYCLE))
    for pool in pools:
        for base in (0, 1):
            for granularity in ("digit", "pair"):
                if granularity == "digit":
                    values = list(digits)
                else:
                    values = [10 * digits[i] + digits[i + 1]
                              for i in range(0, 20, 2)]
                for order in ("listed", "sorted"):
                    seq = values if order == "listed" \
                        else sorted(values)
                    cursor = 0
                    chars = []
                    for v in seq:
                        cursor = (cursor + v + base) % len(pool)
                        chars.append(pool[cursor])
                    extracts.append("".join(chars))
    assert len(extracts) == BASE_EXTRACTS, "extract count"
    return extracts


def shaped_strings(family):
    for extract in base_extracts(family):
        for shaped in (extract, extract.lower()):
            yield shaped
            yield shaped[::-1]


def grid_forms(shuffle_digits):
    pairs = list(PAIRS)
    if shuffle_digits:
        digits = [d for _ltr, d in pairs]
        random.Random(SHUFFLE_SEED).shuffle(digits)
        pairs = [(pairs[i][0], digits[i]) for i in range(NPAIRS)]
    rows = ["".join(ltr + str(d)
                    for ltr, d in pairs[r * PAIR_COLS:(r + 1) * PAIR_COLS])
            for r in range(ROWS)]
    concat = "".join(rows)
    letters = "".join(ltr for ltr, _d in pairs)
    digits = "".join(str(d) for _ltr, d in pairs)
    forms = [concat, "\n".join(rows), digits, letters,
             "".join(str(d) + ltr for ltr, d in pairs),
             "".join(rows[r][c] for c in range(50)
                     for r in range(ROWS)),
             "".join(row[::-1] for row in rows), concat[::-1],
             concat.lower(), digits[::-1], letters[::-1],
             "".join(rows[::-1])]
    assert len(forms) == 12, "grid form count"
    return forms


def be(raw):
    return int.from_bytes(raw, "big")


def encoding_scalars(s):
    """Yield <=24 scalars for one string, in pre-registered order."""
    raw = s.encode()
    digest512 = hashlib.sha512(raw).digest()
    yield be(digest512[:32])
    yield be(digest512[32:])
    yield be(hashlib.sha3_256(raw).digest())
    yield be(hashlib.blake2s(raw).digest())
    yield be(hashlib.blake2b(raw, digest_size=32).digest())
    yield be(hashlib.shake_128(raw).digest(32))
    yield be(hashlib.shake_256(raw).digest(32))
    yield be(raw)
    yield int.from_bytes(raw, "little")
    if s.isdigit():
        yield int(s)
    if s and all(c in "0123456789abcdefABCDEF" for c in s):
        yield int(s, 16)
    if s and s.isalnum():
        yield int(s, 36)
    if s and all(c in B58 for c in s):
        value = 0
        for c in s:
            value = value * 58 + B58.index(c)
        yield value
    for salt in (b"mnemonic", b"electrum", b""):
        seed = hashlib.pbkdf2_hmac("sha512", raw, salt, 2048, 64)
        yield be(seed[:32])
        yield be(seed[32:])
        master = hmac.new(b"Bitcoin seed", seed,
                          hashlib.sha512).digest()
        yield be(master[:32])
    yield be(hashlib.pbkdf2_hmac("sha256", raw, b"", 10000, 32))
    yield be(hashlib.scrypt(raw, salt=b"", n=16384, r=8, p=1,
                            dklen=32))


def warpwallet_scalar(s):
    raw = s.encode()
    stretched = hashlib.scrypt(raw, salt=b"\x01", n=262144, r=8,
                               p=1, dklen=32, maxmem=2 ** 30)
    pbkdf = hashlib.pbkdf2_hmac("sha256", raw, b"\x02", 65536, 32)
    return be(bytes(a ^ b for a, b in zip(stretched, pbkdf)))


def family_runner(family):
    def run(h, fam):
        assert fam == family, "family binding"
        strings = 0
        offers = 0
        if family.startswith("grid_"):
            inputs = grid_forms(family == "grid_control_shuffled")
            warp_inputs = []
        else:
            inputs = list(shaped_strings(family))
            assert len(inputs) == SHAPED_PER_SOURCE, "shaped count"
            base = base_extracts(family)
            warp_inputs = [base[0], base[4], base[6], base[7]]
        for s in inputs:
            strings += 1
            for scalar in encoding_scalars(s):
                offers += 1
                h.check_scalar(scalar, family)
        for s in warp_inputs:
            offers += 1
            h.check_scalar(warpwallet_scalar(s), family)
        assert offers <= strings * MAX_OFFERS_PER_STRING \
            + len(warp_inputs), "offer bound per family"
        print("family={} strings={} offers={} warp_offers={}"
              .format(family, strings, offers, len(warp_inputs)))

    return run


def main():
    assert OFFER_BOUND == 18836 and OFFER_BOUND < 20000, \
        "offer bound under cap"
    print("seat184 token-free: sources=5 shaped_per_source={} "
          "grid_forms=12x2 offer_bound={} cap=20000"
          .format(SHAPED_PER_SOURCE, OFFER_BOUND))
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            family_runner(name), name))
        for name in FAMILIES)
    return harness.Harness(cap=20000).run(families)


if __name__ == "__main__":
    sys.exit(main())
