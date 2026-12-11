"""Agent 077: colour-sequence maps, joint CI set. Counts/hits only.

M/G/N/O digit sequences as maps into each other and into the grid,
80-digit combined forms, sort orders, then hash/scalar stages checked
against the published pubkey. One shuffled-digit control replicate runs
the identical pipeline. Never prints a candidate string or scalar.

Cap: 10,000 scalar checks per side (real / control), 20,000 total.
Pre-dedup bound: 764 strings/side x <=12 scalar stages = 9,168/side,
so the cap is a guard, not an expected truncation.
"""
import hashlib
import itertools
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import verify as oracle  # noqa: E402

ORDER = oracle.N
FIELD = oracle.P
TARGET = oracle.TARGET_PUB
COLOURS = ["M", "G", "N", "O"]  # blue, blue, lavender, grey
KNOWN = {
    "M": "68731067807659145623",
    "G": "83243758425942567565",
    "N": "89348895941534286895",
    "O": "10219675314392290314",
}
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
CAP_PER_SIDE = 10000

# Sort orders: (key digit, occurrence index) variants.
SORT_KEYS = [
    lambda d, i: (d, i),    # stable ascending
    lambda d, i: (-d, i),   # stable descending
    lambda d, i: (d, -i),   # ascending, reverse ties
    lambda d, i: (-d, -i),  # descending, reverse ties
]


def load_grid():
    rows = [line.strip() for line in
            (ROOT / "data" / "grid.txt").read_text().splitlines()
            if line.strip()]
    assert rows and all(len(row) == 50 for row in rows)
    flat = []  # (letter, digit, row, pair_col) in reading order
    for r, row in enumerate(rows):
        for pc in range(25):
            letter, digit = row[2 * pc], row[2 * pc + 1]
            assert letter.isalpha() and digit.isdigit()
            flat.append((letter, digit, r, pc))
    seqs, anchors = {}, {}
    for colour in COLOURS:
        hits = [entry for entry in flat if entry[0] == colour]
        seqs[colour] = "".join(entry[1] for entry in hits)
        anchors[colour] = [(entry[2], entry[3], flat.index(entry))
                           for entry in hits]
    assert seqs == KNOWN
    assert len(CYCLE) == 26 and len(set(CYCLE)) == 26
    return rows, flat, seqs, anchors


def sorted_by(keys, target, spec):
    order = sorted(range(len(target)),
                   key=lambda i: spec(int(keys[i]), i))
    return "".join(target[i] for i in order)


def grid_variant(rows, flat, anchors, seq, variant):
    out = []
    for (r, pc, flat_idx), ch in zip(anchors, seq):
        d = int(ch)
        if variant == "row_l0":
            out.append(rows[r][d])
        elif variant == "row_r0":
            out.append(rows[r][49 - d])
        elif variant == "offset_plus_letter":
            out.append(flat[(flat_idx + d) % len(flat)][0])
        elif variant == "offset_minus_letter":
            out.append(flat[(flat_idx - d) % len(flat)][0])
        elif variant == "offset_plus_digit":
            out.append(flat[(flat_idx + d) % len(flat)][1])
        elif variant == "offset_minus_digit":
            out.append(flat[(flat_idx - d) % len(flat)][1])
        elif variant == "offset_plus_pair":
            entry = flat[(flat_idx + d) % len(flat)]
            out.append(entry[0] + entry[1])
        elif variant == "offset_minus_pair":
            entry = flat[(flat_idx - d) % len(flat)]
            out.append(entry[0] + entry[1])
        elif variant == "cycle_d":
            out.append(CYCLE[d])
        elif variant == "cycle_dminus1":
            out.append(CYCLE[d - 1])
        elif variant == "col_down_letter":
            out.append(rows[(r + d) % len(rows)][2 * pc])
        elif variant == "col_up_letter":
            out.append(rows[(r - d) % len(rows)][2 * pc])
        elif variant == "row_shift_plus":
            out.append(rows[r][(2 * pc + d) % 50])
        elif variant == "row_shift_minus":
            out.append(rows[r][(2 * pc - d) % 50])
        else:
            raise ValueError(variant)
    return "".join(out)


GRID_VARIANTS = [
    "row_l0", "row_r0",
    "offset_plus_letter", "offset_minus_letter",
    "offset_plus_digit", "offset_minus_digit",
    "offset_plus_pair", "offset_minus_pair",
    "cycle_d", "cycle_dminus1",
    "col_down_letter", "col_up_letter",
    "row_shift_plus", "row_shift_minus",
]


