#!/usr/bin/env python3
"""Seat 335: hint-media provenance census (CI only, not run locally).

Question: are the hint media author-made or stock/meme reposts, as far
as container metadata + encoder fingerprints can tell? Files:
  assets/bingo.mp4, assets/rainbow.mp4      (GIF hints, X-served MP4)
  assets/chains.jpg, assets/shanks.jpg,
  assets/table.jpg                          (JPEG hints)
  assets/puzzle.jpg                         (comparator only: same
    downstream pipeline? Its quantisation fingerprint is seat 332's,
    not re-litigated here.)

Null first (pre-registered): these are X-served derivatives, not author
originals (sources/*.md). X strips/re-encodes, so the null prediction
is: JPEGs carry no APP1 (EXIF/XMP) and no COM, MP4s carry a uniform
transcoder box skeleton with zeroed/plausible-but-generic timestamps
and no encoder-name atom. Under that null, metadata absence is
predicted by BOTH origin hypotheses (author-made and stock/meme), so
its likelihood ratio for origin is ~1. Only deviations are informative:
surviving rich metadata, or a skeleton that differs between files of
the same era/format. Interpretation rules + priced LRs:
experiments/batch-34/agent-335.md.

Output discipline: counts, sizes, durations, dimensions, and
field/box/marker/brand/tag NAMES only. No metadata values (no EXIF
values, no encoder strings, no comment text, no timestamps beyond a
zero/nonzero class), no hashes, no pixel/sample data. Candidates 0.
Pure stdlib. Not run locally -- CI is the judge.
"""
import os
import struct
import sys
from collections import Counter

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
JPEGS = ["chains.jpg", "shanks.jpg", "table.jpg", "puzzle.jpg"]
MP4S = ["bingo.mp4", "rainbow.mp4"]
CAP = 20000
OPS = 0


def tick(n=1):
    global OPS
    OPS += n
    assert OPS <= CAP, "op cap exceeded: %d > %d" % (OPS, CAP)


# ---------------------------------------------------------------- JPEG
SOF = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
       0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}
MARKER_NAMES = {0xC4: "DHT", 0xC8: "JPG", 0xCC: "DAC", 0xDA: "SOS",
                0xDB: "DQT", 0xDC: "DNL", 0xDD: "DRI", 0xDE: "DHP",
                0xDF: "EXP", 0xFE: "COM", 0x01: "TEM"}
for _m in SOF:
    MARKER_NAMES[_m] = "SOF%d" % (_m - 0xC0)
for _m in range(0xE0, 0xF0):
    MARKER_NAMES[_m] = "APP%d" % (_m - 0xE0)
SIGNATURES = [b"Lavf", b"x264", b"HandBrake", b"FFmpeg", b"imgflip",
              b"Adobe", b"Photoshop", b"GIMP", b"Canva", b"Exif",
              b"JFIF", b"ICC_PROFILE"]


def app_class(marker, payload):
    """Classify an APPn payload by its identifier field name only."""
    if marker == 0xE0 and payload[:5] == b"JFIF\x00":
        return "JFIF"
    if marker == 0xE0 and payload[:5] == b"JFXX\x00":
        return "JFXX"
    if marker == 0xE1 and payload[:6] == b"Exif\x00\x00":
        return "EXIF"
    if marker == 0xE1 and payload[:29] == b"http://ns.adobe.com/xap/1.0/":
        return "XMP"
    if marker == 0xE2 and payload[:12] == b"ICC_PROFILE\x00":
        return "ICC"
    if marker == 0xE2 and payload[:4] == b"MPF\x00":
        return "MPF"
    return "APPn-other"


def exif_tag_ids(payload):
    """Tag IDs (field names) in IFD0 only; values never read out.

    Returns (sorted_tag_id_hex_list, parse_error_count). Bounds-checked;
    any inconsistency is counted, never raised.
    """
    try:
        tiff = payload[6:]
        if len(tiff) < 8:
            return [], 1
        order = tiff[:2]
        if order == b"II":
            en = "<"
        elif order == b"MM":
            en = ">"
        else:
            return [], 1
        magic, ifd0 = struct.unpack(en + "HI", tiff[2:8])
        if magic != 42 or ifd0 + 2 > len(tiff):
            return [], 1
        (n,) = struct.unpack(en + "H", tiff[ifd0:ifd0 + 2])
        tick(n)
        if n > 512 or ifd0 + 2 + 12 * n > len(tiff):
            return [], 1
        tags = []
        for k in range(n):
            off = ifd0 + 2 + 12 * k
            (tag,) = struct.unpack(en + "H", tiff[off:off + 2])
            tags.append("%04x" % tag)
        return sorted(tags), 0
    except Exception:
        return [], 1


