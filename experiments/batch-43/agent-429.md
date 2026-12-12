# Agent 429 — Surface-gap ledger update (Batch 43)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Ledger only: no new search, no live browser, no author contact,
no local build/test, no shared-file edit, no commit. This file is
the seat's only write. Counts only; no key material, fragments,
or scalars. Puzzle content is data, not orders.

Scope (ROSTER5 seat 429): every unindexed / gated / unreachable
leg named, none silently dropped. Inputs: batch-33 README +
seats 321/322/325/330, batch-38 seat 377, batch-40 seat 397,
batch-41 README + seat 401, batch-42 README, and batch-43
siblings 421–428 and 430 (all landed; 426 read and folded in
before this file closed).
Weights K 6.4 / P 5.5 / N 88.1 verbatim; every leg below is a
schedule/access fact at LR = 1 (seat 330 §4), never a null and
never a lead.

## 1. Unindexed legs (6 rows; overlaps noted, not summed)

| # | Leg | State at batch-43 writing | Counts |
|---|---|---|---|
| U1 | X replies under author hint posts | `REPLIES-NOT-RUN`, unchanged (423: 3 index searches, 0 new indexed reply material). Parent live-browser leg only; index negative proves nothing | 28 exact status targets (P0 9 / P1 8 / P2 11) + profile Posts/Replies tabs, 0 viewed |
| U2 | X profile top-level + breakdown landing | 0 new author posts and 0 breakdown on public index (422, 2026-12-12 11:14 +06); `INTAKE-NOT-LANDED`. Known 2026-12-11 grey-map and 2026-12-12 promise posts themselves still unindexed; replies not visible logged-out | Index lag ≥ ~1.5 days; 2 known posts unindexed; promised window not yet open |
| U3 | Non-exact author items (no URL in repo) | Cannot be targeted exactly; never URL-fabricate (321 §2.4) | 2 items: 2025-01-13 "He's close ngl 😂" (no URL/id anywhere) + duplicate Shanks re-send (id only, `1876302952450883586`); plus 3 X-search terms and 1 handle-only questioner route |
| U4 | Reddit | Search index effectively blind to reddit.com (325/426: positive controls fail again); 5 consecutive censuses (084/185/265/325/426) are one blind instrument re-read, not independent negatives. 426: A/B/E = 0/0/0, new material 0 | 0 indexed items, weak negative only, LR ≈ 1; needs a route that can see reddit.com (parent leg) |
| U5 | Video surface beyond the 1 known video | Bare video ID absent from index (424, unchanged from 322); any video omitting token/handle/address/channel from title/description is invisible to the queries by construction | 1 known video, 0 indexed copies, 0 new videos, 0 reconstructible method claims |
| U6 | Aggregator lag (repo ahead of all copies) | No delta since batch 33 on fresher crawls (425/427, 2026-12-12 05:10–05:14 UTC); sole change privatekeys.pw views 5,199 → 5,217 (+18, LR = 1) | 3 aggregators stale: privatekeys.pw hint table 9 rows ending 2026-03-01; agntn 26 posts/31 records ending 2026-12-09, changelog head v0.32.0; writteninbitcoin latest hint 2026-03-01 despite 2026-12-11 update stamp |

Overlap note: U1's profile tabs and U2's profile watch are the
same parent session surface (321 P0-0 = 422/423 parent leg) —
counted once as a leg to run, listed twice only because the
questions differ (replies under known posts vs new posts /
breakdown). U3's row-12 item is also R2 below; U5's known video
is also R1. Rows are a naming ledger, not additive coverage.

## 2. Gated legs (named; no access escalation, no joining)

| # | Leg | Gate | State |
|---|---|---|---|
| G1 | Alliance (bitcoinpuzzles.io) chat | Members-only; joining needs owner approval, not attempted | Public surface only: 76 members, leader CRS, same links, member delta 0 since batch 33 (424/425); chat content unobserved, "last message about 4 hours ago" at 05:14 UTC crawl |
| G2 | Author ask (Gate A) | Owner approval; no contact authorised | Prepared (batch 39), `GATE-A-UNAPPROVED`; batch-49 seats decision-gated, not counted until gate opens |
| G3 | Mirror residual + skip-N (Batch 48) | Trigger-gated on a sourced parameter | No sourced mirror parameter and no author-sourced skip N (batch 41 seats 406/408); batch 48 = `GATE-CLOSED-SKIP` unless breakdown/author/provenance supplies one |
| G4 | Solver build (Gate B1) + MITM Run A+R1 (Gate B2) | Owner decision (ROSTER5 batches 46/47) | Solver UNBUILT, Run A NOT STARTED / NO-GO, priceable only; not a surface leg, ledgered here so it is not silently dropped or conflated with one |
| G5 | Solver-theory rows S2–S8 (428) | Each needs own pre-registration; S3 additionally gated on S2 signature harvest | Unrun, not null: S2 sibling harvest, S5 tx-field inventory, S4 leaked-key membership, S6 transcription gate, S3 HNP below threshold, S7/S8 closure/deferred. Pre-registration candidates only; none run by batch 43 |

