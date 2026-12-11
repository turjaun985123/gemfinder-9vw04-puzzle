"""Seat 075 CI check: grey-map v2 variants. Counts/hits only.

Families (pre-registered in experiments/batch-08/agent-075.md):
  pair_collapse  52-char windows / anchored strides of the 525-pair
                 collapse streams, formulas A-D (agent 065).
  take_d         51/52-char windows of the take-d streams (agent 061).
  preimage36     [6][token][20 picks][token] hashed to a scalar
                 (agent 069 shape; picks from batch-06 mechanisms).

Literal strings are gated on Base58 charset, WIF structure and the
double-SHA256 checksum before any EC work. A HIT is reported by family
name only: no candidate, preimage, scalar or WIF is ever printed.
Generated candidates are capped at 20000 (asserted).
"""
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import verify as oracle  # noqa: E402

P, N, G, B58 = oracle.P, oracle.N, oracle.G, oracle.B58
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
GREY_DIGITS = "10219675314392290314"
CAP = 20000

# ---------- grid ----------
rows = [ln.strip() for ln in (ROOT / "data" / "grid.txt").read_text().splitlines() if ln.strip()]
assert len(rows) == 21 and all(len(r) == 50 for r in rows)
flat = "".join(rows)
pairs = [(flat[i], int(flat[i + 1])) for i in range(0, len(flat), 2)]
assert len(pairs) == 525
pair_letters = "".join(l for l, _ in pairs)
pair_digits = "".join(str(d) for _, d in pairs)
o_entries = [(i, i // 25, i % 25, d) for i, (l, d) in enumerate(pairs) if l == "O"]
o_indices = [i for i, _, _, _ in o_entries]
grey = [d for _, _, _, d in o_entries]
assert len(o_entries) == 20 and "".join(map(str, grey)) == GREY_DIGITS
colour_digits = {c: [d for l, d in pairs if l == c] for c in "MGNO"}
assert all(len(v) == 20 for v in colour_digits.values())

# ---------- fast EC (Jacobian), self-tested against the oracle ----------
def _double(pt):
    if pt is None or pt[1] == 0:
        return None
    x, y, z = pt
    a, b = x * x % P, y * y % P
    c = b * b % P
    d = 2 * ((x + b) ** 2 - a - c) % P
    e = 3 * a % P
    f = e * e % P
    return (f - 2 * d) % P, (e * (d - (f - 2 * d)) - 8 * c) % P, 2 * y * z % P

def _add(p1, p2):
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1, z1 = p1
    x2, y2, z2 = p2
    z1z1, z2z2 = z1 * z1 % P, z2 * z2 % P
    u1, u2 = x1 * z2z2 % P, x2 * z1z1 % P
    s1, s2 = y1 * z2 * z2z2 % P, y2 * z1 * z1z1 % P
    h = (u2 - u1) % P
    if h == 0:
        return None if s1 != s2 else _double(p1)
    i = (2 * h) ** 2 % P
    j = h * i % P
    r = 2 * (s2 - s1) % P
    v = u1 * i % P
    x3 = (r * r - j - 2 * v) % P
    y3 = (r * (v - x3) - 2 * s1 * j) % P
    z3 = ((z1 + z2) ** 2 - z1z1 - z2z2) * h % P
    return x3, y3, z3

def pubkey_fast(k):
    result, addend = None, (G[0], G[1], 1)
    while k:
        if k & 1:
            result = _add(result, addend)
        addend = _double(addend)
        k >>= 1
    x, y, z = result
    zi = pow(z, -1, P)
    ax, ay = x * zi * zi % P, y * zi ** 3 % P
    return ("03" if ay & 1 else "02") + format(ax, "064x")

for _k in (1, 2, 3, 0x12345, N - 1):
    assert pubkey_fast(_k) == oracle.pubkey_compressed(_k), "EC self-test failed"

# ---------- accounting ----------
stats = {}
seen_scalars = set()

def fam(name):
    return stats.setdefault(name, dict(generated=0, unique=0, gate_pass=0,
                                       ec_checked=0, hits=0))

def check_scalar(scalar, name):
    st = fam(name)
    if not 1 <= scalar < N or scalar in seen_scalars:
        return
    seen_scalars.add(scalar)
    st["ec_checked"] += 1
    if pubkey_fast(scalar) == oracle.TARGET_PUB:
        st["hits"] += 1
        print(f"HIT family={name}")  # never print the candidate itself

def wif_scalar(s):
    """Scalar iff s is a structurally valid mainnet WIF, else None."""
    if any(c not in B58 for c in s):
        return None
    n = 0
    for c in s:
        n = n * 58 + B58.index(c)
    raw_len = 38 if len(s) == 52 else 37  # compressed / uncompressed
    try:
        raw = n.to_bytes(raw_len, "big")
    except OverflowError:
        return None
    body, chk = raw[:-4], raw[-4:]
    if body[0] != 0x80:
        return None
    if len(s) == 52 and body[-1] != 0x01:
        return None
    if hashlib.sha256(hashlib.sha256(body).digest()).digest()[:4] != chk:
        return None
    return int.from_bytes(body[1:33], "big")

seen_literal = set()

def check_literal(s, name):
    st = fam(name)
    st["generated"] += 1
    if s in seen_literal:
        return
    seen_literal.add(s)
    st["unique"] += 1
    scalar = wif_scalar(s)
    if scalar is not None:
        st["gate_pass"] += 1
        check_scalar(scalar, name)

# ---------- family 1: pair-collapse windows + anchored strides ----------
cycle_idx = {c: i for i, c in enumerate(CYCLE)}
formulas = [
    lambda a, c, d: (a * 10 + d) % 58,   # A letter-major, alphabet
    lambda a, c, d: (c * 10 + d) % 58,   # B letter-major, cycle
    lambda a, c, d: (d * 26 + a) % 58,   # C digit-major, alphabet
    lambda a, c, d: (d * 26 + c) % 58,   # D digit-major, cycle
]
strides = [2, 3, 5, 7, 11, 13, 21, 25, 26, 50]
for fn in formulas:
    stream = "".join(B58[fn(ord(l) - 65, cycle_idx[l], d)] for l, d in pairs)
    for s in (stream, stream[::-1]):
        for start in range(525 - 52 + 1):
            check_literal(s[start:start + 52], "pair_collapse")
        for stride in strides:
            for start in o_indices + [0]:
                cand = "".join(s[(start + i * stride) % 525] for i in range(52))
                check_literal(cand, "pair_collapse")

# ---------- family 2: take-d truncations (agent 061 streams A-L) ----------
def take_d_streams():
    out = {k: [] for k in "ABCDEFGHIJK"}
    let_half, dig_half = [], []
    for idx, r, c, d in o_entries:
        row, start = rows[r], 2 * c
        out["A"].append(flat[2 * idx:2 * idx + d])
        out["B"].append(flat[2 * idx + 2:2 * idx + 2 + d])
        out["C"].append("".join(row[(start + k) % 50] for k in range(d)))
        out["D"].append(row[start:start + d])
        out["E"].append(row[:d])
        out["F"].append(row[-d:] if d else "")
        out["G"].append(flat[2 * idx + 2 - d:2 * idx + 2])
        out["H"].append("".join(row[(start - k) % 50] for k in range(d)))
        out["I"].append(flat[2 * idx:2 * idx + d + 1])
        out["J"].append(flat[2 * idx:2 * idx + max(d, 1)])
        out["K"].append(flat[2 * idx + 2:2 * idx + 2 + max(d - 1, 0)])
        sel = [pairs[(idx + k) % 525] for k in range(d)]
        let_half.append("".join(l for l, _ in sel))
        dig_half.append("".join(str(x) for _, x in sel))
    streams = ["".join(out[k]) for k in "ABCDEFGHIJK"]
    streams += ["".join(let_half), "".join(dig_half)]
    assert [len(s) for s in streams] == [72, 72, 72, 68, 72, 72, 72, 72, 92, 74, 54, 72, 72]
    return streams

for stream in take_d_streams():
    for s in (stream, stream[::-1]):
        for width in (52, 51):
            for start in range(len(s) - width + 1):
                check_literal(s[start:start + width], "take_d")

# ---------- family 3: 36-char preimage [6][token][20 picks][token] ----------
def batch06_picks():
    picks = []
    # 051 row-index: base {0, 1-with-0=10} x dir {L,R} x unit {char,pairL,pairD}
    for base in (0, 1):
        for direction in (1, -1):
            for unit in (0, 1, 2):
                chars = []
                for idx, r, c, d in o_entries:
                    v = d if base == 0 else (d if d else 10)
                    if unit == 0:
                        pos = v if base == 0 else v - 1
                        chars.append(rows[r][pos] if direction > 0 else rows[r][-1 - pos])
                    else:
                        pos = v if base == 0 else v - 1
                        col = pos if direction > 0 else 24 - pos
                        letter, digit = pairs[r * 25 + col]
                        chars.append(letter if unit == 1 else str(digit))
                picks.append("".join(chars))
    # 052 offset-from-O: flat pair/char, row wrap, column wrap; +/- d
    for sign in (1, -1):
        for unit in (1, 2):
            picks.append("".join(
                (lambda p: p[0] if unit == 1 else str(p[1]))(pairs[(i + sign * d) % 525])
                for i, _, _, d in o_entries))
        picks.append("".join(flat[(2 * i + sign * d) % 1050] for i, _, _, d in o_entries))
        for unit in (1, 2):
            picks.append("".join(
                (lambda p: p[0] if unit == 1 else str(p[1]))(pairs[r * 25 + (c + sign * d) % 25])
                for _, r, c, d in o_entries))
            picks.append("".join(
                (lambda p: p[0] if unit == 1 else str(p[1]))(pairs[((r + sign * d) % 21) * 25 + c])
                for _, r, c, d in o_entries))
    # 053 grey digits as sort key over candidate 20-sets, take/place, asc/desc
    sets = [pair_letters[:20], pair_digits[:20],
            "".join(map(str, colour_digits["M"])), "".join(map(str, colour_digits["G"])),
            "".join(map(str, colour_digits["N"])), GREY_DIGITS]
    for s in sets:
        for desc in (False, True):
            order = sorted(range(20), key=lambda i: (-grey[i] if desc else grey[i], i))
            picks.append("".join(s[i] for i in order))            # take
            placed = [""] * 20
            for pos, i in enumerate(order):
                placed[i] = s[pos]
            picks.append("".join(placed))                          # place
    # 054 consecutive digit pairs as coordinates (bounded variants)
    coord = []
    for i in range(20):
        d, e = grey[i], grey[(i + 1) % 20]
        coord.append((d, e))
    for (rv, cv) in [(0, 1), (1, 0)]:
        for unit in (1, 2):
            picks.append("".join(
                (lambda p: p[0] if unit == 1 else str(p[1]))(pairs[rc[rv] * 25 + rc[cv]])
                for rc in coord))
    picks.append("".join(rows[d][e] for d, e in coord))
    picks.append("".join(rows[e][d] for d, e in coord))
    for unit in (1, 2):
        picks.append("".join(
            (lambda p: p[0] if unit == 1 else str(p[1]))(pairs[((2 * d) % 21) * 25 + e])
            for d, e in coord))
    # 055 variable skip walk: starts {0, first O} x skip {d, d+1} x stream
    first_o = o_indices[0]
    for stream, starts in [(flat, (0, 2 * first_o)),
                           (pair_letters, (0, first_o)),
                           (pair_digits, (0, first_o))]:
        for start in starts:
            for extra in (0, 1):
                pos, chars = start, []
                for d in grey:
                    pos += d + extra
                    chars.append(stream[pos % len(stream)])
                    pos += 1
                picks.append("".join(chars))
    # 057 cycle/alphabet selection
    alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    for table, centre in [(CYCLE, None), (alpha, None), (CYCLE, 7), (alpha, 14)]:
        for sign in (1, -1):
            if centre is None:
                picks.append("".join(table[d if sign > 0 else (d - 1) % 26] for d in grey))
            else:
                picks.append("".join(table[(centre + sign * d) % 26] for d in grey))
    # 058 colour sequences: digit-as-index (offset 0/10), own-value sort
    for colour in "MGN":
        seq = colour_digits[colour]
        for offset in (0, 10):
            picks.append("".join(str(seq[(d + offset) % 20]) for d in grey))
        for desc in (False, True):
            order = sorted(range(20), key=lambda i: (-seq[i] if desc else seq[i], i))
            picks.append("".join(str(seq[i]) for i in order))
    # 059 chained / step iteration over the grey digits
    for start in (0, 1):
        idx, chars = start, []
        for _ in range(20):
            idx = grey[idx]
            chars.append(str(grey[idx]))
        picks.append("".join(chars))
    for sign in (1, -1):
        idx, chars = 0, []
        for _ in range(20):
            chars.append(str(grey[idx]))
            idx = (idx + sign * grey[idx]) % 20
        picks.append("".join(chars))
    # baselines
    picks += [GREY_DIGITS, GREY_DIGITS[::-1], flat[:20], flat[-20:]]
    assert all(len(p) == 20 for p in picks)
    return picks

def six_sources():
    o_concat = ["".join(pairs[i][0] + str(pairs[i][1]) for i in o_indices[:3]),
                "".join(pairs[i][0] + str(pairs[i][1]) for i in o_indices[-3:])]
    sources = (
        ["mirror", "Mirror", "MIRROR", "shanks", "Shanks", "SHANKS", "puzzle", "wallet"]
        + [flat[:6], flat[-6:], pair_letters[:6], pair_digits[:6],
           pair_letters[-6:], pair_digits[-6:]] + o_concat
        + [GREY_DIGITS[:6], GREY_DIGITS[-6:], GREY_DIGITS[::-1][:6], "******",
           "9vw049", "49vw04", " 9vw04", "9vw04 "]
    )
    assert len(sources) == 24 and all(len(s) == 6 for s in sources)
    return sources

hashes = {
    "sha256": lambda b: hashlib.sha256(b).digest(),
    "sha256d": lambda b: hashlib.sha256(hashlib.sha256(b).digest()).digest(),
    "blake2s": lambda b: hashlib.blake2s(b, digest_size=32).digest(),
}
# Literal token under all three hashes; repaired token under sha256 only
# (the mask shows the literal token; repair is a flagged extra axis).
combos = [("9vw04", "sha256"), ("9vw04", "sha256d"),
          ("9vw04", "blake2s"), ("9vwo4", "sha256")]
unique_picks = list(dict.fromkeys(batch06_picks()))
unique_six = list(dict.fromkeys(six_sources()))
st = fam("preimage36")
for pick in unique_picks:
    for six in unique_six:
        for token, hash_name in combos:
            preimage = f"{six}{token}{pick}{token}"
            assert len(preimage) == 36
            st["generated"] += 1
            st["unique"] += 1
            scalar = int.from_bytes(hashes[hash_name](preimage.encode()), "big")
            check_scalar(scalar, "preimage36")

# ---------- report: counts/hits only ----------
total_generated = sum(s["generated"] for s in stats.values())
total_hits = sum(s["hits"] for s in stats.values())
assert total_generated <= CAP, f"cap exceeded: {total_generated}"
for name in ("pair_collapse", "take_d", "preimage36"):
    s = fam(name)
    print(f"{name} generated={s['generated']} unique={s['unique']} "
          f"gate_pass={s['gate_pass']} ec_checked={s['ec_checked']} hits={s['hits']}")
print(f"total generated={total_generated} hits={total_hits}")
print("SOLVED" if total_hits else "NOT SOLVED")