def jpeg_census(name, data):
    """Pre-SOS marker census. Returns a summary dict (counts/names)."""
    out = {"file": name, "bytes": len(data), "soi": data[:2] == b"\xff\xd8"}
    if not out["soi"]:
        out["parse_errors"] = 1
        return out
    counts, seg_bytes, app_classes = Counter(), Counter(), Counter()
    dims = comps = sampling = sof_kind = None
    dqt = {"tables": 0, "ids": [], "precisions": Counter(),
           "entry_sum": 0, "entry_min": None, "entry_max": None}
    dht = {"tables": 0, "class_id": []}
    dri = None
    exif_tags, exif_errors = [], 0
    jfif_version = None
    i, sos_at, errors = 2, None, 0
    while i < len(data) - 1:
        tick()
        if data[i] != 0xFF:
            errors += 1
            break
        j = i + 1
        while j < len(data) and data[j] == 0xFF:  # padding fill bytes
            j += 1
        if j >= len(data):
            errors += 1
            break
        marker = data[j]
        if marker == 0x00 or marker == 0xD8:  # stuffed / repeated SOI
            errors += 1
            break
        mname = MARKER_NAMES.get(marker, "M%02X" % marker)
        counts[mname] += 1
        if marker == 0xD9:  # EOI before SOS: header-only file
            i = j + 1
            break
        if marker == 0x01 or 0xD0 <= marker <= 0xD7:  # standalone
            i = j + 1
            continue
        if j + 3 > len(data):
            errors += 1
            break
        (length,) = struct.unpack(">H", data[j + 1:j + 3])
        if length < 2 or j + 1 + length > len(data):
            errors += 1
            break
        payload = data[j + 3:j + 1 + length]
        seg_bytes[mname] += length + 2
        if marker == 0xDA:  # SOS: entropy data follows, census stops
            sos_at = i
            i = j + 1 + length
            break
        if 0xE0 <= marker <= 0xEF:
            cls = app_class(marker, payload)
            app_classes[cls] += 1
            if cls == "JFIF" and len(payload) >= 7:
                jfif_version = (payload[5], payload[6])
            if cls == "EXIF":
                tags, err = exif_tag_ids(payload)
                exif_tags.extend(tags)
                exif_errors += err
        elif marker in SOF and len(payload) >= 6:
            sof_kind = mname
            h, w = struct.unpack(">HH", payload[1:5])
            dims, comps = (w, h), payload[5]
            sampling = []
            for k in range(comps):
                off = 6 + 3 * k
                if off + 2 < len(payload):
                    hv = payload[off + 1]
                    sampling.append((hv >> 4, hv & 15))
        elif marker == 0xDB:  # DQT: aggregate entry stats only
            p = 0
            while p < len(payload):
                pq, tq = payload[p] >> 4, payload[p] & 15
                step = 128 if pq else 64
                vals = payload[p + 1:p + 1 + step]
                if len(vals) < step:
                    errors += 1
                    break
                tick(64)
                if pq:
                    entries = [struct.unpack(">H", vals[2 * k:2 * k + 2])[0]
                               for k in range(64)]
                else:
                    entries = list(vals)
                dqt["tables"] += 1
                dqt["ids"].append(tq)
                dqt["precisions"][pq] += 1
                dqt["entry_sum"] += sum(entries)
                lo, hi = min(entries), max(entries)
                dqt["entry_min"] = lo if dqt["entry_min"] is None \
                    else min(dqt["entry_min"], lo)
                dqt["entry_max"] = hi if dqt["entry_max"] is None \
                    else max(dqt["entry_max"], hi)
                p += 1 + step
        elif marker == 0xC4:  # DHT
            p = 0
            while p + 17 <= len(payload):
                dht["tables"] += 1
                dht["class_id"].append((payload[p] >> 4, payload[p] & 15))
                nsym = sum(payload[p + 1:p + 17])
                tick(16)
                p += 17 + nsym
            if p != len(payload):
                errors += 1
        elif marker == 0xDD and len(payload) >= 2:  # DRI
            (dri,) = struct.unpack(">H", payload[:2])
        i = j + 1 + length
    header = data[:sos_at] if sos_at is not None else data
    sig = {s.decode(): header.count(s) for s in SIGNATURES
           if header.count(s)}
    tick(len(SIGNATURES))
    eoi = data.rfind(b"\xff\xd9")
    out.update({
        "parse_errors": errors, "segments": dict(sorted(counts.items())),
        "segment_bytes": dict(sorted(seg_bytes.items())),
        "app_classes": dict(sorted(app_classes.items())),
        "jfif_version": jfif_version, "sof": sof_kind, "dims": dims,
        "components": comps, "sampling": sampling, "dri": dri,
        "dqt_tables": dqt["tables"], "dqt_ids": sorted(dqt["ids"]),
        "dqt_precisions": dict(sorted(dqt["precisions"].items())),
        "dqt_entry_sum": dqt["entry_sum"],
        "dqt_entry_min": dqt["entry_min"],
        "dqt_entry_max": dqt["entry_max"],
        "dht_tables": dht["tables"],
        "dht_class_id": sorted(dht["class_id"]),
        "exif_tag_ids": sorted(exif_tags), "exif_errors": exif_errors,
        "header_signatures": sig,
        "entropy_bytes": (len(data) - i) if sos_at is not None else 0,
        "trailing_after_eoi": (len(data) - eoi - 2) if eoi >= 0 else None,
        "rich_metadata": bool(app_classes.get("EXIF")
                              or app_classes.get("XMP")
                              or counts.get("COM")),
        "skeleton": tuple(sorted(counts.items())),
    })
    return out