def generate(rows, flat, seqs, anchors):
    """All base strings for one side; returns (strings, family_counts)."""
    strings, counts = [], {}

    def add(family, s):
        strings.append(s)
        counts[family] = counts.get(family, 0) + 1

    # F1 raw singles, ordered concatenations, occurrence interleaves.
    for colour in COLOURS:
        add("f1_raw", seqs[colour])
    for size in (2, 3, 4):
        for order in itertools.permutations(COLOURS, size):
            add("f1_concat", "".join(seqs[c] for c in order))
            add("f1_interleave", "".join(
                seqs[c][i] for i in range(20) for c in order))

    # F2 selector sequence indexes into target sequence (16 pairs).
    for sel in COLOURS:
        s = seqs[sel]
        pairs = [int(s[i:i + 2]) for i in range(0, 20, 2)]
        for tgt in COLOURS:
            t = seqs[tgt]
            add("f2_index", "".join(t[int(ch)] for ch in s))
            add("f2_index", "".join(t[(int(ch) - 1) % 20] for ch in s))
            add("f2_index", "".join(t[19 - int(ch)] for ch in s))
            add("f2_index", "".join(t[v % 20] for v in pairs))
            running, acc = 0, []
            for ch in s:
                running = (running + int(ch)) % 20
                acc.append(t[running])
            add("f2_index", "".join(acc))
            add("f2_index", "".join(
                t[(i + int(ch)) % 20] for i, ch in enumerate(s)))

    # F3 selector sort orders applied to target sequence (16 x 4).
    for sel in COLOURS:
        for tgt in COLOURS:
            for spec in SORT_KEYS:
                add("f3_sort", sorted_by(seqs[sel], seqs[tgt], spec))

    # F4 digit selects which colour supplies the next digit.
    for sel in COLOURS:
        s = seqs[sel]
        others = [c for c in COLOURS if c != sel]
        for order in itertools.permutations(others):
            add("f4_colour_select", "".join(
                seqs[order[int(ch) % 3]][i] for i, ch in enumerate(s)))
            pointers = {c: 0 for c in COLOURS}
            acc = []
            for ch in s:
                chosen = order[int(ch) % 3]
                acc.append(seqs[chosen][pointers[chosen] % 20])
                pointers[chosen] += 1
            add("f4_colour_select", "".join(acc))
        for order in itertools.permutations(COLOURS):
            add("f4_colour_select", "".join(
                seqs[order[int(ch) % 4]][i] for i, ch in enumerate(s)))

    # F5 each colour's digits as a map into the grid (4 x 14).
    per_colour_grid = {}
    for colour in COLOURS:
        per_colour_grid[colour] = {}
        for variant in GRID_VARIANTS:
            out = grid_variant(rows, flat, anchors[colour],
                               seqs[colour], variant)
            per_colour_grid[colour][variant] = out
            add("f5_grid", out)

    # F6 80-digit combined forms as self-maps (48 forms x 4),
    # tiled single-colour sort keys (4 x 4 x 2), combined grid
    # outputs concatenated / interleaved (14 x 2).
    forms = []
    for order in itertools.permutations(COLOURS):
        forms.append("".join(seqs[c] for c in order))
        forms.append("".join(seqs[c][i] for i in range(20) for c in order))
    for form in forms:
        add("f6_combined", "".join(form[int(ch)] for ch in form))
        add("f6_combined", "".join(
            form[int(form[i:i + 2]) % 80] for i in range(0, 80, 2)))
        add("f6_combined", sorted_by(form, form, SORT_KEYS[0]))
        add("f6_combined", sorted_by(form, form, SORT_KEYS[1]))
    canonical = ["".join(seqs[c] for c in COLOURS),
                 "".join(seqs[c][i] for i in range(20) for c in COLOURS)]
    for colour in COLOURS:
        for spec in SORT_KEYS:
            for form in canonical:
                add("f6_combined", sorted_by(seqs[colour] * 4, form, spec))
    for variant in GRID_VARIANTS:
        outs = [per_colour_grid[c][variant] for c in COLOURS]
        add("f6_combined", "".join(outs))
        add("f6_combined", "".join(
            outs[k][i] for i in range(len(outs[0])) for k in range(4)))

    # F7 the 80 special pairs themselves, sorted.
    special = sorted(
        (flat_idx, colour, seqs[colour][i])
        for colour in COLOURS
        for i, (_, _, flat_idx) in enumerate(anchors[colour]))
    for spec in SORT_KEYS:
        order = sorted(range(80),
                       key=lambda i: spec(int(special[i][2]), i))
        picked = [special[i] for i in order]
        add("f7_special_sort", "".join(entry[1] for entry in picked))
        add("f7_special_sort", "".join(entry[2] for entry in picked))
        add("f7_special_sort",
            "".join(entry[1] + entry[2] for entry in picked))
    for start in range(4):
        rotation = COLOURS[start:] + COLOURS[:start]
        rank = {c: i for i, c in enumerate(rotation)}
        for sign in (1, -1):
            picked = sorted(
                special,
                key=lambda e: (rank[e[1]], sign * int(e[2]), e[0]))
            add("f7_special_sort", "".join(entry[1] for entry in picked))
            add("f7_special_sort", "".join(entry[2] for entry in picked))

    return strings, counts


