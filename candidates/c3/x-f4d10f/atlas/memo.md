# Atlas of idioms (Q129, session f4d10f, 30 December 2026)

Every row below was run on the judge's own machine (scalus 1.5.0, protocol 11, `v3-costs.json`), with good and bad inputs. **Net** = 5.5 a bit + run cost; bits and run leave out `K`, what comes next. Run is the average over the good inputs only. A name in hand costs 12 bits and a step, as in a program. Constants that hold bytes (`$`) move a few bits with alignment. Make it again: `.venv/bin/python candidates/c3/x-f4d10f/atlas/atlas.py [WORDS OF A JOB]` (a second). A row marked WRONG lets a bad input through, and is there as a warning.

## Which builtins exist
Tags 0 to 100 all decode and evaluate as bare builtins. I ran arrays (`listToArray`, `indexArray`, `lengthOfArray`), `insertCoin`, `lookupCoin`, `valueContains`, `unValueData`, `scaleValue`, `readBit`, `countSetBits`, `xorByteString`, `andByteString`, `byteStringToInteger` and `expModInteger` on arguments; the rest of the rare ones were only loaded. **`multiIndexArray` (tag 101) and up don't exist.** `case` works on integers, booleans, unit, lists and pairs; not on Data ("before protocol version 12"), Values, arrays or bytes. The result must be the unit constant: true, 1 and `constr 0` are refused.

## What beats BLOCKS.md (each is a rewrite)
1. **b = a + 1** as Data: `(case [#subtractInteger [#unIData b] [#unIData a]] error K)`. The difference is the branch number. 84 bits against 121 for building a + 1. For an inline datum `o`, take the integer out with `(case [#unConstrData o] (\ _ #headList))`: 124 bits against 202, run 136 against 266. No tag check is needed: no datum has no field, and a datum hash holds bytes, which unIData refuses.
2. **Integers in hand, equal**: `(case [#subtractInteger a b] K)`, 49 against 54. If they are still Data, compare them whole.
3. **Say a comparison so that false is the good answer**: one branch, 5 bits less. `a >= b` is `(case [#lessThanInteger a b] K)`.
4. **Skip one, then two names**: `(case [#tailList l] (\ a r K))`, 45 against 52 for two cases.
5. **Datum fields straight from the purpose**: with `op = (\ k x (case (case [#unConstrData x] #dropList) k))`, `[op [op [op (\ a r _ _ K)]] PURPOSE]`. The purpose's tag 1 drops the reference, the option's 0 and the datum's 0 drop nothing. Only a spend survives. 80 bits against 115.
6. **Member of a list**: the loop is the branch of `case` (session 0d26ba found this too): 162 against 164 bits, run 319 against 340.
7. **A search that hands back the rest of the list** (`t` on a hit) can be run again on it: two of three is `[(\ f [(\ _ unit) (case (case SIGNERS [f f]) [f f])]) LOOP]`, with the three keys as an inner loop, not three names.
8. **Exactly one match**: evaluate the rest first and let the ending be anything that isn't unit: `[(\ r (case TEST r (case r error unit))) (case t [s s] nil)]`. 227 bits against 304 for two loops.
9. **ADA of a small value**: `[#lookupCoin $ $ [#unValueData v]]`, 152 against 159 bits, net 21 less. With tokens in the value unValueData gets dearer (about 7.6 a node), so it can lose there.
10. **Check a head, take the second**: `(case l (\ h (case TEST #headList)))`, a waiting builtin instead of a name (from time-lock 4,996), 91 against 111.

## What never wins here, and why
- **Arrays**: `[#indexArray [#listToArray l] n]` has the same 72 bits as dropList and head, and 25 more run. Asked twice (fields 2 and 9) it's 5 net better than naming at best, a tie.
- **valueContains**: needs a second Value, so insertCoin and an empty one: 197 bits or more against 156 for lookupCoin. Both ways round for equality: 1,301 against 449.
- **xor and countSetBits as "0 when equal"**: 109 bits against 54. The 5 bits saved on the branch don't pay for two builtins and `true`.
- **byteStringToInteger** to compare keys: 139 bits against 54, and 310 run against 122.
- **Two equalities in one**: joining the bytes runs cheaper (169 against 244) but takes 176 bits against 108; lists of two take 242.
- **A Value as a set of keys** (two of three): 646 bits against 334.
- **lengthOfArray as "exactly one"**: gives 1, but tailList is 14 bits less for the same job.

