"""Seat 227, batch 23: chunk-as-coordinate on alternate grids +
chunk-as-count to 96 (agent 195, section 1A cell 7).

Pre-registration: experiments/batch-23/agent-227.md. Relation to
prior seats: agent 128 oracle-checked chunk-as-coordinate on the
21x25 pair grid / 21x50 char grid as digit-split (a, b) / (b, a),
divmod(v, 25), divmod(v, 50) and labelled mod rescues. This seat
runs only the alternate-grid forms 128 did not state, plus
chunk-as-count. Explicitly excluded as duplicates, not re-run:
digit-split on the transposed 25x21 pair grid (it maps back to
128's paircol_ba_0 / paircol_ab_0 exactly), 1-based digit-split
(128: gate-fails strict-all for grey, chunk 10 has b=0 and chunk
03 has a=0), chunk offset from its own anchor (128 group C), and
cursor-advance by v / v+1 from index 0 modulo pool (batches 11-12
cursor cube, chunk granularity). No modulus rescue anywhere in
this seat: every coordinate/skip form is strict-all gated, and a
form whose ranges do not close is demoted and counted, never
repaired. The one declared exception is not a rescue: the
match-count wrap lanes state wrap-around scanning as their
semantics up front, beside strict no-wrap lanes that gate-fail
on their own census.

Fixed inputs:
  Digits   20 digits of the source letter's grid pairs, reading
           order. Real source is grey O: 10219675314392290314.
  Chunks   10 two-digit chunks v = 10a + b from consecutive digit
           pairs (real: 10,21,96,75,31,43,92,29,03,14; max 96).
  Grid     21 rows x 50 chars = 525 letter+digit pairs, pair
           column 0..24. Transposed pair grid: 25 rows (trow =
           original paircol) x 21 cols (tcol = original row).

Semantics (22, in generation order; each maps the chunks to
targets, a target being a pair or a single char cell):
  T. Transposed pair grid 25x21, pair targets. (trow, tcol) =
     divmod(flat, 21); original pair (row, paircol) = (tcol, trow):
     t_divmod21            flat = v
     t_divmod21_vminus1    flat = v - 1   (1-based flat)
     t_mirror_524minusv    flat = 524 - v (mirror, column-major)
     t_mirror_525minusv    flat = 525 - v (mirror of 1-based)
     Real ranges close strict (trow <= 4 for the divmod forms,
     <= 24 for the mirrors; tcol <= 20) but the divmod forms are
     confined to paircol 0..4 -- confinement recorded as a
     demotion of prior, not a gate (agent 054's warning).
  C. Char grid 21x50:
     c_colmajor_v          char cell from column-major flat
                           index v: (row, charcol) =
                           (v mod 21, v div 21); char target
     c_colmajor_vminus1    flat index v - 1
     c_colmajor_mirror1049 flat index 1049 - v
     c_colmajor_mirror1050 flat index 1050 - v
     c_coord_ab_pairexpand char cell (a, b), take the whole pair
                           containing it (row a, paircol b div 2);
                           pair target. 128 took the single char
                           at (a, b); pair expansion is the new
                           take, the coordinate is not re-claimed.
     c_coord_ba_pairexpand char cell (b, a), containing pair
  D. Demoted chunk-pair coordinates (5 targets from chunk pairs
     (v0, v1), (v2, v3), ...). Ranges do not close for grey and
     there is no modulus rescue, so these are expected to
     gate-fail for the real source and exist so the census, not
     an assertion, records the demotion; controls run the
     identical pipeline and are checked iff they close:
     d_chunkpair_char            (row, charcol) = (v_even, v_odd)
     d_chunkpair_char_swap       (row, charcol) = (v_odd, v_even)
     d_chunkpair_transposed_pair (trow, tcol) = (v_even, v_odd)
     Grey arithmetic: (96, 75) breaks 21x50, (21, 10) already
     breaks it swapped, (10, 21) breaks tcol <= 20 transposed.
  K. Chunk-as-count, counts to 96, pair pool 525 / char pool 1050:
     k_skipcount_pair_take_vth    cursor from -1, advance v
                                  pairs, take; strict, no wrap.
                                  Grey cumulative sum 414, final
                                  cursor 413 < 525: closes.
     k_skipcount_pair_skip_v_next advance v + 1 (skip v, take
                                  next); final cursor 423: closes.
     k_skipcount_pair_reverse     cursor from 525, retreat v
                                  pairs, take; final 111: closes.
     k_skipcount_char_take_vth    as pair form over 1050 chars,
                                  take the char landed on.
     k_skipcount_char_skip_v_next advance v + 1 chars, take char.
     k_matchcount_b_wrap   scan forward from cursor (wrapping
                           the pool, declared) counting pairs
                           whose digit equals b; take the v-th.
     k_matchcount_a_wrap   same, digit equals a.
     k_matchcount_b_strict same count, no wrap: gate-fail if the
                           pool exhausts before the v-th match.
                           Demoted a priori: v = 96 would need
                           one digit to hold >= 96 of 525 pairs
                           (mean 52.5); census decides, no rescue.
     k_matchcount_a_strict same, digit equals a.
     Match-count at chunk granularity is new: seat 157 counted
     to the d-th match for single digits d; nobody has counted
     to the 96th. Skip-count offsets here (take-v-th from -1,
     reverse) are likewise outside the cursor cube's from-0
     advance-by-v/v+1 forms.

Validity gates: strict-all. If any chunk lands out of range (or a
strict count exhausts its pool), the whole extract is gate-failed:
counted in the census, never oracle-checked, never repaired by
dropping the chunk or taking a modulus. Match-count wrap lanes
are valid by their declared semantics; that validity is no
evidence for them.

Take modes: pair targets give 3 extracts (both chars, letter
only, digit only), char targets 1. Extract lengths 5/10/20 (the
5s are the demoted chunk-pair forms). At most 50 extracts per
source (T 12 + C 10 + D 5 + K 23).

Axes per extract, batches 11-12 canonical for comparability:
transform T1 identity, T2 lowercase, T3 lowercase + 0->o,
T4 O->0 then swapcase; mirror M0 as-is, M1 reversed; encoding
E1 sha256(extract), E2 sha256(mask-frame: first 6 of extract
tiled + '9vw04' + extract tiled/truncated to 20 + '9vw04',
36 chars), E3 sha256(sha256(extract)). Literal-WIF lane gated
on 51/52 chars; extracts are 5/10/20 chars, so it gate-fails on
every transformed string and those counts are reported.

Controls, identical pipeline, counts reported separately, never
merged: control_M / control_G / control_N (that letter's 20
digits chunked the same way) and control_shuffled
(random.Random(20261211).shuffle of the grey digits; no anchor
semantics in this seat, so shuffling breaks chunk order/value
pairing only).

Accounting bound, asserted before any check: 5 sources x 50
extracts x 4 transforms x 2 mirrors x 3 encodings = 6,000 offered
scalar lanes at most, under the hard cap 20,000 (real+controls),
harness-enforced. Gate failures and harness duplicates only
reduce the checked count; the cap is a bug guard, not a target.

CI-only (workspace law: no local runs). Output is counts/hits
only; candidate strings, scalars and keys are never printed.
Exit code is harness.run(...): 0 = exhausted, hits 0; 2 = hit
(bare "HIT" / "RELATION_HIT", reproduced privately from the
deterministic generation order: family real, control_M,
control_G, control_N, control_shuffled; within a family semantics
in the order above, take both/letter/digit or char, transform
T1-T4, mirror M0/M1, literal-WIF gate, then encoding E1-E3).
"""
import os
import random
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..")
GREY_DIGITS = "10219675314392290314"
GREY_CHUNKS = [10, 21, 96, 75, 31, 43, 92, 29, 3, 14]
SHUFFLE_SEED = 20261211
CAP = 20000

