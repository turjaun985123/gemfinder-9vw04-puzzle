"""Seat 181 CI check: mask unknowns (26) filled by one alphabet cycle.

Pre-registered in experiments/batch-19/agent-181.md Part 2.
Construction: mask ******<token>********************<token> with the
26 unknown positions filled, in order, from a 26-char source that is
a rotation (0-25) of the grid letter order or A-Z, forward or
reversed; three fill modes; six token transforms; source upper or
lower case. Scalar = hash of the resulting string (SHA256, double
SHA256, or SHA3-256), big-endian, checked against TARGET_PUB via
tools/verify.py in-process.

Controls: 104 seeded shuffles of A-Z through the identical
fill/token/case pipeline, SHA256 only; plus a pipeline positive
control (scalar 1 must map to the generator point).

Cap: 104 sources x 3 fills x 6 tokens x 2 cases x 3 hashes = 11,232
real checks max; control 104 x 3 x 6 x 2 = 3,744; total <= 14,976
< 20,000. Deduplication can only lower these numbers.

Output discipline: counts and hits only. No candidate string, digest,
scalar, or candidate ID is printed on any path. If hits > 0, a bare
HIT line is also printed. CI only: do not run locally.
"""

import hashlib
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
sys.path.insert(0, str(TOOLS))

from verify import N, TARGET_PUB, pubkey_compressed  # noqa: E402

GRID_ORDER = "TUVWYZROBMJKHLXQNPACDEFGIS"
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
TOKENS = ["9vw04", "9vwo4", "9VW04", "9VWO4", "9vw4", "40wv9"]
GENERATOR_PUB = bytes.fromhex(
    "0279be667ef9dcbbac55a06295ce870b07029bfcdb2dce28d959f2815b16f81798"
)
CAP = 20000


def rotations(text):
    return [text[i:] + text[:i] for i in range(len(text))]


def real_sources():
    sources = []
    for base in (GRID_ORDER, ALPHABET):
        sources.extend(rotations(base))
        sources.extend(rotations(base[::-1]))
    return sources


def control_sources():
    rng = random.Random(181)
    return ["".join(rng.sample(ALPHABET, len(ALPHABET)))
            for _ in range(104)]


def fill(source, token, mode):
    if mode == 0:        # sequential: head 0:6, middle 6:26
        head, middle = source[0:6], source[6:26]
    elif mode == 1:      # restart: head 0:6, middle 0:20
        head, middle = source[0:6], source[0:20]
    else:                # tail head: head 20:26, middle 0:20
        head, middle = source[20:26], source[0:20]
    return head + token + middle + token


def strings_for(sources):
    rows = []
    for source in sources:
        for mode in range(3):
            for token in TOKENS:
                rows.append(fill(source, token, mode))
                rows.append(fill(source.lower(), token, mode))
    return rows


def digests(encoded, variants):
    out = []
    if variants >= 1:
        out.append(hashlib.sha256(encoded).digest())
    if variants >= 2:
        out.append(hashlib.sha256(hashlib.sha256(encoded).digest()).digest())
    if variants >= 3:
        out.append(hashlib.sha3_256(encoded).digest())
    return out


def check(rows, variants):
    seen = set()
    unique = 0
    hits = 0
    for row in rows:
        encoded = row.encode("utf-8")
        for variant, digest in enumerate(digests(encoded, variants)):
            key = (encoded, variant)
            if key in seen:
                continue
            seen.add(key)
            unique += 1
            scalar = int.from_bytes(digest, "big")
            if scalar == 0 or scalar >= N:
                continue
            if pubkey_compressed(scalar) == TARGET_PUB:
                hits += 1
    return unique, hits


def main():
    if pubkey_compressed(1) != GENERATOR_PUB:
        raise SystemExit("positive control mismatch")

    real_rows = strings_for(real_sources())
    control_rows = strings_for(control_sources())
    if len(real_rows) != 3744 or len(control_rows) != 3744:
        raise SystemExit("generated count mismatch")
    if len(real_rows) * 3 + len(control_rows) > CAP:
        raise SystemExit("cap exceeded")

    real_unique, real_hits = check(real_rows, 3)
    control_unique, control_hits = check(control_rows, 1)

    print("generated_real=" + str(len(real_rows)))
    print("checked_real=" + str(real_unique))
    print("hits_real=" + str(real_hits))
    print("generated_control=" + str(len(control_rows)))
    print("checked_control=" + str(control_unique))
    print("hits_control=" + str(control_hits))
    print("checked_total=" + str(real_unique + control_unique))
    print("hits_total=" + str(real_hits + control_hits))
    if real_hits + control_hits > 0:
        print("HIT")
    return 0


if __name__ == "__main__":
    sys.exit(main())