## Contracts (moves.sh --check: 0 wrong of 10,002 each; full check only where it says so)
| Contract | Price | File | What did it |
|---|---|---|---|
| counter | 8,045 | `cw5.src` | 1, plus blind-count's shared search `W` and inversion's builtin that waits. From my own line: 9,964 (1 alone), 9,070 (op), 8,822 and 8,497 (8, `cnt6-old.src`) |
| swap | 6,320 | `swap9.src` | inversion's sw7 with 4. My own line: 6,800, 6,758, 6,672, 6,629, 6,473 (`swap8.src`) |
| shop | 6,142 | `shop8.src` | 5 and 9. Loses to profile's 6,044 |
| two-of-three | 5,160 | `two7.src` | 7. Same price as inversion's tt11. 680 bits: one bit less saves a byte |
| time-lock | 4,996 | `tl5.src` | ties the best. `op` loses here: 5,252 (`tl6.src`), a Finite bound has tag 1 |
| owner | 3,307 | `owner1.src` | ties the best |

Lost: counter with one helper for both loop starts 8,559 (`cnt10`); datum opened in place 8,557 (`cnt11`); plain `op` for two of three 5,193 (`two8`, 15 bits less but more run). I tried nothing on escrow or secret. The restructuring search never ran on any of these: slot.sh was on hold, then the coordinator asked for less load.

**No file here has passed the full check.** My keep.sh run on cw5 was killed (exit 143) while it queued, and somebody has handed cw5 in again since. I took swap9 back out of the queue: session 0d26ba's swap-6321 has the same price and was ahead of it.

### Why nothing but a spend opens them
- **swap9, shop8**: `op` drops as many fields as the tag. Mint (tag 0) leaves the policy, bytes, which unConstrData refuses; withdrawal, certificate, vote and proposal (2 to 5) run out of fields. A search with no match runs into `case` on an empty list and fails. The redeemer itself is never read. More than one redeemer leaves a tail, and `error`.
- **cw5**: the first search needs an input whose reference equals the purpose's first field. That's bytes (mint), a credential, a number (certificate, proposal) or a voter, never an output reference. No match hands back a handler, which then meets a list and fails. After a match the third search runs over all the outputs that are left: another one at the address makes dropList take a Data for a list, and fails. Only the end of the list gives back the waiting `[#dropList 6]`, which goes on to the redeemers.

## The table

**equal or fail, then K (two keys, as Data)**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 419 | 54 | 122 | whole Data | `(case [#equalsData a b] error K)` |
| 540 | 84 | 78 | taken out | `(case [#equalsByteString [#unBData a] [#unBData b]] error K)` |
| 649 | 86 | 176 | ifThenElse, delayed | `(! [#ifThenElse [#equalsData a b] (~ K) (~ error)])` |
| 720 | 109 | 120 | xor, count the bits | `(case [#countSetBits [#xorByteString true [#unBData a] [#unBData b]]] K)` |
| 1025 | 158 | 156 | not less, both ways | `(case [#lessThanByteString [#unBData a] [#unBData b]] (case [#lessThanByteString [#unBData b] [#unBData a]] K))` |
| 1075 | 139 | 310 | as numbers, subtracted | `(case [#subtractInteger [#byteStringToInteger true [#unBData a]] [#byteStringToInteger true [#unBData b]]] K)` |

**equal or fail, then K (two keys, as bytes)**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 341 | 54 | 44 | equalsByteString | `(case [#equalsByteString a b] error K)` |
| 520 | 79 | 86 | xor, count the bits | `(case [#countSetBits [#xorByteString true a b]] K)` |
| 617 | 84 | 155 | wrap both | `(case [#equalsData [#bData a] [#bData b]] error K)` |

**equal or fail, then K (integers in hand)**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 318 | 49 | 49 | difference is 0 | `(case [#subtractInteger a b] K)` |
| 342 | 54 | 45 | equalsInteger | `(case [#equalsInteger a b] error K)` |

