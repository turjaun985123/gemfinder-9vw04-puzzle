#!/usr/bin/env python3
"""Seat 092: candidate generator v1 for the top grey-map hypothesis.

Top hypothesis (agents 066 + 069 + 090): the grey digits select/order
20 characters (next-matching-digit scan family), and those picks are
the middle run of the 36-char mask shape, hashed to a scalar; or the
scan simply continues to 52. Batch 08 exhausted the base scan hashed
alone (074), the mask frame with batch-06 picks (075), colour-sequence
maps (077) and position encodings of the base scan (078). This script
enumerates only the single-mutation neighbourhood those seats named
but did not run: traversal/order/pointer/take/start/eligibility
mutations of the scan, agent 066's deferred E rules, B/C/D picks in
the mask frame, and case/repair/reverse/token-affix transforms.

CI-only. Output is counts/hits ONLY: never a candidate, scalar, WIF,
passphrase or construction label. On a hit it prints the counts so
far and exits 2; the candidate is reproduced privately from the
deterministic generation order, never from CI output.
"""
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import verify as oracle  # noqa: E402

P, N, G = oracle.P, oracle.N, oracle.G
CAP = 20000
GREY = [1, 0, 2, 1, 9, 6, 7, 5, 3, 1, 4, 3, 9, 2, 2, 9, 0, 3, 1, 4]
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
SPECIAL = "GMNO"
TOKEN = "9vw04"
TOKEN_REPAIRED = "9vwo4"

# ---------------------------------------------------------------- grid
rows = [ln.strip() for ln in (ROOT / "data" / "grid.txt").read_text().splitlines()
        if ln.strip()]
assert len(rows) == 21 and all(len(r) == 50 for r in rows), "grid shape"
pairs = [(r[i], int(r[i + 1])) for r in rows for i in range(0, 50, 2)]
assert len(pairs) == 525
assert all(pairs[i][0] == CYCLE[i % 26] for i in range(525)), "letter cycle"
grey_idx = [i for i, (letter, _d) in enumerate(pairs) if letter == "O"]
assert [pairs[i][1] for i in grey_idx] == GREY, "grey digits"
for letter in SPECIAL:
    assert sum(1 for c, _d in pairs if c == letter) == 20, "special count"
flat = "".join(c + str(d) for c, d in pairs)
pair_letters = "".join(c for c, _d in pairs)
pair_digits = "".join(str(d) for _c, d in pairs)

# ------------------------------------------------- fast EC (Jacobian)
# Formula as in check_075_greymap2.py (CI-green in batch 08); the
# self-test below fails loudly if it ever disagrees with the oracle.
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
print("self_test=ok")

# ------------------------------------------------------------ accounting
stats = {}
seen_scalars = set()


def fam(name):
    return stats.setdefault(name, dict(generated=0, duplicates=0, invalid=0,
                                       gate_pass=0, checked=0, hits=0))


class Hit(Exception):
    pass


def check_scalar(scalar, name):
    st = fam(name)
    st["generated"] += 1
    if not 1 <= scalar < N:
        st["invalid"] += 1
        return
    if scalar in seen_scalars:
        st["duplicates"] += 1
        return
    seen_scalars.add(scalar)
    assert sum(s["checked"] for s in stats.values()) < CAP, "cap exceeded"
    st["checked"] += 1
    if pubkey_fast(scalar) == oracle.TARGET_PUB:
        st["hits"] += 1
        raise Hit


HASHES = {
    "sha256": lambda b: hashlib.sha256(b).digest(),
    "sha256d": lambda b: hashlib.sha256(hashlib.sha256(b).digest()).digest(),
    "blake2s": lambda b: hashlib.blake2s(b, digest_size=32).digest(),
}


def check_hashed(text, hash_name, family):
    digest = HASHES[hash_name](text.encode())
    check_scalar(int.from_bytes(digest, "big"), family)


# ------------------------------------------------------- pick generation
READING = list(range(525))
COLMAJOR = [r * 25 + c for c in range(25) for r in range(21)]
ROWMIRROR = [r * 25 + (24 - c) for r in range(21) for c in range(25)]


