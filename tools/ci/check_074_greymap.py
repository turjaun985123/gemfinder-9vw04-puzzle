"""Agent 074: CI grey-map candidate set v1 (agent-066 families A-D).

Implements, exactly as pre-registered in experiments/batch-08/agent-074.md:
  A  next-matching-digit scan (continuous fwd / restart-per-anchor / backward)
  B  per-anchor skip-d-take-next (+(d+1), +(d-1), row-strict +(d+1), char-level)
  C  take-d runs (next d chars / next d pairs / first d chars of row)
  D  bucket reading (all pairs / coloured pairs; ascending / first-appearance)
for the grey O digit sequence and the M/G/N control sequences (same pipeline,
anchors = that letter's pairs), at lengths 20/36/40/51/52.

Stages per generated string:
  1. literal WIF, only if length 51/52 and valid shape (Base58, prefix,
     frame + checksum via tools/verify.py); otherwise
  2. SHA256(passphrase) as scalar (brainwallet lane);
  3. additionally, decimal scalar-from-digits where the string is all digits.

Output discipline: prints ONLY per-family/source counts and hit counts.
Candidate strings, passphrases, scalars and candidate hashes are never
printed. On a hit the run stops, prints the counts so far, and exits 2;
the candidate is reproduced privately from the deterministic generation
order, never from CI output. Hard cap: 20000 deduped scalar checks.

Pure stdlib. Oracle: tools/verify.py (pubkey_compressed / wif_to_priv).
Not run locally by its author (workspace law: CI is the judge).
"""
import hashlib
import os
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from verify import B58, N, TARGET_PUB, pubkey_compressed, wif_to_priv  # noqa: E402

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
LENGTHS = (20, 36, 40, 51, 52)
MAX_CHECKS = 20000
GREY = "10219675314392290314"
SOURCES = ("O", "M", "G", "N")  # grey first, then controls
COLOURED = frozenset("MGNO")


def load_grid():
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), "grid shape"
    pairs = []  # (letter, digit_char) in reading order, 525 pairs
    for row in rows:
        for i in range(0, 50, 2):
            letter, digit = row[i], row[i + 1]
            assert letter.isalpha() and digit.isdigit(), "pair shape"
            pairs.append((letter, digit))
    assert len(pairs) == 525
    return rows, pairs


ROWS, PAIRS = load_grid()
FLAT = "".join(ROWS)  # 1050 chars


def source_data(letter):
    """(digits list[int], anchor pair indices) for a source letter."""
    anchors = [i for i, (ltr, _) in enumerate(PAIRS) if ltr == letter]
    digits = [int(PAIRS[i][1]) for i in anchors]
    assert len(anchors) == 20, letter
    return digits, anchors


def fit(base, length):
    """Truncate to length, tiling (repeating) first if base is shorter."""
    assert base
    reps = (length + len(base) - 1) // len(base)
    return (base * reps)[:length]


# --- Family A: next-matching-digit scan -------------------------------------

def scan(digits, anchors, mode, take, length):
    """mode: cont-fwd | restart-fwd | cont-back. take: letter | pair.

    Digit sequence cycles; scan wraps around the 525 pairs. For pair take,
    ceil(length/2) pairs are taken and the result truncated to length.
    restart-fwd: each pick seeks its digit forward (exclusive, wrapping)
    from that pick's anchor, anchors cycling.
    """
    need = length if take == "letter" else (length + 1) // 2
    out = []
    if mode == "cont-fwd":
        ptr = 0
        for k in range(need):
            d = digits[k % len(digits)]
            for step in range(525):
                idx = (ptr + step) % 525
                if int(PAIRS[idx][1]) == d:
                    break
            else:
                raise AssertionError("digit absent from grid")
            out.append(PAIRS[idx][0] if take == "letter"
                       else PAIRS[idx][0] + PAIRS[idx][1])
            ptr = (idx + 1) % 525
    elif mode == "cont-back":
        ptr = 524
        for k in range(need):
            d = digits[k % len(digits)]
            for step in range(525):
                idx = (ptr - step) % 525
                if int(PAIRS[idx][1]) == d:
                    break
            else:
                raise AssertionError("digit absent from grid")
            out.append(PAIRS[idx][0] if take == "letter"
                       else PAIRS[idx][0] + PAIRS[idx][1])
            ptr = (idx - 1) % 525
    elif mode == "restart-fwd":
        for k in range(need):
            d = digits[k % len(digits)]
            start = anchors[k % len(anchors)]
            for step in range(1, 526):
                idx = (start + step) % 525
                if int(PAIRS[idx][1]) == d:
                    break
            else:
                raise AssertionError("digit absent from grid")
            out.append(PAIRS[idx][0] if take == "letter"
                       else PAIRS[idx][0] + PAIRS[idx][1])
    else:
        raise ValueError(mode)
    return "".join(out)[:length]


