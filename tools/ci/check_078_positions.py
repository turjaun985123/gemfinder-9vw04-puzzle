#!/usr/bin/env python3
"""Seat 078: letter-position / A1Z26 stream decodings under the grey map.

CI-only checker. Output is counts and hits ONLY: it never prints a
candidate scalar, privkey, or WIF. On a hit it prints only the
bare HIT marker (no label: repo/log are public).

Families (see experiments/batch-08/agent-078.md for the pre-registration):
  - 34 pair subsequences: full/reversed/column-major/mirror/grey/special
    orders, grey cumulative walks, next-matching-digit scans, per-O
    offsets, direct grey/chunk indices, digit-bucket orders.
  - 13 numeric value streams per subsequence: A1Z26 (a1/a0), cycle index
    (cyc/cyc1), digit, pair values (pos*10+digit), base-26 packings
    (digit*26+pos), sum, xor.
  - 25 scalar transforms per stream: base-B packing (BE/LE), byte
    readings (full/head-32/tail-32), decimal-string and hex-string
    parses, all reduced mod n. Negation is covered by counting
    x-coordinate-only matches (negated key = same x, flipped parity).
  - Hash stages over 9 representations per subsequence (letters, pairs,
    digits, padded decimal, raw bytes) x 10 hash constructions.
  - Extra streams: grey digits/chunks, A1Z26 chunk rescues, cycle/alpha
    selections; A1Z26 decoding of the full digit stream; sliding
    32-byte windows over a1/cyc byte streams.

Hard cap: at most CAP oracle checks. By construction the raw generated
count is ~16.5k before dedupe, so the cap is a guard, not a truncation
that should ever engage; if it does, the truncated count is printed.
"""
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from verify import N, TARGET_PUB, pubkey_compressed  # noqa: E402

CAP = 20000
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# ---------------------------------------------------------------- grid
rows = [ln.strip() for ln in (ROOT / "data" / "grid.txt").read_text().splitlines() if ln.strip()]
assert len(rows) == 21 and all(len(r) == 50 for r in rows), "grid shape"
pairs = [(r[i], int(r[i + 1])) for r in rows for i in range(0, 50, 2)]
assert len(pairs) == 525
assert all(pairs[i][0] == CYCLE[i % 26] for i in range(525)), "letter cycle"
grey_idx = [i for i, (letter, _d) in enumerate(pairs) if letter == "O"]
grey = [pairs[i][1] for i in grey_idx]
assert grey == [1, 0, 2, 1, 9, 6, 7, 5, 3, 1, 4, 3, 9, 2, 2, 9, 0, 3, 1, 4], "grey digits"

# ------------------------------------------------------------ selectors
selectors = {}


def add_selector(name, idxs):
    selectors[name] = [i % 525 for i in idxs]


add_selector("full", range(525))
add_selector("rev", range(524, -1, -1))
add_selector("colmajor", [r * 25 + c for c in range(25) for r in range(21)])
add_selector("mirror", [r * 25 + (24 - c) for r in range(21) for c in range(25)])
add_selector("grey", grey_idx)
add_selector("special", [i for i, (letter, _d) in enumerate(pairs) if letter in "GMNO"])

# Grey cumulative walk: advance by d (or d+1), then take. Repeat grey.
for mode in ("d", "d+1"):
    for start_name, start in (("0", 0), ("O", grey_idx[0])):
        for length in (20, 36, 52):
            pos, out = start, []
            for k in range(length):
                d = grey[k % 20]
                pos = (pos + (d if mode == "d" else d + 1)) % 525
                out.append(pos)
            add_selector(f"walk-{mode}-s{start_name}-L{length}", out)

# Next-matching-digit scan: scan forward (wrapping) for a pair whose
# digit equals the next grey digit; take it; continue after it.
for start_name, start in (("0", 0), ("O", grey_idx[0] + 1)):
    for length in (20, 36, 52):
        pos, out = start, []
        for k in range(length):
            d = grey[k % 20]
            while pairs[pos][1] != d:
                pos = (pos + 1) % 525
            out.append(pos)
            pos = (pos + 1) % 525
        add_selector(f"match-s{start_name}-L{length}", out)

# Per-O offset: from each grey pair, take the pair at +/-d or +/-(d+1).
for mode in ("+d", "+d+1", "-d", "-d-1"):
    out = []
    for idx, d in zip(grey_idx, grey):
        off = {"+d": d, "+d+1": d + 1, "-d": -d, "-d-1": -(d + 1)}[mode]
        out.append(idx + off)
    add_selector(f"perO{mode}", out)

# Direct indices from the grey digits themselves.
add_selector("idx-digit", grey)
add_selector("idx-chunk", [grey[i] * 10 + grey[i + 1] for i in range(0, 20, 2)])
add_selector("idx-pair26", [grey[k] * 26 + grey[(k + 1) % 20] for k in range(20)])

