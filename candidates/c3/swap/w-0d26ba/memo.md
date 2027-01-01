# swap, session c3-swap-0d26ba (Q124), 30 December 2026

**Best: 6,321** (`swap-6321.src`: 862 bits, 2 spare so 1 usable, 158 steps), from 6,822.

    [(\ o [o [o (\ _ t r (case [#tailList r] [o [o [o (\ maker f1 ..)]]]))]])
     (\ k x (case (case [#unConstrData x] #dropList) k))]

## What's new
**The opener takes what comes next as its first argument.** `o K x` opens record x, drops as many fields as its tag, and hands the first field and the rest to K.
- Openings nest without naming anything: `[o [o K]]` opens the context, then the transaction. K gets inputs, the other fields, then what followed the transaction: [redeemer, info].
- A list of records goes straight in: `(case LIST [o K])` opens the first cell. That's the loop step and the way into the info.
- Cost: the opener with its let is 82 bits, then 16 an opening. Written out, an opening is 48 bits. It wins from about four openings.
- Catch: `(case [x] [o K])` applies K's result to the list's tail. Info, option and datum each leave one [], so the ending is `(\ _ _ _ unit)`: 12 bits and 3 steps.

## Where the money goes (counted by hand; bits and steps add up)
A scored transaction runs every line once. Lovelace = 5.5 a bit + 6.93 a step, builtins' own run cost apart (about 386 in all, equalsData the largest).

| Group | Bits | Steps | Lovelace |
|---|---|---|---|
| version, start-up | 24 | 3 | 153 |
| opener and its let | 82 | 3 | 472 |
| context and transaction, `[o [o (\ _ t r` | 44 | 25 | 415 |
| info, option, datum | 93 | 40 | 789 |
| policy, name, amount out of the list | 52 | 8 | 341 |
| one redeemer | 117 | 15 | 747 |
| outputs, loop, opening an output | 126 | 28 | 887 |
| address equal | 61 | 7 | 384 |
| enough of the token | 188 | 25 | 1,207 |
| choice and next output | 53 | 0 | 292 |
| `(\ _ _ _ unit)` | 22 | 4 | 149 |

## Layouts
| File | Price | Bits, steps | Why |
|---|---|---|---|
| best-6822 (the start) | 6,822 | 974, 144 | a helper for "second element, opened"; the other three openings written out |
| a1 | 6,451 | 877, 163 | opener with what comes next, loop over `(\ s l (case l [o ..` |
| a2, a2b | 6,430 | 875, 160 | the loop is the branch of case; a2b passes itself after the rest: a tie |
| a4 | 6,514 | 875, 172 | opener hands its own k on, so no loop binding: saves 40 bits, costs 16 in the opener and 4 in each of six k's |
| a3 | wrong | 875 | same with k after the fields; refuses valid swaps, not repaired because a4 shows it can't win |
| **b0000 = swap-6321** | **6,321** | 862, 158 | a2 and `(case t (\ _ #headList))` for the outputs |
| b1000 | 6,329 | 861, 158 | name and amount without a second case |
| b0100, b1100 | 6,332; 6,339 | 861, 159; 860, 159 | `[(case REDEEMERS (\ _ #chooseList)) unit]` takes a leftover [] as its last argument; if there's a second redeemer the result isn't unit, which V3 refuses |
| b0010, d5 | 6,321 | 862, 158 | info by headList: 4 bits more, one leftover less, a tie |
| d1 | 6,364 | 869, 159 | redeemers' tail to a function that refuses non-empty: such a function costs 7 bits more than tailList |
| d2 | 6,365 | 866, 158 | rest of the outputs handed on, not named: the ending then needs one more lambda |
| d3 | 6,321 | 862, 158 | amount's list handed to a comparison: a tie |
| d4 | 6,321 | 863, 158 | no `false`: `[#equalsData a (case ENOUGH p maker)]`, policy is never an address: a tie |

Counted on paper only: an opener that takes a list (about +60 bits: the context isn't in a list); an opener that returns the fields, 956 bits; the transaction opened inside the datum (+16 to +21); opening two levels at once (132 bits, and outputs would need the address opened).

## Facts about the data
- **valueContains** is 15 bits dearer than lookupCoin and `<=` with an expected value from insertCoin, and fails on a negative amount where the organiser says yes. unionValue and scaleValue have nothing to offer for a "at least" test.
- **lookupCoin straight from the datum's list** doesn't work: the fields are Data and need unBData, and case hands the whole tail as the next argument, not one field.
- **"Address equal and enough" in one test**: `false` is 11 bits, the least anything can cost (a variable is 12). Two nested tests repeat the "next output" part, 46 bits.
- **One redeemer**: no other field shows it. The entry itself gives only our reference and redeemer.
- **unValueData** runs only on outputs to the maker, because the address is compared first. Keep that order.

## Why it's exact
| ours.ak | here |
|---|---|
| datum is Some(..) | the option's fields are dropped by its tag: None leaves [], and case without a nil branch fails |
| one redeemer | tail of the redeemers, `error` if it isn't empty |
| address == maker | equalsData on the whole address, staking part too |
| quantity >= amount | lookupCoin gives 0 when absent, like quantity_of; policy "" name "" gives the lovelace |
| any output | next output on a miss; an empty list fails |

Purposes: a mint (tag 0) leaves its policy, bytes, and unConstrData fails. Withdrawal drops 2 of 1, certificate 3 of 2, vote 4 of 1, proposal 5 of 2: all empty, refused.
Amount 0 or negative: any output to the maker is enough, as in ours.ak. Datums that aren't the described shape (another tag, extra fields) aren't refused.

## Checks
- `any.sh`: exit 0 (judge, 60,000 extra, 20,000 tougher, 6,840 other uses).
- `attack.py`: 60,000 cases of my own against the organiser's program, 16,318 accepted, 7,749 of those with amount 0 or less: no difference. It has staking parts of every kind, script addresses, several outputs to the maker too small then enough, policy "", empty and 32-byte names, amounts to 2^130, 2 or 3 redeemers in either order, all purposes, None, odd redeemers.
- `b1100.src`, `a1.src` and `d1` to `d5` also show no difference in `attack.py`, but haven't had any.sh. The other layouts are only priced, a2, a2b and a4 also `moves.sh --check`: 0 wrong.
- `budget.py`: worst found is 6.6% of mem and 8.5% of cpu (200 outputs); three full 5,000-byte values, 7.5% of cpu. One redeemer means no other script shares the budget. Costs come from our engine, not from a node.

## Worth a machine search
`b1100.src` (860 bits) first: 5 bits less is a byte. Then `swap-6321.src`, `b1000.src`, `b0100.src`, `d3.src`, `d4.src`, `d5.src`. No search has run on any of them.

`keep.sh` was still queued behind other sessions when this was written, so best-6321.src may not be there yet.
