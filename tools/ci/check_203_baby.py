"""Seat 203: baby-table builder capped slice + memory/IO pricing.

Synthetic only. Builds one capped slice (16,384 entries, cap 20,000)
of the rectangle-MITM baby table seats 190/196 price for the
interior-36 union search: baby scalars 1 + i0*D + j0 over a synthetic
row step D, generated incrementally (mixed addition of G inside a
row, one precomputed row-jump addition between rows), affine x
recovered by Montgomery batch inversion in streaming blocks, stored
as a 64-bit x-fingerprint -> index map. No real fragment, candidate,
scalar or key is generated, checked against the target, or printed.
Counts and a timing class only. Not run locally by its author; CI is
the judge.

The arithmetic half prices the full 2**24-entry table honestly:
packed formats, hash load factor, fingerprint false collisions,
lookup cache-line traffic, radix-sort traffic, the optimal table
size as a function of the clean-extract count F, and the per-
placement rebuild the rectangle decomposition forces (the baby
contents depend on the placement's interval step D, so one build is
shared across fragments at a fixed placement, not across the eight
placements p = 2..9).
"""
import math
import os
import sys
import time
from array import array

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402  (Jacobian EC machinery only)

CAP = 20000
ROWS = 128
COLS = 128
ENTRIES = ROWS * COLS               # 16,384 <= CAP
D_SYN = 100003                      # synthetic interval step
BLOCK = 2048                        # streaming batch-inversion block
MASK64 = (1 << 64) - 1
LOG2_M36 = 45.113                   # per-fragment measure, seat 190
TABLE_EXP = 24                      # priced table size 2**24
PLACEMENTS = 8                      # p = 2..9, seat 196
checks = 0


def affine_x_y(pt):
    x, y, z = pt
    zi = pow(z, harness.P - 2, harness.P)
    zi2 = zi * zi % harness.P
    return x * zi2 % harness.P, y * zi2 % harness.P * zi % harness.P


def batch_fingerprints(points):
    """64-bit low-x fingerprints via Montgomery batch inversion.

    One modular inversion per block plus ~3 multiplications per
    entry, instead of one inversion per entry. Points are discarded
    by the caller; only fingerprints survive, as in the real builder.
    """
    prefix = []
    acc = 1
    for _x, _y, z in points:
        acc = acc * z % harness.P
        prefix.append(acc)
    inv = pow(prefix[-1], harness.P - 2, harness.P)
    fps = [0] * len(points)
    for t in range(len(points) - 1, -1, -1):
        x, _y, z = points[t]
        zi = inv * (prefix[t - 1] if t else 1) % harness.P
        inv = inv * z % harness.P
        fps[t] = (x * zi % harness.P * zi % harness.P) & MASK64
    return fps


def build_slice():
    """Incremental rectangle baby-table slice, streaming blocks."""
    global checks
    table = {}
    packed_fp = array("Q")
    packed_idx = array("I")
    collisions = 0
    row_jump = harness.jac_mul_g(D_SYN - (COLS - 1))
    pt = harness.jac_mul_g(1)       # scalar 1 + 0*D + 0; no infinity
    block = []
    block_start = 0
    started = time.monotonic()
    for idx in range(ENTRIES):
        if idx:
            if idx % COLS == 0:
                pt = harness.jac_add(pt, row_jump)
            else:
                pt = harness.jac_add_g(pt)
        block.append(pt)
        if len(block) == BLOCK or idx == ENTRIES - 1:
            for off, fp in enumerate(batch_fingerprints(block)):
                entry = block_start + off
                if fp in table:
                    collisions += 1
                else:
                    table[fp] = entry
                packed_fp.append(fp)
                packed_idx.append(entry)
                checks += 1
            block = []
            block_start = idx + 1
    elapsed = time.monotonic() - started
    return table, packed_fp, packed_idx, collisions, elapsed


