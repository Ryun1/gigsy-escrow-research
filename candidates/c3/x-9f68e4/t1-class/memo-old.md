# t1-class: what synth-two's class left out of two-of-three (session 9f68e4, T1, 31 December 2026)

INTERIM, 06:37 UTC. Verdict so far: nothing under 5,086.734. New exact program `h/v2-b.src`, 5,110.87 (718 bits), 24.1 over.

## Which rules had shut tom's 5,000.38 out
1. No shape had one flat function `\ s x n y` with the outer cell last and the outer rest left on the stack.
2. Function literals as arguments were off in the main sweep (`--lits 0`).
3. (Hid others, not tom's.) What a name stands for could only be a literal or names applied to names: `(case KEYS [s s])` and a named list weren't possible. Now `--big`.
A literal of the start that's mentioned once is now priced as if written where it's mentioned (`--inline`: 20 bits and 3 steps less).
4. `case` on a unit is its one branch: `--ucase`. Added, no control run yet.

## Programs by hand (measured)
| File | Price | Bits | One more signer between, mem | Batches | What |
|---|---|---|---|---|---|
| **h/v2-b** | 5,110.87 | 718 | 6,395 | clean, 96.78% (batch3.py) | tom's; the first key's closure t goes along on the stack |
| h/v1-b | 5,110.87 | 718 | 7,095 | FAILS, 107.20% | tom's, keys' list named |
| h/v2-a, v1-a | 5,153.15 | 723 | | not run | the same, context opened with two cases |
| h/v2-bd, v2-ad | 5,155.29, 5,153.56 | 688, 693 | | not run | v2 on Data |
| h/sw-as, sw-bs | 5,145.78, 5,147.50 | 710, 705 | | not run | tom's with the lists swapped, signers dug out again after a missing key |
| h/sw-a, sw-b | 5,167.63, 5,169.35 | 703, 698 | | not run | the same, field 8 not caught as a cell |
All 0 wrong of 10,003. v2-b also: batch_row.py 0 to 2 clean, people.mjs 0 wrong of 1,860, attack.py 0 wrong of 5,236. No keep.sh.

## equalsData, by hand
Signers outside with the usual loop (8 steps or more round a comparison): three #equalsData for each signer between are 3.59M cpu with nothing round them, 3.97M with it; a full batch leaves about 3.79M. So the usual loop can't pass (104% measured on cl-K-d). I first wrote that no such program can: wrong. 398a15's v-chain-d passes at 96.93% (their two3/memo.md) by building the keys' chain once, at 5,319. Keys outside is open to Data.

## Tom's family by hand (counted; prices and memory measured)
What naming the starter `o` = `(\ q (case KEYS [q q]))` outside the loop costs and saves, against v2-b (same loop, same test):
| Part | v2-b | tom's | Saved |
|---|---|---|---|
| naming the starter | 0 | 20 (lambda, apply, one name) | -20 |
| main | 68, `[(case [(case S t) t] t) t]` | 36, `(case (case S t) t)` | 32 |
| miss at the end of the keys | 58, `(\ _ m t [(case m t) t])` | 54, `(\ _ m (case m [o s]))` | 4 |
| hit | 20, `(\ m t m)` | 16, `(\ m m)` | 4 |
Net 20 bits of core; 15 bits and 28 price units of steps on the whole program, 110.5 in all.

What it costs for signers: the starter digs the keys out again for every signer passed. That's 9,985 mem for a stranger between the two, against 6,395 for v2-b. What fits is about 6,610 (k710 at 6,495 is 98.4% of a batch, b87-b at 6,795 is 102.7%). Three comparisons are 2,895 of it, so everything else has about 37 steps:
| Program | Steps round the three comparisons | Over our best |
|---|---|---|
| v2-b | 35 | +24.1 |
| k710 | 36 | +28.6 |
| e716-gap, b87-b | 39, too many | +3.4, +45.6 |
| tom's | 41 and a whole extraction (2,990) | -86.4 |
So digging out again never fits: the extraction alone is 30 steps. The keys' list has to be kept, by a name (e716: +89.7 on tom's) or in a closure on the stack (v2-b: +110.5). To beat our best, keeping it must cost under 86.4, and the turn to the next signer may take at most 2 steps more than v2-b's. e716 lacks 3.4 in price and 2 steps a signer at the same time.

## The target since 12:00 UTC: 5,000.00 with the budget gap allowed
Tom's 5,000.38 with everything open is found (shape GS-sxny-h10-miss, limit off, 9 s, cut off there). The third rule that had shut it out: the function that starts the keys' list was never in the loop's sight.

**Only the keys behind the matched one** (398a15's lead; `qa.sh`): body `\ h x n y [(\ q (case TEST [q y] HIT)) (case n [h h] END)]`.
| Job, all under 5,000.39, limit off | Result |
|---|---|
| A, #equalsData: HIT and END open | finished, 6.9M choices, nothing |
| A, bytes | finished, 2.3M choices, nothing |
| A with #headList and #tailList, or with names of mixed kinds | cut off at 9 s |
| B: what waits behind the first search open too | cut off at 9 s |
| C: main open too | cut off at 9 s |
Controls: UNSAFE-asc-d found with A and with B when only its own cases are asked for (`--asc`), 4,964.65, both finished. gap-after-d found with HIT open and END given, 5,183.11, finished; with both open cut off at 9 s.

**The endless start** (398a15's two5/UNSAFE-endless-lazy, `qe.sh`), under 5,000.39, limit off, #headList, #tailList and names of mixed kinds allowed:
| Open | Result |
|---|---|
| hit, end; #equalsData and bytes | finished (0.4 s, 0.2 s), nothing |
| hit, end, what waits; #equalsData | finished (0.9 s), nothing |
| hit, end, p's body (no list builtins) | cut off at 9 s |
| hit, end, main (no list builtins) | cut off at 9 s |
Control: the start itself is found with hit and end open when only signers without strangers are asked for (`--known`): 4,909.55.

All sweeps from before 12:40 UTC assume at least 12 comparisons in the three scored runs (`--ts 12`; 13 with the keys outside). They say nothing about programs that try only the later keys after a hit (8). `shapesQ.py` has shapes for those: q1 (hit, end and what waits open), q2 (p's body given, main open).

**Starter shapes** (304), under 5,000.005 with the signer limit: 302 finished at 20 s with nothing, 2 cut off (GK-synx-h10-hit, GK-ynsx-h01-hit). With the keys outside that holds without the limit too: nothing was thrown out by it. With the signers outside they're to be rerun.

## Controls (search tool core/p14; a control counts only if it finished and found the program)
| Control | What was open | Result |
|---|---|---|
| our live 5,086.73 | everything but the shape DK-xmz-h01 | found, 5,086.71, finished |
| k710, 5,115.33 | everything but the shape NS-kgym-h10, limit on | found, finished |
| e716-gap, 5,090.10 | everything but the shape ES-sxny, limit off | found, finished |
| v2-b, 5,110.87 | main only, limit on | found, finished; nothing cheaper |
| tom's 5,000.38 | miss and hit, main given, limit off | found (older build p9); main open: not reached yet |

## Results under 5,086.73, limit on
| What was open | Result |
|---|---|
| main with v2-b's bodies, one literal name (the start's function) | finished, nothing |
| the same, two literal names | first half finished, nothing; second half running |
| bodies with v2-b's or k710's main | finished, nothing |
| all 460 whole shapes, one literal name | running, s-all.log |

A bug found on the way: until p13 `--self` refused every shape in which the loop is given a partly fed self (such as our own live program), so sweeps with p13 don't count. The s-NS.log rows are from p13.
