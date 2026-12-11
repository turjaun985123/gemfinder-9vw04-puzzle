# Batch 17 — Rainbow reinterpretations (seats 161-170)

Actual 10/10 ran (cumulative 170/200). CI scripts 161-167,169
(cap 20,000 each; 162/167/169 statistics/census, rest oracle lanes with
M/G/N/shuffled controls); 168 coverage analysis, 170 synthesis.
Seat 167 script moved by coordinator to tools/ci/ (worker placed it in
experiments/); Pillow install step added for seat 169 pixel census.

Pre-CI verdicts: literal rainbow lookup mechanism-dead (no target hash,
no plaintext space, no endpoint table — 161/170); single-target table
strictly dominated by enumeration (162: mt/N=18 at P=0.99); DP-TMTO
dead on form/cost/dominance (167); brainwallet corpora floor guessing
rank >~4e12, surviving shapes only puzzle-structured or high-entropy
(168); '#' plate parameter-free pun, image present unlike seat 159
(169); grey-only reading weak (164). Seat 170: rainbow = metaphor/
vocabulary not mechanism; all-zero CI => demote to vocabulary-only,
no further rainbow seats; revival exhaustive.

CI: first run 48832495488 RED (seat166 systems 30 not 31); fix; run 48832907757 GREEN oracle checked 53247, truncated 0, hits 0. Rainbow demotes vocabulary-only per agent-170.