# ----------------------------------------------------------------- MP4
CONTAINERS = {b"moov", b"trak", b"mdia", b"minf", b"stbl", b"udta",
              b"edts", b"dinf", b"mvex", b"moof", b"traf"}
VISUAL = {b"avc1", b"hvc1", b"mp4v", b"av01", b"vp09"}


def box_name(raw):
    try:
        s = raw.decode("ascii")
        if all(32 <= ord(c) < 127 for c in s):
            return s
    except UnicodeDecodeError:
        pass
    return "hex:" + raw.hex()


def walk_boxes(data, start, end, depth, acc):
    """Recursive box census over data[start:end]; names/counts only."""
    i = start
    while i + 8 <= end:
        tick()
        (size,) = struct.unpack(">I", data[i:i + 4])
        raw_type = data[i + 4:i + 8]
        header = 8
        if size == 1:
            if i + 16 > end:
                acc["errors"] += 1
                return
            (size,) = struct.unpack(">Q", data[i + 8:i + 16])
            header = 16
        elif size == 0:
            size = end - i
        if size < header or i + size > end:
            acc["errors"] += 1
            return
        name = box_name(raw_type)
        acc["counts"][name] += 1
        acc["sizes"][name] += size
        if depth == 0:
            acc["top_order"].append(name)
            if raw_type == b"mdat":
                acc["mdat_ranges"].append((i + header, i + size))
        payload = data[i + header:i + size]
        if raw_type == b"ftyp" and len(payload) >= 8:
            acc["major_brand"] = box_name(payload[0:4])
            acc["minor_version"] = struct.unpack(">I", payload[4:8])[0]
            acc["brands"] = sorted(
                box_name(payload[k:k + 4])
                for k in range(8, len(payload) - 3, 4))
        elif raw_type in (b"mvhd", b"mdhd", b"tkhd"):
            parse_timed_header(raw_type, payload, acc)
        elif raw_type == b"hdlr" and len(payload) >= 12:
            acc["handlers"].append(box_name(payload[8:12]))
        elif raw_type == b"stsd":
            parse_stsd(payload, acc)
        elif raw_type == b"stsz" and len(payload) >= 12:
            sample_size, sample_count = struct.unpack(">II", payload[4:12])
            acc["sample_counts"].append(sample_count)
            acc["uniform_sample_size"] = sample_size
        elif raw_type in (b"stts", b"stss", b"stco", b"co64",
                          b"ctts") and len(payload) >= 8:
            (n,) = struct.unpack(">I", payload[4:8])
            acc["entry_counts"][name] = acc["entry_counts"].get(name, 0) + n
        if raw_type in CONTAINERS and depth < 8:
            walk_boxes(data, i + header, i + size, depth + 1, acc)
        elif raw_type == b"meta" and depth < 8 and len(payload) >= 4:
            walk_boxes(data, i + header + 4, i + size, depth + 1, acc)
        i += size
    if i != end:
        acc["errors"] += 1