ROWS, CHARCOLS, PAIRCOLS, PAIRS_N = 21, 50, 25, 525
CHARS_N = ROWS * CHARCOLS
TRANSFORMS = ("T1", "T2", "T3", "T4")
MIRRORS = ("M0", "M1")
ENCODINGS = ("E1", "E2", "E3")


def load_pairs():
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == ROWS and all(len(r) == CHARCOLS for r in rows), \
        "grid shape"
    pairs = []
    for row in rows:
        for i in range(0, CHARCOLS, 2):
            letter, digit = row[i], row[i + 1]
            assert letter.isalpha() and digit.isdigit(), "pair shape"
            pairs.append((letter, int(digit)))
    assert len(pairs) == PAIRS_N, "pair count"
    return pairs


PAIRS = load_pairs()
FLAT = "".join(letter + str(digit) for letter, digit in PAIRS)
assert len(FLAT) == CHARS_N, "flat length"


def source_digits(letter):
    digits = [d for ltr, d in PAIRS if ltr == letter]
    assert len(digits) == 20, "source size"
    return digits


def chunk_list(digits):
    """10 chunks as (a, b, v) from consecutive digit pairs."""
    assert len(digits) == 20, "digit count"
    return [(digits[i], digits[i + 1],
             10 * digits[i] + digits[i + 1])
            for i in range(0, 20, 2)]


