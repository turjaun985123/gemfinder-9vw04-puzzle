#!/usr/bin/env python3
"""Seat 176: Shanks meme image census (CI only, not run locally).

Cap 20,000 ops. Candidates 0. Verifies:
 1. assets/shanks.jpg present (else NOT_RUN, exit 0); JPEG pre-SOS
    segment census counts only, dims, EOI-at-end; APP1/COM loud.
 2. Caption census constants from visual read (words/letters/lines).
 3. Synthetic classifier self-test.
 4. If Pillow available (coordinator: pip install pillow): stride-5
    sampled census <= 100*109 = 10,900 samples: near-white/near-black/
    mid counts per horizontal third (caption bands vs face middle),
    sampled max channel spread (greyscale check, agent-010: <=2).
    Without Pillow: PIL_MISSING, no pixel verdict.
"""
import os, struct, sys
ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
IMG = os.path.join(ROOT, "assets", "shanks.jpg")
OPS = 0; CAP = 20000
CAPTION = ["THE FACE YOU MAKE", "WHEN PPL", "OVERLOOK THE OBVIOUS"]

def tick(n=1):
    global OPS; OPS += n
    assert OPS <= CAP, f"op cap exceeded {OPS}>{CAP}"

def header_census(path):
    data = open(path, "rb").read()
    assert data[:2] == b"\xff\xd8", "no SOI"
    counts, dims, i = {}, None, 2
    while i < len(data) - 1:
        tick(); assert data[i] == 0xFF, f"marker expected at {i}"
        m = data[i + 1]
        name = {0xE0:"APP0",0xE1:"APP1",0xE2:"APP2",0xDB:"DQT",
                0xC0:"SOF0",0xC2:"SOF2",0xC4:"DHT",0xFE:"COM",
                0xDA:"SOS"}.get(m, f"M{m:02X}")
        counts[name] = counts.get(name, 0) + 1
        if m == 0xDA: break
        (ln,) = struct.unpack(">H", data[i+2:i+4])
        if m in (0xC0, 0xC2):
            h, w = struct.unpack(">HH", data[i+5:i+9]); dims = (w, h)
        i += 2 + ln
    print(f"shanks.jpg bytes={len(data)} dims={dims} segments={counts} "
          f"eoi_at_end={data[-2:] == bytes([0xFF,0xD9])}")
    assert dims == (500, 542), f"dims changed: {dims}"
    assert counts.get("APP1", 0) == 0, "APP1 present: finding!"
    assert counts.get("COM", 0) == 0, "COM present: finding!"
    assert data[-2:] == bytes([0xFF, 0xD9]), "trailing bytes: finding!"
    return dims

def caption_census():
    words = [w for ln in CAPTION for w in ln.split()]
    tick(len(words))
    letters = sum(len(w) for w in words)
    print(f"caption lines={len(CAPTION)} words={len(words)} "
          f"word_lens={[len(w) for w in words]} letters={letters}")
    assert (len(CAPTION), len(words), letters) == (3, 9, 39)
    assert not any(c.isdigit() for ln in CAPTION for c in ln)

def classify(r, g, b):
    if r > 240 and g > 240 and b > 240: return "white"
    if r < 40 and g < 40 and b < 40: return "black"
    return "mid"

def self_test():
    for rgb, want in [((255,255,255),"white"),((0,0,0),"black"),
                      ((128,128,128),"mid"),((239,239,239),"mid")]:
        tick(); assert classify(*rgb) == want
    print("self-test OK (4 cases)")

def pixel_census(dims):
    try:
        from PIL import Image
    except ImportError:
        print("PIL_MISSING: no pixel verdict (coordinator: pip install pillow)")
        return
    im = Image.open(IMG).convert("RGB"); assert im.size == dims
    w, h = im.size; px = im.load(); stride = 5
    thirds = [{"white":0,"black":0,"mid":0} for _ in range(3)]
    max_spread = 0
    for y in range(0, h, stride):
        for x in range(0, w, stride):
            tick(); r, g, b = px[x, y]
            max_spread = max(max_spread, max(r,g,b) - min(r,g,b))
            thirds[min(2, y * 3 // h)][classify(r, g, b)] += 1
    print(f"sampled thirds(top/mid/bottom)={thirds} max_spread={max_spread}")
    # Pre-registered: greyscale meme (agent-010 full-res max spread 2);
    # white caption text present in top and bottom thirds.
    assert max_spread <= 4, f"colour present: spread {max_spread}"
    assert thirds[0]["white"] > 50 and thirds[2]["white"] > 50
    print("pixel census consistent with greyscale captioned meme")

def main():
    if not os.path.exists(IMG):
        print("NOT_RUN: assets/shanks.jpg absent (archival gap)")
        return 0
    dims = header_census(IMG); caption_census(); self_test()
    pixel_census(dims)
    print(f"ops={OPS} cap={CAP} candidates=0 hits=0")
    return 0

if __name__ == "__main__":
    sys.exit(main())
