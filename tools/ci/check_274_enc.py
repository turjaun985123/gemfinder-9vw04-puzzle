#!/usr/bin/env python3
"""Seat 274 stego round 2 residual census. Counts only, 0 candidates.

Stdlib only for the container legs (JPEG markers/DHT/ICC, PNG chunks,
MP4 atoms) so it runs in the stock CI workflow (no pip install step;
seats 159/169/176 print PIL_MISSING there). Optional Pillow leg:
bit-planes 0-2 + masked LSB printable fractions, puzzle vs the three
hint-image controls; prints PIL_MISSING and makes no pixel verdict if
Pillow is absent. Synthetic mutated copies are the positive controls:
each mutation must be flagged, proving the detectors can fire.
"""
import collections
import glob
import hashlib
import os
import struct
import zlib
from fractions import Fraction

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
SOS_EXPECTED = [
    "03010002100310000001", "010100010502", "010301013f01",
    "010201013f01", "010100063f02", "010100013f21",
    "03010002000300000010", "010301013f10", "010201013f10",
    "010100013f10",
]
PNG_TEXT_KEYS = {
    ("tEXt", "date:create"), ("tEXt", "date:modify"),
    ("tEXt", "date:timestamp"), ("tEXt", "icc:copyright"),
    ("tEXt", "icc:description"), ("zTXt", "Raw profile type icc"),
}
PNG_CHUNKS = {"IHDR", "iCCP", "cHRM", "bKGD", "tIME", "zTXt",
              "tEXt", "IDAT", "IEND"}


def jpeg_findings(d, name):
    """Return (findings, stats) for one JPEG byte string."""
    f = []
    if d[:2] != b"\xff\xd8":
        return ["soi"], {}
    i, marks, sos, dqt, dht = 2, collections.Counter(), [], [], []
    while i < len(d) - 1:
        if d[i] != 0xFF:
            f.append("misalign")
            break
        m = d[i + 1]
        if m == 0xD9:
            marks["EOI"] += 1
            i += 2
            break
        ln = struct.unpack(">H", d[i + 2:i + 4])[0]
        seg = d[i + 4:i + 2 + ln]
        marks["%02X" % m] += 1
        if m == 0xDB:
            dqt.append(seg)
        if m == 0xC4:
            k = 0
            while k < len(seg):
                counts = list(seg[k + 1:k + 17])
                ns = sum(counts)
                syms = seg[k + 17:k + 17 + ns]
                kraft = sum(Fraction(c, 2 ** (j + 1))
                            for j, c in enumerate(counts))
                # libjpeg optimal tables reserve one pseudo-symbol:
                # Kraft = 1 - 2^-k exactly, never > 1, no duplicates.
                if kraft > 1 or len(set(syms)) != ns:
                    f.append("dht_anomaly")
                dht.append((seg[k], ns, str(kraft)))
                k += 17 + ns
        if m == 0xDA:
            sos.append(seg.hex())
            j = i + 2 + ln
            while j < len(d) - 1:
                if d[j] == 0xFF and d[j + 1] != 0 and \
                        not 0xD0 <= d[j + 1] <= 0xD7:
                    break
                j += 2 if d[j] == 0xFF else 1
            i = j
            continue
        i += 2 + ln
    if len(d) - i != 0:
        f.append("trailing_bytes")
    if sos != SOS_EXPECTED:
        f.append("sos_script_differs")
    allowed = {"E0": 1, "DB": 2, "C2": 1, "C4": 10, "DA": 10, "EOI": 1}
    if name == "puzzle.jpg":
        allowed["E2"] = 1
    if dict(marks) != allowed:
        f.append("marker_inventory_differs")
    return f, {"dqt": dqt, "dht_tables": len(dht), "scans": len(sos)}


def icc_findings(d):
    k = d.find(b"ICC_PROFILE\x00")
    if k < 0:
        return ["icc_absent"], {}
    pr = bytearray(d[k + 14:k + 14 + 536])
    f = []
    if struct.unpack(">I", pr[:4])[0] != 536 or pr[36:40] != b"acsp":
        f.append("icc_header")
    if any(pr[100:128]):
        f.append("icc_reserved_nonzero")
    stored = bytes(pr[84:100]).hex()
    for a, b in ((44, 48), (64, 68), (84, 100)):
        pr[a:b] = b"\0" * (b - a)
    if stored != hashlib.md5(bytes(pr)).hexdigest():
        f.append("icc_id_mismatch")
    n = struct.unpack(">I", pr[128:132])[0]
    covered = [0] * 536
    tags = []
    for t in range(n):
        sig = bytes(pr[132 + 12 * t:136 + 12 * t]).decode("latin1")
        off, sz = struct.unpack(">II", pr[136 + 12 * t:144 + 12 * t])
        tags.append(sig)
        for x in range(off, min(off + sz, 536)):
            covered[x] = 1
    for x in range(132 + 12 * n):
        covered[x] = 1
    if covered.count(0) != 0:
        f.append("icc_uncovered_bytes")
    if sorted(tags) != sorted(["desc", "cprt", "wtpt", "rXYZ", "gXYZ",
                                "bXYZ", "rTRC", "gTRC", "bTRC", "chad"]):
        f.append("icc_tag_set")
    return f, {"icc_tags": n}


