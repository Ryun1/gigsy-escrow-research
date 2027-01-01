# Loops: cheaper ways to search a list (30 Dec, x-f4d10f/loops, Q132)

Prices are from `moves.sh --check` (all 10,000 or so of the judge's transactions, 0 wrong for every file named here). **No file here has passed the full check**: slot.sh refused on battery, then any.sh was stopped, and the one hand-in (counter q5) was killed from outside (exit 143) while it waited in the queue. By then others had cheaper files.

## 1. The knot, in bits and steps
L is the list, T the test (true is a hit), both left out of the counts. A step is 6.9, a bit 5.5. Bits and steps are counted by hand; the A to B difference (2 bits, 3 steps) is measured on owner, time-lock, shop and swap.

| Form | Bits | Steps, hit in round 1 | Steps for each miss |
|---|---|---|---|
| A `[(\ s [s s L]) (\ s l (case l (\ x (case T [s s] (\ _ unit)))))]` | 119 | 14 | 8 |
| B `[(\ g (case L [g g])) (\ s x r (case T (case r [s s]) unit))]` | 117 | 11 | 8 |
| C `[(\ g [(case L g) g]) (\ x r s (case T [(case r s) s] unit))]` | 117 | 11 | 8 |
| one shared `(\ s [s s])` | 40 once, then 20 less a loop | | |

- C is B with self last. Same price (escrow e2 ties the best at 10,301). It's useful when the list's expression should end in a function.
- **Can `[g g]` be shared?** Binding `(\ s [s s])` costs 40 and saves 20 a loop: even at two loops, a gain from three. Naming `[g g]` for a double search costs 4 bits more than writing it twice.
- **Can s be named once, or g dropped?** I found no way. A loop has to copy itself: a binder used twice outside (36 bits with its application) and a parameter used twice inside (32). Writing the body twice costs over 70. No builtin copies a function, and Church numerals cost 52 for a "2" and build every round in advance.
- **Which rounds are paid for.** Owner, swap and time-lock always hit in round 1 of the scored transactions, so there the miss branch costs bits only. Shop misses 0.5 times on average. Two-of-three makes 4 comparisons, 2 of them misses. Counter: first input, first output, then one more output.

## 2. Counter: one search for all three, 10,497 to 8,111
`c1.lay` to `q5.lay`. `find key k list`: the first record whose first field is `key`; `k` gets the rest of its fields, then the rest of the list. **At the end of the list it returns `k` itself.** So one helper does "find one" and "then no other":
- first two searches: k is a function, so nothing found ends in a function, which isn't unit: refused.
- last search: k is `unit`. Nothing found gives unit. A second payment applies unit to something and fails.

| File | Bits | Price | Change |
|---|---|---|---|
| best before | 1,503 | 10,497 | three loops written out |
| c1 | 1,219 | 8,986 | one search; new - old used as a case index, instead of building the datum and comparing Data |
| c2 | 1,199 | 8,833 | the hit doesn't name the rest of the list, `case` passes it on |
| c3 | 1,181 | 8,807 | helper for the two numbers |
| c4, c5 | 1,176; 1,161 | 8,860; 8,865 | own reference through the same helper; shared opener without continuation. Fewer bits, more steps |
| (0d26ba Q11) | 1,048 | 8,350 | their opener `(\ k x (case [#unConstrData x] (\ _ f (case f k))))` with this search |
| q1 | 1,037 | 8,262 | headList written out: 4 uses don't pay for a name |
| q2 | 1,042 | 8,243 | number reader written out |
| q3, q5 | 1,019 | 8,111 | the number reader bound as a **branch**, `(case d num)` |
| (planner cl1, 0d26ba W01) | 995 | 7,937 | not mine: the search is itself applied to a record. Better than mine |
| r1 | 991 | 7,966 | cl1 without naming `[W o]`: a byte less, but opens our output twice |

`case (new - old) error THEN`: only a difference of 1 picks THEN; 0 picks error, anything else has no branch and fails. It replaces an `equalsData` (about 65 lovelace of builtin) and the building of the new datum.

**Budget.** On q5 (`outs.py`), every extra input costs 2,633 mem and 1.80M cpu (theirs 3,894 and 2.58M), every extra output 2,633 and 1.88M (theirs 6,118 and 3.56M), and the fixed part is less than theirs too. It allows one redeemer, so there are no batches. It fits where theirs does.

**Why only a spend.** The key is the purpose's first field. A policy, credential, voter or index never equals an input's reference (a record of a hash and a number), so the first search ends in a function.

A 60 second `moves.sh` on q5 found nothing.

## 3. Two of three: a search that returns the rest of the list, 5,446 to 5,158
Two hits = search, then search what's left: `(case (case S [o o]) [o o])`. A hit is just `r`. The leftover list isn't unit, so `[(\ _ unit) ..]` throws it away (18 bits). Passing a hit handler instead costs 16 bits more.

| File | Bits | Price | |
|---|---|---|---|
| t1 | 681 | 5,361 | nested loops, keys opened again for each signer |
| t2 | 701 | 5,288 | keys named: 20 bits, saves opening them once more |
| t3, t8, t9 | 763; 742; 740 | 5,458; 5,286; 5,305 | keys compared one by one, no inner loop: about 60 bits more, fewer steps |
| t5 | 680 | 5,201 | rest returned, form A outside |
| t6, t6a | 680; 685 | 5,160; 5,158 | rest returned, form B; t6a opens the context with a second case |
| (0d26ba om5) | 671 | 5,141 | not mine: one loop over pairs, `(case ks (case S [g g]))`. Better than mine |
| t10 | 728 | 5,562 | one loop with both lists as parameters |

- Not built, only counted by hand: at most one key missing (outer loop over keys), 23 bits more than t6 and more comparisons; a general `any` used for both loops, about 70 more; adding up hits, over 50 more.
- **Budget.** `slope.py` says any batch that fits theirs fits t6a, t2 and om5. Each extra signer costs t6a 5,103 mem and 4.17M cpu, om5 5,999 and 4.43M.

## 4. Smaller things measured
| Contract | File | Price | What |
|---|---|---|---|
| owner | o1, o2 | 3,349; 3,307 | form B; then `(case (case [#unConstrData c] #dropList) (\ tx rest ..` for the context, 5 bits. **o2 misses the budget at 29 batch sizes** (for instance 72 locks and 67 other signers): it opens the datum every round, so it isn't exact |
| owner | o3, o4 | 3,405; 3,397 | shared second-field opener: 7 bits more with two uses. Opening the context twice instead of naming tx and rest is 6 bits less, and dearer to run |
| time-lock, swap | tl2, sw2 | 5,104; 6,758 | form B, and `#dropList` for `(\ a b b)` |
| shop | s2, s3 | 6,528; 6,472 | the same; then `[#lookupCoin $ $ [#unValueData v]]` for the ADA, 7 bits less than two heads and two cases |

All of these have been passed by others since. I didn't run a budget check on tl2, sw2, s2 or s3.

## 5. Escrow: nothing found
- Its helper is already form B with a test as parameter, and its hits already return a builtin that eats what waits. Form C ties (e2, 10,301).
- e1, a loop of its own for our input, without the `(constr 1 res)` trick: 10,750, 85 bits more.
- The key-first search doesn't fit, by argument: signers aren't records, and an output has to match as a whole, because a wrong payment to the winner may come before the right one.
- The subtraction trick doesn't fit: the deadline is an inequality.
- I priced only those two variants and ran no search on it, so this isn't proof that nothing is there.

## 6. Not looping at all (by argument, nothing built)
I know of no builtin that tests membership in a list of unknown length. The Value builtins need a map of maps, and turning signers into one is itself a loop. `equalsData` on whole lists needs the length. `dropList` needs the position, which no input gives (the redeemer may be anything).

## Files
`*.lay` are sources in named pieces, `lay.py` joins them into `.src`, `p.sh NAME FILE..` prices them. `queue.sh`, `queue.txt`, `anyall.sh` and `any-*.log` are leftovers: nothing ran through them.
