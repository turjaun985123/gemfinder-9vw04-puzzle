"""Agent 072: hash constructions pre-registered by agent 033 (232 checks).

Tier A core 172 + Tier A extended 30 + Tier B circular 30 = 232.
Prints only counts and hits. Never prints a candidate scalar or digest.
Imports tools/verify.py in-process; no candidate passes through argv.
Run in CI only.
"""
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import verify  # noqa: E402

MASK = 0xFFFFFFFF

# --- RIPEMD-160 (hashlib first, pure-Python fallback for OpenSSL 3) ---
_R = (
    0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15,
    7, 4, 13, 1, 10, 6, 15, 3, 12, 0, 9, 5, 2, 14, 11, 8,
    3, 10, 14, 4, 9, 15, 8, 1, 2, 7, 0, 6, 13, 11, 5, 12,
    1, 9, 11, 10, 0, 8, 12, 4, 13, 3, 7, 15, 14, 5, 6, 2,
    4, 0, 5, 9, 7, 12, 2, 10, 14, 1, 3, 8, 11, 6, 15, 13,
)
_RR = (
    5, 14, 7, 0, 9, 2, 11, 4, 13, 6, 15, 8, 1, 10, 3, 12,
    6, 11, 3, 7, 0, 13, 5, 10, 14, 15, 8, 12, 4, 9, 1, 2,
    15, 5, 1, 3, 7, 14, 6, 9, 11, 8, 12, 2, 10, 0, 4, 13,
    8, 6, 4, 1, 3, 11, 15, 0, 5, 12, 2, 13, 9, 7, 10, 14,
    12, 15, 10, 4, 1, 5, 8, 7, 6, 2, 13, 14, 0, 3, 9, 11,
)
_S = (
    11, 14, 15, 12, 5, 8, 7, 9, 11, 13, 14, 15, 6, 7, 9, 8,
    7, 6, 8, 13, 11, 9, 7, 15, 7, 12, 15, 9, 11, 7, 13, 12,
    11, 13, 6, 7, 14, 9, 13, 15, 14, 8, 13, 6, 5, 12, 7, 5,
    11, 12, 14, 15, 14, 15, 9, 8, 9, 14, 5, 6, 8, 6, 5, 12,
    9, 15, 5, 11, 6, 8, 13, 12, 5, 12, 13, 14, 11, 8, 5, 6,
)
_SR = (
    8, 9, 9, 11, 13, 15, 15, 5, 7, 7, 8, 11, 14, 14, 12, 6,
    9, 13, 15, 7, 12, 8, 9, 11, 7, 7, 12, 7, 6, 15, 13, 11,
    9, 7, 15, 11, 8, 6, 6, 14, 12, 13, 5, 14, 13, 13, 7, 5,
    15, 5, 8, 11, 14, 14, 6, 14, 6, 9, 12, 9, 12, 5, 15, 8,
    8, 5, 12, 9, 12, 5, 14, 6, 8, 13, 6, 5, 15, 13, 11, 11,
)
_K = (0x00000000, 0x5A827999, 0x6ED9EBA1, 0x8F1BBCDC, 0xA953FD4E)
_KR = (0x50A28BE6, 0x5C4DD124, 0x6D703EF3, 0x7A6D76E9, 0x00000000)


def _rol(x, n):
    return ((x << n) | (x >> (32 - n))) & MASK


def _f(j, x, y, z):
    rnd = j // 16
    if rnd == 0:
        return (x ^ y ^ z) & MASK
    if rnd == 1:
        return ((x & y) | (~x & z)) & MASK
    if rnd == 2:
        return ((x | ~y) ^ z) & MASK
    if rnd == 3:
        return ((x & z) | (y & ~z)) & MASK
    return (x ^ (y | ~z)) & MASK


