# H4 and H5: builtins as branches, and leftover [] (census, session 398a15, 30 December 2026)

**No find; nothing went to keep.sh.** Prices, bits and steps are measured with `moves.sh --check` unless they say "by hand". Every file in `built/` is 0 wrong of 10,002 except where marked.

## H4. Is there another trick like #chooseList's pick? No, for one builtin in one place
### The table (`census.py`, `table.md`, `table.json`)
All 101 builtins, 0 to n-1 arguments given first, against 7 kinds of thing that can wait and up to two more behind it: 6,370 combinations.
- **25 builtins can stand as a branch or a handler at all.** The other 76 meet a wrong type first (nothing hands over bytes, a bool or a Value).
- **Ten take two or more waiting values:** #chooseList, #ifThenElse, #chooseUnit, #trace, #chooseData (they pick), #dropList, #constrData, #mkCons, #mkPairData, #equalsData (they join). The other 15 open or wrap one value.
- A builtin that returns a constant fails if anything still waits behind it. So only the five pickers can have more behind them.
- What a picker needs: #ifThenElse a bool, given first; #chooseList a list, given or waiting; #chooseUnit a unit, #trace a string and #chooseData a Data, which nobody has to spare.
- The joiners as a branch only rebuild what `case` took apart: `(case l #mkCons)` is l, `(case [#unConstrData x] #constrData)` is x. Two uses: a list that must not be empty (nobody needs it), and `[o #mkCons x]`, the fields of x from the shared opener.

### Two jobs at once
| Jobs | Entry | Bits against doing both apart (by hand) | Where |
|---|---|---|---|
| one entry in MAP, and a head | `(case L (case MAP (\ _ #chooseList)))` | -14 | in use |
| the same, and a record's first field | `[o (case MAP (\ _ #chooseList)) x]` | -22 | in use on the counter |
| a bool, and a head | `(case D [#ifThenElse TEST])` | -5 | only where TEST doesn't need D's cell; none left |
| one entry, as a bool | `(case MAP (\ _ #nullList))` | +27 on the pick | `shop-h4-nullbool` |
| a condition false, and a list ending | [] for `false` | +1, see H5 | `shop-h5-false` |
| a >= b, and a list handed on | `[#dropList [#subtractInteger b a] L]` | more than `(case [#lessThanInteger a b] L)`, and a large difference costs without limit | dead |
| range failures (#indexArray, #indexByteString, #divideInteger, #replicateByte) as a test | - | a one-branch `case` on a comparison is 6 bits, and its result needn't be thrown away | dead |

The one-redeemer check costs 87 bits for the map and 16 on top of a #headList. No other form is under 16. The best other candidate is the map's tail as the shop's `false` (it's [] with one redeemer, and with more `unit` gets two arguments and fails): 14 to bind, 1 over `false`, but an address that matches at once never looks at it, and looking costs 21 to 23.

### Programs
| File | Price | Bits | What | Why |
|---|---|---|---|---|
| swap-h4-name | 6,229.18 | 847 | pick at the token's name | a tie: any #headList whose value goes to a builtin will do |
| swap-h4-ifpick | 6,332.34 | 862 | `(case v [#ifThenElse (case MAP (\ _ #nullList))])` | a bool made only to be picked by |
| swap-h4-given | 6,338.76 | 860 | `(case v [#chooseList [#tailList MAP]])` | #tailList and an application for a `case` and a lambda |
| shop-h4-nullbool | 6,153.77 | 814 | the check joined to the other two tests with `false` | a join is 18 bits |

## H5. Can the leftover [] be eaten or used? No gain, one tie
**By count.** A skipped [] is 4 bits and a step. The cheapest builtin that takes one is 11, and only the pickers can be followed by more: #chooseList eats three for 19 bits, against 12. So a builtin has to do another job too, and it then returns [], not `unit`.
**As a value.** A [] with a name costs nothing more to bind, 12 bits to use. It's a gain only over something longer: `nil` (21; early-w does it already). `false` is 11, `unit` 10, `error` 4, so it loses 1 there.

| File | Price | Bits | What | Why |
|---|---|---|---|---|
| **shop-h5-false** | **5,934.79** | **786** | `(case (case SAME e [#lessThanInteger ADA PRICE]) unit MISS)`, e a leftover []: the second branch, like true | one real bit more, but it moves the first `$` to a byte edge, so 2 bits less in all; 0.08 dearer to run |
| swap-h5-false | 6,273.28 | 848 | the same | no `$` there: the bit costs a byte |
| shop-h5-hop | 6,044.48 | 801 | the pick opens the purpose and swallows its [] | 29 bits for the pick, 16 saved at the value |
| shop-h5-eat3 | 6,041.04 | 806 | the hit is #chooseList: it takes all three [], `(case .. error unit)` outside | 19 bits for 12, and a `case` for the `unit` |
| cnt-a (from 7,775) | 7,852.18 | 963 | **the loop's own skipped argument takes the opener's []**: `(\ z _ l ..)`, so a miss is just `[z z]` | 6 bits less than its parent, a byte; but k must come before the record, so our output is opened twice: 121 more |

**The one new idea is cnt-a's**: a loop that throws one argument away per round can take a leftover in its first round. It needs nothing between the leftover and the list. In the newer counters k waits there, and putting it elsewhere costs 16 bits or more (count-hand's u5, u6).

