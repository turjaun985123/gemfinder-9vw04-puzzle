"""Seat 136, batch 14, Round 2: mask preimage as an encoded number.

Pre-registration: agents/ROSTER2.md batch 14, agent 136 ("Preimage as
hex/base58/base36 decoding lanes (validity gates first)"), extended
by the seat brief to base62. Middle admission follows agent 130's
batch-14 pre-registration (exact-20 or declared first-20, identity
middle, dedupe before counting, paired M/G/N + shuffled controls,
per-seat cap 20,000 truncating by tier, never raised).

Hypothesis: the 36-char mask frame is not only a passphrase to hash
(E2, spent in batches 11-13) but itself an encoded integer -- hex,
base58, base36 or base62 text whose decoded value, or a hash of its
decoded bytes, is the scalar. Validity gates run FIRST and are
counted per decoding, so a gate that cannot pass (or cannot fail)
is reported as such instead of silently producing zero checks.

A priori gate facts (asserted in the decode self-test, not results):
  * hex frame: impossible -- token chars v/w (either case) are not
    hex digits, in both token slots, for every middle.
  * base58 literal frame: impossible -- token char 0 is outside the
    base58 alphabet. The repaired-token frame (9vwo4) is the only
    base58 frame form that can pass, and then only if head+middle
    contain no 0/O/I/l.
  * base36 / base62: every form here is alphanumeric by
    construction, so these gates pass 100% for real and controls
    alike; they give no separation, only scalar lanes.
  * hex / base58 middle-alone forms are genuinely selective.

Middles (30 per source, agent-130 tiers, identity/T1 only):
  Tier 1: next-matching cont-fwd / cont-back / restart-per-anchor
  take-letter, cont-fwd take-next-letter, per-anchor +(d+1),
  +(d-1), char-level skip-d; local-window idx0 within row /
  26-cycle block / colour-special class; two-digit chunk as
  absolute pair index and as offset-from-first-anchor (pair take,
  10 chunks x 2 chars = 20).
  Tier 2: take-d runs (next chars / next pairs / row chars,
  declared first-20, dropped and counted if short -- never tiled),
  bucket first-appearance over all / coloured pairs (first-20),
  cont-fwd take-digit, cursor-advance digit-granularity over
  grid-letters / alphabet-cycle / digit-stream x take/sorted order
  x base 0/1 (12 sources).
  Not admitted here (agent-130 families owned by other seats or
  needing their stated rules): 124 skip-across-pools, 125 no-wrap,
  126 bucket-over-special, 129 start families, post-text cursor.
  Middles are deduped within each source before any lane runs;
  duplicate and dropped-short counts are printed.

Forms per unique middle (5): frame36 (head6 = middle[:6] +
'9vw04' + middle20 + '9vw04', the canonical E2 shape),
frame36_repaired (both tokens '9vwo4'), frame36_lower, middle20,
middle20_lower. Lowercase forms are decoding-case lanes (base62
is case-sensitive, base36 is not), not seat-135 passphrase forms;
no separators, reversal or head variants (seats 132/134/135).

Decodings per form (5), gate first, alphabets fixed here:
  hex       0-9a-fA-F, even length, bytes.fromhex semantics
  base58    Bitcoin alphabet (harness.verify.B58); leading '1'
            chars are leading zero bytes
  base36    0-9a-z, case-insensitive; leading '0' = zero byte
  base62    0-9A-Za-z (declared order); leading '0' = zero byte
  base62_alt 0-9a-zA-Z (the other common order, same gate)
Scalar lanes per passed gate (4): direct decoded integer,
byte-reversed decoded integer, sha256(decoded bytes),
sha256d(decoded bytes). Plus harness.derive lanes per form:
utf8be, utf8le (the base256 reading; 36-char forms exceed the
curve order and count as invalid, never reduced mod N -- no
modulus rescue anywhere in this seat), and decimal when the form
is all digits. harness.derive(form, 'hex') is asserted equal to
the direct hex lane instead of being offered twice.
Excluded as spent: sha256(frame) = E2 and sha256(middle) = E1
(batches 11-13); hashing the form string again is seat 131/135
territory, hashing decoded bytes is this seat's new lane.

Controls, identical pipeline, counts separate, never merged:
control_M / control_G / control_N (that letter's digits and
anchors) and control_shuffled (grey digits shuffled with
random.Random(20261211), O anchors; ROSTER2 convention).

Bound: unique middles <= 30/source, forms <= 150/source (750
total), gate evaluations <= 3,750, scalar offers <= 4 per passed
gate + 3 harness lanes per form <= 15,000 + 2,250 = 17,250 <
20,000 hard cap, so truncated must be 0 by construction.

CI-only (workspace law: no local runs). Output is counts/hits
only; candidate strings, scalars and keys are never printed.
Exit code is harness.run(...): 0 = exhausted, hits 0; 2 = hit
(bare "HIT", reproduced privately from the deterministic order:
family real, control_M, control_G, control_N, control_shuffled;
within a family mechanism order as listed above, form order as
listed, decoding hex/base58/base36/base62/base62_alt, lanes
direct/reversed/sha256-bytes/sha256d-bytes, then harness lanes
utf8be/utf8le/decimal per form).
"""
import hashlib
import os
import random
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..")
GREY_DIGITS = "10219675314392290314"
SHUFFLE_SEED = 20261211
COLOURED = frozenset("MGNO")
TOKEN = "9vw04"
TOKEN_REPAIRED = "9vwo4"