**equal or fail, then K (integers as Data)**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 413 | 54 | 116 | whole Data | `(case [#equalsData a b] error K)` |
| 518 | 79 | 83 | difference is 0 | `(case [#subtractInteger [#unIData a] [#unIData b]] K)` |
| 542 | 84 | 80 | equalsInteger | `(case [#equalsInteger [#unIData a] [#unIData b]] error K)` |

**b is exactly a + 1 or fail, then K (integers as Data)**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 545 | 84 | 83 | difference is 1 | `(case [#subtractInteger [#unIData b] [#unIData a]] error K)` |
| 780 | 121 | 115 | add, equalsInteger | `(case [#equalsInteger [#unIData b] [#addInteger 1 [#unIData a]]] error K)` |
| 851 | 121 | 185 | build a + 1 | `(case [#equalsData b [#iData [#addInteger 1 [#unIData a]]]] error K)` |

**an output's datum o is an inline integer, a + 1, or fail, then K**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 818 | 124 | 136 | take it out, difference is 1 | `(case [#subtractInteger [#unIData (case [#unConstrData o] (\ _ #headList))] [#unIData a]] error K)` |
| 1377 | 202 | 266 | build the whole datum | `(case [#equalsData o [#constrData 2 [#mkCons [#iData [#addInteger 1 [#unIData a]]] nil]]] error K)` |

**integer a at least b or fail, then K (as Data)**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 514 | 79 | 79 | a < b must be false | `(case [#lessThanInteger [#unIData a] [#unIData b]] K)` |
| 541 | 84 | 79 | b <= a | `(case [#lessThanEqualsInteger [#unIData b] [#unIData a]] error K)` |

**a is under b, both ways of saying it, loop on yes**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 314 | 49 | 45 | b <= a must be false | `(case [#lessThanEqualsInteger b a] K)` |
| 342 | 54 | 45 | a < b | `(case [#lessThanInteger a b] error K)` |

**a tag is 0 or fail, then K (tag in hand)**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 113 | 18 | 14 | one branch | `(case t K)` |
| 375 | 60 | 45 | equalsInteger | `(case [#equalsInteger t 0] error K)` |

**a tag is 1 or fail, then K (tag in hand)**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 140 | 23 | 14 | second branch | `(case t error K)` |
| 375 | 60 | 45 | equalsInteger | `(case [#equalsInteger t 1] error K)` |

**x is a tag-0 record or fail; its fields go to K**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 384 | 59 | 59 | tag, then the fields to a branch | `(case [#unConstrData x] (\ t (case t (\ f K))))` |
| 384 | 59 | 59 | both named | `(case [#unConstrData x] (\ t f (case t K)))` |

**x is exactly constr 1 [] or fail, then K**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 551 | 87 | 73 | tag, then fields | `(case [#unConstrData x] (\ t f (case t error (case f error K))))` |
| 659 | 99 | 114 | whole, a constant | `(case [#equalsData x (data d87a80)] error K)` |
| 695 | 100 | 145 | whole, built | `(case [#equalsData x [#constrData 1 nil]] error K)` |

**a list is empty or fail, then K**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 140 | 23 | 14 | second branch | `(case l error K)` |
| 273 | 42 | 42 | nullList | `(case [#nullList l] error K)` |
| 381 | 56 | 73 | length of the array | `(case [#lengthOfArray [#listToArray l]] K)` |

**a list has exactly one element or fail, then K**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 273 | 42 | 42 | tail is empty | `(case [#tailList l] error K)` |
| 311 | 49 | 42 | opened | `(case l (\ _ t (case t error K)))` |
| 313 | 48 | 49 | partial nullList | `(case (case l (\ _ #nullList)) error K)` |
| 409 WRONG | 64 | 57 | drop 1 (an empty list passes) | `(case [#dropList 1 l] error K)` |

**exactly one element x or fail, and x goes to K**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 442 | 69 | 62 | opened, tail in a case | `(case l (\ x t (case t error [(\ _ K) x])))` |
| 500 | 77 | 76 | chooseList waits | `(case l (\ x t (case t error (! [(\ _ (~ K)) x]))))` |

**element 0 of a list (12 long)**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 206 | 31 | 36 | headList | `[#headList l]` |
| 244 | 38 | 35 | opened | `(case l (\ x _ x))` |
| 475 | 72 | 79 | drop, head | `[#headList [#dropList 0 l]]` |
| 500 | 72 | 104 | array | `[#indexArray [#listToArray l] 0]` |