def _ripemd160_pure(data):
    bit_len = len(data) * 8
    padded = data + b"\x80"
    padded += b"\x00" * ((56 - (len(padded) % 64)) % 64)
    padded += bit_len.to_bytes(8, "little")
    h = [0x67452301, 0xEFCDAB89, 0x98BADCFE, 0x10325476, 0xC3D2E1F0]
    for offset in range(0, len(padded), 64):
        block = padded[offset:offset + 64]
        words = [int.from_bytes(block[i:i + 4], "little")
                 for i in range(0, 64, 4)]
        a, b, c, d, e = h
        aa, bb, cc, dd, ee = h
        for j in range(80):
            rnd = j // 16
            t = (_rol((a + _f(j, b, c, d) + words[_R[j]] + _K[rnd]) & MASK,
                      _S[j]) + e) & MASK
            a, b, c, d, e = e, t, b, _rol(c, 10), d
            t = (_rol((aa + _f(79 - j, bb, cc, dd) + words[_RR[j]]
                       + _KR[rnd]) & MASK, _SR[j]) + ee) & MASK
            aa, bb, cc, dd, ee = ee, t, bb, _rol(cc, 10), dd
        h = [
            (h[1] + c + dd) & MASK,
            (h[2] + d + ee) & MASK,
            (h[3] + e + aa) & MASK,
            (h[4] + a + bb) & MASK,
            (h[0] + b + cc) & MASK,
        ]
    return b"".join(x.to_bytes(4, "little") for x in h)


def ripemd160(data):
    try:
        return hashlib.new("ripemd160", data).digest()
    except (ValueError, TypeError):
        return _ripemd160_pure(data)


# --- bech32 witness-program decode (BIP173, v0) ---
_BECH32 = "qpzry9x8gf2tvdw0s3jn54khce6mua7l"


def _convertbits(data, frombits, tobits):
    acc = 0
    bits = 0
    ret = []
    maxv = (1 << tobits) - 1
    for value in data:
        acc = (acc << frombits) | value
        bits += frombits
        while bits >= tobits:
            bits -= tobits
            ret.append((acc >> bits) & maxv)
    if bits >= frombits or ((acc << (tobits - bits)) & maxv):
        raise ValueError("bad bech32 padding")
    return bytes(ret)


def witness_program(address):
    pos = address.rfind("1")
    if pos < 1:
        raise ValueError("bad bech32 address")
    hrp = address[:pos]
    values = [_BECH32.index(ch) for ch in address[pos + 1:]]
    gen = (0x3B6A57B2, 0x26508E6D, 0x1EA119FA, 0x3D4233DD, 0x2A1462B3)
    chk = 1
    expanded = [ord(ch) >> 5 for ch in hrp] + [0] + \
        [ord(ch) & 31 for ch in hrp]
    for value in expanded + values:
        top = chk >> 25
        chk = ((chk & 0x1FFFFFF) << 5) ^ value
        for i in range(5):
            if (top >> i) & 1:
                chk ^= gen[i]
    if chk != 1:
        raise ValueError("bad bech32 checksum")
    payload = values[:-6]
    if not payload or payload[0] != 0:
        raise ValueError("not witness v0")
    program = _convertbits(payload[1:], 5, 8)
    if len(program) != 20:
        raise ValueError("not a 20-byte witness program")
    return program


def sha256(data):
    return hashlib.sha256(data).digest()


