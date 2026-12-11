# Batch 18 — Shanks reinterpretations + BSGS interval (seats 171-180)

Actual 10/10 ran (cumulative 180/200). CI scripts 171-176,178,179
(cap 20,000; 172/173/174/176 census/arithmetic, 171/175/178/179 oracle
or relation lanes); 177/180 analysis. Seat 174 arithmetic script moved
to tools/ci/ by coordinator; note seat 174 worker ran pure arithmetic
locally to verify tables (no EC/candidates) — disclosed deviation,
CI re-verifies.

Pre-CI verdicts: Tonelli-Shanks dead (author disambiguated BSGS;
sqrt(x^3+7)=y is decompression, 171); SQUFOF/class-group dead on
objects (172); meme image parameter-free (176); kangaroo feasible
<=2^90 trivial, 2^100 GO if interval evidenced, >=2^110 negative EV
(174); token+middle bits exact, fragmentation penalty 26.53 bits
(177); x-only gain sqrt2, GLV no interval gain, harness x-match
parity audit flag (179). NEW correction (173): known WIF suffix is
arithmetic progression, 36-char suffix BSGS 2^41.556 not dead;
20-char fragment can never power BSGS alone any placement.
Seat 180: Shanks NO-GO, missing ~117 bits vs best constraint;
all-zero CI => demote Shanks to pointer-only.

Status before CI: NOT SOLVED, hits 0 pending CI verdict.