**element 1 of a list (12 long)**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 246 | 37 | 42 | cases, then head | `(case l (\ _ #headList))` |
| 339 | 50 | 64 | tails, head | `[#headList [#tailList l]]` |
| 475 | 72 | 79 | drop, head | `[#headList [#dropList 1 l]]` |
| 500 | 72 | 104 | array | `[#indexArray [#listToArray l] 1]` |

**element 2 of a list (12 long)**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 417 | 63 | 70 | cases, then head | `(case l (\ _ t (case t (\ _ #headList))))` |
| 472 | 69 | 93 | tails, head | `[#headList [#tailList [#tailList l]]]` |
| 475 | 72 | 79 | drop, head | `[#headList [#dropList 2 l]]` |
| 500 | 72 | 104 | array | `[#indexArray [#listToArray l] 2]` |
| 515 | 78 | 86 | case on a drop | `(case [#dropList 1 l] (\ _ #headList))` |

**element 3 of a list (12 long)**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 475 | 72 | 79 | drop, head | `[#headList [#dropList 3 l]]` |
| 500 | 72 | 104 | array | `[#indexArray [#listToArray l] 3]` |
| 515 | 78 | 86 | case on a drop | `(case [#dropList 2 l] (\ _ #headList))` |
| 587 | 89 | 98 | cases, then head | `(case l (\ _ t (case t (\ _ t (case t (\ _ #headList))))))` |
| 605 | 88 | 121 | tails, head | `[#headList [#tailList [#tailList [#tailList l]]]]` |

**element 4 of a list (12 long)**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 475 | 72 | 79 | drop, head | `[#headList [#dropList 4 l]]` |
| 500 | 72 | 104 | array | `[#indexArray [#listToArray l] 4]` |
| 515 | 78 | 86 | case on a drop | `(case [#dropList 3 l] (\ _ #headList))` |
| 738 | 107 | 150 | tails, head | `[#headList [#tailList [#tailList [#tailList [#tailList l]]]]]` |
| 758 | 115 | 126 | cases, then head | `(case l (\ _ t (case t (\ _ t (case t (\ _ t (case t (\ _ #headList))))))))` |

**element 5 of a list (12 long)**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 476 | 72 | 80 | drop, head | `[#headList [#dropList 5 l]]` |
| 500 | 72 | 104 | array | `[#indexArray [#listToArray l] 5]` |
| 515 | 78 | 86 | case on a drop | `(case [#dropList 4 l] (\ _ #headList))` |
| 871 | 126 | 178 | tails, head | `[#headList [#tailList [#tailList [#tailList [#tailList [#tailList l]]]]]]` |
| 929 | 141 | 153 | cases, then head | `(case l (\ _ t (case t (\ _ t (case t (\ _ t (case t (\ _ t (case t (\ _ #headList))))))))))` |

**element 6 of a list (12 long)**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 476 | 72 | 80 | drop, head | `[#headList [#dropList 6 l]]` |
| 500 | 72 | 104 | array | `[#indexArray [#listToArray l] 6]` |
| 515 | 78 | 86 | case on a drop | `(case [#dropList 5 l] (\ _ #headList))` |
| 1004 | 145 | 207 | tails, head | `[#headList [#tailList [#tailList [#tailList [#tailList [#tailList [#tailList l]]]]]]]` |
| 1099 | 167 | 181 | cases, then head | `(case l (\ _ t (case t (\ _ t (case t (\ _ t (case t (\ _ t (case t (\ _ t (case t (\ _ #headList))))))))))))` |

**element 7 of a list (12 long)**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 476 | 72 | 80 | drop, head | `[#headList [#dropList 7 l]]` |
| 500 | 72 | 104 | array | `[#indexArray [#listToArray l] 7]` |
| 516 | 78 | 87 | case on a drop | `(case [#dropList 6 l] (\ _ #headList))` |
| 1137 | 164 | 235 | tails, head | `[#headList [#tailList [#tailList [#tailList [#tailList [#tailList [#tailList [#tailList l]]]]]]]]` |
| 1270 | 193 | 209 | cases, then head | `(case l (\ _ t (case t (\ _ t (case t (\ _ t (case t (\ _ t (case t (\ _ t (case t (\ _ t (case t (\ _ #headList))))))))))))))` |

