"""Agent 079 (batch-08): date/time/ID + obvious-scalar closure. CI ONLY.

Prints counts/hits only. Never prints a candidate, scalar, or WIF, so a
hit cannot leak into a public CI log; on hits>0 the owner re-derives
locally from this bounded, deterministic construction.

Families:
  A. Every author post date (HINTS.md + 2026-12-11 grey-map post) and
     every on-chain date in PUZZLE.md, in bounded date formats.
  B. Exact datetimes: snowflake-decoded UTC instant of every status ID
     (agent-029 decode), every archive_date in sources/, the recorded
     original minute 2024-12-21T04:05Z and its UTC-5 rendering.
  C. Every status ID (+ the duplicate-picture reply 1876302952450883586
     noted in sources/gemfinderofx-2025-01-06.md) and the author ID,
     as decimal/hex/URL strings and direct scalars.
  D. Obvious scalars/strings from agent-024 tiers 1/4 (prize, UTXOs,
     token, address, pubkey, structural counts).
  E. Bounded affixes (token/handle/bitcoin, 5 separators) on a small
     core set only -- not on every hint date.

Each base string also gets reversed (mirror hint) and case variants
where they differ. Derivations to a scalar: sha256, sha256(sha256),
sha1, md5 (brainwallet-style), utf8 bytes BE/LE as integer, and direct
decimal/hex integer for numeric strings. Scalars are deduplicated,
reduced mod N, zero dropped, then checked against the target pubkey x
(Jacobian arithmetic; x-match confirmed via tools/verify.py parity).

Small-scalar range [1, 200000] is checked by incremental Jacobian
addition of G (one add per step, no modular inverses), NOT by calling
verify.pubkey_compressed per candidate: that affine double-and-add
does ~256 inversions per key, i.e. ~51M inversions for 200k keys
(hours in pure Python). Jacobian incremental is ~15 modular
multiplications per step (~3M total), estimated 1-5 s on CI; the
hash family is estimated at order 10^4 unique scalars x ~384 Jacobian
ops, estimated under ~30 s. Estimates only; CI prints no timings.
"""
import hashlib
import os
import sys
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
import verify  # noqa: E402

P, N, G = verify.P, verify.N, verify.G
TARGET_X = int(verify.TARGET_PUB[2:], 16)
SMALL_MAX = 200000

# --- Jacobian arithmetic (a=0), addend always affine G -------------------
# Point (X, Y, Z); affine x = X/Z^2, y = Y/Z^3. Infinity is None.

def jac_double(pt):
    if pt is None:
        return None
    x, y, z = pt
    if y == 0:
        return None
    a = x * x % P
    b = y * y % P
    c = b * b % P
    d = 2 * ((x + b) * (x + b) - a - c) % P          # 4*x*y^2
    e = 3 * a % P
    f = e * e % P
    x3 = (f - 2 * d) % P
    y3 = (e * (d - x3) - 8 * c) % P
    z3 = 2 * y * z % P
    return (x3, y3, z3)


def jac_add_g(pt):
    """Jacobian point + affine generator G."""
    if pt is None:
        return (G[0], G[1], 1)
    x, y, z = pt
    zz = z * z % P
    u2 = G[0] * zz % P
    s2 = G[1] * z % P * zz % P
    h = (u2 - x) % P
    r = 2 * (s2 - y) % P
    if h == 0:
        return jac_double(pt) if r == 0 else None
    hh = h * h % P
    i = 4 * hh % P
    j = h * i % P
    v = x * i % P
    x3 = (r * r - j - 2 * v) % P
    y3 = (r * (v - x3) - 2 * y * j) % P
    z3 = ((z + h) * (z + h) - zz - hh) % P * z % P   # 2*z*h
    return (x3, y3, z3)


def jac_mul_g(k):
    """k*G by MSB double-and-add (addend is affine G)."""
    pt = None
    for bit in bin(k)[2:]:
        pt = jac_double(pt)
        if bit == "1":
            pt = jac_add_g(pt)
    return pt


def x_matches(pt):
    if pt is None:
        return False
    x, _y, z = pt
    return x == TARGET_X * (z * z % P) % P


def is_hit(k):
    """x-match first (cheap); parity confirmed by the oracle."""
    return x_matches(jac_mul_g(k)) and \
        verify.pubkey_compressed(k) == verify.TARGET_PUB


def self_test():
    # Ties Jacobian code to the oracle before any candidate is trusted.
    assert verify.pubkey_compressed(1)[2:] == format(G[0], "064x")
    two_g_x = "c6047f9441ed7d6d3045406e95c07cd85c778e4b8cef3ca7abac09b95c709ee5"
    assert verify.pubkey_compressed(2)[2:] == two_g_x
    pt = None
    for k in range(1, 51):                            # incremental vs mul
        pt = jac_add_g(pt)
        assert x_matches(pt) == x_matches(jac_mul_g(k))
        assert pt[0] * pow(jac_mul_g(k)[2], 2, P) % P == \
            jac_mul_g(k)[0] * pow(pt[2], 2, P) % P
    print("self_test: ok")


