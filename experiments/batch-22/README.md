# Batch 22 — Fragment census expansion (seats 211-220)
Actual 10/10 ran (cumulative 220). Hits 0, NOT SOLVED, oracle-checked 0 (census/pricing only).
- 211 grey extracts L29-40 census design; 212 matched M/G/N/shuffled controls
- 213 scan extracts; 214 mirror/dihedral; 215 post-text/token-frame + shuffled controls
- 216 placement pricing p0..16 corrected; p>=12 dead family scale
- 217 L24-28 MITM infeasible any F>=1 (memory-bound)
- 218 L37-44 attainability/gates; direct-vs-MITM crossover; census seat127 40-char at length
- 219 dedupe gross-vs-distinct inside fragment census, anchors asserted
- 220 ranked tiers R0 frozen F169, R1 L37-40, decision rules D1-D8
CI: first 48926181939 RED (212 assert), fix, 48926232343 GREEN. Census anchors reproduced F=169 real vs controls 202/254/267/228, truncated in 211 expansion (cap), dedupe duplicate excess real F 161. Steps removed after green.