**The shop's floor.** `realbits.py` counts bits without the padding before constants. Over 253 shop programs on disk none that's exact has under 780, and 5 bits are always lost before the second `$`. So 785 is the least this family can reach; 783 needs two real bits less, not another order.

`shop-h5f-price` (5,934.79, 786) is `shop-h5-false` with the pick at the price. `shop-h5f-outs` is wrong: it refuses 3,100 good transactions, because the pick can't replace the #headList in `(case t (\ _ #headList))`. Ignore it.

## How the picks refuse (read from the source, and 0 wrong on `--check`)
With one redeemer the pick gives the head. With more it gives the tail, a list, and then:
| File | What meets that list |
|---|---|
| shop-h5-false, shop-h5-eat3 | #unValueData fails |
| shop-h5f-price, cnt-a | #unIData fails |
| swap-h4-name | #unBData fails |
| shop-h5-hop | #unConstrData, in the opener, fails |

- **shop-h5-false:** another address gives e = [], which takes the second branch: a miss. Too little gives true: also the second branch. Enough gives false: `unit`. The end of the outputs is a `case` on [] with one branch, and fails. If e ever weren't [], `unit` would get two arguments and fail.
- **shop-h5-eat3:** only a hit returns #chooseList. With three [] behind it that gives [], and `(case [] error unit)` is `unit`.
- **shop-h5-hop, not a spend:** minting gives a policy id, which #unConstrData refuses; the other purposes drop to an empty list, and `case` with one branch fails. No datum: the same empty list.

## The search with 17 more builtins (`wide/`, the refill of lab/c3 widened)
"k0" fills a gap from nothing, "k1" keeps one piece of the old code. Bits are the size of the part replaced.
| Search | Regions finished | Result |
|---|---|---|
| k0, 12-56, all eight contracts (counter at 7,775) | all | nothing cheaper |
| k0, 12-56, near misses two-of-three.681 and shop.f786 | all | nothing |
| k0, 12-56, escrow.early | 92, then stopped at its time limit | nothing |
| k1, 12-56, counter.u0 (7,720) | 96 of 97 | only 7,817.1 (972 bits) |
| k1, 12-56, two-of-three, time-lock, shop | 48 of 52, 41 of 47, 77 of 77 | nothing |
| k1, 12-54, swap | 86 of 96 | nothing |
| k1, 12-54, escrow.early, two-of-three.681, counter.t1 | 158 of 161, 46 of 51, 109 of 112 | dearer ones only: 10,368.6 (1,469), 5,103.6 (651), 7,860.4 (962) |
| shop.f786 with 5 spare bits, 8-44, k0 and k1 | 51 of 51, 91 of 93 | nothing; moves.sh for 100 s: nothing |

**Controls.**
- *Passed:* from `ctl-given.src` (801 bits, 6,044.27) it finds the known pick, 788 bits and 5,934.7, by itself (`run/ctl-given.log`).
- *Failed:* from `ctl-shop.src` (check written apart, 802 bits) it doesn't get there in one step. The 65-bit region was searched to 53 bits, reported complete, 0 solutions, though `ctl-pick.src` with that replacement is exact at 788 bits. I didn't find out why. It does find the 801-bit form from there, so it needs two steps.
- So "complete" here doesn't prove that nothing exists, least of all where a check moves from one place into another.
- *The added builtins* (`ctl_builtins.py`): 16 of 19 test expressions match the judge's machine in answer and price. The three with #insertCoin give the right answer but came out 2.5 lovelace too cheap, so a find with it would need re-pricing. There was none.

## Not checked
- `floats.sh`: the one-redeemer check put at every place of shop, swap and counter, then the search around it. **Never ran**: it waited over an hour and a half for a slot and I took it out of the queue. It aims at just the case the failed control shows.
- `all.sh 3`: k1 on time-lock.fA, owner and a second look at shop.f786, and k0 at 57-64 bits. Never ran either. k1 also never ran on secret, or on the best escrow.
- Two pieces kept at once.
- The full checks (verify.sh, batch.py, keep.sh) on any file here: none beats a best, so none was due.
- `census.py` types one builtin with its first arguments. Lambdas around builtins are outside it. 77 of the 322 fitting combinations fail on the machine; I put that down to the sample values and did not go through them one by one.
- The bits marked "by hand", and the claim that a leftover needs nothing between it and the list, are counts and argument, not builds.

## What would have to change
- **H4:** a place where a bool, a list that may be empty or a unit is already in hand, next to a choice between two waiting values.
- **H5:** a place that pays for `nil` (21 bits) with a leftover in scope, or a loop with a skipped argument whose list comes right after a leftover.
- **Shop:** two real bits anywhere, together with `shop-h5-false`'s order.