# Digit-bucket orders: stable sort of all pairs by digit bucket.
first_seen = []
for d in grey:
    if d not in first_seen:
        first_seen.append(d)
bucket_order = first_seen + [d for d in range(10) if d not in first_seen]
rank = {d: i for i, d in enumerate(bucket_order)}
by_grey_bucket = sorted(range(525), key=lambda i: (rank[pairs[i][1]], i))
by_digit_bucket = sorted(range(525), key=lambda i: (pairs[i][1], i))
add_selector("bucket-grey-L52", by_grey_bucket[:52])
add_selector("bucket-grey-L36", by_grey_bucket[:36])
add_selector("bucket-digit-L52", by_digit_bucket[:52])

assert len(selectors) == 34, len(selectors)

# ------------------------------------------------------- candidate sink
candidates = {}  # scalar -> first construction label
generated = 0
zero_skipped = 0


def add_candidate(label, scalar):
    global generated, zero_skipped
    generated += 1
    scalar %= N
    if scalar == 0:
        zero_skipped += 1
        return
    if scalar not in candidates:
        candidates[scalar] = label


def value_streams(idxs):
    letters = [pairs[i][0] for i in idxs]
    digits = [pairs[i][1] for i in idxs]
    a1 = [ALPHA.index(c) + 1 for c in letters]
    a0 = [v - 1 for v in a1]
    cyc = [CYCLE.index(c) for c in letters]
    cyc1 = [v + 1 for v in cyc]
    return {
        "a1": a1,
        "a0": a0,
        "cyc": cyc,
        "cyc1": cyc1,
        "dig": digits,
        "pair_a1": [v * 10 + d for v, d in zip(a1, digits)],
        "pair_a0": [v * 10 + d for v, d in zip(a0, digits)],
        "pair_cyc": [v * 10 + d for v, d in zip(cyc, digits)],
        "pair_cyc1": [v * 10 + d for v, d in zip(cyc1, digits)],
        "pack_a": [d * 26 + v for v, d in zip(a0, digits)],
        "pack_c": [d * 26 + v for v, d in zip(cyc, digits)],
        "sum_ad": [v + d for v, d in zip(a1, digits)],
        "xor_ad": [v ^ d for v, d in zip(a1, digits)],
    }


def process_stream(prefix, vals):
    """25 scalar transforms of one numeric stream, all mod n."""
    if not vals:
        return
    # Base-B packing, big- and little-endian (Horner mod n).
    for base in (26, 27, 36, 100, 256):
        acc = 0
        for v in vals:
            acc = (acc * base + v) % N
        add_candidate(f"{prefix}:base{base}-be", acc)
        acc = 0
        for v in reversed(vals):
            acc = (acc * base + v) % N
        add_candidate(f"{prefix}:base{base}-le", acc)
    # Byte readings (values reduced mod 256).
    raw = bytes(v & 0xFF for v in vals)
    add_candidate(f"{prefix}:bytes-be", int.from_bytes(raw, "big"))
    add_candidate(f"{prefix}:bytes-le", int.from_bytes(raw, "little"))
    add_candidate(f"{prefix}:bytes-head32-be", int.from_bytes(raw[:32], "big"))
    add_candidate(f"{prefix}:bytes-tail32-be", int.from_bytes(raw[-32:], "big"))
    add_candidate(f"{prefix}:bytes-head32-le", int.from_bytes(raw[:32], "little"))
    # Decimal-string readings, parsed as decimal and as hex.
    for width in (0, 2, 3):
        if width:
            text = "".join(str(v).zfill(width) for v in vals)
        else:
            text = "".join(str(v) for v in vals)
        add_candidate(f"{prefix}:dec{width}-as-dec", int(text))
        add_candidate(f"{prefix}:dec{width}-as-hex", int(text, 16))
    add_candidate(
        f"{prefix}:dec2-rev-as-dec",
        int("".join(str(v).zfill(2) for v in reversed(vals))),
    )
    # Hex-string readings.
    add_candidate(f"{prefix}:hex2", int("".join(format(v, "02x") for v in vals), 16))
    add_candidate(f"{prefix}:hex0", int("".join(format(v, "x") for v in vals), 16))
    add_candidate(
        f"{prefix}:hex2-rev",
        int("".join(format(v, "02x") for v in reversed(vals)), 16),
    )


