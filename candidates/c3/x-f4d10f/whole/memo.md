# whole: build what's expected and compare once

**Result: build-and-compare loses on every contract where I could price it.** Useful side finds came out of the attempt. None is better than what other sessions have now, and nothing of mine has passed a full check. "0 wrong" below means the quick check only (`moves.sh --check`, about 10,000 transactions).

## Counter: build-and-compare against field by field
Measured inside the best layout, `planner/cl1.src` (someone else's, 7,937), changing only the test of the output.

| File | Test of the output | Price | Bits | Steps |
|---|---|---|---|---|
| p0 (= cl1) | value by equalsData, then new number minus old number is 1 | 7,937 | 995 | 265 |
| p1 | value, then the whole datum against a built `Constr 2 [n+1]` | 8,511 | 1,086 | 264 |
| p2 | one comparison of the rebuilt list [value, datum, the output's own script field] | 9,022 | 1,167 | 277 |

- p1: 91 bits dearer. Building a datum takes constrData, mkCons, iData, addInteger and an empty list. Taking the number out takes unIData and an opener the program already has.
- p2: 172 bits and 12 steps dearer. It saves one comparison, one `case .. error` and nothing else.
- The address can't join that comparison. A wrong address means "try the next output", a wrong value or datum means "refuse".
- The reference script is free in `ours.ak`, so a whole output can only be compared after putting its own script back.
- No tag check is needed on the new datum: NoDatum has no field, a hash is bytes and unIData refuses it.

## Counter: my own layouts
| File | Idea | Price | Bits | Steps |
|---|---|---|---|---|
| c1, c2, c5 | one search with a handler; the handler comes back at the end of the list; after the hit the handler is `unit`, so a second hit applies `unit` and fails | 8,970; 8,771; 8,678 | 1,213; 1,169; 1,165 | -; 229; 222 |
| c8 | the search takes the whole list of fields and reads its key from it | 8,611 | 1,150 | 224 |
| c3, c7, c10 | a fold: the state goes from handler to `unit`, no second search | 8,848; 8,718; 8,710 | 1,129; 1,115; 1,110 | -; 251; 253 |
| c9, c12, c13 | whole field lists passed on, second-field helpers | 9,136; 9,128; 8,996 | 1,172; 1,214; 1,190 | 263; 247; 247 |
| k1 | `inversion/ct3` with `(case [#tailList t] (\ outs ..` | 8,244 | 1,042 | 270 |

- My best own layout, c8, is 155 bits dearer than cl1 and 41 steps shorter: 674 in all. The `case fields handler` opener makes the difference.
- The fold is 40 bits smaller than c8 and 29 steps longer, because it can't stop at our own input. It would win only if our input came last.

## Other contracts
| File | Price | Now beaten by |
|---|---|---|
| shop s1, s4, s8, s9, s11 | 6,545; 6,472; 6,443; 6,363; 6,340 | 6,044 |
| swap w3, w4 | 6,759; 6,650 | 6,364 |
| swap x1 (`inversion/sw7` with the tailList line) | 6,321 | same price as 0d26ba's `swap-6321.src`, already in the queue |
| owner o2 | 3,307 | same price as 0d26ba's |
| time-lock t2 | 5,105 | 4,996 |
| two-of-three b3 | 5,386 | 5,160 |

- **valueContains isn't exact** for shop and swap. It fails on negative amounts, and a negative price is a whole number the organiser's contract accepts. Not built.
- **lookupCoin with two empty strings** beats walking to the ADA by 12 bits and 6 steps (s1 against 6,601). It's right for zero, negative and missing amounts.
- **Redeemers, compared with a built map**: not built or measured. By count it needs a map, a pair, a list and `Constr 1 [own]`, over 100 bits, against about 30 for tailList and `case .. error`. The purpose is already settled by our own reference, so it gives nothing free.
- **owner, time-lock, two-of-three**: I found no whole comparison that settles two questions. I didn't search for one by machine.
- **Escrow**: read, no new program. Its award already compares a whole built payment, and that pays there because all four fields are fixed.

## What carries over
1. When does building pay? When every field is fixed and a mismatch always means the same thing. Escrow's payment qualifies, the counter's output doesn't.
2. `(case [#subtractInteger new old] error REST)` checks "exactly one more" and branches at once.
3. `(case [#tailList t] (\ x ..` for a second element whose rest is also wanted: 7 bits less than two cases.
4. A hit can hand back `[#dropList 6]` instead of `unit`; the waiting list goes into it. 16 bits on shop and swap (found separately by others).
5. An empty bytestring costs 1 to 8 filler bits depending on where it stands. Moving equal code past it saved up to 7 bits in shop: `pos.py` shows the filler, `var*.py` tries the orders.

## Checks
- No full check has passed on any file here. The one for k1 was ended from outside (exit 143) and not repeated, since cl1 is cheaper. I withdrew x1's from the queue as a duplicate.
- k1 and x1, why only a spend opens them: k1 needs our own reference to equal an input's reference, and no other purpose has one in its first field. x1 opens the info by dropping its own tag, and only a spend leaves a datum.
