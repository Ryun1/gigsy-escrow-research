# two3: exact relatives of tom's 5,000.38 for two-of-three (398a15, 31 December 2026)

**No find: nothing exact under 5,086.73.** 34 programs built (33 ordinary, 1 wrong), none cheaper than v2b's 5,110.87. The best exact start is still `two2/v2b.src` (718 bits, 5,110.87, 96.78% of mem at worst).

Prices are measured (`p.py`, before rounding); every file has 0 wrong of 10,003 except UNSAFE-v-one-last. Bits were counted by hand first for the e-files only (they agreed); the rest were estimated and then measured. `gen.py`, `gen2.py`, `gen3.py` write the programs, `bt.sh NAME` runs batch3.py.
Control: batch3.py fails tom-5001 (139.84% of mem, 6,873 mismatches) and passes v2b in all three orders. No searches were run (battery), so these are layouts as written, not polished. people.mjs and attack.py weren't run on any of them.

## Where the memory goes: one stranger between the two who count
A step is 100 mem, a comparison's three builtins 65. The limit is about 6,600, that is 64 steps.
| Program | Mem | Steps |
|---|---|---|
| each key: comparison 10, going on (app, case, n, [s s], y) 7, three lambdas 3 | 2,065 | 20 |
| v2b: three keys, end 8 | 6,395 | 62 |
| b87-e: the same, but the end runs `(case L [h h])` again (5 steps against 1 for the held closure, less 1 for popping it) | 6,795 | 66 |
| tom's: the same, and KEYS is dug out of the context again and the starter called: 23 steps and 7 builtins (196 mem) | 9,291 | |
So tom's surplus is the digging alone. Digging from the option only (po) costs 12 steps more than the list, 14 too many.