# ------------------------------------------- streams + hash stages
def hash_stage(label, rep):
    digests = {
        "sha256": hashlib.sha256(rep).digest(),
        "sha256d": hashlib.sha256(hashlib.sha256(rep).digest()).digest(),
        "sha256-of-hex": hashlib.sha256(hashlib.sha256(rep).hexdigest().encode()).digest(),
        "sha512-head": hashlib.sha512(rep).digest()[:32],
        "sha512-tail": hashlib.sha512(rep).digest()[-32:],
        "sha3-256": hashlib.sha3_256(rep).digest(),
        "blake2s": hashlib.blake2s(rep).digest(),
        "sha256-revrep": hashlib.sha256(rep[::-1]).digest(),
        "md5": hashlib.md5(rep).digest(),
        "md5-pair": hashlib.md5(rep).digest() + hashlib.md5(rep[::-1]).digest(),
    }
    for name, digest in digests.items():
        add_candidate(f"{label}:{name}", int.from_bytes(digest, "big"))


for sel_name, idxs in selectors.items():
    streams = value_streams(idxs)
    for stream_name, vals in streams.items():
        process_stream(f"{sel_name}:{stream_name}", vals)
    letters = "".join(pairs[i][0] for i in idxs)
    reps = {
        "letters": letters.encode(),
        "letters-lower": letters.lower().encode(),
        "pairs": "".join(f"{pairs[i][0]}{pairs[i][1]}" for i in idxs).encode(),
        "digits": "".join(str(pairs[i][1]) for i in idxs).encode(),
        "a1-dec2": "".join(str(v).zfill(2) for v in streams["a1"]).encode(),
        "cyc-dec2": "".join(str(v).zfill(2) for v in streams["cyc"]).encode(),
        "a1-bytes": bytes(streams["a1"]),
        "cyc-bytes": bytes(streams["cyc"]),
        "pair_a1-bytes": bytes(v & 0xFF for v in streams["pair_a1"]),
    }
    for rep_name, rep in reps.items():
        hash_stage(f"{sel_name}:hash:{rep_name}", rep)

# ---------------------------------------------------------- extra streams
chunks = [grey[i] * 10 + grey[i + 1] for i in range(0, 20, 2)]
extra_streams = {
    "grey-digits": grey,
    "grey-chunks": chunks,
    "chunk-mod26": [c % 26 for c in chunks],
    "chunk-m1-mod26": [(c - 1) % 26 for c in chunks],
    "cycle-of-grey-a1": [ALPHA.index(CYCLE[d]) + 1 for d in grey],
    "cycle-of-grey-m1-a1": [ALPHA.index(CYCLE[d - 1]) + 1 for d in grey],
    "alpha-of-grey-a1": [d + 1 for d in grey],
    "grey-cumsum-mod26": [sum(grey[: k + 1]) % 26 for k in range(20)],
}
for name, vals in extra_streams.items():
    process_stream(f"extra:{name}", vals)

# A1Z26 decoding of the full 525-digit stream: non-overlapping 2-digit
# groups at both offsets; valid-only letters and mod-26 rescue letters.
digit_text = "".join(str(d) for _letter, d in pairs)
for offset in (0, 1):
    groups = [
        int(digit_text[i : i + 2])
        for i in range(offset, len(digit_text) - 1, 2)
    ]
    valid = [g for g in groups if 1 <= g <= 26]
    modded = [(g - 1) % 26 + 1 for g in groups]
    process_stream(f"a1z26-digits-off{offset}-valid", valid)
    process_stream(f"a1z26-digits-off{offset}-mod26", modded)
    hash_stage(
        f"a1z26-digits-off{offset}:hash:valid-letters",
        "".join(ALPHA[v - 1] for v in valid).encode(),
    )
    hash_stage(
        f"a1z26-digits-off{offset}:hash:mod26-letters",
        "".join(ALPHA[v - 1] for v in modded).encode(),
    )

# Sliding 32-byte windows over a1/cyc byte streams (BE scalar each).
for sel_name in ("full", "colmajor", "special"):
    streams = value_streams(selectors[sel_name])
    for stream_name in ("a1", "cyc"):
        raw = bytes(streams[stream_name])
        for start in range(len(raw) - 31):
            add_candidate(
                f"window:{sel_name}:{stream_name}@{start}",
                int.from_bytes(raw[start : start + 32], "big"),
            )

# ---------------------------------------------------------------- oracle
unique = len(candidates)
checked = 0
hits = 0
x_only = 0
for scalar, label in candidates.items():
    if checked >= CAP:
        break
    checked += 1
    pub = pubkey_compressed(scalar)
    if pub == TARGET_PUB:
        hits += 1
        print("HIT")
    elif pub[2:] == TARGET_PUB[2:]:
        # Same x, wrong parity: the negated scalar is the key.
        x_only += 1
        print("HIT x-only")

print(f"generated: {generated}")
print(f"unique: {unique}")
print(f"checked: {checked}")
print(f"zero_skipped: {zero_skipped}")
print(f"truncated: {unique - checked}")
print(f"x_only: {x_only}")
print(f"hits: {hits}")