def scan(traversal, digits, length, pointer="advance", take_offset=0,
         start_pos=0, eligible=None):
    """Next-matching-digit scan over a traversal of pair indices.

    For each digit (cycling), seek forward (wrapping) for the next
    eligible pair carrying that digit; take the letter of the pair at
    take_offset from the match. Pointer then advances past the match
    ("advance", the exhausted base rule), restarts at the match
    ("inclusive") or restarts at the traversal start ("restart").
    Returns None if some digit has no eligible match in a full loop.
    """
    pos = start_pos
    out = []
    for k in range(length):
        d = digits[k % len(digits)]
        found = None
        for step in range(525):
            idx = traversal[(pos + step) % 525]
            if pairs[idx][1] == d and (eligible is None or eligible(pairs[idx][0])):
                found = (pos + step) % 525
                break
        if found is None:
            return None
        out.append(pairs[traversal[(found + take_offset) % 525]][0])
        if pointer == "advance":
            pos = (found + 1) % 525
        elif pointer == "inclusive":
            pos = found
        else:  # restart
            pos = 0
    return "".join(out)


# Single mutations of the exhausted base scan (reading traversal,
# forward grey, advance-past, take the match, start at pair 0, all
# pairs eligible -- checked in 074/078, deliberately NOT regenerated).
def scan_mutations(length):
    variants = [
        scan(COLMAJOR, GREY, length),                       # traversal
        scan(ROWMIRROR, GREY, length),                      # traversal (mirror)
        scan(READING, GREY[::-1], length),                  # digit order reversed
        scan(READING, GREY, length, pointer="inclusive"),   # pointer
        scan(READING, GREY, length, pointer="restart"),     # pointer
        scan(READING, GREY, length, take_offset=1),         # take next pair
        scan(READING, GREY, length, take_offset=-1),        # take previous pair
        scan(READING, GREY, length, start_pos=grey_idx[0]),  # start at first O
        scan(READING, GREY, length,
             eligible=lambda c: c not in SPECIAL),          # skip coloured
        scan(READING, GREY, length,
             eligible=lambda c: c in SPECIAL),              # coloured only
    ]
    return variants


scan_picks = scan_mutations(20)
# Chunk-parsing mutation: two-digit grey chunks as pair indices,
# 10 letters mirror-doubled to 20 (weakest variant, flagged in md).
chunks = [GREY[i] * 10 + GREY[i + 1] for i in range(0, 20, 2)]
chunk_letters = "".join(pairs[c][0] for c in chunks)
scan_picks.append(chunk_letters + chunk_letters[::-1])

# Agent 066 E rules, deferred in 074 until A-D returned null (they did).
e_picks = []
for letters in (ALPHA[:20], CYCLE[:20]):  # E1 nth occurrence, 0 -> 10
    out = []
    for letter, d in zip(letters, GREY):
        occ = [i for i, (c, _d) in enumerate(pairs) if c == letter]
        out.append(str(pairs[occ[(d if d else 10) - 1]][1]))
    e_picks.append("".join(out))
for strip in (ALPHA, CYCLE):  # E2 cumulative skip along a strip
    for start in "AOT":
        for step in (0, 1):  # advance d, or skip d and take next (d+1)
            pos = strip.index(start)
            out = []
            for d in GREY:
                pos = (pos + d + step) % 26
                out.append(strip[pos])
            e_picks.append("".join(out))

# B/C/D picks (agent 066): hashed alone in 074, never in the mask
# frame (075 framed batch-06 picks only), so frame-only here.
bcd_picks = []
for offset in (1, -1):  # B: per-O +(d+1) / +(d-1), letter and digit
    bcd_picks.append("".join(pairs[(i + d + offset) % 525][0]
                             for i, d in zip(grey_idx, GREY)))
    bcd_picks.append("".join(str(pairs[(i + d + offset) % 525][1])
                             for i, d in zip(grey_idx, GREY)))