def family_a(digits, anchors):
    for mode in ("cont-fwd", "restart-fwd", "cont-back"):
        for take in ("letter", "pair"):
            for length in LENGTHS:
                yield scan(digits, anchors, mode, take, length)


# --- Family B: per-anchor skip-d-take-next ----------------------------------

def family_b(digits, anchors):
    # B1 flat +(d+1), B2 flat +(d-1), B3 row-wise +(d+1) strict (drop if the
    # target leaves the anchor's 25-pair row); take letter / digit / pair.
    # B4 char-level: skip d chars after the anchor digit, take the next char.
    # Base sequences (<=20 picks / 40 chars) are tiled/truncated to length.
    bases = []
    for delta in (1, -1):
        picks = [PAIRS[(a + d + delta) % 525]
                 for a, d in zip(anchors, digits)]
        bases.append("".join(p[0] for p in picks))            # letter
        bases.append("".join(p[1] for p in picks))            # digit
        bases.append("".join(p[0] + p[1] for p in picks))     # pair
    picks = []
    for a, d in zip(anchors, digits):
        col = a % 25
        if col + d + 1 < 25:
            picks.append(PAIRS[a + d + 1])
    assert picks, "row-strict base empty"
    bases.append("".join(p[0] for p in picks))
    bases.append("".join(p[1] for p in picks))
    bases.append("".join(p[0] + p[1] for p in picks))
    bases.append("".join(FLAT[(2 * a + 2 + d) % 1050]
                         for a, d in zip(anchors, digits)))  # char-level
    assert len(bases) == 10
    for base in bases:
        for length in LENGTHS:
            yield fit(base, length)


# --- Family C: take-d runs ---------------------------------------------------

