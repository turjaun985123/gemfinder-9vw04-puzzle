"""Seat 376, batch 38: oracle + data-integrity property checks.

Additional pure-stdlib checks around tools/verify.py and
tools/ci/harness.py. Every scalar here is a fixed synthetic/boundary
value (1, 2, 3, N-1, ...); no real candidate is generated or offered.
Counts only are printed; no scalar, WIF, pubkey or digest is printed,
logged, or put in an assertion message.

Several assertions PIN current documented quirks (relation blindness
of verify.check, wif_to_priv returning 0 / >=N without a range check,
Harness.run returning 0 despite truncation, classify_point(None)
raising TypeError, jac_mul_g(-1) returning G, empty-body WIF raising
IndexError). They are regression pins for the audit in
experiments/batch-38/agent-376.md, not endorsements: if a future fix
changes one, update the pin and the audit together.

Exit 0 = all properties hold. Any assertion failure exits 1 via
traceback (CI red); this script never prints a hit token and never
returns 2. Not run locally by its author (CI-only law).
"""
import hashlib
import json
import os
import pathlib
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402
import verify  # noqa: E402  (harness puts tools/ on sys.path)
from check_080_hash160 import hash160, witness_program  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
P, N, G = verify.P, verify.N, verify.G
TALLY = OrderedDict()


def tally(name, count=1):
    TALLY[name] = TALLY.get(name, 0) + count


def expect_raises(exc_types, fn, name):
    try:
        fn()
    except exc_types:
        tally(name)
        return
    raise AssertionError("expected raise: " + name)


def b58encode(raw):
    pad = len(raw) - len(raw.lstrip(b"\x00"))
    n = int.from_bytes(raw, "big")
    out = ""
    while n:
        n, r = divmod(n, 58)
        out = verify.B58[r] + out
    return "1" * pad + out


def wif_encode(body):
    chk = hashlib.sha256(hashlib.sha256(body).digest()).digest()[:4]
    return b58encode(body + chk)


