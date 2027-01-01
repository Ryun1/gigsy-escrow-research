# two: H12, H13 and two ideas of my own on two-of-three (session 398a15, 30 December 2026)

**No find. Nothing went to keep.sh.** Best stays 5,086.734 (686 bits). Nearest layout of mine: `j-once.src`, 5,238.77 (703 bits), 152 over.

All prices are measured, before rounding, with `p.py` (engine and moves.sh --check). Steps are the average of the three scored runs, by `p.py`, which counts the control k5 at 158.0. Every exact file: 0 wrong of 10,003. `gen.py` writes every program. Suffix `-d` compares Data (30 bits less, 15 to 18 steps less, about 191 lovelace more to run), no suffix compares bytes; the dummy layouts exist on Data only.

Control: k5 5,088.46 (681, 158.0), k5-d 5,103.58 (651, 140.7). k5's loops are 283 bits: main 94, outer names 12, inner start 69, inner names and test 19, next signer or key 77, hit 12.
To win: 679 bits at 6 steps more than k5, 671 at 12 more, or 695 at 7 fewer.

## H12, one loop over both lists: lost, by 55 bits or more
| File | Price | Bits | Steps | What | The part to blame (bits by hand) |
|---|---|---|---|---|---|
| o-inl | 5,528.46 | 767 | 158.0 | keys outside; key and rest are arguments; "all signers again" written three times | the three starts: 27 bits of `[#unListData s]` in each |
| UNSAFE-o-sig, -d | 5,568.73, 5,569.15 | 762, 732 | 164.0, 148.0 | signers outside, the start shared | signers outside cost 28 bits more to open; the start takes two arguments it doesn't use. **Bytes version: 4,194 batch mismatches** (mem to 121%) |
| o-share, -d | 5,585.85, 5,600.97 | 749, 719 | 179.0, 161.7 | keys outside, the start shared | self, key and rest are handed on with every comparison: 48 bits and 6 steps each time |
| o-list, -d | 5,669.09, 5,684.20 | 757, 727 | 184.7, 167.3 | the outer list handed on whole | the outer cell is opened again for every comparison |
| o-wait, -d | 6,192.02, 6,207.14 | 825, 795 | 203.0, 185.7 | the count is a function that waits | that function is a fourth thing handed on, and the first one needs a lambda with a start inside |

- The best single loop is still 0d26ba's o1 (w2-0d26ba: 5,333, 736 bits, and it FAILS the batch check). By hand, its body is 5 bits *less* than k5's. It loses 32 bits in main (each start names the function twice and the inner list) and 28 because signers outside are dearer to open: 55 in all.
- Why: k5's inner function holds the key and the rest without passing them. One loop saves its 69-bit start, then pays about as much to pass them on, and more to begin twice.
- The count as a list that shrinks, or as which of two bodies runs: by hand only. A second body is over 100 bits. A list needs a `case` at the hit (19 bits) and has to be handed on (16).
- Refusals end by themselves: when the outer list is empty, a `case` with one branch fails.

