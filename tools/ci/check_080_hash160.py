#!/usr/bin/env python3
"""Agent 080: hash160 relations between witness program and grid/token/post.

Checks HASH160(x) = RIPEMD160(SHA256(x)) == witness program (decoded from
the P2WPKH bech32 address) for x drawn from grid strings, token variants,
post strings, colour-class (incl. grey/O) sequences and grey-map outputs,
plus direct byte/nibble relations between the witness program and those
streams. Secondary lay-model variants (RIPEMD160(x), SHA256(x)[:20],
SHA256d(x)[:20], HASH160(x) == reversed witness) are counted separately.

Output: counts/hits only (JSON). No candidate preimages are printed.
RIPEMD160: hashlib if available, else a pure-Python fallback verified
against published test vectors; the source used is reported.
"""
import hashlib
import json
import pathlib
import struct
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
MASK = 0xFFFFFFFF


# ---------- RIPEMD-160 (hashlib, else pure-Python fallback) ----------
def _rol(x, n):
    return ((x << n) | (x >> (32 - n))) & MASK


_R = ([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],
      [7, 4, 13, 1, 10, 6, 15, 3, 12, 0, 9, 5, 2, 14, 11, 8],
      [3, 10, 14, 4, 9, 15, 8, 1, 2, 7, 0, 6, 13, 11, 5, 12],
      [1, 9, 11, 10, 0, 8, 12, 4, 13, 3, 7, 15, 14, 5, 6, 2],
      [4, 0, 5, 9, 7, 12, 2, 10, 14, 1, 3, 8, 11, 6, 15, 13])
_RP = ([5, 14, 7, 0, 9, 2, 11, 4, 13, 6, 15, 8, 1, 10, 3, 12],
       [6, 11, 3, 7, 0, 13, 5, 10, 14, 15, 8, 12, 4, 9, 1, 2],
       [15, 5, 1, 3, 7, 14, 6, 9, 11, 8, 12, 2, 10, 0, 4, 13],
       [8, 6, 4, 1, 3, 11, 15, 0, 5, 12, 2, 13, 9, 7, 10, 14],
       [12, 15, 10, 4, 1, 5, 8, 7, 6, 2, 13, 14, 0, 3, 9, 11])
_S = ([11, 14, 15, 12, 5, 8, 7, 9, 11, 13, 14, 15, 6, 7, 9, 8],
      [7, 6, 8, 13, 11, 9, 7, 15, 7, 12, 15, 9, 11, 7, 13, 12],
      [11, 13, 6, 7, 14, 9, 13, 15, 14, 8, 13, 6, 5, 12, 7, 5],
      [11, 12, 14, 15, 14, 15, 9, 8, 9, 14, 5, 6, 8, 6, 5, 12],
      [9, 15, 5, 11, 6, 8, 13, 12, 5, 12, 13, 14, 11, 8, 5, 6])
_SP = ([8, 9, 9, 11, 13, 15, 15, 5, 7, 7, 8, 11, 14, 14, 12, 6],
       [9, 13, 15, 7, 12, 8, 9, 11, 7, 7, 12, 7, 6, 15, 13, 11],
       [9, 7, 15, 11, 8, 6, 6, 14, 12, 13, 5, 14, 13, 13, 7, 5],
       [15, 5, 8, 11, 14, 14, 6, 14, 6, 9, 12, 9, 12, 5, 15, 8],
       [8, 5, 12, 9, 12, 5, 14, 6, 8, 13, 6, 5, 15, 13, 11, 11])
_K = [0x00000000, 0x5A827999, 0x6ED9EBA1, 0x8F1BBCDC, 0xA953FD4E]
_KP = [0x50A28BE6, 0x5C4DD124, 0x6D703EF3, 0x7A6D76E9, 0x00000000]


def _f(j, x, y, z):
    if j == 0:
        return x ^ y ^ z
    if j == 1:
        return (x & y) | (~x & z)
    if j == 2:
        return (x | ~y) ^ z
    if j == 3:
        return (x & z) | (y & ~z)
    return x ^ (y | ~z)