def family_c(digits, anchors):
    # C1 next d chars after the anchor pair; C2 next d pairs after it;
    # C3 first d chars of the anchor's row. Concatenated per anchor in
    # order (d=0 contributes nothing), wrapping flat where applicable,
    # then truncated/tiled to length.
    c1, c2, c3 = [], [], []
    for a, d in zip(anchors, digits):
        start = 2 * a + 2
        c1.append("".join(FLAT[(start + j) % 1050] for j in range(d)))
        c2.append("".join(PAIRS[(a + 1 + j) % 525][0]
                          + PAIRS[(a + 1 + j) % 525][1] for j in range(d)))
        c3.append(ROWS[a // 25][:d])
    for base in ("".join(c1), "".join(c2), "".join(c3)):
        assert base
        for length in LENGTHS:
            yield fit(base, length)


# --- Family D: bucket reading ------------------------------------------------

def family_d(digits, anchors):
    # Pool: all pairs / coloured (M,G,N,O) pairs only. Bucket order:
    # 0-9 ascending / source first-appearance order (unseen digits appended
    # ascending, so the full pool is always covered). Letters only.
    # Note: the ascending variants are source-independent by construction;
    # cross-source duplicates are deduped at check time and counted.
    first_seen = []
    for d in digits:
        if d not in first_seen:
            first_seen.append(d)
    first_seen += [d for d in range(10) if d not in first_seen]
    for pool in ("all", "coloured"):
        members = [p for p in PAIRS
                   if pool == "all" or p[0] in COLOURED]
        for order in (list(range(10)), first_seen):
            base = "".join(p[0] for d in order for p in members
                           if int(p[1]) == d)
            assert len(base) >= max(LENGTHS)
            for length in LENGTHS:
                yield base[:length]


FAMILIES = OrderedDict([
    ("A", family_a),
    ("B", family_b),
    ("C", family_c),
    ("D", family_d),
])


def literal_scalar(s):
    """Scalar if s is a valid-shape WIF (51/52, Base58, prefix, frame,
    checksum), else None."""
    if len(s) == 52 and s[0] not in "KL":
        return None
    if len(s) == 51 and s[0] != "5":
        return None
    if len(s) not in (51, 52) or any(c not in B58 for c in s):
        return None
    try:
        return wif_to_priv(s)
    except ValueError:
        return None


def main():
    grey_digits, _ = source_data("O")
    assert "".join(str(d) for d in grey_digits) == GREY, "grey sequence"

    # Deterministic generation order: family, source (O,M,G,N), variant,
    # length ascending. Strings live in memory only; never printed.
    entries = []  # (family, source, string)
    for fam, gen in FAMILIES.items():
        for src in SOURCES:
            digits, anchors = source_data(src)
            for s in gen(digits, anchors):
                assert len(s) in LENGTHS
                entries.append((fam, src, s))

    stats = OrderedDict()  # (family, source) -> counter dict
    for fam in FAMILIES:
        for src in SOURCES:
            stats[(fam, src)] = dict(generated=0, literal_valid=0, hash=0,
                                     digit_scalar=0, duplicates=0,
                                     invalid_scalar=0, checked=0, hits=0)
    seen_scalars = set()
    truncated = 0
    hit = False

    for pos, (fam, src, s) in enumerate(entries):
        st = stats[(fam, src)]
        st["generated"] += 1
        lanes = []
        lit = literal_scalar(s)
        if lit is not None:
            st["literal_valid"] += 1
            lanes.append(lit)
        else:
            st["hash"] += 1
            lanes.append(int.from_bytes(
                hashlib.sha256(s.encode()).digest(), "big"))
        if s.isdigit():
            st["digit_scalar"] += 1
            lanes.append(int(s))  # decimal scalar-from-digits
        for scalar in lanes:
            if not 1 <= scalar < N:
                st["invalid_scalar"] += 1
                continue
            if scalar in seen_scalars:
                st["duplicates"] += 1
                continue
            if len(seen_scalars) >= MAX_CHECKS:
                truncated += 1
                continue
            seen_scalars.add(scalar)
            st["checked"] += 1
            if pubkey_compressed(scalar) == TARGET_PUB:
                st["hits"] += 1
                hit = True
                break
        if hit:
            truncated += len(entries) - pos - 1
            break

    total = dict(generated=0, literal_valid=0, hash=0, digit_scalar=0,
                 duplicates=0, invalid_scalar=0, checked=0, hits=0)
    for (fam, src), st in stats.items():
        print("family={} source={} generated={} literal_valid={} hash={} "
              "digit_scalar={} duplicates={} invalid_scalar={} checked={} "
              "hits={}".format(fam, src, st["generated"], st["literal_valid"],
                               st["hash"], st["digit_scalar"], st["duplicates"],
                               st["invalid_scalar"], st["checked"], st["hits"]))
        for key in total:
            total[key] += st[key]
    print("total generated={} literal_valid={} hash={} digit_scalar={} "
          "duplicates={} invalid_scalar={} checked={} hits={} "
          "truncated={} cap={}".format(
              total["generated"], total["literal_valid"], total["hash"],
              total["digit_scalar"], total["duplicates"],
              total["invalid_scalar"], total["checked"], total["hits"],
              truncated, MAX_CHECKS))
    return 2 if hit else 0


if __name__ == "__main__":
    sys.exit(main())
