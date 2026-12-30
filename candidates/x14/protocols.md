# Helper protocols (Q101, x14)

## Controls: both passed, twice; the second time with none of today's caller code or sizes as input

**The first run was not clean.** Today's caller code was never a seed or a kept part of its own (the regions were the plant's), but three things from today got in: the size limits (today's size of each caller + 12 bits), the case set (`live.sharp`, gathered in runs on snap5), and a hand-written list of conventions that has today's in it. The `open` plant had the same three. So both were rerun.

**The rerun reads only the plant file** (`control.py`, `controlo.py`, `ctlrun.py`, `ctlruno.py`; no import of `lay.py`/`sjobs.py`, which hold snap5's code). By rule:
1. *Helper*: the let-bound term that calls itself (for `open`: the one that doesn't).
2. *Conventions*: for `search`, the hit is replaced by every term of 23 bits or less from: a name in scope, 16 builtins, unit, true, false, error, `\_ atom`, `\z z` (51). For `open`, the branch after unConstrData is every name, `[a b]`, `(case a b)` over the names there, in both parameter orders (72). `#headList` and "k first" are in there because the grammar makes them, not because they were named.
3. *Regions*: every use of the helper, climbed to the nearest builtin (`open`: the use and the lambda round it). *Kept*: the largest parts beside the use of 19 bits or more.
4. *Limits*: one common limit for all callers, 8 bits, then 6 more each round, until a convention has every caller and no other can still beat it.
5. *Cases*: starts from the five fixed ones in the searcher (3 allowed, 2 refused), plus the counterexamples each run finds; every solution is checked on the whole set.
6. The winner is put together by rule (`ctlasm.py`).

| Plant | Before | Rounds | Winner | Callers' least bits | Built |
|---|---|---|---|---|---|
| `w0/plant-blind2` (hit = identity) | 11,823 | 8, 14, 20, 26, 32, 38; none cut short | hit = `#headList`, the only complete one; 0 others could still win | 34, 30, 36 | `cA.src` **11,038**, 1511 bits, 281.8 steps, 0 of 143,416 wrong |
| `plantk` (k last, mine) | 12,196 | 8, 14, 20; none cut short | `\k x`, k first, the only complete one | nine at 16, one at 20 | `cK.src` **11,038**, 1511 bits, 281.8 steps, 0 of 143,416 wrong |

What the reruns still take for granted: both plants were made from snap5 by one change of convention, so everything outside the callers' regions, kept parts included, is snap5's code; I wrote the rules, the 19 and 23 bit limits and the list of builtins allowed in callers (7) knowing the answer. They show that the method finds a better convention one step away and refits every caller. They don't show that it finds one that needs another layout.

## How to read the numbers

**Every "at least" holds only for the region searched. It bounds refitting that caller, not the convention**, since a caller may win by being nested differently (W23's inputs caller, +5 where the narrow region says +19). What each region held:

| Caller | Inside the region | Kept whole, outside it |
|---|---|---|
| Signers | the call and the `case` on the transaction's fields after the range | the test `[#equalsData poster]`; what follows (unMapData, the map's one-entry check) |
| Outputs | the call, and getting the winner's credential tag and key hash from its pair | the test, the outputs list, the credential pair; the comparison with poster and `#chooseList` (both leftover checks) |
| Inputs | the call and what is applied to its result, for each of 8 fixed answers of the test | the test itself, and `[open (\ _ #headList)]`; the map entry the value goes into |
| `open`'s callers o1 to o8 | the call and its nesting | the continuation, and the thing opened |

All numbers are bits against today's (11,038: `search` 185, `open` 79, 1511 in all). A caller's number is the least code found for it, minus today's. `over +20` = searched to 20 bits above today's, nothing found.
Price = 11,038 + 5.5 a bit + measured steps and builtins, before rounding to bytes. `at least` = one or more callers were not found, so the total is a bound, not a price.
Last column: does one of 370e7f's seven edits reach it from today's?

## `search`: what a hit returns, what the test receives, argument order

Names: hit.test.order. `h` item, `t` rest of the list, `raw` the list as Data, `K-x` = drop the next argument and return x, `c1-h` = `constr 1 h`, `k-h` = `\k. k h`. Test gets: h item, ht item and rest, th rest and item, u item opened by unConstrData, o item opened by `open`, uh the opened pair, ho opened item then the item. tr = test first, rt = list first.

| Protocol | Helper bits | Signers | Outputs | Inputs | Total | Steps | Price | One of the seven edits? |
|---|---|---|---|---|---|---|---|---|
| headList.h.tr | 185 | +0 | +0 | +0 | +0 | +0 | 11,038 | today's |
| miss-unit | 196 | +0 | +0 | +0 | +11 | +0 | 11,098 | no |
| empty-unit | 196 | +0 | +0 | +0 | +11 | +0 | 11,098 | no |
| headList.h.rt | 185 | +20 | +0 | +0 | +20 | +3 | 11,169 | yes: swap parameters |
| headList.th.tr | 201 | +4 | +4 | +4 | +28 | +3 | 11,213 | no |
| knot-test | 218 | +0 | +0 | +0 | +33 | +14 | 11,319 | no |
| K-headList.h.tr | 189 | +22 | +12 | +13 | +51 | +9 | 11,381 | no |
| id.h.tr | 186 | +19 | +19 | +19 | +58 | +9 | 11,419 | yes: move a step from the result to the callers |
| given-k-test-raw.h | 186 | +19 | +19 (complete to +16) | +19 (test answers `constr 1 res`) | +58 | +9 | 11,419 | yes: add a parameter |
| given-test-k-raw.h | 186 | +19 | +19 (complete to +16) | +19 (test answers `constr 1 res`) | +58 | +9 | 11,419 | yes: add a parameter |
| given-test-raw-k.h | 186 | +19 | +19 (complete to +16) | +19 (test answers `constr 1 res`) | +58 | +9 | 11,419 | yes: add a parameter |
| k-r-h.h.tr | 206 | +19 | +23 | +19 | +82 | +15 | 11,593 | no |
| swap.h.tr | 206 | +19 | +23 | +19 | +82 | +15 | 11,593 | no |
| branch-self | 128 | over +48 | over +26 | over -4 | at least +16 |  |  | no |
| miss-last | 209 | +0 | +0 | none possible: on a hit the test's fields are dropped or crash, so the item is lost | at least +24 |  |  | no |
| unit.h.rt | 180 | over +20 | +21 | over -4 | at least +34 |  |  | no |
| h.h.rt | 182 | over +20 | +23 | -5 | at least +36 |  |  | no |
| snd-h.h.tr | 221 | over +20 | +23 | -44 | at least +36 |  |  | no |
| given-h.h | 202 | +23 | +23 | +23; over -28 if the test answers a bare bool | at least +36 |  |  | yes: add a parameter |
| branch | 148 | over +48 | over +26 | over -4 | at least +36 |  |  | yes: move a step on an argument out |
| t.h.rt | 182 | over +20 | +23 | over -4 | at least +38 |  |  | no |
| unit.h.tr | 180 | over +26 | +21 | over -4 | at least +40 |  |  | no |
| tailList.h.rt | 185 | over +20 | +23 | over -4 | at least +41 |  |  | no |
| false.h.tr | 181 | over +26 | +21 | over -4 | at least +41 |  |  | no |
| h.h.tr | 182 | over +26 | +23 | -5 | at least +42 |  |  | no |
| unListData.h.tr | 181 | over +26 | +23 | over -4 | at least +43 |  |  | no |
| unMapData.h.tr | 181 | over +26 | +23 | over -4 | at least +43 |  |  | no |
| equalsData.h.tr | 181 | over +26 | +23 | over -4 | at least +43 |  |  | no |
| constrData.h.tr | 181 | over +26 | +23 | over -4 | at least +43 |  |  | no |
| true.h.tr | 181 | over +26 | +23 | over -4 | at least +43 |  |  | no |
| c0.h.tr | 183 | over +26 | +21 | over -4 | at least +43 |  |  | no |
| test.h.tr | 182 | over +26 | +23 | over -4 | at least +44 |  |  | no |
| raw.h.tr | 182 | over +26 | +23 | over -4 | at least +44 |  |  | no |
| s.h.tr | 182 | over +26 | +23 | over -4 | at least +44 |  |  | no |
| t.h.tr | 182 | over +26 | +23 | over -4 | at least +44 |  |  | no |
| snd.h.tr | 205 | over +20 | +23 | -20 | at least +44 |  |  | no |
| snd.h.rt | 205 | over +20 | +23 | -20 | at least +44 |  |  | no |
| open.h.tr | 182 | over +26 | +23 | over -4 | at least +44 |  |  | no |
| c1.h.tr | 183 | over +26 | +23 | over -4 | at least +45 |  |  | no |
| headList.ht.tr | 201 | over +20 | +4 | +4 | at least +45 |  |  | no |
| headList.ht.rt | 201 | over +20 | +4 | +4 | at least +45 |  |  | no |
| headList.th.rt | 201 | over +20 | +4 | +4 | at least +45 |  |  | no |
| K-unit.h.tr | 184 | over +26 | +23 | over -4 | at least +46 |  |  | no |
| tailList.h.tr | 185 | over +26 | +23 | over -4 | at least +47 |  |  | no |
| dropList.h.tr | 185 | over +26 | +23 | over -4 | at least +47 |  |  | no |
| nullList.h.tr | 185 | over +26 | +23 | over -4 | at least +47 |  |  | no |
| ifThenElse.h.tr | 185 | over +26 | +23 | over -4 | at least +47 |  |  | no |
| K-unConstrData.h.tr | 185 | over +26 | +23 | over -4 | at least +47 |  |  | no |
| K-t.h.tr | 186 | over +26 | +23 | over -4 | at least +48 |  |  | no |
| K-raw.h.tr | 186 | over +26 | +23 | over -4 | at least +48 |  |  | no |
| K-test.h.tr | 186 | over +26 | +23 | over -4 | at least +48 |  |  | no |
| K-s.h.tr | 186 | over +26 | +23 | over -4 | at least +48 |  |  | no |
| chooseList.h.tr | 189 | over +26 | +23 | over -4 | at least +51 |  |  | no |
| K-tailList.h.tr | 189 | over +26 | +23 | over -4 | at least +51 |  |  | no |
| unit.uh.tr | 195 | over +48 | over +26 | not searched | at least +51 |  |  | no |
| c1-h.h.rt | 196 | over +20 | +23 | over -4 | at least +52 |  |  | no |
| unit.o.tr | 196 | over +48 | over +26 | not searched | at least +52 |  |  | no |
| unit.u.tr | 197 | over +48 | over +26 | not searched | at least +53 |  |  | no |
| h.uh.tr | 197 | over +48 | over +26 | not searched | at least +53 |  |  | no |
| t.uh.tr | 197 | over +48 | over +26 | not searched | at least +53 |  |  | no |
| h.o.tr | 198 | over +48 | over +26 | not searched | at least +54 |  |  | no |
| t.o.tr | 198 | over +48 | over +26 | not searched | at least +54 |  |  | no |
| K-chooseList.h.tr | 193 | over +26 | +23 | over -4 | at least +55 |  |  | no |
| h.u.tr | 199 | over +48 | over +26 | not searched | at least +55 |  |  | no |
| t.u.tr | 199 | over +48 | over +26 | not searched | at least +55 |  |  | no |
| k-h.h.tr | 202 | over +20 | +23 | -5 | at least +56 |  |  | no |
| k-h.h.rt | 202 | over +20 | +23 | -5 | at least +56 |  |  | no |
| tailList.uh.tr | 200 | over +48 | over +26 | not searched | at least +56 |  |  | no |
| openhd.h.tr | 201 | over +20 | +23 | over -4 | at least +57 |  |  | no |
| headList.o.tr | 201 | over +48 | over +26 | not searched | at least +57 |  |  | yes: move a step on an argument in |
| tailList.o.tr | 201 | over +48 | over +26 | not searched | at least +57 |  |  | no |
| id.uh.tr | 201 | over +48 | over +26 | not searched | at least +57 |  |  | no |
| c0-h.h.tr | 196 | over +26 | +23 | over -4 | at least +58 |  |  | no |
| c0-t.h.tr | 196 | over +26 | +23 | over -4 | at least +58 |  |  | no |
| c1-h.h.tr | 196 | over +26 | +23 | over -4 | at least +58 |  |  | no |
| c1-t.h.tr | 196 | over +26 | +23 | over -4 | at least +58 |  |  | no |
| k-t.h.tr | 202 | over +20 | +23 | over -4 | at least +58 |  |  | no |
| unit.ht.tr | 196 | over +20 | +25 | over +0 | at least +58 |  |  | no |
| unit.ht.rt | 196 | over +20 | +25 | over +0 | at least +58 |  |  | no |
| unit.th.tr | 196 | over +20 | +25 | over +0 | at least +58 |  |  | no |
| unit.th.rt | 196 | over +20 | +25 | over +0 | at least +58 |  |  | no |
| headList.u.tr | 202 | over +48 | over +26 | not searched | at least +58 |  |  | yes: move a step on an argument in |
| tailList.u.tr | 202 | over +48 | over +26 | not searched | at least +58 |  |  | no |
| id.o.tr | 202 | over +48 | over +26 | not searched | at least +58 |  |  | no |
| open-h.h.tr | 197 | over +26 | +23 | over -4 | at least +59 |  |  | no |
| eq-h.h.tr | 197 | over +26 | +23 | over -4 | at least +59 |  |  | no |
| h-list.h.tr | 197 | over +26 | +23 | over -4 | at least +59 |  |  | no |
| id.u.tr | 203 | over +48 | over +26 | not searched | at least +59 |  |  | no |
| id.h.rt | 186 | over +20 | +19 | +19 | at least +60 |  |  | yes: move a step from the result to the callers + swap parameters |
| test-h.h.tr | 198 | over +26 | +23 | over -4 | at least +60 |  |  | no |
| open-test.h.tr | 198 | over +26 | +23 | over -4 | at least +60 |  |  | no |
| h.ht.tr | 198 | over +20 | +27 | -1 | at least +60 |  |  | no |
| h.ht.rt | 198 | over +20 | +27 | -1 | at least +60 |  |  | no |
| h.th.tr | 198 | over +20 | +27 | -1 | at least +60 |  |  | no |
| h.th.rt | 198 | over +20 | +27 | -1 | at least +60 |  |  | no |
| listData.h.tr | 181 | +45 | +23 | over -4 | at least +61 |  |  | no |
| head-t.h.tr | 201 | over +20 | over +26 | over -4 | at least +61 |  |  | no |
| t.ht.tr | 198 | over +20 | +27 | over +0 | at least +62 |  |  | no |
| t.ht.rt | 198 | over +20 | +27 | over +0 | at least +62 |  |  | no |
| t.th.tr | 198 | over +20 | +27 | over +0 | at least +62 |  |  | no |
| t.th.rt | 198 | over +20 | +27 | over +0 | at least +62 |  |  | no |
| cps.h | 171 | over +64 (test included) | over +26 | over -17 (test and value included) | at least +62 |  |  | no |
| unlist-h.h.tr | 197 | over +26 | over +26 | over -4 | at least +63 |  |  | no |
| c0-h-t.h.tr | 209 | over +20 | +23 | over -4 | at least +65 |  |  | no |
| c1-h-t.h.tr | 209 | over +20 | +23 | over -4 | at least +65 |  |  | no |
| tailList.ht.tr | 201 | over +20 | +27 | over +0 | at least +65 |  |  | no |
| tailList.ht.rt | 201 | over +20 | +27 | over +0 | at least +65 |  |  | no |
| tailList.th.tr | 201 | over +20 | +27 | over +0 | at least +65 |  |  | no |
| tailList.th.rt | 201 | over +20 | +27 | over +0 | at least +65 |  |  | no |
| snd.ht.tr | 221 | over +20 | +27 | -16 | at least +68 |  |  | no |
| snd.ht.rt | 221 | over +20 | +27 | -16 | at least +68 |  |  | no |
| snd.th.tr | 221 | over +20 | +27 | -16 | at least +68 |  |  | no |
| snd.th.rt | 221 | over +20 | +27 | -16 | at least +68 |  |  | no |
| unit.ho.tr | 213 | over +48 | over +26 | not searched | at least +69 |  |  | no |
| unConstrData.h.tr | 181 | over +26 | +23 | +24 | at least +70 |  |  | no |
| h.ho.tr | 215 | over +48 | over +26 | not searched | at least +71 |  |  | no |
| t.ho.tr | 215 | over +48 | over +26 | not searched | at least +71 |  |  | no |
| cons-h-t.h.tr | 217 | over +20 | +23 | over -4 | at least +73 |  |  | no |
| k-h-t.h.tr | 218 | over +20 | +23 | over -4 | at least +74 |  |  | no |
| k-t-h.h.tr | 218 | over +20 | +23 | over -4 | at least +74 |  |  | no |
| headList.ho.tr | 218 | over +48 | over +26 | not searched | at least +74 |  |  | no |
| tailList.ho.tr | 218 | over +48 | over +26 | not searched | at least +74 |  |  | no |
| id.ho.tr | 219 | over +48 | over +26 | not searched | at least +75 |  |  | no |
| snd.uh.tr | 220 | over +48 | over +26 | not searched | at least +76 |  |  | no |
| list | 188 | over +48 | over +26 | over -4 | at least +76 |  |  | yes: move a step on an argument out |
| snd.o.tr | 221 | over +48 | over +26 | not searched | at least +77 |  |  | no |
| snd.u.tr | 222 | over +48 | over +26 | not searched | at least +78 |  |  | no |
| K-h.h.rt | 186 | over +20 | +23 | +39 | at least +84 |  |  | no |
| id.ht.tr | 202 | over +20 | +23 | +23 | at least +84 |  |  | no |
| id.ht.rt | 202 | over +20 | +23 | +23 | at least +84 |  |  | no |
| id.th.tr | 202 | over +20 | +23 | +23 | at least +84 |  |  | no |
| id.th.rt | 202 | over +20 | +23 | +23 | at least +84 |  |  | no |
| cons-h.h.tr | 201 | over +20 | +23 | +25 | at least +85 |  |  | no |
| second.h.tr | 190 | over +26 | +23 | +32 | at least +87 |  |  | no |
| K-id.h.tr | 190 | over +26 | +23 | +32 | at least +87 |  |  | no |
| mkCons.h.tr | 185 | over +26 | +23 | +38 | at least +88 |  |  | no |
| headList.uh.tr | 200 | over +48 | over +26 | over -4 | at least +88 |  |  | yes: move a step on an argument in |
| K-h.h.tr | 186 | over +26 | +23 | +39 | at least +90 |  |  | no |
| caseof.h.tr | 208 | over +20 | +23 | +24 | at least +91 |  |  | no |
| case-k.h.tr | 208 | over +20 | +23 | +24 | at least +91 |  |  | no |
| snd.ho.tr | 238 | over +48 | over +26 | not searched | at least +94 |  |  | no |
| KK-h.h.tr | 190 | over +26 | +23 | +52 | at least +107 |  |  | no |

## `open`: every caller moved to the new version (old one gone)

Callers: o1 context and transaction, o3 the script's info, o4 the datum, o6 value out of the lock's output, o7 the input test, o8 the validity range (refund).

| Hands over | Helper bits | o1 | o3 | o4 | o6 | o7 | o8 | Total at least | One of the seven edits? |
|---|---|---|---|---|---|---|---|---|---|
| drop-k `(\ k x (case (case [#unConstrData x] #dropList) k))` | 74 | +0 | over +12 | over +4 | +0 | +0 | over +4 | +18 | no |
| dblown `(\ k x (case [#unConstrData x] (\ _ fs (case fs [open k]))))` | 95 | -16 | over +12 | -16 | +4 | over +12 | over +4 | +19 | no |
| t0-ht `(\ k x (case [#unConstrData x] (\ t fs (case t (case fs k)))))` | 97 | +0 | over +12 | over +4 | +0 | +0 | over +4 | +41 | no |
| t0-fval `(\ x (case [#unConstrData x] (\ t f (case t f))))` | 75 | over +12 | over +12 | over +4 | +2 | over +12 | over +4 | +47 | no |
| drop `(\ x (case [#unConstrData x] #dropList))` | 52 | over +20 | over +20 | over +4 | +2 | +22 | over +4 | +49 | no |
| kl-ht `(\ x k (case [#unConstrData x] (\ _ fs (case fs k))))` | 79 | over +12 | over +12 | over +4 | +0 | over +12 | over +4 | +49 | yes: swap parameters |
| fval `(\ x (case [#unConstrData x] (\ _ f f)))` | 57 | over +20 | +22 | over +4 | +2 | +22 | over +4 | +55 | yes: move a step from the result to the callers |
| t-ht `(\ k x (case [#unConstrData x] (\ t fs (case fs [k t]))))` | 95 | +8 | +4 | +8 | +4 | +4 | +12 | +56 | no |
| f `(\ k x (case [#unConstrData x] (\ _ f [k f])))` | 77 | over +12 | over +12 | over +4 | over +12 | over +12 | over +4 | +60 | no |
| kl-f `(\ x k (case [#unConstrData x] (\ _ f [k f])))` | 77 | over +12 | over +12 | over +4 | over +12 | over +12 | over +4 | +60 | no |
| kl-tht `(\ x k (case [#unConstrData x] (\ t fs (case fs [k t]))))` | 95 | over +12 | over +12 | over +4 | +4 | over +12 | over +4 | +69 | no |
| kl-tf `(\ x k (case [#unConstrData x] k))` | 53 | over +20 | over +20 | over +4 | +19 | over +28 | over +4 | +74 | no |
| f-t `(\ k x (case [#unConstrData x] (\ t f [k f t])))` | 93 | over +12 | over +12 | over +4 | over +12 | over +12 | over +4 | +76 | no |
| t-f `(\ k x (case [#unConstrData x] k))` | 53 | over +20 | +26 | over +4 | +19 | +26 | over +4 | +76 | no |
| ht-t `(\ k x (case [#unConstrData x] (\ t fs [(case fs k) t])))` | 95 | over +12 | over +12 | over +4 | over +12 | over +12 | over +4 | +78 | no |
| t0-f `(\ k x (case [#unConstrData x] (\ t f (case t [k f]))))` | 95 | over +12 | over +12 | over +4 | over +12 | over +12 | over +4 | +78 | no |
| tag-a-ht `(\ a b x (case [#unConstrData x] (\ t fs (case t (case fs a) b))))` | 114 | over +12 | over +12 | over +4 | +12 | +12 | over +4 | +95 | no |

## Two versions side by side

The old `open` stays; the new helper costs its own bits + 8 to bind, and each caller takes whichever is cheaper, so the total is the best split. Also direct uses of unConstrData: red (redeemer), wc (winner's credential). None is reached by the seven edits.

| Second helper | Bits with binding | Callers that gain | Best split, total |
|---|---|---|---|
| dbl `(\ k [open [open k]])` | 56 | o1 -16, o4 -16, o8 -16 | +8 |
| sec `(\ _ #headList)` | 27 | o6 -7, wc -7 | +13 (+6 with the outputs list `(case txr sec)`, a use not searched; built) |
| fst `[open (\ h _ h)]` | 44 | wc -24 | +20 |
| snd `[open (\ _ #headList)]` | 43 | o6 -23 | +20 |
| dbl-x `(\ k x [open [open k] x])` | 76 | o1 -16, o4 -16, o8 -16 | +28 |
| sndl `(\ l (case l (\ _ #headList)))` | 49 | o6 -2, wc -9 | +38 |
| hval `(\ x (case [#unConstrData x] (\ _ #headList)))` | 64 | wc -24 | +40 |
| skip1 `(\ k [open (\ _ k)])` | 44 | o6 -4 | +40 |
| tri `(\ k [open [open [open k]]])` | 72 | o8 -32 | +40 |
| flip `(\ k l (case l k))` | 46 | none | +46 |
| drop1 `(\ k [open (\ h _ k)])` | 48 | none | +48 (not all callers searched) |
| dblown `(\ k x (case [#unConstrData x] (\ _ fs (case fs [open k]))))` | 103 | o1 -16, o4 -16, o8 -16 | +55 |
| drop `(\ x (case [#unConstrData x] #dropList))` | 60 | wc -5 | +55 |
| c-dbl `(\ k l (case l [open [open k]]))` | 78 | o1 -2, o4 -18, o8 -2 | +56 |
| c-open `(\ k l (case l [open k]))` | 62 | o3 -2, o4 -2 | +58 |
| open-self `(\ k x (case x [open k]))` | 62 | o3 -2, o4 -2 | +58 |
| kl-tf `(\ x k (case [#unConstrData x] k))` | 61 | red -1, wc -1 | +59 |
| fval `(\ x (case [#unConstrData x] (\ _ f f)))` | 65 | wc -5 | +60 |
| t-f `(\ k x (case [#unConstrData x] k))` | 61 | wc -1 | +60 |
| tl `(\ x (case [#unConstrData x] (\ _ #tailList)))` | 64 | o6 -4 | +60 |
| case-raw `(\ k r (case [#unListData r] k))` | 61 | none | +61 (not all callers searched) |
| only `(\ k [open (\ h _ [k h])])` | 64 | none | +64 (not all callers searched) |
| unw `(\ f k x (case [f x] k))` | 66 | none | +66 (not all callers searched) |
| t0-fval `(\ x (case [#unConstrData x] (\ t f (case t f))))` | 83 | wc -5 | +78 |
| f `(\ k x (case [#unConstrData x] (\ _ f [k f])))` | 85 | wc -5 | +80 |
| kl-f `(\ x k (case [#unConstrData x] (\ _ f [k f])))` | 85 | wc -5 | +80 |
| drop-k `(\ k x (case (case [#unConstrData x] #dropList) k))` | 82 | none | +82 |
| ht `(\ k x (case [#unConstrData x] (\ _ fs (case fs k))))` | 87 | none | +87 |
| ht-nest `(\ k x (case (case [#unConstrData x] (\ _ f f)) k))` | 87 | none | +87 |
| kl-ht `(\ x k (case [#unConstrData x] (\ _ fs (case fs k))))` | 87 | none | +87 |
| t0-f `(\ k x (case [#unConstrData x] (\ t f (case t [k f]))))` | 103 | wc -5 | +98 |
| h `(\ k x (case [#unConstrData x] (\ _ f [k [#headList f]])))` | 104 | wc -4 | +100 |
| f-t `(\ k x (case [#unConstrData x] (\ t f [k f t])))` | 101 | none | +101 |
| ht-t `(\ k x (case [#unConstrData x] (\ t fs [(case fs k) t])))` | 103 | none | +103 |
| kl-tht `(\ x k (case [#unConstrData x] (\ t fs (case fs [k t]))))` | 103 | none | +103 |
| t-ht `(\ k x (case [#unConstrData x] (\ t fs (case fs [k t]))))` | 103 | none | +103 |
| tag-ab0 `(\ a b x (case [#unConstrData x] (\ t fs (case t a b))))` | 104 | none | +104 |
| tag-fs2 `(\ a b x (case [#unConstrData x] (\ _ fs (case fs a b))))` | 104 | none | +104 |
| t0-ht `(\ k x (case [#unConstrData x] (\ t fs (case t (case fs k)))))` | 105 | none | +105 |
| ab-t `(\ a b x (case [#unConstrData x] (\ t fs [(case fs a b) t])))` | 120 | none | +120 |
| th `(\ k x (case [#unConstrData x] (\ t f [k t [#headList f]])))` | 120 | none | +120 |
| tag-a-ht `(\ a b x (case [#unConstrData x] (\ t fs (case t (case fs a) b))))` | 122 | none | +122 |
| tl-h `(\ k x (case [#unConstrData x] (\ _ fs (case fs (\ h tl [k tl h])))))` | 127 | none | +127 |
| tag-ab-f `(\ a b x (case [#unConstrData x] (\ t fs (case t [a fs] [b fs]))))` | 136 | none | +136 |
| tag-ab `(\ a b x (case [#unConstrData x] (\ t fs (case t (case fs a) (case fs b)))))` | 140 | none | +140 |

## Splitting and joining helpers

- **Two `search`es for good:** a second one costs at least 170 + 8 bits; all three callers' glue together is 135 to 139, so no split of callers can pay. Built elsewhere: 12,159 with nobody moved, 11,286 for a shared loop taking the hit (`x0/try/ident/1-*.src`).
- **One helper out of the other, or a shared part:** naming any repeated piece of code costs +4 at best (`[s s]`), then +6, +8, +25. Region searches inside `search` with `open` in scope (15 of 15 regions, 12 to 62 bits, and 8 of 8 with one kept part to 44) and inside `open` with `search` in scope (7 of 7) found nothing cheaper.
- **Miss and recursion:** 557 one-edit variants of `search` at the signers, to +12 bits: only `empty-unit`, `miss-unit` (+11 each) and an unused parameter (+4, then +12 a caller) work. Self passed, list branch and caller-tied knot: `branch`, `branch-self`, `list`, `knot-test` above, and inbox/Q60-*.md.
- **`open`, one edit away:** 356 variants tried on the input test; the best that works is +11 (`unit` in the empty branch).

## Identity hit (Q109, W23)

Not rerun here at the coordinator's word: inbox/Q109-w23.md, sections 2 and 5, best whole contract 11,181 (`candidates/w23/e.src`). As a control from outside this tool, I searched its inputs caller on e.src with the wider region, in two holes: the value's place needs 70 bits (nothing at 69 or less), the call 32 + 16 for opening the item = 48. **118 against snap5's 113: +5, as W23 counted.** In snap5's own nesting the same convention stays at +19 in each of the three forms found (test answers `constr 1 res`, the output's fields, or the value), so the 14 bits come from putting the award inside the input test, not from the call. Not reached: both places in one region (complete to 54 of the 74 bits it would need).

## Rows that 14 bits off the inputs would bring to today's level

The three `given-k` and `cps` are now finished or bounded well over. Even with +5 for inputs, `given-k` stays at 1 + 19 + 19 + 5 = +44. That leaves `miss-unit` and `empty-unit` (+11): their inputs were searched again with wider regions, see the c10 and wider table below.

| Row | Inputs region | Result |
|---|---|---|
| miss-unit, empty-unit | the call and all that's round it, `open` free, test kept | least is today's 71; nothing to 63. To win they need 60 or less |
| the same | what the test answers | 26, as today (`constr 1 res`); no other form to 56 bits |
| the same | the whole test, call kept | nothing to 71 of today's 111: open from there |

## The same on c10 (`x0/try/c10.src`, 11,047 built; `UNSAFE-10937-*` not run)

c10's signers and inputs regions are the same code as snap5's; the outputs caller has the tag in scope and takes the key hash by `#dropList`. All numbers against c10's own 1,509 bits.

| Protocol | Signers | Outputs | Inputs | Total | Built |
|---|---|---|---|---|---|
| today's | +0 | +0 | +0 | +0 | 11,047 |
| miss-unit, empty-unit | +0 | +0 | +0 | +11 | 11,135, exact |
| knot-test | +0 | +0 | +0 | +33 | 11,323, exact |
| K-headList | +22 | +15 | +13 | +54 | no |
| id | +19 | +19 | +19 | +58 | no |
| given-k (three orders) | +19 | over +4 | +19 | at least +44 | no |
| given-h | +23 | over +4 | +23 | at least +67 for this test | no |
| cps | over +24 | over +4 | over +16 | at least +33 | no |
| the 43 other hits that take the item | as on snap5 (same code): over +26 | dropList +0, the rest +21 or more | not rerun | helper and outputs alone: +16 or more; dropList at least +27 by its signers | no |

The tag comes free on c10 only from the redeemer, not from a helper, and the two 10,937 files already have it at hand; what they lack is the check of it (15 to 17 bits), which no convention here supplies. So none was tried on them.

## A new `search` and a new `open` together

Only the inputs caller uses both, so elsewhere a pair costs the sum of its parts. 14 `search` protocols x 13 `open` protocols on the inputs caller (today 87 bits round the test's body): nothing at 53 bits or less in 181 of 182, one cut short. With what the helpers and other callers already cost, a pair has to come in at 53 or less to reach 11,038, except `miss-unit` or `empty-unit` with `drop-k` (58 or less) or with `dblown` (74 or less); those four are complete to 55 only. **This region has no passing control:** the searcher runs out of table room at 63 bits and so can't find today's own 87 in it. Read the pair rows as weak evidence.

## Built programs

All exact in fast.sh (0 of 143,416 wrong) unless marked; `candidates/w20/batch.py` gives 511 refunds in both columns for every one (340 needed). "Structure" = the nesting or order of the checks, against snap5.

| File in best/ | Price | Bits | Steps | Helper change | Structure |
|---|---|---|---|---|---|
| (cA.src, cK.src: the controls) | 11,038 | 1511 | 281.8 | none | the same |
| swept-p-empty-unit-3 | 11,082 | 1516 | 281.8 | `search` with a written-out `error` for the empty list | the same |
| swept-side-sec-0 (and -1, -2) | 11,103 | 1519 | 284.8 | `\_ #headList` named; binding order from the sweep | the same |
| open-unit | 11,126 | 1522 | 281.8 | `open` with unit in the empty branch | the same |
| p-empty-unit, p-miss-unit | 11,126 | 1522 | 281.8 | `search` answers unit | the same |
| c-empty-unit, c-miss-unit | 11,135 | 1520 | 281.8 | the same, on c10 | c10's |
| side-double | 11,145 | 1519 | 290.8 | `\k [open [open k]]` added | the same |
| side-sec | 11,147 | 1523 | 284.8 | `\_ #headList` named | the same |
| side-second | 11,191 | 1530 | 284.8 | `[open (\_ #headList)]` named | the same |
| side-first | 11,253 | 1531 | 294.8 | first field named | the same |
| side-sec-double | 11,254 | 1531 | 293.8 | two added | the same |
| c-knot-test / p-knot-test | 11,323 / 11,358 | 1542 / 1544 | 295.5 | recursion inside | c10's / the same |
| p-K-headList | 11,409 | 1563 | 290.8 | hit drops an argument | the same |
| p-id | 11,453 | 1575 | 290.8 | hit is the identity | the same |
| UNSAFE-q-miss-last, UNSAFE-c-miss-last | - | 1535 / 1533 | - | refuse valid awards (4,314 wrong) | - |

None of the first six (open-unit and the five side-*) differs from snap5 in structure, only in a helper and the calls to it.

Region searches on them (open-unit, p-empty-unit, side-double, side-sec, and W23's e.src): all regions of 12 to 48 bits complete. With one kept part, to 36 bits complete on the first four, to 50 bits 154 to 160 of 175 to 191 complete. With two kept parts to 40 bits, 120 to 136 of 128 to 145. Whole regions of 48 to 70 bits: 1 to 3 of 3 to 5. They led back to 11,038 from open-unit and p-empty-unit, never under it, and found nothing cheaper on side-double and e.src.
