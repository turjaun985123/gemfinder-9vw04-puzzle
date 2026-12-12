#!/usr/bin/env python3
"""Seat 252, batch 26: skip-cipher-native construction simulation.

Question: if the author had DESIGNED the grid so that a fixed-interval
skip extraction yields the WIF (puzzle-first, skip-cipher native, per
the 2026-03-01 hint), what fingerprint and seams would the artefact
carry, and does the real grid carry them?

Operationalisations (fixed before any run; natural encodings only --
an arbitrary injective encoding can hide any seam and earns no credit,
agent-250 fit/transfer rule):
  literal_N19/N20/N21  every Nth CHARACTER of the 1050-char grid is a
      WIF character verbatim. Compatibility counts only: a grid cell
      is an uppercase letter or a digit, alternating, letters on the
      fixed 26-cycle; a WIF char is Base58 (lowercase present, no
      0/I/O). No grid is built because, in general, none can be.
  digitpair5_iid / digitpair5_laglook
      every 5th DIGIT, consecutive extracted digits paired as the
      two decimal digits (00-57) of each WIF char's Base58 index.
      104 key digits of 525, spaced 5 apart. Filler iid, or lag-1..3
      rejection with lookahead to a key digit within 3 (spacing 5
      means no key-key lag-1..3 pair exists, so lag123_zero is
      achievable by construction in the laglook variant).
  pairAF10_iid / pairAF10_laglook
      every 10th PAIR encodes one WIF char: letter = A + index//10
      (so A-F only), digit = index % 10. Other letters stay on the
      fixed cycle. 52 key digits spaced 10 apart.
  control_iid / control_lag
      no key at all: cycle letters + iid digits, or cycle letters +
      forward lag-1..3 rejection digits. The shuffled/no-seam null.

Seams (the design predictions, not fit metrics):
  digitpair: at the true step-5 offset every extracted pair is
      <= 57, i.e. invalid_pair_count = 0. An observer who does not
      know the offset scans offsets 0..9 (step 5) and, secondarily,
      steps 1..4; native predicts scan_min_invalid = 0, controls
      predict ~52*0.42 = 21.8 invalid per offset, scan min in the
      mid-teens. Reversed-pair encoding (units first) is scanned
      secondarily on the real grid.
  pairAF: extracted letters are all in A-F (outside_AF = 0 at the
      true offset) and break the fixed letter cycle at ~50 of 52
      extracted positions. The real cycle is exact everywhere.
  literal: extracted string has ~22 lowercase chars, ~29.6/52 chars
      in the grid alphabet A-Z0-9, ~14.8/52 type matches (letter
      slot vs digit slot), <1 exact cycle-letter match. The real
      grid has 0 lowercase by construction.

Controls: (a) shuffled extraction on simulated native grids --
digits permuted, then the same step-5 scan (seam must vanish if it
is position-specific, not a marginal artefact), plus a random
104-position extraction paired in sampled order; (b) shuffled real
grid -- real digits permuted (marginals preserved), same full
steps-1..5 scan as the real grid, giving the null distribution of
scan_min_invalid under no positional seam, multiplicity included.

Fingerprint bands identical to seat 241 (transfer metrics here: no
variant was designed or fitted to them except laglook's lag ban,
which is labelled fit for that one band): lag123_zero, asym_band
(plus1<=12, 18<=minus1<=38, plus1/(plus1+minus1)<=0.25),
share34_band (>=0.57), p_band (p_distinct<=5), balanced_band
(balanced_rows>=12), and their joint rate.

Pre-registered reading (agent-252.md): digitpair seam PRESENT only
if real scan_min_invalid (steps 1..5, plain) <= 2; ABSENT if >= 8
and inside the shuffled-real null range; 3..7 inconclusive.
This script never decodes a real extraction and never checks any
candidate: counts/statistics only, synthetic WIFs never printed.
Cap: 9 variants x 1600 + 1600 shuffled-native + 500 shuffled-real
= 16,500 constructions <= 20,000, asserted. Oracle checks 0, hits 0
by design. Stdlib only, deterministic seeds. Not run locally.

Usage (CI): python tools/ci/check_252_puz.py [path/to/grid.txt]
"""
import hashlib
import random
import statistics
import sys
from pathlib import Path