**element 8 of a list (12 long)**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 476 | 72 | 80 | drop, head | `[#headList [#dropList 8 l]]` |
| 500 | 72 | 104 | array | `[#indexArray [#listToArray l] 8]` |
| 516 | 78 | 87 | case on a drop | `(case [#dropList 7 l] (\ _ #headList))` |
| 1270 | 183 | 264 | tails, head | `[#headList [#tailList [#tailList [#tailList [#tailList [#tailList [#tailList [#tailList [#tailList l]]]]]]]]]` |
| 1441 | 219 | 236 | cases, then head | `(case l (\ _ t (case t (\ _ t (case t (\ _ t (case t (\ _ t (case t (\ _ t (case t (\ _ t (case t (\ _ t (case t (\ _ #headList))))))))))))))))` |

**element 9 of a list (12 long)**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 476 | 72 | 80 | drop, head | `[#headList [#dropList 9 l]]` |
| 500 | 72 | 104 | array | `[#indexArray [#listToArray l] 9]` |
| 516 | 78 | 87 | case on a drop | `(case [#dropList 8 l] (\ _ #headList))` |
| 1403 | 202 | 292 | tails, head | `[#headList [#tailList [#tailList [#tailList [#tailList [#tailList [#tailList [#tailList [#tailList [#tailList l]]]]]]]]]]` |
| 1612 | 245 | 264 | cases, then head | `(case l (\ _ t (case t (\ _ t (case t (\ _ t (case t (\ _ t (case t (\ _ t (case t (\ _ t (case t (\ _ t (case t (\ _ t (case t (\ _ #headList))))))))))))))))))` |

**fields 2 and 9 of a 12-field record, both to K**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 1239 | 180 | 249 | array, sndPair | `[(\ f [(\ m [(\ _ K) [f 2]]) [f 9]]) [#indexArray [#listToArray [#sndPair [#unConstrData x]]]]]` |
| 1243 | 183 | 237 | array, asked twice | `[(\ f [(\ m [(\ _ K) [f 2]]) [f 9]]) (case [#unConstrData x] (\ _ l [#indexArray [#listToArray l]]))]` |
| 1244 | 188 | 210 | drop 2, name, drop 6 | `(case (case [#unConstrData x] (\ _ [#dropList 2])) (\ o r [(\ m [(\ _ K) o]) [#headList [#dropList 6 r]]]))` |

**field 0 of a tag-0 record of 4 fields**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 346 | 52 | 60 | pair opened by a case | `(case [#unConstrData x] (\ _ #headList))` |
| 451 | 67 | 82 | the tag is what's dropped | `[#headList (case [#unConstrData x] #dropList)]` |
| 472 | 69 | 93 | sndPair | `[#headList [#sndPair [#unConstrData x]]]` |

**field 1 of a tag-0 record of 4 fields**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 479 | 71 | 88 | tail, head | `[#headList (case [#unConstrData x] (\ _ #tailList))]` |
| 491 | 73 | 89 | drop the tag, second by a case | `(case (case [#unConstrData x] #dropList) (\ _ #headList))` |
| 517 | 78 | 88 | pair opened by a case | `(case (case [#unConstrData x] (\ _ #tailList)) (\ x _ x))` |
| 517 | 78 | 88 | two cases | `(case (case [#unConstrData x] (\ _ f f)) (\ _ #headList))` |
| 517 | 78 | 88 | list opened inside | `(case [#unConstrData x] (\ _ f (case f (\ _ #headList))))` |
| 605 | 88 | 121 | sndPair | `[#headList [#tailList [#sndPair [#unConstrData x]]]]` |
| 751 | 110 | 146 | array | `[#indexArray [#listToArray [#sndPair [#unConstrData x]]] 1]` |

**field 0 of a tag-1 record of 2 fields**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 346 | 52 | 60 | pair opened by a case | `(case [#unConstrData x] (\ _ #headList))` |
| 472 | 69 | 93 | sndPair | `[#headList [#sndPair [#unConstrData x]]]` |

