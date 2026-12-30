# Shared brief for W1 to W9 (radically different architectures), 29 Dec

Work from the repo root: /Users/xxxx/auto-research/gigsy-escrow-research
Read first, in this order: `candidates/x0/BRIEF.md` (contest, prices, traps), `candidates/y0/COMMON.md` (later facts), `candidates/x11/TOOLBOX.md` (ledger facts, what each check costs), then `candidates/x0/base-11038.src`.
The real contract: `third_party/Gigsy-round2/bounty/round-2/validators/escrow.ak`, readable twin `plain.ak` beside it.

## Where we are
Best exact program: 11,038 (191 bytes, 1,511 bits, 281.8 steps). The useful target is **10,900**. About 30 ideas have been tried in Round 2.
CORRECTED 01:35 UTC: an earlier version said every region of 11,038 up to 54 bits was proved minimal. That is WITHDRAWN: X8's search tool had faults. Shorter single regions, a cheaper `[None]` or `[NoDatum, None]`, and a start time under 52 bits are all open again. The loop's 186 bits came from other tools (X5, Y8), which are being re-tested.
11,038 needs only 7 real bits or 6 steps less to get under 11,000, so small local savings are worth reporting too.
**Your job is to remove or replace whole parts** by changing what the contract computes or how it is organised. 11,038 is for comparison and spare parts, not a starting point.

Bits by part: search 193 with its binding; open 87 plus 16 a use; locked value 182 (its input test 111); payment around the value 202 (NoDatum and None 104 of it); refund branch 178; not-poster 121 (with the winner being a key); dropList to the range 53; outputs 37.
Run time: 281.8 steps at 6.92, equalsData about 540 (payment 200, own reference 98, two keys 80 each).

## How to work
1. Paper first: four or more variants of the idea with bit and step counts, against the parts above. Say what the idea REMOVES and what it ADDS. If the sums can't reach 11,300 under generous assumptions, stop there: write why, with the number. That is a full result.
2. Build the best variants as whole programs, even at 11,500, if they are exact or nearly so and really different in shape.
3. When a variant fails, ask whether the reason is the idea or your encoding of it. Try the opposite once.
4. Look for the piece that could be crossed into 11,038 or another design, and price it there.
Exactness is absolute: never drop or weaken a check because the tests miss it. If the ledger makes a check redundant, name the ledger rule. Most "breakthroughs" so far were the datum-hash trap in the briefs.

## Tools
- `sh candidates/w0/run.sh price FILE.src..` price, bits, steps. Instant, use freely.
- `sh candidates/w0/run.sh fast FILE.src..` exactness on about 150,000 transactions, 8 s a file. Some builtins are NOT CHECKED there: use `check` for those.
- Under 11,038 only: `sh candidates/w0/run.sh full FILE.src` and `judge FILE.src` (shared queue), then `candidates/y1/trap2.py` and `candidates/x10/witness.py`.
- Your own searches or enumerations: `sh candidates/w0/run.sh cpu CMD..`. All W agents share four slots; keep each run under 3 minutes.
- If a builtin is missing from the kit's engine, copy the engine to your folder and add it there. Never edit lab/.

## Rules
- You hold two entries. Claim each just before working on it: `bin/ar --session wN claim QNN --why "..." --max-runs 6`, and keep the token it prints. Do them one after the other.
- Write only in `candidates/wN/` and `inbox/QNN-wN.md`. Name inexact files `UNSAFE-*`. No git, no posting, nothing sent to any website, no subagents, don't close entries. `rm` is blocked: overwrite instead.
- Don't stop processes you didn't start.
- Stop once both entries are settled, or at 03:30 UTC (`date -u`) at the latest.
- One memo an entry, under 50 lines: the sums, programs with price, bits, steps and test level, why it won or lost, what can be crossed, what wasn't covered. Separate what you measured from what you estimated.
- Final answer (under 300 words): both claim tokens; for each entry the verdict, best exact file with price, bits, steps and test level, best inexact file and what it lacks; any reusable piece.

## Keeping commands quick without testing less
- Run every test and check you normally would, just as often, including the slow ones. Never skip or shrink one to save time.
- Start checks that don't depend on each other in the same tool call, as separate commands. The slots queue them, so this can't overload the machine; never go round the slots.
- Price several files in one call.
- Scripts you write to check or measure something should finish in about a minute, unless a reliable answer needs longer (then say so, run them in the background, in independent pieces that save their results).

## Update: the fast check now covers more
`run.sh fast` now also judges serialiseData, Value and byte builtins, arithmetic, other constants, force and delay. Such programs run on the kit's own engine ("kit engine:" lines) with 24,161 transactions, not 150,000, so also run `run.sh check` on anything good.
Rerun any file that got NOT CHECKED earlier. Write force as `(! x)` and delay as `(~ x)`: `!~x` and `!(~ x)` don't parse.