def _ripemd160_pure(data):
    msg = bytearray(data)
    bitlen = (len(data) * 8) & 0xFFFFFFFFFFFFFFFF
    msg.append(0x80)
    while len(msg) % 64 != 56:
        msg.append(0)
    msg += struct.pack("<Q", bitlen)
    h = [0x67452301, 0xEFCDAB89, 0x98BADCFE, 0x10325476, 0xC3D2E1F0]
    for off in range(0, len(msg), 64):
        x = list(struct.unpack("<16I", bytes(msg[off:off + 64])))
        a, b, c, d, e = h
        ap, bp, cp, dp, ep = h
        for j in range(5):
            for i in range(16):
                t = (_rol((a + _f(j, b, c, d) + x[_R[j][i]] + _K[j]) & MASK,
                          _S[j][i]) + e) & MASK
                a, e, d, c, b = e, d, _rol(c, 10), b, t
                tp = (_rol((ap + _f(4 - j, bp, cp, dp) + x[_RP[j][i]]
                            + _KP[j]) & MASK, _SP[j][i]) + ep) & MASK
                ap, ep, dp, cp, bp = ep, dp, _rol(cp, 10), bp, tp
        t = (h[1] + c + dp) & MASK
        h[1] = (h[2] + d + ep) & MASK
        h[2] = (h[3] + e + ap) & MASK
        h[3] = (h[4] + a + bp) & MASK
        h[4] = (h[0] + b + cp) & MASK
        h[0] = t
    return struct.pack("<5I", *h)


_VECTORS = {
    b"": "9c1185a5c5e9fc54612808977ee8f548b2258d31",
    b"abc": "8eb208f7e05d987a9b044a8e98c6b087f15a0bfc",
    b"a": "0bdc9d2d256b3ee9daae347be6f4dc835a467ffe",
}


def _pick_ripemd160():
    try:
        h = hashlib.new("ripemd160", b"abc")
        if h.hexdigest() == _VECTORS[b"abc"]:
            return (lambda d: hashlib.new("ripemd160", d).digest()), "hashlib"
    except Exception:
        pass
    if all(_ripemd160_pure(k).hex() == v for k, v in _VECTORS.items()):
        return _ripemd160_pure, "pure-python-fallback"
    return None, "unavailable"


RIPEMD160, RIPEMD_SOURCE = _pick_ripemd160()


def hash160(data):
    return RIPEMD160(hashlib.sha256(data).digest())


# ---------- bech32 witness-program decode ----------
_CHARSET = "qpzry9x8gf2tvdw0s3jn54khce6mua7l"


def _polymod(values):
    gen = [0x3B6A57B2, 0x26508E6D, 0x1EA119FA, 0x3D4233DD, 0x2A1462B3]
    chk = 1
    for v in values:
        top = chk >> 25
        chk = ((chk & 0x1FFFFFF) << 5) ^ v
        for i in range(5):
            if (top >> i) & 1:
                chk ^= gen[i]
    return chk


def witness_program(address):
    hrp, _, data_part = address.rpartition("1")
    data = [_CHARSET.index(c) for c in data_part]
    hrp_exp = [ord(c) >> 5 for c in hrp] + [0] + [ord(c) & 31 for c in hrp]
    if _polymod(hrp_exp + data) != 1:
        raise ValueError("bad bech32 checksum")
    payload = data[:-6]
    version, prog5 = payload[0], payload[1:]
    acc = bits = 0
    out = bytearray()
    for v in prog5:
        acc = (acc << 5) | v
        bits += 5
        while bits >= 8:
            bits -= 8
            out.append((acc >> bits) & 0xFF)
    if bits >= 5 or ((acc << (8 - bits)) & 0xFF):
        raise ValueError("bad convertbits padding")
    return version, bytes(out)