**field 1 of a tag-1 record of 2 fields**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 451 | 67 | 83 | the tag is what's dropped | `[#headList (case [#unConstrData x] #dropList)]` |
| 479 | 71 | 88 | tail, head | `[#headList (case [#unConstrData x] (\ _ #tailList))]` |
| 517 | 78 | 88 | pair opened by a case | `(case (case [#unConstrData x] (\ _ #tailList)) (\ x _ x))` |
| 517 | 78 | 88 | two cases | `(case (case [#unConstrData x] (\ _ f f)) (\ _ #headList))` |
| 517 | 78 | 88 | list opened inside | `(case [#unConstrData x] (\ _ f (case f (\ _ #headList))))` |
| 605 | 88 | 121 | sndPair | `[#headList [#tailList [#sndPair [#unConstrData x]]]]` |
| 747 | 110 | 142 | array | `[#indexArray [#listToArray [#sndPair [#unConstrData x]]] 1]` |

**field 2 of a tag-0 record of 4 fields**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 615 | 93 | 103 | pair opened by a case | `[#headList (case [#unConstrData x] (\ _ [#dropList 2]))]` |
| 655 | 99 | 110 | drop 1, second by a case | `(case (case [#unConstrData x] (\ _ [#dropList 1])) (\ _ #headList))` |
| 738 | 107 | 150 | sndPair | `[#headList [#tailList [#tailList [#sndPair [#unConstrData x]]]]]` |
| 751 | 110 | 146 | array | `[#indexArray [#listToArray [#sndPair [#unConstrData x]]] 2]` |

**field 3 of a tag-0 record of 4 fields**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 615 | 93 | 104 | pair opened by a case | `[#headList (case [#unConstrData x] (\ _ [#dropList 3]))]` |
| 751 | 110 | 146 | array | `[#indexArray [#listToArray [#sndPair [#unConstrData x]]] 3]` |
| 871 | 126 | 178 | sndPair | `[#headList [#tailList [#tailList [#tailList [#sndPair [#unConstrData x]]]]]]` |

**field 0 of a tag-2 record of 1 fields**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 346 | 52 | 60 | pair opened by a case | `(case [#unConstrData x] (\ _ #headList))` |
| 472 | 69 | 93 | sndPair | `[#headList [#sndPair [#unConstrData x]]]` |

**all fields of a record to K as (head, tail)**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 334 | 40 | 114 | a helper `op` (its own 98 bits aside) | `[op (\ a r K) x]` |
| 416 | 62 | 75 | the tag is what's dropped (tag 0 only) | `(case (case [#unConstrData x] #dropList) (\ a r K))` |
| 437 | 64 | 85 | sndPair | `(case [#sndPair [#unConstrData x]] (\ a r K))` |
| 441 | 67 | 73 | nested | `(case [#unConstrData x] (\ _ f (case f (\ a r K))))` |

**key k is in list l or fail, then K**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 1210 | 162 | 319 | loop is the branch, rest named | `(case l [(\ s [s s]) (\ s x t (case [#equalsData x k] (case t [s s]) K))])` |
| 1232 | 166 | 319 | loop is the list's branch | `(case l [(\ s [s s]) (\ s x (case [#equalsData x k] (\ t (case t [s s])) (\ _ K)))])` |
| 1242 | 164 | 340 | BLOCKS: rest to the call | `[(\ s [s s l]) (\ s l (case l (\ x (case [#equalsData x k] [s s] (\ _ K)))))]` |
| 1346 | 180 | 356 | rest named, unit | `[(\ s [s s l]) (\ s l (case l (\ x r (case [#equalsData x k] [s s r] K))))]` |
| 1443 | 198 | 354 | two answers, then a case | `(case [(\ s [s s l]) (\ s l (case l (\ x (case [#equalsData x k] [s s] (\ _ true))) false))] error K)` |

**the same, on a list still as Data**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 1271 | 179 | 287 | BLOCKS | `[(\ s [s s [#unListData l]]) (\ s l (case l (\ x (case [#equalsData x k] [s s] (\ _ K)))))]` |

