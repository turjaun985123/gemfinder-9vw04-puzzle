"""Candidate oracle for the 9vw04 puzzle. Pure stdlib.

A candidate is a HIT only if its compressed pubkey equals the published
pubkey. Never print/commit a hitting WIF anywhere public; report to owner.
"""
import hashlib, json, sys

P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
G = (0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
     0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8)
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
TARGET_PUB = "039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b"
TARGET_ADDR = "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v"

def _add(a, b):
    if a is None: return b
    if b is None: return a
    x1, y1 = a; x2, y2 = b
    if x1 == x2 and (y1 + y2) % P == 0: return None
    if a == b:
        m = (3 * x1 * x1) * pow(2 * y1, P - 2, P) % P
    else:
        m = (y2 - y1) * pow(x2 - x1, P - 2, P) % P
    x = (m * m - x1 - x2) % P
    return (x, (m * (x1 - x) - y1) % P)

def pubkey_compressed(priv: int) -> str:
    if not 1 <= priv < N: raise ValueError("privkey out of range")
    r, a = None, G
    while priv:
        if priv & 1: r = _add(r, a)
        a = _add(a, a); priv >>= 1
    return ("03" if r[1] & 1 else "02") + format(r[0], "064x")

def b58decode(s: str) -> bytes:
    n = 0
    for c in s:
        if c not in B58: raise ValueError(f"not base58: {c!r}")
        n = n * 58 + B58.index(c)
    pad = len(s) - len(s.lstrip("1"))
    return b"\x00" * pad + n.to_bytes((n.bit_length() + 7) // 8, "big")

def wif_to_priv(wif: str) -> int:
    raw = b58decode(wif)
    body, chk = raw[:-4], raw[-4:]
    if hashlib.sha256(hashlib.sha256(body).digest()).digest()[:4] != chk:
        raise ValueError("bad WIF checksum")
    if body[0] != 0x80: raise ValueError("not mainnet WIF")
    key = body[1:]
    if len(key) == 33 and key[-1] == 1: key = key[:-1]
    if len(key) != 32: raise ValueError("bad WIF key length")
    return int.from_bytes(key, "big")

def check(candidate: str) -> dict:
    """candidate: WIF string or 64-char hex privkey."""
    priv = int(candidate, 16) if len(candidate) == 64 and all(
        c in "0123456789abcdefABCDEF" for c in candidate) else wif_to_priv(candidate)
    pub = pubkey_compressed(priv)
    return {"pubkey": pub, "hit": pub == TARGET_PUB, "target_addr": TARGET_ADDR}

if __name__ == "__main__":
    print(json.dumps(check(sys.argv[1])))
