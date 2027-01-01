# t1-class: what synth-two's class left out of two-of-three (session 9f68e4, T1, 31 December 2026)

**Verdict: no find.** Nothing at 5,000.38 or less that isn't already known, and nothing exact under our 5,086.73. New exact program: `h/v2-b.src`, 5,110.87 (718 bits). The search tool can now find tom's 5,000.38 by itself. Paused at 13:01 UTC on Ryan's word; nothing of mine is running. The five directions of the task are **not** closed.

Two targets. Since about 12:00 UTC 5,000.00 or less is first place, and a program for it may run out of budget in very large transactions, but nothing else (that's what the coordinator passed on from Ryan). "Signer limit" below means the memory for one more unrelated signer; it's off for this target and on for an exact program under 5,086.73.

All paths are under `candidates/c3/x-9f68e4/t1-class/`. Prices are what `lab/c3/moves.sh --check` or the search tool print, in whole bytes. The tool may take a cheaper way to open the context than a file does, so its price can be lower than the file's.

## Which rules had shut tom's 5,000.38 out
1. No shape had one flat function `\ s x n y` with the outer cell last and the outer rest left on the stack.
2. Function literals as arguments were off in the main sweep.
3. The function that starts the keys' list, `(\ q (case KEYS [q q]))`, was never in the loop's sight. Tom's names it outside the loop and calls it again in the miss.
4. (Hid others, not tom's.) A name could stand only for a literal or for names applied to names.

## How to read a run
A run covers one shape: the loop's form, the order of its values and which names exist are given, and the parts called "open" are tried in full up to the price limit. "Finished" means everything within that shape and the options was tried. "Cut off" says nothing. Options that narrow a run:
- `--lets N`: at most N names for function literals, those given in the shape included. `--lits N`: at most N function literals as arguments.
- `--ts N`: assumes at least N comparisons in the three scored runs. **The sweeps s5000 and G5000 assume 12 (13 with the keys outside). They say nothing about programs that try only the later keys after a hit (8).** The Q shapes, qa.sh and qe.sh assume 8.
- Without `--nosort` each name holds one kind of value. Without `--rich` there's no #headList or #tailList. #dropList, #chooseList and #mkCons aren't in the tool at all.
- `--one` (a named list is taken apart once on a path) and `--flat` (no names made inside the hit or the miss) are on in the sweeps, off with `OPT=`.

## Finished, with nothing found
| Runs | Limit | What was tried | Log |
|---|---|---|---|
| Q1D: 12 of 16 shapes, #equalsData | 5,000.39, signer limit off | hit, end and what waits open; `--lets 3 --rich --nosort`, one literal as an argument | Q1D-20.log |
| qe.sh A, W: UNSAFE-endless-lazy, #equalsData | same | hit and end; hit, end and what waits; `--rich --nosort` | by hand, no log |
| qe.sh A on bytes | same | hit and end; `--rich --nosort` | by hand, no log |
| qa.sh A: UNSAFE-asc-d, #equalsData and bytes | same | hit and end; no `--rich`, no `--nosort` | by hand, no log |
| G5000: 302 of 304 starter shapes, bytes | 5,000.005, signer limit on | miss, hit and main; `--lets 2 --lits 0`, 12 comparisons | G5000-20.log |
| s5000: 354 of 460 other shapes, bytes | 5,000.005, signer limit on | miss, hit and main; `--lets 1 --lits 0`, 12 comparisons | s5000.log |
| v2-b's loop, main open, bytes | 5,086.7, limit on | `--lets 1`; `--lets 2`; `--lets 1 --lits 1`; `--ucase` (that option has no control) | q1.log, q5.log |
| k710's main, loop open, bytes | 5,086.72, limit on | `--lits 0` | near.sh |

Signer limit on or off, for G5000 and s5000: the limit throws out finished programs and counts them, and that count is 0 in all 656 finished runs. With the keys outside (GK, NK, DK, CK, EK, FK) it does nothing else, so those hold with the limit off too. With the signers outside (GS, NS, ..) it also cuts early, 2 to 6 steps a key above tom's loop, so those must be rerun with it off.

## Cut off
- Q1D, 20 s: QS-hxny-eager, QS-xnhy-eager, QK-hxnx-eager, QK-xnhx-eager.
- G5000, 20 s: GK-synx-h10-hit, GK-ynsx-h01-hit.
- s5000, 10 s: NS-kym-h10, NS-kym-h01, NS-ky-h10, NS-ky-h01, NS-ymk-h10, ES-xnsy, ES-sxny, FS-xnsy.
- s-all.log, under 5,086.7, 60 s: CS-ym-h10, CS-ym-h01, CS-y-h10, CS-y-h01.
- At 9 s, by hand: qa.sh A with `--rich`; A with `--nosort`; B; C. qe.sh P (Data and bytes); C.

## Never ran, or doesn't count
- Q1D-60.log: stopped at its start, not run. The 16 shapes on bytes (q1.txt) as a sweep. q2.txt and q2D.txt (32 shapes each, main open).
- Starter shapes on #equalsData, with g1 as the control; starter shapes with the signer limit off; starter shapes under 5,086.72 (the exact pass).
- s5000: 82 shapes not reached. 16 crashed: those that leave the inner rest unnamed (FS-ymsx and so on), because the rule `--outer` looks for a name `n`. They're rewritten without it in `noN.txt`, not run.
- s-NS.log and ctl-all.log were made by core/p13, whose `--self` refused right programs such as our own live one. Don't use them.

## Controls
| Control | Open | Result |
|---|---|---|
| tom's 5,000.38 | miss, hit, main; `--lets 2`, signer limit off | found within 9 s; that run was cut off, so whether the shape holds anything cheaper without the limit is open |
| our live 5,086.73 | loop bodies and main, shape DK-xmz-h01 | found (5,086.71), finished |
| k710, 5,115.33 | bodies and main, limit on | found, finished |
| e716-gap, 5,090.10 | bodies and main, limit off | found, finished; with the limit on it's thrown out (bodies open) |
| v2-b, 5,110.87 | main | found, finished |
| k5-d, 5,103.58, #equalsData | bodies | found, finished |
| UNSAFE-asc-d, 4,964.65 | hit and end; also with what waits | found with `--asc` (asks only for its own cases), finished |
| gap-after-d, 5,183.11 | hit, end given, `--rich` | found, finished; both open: cut off at 9 s |
| UNSAFE-endless-lazy, 4,911.27 | hit and end | found with `--known` (only signers without strangers), at 4,909.55, finished |
| **`--lets 3 --rich --nosort` on the Q shapes** | | **no control was run in this set-up.** The nearest is the line above: the same body as QS-xnhy-lazy, without `--rich --nosort`. Run command 1 below first |
| known.sh, two__s2, `--ucase`, `--nosort`, `--lits 1` | | not run on the new builds |

## The 16 Q shapes (`shapesQ.py`)
The walk behind the matched key has a name, q, so that a hit can go on there. A name reads `Q` + outer list + `-` + order of the loop's values + `-` + starter:
- **QS**: signers outside, keys inside. **QK**: the other way round.
- **Order**, as the letters stand: h the loop itself, x the key's cell, y the signer's cell, n the inner rest, m the outer rest, when it's named (without m it stays on the stack). `hxny` is `\ h x n y`; `xnhy` is `\ x n h y`. In QK the cells change places, so `hxnx` is `\ h y n x` (the name shows the outer cell last, but the first cell is y).
- **eager**: the starter p is `(\ h (case KEYS [h h]))`, or `(\ h [(case KEYS h) h])`, and digs the list out at once. **lazy**: it also takes the outer cell, `(\ h c [.. c])`, and digs only when it gets one.
QS-xnhy-lazy is the body of UNSAFE-endless-lazy; QS-hxny-eager is that of UNSAFE-asc-d. q1D.txt has them with #equalsData, q1.txt on bytes.

## Best starts
| File | Price | Bits | What |
|---|---|---|---|
| ../../two-of-three/batch-gap/5001c.src | 5,000.38 | 703 | live; bytes |
| ../../two-of-three/w-b87ff1/g698-5002.src | 5,002.10 | 698 | bytes |
| ../../two-of-three/w-b87ff1/g668-5002.src | 5,002.52 | 668 | #equalsData; 663 bits win with up to 41.4 more run |
| ../orch/g1.src | 5,044.79 | 673 | tom's with #equalsData |
| ../../x-398a15/two5/UNSAFE-endless-lazy.src | 4,911.27 | 664 | WRONG: tries a stranger for ever (1,297 of 10,003) |
| ../../x-398a15/two3/UNSAFE-asc-d.src | 4,964.65 | 686 | WRONG: skips a signer whose key comes earlier (1,082) |
| ../../x-398a15/two4/n651.src | 5,103.58 | 651 | exact, clean on batch3.py by its author; nearest to an exact find |
| h/v2-b.src | 5,110.87 | 718 | exact, bytes |

## Next runs, in order
From this folder, in bash (zsh doesn't split variables). Every run over 10 s goes through `../slot.sh`; `../ok.sh` says whether it takes jobs.
```
export X=core/p18
# 1. the missing control: must find 4,909.55
../slot.sh ./run.sh q1D.txt QS-xnhy-lazy --par 8 --aref 4 --lets 3 --rich --nosort --known --under 4911.28 --secs 60
# 2. the four that were cut off (#equalsData); if 240 s isn't enough, cut them in parts with parts.sh
for n in QS-hxny-eager QS-xnhy-eager QK-hxnx-eager QK-xnhx-eager; do ../slot.sh ./run.sh q1D.txt $n --par 8 --aref 4 --lets 3 --rich --nosort --under 5000.39 --secs 240 | tee -a Q1D-cut.txt; done
# 3. the 16 on bytes: 20 s each, then 60 s and 240 s for those cut off (logs Q1B-20.log, Q1B-60.log, Q1B-240.log)
OPT= ./esc.sh q1.txt Q1B --under 5000.39 --lets 3 --rich --nosort
# 4. p's body open, then main open, on UNSAFE-endless-lazy
../slot.sh ./qe.sh P 280 5000.39; ../slot.sh ./qe.sh C 280 5000.39
# 5. control g1 (must find 5,044.79 or less), then the starter shapes on #equalsData, nearest tom's first
grep '^GS-sxny-h10-miss ' gA.txt > gc.txt; ./sweep3.sh gc.txt O-ctl.log 240 --under 5044.80 --lets 2
./esc.sh gA.txt OGD --under 5000.39 --lets 2
# 6. the starter shapes on bytes, signer limit off
./esc.sh g.txt OGB --under 5000.39 --lets 2
# 7. the open parts of A, B and C on UNSAFE-asc-d
../slot.sh ./qa.sh A 240 5000.39 --rich --nosort; ../slot.sh ./qa.sh B 280 5000.39; ../slot.sh ./qa.sh C 280 5000.39
# 8. main open on the Q shapes; the 16 that crashed; the rest of the 460, limit off
./sweep3.sh q2D.txt Q2D-60.log 60 --under 5000.39 --lets 3; ./sweep3.sh noN.txt ONB-60.log 60 --under 5000.39 --lets 1; ./esc.sh prom2.txt OPB --under 5000.39 --lets 1
# 9. the exact pass, signer limit on
./esc.sh g.txt G5086 --under 5086.72 --smem 6700 --lets 2; ./esc.sh gD.txt GD5086 --under 5086.72 --smem 6700 --lets 2
```
esc.sh, sweep3.sh and parts.sh go through slot.sh themselves and skip what their logs already have. The slot rule is 5 minutes a run. A find is a line that begins with FOUND; `y1`, `y2` .. are its names, and KEYS and SIGNERS must be written out before `--check`, people.mjs, attack.py, batch3.py and keep.sh.

## The tool
`core/src/main.rs`, built as core/p18 (the binaries must stay in core/, next to open.txt). core-p*.rs are earlier states, patch*.py the changes; p16 to p18 were changed in place. `run.sh LIST NAME ARGS` runs one shape. Lists: g.txt and gA.txt (starter shapes, bytes and #equalsData), all.txt (the 460), prom2.txt (392 of them, loop can name itself), noN.txt, q1/q1D/q2/q2D. `memo-old.md` is this memo before the rewrite.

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

## Directions of the task: closed?
| Direction | State |
|---|---|
| 1. Literals as arguments, two | open: one was allowed in the Q shapes and with v2-b's loop, two never swept |
| 2. A name with two kinds of value | open: only in qe.sh and the Q shapes |
| 3. Two helpers, or helpers that call each other | open: only a hand count, 36 bits over for one shared helper on v2-b |
| 4. Builtins on lists | open: #headList and #tailList only in the Q shapes and qe.sh; the others aren't in the tool |
| 5. #equalsData with fewer comparisons | open: 8 of 12 exist (398a15's asc-d), but no right one is cheap enough; 3 by trying the remaining signers first is about 32 bits over by hand |

## What would have to change
For 5,000.00: a free carrier for one bit from the hit to the end of the keys (398a15's two5/memo.md), or 5 bits off g668-5002. For an exact find: keeping the keys' list for under 86.4 on tom's price, with at most 2 steps a signer more than v2-b.