## Fragment: ways to keep the keys
Against tom's program written with one starter p (698 bits, 5,002.10, `UNSAFE-p-sig`). Whole programs, so main, hit and end are included. No third way here is cheaper than a name.
| Way | File | Bits more | Scored steps more | Stranger, mem |
|---|---|---|---|---|
| option named by `case` (it replaces a #headList, so 7 bits), list dug from it | po (t2-grid) | 7 | 1 | 7,991 FAILS |
| list named | b87-e, pl | 18, 20 | 0, 3 | 6,795, 7,095 FAIL |
| first key's closure on the stack | v2b | 20 | 3 | 6,395 |
| closure handed on as an argument with every key | v-pass | 36 | 9 | 7,295 FAILS |
| list's first cell named by its own `case`, `[h h a q]` | r-cell | 52 | 3 | 6,995 FAILS |
| list handed on with every key | l-handed | 72 | 12 | 8,295 FAILS |
| list itself on the stack | l-stack | 74 | 6 | 7,095 FAILS |
| what a miss returns: the keys passed are put on a second list with #mkCons, and the end walks that one (no name, nothing dug again) | turn | 98 | 16 | 9,591 FAILS |
**Waiting argument of the loop itself**, `(case KEYS (\ x n h y ..))`, holds the opened list for 0 bits, waiting for h. It can't be used alone: the next key needs the function before the list was put in, the restart needs it after, and only one of them can be the self that is handed on. Passing both is v-pass.
**A builtin half-applied to the list** (by argument, not built): it holds the list but needs a binder like any value, so 20 bits plus the builtin.
In general the end reaches a kept thing through a binder (lambda and apply 8, use 12), or a `case` branch that replaces something already there (only the option does), or by being handed on (16 a call or more).

**Fragment that saves memory: the keys as a chain, built once.** Body `(\ s x n [(\ q y (case TEST [q y] HIT)) (case n [s s] END)])` in place of `(\ s x n y (case TEST [(case n [s s] END) y] HIT))`: 20 bits more, 11 scored steps more, 16 steps LESS a stranger (4,795). With the test half-applied too (v-chain-eq): 40 bits, 16 scored steps, 3,499.
It makes room on Data too: `v-chain-d` passes the cpu limit in all three orders (96.93%). So "signers outside on Data can never pass" (t1-class) is wrong; it only needs steps under about 12 a key. It's 45 bits from paying (663 at this running cost).

## Built, signers outside
| File | Price | Bits | Steps | Stranger; worst share | What | Why it lost |
|---|---|---|---|---|---|---|
| e1 | 5,200.88 | 714 | 149 | 7,095; 107.37% FAILS | the start works on a list and is named E; main is `[F [F S]]`, the end `[E h]` | 2 bits less than b87-e, but it begins again for every signer |
| e2 | 5,221.65 | 712 | 152 | 7,095; 107.41% FAILS | the end is E itself: it takes h, y and the rest off the stack (12 bits, not 72). Same price as t2-grid's N-sig-l | 1 bit over a byte, and too slow even at 711 |
| e2-opt | 5,182.52 | 699 | 158 | 7,991; 120.83% FAILS | e2, only the option named | digs for every signer |
| e2-dig | 5,250.61 | 692 | 169 | 9,291; 140.34% FAILS | e2, nothing named (= N-sig) | the same |
| v-one | 5,212.72 | 729 | 138 | 6,395; 96.81% clean (batch3.py stops at the third order, as the cost jumps once; costed by hand: 18,322 mem at most, theirs 51,239 or more) | one start, `[(case S t) t t]`; a hit goes on by itself, the second hit leaves unit or a waiting function | main 18 bits less, hit 29 more |
| UNSAFE-v-one-last | | 718 | | | the same without the hit's `unit` branch | refuses when the second match is the last signer: 2,551 wrong |
| r-one | 5,242.87 | 736 | 136 | 6,795; 102.73% FAILS | the same on b87-e | hit 22 more |
| UNSAFE-tom-one | 5,110.87 | 718 | 136 | not run; digs again like tom's | the same on tom's | |
| v-last | 5,154.87 | 722 | 136 | 6,695; 101.24% FAILS | v2b, self handed on last | one more thing for the end to pop |
| v-share | 5,302.72 | 734 | 151 | 6,395; 96.98% clean | main and end share `e = (\ m t [(case m t) t])` | t as an argument in main costs what e saves |
| v-count | 5,263.64 | 736 | 139 | 6,395; 96.82% clean | hits counted by a unit on the stack | hit 38 bits more, main 20 less |
| v-chain | 5,319.03 | 738 | 147 | 4,795; 73.21% clean | chain, above | 20 bits, building |
| v-chain-eq | 5,438.35 | 758 | 152 | 3,499; 54.05% clean | chain, test half-applied | |
| v-chain-d, -eq-d | 5,319.45, 5,499.91 | 708, 728 | 131, 138 | 96.93%, 94.60% of cpu, clean | the same on Data | about 45 a comparison |
| three | 5,657.18 | 807 | 145 | 4,795; 73.19% clean | exactly three keys written out, no loop | opening three keys by name |
| absorb | 5,676.83 | 750 | 183 | 6,823; 104.09% FAILS | no loop over the keys: `(case (case (case L b) b) b)`. A hit gives back the signers' list, whose own head hits again in the next frame; a miss gives the rest of the keys, [] at the end | always three comparisons |
| absorb-y, -d | 5,574.39, 5,809.45 | 745, 720 | 175, 159 | 85.72% clean; 113.50% of cpu FAILS | a hit as `(constr 0 y n)`; on Data | the same |
| r-eq | 5,270.89 | 738 | 141 | 6,531; 98.92% clean | half a comparison handed on instead of the signer | 20 bits |
| r-list | 5,268.10 | 728 | 146 | 8,295; 125.14% FAILS | the loop takes the list | |
| r-count | 5,467.33 | 768 | 143 | 6,795; 102.82% FAILS | v-count on b87-e | |
| v-pass, r-cell, l-handed, l-stack, turn | 5,240.41, 5,286.87, 5,481.18, 5,439.64, 5,655.00 | 734, 750, 770, 772, 796 | 142, 136, 145, 139, 149 | see Fragment | ways to keep the keys | |
| o-pred | 5,552.88 | 783 | 149 | 6,895; 104.39% FAILS | inner loop answers a bool, the outer loop decides | a second knot |
| o-push | 5,781.81 | 802 | 163 | 7,295; 110.53% FAILS | the outer loop pushes itself for every signer | |
| o-fold | 5,618.91 | 777 | 156 | 6,995; 196.94% FAILS | fold from the last signer; the state is the context's rest (two fields), a hit drops one | walks every signer |

## Built, keys outside
| File | Price | Bits | Steps | Worst share | What |
|---|---|---|---|---|---|
| e2-ko | 5,231.84 | 699 | 166 | 43.18% clean | e2 with the lists swapped, signers' cell named (= N-key-s) |
| e2-ko-dig | 5,351.09 | 692 | 183.3 | 43.28% clean | the same, signers dug out each time |
| e2-ko-d | 5,246.96 | 669 | 148.7 | 46.88% of cpu, clean | e2-ko on Data |
| e2-ko-dig-d | 5,366.21 | 662 | 166 | not run | e2-ko-dig on Data |

## By hand only
- Using "at most one key may be missing" for keys outside: the end needn't put the closure back, but the hit still has to pop it (n1 in t2-grid does this already).
- `#mkCons` or a constr as the mark for "one miss used up", over three frames: always 5 comparisons against 4.33, and the mark is 40 bits or more.
- The keys as a Value, one #lookupCoin a signer: about 480 bits for what takes 373 in v2b.

## What would have to change
- v2b: 7 bits at up to 2.8 scored steps and 2 steps a stranger more. b87-e: 3.4 less and 2 steps a stranger less, with 3 bits spare.
- Or a way to keep the keys for 13 bits or fewer over the 698-bit program, at up to 5 scored steps and 64 steps a stranger. The table has nothing between 7 (the option, 14 steps too slow) and 18.

# Second task: 5,000.00 or less, the large-batch gap allowed (31 December, on battery)

**No find: nothing right on the quick tests at 5,000.00 or less.** The best right program is still 5001c (5,000.38). `gap-p-d.src` here is the known 668 (5,002.52) and `gap-p.src` the known 698 (5,002.10), rebuilt from hand. Written by `gen4.py` and `gen5.py`. Names with UNSAFE- are wrong on ordinary transactions.

## What each size allows (44 x bytes, bytes = (bits + 1) / 8 rounded up, plus 2)
| Usable bits | Run at most | From 668 (run 1,218.5) | From 698 (1,042.1) |
|---|---|---|---|
| 663 | 1,260 | 5 bits less, 41 more to run (6 steps) | |
| 671 | 1,216 | 3 bits more, 2.52 less to run | |
| 679 | 1,172 | 11 more, 46.5 less | |
| 695 | 1,084 | | 3 bits less, 42 more (6 steps) |
| 703 | 1,040 | 35 more, 178.5 less | 5 more, 2.10 less (the known 5-bit trade gives 1.72: that's 5001c, 703 bits, no spare) |
| 711 | 996 | 43 more, 222.5 less | 13 more, 46 less |
Builtins alone: a #headList is 7.84, #tailList 7.73, #dropList 8.65 + 0.14 a place, #unConstrData 3.62, #unListData 3.72, #unBData 3.30, #equalsByteString 2.15, #equalsData 80.55. The order of the two operands changes nothing (all hashes are 28 bytes). By hand I found no swap at equal bits and steps that gives 0.38; #tailList for the purpose's #dropList is 1.05 cheaper but needs a lambda (4 bits, a step).

## Comparisons in the three scored runs
Signers outside: 1+2, 2+3, 1+3, on average 4 (12 in all, for any one order of the keys). Keys outside: 3, 5, 5, on average 4.33. If the second signer starts at the keys after the matched one: 2, 3, 3, on average 2.67.

## Built
| File | Price | Bits | Run | Wrong | What |
|---|---|---|---|---|---|
| gap-e1-d, gap-e1 | 5,274.26, 5,229.84 | 664, 694 | 1,490, 1,314 | 0 | the coordinator's lead: the maker takes the signers' list, main `[F [F S]]`, end `(\ _ [E h])` |
| e2-dig-d | 5,251.03 | 662 | 1,511 | 0 | the same with the end as a function that takes h, y and the rest: 2 bits less, **inside 663** |
| gap-open-d, gap-open | 5,187.45, 5,143.03 | 680, 710 | 1,315, 1,139 | 0 | the maker takes the list AND the keys are opened once: the walk itself waits for the list and opens it for every key |
| gap-one-d, gap-one | 5,155.29, 5,110.87 | 688, 718 | 1,239, 1,063 | 0 | one start, the second hit leaves a waiting function |
| gap-after-d, gap-after | 5,183.11, 5,241.50 | 719, 749 | 1,135, 1,018 | 0 | second signer starts after the matched key; the list handed on still holds that signer, so if those keys run out the end tries them against all keys |
| gap-after-e-d, gap-after-e | 5,238.50, 5,296.89 | 715, 745 | 1,190, 1,073 | 0 | the same with the end of e2 |
| UNSAFE-asc-d, UNSAFE-asc | **4,964.65**, 5,023.04 | 686, 716 | 1,093, 975 | 1,082 | gap-after without the second try |
| UNSAFE-asc-chain-d, UNSAFE-asc-in-d | 4,976.19, 4,971.88 | 686, 700 | 1,104, 1,012 | 1,082, 1,685 | the same, keys as a chain; next keys written out in the hit |

- **The lead (gap-e1-d).** 664 bits is right, and the missing bit exists (e2-dig-d, 662). The trouble is the run: the second pass digs the keys out again for about 272, and 41 is all there is. Digging once means the maker holds `(\ g m (case m g))`: 20 bits. Or the walk waits for the list (gap-open): 12 bits over the 668 and about 97 more to run.
- **UNSAFE-asc-d would win by 35, but it's wrong for ordinary transactions:** it refuses a good pair when the second signer's key comes earlier in the datum than the first one's (keys carol, alice, bob). It must not be posted. The repair in gap-after-d costs 33 bits and 42 to run; there's room for 1 bit and 35.

## By hand only, over the 668
- The option, the purpose, the context and the transaction through one helper `(\ x (case [#unConstrData x] #dropList))`: 10 bits more, about 12 steps more. One that also takes the head: 16 more. "Field n of x" as a helper: 30 more.
- Next key and restart through one walk that takes a list, `[q q n y]` and `[q q KEYS]`: 18 more.
- The end calling the whole main line again: right for the first hit, wrong once one signer has matched (it would want two more). Every way to hand on "one so far" costs more than the 22 bits saved.
- The end trying the same signer again (28 bits, not 54): never gets past a stranger.
- Remaining keys as the state (a hit gives the rest, a miss rebuilds the list): about 120 more.

`moves.sh`, 7 s each, slack 300, from e2-dig-d, gap-e1-d and gap-open-d: 5,238.3, 5,219.2, 5,143.0. Too short to say anything. Nothing longer was run (battery).