HEX = frozenset("0123456789abcdefABCDEF")
B58 = harness.verify.B58
B36 = "0123456789abcdefghijklmnopqrstuvwxyz"
B62 = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
B62_ALT = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
DECODINGS = ("hex", "base58", "base36", "base62", "base62_alt")
FORMS = ("frame36", "frame36_repaired", "frame36_lower",
         "middle20", "middle20_lower")


def load_pairs():
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), \
        "grid shape"
    pairs = []
    for row in rows:
        for i in range(0, 50, 2):
            letter, digit = row[i], row[i + 1]
            assert letter.isalpha() and digit.isdigit(), "pair shape"
            pairs.append((letter, int(digit)))
    assert len(pairs) == 525, "pair count"
    return pairs


PAIRS = load_pairs()
FLAT = "".join(letter + str(digit) for letter, digit in PAIRS)
GRID_LETTERS = "".join(letter for letter, _digit in PAIRS)
DIGIT_STREAM = "".join(str(digit) for _letter, digit in PAIRS)
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
COLOUR_SPECIAL = [pair for pair in PAIRS if pair[0] in COLOURED]
assert len(COLOUR_SPECIAL) == 80, "coloured pair count"


def digits_for(letter):
    digits = [digit for ltr, digit in PAIRS if ltr == letter]
    assert len(digits) == 20, "digit count"
    return digits


def anchors_for(letter):
    anchors = [i for i, pair in enumerate(PAIRS) if pair[0] == letter]
    assert len(anchors) == 20, "anchor count"
    return anchors


def pair_chars(idx):
    letter, digit = PAIRS[idx % 525]
    return letter + str(digit)


def seek(digits, start, step):
    """Continuous next-matching scan; returns 20 picked pair indices."""
    picks = []
    ptr = start
    for d in digits:
        for offset in range(525):
            idx = (ptr + step * offset) % 525
            if PAIRS[idx][1] == d:
                break
        else:
            raise AssertionError("digit absent from grid")
        picks.append(idx)
        ptr = idx + step
    assert len(picks) == 20, "pick count"
    return picks


def first20(text):
    """Declared first-20 (agent 130); short extracts drop, no tiling."""
    return text[:20] if len(text) >= 20 else None