# --- Corpus (transcribed from PUZZLE.md / HINTS.md / agent-024) ----------

AUTHOR_DATES = [
    "2024-12-21", "2024-12-22", "2025-01-01", "2025-01-02", "2025-01-04",
    "2025-01-05", "2025-01-06", "2025-01-09", "2025-01-13", "2026-02-13",
    "2026-03-01", "2026-11-16", "2026-11-21", "2026-11-24", "2026-11-27",
    "2026-12-08", "2026-12-09", "2026-12-11",
]
ONCHAIN_DATES = ["2021-01-05", "2021-10-20", "2024-11-28", "2026-12-10"]

STATUS_IDS = [
    1870319691295764655, 1870866790752141328, 1874575103230652759,
    1874632897459871930, 1875410257754882121, 1875574373853360303,
    1875737695177339343, 1875982446598181044, 1876302447796486163,
    1876302952450883586, 1877378647050338548, 1878634169410203733,
    1878635172754788512, 2022387091565613567, 2027938957112279215,
    2122181658984284485, 2122360200921550936, 2122436606015713739,
    2124012727668748461, 2125092863038124541, 2125356189613781186,
    2126384850781475133, 2130391382930112544, 2130427801325154716,
    2130433759522791891, 2130463673206616566, 2130716105316642937,
    2131392651085906022,
]
AUTHOR_ID = 1478800308889395208

ARCHIVE_DATETIMES = [  # archive_date fields in sources/*.md (UTC)
    "2025-01-01T21:55:07Z", "2025-01-02T01:44:46Z", "2025-01-04T05:13:43Z",
    "2025-01-04T16:05:51Z", "2025-01-05T02:54:50Z", "2025-01-05T19:07:23Z",
    "2025-01-06T16:18:58Z", "2025-01-13T02:44:23Z", "2025-01-13T02:48:23Z",
    "2026-02-13T19:07:11Z", "2026-03-01T02:48:19Z", "2026-11-16T21:08:14Z",
    "2026-11-27T18:37:09Z", "2026-12-08T22:22:23Z", "2026-12-08T22:46:04Z",
]

OBVIOUS = [
    "9vw04", "9VW04", "9vwo4", "40wv9", "904", "0405", "405", "0.02",
    "0.0202076", "0.02547616", "$2,000.00", "2000", "200000", "100000",
    "2020760", "1928356", "92404", "2547616", "20760", "100", "5", "2",
    "9", "4", "0", "1", "21", "50", "525", "1050", "26", "36", "52",
    "51", "42", "20", "25", "6", "7", "11", "32",
    "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v",
    "039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b",
    "9d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b",
    "GemfinderOfX", "@GemfinderOfX", "gemfinderofx", "IrrationalLibs",
    "******9vw04********************9vw04",
]

MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]


def date_strings(iso):
    y, m, d = (int(t) for t in iso.split("-"))
    dt = datetime(y, m, d, tzinfo=timezone.utc)
    epoch = int(dt.timestamp())
    mon, mon3 = MONTHS[m - 1], MONTHS[m - 1][:3]
    return {
        iso, f"{y:04d}{m:02d}{d:02d}", f"{d:02d}-{m:02d}-{y:04d}",
        f"{d:02d}{m:02d}{y:04d}", f"{m:02d}-{d:02d}-{y:04d}",
        f"{m:02d}{d:02d}{y:04d}", f"{y:04d}/{m:02d}/{d:02d}",
        f"{d:02d}/{m:02d}/{y:04d}", f"{m:02d}/{d:02d}/{y:04d}",
        f"{y:04d}.{m:02d}.{d:02d}", f"{d:02d}.{m:02d}.{y:04d}",
        f"{y % 100:02d}{m:02d}{d:02d}", f"{d:02d}{m:02d}{y % 100:02d}",
        f"{m:02d}{d:02d}{y % 100:02d}", f"{y:04d}-{m:02d}",
        f"{d} {mon} {y}", f"{mon} {d} {y}", f"{mon} {d}, {y}",
        f"{d} {mon3} {y}", f"{mon3} {d} {y}", f"{mon3} {d}, {y}",
        str(epoch), str(epoch * 1000), format(epoch, "x"),
        f"{y}{m}{d}", f"{d}{m}{y}",
    }