# --- Semantics -----------------------------------------------------
# Each returns a list of targets or None (strict-all gate fail).
# Pair target: ("pair", pair_index). Char target: ("char", flat_idx).

def pair_targets(indices):
    if any(not 0 <= idx < PAIRS_N for idx in indices):
        return None
    return [("pair", idx) for idx in indices]


def char_targets(cells):
    if any(not (0 <= r < ROWS and 0 <= c < CHARCOLS)
           for r, c in cells):
        return None
    return [("char", r * CHARCOLS + c) for r, c in cells]


def transposed_pair_targets(cells):
    """(trow, tcol) on 25x21 -> original pair (row=tcol,
    paircol=trow). Strict: 0 <= trow < 25, 0 <= tcol < 21."""
    if any(not (0 <= tr < PAIRCOLS and 0 <= tc < ROWS)
           for tr, tc in cells):
        return None
    return [("pair", tc * PAIRCOLS + tr) for tr, tc in cells]


def transposed_flat(chunks, flat_of_v):
    cells = []
    for _a, _b, v in chunks:
        flat = flat_of_v(v)
        if not 0 <= flat < PAIRS_N:
            return None
        cells.append(divmod(flat, ROWS))  # (trow, tcol)
    return transposed_pair_targets(cells)


def char_colmajor(chunks, flat_of_v):
    cells = []
    for _a, _b, v in chunks:
        flat = flat_of_v(v)
        if not 0 <= flat < CHARS_N:
            return None
        cells.append((flat % ROWS, flat // ROWS))
    return char_targets(cells)


def skipcount_pair(chunks, step_of_v, start, sign):
    cursor = start
    indices = []
    for _a, _b, v in chunks:
        cursor += sign * step_of_v(v)
        if not 0 <= cursor < PAIRS_N:
            return None
        indices.append(cursor)
    return pair_targets(indices)


def skipcount_char(chunks, step_of_v):
    cursor = -1
    cells = []
    for _a, _b, v in chunks:
        cursor += step_of_v(v)
        if not 0 <= cursor < CHARS_N:
            return None
        cells.append(divmod(cursor, CHARCOLS))
    return char_targets(cells)


def matchcount(chunks, digit_slot, wrap):
    """Take the v-th pair whose digit equals the chunk's a (slot 0)
    or b (slot 1), scanning forward from just past the previous
    take. Strict form gate-fails if the pool exhausts; wrap form
    wraps the pool as declared semantics. Bounded scan: a digit
    absent from the pool gate-fails instead of looping."""
    cursor = -1
    indices = []
    for chunk in chunks:
        target_digit = chunk[digit_slot]
        need = chunk[2]
        if need == 0:
            return None  # counting to the 0th match is undefined
        seen = 0
        steps = 0
        while seen < need:
            cursor += 1
            steps += 1
            if cursor >= PAIRS_N:
                if not wrap:
                    return None
                cursor = 0
            if steps > need * PAIRS_N + PAIRS_N:
                return None  # target digit absent from pool
            if PAIRS[cursor][1] == target_digit:
                seen += 1
        indices.append(cursor)
    return pair_targets(indices)


def semantics_list():
    """Ordered (name, group, take_count, fn(chunks))."""
    sems = []

    def add(name, group, take_count, fn):
        sems.append((name, group, take_count, fn))

    # T. Transposed pair grid 25x21.
    add("t_divmod21", "T", 3,
        lambda ch: transposed_flat(ch, lambda v: v))
    add("t_divmod21_vminus1", "T", 3,
        lambda ch: transposed_flat(ch, lambda v: v - 1))
    add("t_mirror_524minusv", "T", 3,
        lambda ch: transposed_flat(ch, lambda v: 524 - v))
    add("t_mirror_525minusv", "T", 3,
        lambda ch: transposed_flat(ch, lambda v: 525 - v))

    # C. Char grid 21x50.
    add("c_colmajor_v", "C", 1,
        lambda ch: char_colmajor(ch, lambda v: v))
    add("c_colmajor_vminus1", "C", 1,
        lambda ch: char_colmajor(ch, lambda v: v - 1))
    add("c_colmajor_mirror1049", "C", 1,
        lambda ch: char_colmajor(ch, lambda v: 1049 - v))
    add("c_colmajor_mirror1050", "C", 1,
        lambda ch: char_colmajor(ch, lambda v: 1050 - v))
    add("c_coord_ab_pairexpand", "C", 3,
        lambda ch: pair_targets(
            [a * PAIRCOLS + b // 2 for a, b, _v in ch]))
    add("c_coord_ba_pairexpand", "C", 3,
        lambda ch: pair_targets(
            [b * PAIRCOLS + a // 2 for a, b, _v in ch]))

    # D. Demoted chunk-pair coordinates: strict, no modulus rescue.
    add("d_chunkpair_char", "D", 1,
        lambda ch: char_targets(
            [(ch[i][2], ch[i + 1][2]) for i in range(0, 10, 2)]))
    add("d_chunkpair_char_swap", "D", 1,
        lambda ch: char_targets(
            [(ch[i + 1][2], ch[i][2]) for i in range(0, 10, 2)]))
    add("d_chunkpair_transposed_pair", "D", 3,
        lambda ch: transposed_pair_targets(
            [(ch[i][2], ch[i + 1][2]) for i in range(0, 10, 2)]))

    # K. Chunk-as-count to 96.
    add("k_skipcount_pair_take_vth", "K", 3,
        lambda ch: skipcount_pair(ch, lambda v: v, -1, 1))
    add("k_skipcount_pair_skip_v_next", "K", 3,
        lambda ch: skipcount_pair(ch, lambda v: v + 1, -1, 1))
    add("k_skipcount_pair_reverse", "K", 3,
        lambda ch: skipcount_pair(ch, lambda v: v, PAIRS_N, -1))
    add("k_skipcount_char_take_vth", "K", 1,
        lambda ch: skipcount_char(ch, lambda v: v))
    add("k_skipcount_char_skip_v_next", "K", 1,
        lambda ch: skipcount_char(ch, lambda v: v + 1))
    add("k_matchcount_b_wrap", "K", 3,
        lambda ch: matchcount(ch, 1, True))
    add("k_matchcount_a_wrap", "K", 3,
        lambda ch: matchcount(ch, 0, True))
    add("k_matchcount_b_strict", "K", 3,
        lambda ch: matchcount(ch, 1, False))
    add("k_matchcount_a_strict", "K", 3,
        lambda ch: matchcount(ch, 0, False))

    assert len(sems) == 22, "semantics count"
    assert sum(t for _n, _g, t, _f in sems) == 50, "extract bound"
    return sems


SEMANTICS = semantics_list()


def extracts_for(targets):
    """Extract strings for one semantics result, in take order."""
    if targets[0][0] == "char":
        assert all(t[0] == "char" for t in targets), "target kind"
        return ["".join(FLAT[idx] for _k, idx in targets)]
    assert all(t[0] == "pair" for t in targets), "target kind"
    both = "".join(PAIRS[idx][0] + str(PAIRS[idx][1])
                   for _k, idx in targets)
    letter = "".join(PAIRS[idx][0] for _k, idx in targets)
    digit = "".join(str(PAIRS[idx][1]) for _k, idx in targets)
    return [both, letter, digit]


def transform(s, name):
    if name == "T1":
        return s
    if name == "T2":
        return s.lower()
    if name == "T3":
        return s.lower().replace("0", "o")
    if name == "T4":
        return s.replace("O", "0").swapcase()
    raise ValueError("unknown transform")  # name is ours, safe


def tile_to(s, length):
    reps = (length + len(s) - 1) // len(s)
    return (s * reps)[:length]


def mask_frame(extract):
    """36 chars: head6 + '9vw04' + middle20 + '9vw04'."""
    frame = tile_to(extract, 6) + "9vw04" + tile_to(extract, 20) \
        + "9vw04"
    assert len(frame) == 36, "mask frame length"
    return frame


def check_encoding(h, family, extract, encoding):
    if encoding == "E1":
        h.check_string(extract, family, lanes=("sha256",))
    elif encoding == "E2":
        h.check_string(mask_frame(extract), family, lanes=("sha256",))
    elif encoding == "E3":
        h.check_string(extract, family, lanes=("sha256d",))
    else:
        raise ValueError("unknown encoding")  # name is ours, safe


def family_runner(digits):
    """Callable(harness, family) running all 22 semantics."""
    chunks = chunk_list(digits)

    def run(h, family):
        sem_valid = {"T": 0, "C": 0, "D": 0, "K": 0}
        sem_failed = {"T": 0, "C": 0, "D": 0, "K": 0}
        extracts_valid = 0
        extracts_gate_failed = 0
        literal_gate_failed = 0
        offered = 0
        for _name, group, take_count, fn in SEMANTICS:
            targets = fn(chunks)
            if targets is None:
                sem_failed[group] += 1
                extracts_gate_failed += take_count
                continue
            assert len(targets) in (5, 10), "target count"
            sem_valid[group] += 1
            extracts = extracts_for(targets)
            assert len(extracts) == take_count, "take count"
            for extracted in extracts:
                assert len(extracted) in (5, 10, 20), "extract length"
                extracts_valid += 1
                for tname in TRANSFORMS:
                    shaped = transform(extracted, tname)
                    for mirror in MIRRORS:
                        extract = shaped if mirror == "M0" \
                            else shaped[::-1]
                        # Literal-WIF lane, gated on 51/52 chars.
                        if len(extract) in (51, 52):
                            h.check_string(extract, family,
                                           lanes=("wif",))
                        else:
                            literal_gate_failed += 1
                        for encoding in ENCODINGS:
                            offered += 1
                            check_encoding(h, family, extract,
                                           encoding)
        assert extracts_valid + extracts_gate_failed == 50, \
            "extract accounting"
        assert offered == extracts_valid * 4 * 2 * 3, \
            "offered accounting"
        print("family={} semantics_valid_T={} semantics_valid_C={} "
              "semantics_valid_D={} semantics_valid_K={} "
              "semantics_gate_failed_T={} semantics_gate_failed_C={} "
              "semantics_gate_failed_D={} semantics_gate_failed_K={} "
              "extracts_valid={} extracts_gate_failed={} "
              "literal_gate_failed={} offered={}".format(
                  family, sem_valid["T"], sem_valid["C"],
                  sem_valid["D"], sem_valid["K"], sem_failed["T"],
                  sem_failed["C"], sem_failed["D"], sem_failed["K"],
                  extracts_valid, extracts_gate_failed,
                  literal_gate_failed, offered))

    return run


def main():
    grey_digits = source_digits("O")
    assert "".join(str(d) for d in grey_digits) == GREY_DIGITS, \
        "grey digits"
    assert [v for _a, _b, v in chunk_list(grey_digits)] \
        == GREY_CHUNKS, "grey chunks"

    shuffled = list(grey_digits)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey_digits), \
        "shuffled is a permutation"

    sources = OrderedDict([
        ("real", grey_digits),
        ("control_M", source_digits("M")),
        ("control_G", source_digits("G")),
        ("control_N", source_digits("N")),
        ("control_shuffled", shuffled),
    ])
    # Pre-registered accounting bound, before any oracle check.
    assert len(sources) * 50 * 4 * 2 * 3 == 6000 < CAP, "cap bound"

    runners = {name: family_runner(digits)
               for name, digits in sources.items()}
    # harness.run passes only the harness to each callable; bind the
    # family name per source, preserving insertion (generation) order.
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            runners[name], name))
        for name in sources)

    return harness.Harness(cap=CAP).run(families)


if __name__ == "__main__":
    sys.exit(main())