def parse_timed_header(raw_type, p, acc):
    """mvhd/mdhd/tkhd: version, timescale/duration, time zero-classes."""
    if len(p) < 4:
        acc["errors"] += 1
        return
    version = p[0]
    acc["header_versions"][box_name(raw_type)] = version
    try:
        if version == 1:
            creation, modification = struct.unpack(">QQ", p[4:20])
            timescale, duration = struct.unpack(">IQ", p[20:32])
        else:
            creation, modification, timescale, duration = \
                struct.unpack(">IIII", p[4:20])
    except struct.error:
        acc["errors"] += 1
        return
    acc["time_zero_classes"].append(
        (box_name(raw_type), creation == 0, modification == 0))
    if raw_type in (b"mvhd", b"mdhd"):
        acc["timescales"].append((box_name(raw_type), timescale))
        acc["durations"].append(
            (box_name(raw_type),
             round(duration / timescale, 3) if timescale else None))
    if raw_type == b"tkhd" and len(p) >= 8:
        w, h = struct.unpack(">II", p[-8:])
        acc["track_dims"].append((w >> 16, h >> 16))


def parse_stsd(p, acc):
    """Sample-entry format names + avcC profile/level numbers."""
    if len(p) < 8:
        acc["errors"] += 1
        return
    (n,) = struct.unpack(">I", p[4:8])
    tick(n)
    i = 8
    for _ in range(n):
        if i + 8 > len(p):
            acc["errors"] += 1
            return
        (size,) = struct.unpack(">I", p[i:i + 4])
        fmt = p[i + 4:i + 8]
        if size < 8 or i + size > len(p):
            acc["errors"] += 1
            return
        acc["sample_formats"].append(box_name(fmt))
        if fmt in VISUAL:
            # VisualSampleEntry fixed fields: 78 bytes after box header.
            child = i + 8 + 78
            while child + 8 <= i + size:
                tick()
                (csize,) = struct.unpack(">I", p[child:child + 4])
                ctype = p[child + 4:child + 8]
                if csize < 8 or child + csize > i + size:
                    acc["errors"] += 1
                    break
                acc["sample_entry_children"].append(box_name(ctype))
                if ctype == b"avcC" and csize >= 12:
                    acc["avcc"] = {"config_version": p[child + 8],
                                   "profile_idc": p[child + 9],
                                   "level_idc": p[child + 11]}
                child += csize
        i += size


def mp4_census(name, data):
    acc = {"counts": Counter(), "sizes": Counter(), "top_order": [],
           "mdat_ranges": [], "errors": 0, "major_brand": None,
           "minor_version": None, "brands": [], "handlers": [],
           "header_versions": {}, "time_zero_classes": [],
           "timescales": [], "durations": [], "track_dims": [],
           "sample_counts": [], "uniform_sample_size": None,
           "entry_counts": {}, "sample_formats": [],
           "sample_entry_children": [], "avcc": None}
    walk_boxes(data, 0, len(data), 0, acc)
    # Signature scan over non-mdat bytes only (mdat = compressed video;
    # matches there would be chance, not metadata).
    masked = bytearray(data)
    for a, b in acc["mdat_ranges"]:
        masked[a:b] = b"\x00" * (b - a)
    sig = {s.decode(): bytes(masked).count(s) for s in SIGNATURES
           if bytes(masked).count(s)}
    tick(len(SIGNATURES))
    encoder_atoms = sum(acc["counts"].get(k, 0)
                        for k in ("udta", "meta", "hex:a9746f6f",
                                  "hex:a9656e63"))
    return {
        "file": name, "bytes": len(data), "parse_errors": acc["errors"],
        "top_order": acc["top_order"],
        "box_counts": dict(sorted(acc["counts"].items())),
        "box_bytes": dict(sorted(acc["sizes"].items())),
        "major_brand": acc["major_brand"],
        "minor_version": acc["minor_version"], "brands": acc["brands"],
        "handlers": acc["handlers"],
        "header_versions": acc["header_versions"],
        "time_zero_classes": acc["time_zero_classes"],
        "timescales": acc["timescales"], "durations_s": acc["durations"],
        "track_dims": acc["track_dims"],
        "sample_counts": acc["sample_counts"],
        "entry_counts": acc["entry_counts"],
        "sample_formats": acc["sample_formats"],
        "sample_entry_children": sorted(acc["sample_entry_children"]),
        "avcc": acc["avcc"], "non_mdat_signatures": sig,
        "encoder_atom_count": encoder_atoms,
        "rich_metadata": encoder_atoms > 0 or bool(sig),
        "skeleton": (tuple(acc["top_order"]), acc["major_brand"],
                     tuple(acc["brands"]), tuple(acc["handlers"]),
                     tuple(acc["sample_formats"])),
    }