**two of a, b, c are in list l or fail, then K**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 2451 | 334 | 614 | a search that hands back the rest, run twice (K is unit) | `[(\ f [(\ _ K) (case (case l f) f)]) [(\ s [s s]) (\ s x t [(\ q (case [q a] (case [q b] (case [q c] (case t [s s]) t) t) t)) [#equalsData x]])]]` |
| 2568 | 344 | 676 | one pass, what's next waits | `[(\ s [s s [s s (\ _ K)] l]) (\ s n l (case l (\ x (case [(\ q (case [q a] (case [q b] [q c] true) true)) [#equalsData x]] [s s n] n))))]` |
| 3334 | 435 | 942 | count, subtract | `(case [#lessThanInteger [(\ s [s s l]) (\ s l (case l (\ x r (case [(\ q (case [q a] (case [q b] [q c] true) true)) [#equalsData x]] [s s r] [#addInteger 1 [s s r]])) 0))] 2] K)` |
| 4439 | 646 | 886 | a Value of the three, looked up | `[(\ v (case [#lessThanInteger [(\ s [s s l]) (\ s l (case l (\ x r [#addInteger [#lookupCoin [#unBData x] $ v] [s s r]]) 0))] 2] K)) [#insertCoin [#unBData a] $ 1 [#insertCoin [#unBData b] $ 1 [#insertCoin [#unBData c] $ 1 [#unValueData (data a0)]]]]]` |

**ADA in a value at least n or fail, then K (both as Data)**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 1039 | 152 | 203 | lookupCoin | `(case [#lessThanInteger [#lookupCoin $ $ [#unValueData v]] [#unIData n]] K)` |
| 1060 | 159 | 185 | first of the map, twice | `(case [#lessThanInteger (case [#headList (case [#headList [#unMapData v]] (\ _ #unMapData))] (\ _ #unIData)) [#unIData n]] K)` |
| 1396 | 213 | 225 | cases all the way | `(case [#unMapData v] (\ p _ (case p (\ _ m (case [#unMapData m] (\ q _ (case q (\ _ i (case [#lessThanInteger [#unIData i] [#unIData n]] K)))))))))` |
| 1431 | 207 | 293 | valueContains | `(case [#valueContains [#unValueData v] [#insertCoin $ $ [#unIData n] [#unValueData (data a0)]]] error K)` |

**token (p, t) in a value at least n or fail, then K (all as Data)**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 1106 | 156 | 248 | lookupCoin | `(case [#lessThanInteger [#lookupCoin [#unBData p] [#unBData t] [#unValueData v]] [#unIData n]] K)` |
| 1430 | 197 | 347 | valueContains, amount written in | `(case [(\ w [#valueContains w [#insertCoin [#unBData p] [#unBData t] [#unIData n] w]]) [#unValueData v]] error K)` |
| 1520 | 215 | 337 | valueContains, a value of one | `(case [#valueContains [#unValueData v] [#insertCoin [#unBData p] [#unBData t] [#unIData n] [#unValueData (data a0)]]] error K)` |
| 1946 | 272 | 450 | built as Data | `(case [#valueContains [#unValueData v] [#unValueData [#mapData [#mkCons [#mkPairData p [#mapData [#mkCons [#mkPairData t n] [#mkNilPairData unit]]]] [#mkNilPairData unit]]]]] error K)` |

**two values are the same or fail, then K**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 449 | 54 | 152 | whole Data | `(case [#equalsData v w] error K)` |
| 1301 | 178 | 322 | contains, both ways | `[(\ a b (case [#valueContains a b] error (case [#valueContains b a] error K))) [#unValueData v] [#unValueData w]]` |

**two equalities, a = b and c = e, or fail, then K (keys as Data)**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 838 | 108 | 244 | one after the other | `(case [#equalsData a b] error (case [#equalsData c e] error K))` |
| 1137 | 176 | 169 | bytes joined | `(case [#equalsByteString [#appendByteString [#unBData a] [#unBData c]] [#appendByteString [#unBData b] [#unBData e]]] error K)` |
| 1680 | 242 | 349 | lists of two | `(case [#equalsData [#listData [#mkCons a [#mkCons c nil]]] [#listData [#mkCons b [#mkCons e nil]]]] error K)` |

**a = b and list [c, e] is two fields in hand (f), or fail, then K**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 1142 | 153 | 300 | fields opened | `(case f (\ h t (case [#equalsData h a] error (case [#equalsData [#headList t] c] error K))))` |
| 1162 | 163 | 265 | one whole list | `(case [#equalsData [#listData f] [#listData [#mkCons a [#mkCons c nil]]]] error K)` |

