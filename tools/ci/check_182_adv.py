#!/usr/bin/env python3
"""Seat 182, batch 19, Round 2: common-tool KDF/import lanes (CI only).

Hints-only re-derivation (experiments/batch-19/agent-182.md): if a
non-expert author built this with common tools, the plausible
construction is a typed passphrase fed to a brainwallet/KDF tool
(bitaddress-style SHA256, WarpWallet, Electrum-style seed stretch,
iancoleman BIP39/BIP32) or pasted into a format-import box (Base64).
Plain SHA256 of extracts/frames/phrases is spent (batches 08, 11-14);
the KDF lanes were explicitly deferred by seats 032/049/079 and
mentioned but never oracle-run by seat 168. This script runs exactly
those deferred lanes over a small canonical input set. It does NOT
claim exact WarpWallet/Electrum reproduction where a secret parameter
(WarpWallet email salt, Electrum child derivation) is unknown: those
lanes are labelled salt-guess / stretch-direct in the seat report.

Inputs, deterministic generation order (families in this order):
  real, control_M, control_G, control_N, control_shuffled, phrases.
Per digit source (grey O digits 10219675314392290314; M/G/N that
letter's 20 grid digits; shuffled = grey digits shuffled with
random.Random(20261211)), five strings:
  digits        the 20 digits as a string
  frame_digits  digits[:6] + "9vw04" + digits + "9vw04"   (36 chars)
  nextmatch20   continuous forward next-matching-digit scan over the
                525 pairs (wrap; take the matched pair's letter;
                resume after the match), 20 letters
  frame_next    nextmatch20[:6] + "9vw04" + nextmatch20 + "9vw04"
  frame_cursor  cursor-advance base 0 over pair letters
                (idx = (idx + d) % 525, take letter), framed as above
Phrases family: 10 exact author-typed strings (token, token twice,
rainbow/Brian/mirror/grey-map hint phrases; see PHRASES below).
Total strings = 5 sources x 5 + 10 = 35.

Lanes per string (scalar = big-endian integer of the 32-byte output,
unless stated; every lane is a separate offer):
  sha256            baseline, spent; kept so dedupe is measured
  stretch100k       x = seed bytes; 100,000x x = sha256(x + seed)
                    (Electrum-style stretch, direct scalar)
  bip32_master      seed64 = PBKDF2-HMAC-SHA512(string,
                    salt="mnemonic", 2048, 64); BIP32 master key
  bip32_84          m/84'/0'/0'/0/0 from that seed64
  bip32_44          m/44'/0'/0'/0/0
  bip32_00          m/0/0
  pbkdf2_100k       PBKDF2-HMAC-SHA256(string, salt="9vw04", 100000, 32)
  scrypt16k_empty   scrypt(string, salt="", n=16384, r=8, p=1, 32)
  scrypt16k_token   scrypt(string, salt="9vw04", n=16384, r=8, p=1, 32)
  base64            only if the string is valid Base64 (padding added
                    to a multiple of 4) decoding to exactly 32 bytes;
                    gate failures counted, never repaired further
WarpWallet-style lanes, only on frame_digits + frame_next per source
and on all phrases (20 strings), salt in {"", "9vw04"}:
  warp_<salt>       scrypt(string+0x01, salt+0x01, n=2^18, r=8, p=1,
                    32) XOR PBKDF2-HMAC-SHA256(string+0x02,
                    salt+0x02, 65536, 32)

Accounting: offers <= 35 x 10 + 20 x 2 = 390, hard cap 20,000
(harness-enforced; truncated must be 0). Controls run the identical
pipeline and are reported as separate families, never merged.
Output is counts/hits only: no string, scalar, or key is printed.
Exit code is harness.run(...): 0 = exhausted, hits 0; 2 = hit (bare
"HIT", reproduced privately from the generation order above).
Not run locally by its author (workspace law: CI is the judge).
"""
import base64
import binascii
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
CAP = 20000
TOKEN = "9vw04"

PHRASES = (
    "9vw04",
    "9vw049vw04",
    "I don't like rainbows",
    "I don't really like rainbows.",
    "just your Brian",
    "Nope just your Brian and everything in the post",
    "Every word is a clue sometimes you just need to look in the mirror",
    "the spelling is incorrect on purpose",
    "not taking things at face value",
    "Those grey numbers aren't shift instructions",
)

LANE_COUNTS = OrderedDict()
BASE64_GATE_FAIL = [0]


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
    digits = [digit for ltr, digit in PAIRS if ltr == letter]
    assert len(digits) == 20, "digit count"
    return digits


def nextmatch_letters(digits):
    out = []
    pos = 0
    for d in digits:
        for step in range(len(PAIRS)):
            idx = (pos + step) % len(PAIRS)
            if PAIRS[idx][1] == d:
                out.append(PAIRS[idx][0])
                pos = idx + 1
                break
        else:
            raise AssertionError("no matching digit in grid")
    assert len(out) == 20, "nextmatch length"
    return "".join(out)


def cursor_letters(digits):
    out = []
    idx = 0
    for d in digits:
        idx = (idx + d) % len(PAIRS)
        out.append(PAIRS[idx][0])
    assert len(out) == 20, "cursor length"
    return "".join(out)


def frame(middle):
    assert len(middle) == 20, "middle length"
    framed = middle[:6] + TOKEN + middle + TOKEN
    assert len(framed) == 36, "frame length"
    return framed