## H13, the knot j = (\ l k [(case l k) k]): lost, by 22 bits at least
| File | Price | Bits | Steps | What | The part to blame (bits by hand) |
|---|---|---|---|---|---|
| **j-once**, -d | **5,238.77**, 5,297.89 | 703, 673 | 167.0, 149.7 | j knows the outer function already: `t = \ l [(case l g) g]`, main is `[t [t KEYS]]` | the helper costs 58 bits and saves 36 in main; the inner loop can't use it. 22 over |
| h-test, -d | 5,382.16, 5,397.28 | 715, 685 | 175.0, 157.7 | the test inside an inner loop that takes the whole list (applied to itself, so not really j) | the list gets a name and a `case` of its own: 17 steps |
| j-plain, -d | 5,423.70, 5,438.82 | 717, 687 | 181.0, 163.7 | j for both loops, k5's miss | j is 62 bits, saves 22 inside and 4 in main: 36 over, 23 steps |
| j-dummy | 5,501.60 | 672 | 171.3 | the end of a list calls the test with the context, which equals no key: a miss, the inner end and the next key are all just `j` | j grows to 95 bits; the wrapper to 35 and the hit to 28. 21 over k5-d, and 31 steps |
| j-next, -d | 5,523.24, 5,538.36 | 728, 698 | 182.7, 165.3 | the inner end takes the keys left off the stack | that end is 58 bits by itself |
| j-stack | 5,568.68 | 687 | 174.7 | j-dummy without the double start: what a hit does waits as an argument | one lambda and two hit functions cost 15 bits more than the double start and wrapper |
| j-end, -d | 5,869.72, 5,884.84 | 745, 715 | 220.0, 202.7 | what happens at the end is handed to j | a third argument in every round: 45 steps |
| UNSAFE-j-dummy-wrap | 5,371.91 | 655 | 171.7 | j-dummy with the plain `(\ _ unit)` | **opens 630 of 10,003**: when the keys run out the context meets itself, that's a "hit", and the wrapper takes the half-applied function for a success |
| UNSAFE-j-dummy-sig | 5,298.22 | 685 | 147.0 | j-dummy with the signers outside | 0 wrong of 10,003, but **6,350 batch mismatches**: equalsData runs three times for each cosigner |

- The 22 bits don't come off: the inner loop is the only one that must go on when its list ends, and every way to say so costs 32 bits or more inside j (`(\ k [k c])` is the least).
- Other argument orders: `case` gives head, then rest, so what a miss hands on is always the rest first. j has to take the list first (argued, not built).
- The dummy trick needs Data: #unBData fails on the context. With signers outside Data breaks the batch budget, so only keys outside remains.

## My own two
**A. Choices instead of a second search** (majority = a ? (b or d) : (b and d)), no wrapper.
| File | Price | Bits | Steps | The part to blame |
|---|---|---|---|---|
| maj-rest, -d | 5,639.38, 5,654.50 | 768, 738 | 167.7, 150.3 | first search as in k5, then the keys left by name. `case` on a unit is just its branch, so g works with a unit for the rest, but the second half is 87 bits dearer than searching again |
| maj-lazy, -d | 6,316.94, 6,346.76 | 865, 835 | 188.7, 170.0 | three keys opened by name: 66 bits; five calls with three arguments: over 150 |
| maj, -d | 6,354.01, 6,383.83 | 873, 843 | 187.7, 169.0 | the same, and the last key is written out twice |

**B. Of every two keys, one has signed**: three searches that can only fail, so the inner end needs nothing.
| File | Price | Bits | Steps | The part to blame |
|---|---|---|---|---|
| cnf, -d | 6,259.22, 6,171.84 | 858, 798 | 185.0, 161.0 | two tests in the loop (43 bits more, 73 on bytes), three calls (144), keys by name (66) |
| cnf-hand, -d | 6,381.83, 6,338.46 | 876, 816 | 190.0, 166.0 | the next pair handed on: one more argument than cnf |
| cnf-rest, -d | 6,840.15, 6,796.77 | 950, 890 | 199.0, 175.0 | later keys opened where they're used, several times over |

By count only: the keys as a Value, tested with #lookupCoin, saves the inner loop but needs three #insertCoin or a fold, about 900 bits in all.

## The counter's trick here (u0 in count-hand): counted, 16 bits short, that version exists already
Asked by the coordinator: a hit starts the search again with a continuation of another type, and the end tells two from one by type, with no wrapper and no second start.
The inner start (69 bits) stands in k5 only once, so what can go is the wrapper (18) and the second outer start (34): 52 bits. Against that, by hand:

