#!/usr/bin/env python3
"""Seat 354: hint cadence / metering statistics (CI only, not run locally).

Pure stdlib, counts only. No candidate is constructed, hashed, or
oracle-checked. Frozen transcription of the 29 dated rows in HINTS.md
(header there still says 26 posts / 31 records; the table itself has
29 rows including the founding post and the 2026-12-12 breakdown
announcement -- this script counts table rows and says so).

Primary code per row (one label, judgement, frozen here for audit):
  F = founding post, T = theme/mechanism name repeated or introduced
      with no parameter, O = operational (format / solve-mode /
      literalness / extraction rule stated), E = engagement/meta
      (closeness, encouragement, hedge, pointer, announcement).
Flags: rainbow (theme is rainbow/rainbow-table), reactive (explicit
reply/answer marker in the recorded text), param (checkable structural
value or rule stated: token mask, "0 as is", grey-map rule).
"""
import math
import statistics
from datetime import date

# (date, code, rainbow, reactive, param) -- HINTS.md table order.
ROWS = [
    ("2024-12-21", "F", 0, 0, 0),  # founding post
    ("2024-12-22", "T", 1, 0, 0),  # don't really like rainbows
    ("2025-01-01", "E", 0, 0, 0),  # clues in post, look harder
    ("2025-01-02", "O", 0, 0, 1),  # token twice + 36-char mask
    ("2025-01-04", "T", 0, 0, 0),  # mirror / every word
    ("2025-01-04", "T", 1, 0, 0),  # don't like rainbows
    ("2025-01-05", "E", 0, 0, 0),  # small overlooked thing
    ("2025-01-05", "O", 0, 0, 0),  # WIF (format only)
    ("2025-01-06", "T", 0, 0, 0),  # Shanks meme
    ("2025-01-09", "O", 0, 0, 0),  # no software, just Brian
    ("2025-01-13", "T", 1, 0, 0),  # WIF + rainbow hit + Shanks/BSGS
    ("2025-01-13", "E", 0, 1, 0),  # he's close (YouTube overview)
    ("2025-01-13", "O", 0, 0, 0),  # spelling incorrect on purpose
    ("2026-02-13", "E", 0, 0, 0),  # still there, grind
    ("2026-03-01", "T", 0, 0, 0),  # every Nth / skip cipher, no N
    ("2026-11-16", "T", 1, 1, 0),  # rainbow GIF, confirmed hint
    ("2026-11-16", "O", 0, 1, 1),  # 0 not o, appears as is in WIF
    ("2026-11-21", "E", 0, 1, 0),  # correct, 1 close, even if not correct
    ("2026-11-21", "E", 0, 0, 0),  # not face value
    ("2026-11-24", "T", 1, 0, 0),  # good luck + rainbow table plate
    ("2026-11-24", "T", 1, 0, 0),  # math + utility of repeated rainbow
    ("2026-11-27", "E", 0, 1, 0),  # BINGO GIF reply
    ("2026-12-08", "E", 0, 0, 0),  # good headway
    ("2026-12-08", "T", 1, 0, 0),  # rainbow table my friend
    ("2026-12-08", "T", 1, 0, 0),  # chain diagram H/R1-R3
    ("2026-12-09", "E", 0, 1, 0),  # wouldn't say, so so close
    ("2026-12-09", "E", 0, 0, 0),  # privatekeys.pw starting place
    ("2026-12-11", "O", 0, 0, 1),  # grey numbers are a map, order
    ("2026-12-12", "E", 0, 0, 0),  # breakdown next week
]
assert len(ROWS) == 29
dates = [date.fromisoformat(r[0]) for r in ROWS]
gaps = [(dates[i + 1] - dates[i]).days for i in range(len(dates) - 1)]
assert gaps == [1, 10, 1, 2, 0, 1, 0, 1, 3, 4, 0, 0, 396, 16, 260,
                0, 5, 0, 3, 0, 3, 11, 0, 0, 1, 0, 2, 1], gaps
