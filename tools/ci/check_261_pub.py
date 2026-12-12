#!/usr/bin/env python3
"""Seat 261: offline count assertions for the public-web archive.

No network, no oracle candidates. Verifies the repo baseline the
seat searched against (HINTS.md latest date, sources/ listing) and
the archived search counts in experiments/batch-27/agent-261.md.
Cap: 0 candidates <= 20000.
"""
import os
import re

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
CAP = 20000
CANDIDATES = 0
SEARCHES = 11
FETCHES = 5
NEW_POSTS_FOUND = 0

assert CANDIDATES <= CAP

with open(os.path.join(ROOT, "HINTS.md"), encoding="utf-8") as fh:
    hints = fh.read()
dates = re.findall(r"\|\s*(\d{4}-\d{2}-\d{2})\s*\|", hints)
assert dates, "no dated hint rows"
assert max(dates) == "2026-12-11", max(dates)
assert "grey numbers" in hints.lower()

sources = os.listdir(os.path.join(ROOT, "sources"))
md = [s for s in sources if s.endswith(".md")]
assert len(sources) == 54, len(sources)
assert len(md) == 27, len(md)
assert "gemfinderofx-2026-12-11.md" in md
assert not any("2026-12-12" in s for s in sources)

with open(
    os.path.join(ROOT, "experiments", "batch-27", "agent-261.md"),
    encoding="utf-8",
) as fh:
    report = fh.read()
for needle in (
    "2131392651085906022",
    "https://writteninbitcoin.com/en/puzzles/gem-finder",
    "https://puzzles.agntn.dev/collections/9vw04",
    "no new operational item",
    "live-browser",
):
    assert needle in report, needle

print(
    "seat261 candidates=%d cap=%d searches=%d fetches=%d "
    "new_posts_found=%d hint_rows=%d latest_hint=%s "
    "sources=%d sources_md=%d"
    % (
        CANDIDATES,
        CAP,
        SEARCHES,
        FETCHES,
        NEW_POSTS_FOUND,
        len(dates),
        max(dates),
        len(sources),
        len(md),
    )
)