| Form | A hit | Main | Over k5 |
|---|---|---|---|
| k5 | `m`, 12 | 94, wrapper included | 0 |
| the continuation k is an argument, a hit is just `k`, the rest of the keys is handed on; the first k is `[g (\ _ unit) g]` | 12, and 22 more for g to take a list | 90; the miss 2 less | **16. This is u6.src in w3-0d26ba: 697 bits, 167 steps, 5,232 measured there** |
| the continuations wait on the stack: `[(case KEYS g) g g g (\ _ _ unit)]`, hit `(\ w (case m w unit))`; one hit only leaves a unit with arguments waiting, which fails | 45 | 96 | 35 |
| the same, a hit is `(\ w [w m])` | 32 | 114 | 40 |

- Nothing new was within 20 bits, so I built nothing.
- Why the counter gains and this one doesn't: there the end of the list must be reached anyway ("no other"), so the test at the end is free, and only one walk gets there with a list. Here a second hit ends the program at once. Going on to the end costs at least two more comparisons, about 145 lovelace each by hand.
- The end of the signers already tells types apart: `(case m z)` fails on an empty list, and on a unit it just gives z (used in maj-rest).

## Searches with my copy of f4d10f's core2 (`core/`, logs in `log/`)
arch/synth-two had no memo when I began, so I read its class off the code: lambdas, `case` on lists and bools, one comparison, both lists; j and single loops are among its starting shapes. I added two things it can't say: **the context as a value that equals no key** (--dummy) and **a unit as a value and under a `case`** (--ucase). I also switched off its bound on what follows a comparison, which the dummy makes false. The other bounds are its author's.
Controls: my copy still prices k5, k4, 5116, u6, d6 and t6 as before; it finds k5 again from a hole for main and from a miss and hit left open, and j-dummy from an open hit or an open end.

| Start (`?` is open) | Under | Result |
|---|---|---|
| k5's loop, main open, units allowed | 5,087 | finished: only k5's own core |
| k5-d's loop, main open, units allowed | 5,104 | finished: only k5-d |
| j-dummy, main and hit open | 5,086.72 | finished: nothing |
| j on Data, main, hit and end open, dummy allowed | 5,086.72 | finished (115 million choices): nothing |
| the same on bytes, no dummy | 5,086.72 | cut off at 120 s: says nothing |
| k5, hit and miss open, units allowed | 5,086.72 | cut off at 120 s: only k5 so far |
| k5's names, all else open, units allowed | 5,086.72 | cut off at 120 s: says nothing |
| one loop `\ x m f l` with an end, on Data | 5,086.72 | cut off at 120 s: says nothing |
| nine more open j and single-loop starts | 5,086.72 | 8 s each, cut off: say nothing |

`moves.sh`, 90 s each: j-once falls back to the known 5,086.73 (686 bits), no lower; h-test 5,382.16, no gain; j-dummy 5,499.88 (677 bits), which finished with nothing better.

## Checks
- `moves.sh --check`: every file in the tables, 0 wrong except UNSAFE-j-dummy-wrap.
- `batch.py` clean: j-once, h-test, j-dummy, j-stack, o-inl, maj-rest. Mismatches: UNSAFE-o-sig, UNSAFE-j-dummy-sig. It uses the first scored transaction only; `batch_row.py` for the other two wasn't run.
- `people.mjs`, 1,860 cases, 0 wrong: j-once, h-test, j-dummy, UNSAFE-j-dummy-sig, j-stack, o-inl, UNSAFE-o-sig, maj-rest. (h-test was checked under its old name, j-test; the same program.)
- Not checked for batches or with people.mjs: o-share, o-list, o-wait, j-plain, j-next, j-end, maj, maj-lazy, the cnf files, and every -d file. any.sh and keep.sh: none.

## What would have to change
- H12: a single loop that needn't hand on the key and the rest (48 bits), or starts for under 20 bits.
- H13: a list's end that goes on for 10 bits instead of 32, or a contract with three loops whose lists may simply fail at the end. By count j then costs 62 and saves 22 a loop, so it breaks even at three.
- The tie at 5,086.73 needs 2 bits from k5 (681) or 4 from k5-d (651). None of these layouts leads there.