def lookup_checks(table):
    """Planted synthetic entries recover; negations flag as relation.

    An x-only fingerprint cannot distinguish a point from its
    negation (seat 179): the builder must surface that as a relation
    outcome for full-point resolution, never silently discard it.
    """
    global checks
    planted = (0, 1, COLS - 1, COLS, ENTRIES // 2 - 1, ENTRIES - 1)
    recovered = 0
    for idx in planted:
        scalar = 1 + (idx // COLS) * D_SYN + (idx % COLS)
        ax, _ay = affine_x_y(harness.jac_mul_g(scalar))
        if table.get(ax & MASK64) == idx:
            recovered += 1
        checks += 1
    relation = 0
    for idx in planted[:3]:
        scalar = 1 + (idx // COLS) * D_SYN + (idx % COLS)
        _bx, by = affine_x_y(harness.jac_mul_g(scalar))
        nx, ny = affine_x_y(harness.jac_mul_g(harness.N - scalar))
        if table.get(nx & MASK64) == idx and ny == harness.P - by:
            relation += 1
        checks += 1
    assert recovered == len(planted), "planted slice entries recover"
    assert relation == 3, "negated points flag as relation, not miss"
    print("planted=%d recovered=%d relation_flagged=%d"
          % (len(planted), recovered, relation))


def pricing():
    global checks
    # Packed table size at 2**24 entries: MiB = bytes_per_entry * 16.
    formats = [
        ("fp64_plus_idx32_soa", 12, 192),    # 8 B fingerprint + 4 B idx
        ("fp64_idx32_padded16", 16, 256),    # aligned struct / hash slot
        ("fp128_plus_idx32", 20, 320),
        ("x256_only_no_index", 32, 512),     # seat 196's ~0.5 GB figure
        ("x256_plus_idx32_soa", 36, 576),    # full x with its index
        ("x256_idx32_padded40", 40, 640),
    ]
    for name, bpe, mib in formats:
        assert bpe * (1 << TABLE_EXP) // (1 << 20) == mib, "format MiB"
        checks += 1
        print("format=%s bytes_per_entry=%d table_mib=%d" % (name, bpe, mib))
    # Open-addressing hash at load <= 0.5 needs 2**25 slots.
    hash_mib = 16 * (1 << 25) // (1 << 20)
    assert hash_mib == 512, "hash table MiB at load 0.5"
    checks += 1
    print("hash_slots_exp=25 hash_mib=%d" % hash_mib)
    # Radix sort of the 192 MiB packed form: 4 passes of 16 bits,
    # read + write each pass.
    radix_mib = 4 * 2 * 192
    assert radix_mib == 1536, "radix sort traffic MiB"
    checks += 1
    print("radix_traffic_mib=%d" % radix_mib)
    # Giant side, 8 placements: F * 2**(45.113-24) per placement.
    for f_count in (1, 10, 210, 1000, 20000):
        giant_exp = 24.113 + math.log2(f_count)
        # Expected false fingerprint hits: giant * table / 2**64.
        false_exp = giant_exp + TABLE_EXP - 64
        # One 64 B cache line per random lookup, lower bound, in GiB.
        traffic_gib = 2.0 ** (giant_exp - 24)
        # Table size minimising build + giant at this F.
        optimal_exp = 0.5 * (math.log2(f_count) + LOG2_M36)
        checks += 1
        print("f=%d giant_exp_x1000=%d false_hit_exp_x1000=%d "
              "lookup_traffic_gib=%d optimal_table_exp_x1000=%d"
              % (f_count, round(giant_exp * 1000),
                 round(false_exp * 1000), round(traffic_gib),
                 round(optimal_exp * 1000)))
    assert abs(0.5 * LOG2_M36 - 22.556) < 0.01, "optimal table at F=1"
    assert abs(0.5 * (math.log2(210) + LOG2_M36) - 26.412) < 0.01, \
        "optimal table at F=210"
    # Per-placement rebuild: 8 builds of 2**24 entries = 2**27 baby
    # entries, which dominates the giant side when F is small.
    baby_total_exp = TABLE_EXP + 3
    assert baby_total_exp == 27, "eight placement builds"
    checks += 3
    print("placements=%d baby_entries_total_exp=%d"
          % (PLACEMENTS, baby_total_exp))


def main():
    table, packed_fp, packed_idx, collisions, elapsed = build_slice()
    assert len(packed_fp) == ENTRIES and len(packed_idx) == ENTRIES, \
        "slice entry count"
    assert packed_fp.itemsize == 8 and packed_idx.itemsize == 4, \
        "packed array widths"
    per_entry_us = elapsed * 1e6 / ENTRIES
    # Timing class only: CI hardware is not the owner PC, and the
    # Python slice prices the Python path, not a compiled builder.
    timing_class = int(math.floor(math.log2(per_entry_us))) \
        if per_entry_us > 0 else 0
    # Python dict cost is a lower bound from the table object plus
    # one fingerprint int and one index int per entry.
    dict_bpe = sys.getsizeof(table) // ENTRIES
    approx_bpe = dict_bpe + sys.getsizeof((1 << 63) + 12345) \
        + sys.getsizeof(ENTRIES - 1)
    print("slice_entries=%d distinct_fingerprints=%d collisions=%d "
          "packed_bytes_per_entry=%d timing_class_pow2_us=%d "
          "python_dict_bytes_per_entry_lb=%d "
          "python_table_mib_at_2pow24_lb=%d"
          % (ENTRIES, len(table), collisions,
             packed_fp.itemsize + packed_idx.itemsize, timing_class,
             dict_bpe, approx_bpe * 16))
    lookup_checks(table)
    pricing()
    assert checks <= CAP, "synthetic check cap"
    print("total synthetic_checks=%d cap=%d hits=0" % (checks, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