def source_strings(digits):
    """(label, string, warp) triples in fixed generation order."""
    digit_str = "".join(str(d) for d in digits)
    assert len(digit_str) == 20, "digit string length"
    nxt = nextmatch_letters(digits)
    cur = cursor_letters(digits)
    return (
        ("digits", digit_str, False),
        ("frame_digits", frame(digit_str), True),
        ("nextmatch20", nxt, False),
        ("frame_next", frame(nxt), True),
        ("frame_cursor", frame(cur), False),
    )


def bip32_child(key, chain, index):
    if index >= 0x80000000:
        data = b"\x00" + key + index.to_bytes(4, "big")
    else:
        pub = bytes.fromhex(harness.pubkey_fast(
            int.from_bytes(key, "big")))
        data = pub + index.to_bytes(4, "big")
    digest = hmac.new(chain, data, hashlib.sha512).digest()
    child = (int.from_bytes(digest[:32], "big")
             + int.from_bytes(key, "big")) % harness.N
    return child.to_bytes(32, "big"), digest[32:]


def bip32_scalars(seed64):
    digest = hmac.new(b"Bitcoin seed", seed64,
                      hashlib.sha512).digest()
    master_key, master_chain = digest[:32], digest[32:]
    out = [("bip32_master", int.from_bytes(master_key, "big"))]
    paths = (
        ("bip32_84", (0x80000054, 0x80000000, 0x80000000, 0, 0)),
        ("bip32_44", (0x8000002C, 0x80000000, 0x80000000, 0, 0)),
        ("bip32_00", (0, 0)),
    )
    for label, path in paths:
        key, chain = master_key, master_chain
        for index in path:
            key, chain = bip32_child(key, chain, index)
        out.append((label, int.from_bytes(key, "big")))
    return out


def stretch100k(raw):
    x = raw
    for _ in range(100000):
        x = hashlib.sha256(x + raw).digest()
    return int.from_bytes(x, "big")


def warp_scalar(raw, salt):
    s1 = hashlib.scrypt(raw + b"\x01", salt=salt + b"\x01",
                        n=262144, r=8, p=1, dklen=32,
                        maxmem=1024 * 1024 * 1024)
    s2 = hashlib.pbkdf2_hmac("sha256", raw + b"\x02",
                             salt + b"\x02", 65536, dklen=32)
    return int.from_bytes(
        bytes(a ^ b for a, b in zip(s1, s2)), "big")


def base64_scalar(text):
    padded = text + "=" * (-len(text) % 4)
    try:
        decoded = base64.b64decode(padded, validate=True)
    except (binascii.Error, ValueError):
        return None
    if len(decoded) != 32:
        return None
    return int.from_bytes(decoded, "big")


def offer(h, family, lane, scalar):
    LANE_COUNTS[lane] = LANE_COUNTS.get(lane, 0) + 1
    h.check_scalar(scalar, family)


def run_string(h, family, text, warp):
    raw = text.encode()
    offer(h, family, "sha256",
          int.from_bytes(hashlib.sha256(raw).digest(), "big"))
    offer(h, family, "stretch100k", stretch100k(raw))
    seed64 = hashlib.pbkdf2_hmac("sha512", raw, b"mnemonic", 2048,
                                 dklen=64)
    for lane, scalar in bip32_scalars(seed64):
        offer(h, family, lane, scalar)
    offer(h, family, "pbkdf2_100k", int.from_bytes(
        hashlib.pbkdf2_hmac("sha256", raw, TOKEN.encode(), 100000,
                            dklen=32), "big"))
    for lane, salt in (("scrypt16k_empty", b""),
                       ("scrypt16k_token", TOKEN.encode())):
        offer(h, family, lane, int.from_bytes(
            hashlib.scrypt(raw, salt=salt, n=16384, r=8, p=1,
                           dklen=32,
                           maxmem=1024 * 1024 * 1024), "big"))
    scalar = base64_scalar(text)
    if scalar is None:
        BASE64_GATE_FAIL[0] += 1
    else:
        offer(h, family, "base64", scalar)
    if warp:
        for lane, salt in (("warp_empty", b""),
                           ("warp_token", TOKEN.encode())):
            offer(h, family, lane, warp_scalar(raw, salt))


def make_family(strings):
    def run(h, family=None):
        # harness calls source(harness); family name is bound below
        for _label, text, warp in strings:
            run_string(h, run.family, text, warp)
    return run


def main():
    grey = digits_for("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"
    shuffled = list(grey)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    sources = OrderedDict((
        ("real", grey),
        ("control_M", digits_for("M")),
        ("control_G", digits_for("G")),
        ("control_N", digits_for("N")),
        ("control_shuffled", shuffled),
    ))
    families = OrderedDict()
    total_strings = 0
    for name, digits in sources.items():
        strings = source_strings(digits)
        total_strings += len(strings)
        runner = make_family(strings)
        runner.family = name
        families[name] = runner
    phrase_strings = tuple(
        ("phrase", text, True) for text in PHRASES)
    total_strings += len(phrase_strings)
    runner = make_family(phrase_strings)
    runner.family = "phrases"
    families["phrases"] = runner
    assert total_strings == 35, "string count"
    print("strings={} cap={}".format(total_strings, CAP))
    result = harness.Harness(cap=CAP).run(families)
    for lane, count in LANE_COUNTS.items():
        print("lane={} offers={}".format(lane, count))
    print("base64_gate_fail={}".format(BASE64_GATE_FAIL[0]))
    return result


if __name__ == "__main__":
    sys.exit(main())