**exactly one of l's elements is k, the rest are ignored, or fail**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 1680 | 227 | 431 | one loop, the rest first, a wrong ending answers for itself (K is unit) | `(case l [(\ y [y y]) (\ y x t [(\ r (case [#equalsData x k] r (case r error K))) (case t [y y] nil)])])` |
| 1886 | 257 | 473 | one loop, a wrong ending answers for itself (K is unit) | `[(\ y [y y l]) (\ y l (case l (\ x r (case [#equalsData x k] [y y r] (case [y y r] error K))) nil))]` |
| 1939 | 264 | 487 | one loop, true and false | `(case [(\ y [y y l]) (\ y l (case l (\ x r (case [#equalsData x k] [y y r] (case [y y r] true))) false))] error K)` |
| 2110 | 304 | 438 | two loops | `[(\ y [y y l]) (\ y l (case l (\ x (case [#equalsData x k] [y y] [(\ y [y y]) (\ y l (case l (\ x (case [#equalsData x k] [y y])) K))]))))]` |

**the datum, from r = [redeemer, purpose] (spend only)**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 609 | 75 | 197 | helper `sec` (64 bits aside) | `(case (case [sec r] (\ _ sec)) (\ _ #headList))` |
| 897 | 132 | 171 | drop the purpose's tag, then the option's field | `(case [#unConstrData [#headList (case [#unConstrData (case r (\ _ #headList))] #dropList)]] (\ _ #headList))` |
| 1271 | 183 | 264 | tails and heads | `[#headList [#sndPair [#unConstrData [#headList [#tailList [#sndPair [#unConstrData [#headList [#tailList r]]]]]]]]]` |

**skip a list's first element, then the next and the rest to K**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 304 | 45 | 56 | tailList, then a case | `(case [#tailList l] (\ a r K))` |
| 341 | 52 | 55 | two cases | `(case l (\ _ u (case u (\ a r K))))` |
| 440 | 67 | 71 | dropList 1 | `(case [#dropList 1 l] (\ a r K))` |

**the first element of l that is k; hand back what follows it**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 1326 | 174 | 369 | loop is the branch, a hit gives the rest | `(case l [(\ s [s s]) (\ s x t (case [#equalsData x k] (case t [s s]) t))])` |
| 1466 | 192 | 410 | loop takes the list | `[(\ s [s s l]) (\ s l (case l (\ x t (case [#equalsData x k] [s s t] t))))]` |

**two of three (keys in list n), are in list l, or fail (K is unit)**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 2629 | 329 | 820 | keys as an inner loop, hit hands back the rest, run twice | `[(\ f [(\ _ K) (case (case l [f f]) [f f])]) (\ s x t (case n [(\ z [z z]) (\ z k u (case [#equalsData x k] (case u [z z] (case t [s s])) t))]))]` |
| 2889 | 401 | 683 | keys named, run twice | `(case n (\ a r (case r (\ b q [(\ f [(\ _ K) (case (case l [f f]) [f f])]) (\ s x t [(\ q_ (case [q_ a] (case [q_ b] (case [q_ [#headList q]] (case t [s s]) t) t) t)) [#equalsData x]])]))))` |

**datum {a, b} from the purpose x, a and b's rest to K**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 747 | 80 | 307 | op three deep, op drops the tag (82 bits aside) | `[op [op [op (\ a r _ _ K)]] x]` |
| 912 | 106 | 329 | j, which keeps every field (87 bits aside) | `[j (\ _ s (case s [j [j (\ a r _ _ K)]])) x]` |
| 920 | 115 | 287 | op twice, the purpose opened in place | `[op [op (\ a r _ K)] [#headList (case [#unConstrData x] #dropList)]]` |
| 1067 | 157 | 203 | all in place | `(case (case [#unConstrData (case [#unConstrData [#headList (case [#unConstrData x] #dropList)]] (\ _ #headList))] #dropList) (\ a r K))` |

**check a list's head, then take the second**

| Net | Bits | Run | Way | Term |
|---|---|---|---|---|
| 665 | 91 | 165 | check inside, headList waits | `(case l (\ h (case [#equalsData h k] error #headList)))` |
| 796 | 111 | 185 | both named | `(case l (\ h t (case [#equalsData h k] error [#headList t])))` |