CAP = 20000
REPS = 1600
SHUFFLED_REAL = 500
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
P_PHASE = CYCLE.index("P")
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
VARIANTS = ("literal_N19", "literal_N20", "literal_N21",
            "digitpair5_iid", "digitpair5_laglook",
            "pairAF10_iid", "pairAF10_laglook",
            "control_iid", "control_lag")
assert REPS * len(VARIANTS) + REPS + SHUFFLED_REAL <= CAP, "cap exceeded"

# Real anchors (seat 241 definitions); assertion failure voids the run.
REAL = {"lag_eq": (0, 0, 0), "plus1": 6, "minus1": 28,
        "share34": 328, "p_distinct": 5, "balanced_rows": 15}


def load_grid(path):
    rows = [ln.strip() for ln in Path(path).read_text().splitlines()
            if ln.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), "grid shape"
    letters, digits = [], []
    for row in rows:
        for i, ch in enumerate(row):
            if i % 2 == 0:
                assert ch.isalpha() and ch.isupper(), "letter cell"
                letters.append(ch)
            else:
                assert ch.isdigit(), "digit cell"
                digits.append(int(ch))
    assert len(letters) == len(digits) == 525, "pair count"
    assert all(letters[i] == CYCLE[i % 26] for i in range(525)), "cycle"
    return letters, digits


def fingerprint(digits):
    lag = tuple(sum(1 for i in range(525 - k)
                    if digits[i] == digits[i + k]) for k in (1, 2, 3))
    diffs = [(digits[i + 1] - digits[i]) % 10 for i in range(524)]
    plus1 = diffs.count(1)
    minus1 = diffs.count(9)
    share34 = sum(1 for d in diffs if d in (3, 4, 6, 7))
    p_distinct = len({digits[i] for i in range(525) if i % 26 == P_PHASE})
    balanced = 0
    for r in range(21):
        row = digits[r * 25:(r + 1) * 25]
        if all(2 <= row.count(d) <= 3 for d in range(10)):
            balanced += 1
    bands = {
        "lag123_zero": lag == (0, 0, 0),
        "asym_band": (plus1 <= 12 and 18 <= minus1 <= 38
                      and plus1 / max(1, plus1 + minus1) <= 0.25),
        "share34_band": share34 / 524 >= 0.57,
        "p_band": p_distinct <= 5,
        "balanced_band": balanced >= 12,
    }
    bands["joint_all5"] = all(bands.values())
    return {"lag_eq": lag, "plus1": plus1, "minus1": minus1,
            "share34": share34, "p_distinct": p_distinct,
            "balanced_rows": balanced, "bands": bands}


def synthetic_wif_indices(rng):
    """Base58 indices of a random compressed WIF (52 ints, never printed)."""
    secret = bytes(rng.getrandbits(8) for _ in range(32))
    payload = b"\x80" + secret + b"\x01"
    check = hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4]
    n = int.from_bytes(payload + check, "big")
    chars = []
    while n:
        n, r = divmod(n, 58)
        chars.append(r)
    chars.reverse()
    assert len(chars) == 52, "compressed WIF length"
    return chars


def fill_digits(rng, key, mode):
    """525 digits; key = {position: digit} forced, never overwritten."""
    digits = [None] * 525
    if mode == "iid":
        for i in range(525):
            digits[i] = key[i] if i in key else rng.randrange(10)
    else:  # laglook: avoid previous 3 and any key digit within 3 ahead
        for i in range(525):
            if i in key:
                digits[i] = key[i]
                continue
            banned = {digits[j] for j in range(max(0, i - 3), i)}
            banned |= {key[j] for j in range(i + 1, min(525, i + 4))
                       if j in key}
            allowed = [d for d in range(10) if d not in banned]
            digits[i] = rng.choice(allowed)
    return digits


def invalid_pairs(seq, reversed_pair=False):
    """Pairs (seq[0],seq[1]), (seq[2],seq[3]), ... decoding > 57."""
    bad = 0
    for k in range(0, len(seq) - 1, 2):
        a, b = seq[k], seq[k + 1]
        if (10 * b + a if reversed_pair else 10 * a + b) > 57:
            bad += 1
    return bad


