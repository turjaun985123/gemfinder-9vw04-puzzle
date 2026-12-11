"""Agent 073 (batch-08): CI check of agent-048's trivial-scalar list.

Implements Tier 1-3 of experiments/batch-05/agent-048.md exactly as
frozen there. Pure stdlib. Generates every candidate definition,
deduplicates, rejects k == 0 and k >= n, enforces the 5,000 cap on
the deduplicated count (stop, do not trim), then compares each
remaining scalar against the exact compressed-pubkey oracle in
tools/verify.py.

Output is only:
    generated=<definitions generated, before dedup/rejection>
    unique=<deduplicated valid scalars actually checked>
    hits=<0 or 1>
plus a bare HIT line if (and only if) a candidate hits. A hitting
scalar/WIF is never printed or committed (repo law).
"""
import hashlib
import os
import sys
from datetime import datetime, timezone
from decimal import Decimal, getcontext

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from verify import G, N, P, TARGET_ADDR, TARGET_PUB, pubkey_compressed

CAP = 5000
CANDIDATES = []


def add(expected, values):
    values = list(values)
    assert len(values) == expected, (expected, len(values))
    CANDIDATES.extend(values)


def encodings(s):
    """T1.6 encodings, reused by T1.8."""
    b = s.encode("ascii")
    repeated = (b * (32 // len(b) + 1))[:32]
    return [
        int.from_bytes(b.rjust(32, b"\x00"), "big"),
        int.from_bytes(repeated, "big"),
        int.from_bytes(hashlib.sha256(b).digest(), "big"),
        int.from_bytes(hashlib.sha256(hashlib.sha256(b).digest()).digest(), "big"),
    ]


# ---------------------------------------------------------------- Tier 1
# T1.1 prize/balance amounts x multipliers
add(52, [v * m
         for v in (2000000, 2020760, 1928356, 92404, 2547616, 2000,
                   200000, 20, 20000, 100000000, 21000000, 210000, 50)
         for m in (1, 10, 100, 1000)])

# T1.2 dates in six formats
_DATES = [(2021, 1, 5), (2021, 10, 20), (2024, 11, 28), (2024, 12, 21),
          (2024, 12, 22), (2025, 1, 1), (2025, 1, 2), (2025, 1, 4),
          (2025, 1, 5), (2025, 1, 6), (2025, 1, 9), (2025, 1, 13),
          (2026, 2, 13), (2026, 3, 1), (2026, 11, 16), (2026, 11, 21),
          (2026, 11, 24), (2026, 11, 27), (2026, 12, 8), (2026, 12, 9)]


def _date_formats(y, m, d):
    ymd = f"{y:04d}{m:02d}{d:02d}"
    return [int(ymd), int(f"{d:02d}{m:02d}{y:04d}"),
            int(f"{m:02d}{d:02d}{y:04d}"), int(f"{y % 100:02d}{m:02d}{d:02d}"),
            int(ymd + ymd), int(ymd[::-1])]


add(120, [v for date in _DATES for v in _date_formats(*date)])

# T1.3 post moment (0405 and 405 are the same integer; dedup handles it)
_epoch = int(datetime(2024, 12, 21, 4, 5, tzinfo=timezone.utc).timestamp())
_status = 1870319691295764655
add(9, [202412210405, 405, 405, 12210405, 21120405,
        _epoch, _epoch * 1000, _status, int(str(_status)[::-1])])

# T1.4 token numbers (0 is generated, then rejected)
add(20, [9, 4, 0, 94, 49, 904, 409, 940, 490, 9 + 4, 9 * 4, 9 ** 4,
         4 ** 9, 16604356, 9222304, 4232299, 92234, 43229, 2523, 2322])

# T1.5 grid/post numbers, each also repeated twice as a digit string
_GRID = [21, 50, 1050, 525, 26, 5, 36, 51, 52, 25, 6, 11, 31,
         2150, 5021, 105052, 52526, 21215050]
add(36, _GRID + [int(str(v) * 2) for v in _GRID])

# T1.6 token/handle strings as bytes
add(32, [v for s in ("9vw04", "9vwo4", "9VW04", "9VWO4", "9vw049vw04",
                     "******9vw04********************9vw04",
                     "GemfinderOfX", "IrrationalLibs")
         for v in encodings(s)])

# T1.7 self-reference. For P2WPKH the witness program IS
# HASH160(compressed pubkey), so those two legs coincide by
# definition; both are generated and deduplication collapses them.
# The witness program is decoded from the address itself (bech32),
# and cross-checked against HASH160 when ripemd160 is available.
def _witness_program(addr):
    charset = "qpzry9x8gf2tvdw0s3jn54khce6mua7l"
    hrp, _, data_part = addr.rpartition("1")
    data = [charset.index(c) for c in data_part]
    # bech32 checksum (BIP-173 polymod)
    chk = 1
    for v in ([ord(c) >> 5 for c in hrp] + [0] +
              [ord(c) & 31 for c in hrp] + data):
        top = chk >> 25
        chk = ((chk & 0x1FFFFFF) << 5) ^ v
        for i, gen in enumerate((0x3B6A57B2, 0x26508E6D, 0x1EA119FA,
                                 0x3D4233DD, 0x2A1462B3)):
            if (top >> i) & 1:
                chk ^= gen
    assert chk == 1, "bad bech32 checksum"
    assert data[0] == 0, "not witness v0"
    # convertbits 5 -> 8, no padding, excluding the 6 checksum values
    acc = bits = 0
    out = []
    for v in data[1:-6]:
        acc = (acc << 5) | v
        bits += 5
        while bits >= 8:
            bits -= 8
            out.append((acc >> bits) & 0xFF)
    assert bits < 5 and (acc << (8 - bits)) & 0xFF == 0
    return bytes(out)


_wp = _witness_program(TARGET_ADDR)
_pub_bytes = bytes.fromhex(TARGET_PUB)
try:
    _hash160 = hashlib.new("ripemd160",
                           hashlib.sha256(_pub_bytes).digest()).digest()
    assert _hash160 == _wp
except (ValueError, TypeError):
    _hash160 = _wp  # P2WPKH definition; see comment above
add(6, [int.from_bytes(_wp, "big"),                    # left-padded
        int.from_bytes(_wp + b"\x00" * 12, "big"),     # right-padded
        int(TARGET_PUB[2:], 16),                       # pubkey x
        int.from_bytes(hashlib.sha256(TARGET_ADDR.encode()).digest(), "big"),
        int.from_bytes(hashlib.sha256(_pub_bytes).digest(), "big"),
        int.from_bytes(_hash160, "big")])              # left-padded

# T1.8 amount strings as bytes
add(24, [v for s in ("0.02", "2000000", "2020760", "0.0202076",
                     "2000", "$2000")
         for v in encodings(s)])

# ---------------------------------------------------------------- Tier 2
# T2.1 small / negated small
add(200, list(range(1, 101)) + [N - k for k in range(1, 101)])

# T2.2 powers
add(993, [f(i) for i in range(1, 256)
          for f in (lambda i: 2 ** i, lambda i: 2 ** i - 1,
                    lambda i: 2 ** i + 1)] +
         [f(i) for i in range(1, 77)
          for f in (lambda i: 10 ** i, lambda i: 10 ** i - 1,
                    lambda i: 10 ** i + 1)])

# T2.3 repeated byte (b = 255 is >= n and rejected later)
add(255, [int.from_bytes(bytes([b]) * 32, "big") for b in range(1, 256)])

# T2.4 named byte patterns repeated/truncated to 32 bytes, plus the
# byte-reversed form of that 32-byte value
_PATTERNS = ("deadbeef", "cafebabe", "feedface", "01234567", "89abcdef",
             "0123456789abcdef", "fedcba9876543210", "00000001",
             "ffffffff", "12345678", "87654321", "aaaaaaaa", "55555555",
             "11111111", "99999999", "00000000")
_t24 = []
for _hex in _PATTERNS:
    _b = bytes.fromhex(_hex)
    _full = (_b * (32 // len(_b) + 1))[:32]
    _t24 += [int.from_bytes(_full, "big"),
             int.from_bytes(_full[::-1], "big")]
add(32, _t24)

# T2.5 repdigits / sequences
_LENGTHS = (2, 3, 4, 5, 6, 8, 10, 16, 21, 32, 36, 50, 52, 64)
add(182, [int(str(d) * length) for d in range(1, 10) for length in _LENGTHS] +
         [int((s * (length // len(s) + 1))[:length])
          for s in ("1234567890", "0123456789", "9876543210", "0987654321")
          for length in _LENGTHS])

# T2.6 famous small numbers
add(18, [42, 69, 420, 666, 777, 888, 1000, 1337, 31337, 65537, 80085,
         123456, 654321, 123456789, 987654321, 111111111, 1000000,
         1000000000])

# T2.7 Fibonacci, primes, concatenated prime digits
_fibs = []
_a, _b = 1, 1
for _ in range(100):
    _fibs.append(_a)
    _a, _b = _b, _a + _b
_primes = []
_n = 2
while len(_primes) < 100:
    if all(_n % p for p in _primes if p * p <= _n):
        _primes.append(_n)
    _n += 1
_prime_digits = "".join(str(p) for p in _primes)
assert len(_prime_digits) >= max(_LENGTHS)
add(214, _fibs + _primes +
         [int(_prime_digits[:length]) for length in _LENGTHS])

# ---------------------------------------------------------------- Tier 3
# Constants are generated at 120-digit Decimal precision inside the
# job (agent-048 note), and prefix-asserted so a precision/algorithm
# error fails loudly instead of silently changing the list.
getcontext().prec = 120
_ONE = Decimal(1)


def _arctan_inv(x):
    """arctan(1/x) by Taylor series."""
    x = Decimal(x)
    term = _ONE / x
    total = term
    x2 = x * x
    k = 1
    sign = -1
    while True:
        term /= x2
        add_term = term / (2 * k + 1)
        if add_term < Decimal(10) ** -125:
            break
        total += sign * add_term
        sign = -sign
        k += 1
    return total


# Bernoulli numbers B2..B30 (exact fractions as Decimal division).
_BERNOULLI = [(1, 6), (-1, 30), (1, 42), (-1, 30), (5, 66),
              (-691, 2730), (7, 6), (-3617, 510), (43867, 798),
              (-174611, 330), (854513, 138), (-236364091, 2730),
              (8553103, 6), (-23749461029, 870), (8615841276005, 14322)]


def _gamma():
    """Euler-Mascheroni via H_n - ln n - 1/(2n) + sum B_{2k}/(2k n^{2k}),
    n = 1000 (first omitted term ~1e-85)."""
    n = 1000
    total = sum(_ONE / Decimal(i) for i in range(1, n + 1))
    total -= Decimal(n).ln() + _ONE / (2 * n)
    for k, (num, den) in enumerate(_BERNOULLI, start=1):
        total += (Decimal(num) / Decimal(den)) / (2 * k * Decimal(n) ** (2 * k))
    return total


def _catalan():
    """Catalan G = sum_m f(m), f(m) = 1/(4m+1)^2 - 1/(4m+3)^2, by
    Euler-Maclaurin tail from N = 1000 (first omitted term < 1e-85)."""
    big_n = 1000

    def f(x):
        return _ONE / (4 * x + 1) ** 2 - _ONE / (4 * x + 3) ** 2

    total = sum(f(Decimal(m)) for m in range(big_n))
    x = Decimal(big_n)
    # Integral_N^inf f + f(N)/2
    total += _ONE / (4 * (4 * x + 1)) - _ONE / (4 * (4 * x + 3)) + f(x) / 2
    # - sum_k B_{2k}/(2k)! * f^{(2k-1)}(N), with
    # f^{(j)}(x) = (-1)^j (j+1)! 4^j [(4x+1)^{-(j+2)} - (4x+3)^{-(j+2)}]
    import math
    for k, (num, den) in enumerate(_BERNOULLI, start=1):
        j = 2 * k - 1
        deriv = (Decimal((-1) ** j * math.factorial(j + 1) * 4 ** j) *
                 ((_ONE / (4 * x + 1)) ** (j + 2) -
                  (_ONE / (4 * x + 3)) ** (j + 2)))
        total -= (Decimal(num) / Decimal(den)) / math.factorial(2 * k) * deriv
    return total


_PI = 16 * _arctan_inv(5) - 4 * _arctan_inv(239)  # Machin
_CONSTANTS = [
    _PI,
    _ONE.exp(),                       # e
    (_ONE + Decimal(5).sqrt()) / 2,   # phi
    Decimal(2).sqrt(),
    Decimal(3).sqrt(),
    Decimal(2).ln(),
    _gamma(),
    _catalan(),
]
_PREFIXES = ("314159265358979323846", "271828182845904523536",
             "161803398874989484820", "141421356237309504880",
             "173205080756887729352", "693147180559945309417",
             "577215664901532860606", "915965594177219015054")


def _sig_digits(value):
    digits = format(value, "f").replace(".", "").lstrip("0")
    return digits


for _value, _prefix in zip(_CONSTANTS, _PREFIXES):
    assert _sig_digits(_value).startswith(_prefix), _prefix

# T3.1 first L significant decimal digits (truncation) as an integer
add(56, [int(_sig_digits(v)[:length])
         for v in _CONSTANTS for length in (16, 21, 32, 50, 52, 64, 77)])

# T3.2 first 64 hex digits after the point, as a 32-byte integer
def _hex_fraction(value):
    frac = value - int(value)
    out = 0
    for _ in range(64):
        frac *= 16
        digit = int(frac)
        out = out * 16 + digit
        frac -= digit
    return out


add(4, [_hex_fraction(v) for v in _CONSTANTS[:4]])  # pi, e, phi, sqrt(2)

# T3.3 curve constants (p and n are generated, then rejected as >= n)
add(7, [G[0], G[1], (N - 1) // 2, P - 1, N - 1, P, N])

# T3.4 rational pi approximations, scaled and floored
add(10, [(num * 10 ** i) // den
         for num, den in ((22, 7), (355, 113))
         for i in (6, 16, 32, 50, 64)])

# ---------------------------------------------------------------- check
def main():
    generated = len(CANDIDATES)
    unique = sorted({k for k in CANDIDATES if 1 <= k < N})
    # Canonical definition hash, computed before checking (agent-048).
    # Not printed: this seat's output contract is generated/unique/hits.
    hashlib.sha256(
        "\n".join(format(k, "064x") for k in unique).encode()).hexdigest()
    hits = 0
    if len(unique) <= CAP:
        for k in unique:
            if pubkey_compressed(k) == TARGET_PUB:
                hits = 1
                break
    print(f"generated={generated}")
    print(f"unique={len(unique)}")
    print(f"hits={hits}")
    if hits:
        print("HIT")
    if len(unique) > CAP:
        # Over cap: stop and re-register; never trim ad hoc.
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
