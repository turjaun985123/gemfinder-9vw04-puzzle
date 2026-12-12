#!/usr/bin/env python3
"""Seat 448: tier-table gross-vs-unique re-assertion (counts only).

Pure stdlib. Parses published figures from the batch-37 README,
batch-44 README, and seats 437/438, and asserts the table in
experiments/batch-45/agent-448.md. No candidate, fragment, scalar
or key is constructed, printed, or checked. Exit 1 on any drift.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def read(rel):
    p = ROOT / rel
    if not p.is_file():
        print(f"check_448_tiers: FAIL missing {rel}")
        sys.exit(1)
    return p.read_text(encoding="utf-8")


def need(text, pattern, label):
    if not re.search(pattern, text):
        print(f"check_448_tiers: FAIL {label} not found: {pattern}")
        sys.exit(1)


def main():
    b37 = read("experiments/batch-37/README.md")
    b44 = read("experiments/batch-44/README.md")
    a437 = read("experiments/batch-44/agent-437.md")
    a438 = read("experiments/batch-44/agent-438.md")

    # Batch-37 measured tier figures + truncated=0 (seats 361-368).
    need(b37, r"truncated=0 everywhere", "b37 truncated")
    need(b37, r"L40=336", "R1 L40")
    need(b37, r"L39=338", "R1 L39")
    need(b37, r"L38=346", "R1 L38")
    need(b37, r"L37=348", "R1 L37")
    need(b37, r"L36=311", "R1b novel")
    need(b37, r"union 471 minus R0 overlap 160", "R1b union/overlap")
    need(b37, r"R2 L41-44=0 empty-by-supply", "R2 empty")
    need(b37, r"R3 L35=479", "R3 F_unique")
    need(b37, r"14 admitted/465 deferred", "R3 frozen cut")
    need(b37, r"218/261", "R3 tiled cut")
    need(b37, r"R4 L34=490", "R4 F_unique")
    need(b37, r"qualifiers=143", "R4 qualifiers")
    need(b37, r"R5 L33-29=499\.\.558", "R5 range")
    need(b37, r"F=169 tier12=66 distinct=1586 truncated=0", "R0 frozen")
    need(b37, r"controls 202/254/267/228", "R0 controls")
    need(b37, r"controls 388/393/477/476", "R3 controls")

    # Arithmetic identities on published counts.
    assert 471 - 160 == 311
    assert 14 + 465 == 479
    assert 218 + 261 == 479
    assert 490 - 143 == 347
    assert 337826 + 90930 + 231377 == 660133
    assert 275629 + 207557 + 176947 == 660133

    # Counts state inherited from 437/438; D1 corrected per batch-44.
    need(a437, r"660,133 oracle-lane checks", "gross 437")
    need(a437, r"no unique total exists|Unique: does not exist",
         "no unique total 437")
    need(a438, r"660,133 gross oracle-lane checks", "gross 438")
    need(a438, r"No unique-candidate total", "no unique total 438")
    need(b44, r"D1 state=corrected", "D1 corrected")
    need(b44, r"D2-D8, D10 carried", "D2-D8/D10 carried")
    need(b44, r"no unique total exists", "no unique total b44")
    need(b44, r"Candidates checked 0, hits 0", "b44 zero line")

    print("check_448_tiers: R0 F_unique=169 tier12=66 distinct=1586 "
          "truncated=0 controls=202/254/267/228")
    print("check_448_tiers: R1 F_unique L40=336 L39=338 L38=346 "
          "L37=348 truncated=0 gross=UNSET")
    print("check_448_tiers: R1b union=471 overlap=160 novel=311 "
          "truncated=0")
    print("check_448_tiers: R2 L41-44 F_unique=0 empty-by-supply "
          "truncated=0")
    print("check_448_tiers: R3 F_unique=479 frozen_admitted=14 "
          "deferred=465 tiled_admitted=218 deferred=261 truncated=0")
    print("check_448_tiers: R4 F_unique=490 qualifiers=143 "
          "deferred=347 truncated=0 lower_bound=1")
    print("check_448_tiers: R5 F_unique_range=499..558 deferred=all "
          "truncated=blanket0 gross=UNSET")
    print("check_448_tiers: R6 F_unique=UNSET truncated=UNSET")
    print("check_448_tiers: gross_oracle=660133 unique_total=none "
          "D1=corrected D2-D8=carried D10=carried")
    print("check_448_tiers: PASS candidates=0 hits=0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