def main():
    harness.self_test()

    # --- Curve constants and target integrity (non-circular) ---
    assert (G[1] * G[1] - G[0] ** 3 - 7) % P == 0, "generator on curve"
    assert harness._affine(harness.jac_mul_g(N - 1)) == (G[0], P - G[1]), \
        "negated generator"
    assert harness.jac_add_g(harness.jac_mul_g(N - 1)) is None, \
        "group order"
    tally("curve_constants", 3)

    target = verify.TARGET_PUB
    assert len(target) == 66 and target[:2] == "03", "target shape"
    tx = int(target[2:], 16)
    assert 0 < tx < P, "target x in field"
    rhs = (pow(tx, 3, P) + 7) % P
    assert pow(rhs, (P - 1) // 2, P) == 1, "target x on curve"
    ty = pow(rhs, (P + 1) // 4, P)
    if ty & 1 == 0:
        ty = P - ty
    assert ty & 1 == 1 and (ty * ty - rhs) % P == 0, "target parity 03"
    version, witness = witness_program(verify.TARGET_ADDR)
    assert version == 0 and len(witness) == 20, "witness shape"
    assert hash160(bytes.fromhex(target)) == witness, \
        "address derives from pubkey"
    puzzle = json.loads((ROOT / "data/puzzle.json").read_text())
    assert puzzle["compressed_pubkey"] == target, "json pubkey tie"
    assert puzzle["address"] == verify.TARGET_ADDR, "json address tie"
    assert puzzle["prize_sats"] == sum(puzzle["utxos_sats"]), "prize tie"
    tally("target_integrity", 10)

    # --- Compressed pubkey known vectors and range ---
    vectors = {
        1: "0279be667ef9dcbbac55a06295ce870b07029bfcdb2dce28d959f2815"
           "b16f81798",
        2: "02c6047f9441ed7d6d3045406e95c07cd85c778e4b8cef3ca7abac09"
           "b95c709ee5",
        3: "02f9308a019258c31049344f85f89d5229b531c845836f99b08601f1"
           "13bce036f9",
    }
    for k, expected in vectors.items():
        assert verify.pubkey_compressed(k) == expected, "pubkey vector"
        assert harness.pubkey_fast(k) == expected, "fast pubkey vector"
    assert verify.pubkey_compressed(N - 1) == "03" + vectors[1][2:], \
        "negated parity flip"
    assert verify.pubkey_compressed(N - 2) == "03" + vectors[2][2:], \
        "negated parity flip 2"
    tally("pubkey_vectors", 8)
    for bad in (0, N, N + 1, -1):
        expect_raises(ValueError,
                      lambda b=bad: verify.pubkey_compressed(b),
                      "pubkey_range_rejects")
    # Quirk pin: bool is an int subclass; harness._offer guards it,
    # verify.pubkey_compressed does not.
    assert verify.pubkey_compressed(True) == vectors[1], "bool quirk"
    tally("quirks_pinned")

    # Deterministic pseudo-random cross-check, Jacobian vs oracle,
    # plus general addition and a 200-step incremental scan.
    state = 0x376
    scalars = []
    for _ in range(64):
        state = (state * 6364136223846793005 + 1442695040888963407) \
            % (1 << 64)
        scalars.append(state % (N - 1) + 1)
    for k in scalars:
        assert harness.pubkey_fast(k) == verify.pubkey_compressed(k), \
            "jacobian/oracle parity"
    tally("ec_crosscheck", len(scalars))
    for i in range(16):
        a, b = scalars[i], scalars[i + 16]
        if a + b < N:
            assert harness._affine(harness.jac_add(
                harness.jac_mul_g(a), harness.jac_mul_g(b))) == \
                harness._affine(harness.jac_mul_g(a + b)), "general add"
            tally("ec_general_add")
    pt = None
    for k in range(1, 201):
        pt = harness.jac_add_g(pt)
        assert harness._affine(pt) == harness._affine(
            harness.jac_mul_g(k)), "incremental parity"
    tally("ec_incremental", 200)

    # --- Base58 decode/encode round-trips and rejects ---
    for raw in (b"", b"\x00", b"\x00\x00\x01", b"\x01", b"\xff" * 32,
                bytes(range(38))):
        assert verify.b58decode(b58encode(raw)) == raw, "b58 roundtrip"
        tally("b58_roundtrip")
    assert verify.b58decode("") == b"", "b58 empty"
    assert verify.b58decode("1") == b"\x00", "b58 leading one"
    assert verify.b58decode("111") == b"\x00\x00\x00", "b58 leading ones"
    tally("b58_edges", 3)
    for bad in ("0", "O", "I", "l", " 1", "1 ", "9vw04"):
        expect_raises(ValueError,
                      lambda s=bad: verify.b58decode(s), "b58_rejects")

    # --- WIF round-trips: compressed and uncompressed, boundaries ---
    assert verify.wif_to_priv(
        "KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rFU73sVHnoWn") == 1, \
        "known compressed WIF"
    assert verify.wif_to_priv(
        "5HpHagT65TZzG1PH3CSu63k8DbpvD8s5ip4nEB3kEsreAnchuDf") == 1, \
        "known uncompressed WIF"
    tally("wif_known_vectors", 2)
    for k in (1, 2, 3, 0x12345, 1 << 255, N - 1):
        key = k.to_bytes(32, "big")
        comp = wif_encode(b"\x80" + key + b"\x01")
        unc = wif_encode(b"\x80" + key)
        assert len(comp) == 52 and comp[0] in "KL", "compressed shape"
        assert len(unc) == 51 and unc[0] == "5", "uncompressed shape"
        assert verify.wif_to_priv(comp) == k, "compressed roundtrip"
        assert verify.wif_to_priv(unc) == k, "uncompressed roundtrip"
        assert harness.literal_wif_scalar(comp) == k, "shape gate comp"
        assert harness.literal_wif_scalar(unc) == k, "shape gate unc"
        tally("wif_roundtrip", 6)

    # --- WIF rejects and range quirks ---
    key1 = (1).to_bytes(32, "big")
    rejects = [
        b"\xef" + key1 + b"\x01",          # testnet prefix
        b"\x80" + key1 + b"\x02",          # bad compression marker
        b"\x80" + key1[:31],               # 31-byte key
        b"\x80" + key1 + b"\x01\x01",      # 34-byte key ending 01
        b"\x80",                           # prefix only
        b"\x81" + key1 + b"\x01",          # wrong mainnet prefix
    ]
    for body in rejects:
        expect_raises(ValueError,
                      lambda b=body: verify.wif_to_priv(wif_encode(b)),
                      "wif_rejects")
    # Bad checksum, guaranteed by construction.
    body = b"\x80" + key1 + b"\x01"
    chk = hashlib.sha256(hashlib.sha256(body).digest()).digest()[:4]
    bad_chk = bytes([chk[0] ^ 1]) + chk[1:]
    expect_raises(ValueError,
                  lambda: verify.wif_to_priv(b58encode(body + bad_chk)),
                  "wif_rejects")
    # Quirk pin: empty body with a valid checksum reaches body[0]
    # and raises IndexError, not ValueError. The harness shape gate
    # (51/52 chars) and its broad except make this unreachable there.
    expect_raises(IndexError,
                  lambda: verify.wif_to_priv(wif_encode(b"")),
                  "quirks_pinned")
    # Quirk pins: wif_to_priv does no range check; check() does.
    for k in (0, N, (1 << 256) - 1):
        wif = wif_encode(b"\x80" + k.to_bytes(32, "big") + b"\x01")
        assert verify.wif_to_priv(wif) == k, "wif no range check"
        tally("quirks_pinned")
        expect_raises(ValueError, lambda w=wif: verify.check(w),
                      "check_range_rejects")

    # --- check(): hex path, normalisation gaps, synthetic hit ---
    assert verify.check(format(1, "064x"))["pubkey"] == vectors[1], \
        "hex lower"
    assert verify.check(format(1, "064X"))["pubkey"] == vectors[1], \
        "hex upper"
    assert verify.check(format(1, "064x"))["hit"] is False, "hex non-hit"
    tally("check_hex", 3)
    for bad in (format(1, "063x"),            # unpadded hex: WIF path
                "0x" + format(1, "062x"),     # 0x prefix, 64 chars
                " " + format(1, "064x"),      # whitespace, 65 chars
                ""):
        expect_raises(ValueError, lambda s=bad: verify.check(s),
                      "check_normalisation_rejects")
    wif1 = wif_encode(b"\x80" + key1 + b"\x01")
    expect_raises(ValueError, lambda: verify.check(wif1 + "\n"),
                  "check_normalisation_rejects")
    # Synthetic hit path + relation blindness pin: with the target
    # temporarily set to the generator pubkey, k=1 hits and the
    # negated key k=N-1 reports hit=False with no relation signal.
    saved = verify.TARGET_PUB
    try:
        verify.TARGET_PUB = vectors[1]
        assert verify.check(wif1)["hit"] is True, "synthetic hit"
        assert verify.check(format(N - 1, "064x"))["hit"] is False, \
            "relation blindness pin"
        tally("check_synthetic_hit", 1)
        tally("quirks_pinned")
    finally:
        verify.TARGET_PUB = saved
    assert verify.TARGET_PUB == saved, "target restored"
    assert verify.check(wif1)["hit"] is False, "real target non-hit"
    tally("check_synthetic_hit", 2)

    # --- Harness classification and API-edge quirks ---
    gx, g_pub = G[0], vectors[1]
    assert harness.classify_point(harness.jac_mul_g(1), 1, gx,
                                  g_pub) == "hit", "classify hit"
    assert harness.classify_point(harness.jac_mul_g(N - 1), N - 1, gx,
                                  g_pub) == "relation", "classify rel"
    assert harness.classify_point(harness.jac_mul_g(2), 2, gx,
                                  g_pub) is None, "classify none"
    assert harness.classify_scalar(2) is None, "classify real none"
    assert harness.x_matches(None) is False, "x_matches infinity"
    assert harness.x_matches(harness.jac_mul_g(2)) is False, \
        "x_matches none"
    tally("classify", 6)
    # Quirk pins: classify_point/classify_scalar assume 1 <= k < N
    # and pt = k*G; the harness _offer gate is what enforces it.
    expect_raises(TypeError, lambda: harness.classify_point(None, 0),
                  "quirks_pinned")
    expect_raises(TypeError, lambda: harness.classify_scalar(0),
                  "quirks_pinned")
    assert harness._affine(harness.jac_mul_g(-1)) == G, \
        "jac_mul_g negative quirk"
    tally("quirks_pinned")

    # --- Harness accounting: cap, dedupe, truncation, lanes ---
    probe = harness.Harness(cap=3)
    probe.check_scalars([2, 2, 3, 0, N, True, 4, 5], "synthetic")
    st = probe.stats["synthetic"]
    assert st["generated"] == 8 and st["checked"] == 3, "cap checked"
    assert st["duplicates"] == 1 and st["invalid"] == 3, "dup/invalid"
    assert st["truncated"] == 1 and st["hits"] == 0, "truncated count"
    assert st["relation_hits"] == 0, "relation count"
    tally("harness_accounting", 4)
    # Quirk pin: run() returns 0 (exhausted) even when truncated > 0;
    # only the printed counters distinguish the two states.
    trunc = harness.Harness(cap=2)
    rc = trunc.run(OrderedDict([("synthetic", (2, 3, 4))]))
    assert rc == 0 and trunc.stats["synthetic"]["truncated"] == 1, \
        "truncated rc quirk"
    tally("quirks_pinned")
    empty = harness.Harness(cap=1)
    assert empty.run(OrderedDict()) == 0, "empty run rc"
    tally("harness_accounting")
    # dedupe=False: repeats consume cap and count as checked.
    scan = harness.Harness(cap=10)
    scan.scan_range(2, 4, "synthetic", dedupe=False)
    scan.scan_range(2, 4, "synthetic", dedupe=False)
    st = scan.stats["synthetic"]
    assert st["checked"] == 6 and st["duplicates"] == 0, "no-dedupe scan"
    tally("harness_accounting")
    # A lane that does not apply vanishes from the counters entirely.
    lane = harness.Harness(cap=10)
    lane.check_string("not-a-wif", "synthetic", lanes=("wif",))
    assert len(lane.stats) == 0, "inapplicable lane uncounted"
    tally("quirks_pinned")
    # Decimal lane: Unicode digits parse; superscript crashes.
    assert harness.derive("١٢٣", "decimal") == 123, "unicode decimal"
    tally("harness_accounting")
    expect_raises(ValueError, lambda: harness.derive("²", "decimal"),
                  "quirks_pinned")
    expect_raises(ValueError, lambda: harness.derive("x", "nope"),
                  "harness_accounting")

    total = sum(TALLY.values())
    print("oracle_properties=" + " ".join(
        "{}={}".format(name, count) for name, count in TALLY.items()))
    print("total_properties={} candidates=0 hits=0 "
          "relation_hits=0".format(total))
    return 0


if __name__ == "__main__":
    sys.exit(main())