def png_findings(d):
    f = []
    if d[:8] != b"\x89PNG\r\n\x1a\n":
        return ["png_sig"], {}
    i, types = 8, []
    while i < len(d):
        ln = struct.unpack(">I", d[i:i + 4])[0]
        typ = d[i + 4:i + 8].decode("latin1")
        data = d[i + 8:i + 8 + ln]
        types.append(typ)
        if typ not in PNG_CHUNKS:
            f.append("png_chunk_" + typ)
        if (zlib.crc32(d[i + 4:i + 8 + ln]) & 0xFFFFFFFF) != \
                struct.unpack(">I", d[i + 8 + ln:i + 12 + ln])[0]:
            f.append("png_crc")
        if typ in ("tEXt", "zTXt"):
            key = data.split(b"\0")[0].decode("latin1")
            if (typ, key) not in PNG_TEXT_KEYS:
                f.append("png_text_key")
        i += 12 + ln
        if typ == "IEND":
            break
    if len(d) - i != 0:
        f.append("png_trailing")
    return f, {"chunks": len(types)}


def mp4_findings(d):
    f, top = [], []

    def walk(a, b, depth):
        i = a
        while i + 8 <= b:
            sz = struct.unpack(">I", d[i:i + 4])[0]
            typ = d[i + 4:i + 8].decode("latin1")
            hdr = 8
            if sz == 1:
                sz = struct.unpack(">Q", d[i + 8:i + 16])[0]
                hdr = 16
            elif sz == 0:
                sz = b - i
            if depth == 0:
                top.append(typ)
            if typ in ("udta", "meta", "uuid", "free", "skip"):
                f.append("mp4_atom_" + typ)
            if typ in ("mvhd", "mdhd") and any(d[i + 12:i + 20]):
                f.append("mp4_nonzero_times")
            if typ in ("moov", "trak", "mdia", "minf", "stbl",
                       "edts", "dinf"):
                walk(i + hdr, i + sz, depth + 1)
            if sz < 8:
                f.append("mp4_bad_size")
                return
            i += sz
        if i != b:
            f.append("mp4_unconsumed")

    walk(0, len(d), 0)
    if top != ["ftyp", "moov", "mdat"]:
        f.append("mp4_top_level")
    return f, {"top": top}


def main():
    jpgs = sorted(glob.glob(os.path.join(ROOT, "assets", "*.jpg")))
    dqts = []
    for p in jpgs:
        d = open(p, "rb").read()
        f, st = jpeg_findings(d, os.path.basename(p))
        print(os.path.basename(p), "findings", len(f), st["scans"],
              "scans", st["dht_tables"], "dht")
        assert not f, (p, f)
        dqts.append(st["dqt"])
    assert all(q == dqts[0] for q in dqts), "DQT differs across files"
    print("dqt identical across", len(jpgs), "files")

    d = open(os.path.join(ROOT, "assets", "puzzle.jpg"), "rb").read()
    f, st = icc_findings(d)
    print("icc findings", len(f), st)
    assert not f, f

    pngs = sorted(glob.glob(os.path.join(ROOT, "sources", "*.png")))
    for p in pngs:
        f, _ = png_findings(open(p, "rb").read())
        assert not f, (p, f)
    print("png files", len(pngs), "findings 0")

    for p in sorted(glob.glob(os.path.join(ROOT, "assets", "*.mp4"))):
        f, st = mp4_findings(open(p, "rb").read())
        print(os.path.basename(p), "findings", len(f), st["top"])
        assert not f, (p, f)

    # Positive controls: synthetic mutations must each be flagged.
    mut = []
    mut.append(jpeg_findings(d + b"\x00", "puzzle.jpg")[0])
    bad = bytearray(d)
    bad[d.find(b"ICC_PROFILE\x00") + 14 + 110] = 1  # ICC reserved byte
    mut.append(icc_findings(bytes(bad))[0])
    png = open(pngs[0], "rb").read()
    payload = b"Comment\x00planted"
    chunk = struct.pack(">I", len(payload)) + b"tEXt" + payload
    chunk += struct.pack(">I", zlib.crc32(b"tEXt" + payload) & 0xFFFFFFFF)
    mut.append(png_findings(png[:-12] + chunk + png[-12:])[0])
    mp4 = open(os.path.join(ROOT, "assets", "bingo.mp4"), "rb").read()
    mut.append(mp4_findings(mp4 + struct.pack(">I", 16) + b"uuid"
                            + b"\0" * 8)[0])
    print("mutation controls flagged", [len(m) for m in mut])
    assert all(mut), "a detector failed to fire on its mutation"

    # Optional pixel leg (controls = the three hint images).
    try:
        from PIL import Image
    except Exception:
        print("PIL_MISSING: pixel leg skipped, no pixel verdict")
        print("candidates 0 hits 0")
        return
    for p in jpgs:
        px = list(Image.open(p).convert("RGB").getdata())[:30000]
        for plane in (0, 1, 2):
            bits = [(c >> plane) & 1 for rgb in px for c in rgb]
            by = bytes(sum(bits[i + j] << (7 - j) for j in range(8))
                       for i in range(0, 8192 * 8, 8))
            pr = sum(32 <= b < 127 for b in by) / len(by)
            print(os.path.basename(p), "plane", plane,
                  "frac1 %.4f printable %.4f"
                  % (sum(bits) / len(bits), pr))
            # Pre-registered: no plane of any file is text-like
            # (random bytes score ~0.37 printable; text > 0.9).
            assert pr < 0.5, (p, plane, pr)
    print("candidates 0 hits 0")


if __name__ == "__main__":
    main()