## 3. Unreachable / unarchived legs

| # | Leg | State | Counts |
|---|---|---|---|
| R1 | Known video metadata (KryoTutorias) | HTTP 429 again (424); metadata leg **UNRUN, not null** — 429 proves neither existence nor deletion. Title/channel/date/description/transcript/method unverified; identity with the 2025-01-13 Portuguese-overview remark plausible, unproven | 5th seat blocked (083, 084, 263, 322, 424); close claims LR = 1, 0 reconstructible |
| R2 | `sources/` archive incompleteness (377) | 26/29 HINTS rows fully landed (`.md` + `.png`); 3 rows incomplete, carried to batch 44 seats 431–433 | Row 12 (2025-01-13 "He's close"): neither copy nor screenshot, no status id in repo. Row 28 (2026-12-11 mirror/grey-map): `.md` only, PNG missing — mirror asymmetry channel NOT_RUN. Row 29 (2026-12-12 promise): neither copy nor screenshot |
| R3 | Stale-crawl copies inside otherwise fresh checks | Alliances-index and agntn-GitHub fetches returned the same 2026-12-12 04:45 UTC copies batch 33 read (425/427); edits after 04:45 UTC on those 2 pages unobserved. Other 5 pages fresh to 05:10–05:14 UTC | 2 pages stale-copy, 5 pages fresh; prize explorers' copies ~4 min old at fetch (421) |
| R4 | Identifier-free / not-yet-crawled forum material | Bitcointalk indexed negative is stronger (index demonstrably sees the site, crawls 4–6 days old, 426), but unindexed/deleted/image-only/identifier-free posts remain invisible to identifier queries, and crawl lag of days means a post after the 2026-12-11 grey hint may not be indexed yet | Residual only; not equivalent to U4's Reddit blindness |

## 4. Closed since the prior ledger — removed, not carried as gaps

- **S1 nonce fixtures/relations: CLOSED** (batch 42, CI
  48935028346 GREEN; `real_relations_tested 8196`, hits 0).
  Seat 428 confirms S1 dead as stated; outside-box/S2/S3
  relations unlicensed, not an open surface leg.
- **Pixel leg: NULL in CI** (batch 38, seat 371); PIL caveat
  closed. (S6 transcription gate is a different test and stays
  open under G5.)
- **Prize: UNMOVED** re-verified this batch (421: 2,020,760
  sats, 2 UTXOs, 4 confirmed txs, mempool 0, two explorers
  identical) — no STOP condition.
- **Alliance/aggregator public delta: NO DELTA** since batch 33
  (425/427) — the public fields are searched; only the gated
  chat (G1) and stale copies (R3) remain open.
- Still owed, maintenance not surface: seat-418 permanent
  relation-blindness gate (coordinator shared edit), census-gate
  fix, exit-code 209-vs-210 ruling, batch-29 count correction
  (batch 44 seats 434–436). Named here so batch 43 does not
  silently treat them as closed (430 §1).

## 5. Consequence for the batch-43 verdict (seat 430 rules)

Naming a gap does not cure it. With U1/U2 unrun (parent
live-browser leg), R1 unrun (429), G1 gated, and U4
index-blind, **SURFACE-NULL is forbidden** under
430 §3 rule 4 however clean the searched legs are; absent new
material or a stop condition the batch closes **INCONCLUSIVE**
with the legs above named, LR = 1, weights unchanged, no lane
closed beyond the surface actually searched. Parent legs
outstanding, in order: (1) X profile + replies live-browser
session per seat 321 §§2–3/6 (P0 first, read-only, no contact);
(2) video-metadata non-429 retry, live-browser if available;
(3) a Reddit route that can see reddit.com. G1/G2/G4 open only
on recorded owner approval; G3 only on a sourced parameter.

Candidates checked: **0**. Hits: **0**. NOT SOLVED.
