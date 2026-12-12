#!/usr/bin/env python3
"""Seat 344 (Batch 35): deliberate-spelling-error multiplicity counts.

Pure stdlib, counts only. No candidates, no extraction, no key
material. Asserts the closed-form counts quoted in agent-344.md.
For CI only; not run locally by the seat.
"""
import math

CAP = 10**12  # hard cap: refuse any count beyond this


def capped(value: int, label: str) -> int:
    assert 0 <= value <= CAP, f"{label}={value} exceeds cap {CAP}"
    return value


def main() -> None:
    tier1_tokens = 4          # Brian, hit, hit, imagine
    tier12_tokens = 6         # + shanks (case), the (case)
    position_defs = 10        # agent-344.md section 4, items (1)-(10)
    letter_slots = 6          # agent-344.md section 4, class B

    counts = {
        "subsets_tier1": capped(2**tier1_tokens - 1, "subsets_tier1"),
        "subsets_tier12": capped(2**tier12_tokens - 1, "subsets_tier12"),
        "orderings_tier1": capped(math.factorial(tier1_tokens), "ord1"),
        "orderings_tier12": capped(math.factorial(tier12_tokens), "ord12"),
        "uniform_def_sequences": capped(position_defs, "uniform"),
        "per_token_def_sequences_tier1": capped(
            position_defs**tier1_tokens, "per_token1"),
        "per_token_def_sequences_tier12": capped(
            position_defs**tier12_tokens, "per_token12"),
        "class_a_upper_bound": capped(
            (2**tier1_tokens - 1)
            * math.factorial(tier1_tokens)
            * position_defs**tier1_tokens,
            "class_a"),
        "class_b_slot_assignments": capped(
            letter_slots**tier1_tokens, "class_b_slots"),
        "class_b_with_orderings": capped(
            letter_slots**tier1_tokens * math.factorial(tier1_tokens),
            "class_b_ord"),
    }

    expected = {
        "subsets_tier1": 15,
        "subsets_tier12": 63,
        "orderings_tier1": 24,
        "orderings_tier12": 720,
        "uniform_def_sequences": 10,
        "per_token_def_sequences_tier1": 10_000,
        "per_token_def_sequences_tier12": 1_000_000,
        "class_a_upper_bound": 3_600_000,
        "class_b_slot_assignments": 1_296,
        "class_b_with_orderings": 31_104,
    }
    assert counts == expected, f"count mismatch: {counts} != {expected}"

    for name, value in counts.items():
        print(f"{name}={value}")
    print("candidates_checked=0 hits=0")


if __name__ == "__main__":
    main()