def main():
    rows = (ROOT / "data" / "grid.txt").read_text(
        encoding="ascii").splitlines()
    assert len(rows) == 21, "grid row count"
    assert all(len(row) == 50 for row in rows), "grid row width"

    g1 = "\n".join(rows)
    g2 = g1 + "\n"
    g3 = "".join(rows)
    g4 = "".join(ch for ch in g3 if ch.isalpha())
    g5 = "".join(ch for ch in g3 if ch.isdigit())
    g6 = g3[::-1]
    g7 = "\n".join(row[::-1] for row in rows)
    g8 = "".join(rows[r][col] for col in range(50)
                 for r in range(len(rows)))
    g9 = g3.lower()
    g10 = "".join(g3[i + 1] + g3[i] for i in range(0, len(g3), 2))
    assert len(g3) == 1050, "grid length"
    assert len(g4) == 525 and len(g5) == 525, "grid letter/digit split"

    token_inputs = [
        "9vw04", "9vwo4", "9VW04", "9VWO4", "40wv9", "4owv9",
        "9vw049vw04", "9vwo49vwo4",
        "******9vw04********************9vw04",
    ]
    assert len(token_inputs[8]) == 36, "mask length"
    grid_inputs = [g1, g2, g3, g4, g5, g6, g7, g8, g9, g10]
    combo_inputs = []
    for token in ("9vw04", "9vwo4"):
        for grid in (g1, g3, g5):
            for sep in ("", "\n"):
                combo_inputs.append(token + sep + grid)
                combo_inputs.append(grid + sep + token)
    assert len(token_inputs) == 9, "token input count"
    assert len(grid_inputs) == 10, "grid input count"
    assert len(combo_inputs) == 24, "combination input count"
    core_inputs = [s.encode("ascii")
                   for s in token_inputs + grid_inputs + combo_inputs]
    assert len(core_inputs) == 43, "core input count"

    scalars = []
    counts = {"tier_a_core": 0, "tier_a_extended": 0, "tier_b": 0}

    def add(scalar, tier):
        scalars.append(scalar)
        counts[tier] += 1

    # Tier A core: 43 inputs x {SHA256, double-SHA256} x {BE, LE} = 172.
    for data in core_inputs:
        h1 = sha256(data)
        h2 = sha256(h1)
        for digest in (h1, h2):
            for endian in ("big", "little"):
                add(int.from_bytes(digest, endian), "tier_a_core")

    # Tier A extended, part 1: 4 hashes x 5 inputs, BE only = 20.
    extended_inputs = [s.encode("ascii")
                       for s in ("9vw04", "9vwo4", g1, g3, g5)]
    for data in extended_inputs:
        digests = (
            hashlib.sha512(data).digest()[:32],
            hashlib.sha3_256(data).digest(),
            hashlib.blake2s(data, digest_size=32).digest(),
            b"\x00" * 12 + ripemd160(sha256(data)),
        )
        for digest in digests:
            assert len(digest) == 32, "extended digest length"
            add(int.from_bytes(digest, "big"), "tier_a_extended")

    # Tier A extended, part 2: hex-rehash, 3 inputs x {lower, upper} = 6.
    for text in ("9vw04", "9vwo4", g3):
        hex_digest = sha256(text.encode("ascii")).hex()
        for form in (hex_digest, hex_digest.upper()):
            add(int.from_bytes(sha256(form.encode("ascii")), "big"),
                "tier_a_extended")

    # Tier A extended, part 3: trailing-newline token, 2 x {H1, H2} = 4.
    for data in (b"9vw04\n", b"9vwo4\n"):
        h1 = sha256(data)
        for digest in (h1, sha256(h1)):
            add(int.from_bytes(digest, "big"), "tier_a_extended")

    # Tier B circular: 15 inputs x {H1, H2}, BE only = 30.
    address = verify.TARGET_ADDR
    pubkey_hex = verify.TARGET_PUB
    pubkey_raw = bytes.fromhex(pubkey_hex)
    assert len(pubkey_raw) == 33, "pubkey length"
    witness = witness_program(address)
    tier_b_inputs = [
        address.encode("ascii"),
        address.upper().encode("ascii"),
        witness,
        witness.hex().encode("ascii"),
        pubkey_hex.encode("ascii"),
        pubkey_hex.upper().encode("ascii"),
        pubkey_raw,
        pubkey_raw[1:],
        pubkey_hex[2:].encode("ascii"),
        pubkey_raw[::-1],
        address[::-1].encode("ascii"),
        ("9vw04" + address).encode("ascii"),
        (address + "9vw04").encode("ascii"),
        ("9vw04" + pubkey_hex).encode("ascii"),
        (pubkey_hex + "9vw04").encode("ascii"),
    ]
    assert len(tier_b_inputs) == 15, "tier B input count"
    for data in tier_b_inputs:
        h1 = sha256(data)
        for digest in (h1, sha256(h1)):
            add(int.from_bytes(digest, "big"), "tier_b")

    assert counts == {"tier_a_core": 172, "tier_a_extended": 30,
                      "tier_b": 30}, "tier counts"
    assert len(scalars) == 232, "registered count"

    distinct = set(scalars)
    valid = [k for k in distinct if 1 <= k < verify.N]
    hits = sum(1 for k in valid
               if verify.pubkey_compressed(k) == verify.TARGET_PUB)

    print("tier_a_core_registered:", counts["tier_a_core"])
    print("tier_a_extended_registered:", counts["tier_a_extended"])
    print("tier_b_registered:", counts["tier_b"])
    print("registered:", len(scalars))
    print("distinct:", len(distinct))
    print("out_of_range:", len(distinct) - len(valid))
    print("checked:", len(valid))
    print("hits:", hits)


if __name__ == "__main__":
    main()
