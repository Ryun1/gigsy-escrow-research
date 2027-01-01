# H6 breeding and H7 the odd bit (breed, session 398a15, 30 and 31 December 2026)

**No find, and neither idea is settled.** Of 17 planned jobs, 2 counter runs and most controls finished before the computer went to sleep (lid closed, from about 00:12 UTC). The other 14 are ready in `jobs/`. Nothing went to keep.sh.
The solid results: `near.tsv`, the tool, the H7 control, and the price table below.

## Verdicts
- **H6: open.** Counter only. 22.9 million children of the u0, r7734 and older families gave 120 new right programs, none under 7,720.39. That is weak evidence: the control has not passed in one unattended run, and only 35 programs were opened. Shop, swap, two-of-three, time-lock and escrow were never bred.
- **H7: open.** The combination search passes its control, but it has not had a sound run on any real near miss. Its runs on counter and two-of-three were made before a bug was fixed (below).

## Controls
| Control | Result |
|---|---|
| H7: time-lock 4,995.64 made worse in three places (731 bits), all three needed at once (`hand/control-h7-three-at-once.src`; donors all dearer than 4,996) | **passes**: 4,995.644 in 3 s |
| H6, shop as it was before the pick (best 5,989.88), swap's programs of that time as foreign donors, target 5,945 | **not passed.** ctl1 (96 opened) and ctl1b (81): nothing better. In pieces it works: the tool makes `h0` without its redeemers check by itself (ctl-small), and from that program, given to it by hand, one part from swap gives **5,934.818** in 4 s. No run has yet joined the two steps |
| H6, shop 5,945.10 to 5,934.72 (loop with itself last), time-lock as foreign donor | not passed (45 opened) |
| H6, counter before 7,756 (best 7,774.86) | not passed (26 and 35 opened) |

After ctl1b the order in which wrong programs are opened was changed (failures against lovelace saved). The full rerun, `jobs/a1.job`, is the first thing to run: without it a "nothing" from H6 means little.

## Runs on the live contracts
| Run | From | Children | Opened | Result | `ekt` fix |
|---|---|---|---|---|---|
| ct2 | r7734 with the older families | not counted | 12, stopped by me for u0 | nothing | no |
| ct3 | u0, t1, t0, u4, r7734, r967, b976, 45 in all, 96 donors | 22.9 M | 35 | nothing under 7,720.39 | no |
| cb-counter, cb-two-of-three | near misses, singles and sets | | | singles are good (table); the sets are not | no |
| ctl1, ctl3 | controls | 13.8 M, 13.4 M | 96, 26 | | no |
| ctl1b, ctl2, ctl3b, ctl-small, H7 control | controls | | | | **yes** |

So no live contract has been searched with the `ekt` fix yet. Everything in `jobs/` uses it (`crate/bin/breed-ekt`).
The bug: changes that overlap were added up as if independent, and changes found at the root of the program were lost. So "0 sets" in cb-counter.log and cb-two-of-three.log means nothing; both are queued again.

## near.tsv: 126 programs near a byte
Right on all stored transactions, and cheap enough to win once the bits over are gone. Columns: contract, file, bits, bits over, room, run, program. It holds 1 to 3 bits over, and 8 to 11 (the next byte down). At most 3 of one size and run. Targets: one under each best at 31 December 00:00 UTC, counter 7,720. The best ones with room:

| Contract | File | Bits | Over | Room |
|---|---|---|---|---|
| shop | x-f4d10f/arch/all/shop-5935-quant-1-tom.src | 785 | 2 | 43.29 |
| shop | x-f4d10f/shop-new/q1.src, q3.src | 786 | 3 | 43.18 |
| two-of-three | two-of-three/w2-0d26ba/k5.src | 681 | 2 | 41.54 |
| escrow | escrow/w-0d26ba/early-w.src | 1,472 | 1 | 22.07 |
| escrow | candidates/r2-steps/a1.src | 1,481 | 2 | 13.21 |
| swap | x-f4d10f/swap-new/combos/in-two-amt-false-last.src | 848 | 1 | 7.66 |
| counter | orch/b976.src | 976 | 1 | 7.45 |
| counter | count-hand/u0.src | 975 | 8 | 43.61 |
| swap | swap/best-6230.src | 847 | 8 | 43.82 |

- **Shop: the bits must come from after the second empty string.** Nothing is wasted before the first one, so there it would take 8.
- "Right" means on the stored transactions. two-of-three n5b (697) breaks the batch budget. Owner rows: check the batch gap. Escrow comes only from f4d10f's and 0d26ba's lists, not a full sweep.
- Not yet in the library: programs from the other agents of this session, except count-hand and orch (`jobs/a2.job` adds them).

## H7: which changes are odd
By hand, from the bit prices. A variable is 12, a lambda, application or `error` 4, a builtin 11, 15 or 19, a `case` 5 plus its branches, a small number 18, unit 10, a bool 11.
So modulo 4 a builtin, a two-branch `case` and a bool count 3; a one-branch `case`, a number and unit count 2; the rest 0. **Losing 1, 5 or 9 bits needs a builtin, a bool or a two-branch `case` to come or go.** Moving names about never does it (padding at constants aside).

Measured: single changes that stay right, over the counter and two-of-three near misses, cheapest run for each size (`table.py`; logs cb-*.log).
| Bits | Run | Together, a bit at 5.5 | By |
|---|---|---|---|
| -34 | +191.10 | +4.1 | two-of-three, part |
| -30 | +176.42 | +11.4 | two-of-three, bytes to Data |
| -7 | +62.31 | +23.8 | counter, J opens the datum |
| -4 | +72.86 | +50.9 | counter, inline |
| -3 | +96.67 | +80.2 | counter |
| -2 | +79.78 | +68.8 | counter, inline |
| +5 | -1.72 | +25.8 | record by two `case`s |
| +7 | -0.92 | +37.6 | head by `case` |
| +10 | -6.92 | +48.1 | (constr 0 ..) |
| +16 | -20.77 | +67.2 | |
| +20 | -49.80 | +60.2 | loop unrolled once |

No single change gives -1, and every one that isn't free costs at least 4 together. Costs of independent changes add, so a set can only win if its "together" total is at most room - 5.5 x bits over: 1.95 for b976, 30.5 for k5. **For b976 that rules out every set of these single changes.** For k5 only -34 and -30 are cheap enough to be in a set, and their run is far over the room; bringing it down costs 60 a time. This is arithmetic on the changes found, by a tool without the `ekt` fix. Changes that are only right together are outside it.

## The tool: `crate/` (from x-f4d10f/arch/micro/pairs; `src/cross.rs` is new)
- Every subterm of a donor is a part; with another subterm taken out it is a frame. Each name and place carries the values it held on traced transactions. A part goes only where the old one gave the same, and its names are mapped to names that held the same.
- `--far CASES:FILE`: donors from another contract, matched by kind of value only. `--loose N`: keeps wrong programs that pass every scored transaction, so that a check can go in one step and come back cheaper in the next. `--local 1`: f4d10f's small changes and the lab's moves. `--combo`: sets of 2 to 4 right changes.
- `collect.py`, `mk.py`, `near.py`, `esc.sh` make the lists. Lists leave out UNSAFE files.

## To go on
`cd breed && ./keepon.sh 4` works through `jobs/`, one slot turn of up to 9 minutes at a time, about 4 turns. Order: H6 control, library with all agents' programs, counter sets, counter with loose programs, then sets and breeding for escrow, two-of-three, shop, swap, time-lock.
A small run of mine outside the slots took 41 s of CPU (01:36 UTC); I had expected 10.