c1, c2, c3 = [], [], []  # C: take-d runs, truncated to the 20-run
for i, d in zip(grey_idx, GREY):
    c1.append("".join(flat[(2 * i + 2 + j) % 1050] for j in range(d)))
    c2.append("".join(pairs[(i + 1 + j) % 525][0]
                      + str(pairs[(i + 1 + j) % 525][1]) for j in range(d)))
    row = rows[i // 25]
    c3.append(row[:d])
bcd_picks += [("".join(c1))[:20], ("".join(c2))[:20], ("".join(c3))[:20]]
first_seen = []  # D: bucket reading, first 20 letters
for d in GREY:
    if d not in first_seen:
        first_seen.append(d)
for order in (list(range(10)), first_seen + [d for d in range(10)
                                             if d not in first_seen]):
    rank = {d: i for i, d in enumerate(order)}
    for pool in (READING, [i for i in READING if pairs[i][0] in SPECIAL]):
        bcd_picks.append("".join(pairs[i][0] for i in
                                 sorted(pool, key=lambda i: (rank[pairs[i][1]], i)))[:20])

all_picks = [p for p in scan_picks + e_picks + bcd_picks if p is not None]
skipped_no_match = (len(scan_picks) + len(e_picks) + len(bcd_picks)) - len(all_picks)
assert all(len(p) == 20 for p in all_picks), "pick length"
unique_picks = list(dict.fromkeys(all_picks))
standalone_picks = list(dict.fromkeys(
    [p for p in scan_picks + e_picks if p is not None]))

# Same 24 leading-six sources as seat 075, for comparability.
o_concat = ["".join(pairs[i][0] + str(pairs[i][1]) for i in grey_idx[:3]),
            "".join(pairs[i][0] + str(pairs[i][1]) for i in grey_idx[-3:])]
grey_text = "".join(str(d) for d in GREY)
six_sources = (
    ["mirror", "Mirror", "MIRROR", "shanks", "Shanks", "SHANKS",
     "puzzle", "wallet"]
    + [flat[:6], flat[-6:], pair_letters[:6], pair_digits[:6],
       pair_letters[-6:], pair_digits[-6:]] + o_concat
    + [grey_text[:6], grey_text[-6:], grey_text[::-1][:6], "******",
       "9vw049", "49vw04", " 9vw04", "9vw04 "]
)
assert len(six_sources) == 24 and all(len(s) == 6 for s in six_sources)
unique_six = list(dict.fromkeys(six_sources))


def repair(text):
    return text.replace("0", "o").replace("O", "o")


# ------------------------------------------------------------- families
try:
    # 1. Standalone picks under single-mutation transforms (074 ran
    #    exact-uppercase sha256 only; 077/078 ran these transforms on
    #    other strings, never on these picks).
    for pick in standalone_picks:
        transforms = [pick, pick.lower(), pick[::-1], repair(pick),
                      TOKEN + pick, pick + TOKEN, TOKEN + pick + TOKEN]
        for text in transforms:
            for hash_name in HASHES:
                check_hashed(text, hash_name, "standalone")

    # 2. Mask frame: [6][token][20 picks][token] hashed (075 combos).
    combos = [(TOKEN, "sha256"), (TOKEN, "sha256d"),
              (TOKEN, "blake2s"), (TOKEN_REPAIRED, "sha256")]
    for pick in unique_picks:
        for six in unique_six:
            for token, hash_name in combos:
                preimage = f"{six}{token}{pick}{token}"
                assert len(preimage) == 36
                check_hashed(preimage, hash_name, "frame36")

    # 3. Scan continuation to 52 (native length closure of the top
    #    hypothesis): mutated scans only, hash + literal-WIF gate.
    for text52 in scan_mutations(52):
        if text52 is None:
            continue
        for text in (text52, text52.lower(), text52[::-1], repair(text52)):
            check_hashed(text, "sha256", "extend52")
        for text in (text52, repair(text52)):
            if len(text) == 52 and text[0] in "KL":
                try:
                    scalar = oracle.wif_to_priv(text)
                except ValueError:
                    continue
                fam("extend52")["gate_pass"] += 1
                check_scalar(scalar, "extend52")
except Hit:
    pass

# --------------------------------------------------------------- report
total_generated = sum(s["generated"] for s in stats.values())
total_checked = sum(s["checked"] for s in stats.values())
total_hits = sum(s["hits"] for s in stats.values())
assert total_generated <= CAP, "generated over cap"
print(f"picks={len(all_picks)} unique_picks={len(unique_picks)} "
      f"skipped_no_match={skipped_no_match} unique_six={len(unique_six)}")
for name in ("standalone", "frame36", "extend52"):
    s = fam(name)
    print(f"{name} generated={s['generated']} duplicates={s['duplicates']} "
          f"invalid={s['invalid']} gate_pass={s['gate_pass']} "
          f"checked={s['checked']} hits={s['hits']}")
print(f"total generated={total_generated} checked={total_checked} "
      f"hits={total_hits} cap={CAP}")
print("SOLVED" if total_hits else "NOT SOLVED")
sys.exit(2 if total_hits else 0)