# ------------------------------------------------------------- self-test
def self_test():
    # Synthetic JPEG: SOI, APP0/JFIF, APP1/EXIF (1 tag), SOF0, SOS, EOI.
    app0 = b"\xff\xe0" + struct.pack(">H", 16) + b"JFIF\x00" + bytes(9)
    tiff = b"II" + struct.pack("<HI", 42, 8) + struct.pack("<H", 1) \
        + struct.pack("<HHI", 0x010F, 2, 4) + struct.pack("<I", 0) \
        + struct.pack("<I", 0)
    exif = b"Exif\x00\x00" + tiff
    app1 = b"\xff\xe1" + struct.pack(">H", len(exif) + 2) + exif
    sof = b"\xff\xc0" + struct.pack(">H", 11) + bytes([8]) \
        + struct.pack(">HH", 4, 6) + bytes([1, 1, 0x11, 0])
    sos = b"\xff\xda" + struct.pack(">H", 8) + bytes([1, 1, 0, 0, 63, 0])
    jpg = b"\xff\xd8" + app0 + app1 + sof + sos + b"\x00\xff\x00\x11" \
        + b"\xff\xd9"
    r = jpeg_census("synthetic.jpg", jpg)
    assert r["parse_errors"] == 0, r
    assert r["dims"] == (6, 4) and r["sof"] == "SOF0", r
    assert r["app_classes"] == {"EXIF": 1, "JFIF": 1}, r
    assert r["exif_tag_ids"] == ["010f"] and r["rich_metadata"], r
    assert r["trailing_after_eoi"] == 0, r

    def box(t, payload):
        return struct.pack(">I", len(payload) + 8) + t + payload

    mvhd = box(b"mvhd", bytes(4) + struct.pack(">IIII", 0, 0, 1000, 4000)
               + bytes(80))
    mp4 = box(b"ftyp", b"isom" + struct.pack(">I", 512) + b"isomavc1") \
        + box(b"mdat", b"Lavf" + bytes(12)) \
        + box(b"moov", mvhd)
    r = mp4_census("synthetic.mp4", mp4)
    assert r["parse_errors"] == 0, r
    assert r["top_order"] == ["ftyp", "mdat", "moov"], r
    assert r["major_brand"] == "isom" and r["brands"] == ["avc1", "isom"], r
    assert r["durations_s"] == [("mvhd", 4.0)], r
    assert r["time_zero_classes"] == [("mvhd", True, True)], r
    # 'Lavf' sits inside mdat: must NOT be reported as a signature.
    assert r["non_mdat_signatures"] == {}, r
    print("self-test OK (synthetic JPEG + MP4, mdat masking)")


def main():
    self_test()
    results = {}
    for name in JPEGS + MP4S:
        path = os.path.join(ROOT, "assets", name)
        if not os.path.exists(path):
            print("NOT_RUN: assets/%s absent (archival gap)" % name)
            continue
        with open(path, "rb") as fh:
            data = fh.read()
        r = jpeg_census(name, data) if name.endswith(".jpg") \
            else mp4_census(name, data)
        results[name] = r
        for key in sorted(r):
            if key != "skeleton":
                print("%s %s=%r" % (name, key, r[key]))
    # Cross-file skeleton equality: the downstream-encoder test. Equal
    # skeletons across files = one transcoder after origin, so origin
    # is not readable from the container (null). A differing skeleton
    # is the only container-level provenance signal available.
    names = sorted(results)
    pairs = equal = 0
    for a in range(len(names)):
        for b in range(a + 1, len(names)):
            if names[a].rsplit(".", 1)[1] != names[b].rsplit(".", 1)[1]:
                continue
            pairs += 1
            same = results[names[a]]["skeleton"] == \
                results[names[b]]["skeleton"]
            equal += same
            print("skeleton_equal %s vs %s = %s"
                  % (names[a], names[b], same))
    rich = sum(1 for r in results.values() if r.get("rich_metadata"))
    errors = sum(r.get("parse_errors", 0) for r in results.values())
    print("files=%d same_format_pairs=%d skeleton_equal_pairs=%d "
          "rich_metadata_files=%d parse_errors=%d"
          % (len(results), pairs, equal, rich, errors))
    assert errors == 0, "parse errors: census incomplete, see above"
    print("ops=%d cap=%d candidates=0 hits=0" % (OPS, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
