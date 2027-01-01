# Blind design of the shop and the swap

Best exact: **shop 5,989.96** (`shopP7.src`, 799 bits) and **swap 6,320.51** (`swapP2.src`, 862 bits).
Neither beats 5,934 or 6,229. They are 56 and 91 dear. No search was run; all changes were made by hand.
"Measured" is `check.sh` (0 of 10,002 answers wrong unless said). "Counted" is by hand, good to about 50.

## Ten strange ways to see it
1. The tag as a number of fields to skip: `(case [#unConstrData x] #dropList)` applies dropList to the tag and the fields. For tag 0 it gives the fields. For the spend info (tag 1) it skips the reference and leaves the datum. Mint, withdrawal, vote, certificate and proposal then fail by themselves, so the purpose test costs nothing.
2. Opening as a branch: `(case LIST G)` opens the head of a list, so chains read `(case (case L G) G)`.
3. A stack machine: `P k h` opens h and puts its pieces on the stack for k. `[P [P [P k]]]` walks three levels with no variables.
4. Left-over arguments: in 3 the tails of the outer levels stay on the stack and arrive as later arguments of k. The rest of the context comes this way for free after the transaction is opened.
5. A loop that is handed itself as the last argument: `[(case t s) s]`.
6. Tests that choose a list, not code: "not this one" gives the outputs, "paid" gives the other redeemers, and one case looks at the result.
7. An empty list as success and a missing branch as refusal.
8. `(\ x #headList)` as a list branch: the second element in 37 bits.
9. The opener hands itself to its continuation, so the loop needs no name.
10. Padding as a resource: move code across the first empty bytestring until its padding is 1 bit.

## Shop
| layout | price | how | what makes it dear |
|---|---|---|---|
| B `shopB3`: opener F by tag, values named, loop as branch `(case l [s s])` | 6,517 | measured, 891 bits | names and 6 headLists; the redeemer test and the and-of-two are separate code |
| U `shopU`: opener takes a list and opens its head | 6,649 | measured, 901 bits | the loop needs tailList and two self-applications on a list |
| G `shopG2`: opener is a case branch (view 2) | 6,504 | measured, 896 bits | same loop as U |
| H `shopH2`: G plus tests that choose a list (view 6) | 6,310 | measured, 870 bits | the current output must stay in the list so that running out isn't taken for success |
| T: opener with continuation, but every level named | about 6,600 | counted, 15 bits over B | a variable and a lambda a level |
| **P `shopP7`**: stack machine (views 3, 4, 5, 8, 10) | **5,990** | measured, 799 bits | redeemer test 117 bits, lovelace lookup 112, digging out the datum 105, opener 82 |
| P handing itself on `shopPself` (view 9) | 6,127 | measured, 800 bits | saves the loop's name, then pays the same bits for five unused arguments, and about 90 in steps |
| P with H's chosen list and the hole closed | about 6,220 | counted, 35 bits over P | rebuilding the list with the current output in it |
| one opener with a field number (`N n x`) | about 7,100 | counted, 120 bits over B | a whole number and two applications a call |

## Swap
| layout | price | how | what makes it dear |
|---|---|---|---|
| H `swapH` | 6,634 | measured, 929 bits | as the shop, plus three more names |
| **P `swapP2`** | **6,321** | measured, 862 bits | 107 bits to take policy, name and amount apart, 30 for two unBData |
| P `swapP5`: amount through view 8 | 6,328 | measured, 861 bits | 1 bit less but one more step and headList |
| P `swapP6`: datum taken apart inside the test | 6,321 | measured, 862 bits | same bits; only late outputs differ |
| P `swapP3`: a named "second element" | 6,645 | measured, 892 bits | the name costs 49 bits and each use saves 9 |
| B and G for the swap | about 6,840 and 6,830 | counted from the shop's difference between H and B or G | as the shop |

## Strangest idea that nearly worked
`UNSAFE-shop-one-list.src`: one case ends everything. Unpaid gives the remaining outputs, paid gives the redeemers after the first. An empty list means success.
It is wrong because running out of outputs is also an empty list, so it opens when nobody paid (1,095 wrong answers, all let out). It is 798 bits but measures 6,011, so it isn't cheaper than `shopP7` anyway.
Closing the hole keeps the current output in the list (layout H).

## Why P7 should be exact
- Uses other than a spend: after the skip by tag, a withdrawal, vote, certificate or proposal leaves an empty list, and the opener's case has no branch for that. A mint leaves the policy, a bytestring, and unConstrData refuses it. A spend without a datum opens None (tag 1, no fields) and fails the same way.
- One redeemer: the tail of the redeemer map must be empty, tested before the loop.
- Address: equalsData on the whole address, staking part included. Outputs always have tag 0.
- Amount: lookupCoin on the output's value, which the ledger keeps sorted and without zeros, so unValueData accepts it. A missing token counts as 0, as in the reference. The comparison is right for any whole number.
- No output pays: the loop's case has no branch for an empty list.

## Where the next bytes are
- Shop: 0 spare bits. 8 bits less gives about 5,946, 16 less about 5,902.
- Swap: 7 bits less gives about 6,276, 15 less about 6,232.
- Both share the opener, the loop, the redeemer test and the datum walk, so one saving there helps both.
- Not tried: listToArray and indexArray for the transaction's fields. Our tools don't know them.

## Not checked
The full judge, the organiser's own price, budgets with many outputs or large values, and the battery.
Tools here: `t.sh NAME FILE` (brackets, check.sh, run cost), `prof.py` (cost by kind of node), `pad.py` (padding).