def datetime_strings(dt):
    """dt: aware UTC datetime (may carry milliseconds)."""
    delta = dt - datetime(1970, 1, 1, tzinfo=timezone.utc)
    epoch_ms = (delta.days * 86400 + delta.seconds) * 1000 \
        + delta.microseconds // 1000
    epoch_s = epoch_ms // 1000
    base = dt.strftime("%Y-%m-%dT%H:%M:%S")
    return {
        base + "Z", base, dt.strftime("%Y-%m-%d %H:%M:%S"),
        dt.strftime("%Y-%m-%d %H:%M"), dt.strftime("%Y%m%d%H%M%S"),
        dt.strftime("%Y%m%d%H%M"), dt.strftime("%d%m%Y%H%M%S"),
        dt.strftime("%H:%M"), dt.strftime("%H%M"), dt.strftime("%H:%M:%S"),
        dt.strftime("%H%M%S"), str(epoch_s), str(epoch_ms),
        format(epoch_s, "x"), f"{base}.{epoch_ms % 1000:03d}Z",
        dt.strftime("%Y-%m-%dT%H:%M") + "Z",
    }


def snowflake_dt(status_id):
    ms = (status_id >> 22) + 1288834974657  # agent-029 decode
    return datetime(1970, 1, 1, tzinfo=timezone.utc) \
        + timedelta(milliseconds=ms)


def build_base_strings():
    families = {}
    dates = set()
    for iso in AUTHOR_DATES + ONCHAIN_DATES:
        dates |= date_strings(iso)
    families["dates"] = dates

    dts = set()
    for sid in STATUS_IDS:
        dts |= datetime_strings(snowflake_dt(sid))
    for iso in ARCHIVE_DATETIMES:
        dts |= datetime_strings(
            datetime.strptime(iso, "%Y-%m-%dT%H:%M:%SZ")
            .replace(tzinfo=timezone.utc))
    # Recorded original minute + its UTC-5 screenshot rendering.
    dts |= datetime_strings(datetime(2024, 12, 21, 4, 5,
                                     tzinfo=timezone.utc))
    dts |= datetime_strings(datetime(2024, 12, 20, 23, 5,
                                     tzinfo=timezone.utc))
    families["datetimes"] = dts

    ids = set()
    for sid in STATUS_IDS + [AUTHOR_ID]:
        ids |= {str(sid), format(sid, "x"), format(sid, "X"),
                f"https://x.com/GemfinderOfX/status/{sid}",
                f"x.com/GemfinderOfX/status/{sid}",
                f"https://twitter.com/GemfinderOfX/status/{sid}",
                str(sid >> 22), str(sid & 0x3FFFFF)}
    families["ids"] = ids
    families["obvious"] = set(OBVIOUS)

    core = {"9vw04", "2024-12-21", "20241221", "2024-12-21T04:05:00Z",
            "2024-12-21T04:05Z", "0405", str(STATUS_IDS[0]),
            "2021-01-05", "2021-10-20", "2024-11-28", "GemfinderOfX",
            "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v"}
    affixed = set()
    for c in core:
        for affix in ("9vw04", "GemfinderOfX", "@GemfinderOfX",
                      "bitcoin", "Bitcoin"):
            for sep in ("", "-", "_", " ", ":"):
                affixed.add(affix + sep + c)
                affixed.add(c + sep + affix)
    families["affixed_core"] = affixed
    return families


def scalars_from(strings):
    scalars = set()
    for s in strings:
        variants = {s, s[::-1], s.lower(), s.upper()}
        for v in variants:
            raw = v.encode()
            scalars.add(int.from_bytes(hashlib.sha256(raw).digest(), "big"))
            scalars.add(int.from_bytes(
                hashlib.sha256(hashlib.sha256(raw).digest()).digest(), "big"))
            scalars.add(int.from_bytes(hashlib.sha1(raw).digest(), "big"))
            scalars.add(int.from_bytes(hashlib.md5(raw).digest(), "big"))
            scalars.add(int.from_bytes(raw, "big"))
            scalars.add(int.from_bytes(raw, "little"))
            if v.isdigit():
                scalars.add(int(v))
            try:
                scalars.add(int(v, 16))
            except ValueError:
                pass
    return {k % N for k in scalars} - {0}


def main():
    self_test()
    total_checked = 0
    total_hits = 0
    seen = set()
    for name, strings in sorted(build_base_strings().items()):
        scalars = scalars_from(strings) - seen
        seen |= scalars
        hits = sum(1 for k in scalars if is_hit(k))
        print(f"{name}: base_strings={len(strings)} "
              f"new_unique_scalars={len(scalars)} hits={hits}")
        total_checked += len(scalars)
        total_hits += hits

    # Small-scalar brute [1, SMALL_MAX], incremental Jacobian addition.
    pt = None
    small_hits = 0
    for k in range(1, SMALL_MAX + 1):
        pt = jac_add_g(pt)
        if x_matches(pt) and verify.pubkey_compressed(k) == verify.TARGET_PUB:
            small_hits += 1
    print(f"small_range: checked={SMALL_MAX} hits={small_hits}")
    total_checked += SMALL_MAX
    total_hits += small_hits
    print(f"total: checked={total_checked} hits={total_hits}")


if __name__ == "__main__":
    main()