def scan_min_invalid(digits, steps, reversed_pair=False):
    """Min invalid-pair count over step/offset, first 104 extracted."""
    best = None
    for step in steps:
        max_off = 524 - 103 * step
        for off in range(max_off + 1):
            seq = digits[off:off + 103 * step + 1:step]
            assert len(seq) == 104, "extraction length"
            bad = invalid_pairs(seq, reversed_pair)
            if best is None or bad < best:
                best = bad
    return best


def scan_min_outside_af(letters):
    """Min extracted letters outside A-F, step-10 pairs, offsets 0..14."""
    best = None
    for off in range(15):
        seq = letters[off:off + 511:10][:52]
        assert len(seq) == 52, "pair extraction length"
        outside = sum(1 for ch in seq if ch not in "ABCDEF")
        if best is None or outside < best:
            best = outside
    return best


def mean(xs):
    return round(statistics.fmean(xs), 3)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else str(
        Path(__file__).resolve().parent.parent.parent
        / "data" / "grid.txt")
    letters, digits = load_grid(path)
    real_fp = fingerprint(digits)
    for k, v in REAL.items():
        assert real_fp[k] == v, f"real anchor {k}: {real_fp[k]} != {v}"
    print(f"real plus1={real_fp['plus1']} minus1={real_fp['minus1']} "
          f"share34={real_fp['share34']} p_distinct={real_fp['p_distinct']} "
          f"balanced_rows={real_fp['balanced_rows']} lag_eq=0,0,0 "
          f"lowercase=0 cycle_breaks=0")
    real_scan5 = scan_min_invalid(digits, (5,))
    real_scan15 = scan_min_invalid(digits, (1, 2, 3, 4, 5))
    real_scan15_rev = scan_min_invalid(digits, (1, 2, 3, 4, 5),
                                       reversed_pair=True)
    real_outside_af = scan_min_outside_af(letters)
    print(f"real scan_min_invalid_step5={real_scan5} "
          f"scan_min_invalid_steps1_5={real_scan15} "
          f"scan_min_invalid_steps1_5_reversed={real_scan15_rev} "
          f"scan_min_outside_AF_step10={real_outside_af}")

    # Shuffled-real null: same full scan, marginals preserved.
    rng = random.Random(252000)
    null15, null15_rev = [], []
    for _ in range(SHUFFLED_REAL):
        perm = digits[:]
        rng.shuffle(perm)
        null15.append(scan_min_invalid(perm, (1, 2, 3, 4, 5)))
        null15_rev.append(scan_min_invalid(perm, (1, 2, 3, 4, 5),
                                           reversed_pair=True))
    for name, null, real_val in (("plain", null15, real_scan15),
                                 ("reversed", null15_rev, real_scan15_rev)):
        null_sorted = sorted(null)
        le = sum(1 for x in null if x <= real_val)
        print(f"shuffled_real {name} reps={SHUFFLED_REAL} "
              f"scan_min_invalid min={null_sorted[0]} "
              f"median={null_sorted[len(null) // 2]} max={null_sorted[-1]} "
              f"count_le_real={le}")

    band_names = ("lag123_zero", "asym_band", "share34_band", "p_band",
                  "balanced_band", "joint_all5")
    for vi, variant in enumerate(VARIANTS):
        rng = random.Random(252001 + vi)
        if variant.startswith("literal"):
            step = int(variant[-2:])
            if 51 * step > 1049:  # 52 chars cannot fit the 1050 grid
                print(f"variant={variant} reps={REPS} fits_52_in_1050=0 "
                      f"max_extracted={1049 // step + 1} "
                      f"full_compatible=0")
                continue
            alpha = typ = cycle_exact = lower = full = 0
            letter_slots = 0
            for _ in range(REPS):
                idx = synthetic_wif_indices(rng)
                wif = [B58[i] for i in idx]
                off = rng.randrange(1050 - 51 * step)
                ok = True
                for k, ch in enumerate(wif):
                    pos = off + step * k
                    if ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789":
                        alpha += 1
                    else:
                        ok = False
                    if pos % 2 == 0:  # letter cell
                        letter_slots += 1
                        if ch.isupper():
                            typ += 1
                        else:
                            ok = False
                        if ch == CYCLE[(pos // 2) % 26]:
                            cycle_exact += 1
                        else:
                            ok = False
                    else:  # digit cell
                        if ch.isdigit():
                            typ += 1
                        else:
                            ok = False
                    if ch.islower():
                        lower += 1
                full += 1 if ok else 0
            print(f"variant={variant} reps={REPS} "
                  f"alphabet_ok_mean={round(alpha / REPS, 3)} "
                  f"type_ok_mean={round(typ / REPS, 3)} "
                  f"cycle_exact_mean={round(cycle_exact / REPS, 3)} "
                  f"letter_slots_mean={round(letter_slots / REPS, 3)} "
                  f"lowercase_mean={round(lower / REPS, 3)} "
                  f"full_compatible={full}")
            continue

        band_hits = {b: 0 for b in band_names}
        seam_true, scan5, outside_af, cycle_breaks = [], [], [], []
        shuf_scan5, shuf_extract_invalid = [], []
        for _ in range(REPS):
            idx = synthetic_wif_indices(rng)
            sim_letters = [CYCLE[i % 26] for i in range(525)]
            if variant.startswith("digitpair5"):
                off = rng.randrange(5)
                key = {}
                for k, v in enumerate(idx):
                    key[off + 5 * (2 * k)] = v // 10
                    key[off + 5 * (2 * k + 1)] = v % 10
                mode = "laglook" if variant.endswith("laglook") else "iid"
                sim_digits = fill_digits(rng, key, mode)
                extracted = [sim_digits[off + 5 * j] for j in range(104)]
                seam_true.append(invalid_pairs(extracted))
                if variant == "digitpair5_laglook":
                    perm = sim_digits[:]
                    rng.shuffle(perm)
                    shuf_scan5.append(scan_min_invalid(perm, (5,)))
                    pos = sorted(rng.sample(range(525), 104))
                    shuf_extract_invalid.append(
                        invalid_pairs([sim_digits[p] for p in pos]))
            elif variant.startswith("pairAF10"):
                off = rng.randrange(15)
                key = {}
                for k, v in enumerate(idx):
                    p = off + 10 * k
                    key[p] = v % 10
                    sim_letters[p] = chr(ord("A") + v // 10)
                mode = "laglook" if variant.endswith("laglook") else "iid"
                sim_digits = fill_digits(rng, key, mode)
                outside_af.append(scan_min_outside_af(sim_letters))
                cycle_breaks.append(sum(
                    1 for i in range(525)
                    if sim_letters[i] != CYCLE[i % 26]))
            else:  # controls, no key
                mode = "laglook" if variant == "control_lag" else "iid"
                sim_digits = fill_digits(rng, {}, mode)
                outside_af.append(scan_min_outside_af(sim_letters))
            fp = fingerprint(sim_digits)
            for b in band_names:
                band_hits[b] += 1 if fp["bands"][b] else 0
            if variant.startswith("digitpair5") or \
                    variant.startswith("control"):
                scan5.append(scan_min_invalid(sim_digits, (5,)))
        rates = " ".join(f"{b}={round(band_hits[b] / REPS, 4)}"
                         for b in band_names)
        extra = ""
        if seam_true:
            extra += (f" seam_true_invalid_mean={mean(seam_true)}"
                      f" scan_min_invalid_step5_mean={mean(scan5)}"
                      f" scan_min_invalid_step5_zero="
                      f"{sum(1 for x in scan5 if x == 0)}")
        if variant == "digitpair5_laglook":
            extra += (f" shuffled_scan_min_invalid_step5_mean="
                      f"{mean(shuf_scan5)} shuffled_scan_zero="
                      f"{sum(1 for x in shuf_scan5 if x == 0)}"
                      f" shuffled_extraction_invalid_mean="
                      f"{mean(shuf_extract_invalid)}")
        if outside_af:
            extra += (f" scan_min_outside_AF_step10_mean={mean(outside_af)}"
                      f" scan_min_outside_AF_zero="
                      f"{sum(1 for x in outside_af if x == 0)}")
        if cycle_breaks:
            extra += f" cycle_breaks_mean={mean(cycle_breaks)}"
        if variant.startswith("control"):
            extra += (f" scan_min_invalid_step5_mean={mean(scan5)}"
                      f" scan_min_invalid_step5_zero="
                      f"{sum(1 for x in scan5 if x == 0)}")
        print(f"variant={variant} reps={REPS} {rates}{extra}")

    total = REPS * len(VARIANTS) + REPS + SHUFFLED_REAL
    print(f"constructions={total} cap={CAP} candidates_checked=0 hits=0")


if __name__ == "__main__":
    main()