span = (dates[-1] - dates[0]).days
assert span == 721 and sum(gaps) == span
assert statistics.median(gaps) == 1
assert abs(statistics.mean(gaps) - 25.75) < 1e-9
assert gaps.count(0) == 10
assert len(set(dates)) == 19
mega = [g for g in gaps if g >= 30]
assert mega == [396, 260]
rest = [g for g in gaps if g < 30]
assert abs(statistics.mean(rest) - 2.5) < 1e-9
assert abs(sum(mega) / span - 0.910) < 0.001
cv = statistics.pstdev(gaps) / statistics.mean(gaps)
assert abs(cv - 3.33) < 0.02, cv
print(f"rows=29 hints_excl_founding=28 span_days={span} gaps={len(gaps)}")
print(f"gap_median={statistics.median(gaps)} gap_mean={statistics.mean(gaps):.2f} "
      f"gap_mean_excl_2_mega={statistics.mean(rest):.2f} cv={cv:.2f}")
print(f"zero_gaps={gaps.count(0)} gaps_le5={sum(1 for g in gaps if g <= 5)} "
      f"mega_gaps={mega} mega_share_of_span={sum(mega)/span:.3f}")
print(f"distinct_active_days={len(set(dates))} of {span + 1} calendar days")

# Epochs: A launch rows 0-12, B isolated rows 13-14, C revival rows 15-28.
epochs = {"A_launch": ROWS[0:13], "B_isolated": ROWS[13:15],
          "C_revival": ROWS[15:29]}
for name, rows in epochs.items():
    hints = [r for r in rows if r[1] != "F"]
    counts = {c: sum(1 for r in hints if r[1] == c) for c in "TOE"}
    print(f"{name} rows={len(rows)} hints={len(hints)} T={counts['T']} "
          f"O={counts['O']} E={counts['E']} rainbow={sum(r[2] for r in rows)} "
          f"reactive={sum(r[3] for r in rows)} param={sum(r[4] for r in rows)}")
assert [len(v) for v in epochs.values()] == [13, 2, 14]
# Within-burst cadence: A gaps 0-11, C gaps 15-27.
print(f"A_gap_mean={statistics.mean(gaps[0:12]):.2f} "
      f"A_gap_median={statistics.median(gaps[0:12])} "
      f"C_gap_mean={statistics.mean(gaps[15:28]):.2f} "
      f"C_gap_median={statistics.median(gaps[15:28])}")
assert abs(statistics.mean(gaps[0:12]) - 23 / 12) < 1e-9
assert abs(statistics.mean(gaps[15:28]) - 2.0) < 1e-9

hints = [r for r in ROWS if r[1] != "F"]
tot = {c: sum(1 for r in hints if r[1] == c) for c in "TOE"}
assert tot == {"T": 11, "O": 6, "E": 11}, tot
print(f"all_hints T={tot['T']} O={tot['O']} E={tot['E']} "
      f"theme_to_operational={tot['T']/tot['O']:.2f} "
      f"rainbow_rows={sum(r[2] for r in ROWS)} "
      f"reactive_rows={sum(r[3] for r in ROWS)} "
      f"param_rows={sum(r[4] for r in ROWS)}")
assert sum(r[2] for r in ROWS) == 8
assert sum(r[3] for r in ROWS) == 6
assert sum(r[4] for r in ROWS) == 3

# Exact one-sided hypergeometric: operational share A (4/12) vs C (2/14).
# Population 26 hints, 6 operational, draw A's 12, P(X >= 4). Descriptive
# only: rows are autocorrelated (same-day clusters), so this p is
# anti-conservative and is NOT evidence of a significant trend.
pop, succ, draw, obs = 26, 6, 12, 4
p_ge = sum(math.comb(succ, k) * math.comb(pop - succ, draw - k)
           for k in range(obs, min(succ, draw) + 1)) / math.comb(pop, draw)
print(f"operational_A=4/12 operational_C=2/14 hypergeom_P_ge4={p_ge:.3f} "
      f"(descriptive, autocorrelated rows)")
assert 0.05 < p_ge < 0.50, p_ge

print("candidates_checked=0 hits=0")
print("check_354 OK")