def sha_int(data):
    return int.from_bytes(hashlib.sha256(data).digest(), "big") % ORDER


def scalars_for(s):
    """Hash/scalar stages; yields scalars in [1, ORDER)."""
    raw = s.encode()
    digits = "".join(ch for ch in s if ch.isdigit())
    values = [
        sha_int(raw),
        int.from_bytes(
            hashlib.sha256(hashlib.sha256(raw).digest()).digest(),
            "big") % ORDER,
        sha_int(s[::-1].encode()),
        sha_int(s.lower().encode()),
        sha_int(("9vw04" + s).encode()),
        sha_int((s + "9vw04").encode()),
        int.from_bytes(raw, "big") % ORDER,
    ]
    if digits:
        values.append(int(digits) % ORDER)
        values.append(int(digits[::-1]) % ORDER)
        values.append(sha_int(digits.encode()))
    if len(s) >= 64 and all(ch in "0123456789abcdefABCDEF" for ch in s):
        values.append(int(s[:64], 16) % ORDER)
        values.append(int(s[-64:], 16) % ORDER)
    return [v for v in values if 1 <= v < ORDER]


# Fast Jacobian EC, self-tested against tools/verify.py before use.
def jac_double(pt):
    if pt is None or pt[1] == 0:
        return None
    x, y, z = pt
    s = 4 * x * y * y % FIELD
    m = 3 * x * x % FIELD
    x3 = (m * m - 2 * s) % FIELD
    y3 = (m * (s - x3) - 8 * y ** 4) % FIELD
    return (x3, y3, 2 * y * z % FIELD)


def jac_add(p, q):
    if p is None:
        return q
    if q is None:
        return p
    x1, y1, z1 = p
    x2, y2, z2 = q
    z1z1, z2z2 = z1 * z1 % FIELD, z2 * z2 % FIELD
    u1, u2 = x1 * z2z2 % FIELD, x2 * z1z1 % FIELD
    s1 = y1 * z2 % FIELD * z2z2 % FIELD
    s2 = y2 * z1 % FIELD * z1z1 % FIELD
    h = (u2 - u1) % FIELD
    if h == 0:
        return jac_double(p) if s1 == s2 else None
    i = (2 * h) ** 2 % FIELD
    j = h * i % FIELD
    r = 2 * (s2 - s1) % FIELD
    v = u1 * i % FIELD
    x3 = (r * r - j - 2 * v) % FIELD
    y3 = (r * (v - x3) - 2 * s1 * j) % FIELD
    z3 = ((z1 + z2) ** 2 - z1z1 - z2z2) % FIELD * h % FIELD
    return (x3, y3, z3)


def pubkey_fast(priv):
    result, addend, k = None, (oracle.G[0], oracle.G[1], 1), priv
    while k:
        if k & 1:
            result = jac_add(result, addend)
        addend = jac_double(addend)
        k >>= 1
    x, y, z = result
    zinv = pow(z, FIELD - 2, FIELD)
    ax = x * zinv * zinv % FIELD
    ay = y * zinv ** 3 % FIELD
    return ("03" if ay & 1 else "02") + format(ax, "064x")


def check_side(strings):
    unique = list(dict.fromkeys(strings))
    seen, checked, hits, truncated = set(), 0, 0, 0
    for s in unique:
        for scalar in scalars_for(s):
            if scalar in seen:
                continue
            if checked >= CAP_PER_SIDE:
                truncated += 1
                continue
            seen.add(scalar)
            checked += 1
            if pubkey_fast(scalar) == TARGET:
                hits += 1  # count only; never print the candidate
    return len(unique), checked, hits, truncated


def main():
    for probe in (1, 2, 12345):
        assert pubkey_fast(probe) == oracle.pubkey_compressed(probe)
    rows, flat, seqs, anchors = load_grid()

    real_strings, real_counts = generate(rows, flat, seqs, anchors)
    rng = random.Random(77077)
    shuffled = {}
    for colour in COLOURS:
        digits = list(seqs[colour])
        rng.shuffle(digits)
        shuffled[colour] = "".join(digits)
    control_strings, control_counts = generate(
        rows, flat, shuffled, anchors)

    for name in sorted(real_counts):
        print(f"real_family_{name}={real_counts[name]}")
    for name in sorted(control_counts):
        print(f"control_family_{name}={control_counts[name]}")
    total_checked = 0
    for label, strings in (("real", real_strings),
                           ("control", control_strings)):
        unique, checked, hits, truncated = check_side(strings)
        total_checked += checked
        print(f"{label}_strings_generated={len(strings)}")
        print(f"{label}_strings_unique={unique}")
        print(f"{label}_checked={checked}")
        print(f"{label}_hits={hits}")
        print(f"{label}_truncated={truncated}")
    print(f"total_checked={total_checked}")
    print(f"cap_total={2 * CAP_PER_SIDE}")


if __name__ == "__main__":
    main()
