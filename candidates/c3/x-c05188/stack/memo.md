# The argument stack as the data structure: swap and shop (session c05188, stack, 31 December 2026)

**No find; nothing for keep.sh.** Swap stays 6,229.18 (847 bits, 839 or 0.18 needed), shop 5,934.68 (788, 783 or 0.68 needed). Two new layouts tie both contracts exactly.

"Measured" is `tools-b87ff1/check.sh`: price and 0 wrong of 10,002, unless the row says otherwise. None had the full check. "Counted" is bits by hand, not built; those rows give no price. `mk.py` writes every program here. `swap848-*` are the same layouts on the 848-bit swap.

## Built
| # | Idea | Swap | Shop | Why it doesn't win |
|---|---|---|---|---|
| 1 | **The datum opened inside the loop's start** (`chain-in-loop`): next output and rest wait under the datum's fields | **6,229.18, 847** | 6,116.26, 788 | a tie when the first output pays; every miss opens the datum again (the shop's second scored case) |
| 2 | **The datum chain returns the search as a value** (`chain-as-value`): `[(\ s [(case OUTS s) s]) (case [#tailList i] [o [o [o (\ m f _ _ _ [o BODY])]]])]` | **6,229.18, 847** | **5,934.68, 788** | the same parts in another order. The three [] still need their `\ _` |
| 3 | The maker straight into a waiting #equalsData, which gets the name (`waiting-equal`) | 6,381.95, 867 | 6,046.92, 807 | equality runs once in the text, so the maker's name moves to the function, plus a binding |
| 4 | The map's tail as the test's "true" (`tail-as-true`): with a second redeemer every hit reads as a miss, and the outputs run out | 6,372.24, 868 | 6,088.13, 813 | a second `false` and a #tailList: 37 bits against the pick's 16. Exact by argument too |
| 5 | The opener hands its action over first and skips one, so `[o K]` inside `[o ..]` takes it unseen (`self-first`) | 6,791.34, 915 | 6,517.62, 857 | whatever comes from a `case` or the context brings nothing to skip, so four places push a `unit` |
| 6 | The test answers with the rest of the outputs, and `case` itself hands on head and tail (`UNSAFE-*-rest-as-answer`) | 872, refuses 534 good ones | 816, refuses 846 | a hit must differ from "no outputs left". A number needs a third branch, and `case` on a list takes one or two. With `true` it opens when no output pays |

On the 848-bit swap 1 and 2 give 6,265.34 (848) again.

## Counted
| # | Idea | Bits against the present | Why |
|---|---|---|---|
| 7 | A leftover [] starts the loop: its "list is empty" branch begins with the outputs. An empty end then loops until the budget is gone, which also refuses | +27 | the outputs are written in the second branch with a third `[s s ..]`; one `\ _` saved |
| 8 | An opener that drops one [] by itself, `(\ k x _ ..)` | -8 on the datum chain, +42 on the context | the context brings nothing to drop, and the transaction and the outputs would lose the list they need. `shapes/swap-absorb` is a built form: 953 |
| 9 | #chooseData as eater: 15 bits, takes five more values after a Data and returns one | +19 on the self-passing opener | only there are there enough leftovers (5 more). `[#chooseData m K]` is 35 bits for four `\ _` (16). It pays only if the Data and the function to return already wait side by side |
| 10 | The one-redeemer pick between two waiting values that aren't a list's head and tail | 29 against 16 | a value it returns must be a function to go on. Waiting functions exist only with the self-passing opener, each beside a [] worth 4 |
| 11 | The rest of the list taken by #ifThenElse, #chooseList or #chooseUnit instead of `(\ _ unit)` as the hit | none fits | they return one of the values, never `unit`; turning it into `unit` outside is 16 to 21 |
| 12 | The first field compared through the name of the output, opened twice, the opener not used there | about +60 | the value is a second road of 52 bits |
| 13 | Token fields all named by a second nested `case` | +1, 7.84 less to run | that is the known 848-bit swap |
| 14 | An address that differs asks for another coin (policy or name swapped for one in hand) | +1 | a name costs 12 against `false`'s 11, and a chosen name could be a real policy |
| 15 | "Composition" helpers, `[o [o k]]` as one function | about +24 | 56 bits bound, 16 saved at each of two places |
| 16 | The purpose first, the transaction waiting | +20 | `shapes/swap-datum-first` has it built: 6,381.95, 867. The transaction comes before the list that holds the purpose, so it's named to be put back |

## Why the stack is full
- **A value goes without a name only as the last argument of something that returns a function** (arch/stack found this too). Address, value, price, policy, name and amount all end in builtins that return a constant. That is six names no order removes.
- **The three leftover [] cost 12 bits.** The one thing that could take all three is #chooseList (19), and then the answer isn't `unit`. Each other use of [] is a name (12), against `false` (11), `unit` (10).
- **The search's miss and start** use the search's name four times. Handing it on through the opener is free there and costs the same in six handlers.
- **`false` (18 with its `case`) can't be beaten:** the leaf must be something that goes on, and the only shorter ones, `unit` and `error`, end the search.

## Worth keeping
- **1 and 2 are free to use as starting points**: same bits, same steps, other neighbours. 1 suits a contract whose scored transactions hit at the first element; there an opening inside the loop costs nothing. It makes a miss dearer, so check the budget with many outputs. I didn't.
- `case` with three branches refuses a list, so one `case` can't take a list or the number 2.
- `(case MAP (\ _ K))` puts the map's tail on the stack for 10 bits.

## What would have to change
- Swap: one bit off the 848 for under 7.6, or two changes of 0.107 (#tailList for #headList).
- Shop: two real bits. Order alone can't give them.
- Both: a builtin that takes a list and something else and returns `unit`, or a test that returns its answer as a function.

## Not checked
- No machine search from 1 or 2, though their neighbours differ. The searches so far started from the present order.
- No full check, no budget check.
- Time-lock, secret, owner: not tried.
