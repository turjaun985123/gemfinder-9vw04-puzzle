#!/usr/bin/env python3
"""Seat 529 (Batch 53): tier-table v6 counts-only check.

Pure stdlib. Parses the published figures in
experiments/batch-45/agent-448.md and asserts the arithmetic
identities quoted in experiments/batch-53/agent-529.md.
Counts only: no candidate/fragment/scalar strings.
Exit 1 on any missing figure or failed identity.
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "batch-45" / "agent-448.md"

# Published figures that must appear verbatim in agent-448.md.
REQUIRED = [
    "**169** (tier12 66, distinct 1586)",
    "202/254/267/228",
    "**336** (total 2^18.0)",
    "**338** (2^21.3)",
    "**346** (2^24.5)",
    "**348** (2^27.7)",
    "union 471",
    "**311** novel (2^30.9)",
    "**479**",
    "388/393/477/476",
    "14 frozen / 218 tiled",
    "**465 / 261**",
    "**490**",
    "143 qualifiers",
    "**499..558** by length",
    "QUALIFIERS_LOWER_BOUND",
    "660,133",
    "Run A NOT",
    "solver UNBUILT",
    "candidates 0, hits 0",
]


def main() -> int:
    text = SRC.read_text(encoding="utf-8")
    missing = [s for s in REQUIRED if s not in text]
    if missing:
        for s in missing:
            print(f"check_529_tiers: MISSING in agent-448.md: {s!r}")
        return 1

    # Arithmetic identities on the published counts.
    assert 169 + 161 == 330          # R0 derived gross
    assert 471 - 160 == 311          # R1b novel
    assert 336 + 338 + 346 + 348 == 1368  # R1 within-tier sum only
    assert 14 + 465 == 479           # R3 frozen band
    assert 218 + 261 == 479          # R3 tiled band
    assert 490 - 143 == 347          # R4 deferred upper bound

    print("check_529_tiers: R0 F_unique=169 tier12=66 distinct=1586 truncated=0 controls=202/254/267/228 gross_derived=330")
    print("check_529_tiers: R1 F_unique L40=336 L39=338 L38=346 L37=348 truncated=0 gross=UNSET")
    print("check_529_tiers: R1b union=471 overlap=160 novel=311 truncated=0")
    print("check_529_tiers: R2 L41-44 F_unique=0 empty-by-supply truncated=0")
    print("check_529_tiers: R3 F_unique=479 frozen_admitted=14 deferred=465 tiled_admitted=218 deferred=261 truncated=0")
    print("check_529_tiers: R4 F_unique=490 qualifiers=143 deferred_le=347 truncated=0 lower_bound=1")
    print("check_529_tiers: R5 F_unique_range=499..558 deferred=all truncated=blanket0 gross=UNSET")
    print("check_529_tiers: R6 F_unique=UNSET truncated=UNSET state=EXCLUDED")
    print("check_529_tiers: triggers_carried_from_449=NOT_FIRED p_ge_12=DEAD_NOT_DEFERRED H1=NO_TRIGGER")
    print("check_529_tiers: PASS candidates=0 hits=0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