# ---------- candidate generation ----------
def main():
    puzzle = json.loads((ROOT / "data/puzzle.json").read_text())
    rows = [ln.strip() for ln in
            (ROOT / "data/grid.txt").read_text().splitlines() if ln.strip()]
    flat = "".join(rows)
    letters = "".join(c for c in flat if c.isalpha())
    digits = "".join(c for c in flat if c.isdigit())
    pairs = [flat[i:i + 2] for i in range(0, len(flat) - 1, 2)]
    cols = ["".join(r[i] for r in rows) for i in range(len(rows[0]))]
    token = puzzle["token"]
    address = puzzle["address"]
    pubkey_hex = puzzle["compressed_pubkey"]
    mask = puzzle["mask_example"]

    version, witness = witness_program(address)

    if RIPEMD160 is None:
        print(json.dumps({"agent": 80, "ripemd160": RIPEMD_SOURCE,
                          "checked": 0, "hits": 0,
                          "error": "ripemd160 unavailable and fallback "
                                   "failed test vectors"}))
        return 1

    # Sanity: HASH160(known compressed pubkey) must equal the witness
    # program. If not, decoding/hash is broken and hits are meaningless.
    sanity_ok = (version == 0 and len(witness) == 20
                 and hash160(bytes.fromhex(pubkey_hex)) == witness)

    cand = {}          # bytes -> category (first occurrence wins)
    generated = [0]

    def add(category, data):
        if isinstance(data, str):
            data = data.encode()
        if not data:
            return
        generated[0] += 1
        cand.setdefault(data, category)

    def add_variants(category, s):
        for v in {s, s.lower(), s.upper(), s[::-1], s.strip(),
                  s.replace(" ", ""), s + "\n"}:
            add(category, v)

    # Whole-grid / stream strings and reading orders.
    for s in [flat, "\n".join(rows), "\n".join(rows) + "\n",
              "".join(cols), letters, digits, "".join(pairs),
              "".join(p[0] for p in pairs), "".join(p[1] for p in pairs)]:
        add_variants("grid_streams", s)
    for r in rows:
        add_variants("grid_rows", r)
    for c in cols:
        add_variants("grid_cols", c)
    for p in set(pairs):
        add_variants("grid_pairs", p)
    for ch in set(flat):
        add("grid_chars", ch)

    # Sliding windows over the three streams (token/mask/WIF lengths etc).
    for stream in (flat, letters, digits):
        for ln in (5, 10, 20, 32, 33, 36, 51, 52):
            for i in range(len(stream) - ln + 1):
                add("grid_windows", stream[i:i + ln])

    # Colour classes = letter classes (O grey, M/G blue, N lavender, rest).
    # For every letter: its digit sequence, pair sequence, positions.
    grey_digits = ""
    for letter in sorted(set(letters)):
        ds = "".join(p[1] for p in pairs if p[0] == letter)
        ps = "".join(p for p in pairs if p[0] == letter)
        pos = [i for i, p in enumerate(pairs) if p[0] == letter]
        add_variants("letter_class", ds)
        add_variants("letter_class", ps)
        add("letter_class", bytes(int(d) for d in ds))
        add("letter_class", ",".join(str(i) for i in pos))
        add("letter_class", "".join(str(i % 10) for i in pos))
        if letter == "O":
            grey_digits = ds

    # Grey-map outputs: grey digits as selection/order indices.
    gd = [int(d) for d in grey_digits]
    add_variants("grey_map", grey_digits)
    add("grey_map", bytes(gd))
    if len(gd) % 2 == 0:  # packed nibbles / two-digit byte values
        add("grey_map", bytes((gd[i] << 4) | gd[i + 1]
                              for i in range(0, len(gd), 2)))
        add("grey_map", bytes(gd[i] * 10 + gd[i + 1]
                              for i in range(0, len(gd), 2)))
    alpha_order = []
    for c in letters:  # grid letter cycle, starting at T
        if c not in alpha_order:
            alpha_order.append(c)
    add_variants("grey_map", "".join(alpha_order[d % len(alpha_order)]
                                     for d in gd))
    add_variants("grey_map", "".join(flat[d] for d in gd))
    add_variants("grey_map", "".join(pairs[d % len(pairs)] for d in gd))
    add_variants("grey_map", "".join(rows[i % len(rows)][d % len(rows[0])]
                                     for i, d in enumerate(gd)))
    add_variants("grey_map", "".join(cols[d % len(cols)][i % len(rows)]
                                     for i, d in enumerate(gd)))
    for modulus, seq in ((len(flat), flat), (len(pairs), None),
                         (len(letters), letters), (len(digits), digits)):
        idx, picked = 0, []
        for d in gd:  # cumulative-index walk
            idx = (idx + d) % modulus
            picked.append(pairs[idx] if seq is None else seq[idx])
        add_variants("grey_map", "".join(picked))
    for step in (1, 2, 5, 10):  # grey digits repeated to WIF-ish lengths
        add_variants("grey_map", (grey_digits * step)[:52])

    # Token / mask / address / pubkey strings.
    for s in [token, token * 2, mask, address, pubkey_hex,
              "9VW04", "9vw04" * 2, token[::-1]]:
        add_variants("token", s)
    # Raw pubkey bytes deliberately excluded: HASH160(pubkey) == witness
    # is the sanity check above, and including it would mask the
    # best-prefix statistics. The witness itself is included.
    add("token", witness)

    # Post / hint strings (exact wording from PUZZLE.md / HINTS.md).
    post_lines = [
        "Today I wanted to do something special. I've been in Bitcoin for "
        "many years now. And I've loved it. I want to have you all the "
        "chance to win 0.02 bitcoin \u2248 $2,000.00 best of luck to you "
        "all. Everything for the private key can be found within this "
        "message.",
        "Address\u2b07\ufe0f showing proof of funds. 9vw04",
        address,
        "I love Bitcoin. I hope you enjoy my puzzle :)",
        "Everything for the private key can be found within this message",
        "showing proof of funds",
        "I don't really like rainbows.",
        "I don't like rainbows. Everything else is in the post",
        "Every word is a clue sometimes you just need to look in the mirror",
        "just your Brian and everything in the post",
        "Rainbow table my friend",
        "the spelling is incorrect on purpose",
        "Those grey numbers aren't shift instructions \u2014 they're a map. "
        "They tell you which characters to take, and in what order.",
        "GemfinderOfX", "9vw04", "WIF", "Grind",
    ]
    for s in post_lines:
        add_variants("post", s)
    add_variants("post", "\n".join(post_lines))
    add_variants("post", " ".join(post_lines))

    # Raw-byte encodings of numeric/letter streams.
    add("byte_encodings", bytes(int(d) for d in digits))
    add("byte_encodings", bytes(ord(c) - 64 for c in letters))  # A=1
    add("byte_encodings", bytes(ord(c) - 65 for c in letters))  # A=0
    add("byte_encodings", bytes(int(p[1]) for p in pairs))
    for i in range(len(digits) - 31):  # pubkey-like 02/03 || 32 bytes
        body = bytes(int(d) for d in digits[i:i + 32])
        add("pubkey_like", b"\x02" + body)
        add("pubkey_like", b"\x03" + body)
    for i in range(len(letters) - 31):
        body = bytes(ord(c) - 65 for c in letters[i:i + 32])
        add("pubkey_like", b"\x02" + body)
        add("pubkey_like", b"\x03" + body)

    # ---------- hash checks ----------
    hits = variant_hits = 0
    hit_categories = {}
    best_prefix_bytes = best_prefix_nibbles = best_suffix_bytes = 0
    per_category = {}
    for data, category in cand.items():
        per_category[category] = per_category.get(category, 0) + 1
        h = hash160(data)
        if h == witness:
            hits += 1
            hit_categories[category] = hit_categories.get(category, 0) + 1
        if h == witness[::-1]:
            variant_hits += 1
        sha = hashlib.sha256(data).digest()
        if RIPEMD160(data) == witness or sha[:20] == witness \
                or hashlib.sha256(sha).digest()[:20] == witness:
            variant_hits += 1
        pre = 0
        while pre < 20 and h[pre] == witness[pre]:
            pre += 1
        best_prefix_bytes = max(best_prefix_bytes, pre)
        nib = 0
        while nib < 40 and (h[nib // 2] >> (4 if nib % 2 == 0 else 0)) & 15 \
                == (witness[nib // 2] >> (4 if nib % 2 == 0 else 0)) & 15:
            nib += 1
        best_prefix_nibbles = max(best_prefix_nibbles, nib)
        suf = 0
        while suf < 20 and h[19 - suf] == witness[19 - suf]:
            suf += 1
        best_suffix_bytes = max(best_suffix_bytes, suf)

    # ---------- direct witness <-> stream relations ----------
    nibbles = "".join("%x" % ((b >> 4) & 15) + "%x" % (b & 15)
                      for b in witness)
    dec_digits = "".join(str(b % 10) for b in witness)
    relations = [
        grey_digits in nibbles,               # grey seq in witness nibbles
        grey_digits[::-1] in nibbles,
        nibbles in digits,                    # witness nibbles in grid digits
        dec_digits in digits,
        dec_digits == grey_digits[:len(dec_digits)],
        token.encode() in witness,
        grey_digits.encode() in witness,
        witness[:5] == bytes(gd[:5]),
        witness[-5:] == bytes(gd[-5:]),
        "".join(alpha_order[b % len(alpha_order)] for b in witness)
        in letters,
        nibbles[:20] == grey_digits,
        nibbles[-20:] == grey_digits,
    ]

    print(json.dumps({
        "agent": 80,
        "ripemd160": RIPEMD_SOURCE,
        "sanity_hash160_pubkey_eq_witness": sanity_ok,
        "witness_version": version,
        "witness_len": len(witness),
        "grey_digit_count": len(grey_digits),
        "generated": generated[0],
        "checked_unique": len(cand),
        "per_category": per_category,
        "hits": hits,
        "hit_categories": hit_categories,
        "variant_hits": variant_hits,
        "best_prefix_bytes": best_prefix_bytes,
        "best_prefix_nibbles": best_prefix_nibbles,
        "best_suffix_bytes": best_suffix_bytes,
        "relation_checks": len(relations),
        "relation_hits": sum(relations),
    }, sort_keys=True))
    return 0 if sanity_ok else 1


if __name__ == "__main__":
    sys.exit(main())
