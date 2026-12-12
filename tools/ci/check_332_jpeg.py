"""Seat 332 verifier: JPEG quantisation/encoder fingerprint, assets/*.jpg.

Pure stdlib marker parser (no PIL). Counts and hashes only: no quant
table values, pixel data, candidate, or key material is printed.
CI is the judge; not run locally by author.

Claims under test (experiments/batch-34/agent-332.md, anchored to the
seat-010 measurements this script re-derives from the bytes):
  * All four assets share one encoder fingerprint bundle: JFIF 1.01
    APP0, progressive SOF2, 8-bit, sampling 0x22/0x11/0x11 (4:2:0),
    10 SOS scans with an identical scan script, byte-identical DQT0
    and DQT1, no DRI/restart markers, no APP1 (EXIF/XMP), no APP13,
    no APP14 (Adobe), no COM, EOI last with 0 trailing bytes.
  * Only puzzle.jpg carries an APP2 ICC_PROFILE segment.
  * DQT0 min/max = 4/31, DQT1 min/max = 5/32, chroma cap count >= 40
    (flat, capped custom tables).
  * Neither table is an exact libjpeg/IJG Annex-K quality scaling at
    any quality 1..100 (exact-match count 0 for each table and joint);
    best-fit L1/Linf distances are reported as counts.
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ASSETS = {
    "puzzle.jpg": {"bytes": 337346, "w": 1155, "h": 1224,
                   "sha16": "bbcc87598a9a0122", "app2": 1},
    "table.jpg": {"bytes": 75172, "w": 1402, "h": 1122,
                  "sha16": "318cbca20201ec93", "app2": 0},
    "chains.jpg": {"bytes": 28772, "w": 550, "h": 212,
                   "sha16": "b22fdabd4f85470a", "app2": 0},
    "shanks.jpg": {"bytes": 45880, "w": 500, "h": 542,
                   "sha16": "11a3662a732c212b", "app2": 0},
}

# IJG Annex K base tables, raster order (public standard example tables).
ANNEX_K_LUMA = [
    16, 11, 10, 16, 24, 40, 51, 61,
    12, 12, 14, 19, 26, 58, 60, 55,
    14, 13, 16, 24, 40, 57, 69, 56,
    14, 17, 22, 29, 51, 87, 80, 62,
    18, 22, 37, 56, 68, 109, 103, 77,
    24, 35, 55, 64, 81, 104, 113, 92,
    49, 64, 78, 87, 103, 121, 120, 101,
    72, 92, 95, 98, 112, 100, 103, 99,
]
ANNEX_K_CHROMA = [
    17, 18, 24, 47, 99, 99, 99, 99,
    18, 21, 26, 66, 99, 99, 99, 99,
    24, 26, 56, 99, 99, 99, 99, 99,
    47, 66, 99, 99, 99, 99, 99, 99,
    99, 99, 99, 99, 99, 99, 99, 99,
    99, 99, 99, 99, 99, 99, 99, 99,
    99, 99, 99, 99, 99, 99, 99, 99,
    99, 99, 99, 99, 99, 99, 99, 99,
]

checks = 0


def check(cond, msg):
    global checks
    checks += 1
    if not cond:
        raise AssertionError(msg)


def zigzag_order():
    """Raster indices in JPEG zigzag scan order (DQT storage order)."""
    order = []
    for s in range(15):
        diag = [(x, s - x) for x in range(8) if 0 <= s - x < 8]
        if s % 2 == 0:
            diag.reverse()
        order.extend(y * 8 + x for x, y in diag)
    assert len(order) == 64 and sorted(order) == list(range(64))
    return order


def libjpeg_scaled(base_raster, quality):
    """IJG jpeg_set_quality scaling, returned in zigzag storage order."""
    q = max(1, min(100, quality))
    scale = 5000 // q if q < 50 else 200 - 2 * q
    scaled = [max(1, min(255, (v * scale + 50) // 100)) for v in base_raster]
    return tuple(scaled[i] for i in zigzag_order())


def parse_jpeg(data):
    check(data[:2] == b"\xff\xd8", "missing SOI")
    pos = 2
    markers = []
    app_counts = {}
    dqt = {}
    dht_segments = 0
    dht_hashes = []
    sof = None
    sos_headers = []
    dri_count = 0
    rst_count = 0
    com_count = 0
    jfif = None
    icc_lengths = []
    trailing = None
    while pos < len(data):
        check(data[pos] == 0xFF, f"expected marker at {pos}")
        marker = data[pos + 1]
        while marker == 0xFF:  # padding fill bytes
            pos += 1
            marker = data[pos + 1]
        check(marker != 0x00, "stuffed byte outside scan data")
        markers.append(marker)
        if marker == 0xD9:  # EOI
            trailing = len(data) - (pos + 2)
            pos += 2
            break
        if marker == 0x01 or 0xD0 <= marker <= 0xD7:  # standalone
            pos += 2
            continue
        seg_len = int.from_bytes(data[pos + 2:pos + 4], "big")
        check(seg_len >= 2 and pos + 2 + seg_len <= len(data),
              f"bad segment length at {pos}")
        payload = data[pos + 4:pos + 2 + seg_len]
        if 0xE0 <= marker <= 0xEF:
            app_counts[marker] = app_counts.get(marker, 0) + 1
            if marker == 0xE0:
                check(payload[:5] == b"JFIF\x00", "APP0 not JFIF")
                jfif = {
                    "version": [payload[5], payload[6]],
                    "units": payload[7],
                    "xdensity": int.from_bytes(payload[8:10], "big"),
                    "ydensity": int.from_bytes(payload[10:12], "big"),
                    "thumb": [payload[12], payload[13]],
                }
            if marker == 0xE2 and payload[:12] == b"ICC_PROFILE\x00":
                icc_lengths.append(seg_len)
        elif marker == 0xDB:  # DQT, possibly several tables
            off = 0
            while off < len(payload):
                pq, tq = payload[off] >> 4, payload[off] & 0x0F
                off += 1
                if pq == 0:
                    vals = tuple(payload[off:off + 64])
                    off += 64
                else:
                    vals = tuple(
                        int.from_bytes(payload[off + 2 * i:off + 2 * i + 2],
                                       "big") for i in range(64))
                    off += 128
                check(len(vals) == 64, "short DQT")
                check(tq not in dqt, "duplicate DQT id")
                dqt[tq] = (pq, vals)
            check(off == len(payload), "DQT payload not consumed exactly")
        elif marker == 0xC4:  # DHT, possibly several tables
            dht_segments += 1
            dht_hashes.append(hashlib.sha256(payload).hexdigest()[:16])
            off = 0
            while off < len(payload):
                counts = payload[off + 1:off + 17]
                check(len(counts) == 16, "short DHT counts")
                off += 17 + sum(counts)
            check(off == len(payload), "DHT payload not consumed exactly")
        elif marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                        0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):  # SOFn
            ncomp = payload[5]
            comps = [(payload[6 + 3 * i], payload[7 + 3 * i],
                      payload[8 + 3 * i]) for i in range(ncomp)]
            sof = {
                "marker": marker,
                "precision": payload[0],
                "h": int.from_bytes(payload[1:3], "big"),
                "w": int.from_bytes(payload[3:5], "big"),
                "components": ncomp,
                "sampling": [c[1] for c in comps],
                "quant_ids": [c[2] for c in comps],
            }
        elif marker == 0xDD:  # DRI
            dri_count += 1
        elif marker == 0xFE:  # COM
            com_count += 1
        elif marker == 0xDA:  # SOS: header, then entropy-coded data
            ns = payload[0]
            check(len(payload) == 1 + 2 * ns + 3, "bad SOS header size")
            sos_headers.append(tuple(payload))
            i = pos + 2 + seg_len
            while i < len(data):
                if data[i] != 0xFF:
                    i += 1
                    continue
                nxt = data[i + 1]
                if nxt == 0x00:  # stuffed FF
                    i += 2
                elif 0xD0 <= nxt <= 0xD7:  # restart marker
                    rst_count += 1
                    i += 2
                elif nxt == 0xFF:  # fill
                    i += 1
                else:
                    break
            pos = i
            continue
        pos += 2 + seg_len
    check(trailing is not None, "no EOI found")
    return {
        "markers": markers,
        "app_counts": app_counts,
        "dqt": dqt,
        "dht_segments": dht_segments,
        "dht_hashes": dht_hashes,
        "sof": sof,
        "sos_headers": sos_headers,
        "dri_count": dri_count,
        "rst_count": rst_count,
        "com_count": com_count,
        "jfif": jfif,
        "icc_lengths": icc_lengths,
        "trailing": trailing,
    }


def table_stats(vals):
    return {
        "sha16": hashlib.sha256(bytes(vals)).hexdigest()[:16],
        "min": min(vals),
        "max": max(vals),
        "distinct": len(set(vals)),
        "count_at_max": sum(1 for v in vals if v == max(vals)),
        "count_at_min": sum(1 for v in vals if v == min(vals)),
        "sum": sum(vals),
    }


def libjpeg_fit(vals, base):
    """Exact-match count and best distances over qualities 1..100."""
    exact = 0
    best = None
    for q in range(1, 101):
        cand = libjpeg_scaled(base, q)
        if cand == vals:
            exact += 1
        l1 = sum(abs(a - b) for a, b in zip(vals, cand))
        linf = max(abs(a - b) for a, b in zip(vals, cand))
        if best is None or l1 < best["l1"]:
            best = {"quality": q, "l1": l1, "linf": linf}
    return {"exact_matches_q1_100": exact, "best_by_l1": best}


def main():
    report = {"files": {}}
    parsed = {}
    for name, exp in ASSETS.items():
        data = (ROOT / "assets" / name).read_bytes()
        sha16 = hashlib.sha256(data).hexdigest()[:16]
        check(len(data) == exp["bytes"], f"{name} byte count drift")
        check(sha16 == exp["sha16"], f"{name} sha16 drift")
        p = parse_jpeg(data)
        parsed[name] = p
        sof = p["sof"]
        check(sof is not None and sof["marker"] == 0xC2,
              f"{name} not progressive SOF2")
        check(sof["precision"] == 8 and sof["components"] == 3,
              f"{name} precision/components drift")
        check((sof["w"], sof["h"]) == (exp["w"], exp["h"]),
              f"{name} dimensions drift")
        check(sof["sampling"] == [0x22, 0x11, 0x11],
              f"{name} sampling not 4:2:0")
        check(p["jfif"] == {"version": [1, 1], "units": 0, "xdensity": 72,
                            "ydensity": 72, "thumb": [0, 0]},
              f"{name} JFIF header drift")
        check(p["app_counts"].get(0xE0, 0) == 1, f"{name} APP0 count")
        check(p["app_counts"].get(0xE2, 0) == exp["app2"],
              f"{name} APP2 count drift")
        for absent in (0xE1, 0xED, 0xEE):  # EXIF/XMP, Photoshop IRB, Adobe
            check(p["app_counts"].get(absent, 0) == 0,
                  f"{name} unexpected APP{absent - 0xE0}")
        check(p["com_count"] == 0, f"{name} COM present")
        check(p["dri_count"] == 0 and p["rst_count"] == 0,
              f"{name} restart markers present")
        check(len(p["sos_headers"]) == 10, f"{name} SOS count != 10")
        check(sorted(p["dqt"]) == [0, 1], f"{name} DQT ids != 0,1")
        check(all(pq == 0 for pq, _ in p["dqt"].values()),
              f"{name} DQT precision != 8-bit")
        check(p["dht_segments"] >= 1, f"{name} no DHT")
        check(p["trailing"] == 0, f"{name} trailing bytes after EOI")
        report["files"][name] = {
            "bytes": len(data),
            "sha16": sha16,
            "w": sof["w"], "h": sof["h"],
            "sof_marker": sof["marker"],
            "sampling": sof["sampling"],
            "quant_ids": sof["quant_ids"],
            "sos_count": len(p["sos_headers"]),
            "sos_script_sha16": hashlib.sha256(
                b"|".join(bytes(h) for h in p["sos_headers"])).hexdigest()[:16],
            "marker_seq_sha16": hashlib.sha256(
                bytes(p["markers"])).hexdigest()[:16],
            "marker_count": len(p["markers"]),
            "app_counts": {str(k - 0xE0): v
                           for k, v in sorted(p["app_counts"].items())},
            "icc_segment_lengths": p["icc_lengths"],
            "dht_segments": p["dht_segments"],
            "dri_count": p["dri_count"],
            "rst_count": p["rst_count"],
            "trailing_bytes": p["trailing"],
            "dqt0": table_stats(p["dqt"][0][1]),
            "dqt1": table_stats(p["dqt"][1][1]),
        }

    # Cross-file identity: the control comparison (seat 332 section 4).
    names = list(ASSETS)
    for tid in (0, 1):
        hashes = {report["files"][n][f"dqt{tid}"]["sha16"] for n in names}
        check(len(hashes) == 1, f"DQT{tid} not identical across assets")
    scripts = {report["files"][n]["sos_script_sha16"] for n in names}
    check(len(scripts) == 1, "SOS scan script not identical across assets")
    dht_all = [h for n in names for h in parsed[n]["dht_hashes"]]
    report["cross_file"] = {
        "distinct_dqt0_hashes": 1,
        "distinct_dqt1_hashes": 1,
        "distinct_sos_scripts": 1,
        "dht_segment_hashes_total": len(dht_all),
        "dht_segment_hashes_distinct": len(set(dht_all)),
        "files_with_icc": sum(1 for n in names
                              if report["files"][n]["icc_segment_lengths"]),
    }

    # Table shape + libjpeg-family comparison (puzzle tables; identical
    # in all four files per the checks above).
    dqt0 = parsed["puzzle.jpg"]["dqt"][0][1]
    dqt1 = parsed["puzzle.jpg"]["dqt"][1][1]
    check((min(dqt0), max(dqt0)) == (4, 31), "DQT0 min/max drift")
    check((min(dqt1), max(dqt1)) == (5, 32), "DQT1 min/max drift")
    check(sum(1 for v in dqt1 if v == 32) >= 40, "chroma cap run < 40")
    fit0 = libjpeg_fit(dqt0, ANNEX_K_LUMA)
    fit1 = libjpeg_fit(dqt1, ANNEX_K_CHROMA)
    joint_exact = sum(
        1 for q in range(1, 101)
        if libjpeg_scaled(ANNEX_K_LUMA, q) == dqt0
        and libjpeg_scaled(ANNEX_K_CHROMA, q) == dqt1)
    check(fit0["exact_matches_q1_100"] == 0, "DQT0 is a libjpeg scaling")
    check(fit1["exact_matches_q1_100"] == 0, "DQT1 is a libjpeg scaling")
    check(joint_exact == 0, "table pair is a libjpeg scaling")
    check(fit0["best_by_l1"]["l1"] > 0 and fit1["best_by_l1"]["l1"] > 0,
          "zero libjpeg distance")
    report["libjpeg_annex_k"] = {
        "dqt0": fit0,
        "dqt1": fit1,
        "joint_exact_matches_q1_100": joint_exact,
    }
    report["checks"] = checks
    report["candidates_checked"] = 0
    report["hits"] = 0
    print(json.dumps(report, indent=2, sort_keys=True))
    print(f"check_332_jpeg: {checks} checks passed, hits 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