def middles_for(digits, anchors):
    """30 named middles in agent-130 tier order; None = dropped short."""
    assert len(digits) == 20 and len(anchors) == 20, "source shape"
    out = OrderedDict()
    fwd = seek(digits, 0, 1)
    back = seek(digits, 524, -1)
    restart = []
    for anchor, d in zip(anchors, digits):
        for offset in range(1, 526):
            idx = (anchor + offset) % 525
            if PAIRS[idx][1] == d:
                restart.append(idx)
                break
        else:
            raise AssertionError("digit absent from grid")
    out["scan_cont_fwd_letter"] = "".join(PAIRS[i][0] for i in fwd)
    out["scan_cont_back_letter"] = "".join(PAIRS[i][0] for i in back)
    out["scan_restart_letter"] = "".join(PAIRS[i][0] for i in restart)
    out["scan_cont_fwd_next_letter"] = "".join(
        PAIRS[(i + 1) % 525][0] for i in fwd)
    out["per_anchor_skip_dplus1"] = "".join(
        PAIRS[(a + d + 1) % 525][0] for a, d in zip(anchors, digits))
    out["per_anchor_offset_dminus1"] = "".join(
        PAIRS[(a + d - 1) % 525][0] for a, d in zip(anchors, digits))
    out["per_anchor_char_skip_d"] = "".join(
        FLAT[(2 * a + 2 + d) % 1050] for a, d in zip(anchors, digits))
    out["local_row_idx0"] = "".join(
        PAIRS[(a // 25) * 25 + d][0] for a, d in zip(anchors, digits))
    out["local_block_idx0"] = "".join(
        PAIRS[(a // 26) * 26 + d][0] for a, d in zip(anchors, digits))
    out["local_colour_special_idx0"] = "".join(
        COLOUR_SPECIAL[d][0] for d in digits)
    chunks = [10 * digits[2 * i] + digits[2 * i + 1] for i in range(10)]
    out["chunk_abs_pair"] = "".join(pair_chars(v) for v in chunks)
    out["chunk_offset_pair"] = "".join(
        pair_chars(anchors[2 * i] + chunks[i]) for i in range(10))
    out["take_d_next_chars"] = first20("".join(
        FLAT[(2 * a + 2 + j) % 1050]
        for a, d in zip(anchors, digits) for j in range(d)))
    out["take_d_next_pairs"] = first20("".join(
        pair_chars(a + k)
        for a, d in zip(anchors, digits) for k in range(1, d + 1)))
    out["take_d_row_chars"] = first20("".join(
        FLAT[(a // 25) * 50:(a // 25) * 50 + 50][:d]
        for a, d in zip(anchors, digits)))
    first_seen = []
    for d in digits:
        if d not in first_seen:
            first_seen.append(d)
    first_seen += [d for d in range(10) if d not in first_seen]
    for pool_name, members in (("all", PAIRS),
                               ("coloured", COLOUR_SPECIAL)):
        bucket = "".join(pair[0] for d in first_seen
                         for pair in members if pair[1] == d)
        out["bucket_first_" + pool_name] = first20(bucket)
    out["scan_cont_fwd_digit"] = "".join(str(PAIRS[i][1]) for i in fwd)
    pools = (("grid_letters", GRID_LETTERS),
             ("alphabet_cycle", ALPHABET),
             ("digit_stream", DIGIT_STREAM))
    for pool_name, pool in pools:
        for order_name, values in (("take", digits),
                                   ("sorted", sorted(digits))):
            for base in (0, 1):
                cursor = 0
                chars = []
                for v in values:
                    cursor = (cursor + v + base) % len(pool)
                    chars.append(pool[cursor])
                name = "cursor_{}_{}_base{}".format(
                    pool_name, order_name, base)
                out[name] = "".join(chars)
    assert len(out) == 30, "middle mechanism count"
    for middle in out.values():
        assert middle is None or len(middle) == 20, "middle length"
        assert middle is None or middle.isalnum(), "middle alphabet"
    return out


def forms_for(middle):
    frame = middle[:6] + TOKEN + middle + TOKEN
    repaired = middle[:6] + TOKEN_REPAIRED + middle + TOKEN_REPAIRED
    forms = OrderedDict([
        ("frame36", frame),
        ("frame36_repaired", repaired),
        ("frame36_lower", frame.lower()),
        ("middle20", middle),
        ("middle20_lower", middle.lower()),
    ])
    assert tuple(forms) == FORMS, "form order"
    assert len(frame) == 36 and len(repaired) == 36, "frame length"
    return forms


def radix_decode(form, alphabet, zero_char, casefold=False):
    """Gate first: (passed, value, decoded_bytes); no repair, no mod."""
    text = form.lower() if casefold else form
    if not text or any(c not in alphabet for c in text):
        return (False, None, None)
    value = 0
    for c in text:
        value = value * len(alphabet) + alphabet.index(c)
    pad = len(text) - len(text.lstrip(zero_char))
    body = value.to_bytes((value.bit_length() + 7) // 8, "big") \
        if value else b""
    return (True, value, b"\x00" * pad + body)


def decode(form, name):
    if name == "hex":
        if len(form) % 2 or any(c not in HEX for c in form):
            return (False, None, None)
        raw = bytes.fromhex(form)
        return (True, int.from_bytes(raw, "big"), raw)
    if name == "base58":
        return radix_decode(form, B58, "1")
    if name == "base36":
        return radix_decode(form, B36, "0", casefold=True)
    if name == "base62":
        return radix_decode(form, B62, "0")
    if name == "base62_alt":
        return radix_decode(form, B62_ALT, "0")
    raise ValueError("unknown decoding")  # name is ours, safe


def decode_self_test():
    """Known vectors + a priori token gates; verdict only, no values
    from any candidate (these strings are ours, fixed above)."""
    assert decode("ff", "hex")[1] == 255, "hex vector"
    assert harness.derive("ff", "hex") == 255, "harness hex lane"
    assert decode("2", "base58")[1] == 1, "base58 vector"
    assert decode("z", "base36")[1] == 35, "base36 vector"
    assert decode("10", "base36")[1] == 36, "base36 radix"
    assert decode("Z", "base62")[1] == 35, "base62 order"
    assert decode("a", "base62")[1] == 36, "base62 order"
    assert decode("a", "base62_alt")[1] == 10, "base62_alt order"
    assert decode("A", "base62_alt")[1] == 36, "base62_alt order"
    assert not decode(TOKEN, "hex")[0], "token is not hex"
    assert not decode(TOKEN, "base58")[0], "token is not base58"
    assert decode(TOKEN_REPAIRED, "base58")[0], "repaired token gate"
    assert decode(TOKEN, "base36")[0], "token is base36"
    assert decode(TOKEN, "base62")[0], "token is base62"
    print("decode_self_test=ok")


def family_runner(digits, anchors):
    def run(h, family):
        census = dict(middles=0, unique_middles=0, duplicate_middles=0,
                      dropped_short=0, forms=0, scalar_offers=0)
        gate_pass = dict.fromkeys(DECODINGS, 0)
        gate_fail = dict.fromkeys(DECODINGS, 0)
        seen_middles = set()
        for _name, middle in middles_for(digits, anchors).items():
            census["middles"] += 1
            if middle is None:
                census["dropped_short"] += 1
                continue
            if middle in seen_middles:
                census["duplicate_middles"] += 1
                continue
            seen_middles.add(middle)
            census["unique_middles"] += 1
            for _form_name, form in forms_for(middle).items():
                census["forms"] += 1
                for decoding in DECODINGS:
                    passed, value, raw = decode(form, decoding)
                    if not passed:
                        gate_fail[decoding] += 1
                        continue
                    gate_pass[decoding] += 1
                    if decoding == "hex":
                        assert harness.derive(form, "hex") == value, \
                            "harness hex parity"
                    lanes = (
                        value,
                        int.from_bytes(raw[::-1], "big") if raw else 0,
                        int.from_bytes(
                            hashlib.sha256(raw).digest(), "big"),
                        int.from_bytes(
                            hashlib.sha256(
                                hashlib.sha256(raw).digest()).digest(),
                            "big"),
                    )
                    for scalar in lanes:
                        census["scalar_offers"] += 1
                        h.check_scalar(scalar, family)
                for lane in ("utf8be", "utf8le"):
                    census["scalar_offers"] += 1
                    h.check_scalar(harness.derive(form, lane), family)
                if form.isdigit():
                    census["scalar_offers"] += 1
                    h.check_scalar(
                        harness.derive(form, "decimal"), family)
        assert census["middles"] == 30, "middle census"
        assert census["unique_middles"] + census["duplicate_middles"] \
            + census["dropped_short"] == 30, "middle accounting"
        assert census["forms"] == census["unique_middles"] * 5, \
            "form census"
        for decoding in DECODINGS:
            assert gate_pass[decoding] + gate_fail[decoding] \
                == census["forms"], "gate accounting"
        print("family={} middles={} unique_middles={} "
              "duplicate_middles={} dropped_short={} forms={} "
              "scalar_offers={} gate_pass_hex={} gate_fail_hex={} "
              "gate_pass_base58={} gate_fail_base58={} "
              "gate_pass_base36={} gate_fail_base36={} "
              "gate_pass_base62={} gate_fail_base62={} "
              "gate_pass_base62_alt={} gate_fail_base62_alt={}".format(
                  family, census["middles"], census["unique_middles"],
                  census["duplicate_middles"], census["dropped_short"],
                  census["forms"], census["scalar_offers"],
                  gate_pass["hex"], gate_fail["hex"],
                  gate_pass["base58"], gate_fail["base58"],
                  gate_pass["base36"], gate_fail["base36"],
                  gate_pass["base62"], gate_fail["base62"],
                  gate_pass["base62_alt"], gate_fail["base62_alt"]))

    return run


def main():
    grey = digits_for("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"
    shuffled = list(grey)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey), "shuffled is a permutation"
    decode_self_test()
    sources = OrderedDict([
        ("real", (grey, anchors_for("O"))),
        ("control_M", (digits_for("M"), anchors_for("M"))),
        ("control_G", (digits_for("G"), anchors_for("G"))),
        ("control_N", (digits_for("N"), anchors_for("N"))),
        ("control_shuffled", (shuffled, anchors_for("O"))),
    ])
    runners = {name: family_runner(digits, anchors)
               for name, (digits, anchors) in sources.items()}
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            runners[name], name))
        for name in sources)
    return harness.Harness(cap=20000).run(families)


if __name__ == "__main__":
    sys.exit(main())
