# Knot: opener and loop as one thing (session c05188, 31 December 2026)

**No find.** Nothing under a live price; nothing went to keep.sh. Best stays swap 6,229.18, shop 5,934.68, time-lock 4,995.64. The nearest new thing only ties (`float`).

`mk.py` writes the shop and swap forms except `*-float.src`; those and the `tl-*` files were written from a shell line. "Measured" = `check.sh`, 0 wrong of 10,002 for every file here. No full check, no budget check. "Counted" = by hand, not built. A bit is 5.5, a step 6.92.

## What a form has to reach
A loop without end needs one lambda that receives a function and uses it twice. In shop and swap only three lambdas ever receive a function: `\ o`, the opener's `\ k`, and the loop's own `\ s`. All the others get Data, a list or [].
- **`\ s`** (today): 36 bits to start against a bare `(case OUTS [o B])`.
- **`\ k`** ("back"): 16 bits, 2 steps at every opening, and a `\ _` at each opening whose handler doesn't want it. Five today: context, transaction, purpose, Some, datum.
- **`\ o`**: the loop's code would have to be closed. It uses the seller, the price and the transaction, so they'd be handed round, or it's the helper `j` (853 bits on swap, arch/walker).

How many of the five skips may stay, counted from the measured "back" files (a skip is 4 bits and a step):
| | today's "back" | wins with at most | price there |
|---|---|---|---|
| shop | 785 bits, 6,028.15, 5 skips | **2** (773 bits) | about 5,919 |
| swap | 847 bits, 6,312.26, 5 skips | **1** (831 bits) | about 6,197 |

So a form has to lose three skips in the shop, four in the swap, at no other cost. None below does.

## Shop and swap
| # | Idea | Bits against the best | Price | Why it lost |
|---|---|---|---|---|
| 1 | `float`: the datum chain returns the opened search as a value; the loop's start waits outside it | 0, 0 | shop 5,934.68, swap 6,229.18, measured | a true tie: same bits, same run. A new corner of the plateau |
| 2 | `float-back`: the same with "back" | -3, 0 | 6,028.15, 6,312.26, measured | same as "back": the chain still piles up its five values before it returns |
| 3 | `selffirst`: opener ends in `[k k]`, handlers get themselves first, nothing piles up | +1, 0 | 6,028.15, 6,312.26, measured | one skip an opening again, only in another place |
| 4 | `jk`: the search takes the list and hands its handler back, a miss is `[j k]` on the waiting rest | +40, +42 | 6,248.15, 6,555.49, measured | the miss is 28 bits and not 46, but the helper is 98 |
| 5 | opener swallows the skipped k, `(\ k _ x (case F [k k]))` | about +48 | counted | four places call a handler with nothing to skip and need a dummy, 14 each |
| 6 | opener swallows the empty rest and puts k there, `(\ k x _ [(case F k) k])` | about +40 or more | counted | the chain is right: no extra skip. But the context has no rest, and the transaction and the outputs need theirs |
| 7 | 6, with rest and k handed over as one function `(\ z (case r [z k]))` | about +20, before the context and transaction, which don't work | counted | 50 bits against 12 for k alone |
| 8 | opener on lists, handler gets head's fields, k and rest; a miss is the opener's own name, 12 bits | -34 for the loop and the opener, about +77 for the rest | counted | context and transaction aren't in lists; the chain needs whole field lists, so each end needs a `case` |
| 9 | opener on lists returning all fields, `(\ l (case [#unConstrData [#headList l]] #dropList))` | about +76 | counted; `shapes` measured the family | no skips at all in the chain, 12 bits less there; the loop is 33 dearer and the context 46 |
| 10 | opener that knots itself, so a handler gets `[o k]` ready | +50 or more | counted | saves 16 at the miss, costs its own knot |
| 11 | conditional return: `(case F k [k k])`, the second branch when no field is left | about +25 | counted | needs a record without fields to start with (12 bits or more) and the 29-bit branch |
| 12 | handler K1 for the transaction and the outputs, or K2 for the datum and the outputs | +32 or more | counted | the outside names (seller, price, transaction) must be handed on at every round |
| 13 | the returned `[o K1]` or K2 used, not skipped | - | counted | the only thing left to open is the datum chain: that's "deeper" (844 and 795 bits, 10 and 11 steps dearer than "back") |
| 14 | the whole contract run again on a shorter transaction | far off | counted | the shorter transaction has to be built: #constrData, #listData, two #mkCons |
| 15 | leftovers popped by a builtin | +5 or more | counted | #chooseList eats three but is 23 bits and gives `unit` only if `unit` was put there; `\ _` is 4 |
| 16 | the leftover [] or the inputs in place of a constant | 0 to +1 | counted; h15a had it at 848 | a name is 12, `false` 11, `unit` 10 |
| 17 | `(case [#unConstrData x] (\ _ f (case f k)))` as opener: 1.72 less an opening, about 10 in all | +5, and +26 for the purpose, which needs its tag dropped | counted | the purpose's own handling eats it |

## Time-lock
| # | Idea | Price | Bits | Why it lost |
|---|---|---|---|---|
| 18 | one term for g and s | - | - | counted: g must return a pair after one argument, a loop a function after one, and they get different kinds (a list or pair, a signer's Data). Nothing tells them apart without failing |
| 19 | g gives itself back | - | - | counted: its answer is a pair, and signers aren't records, so the loop never goes through g |
| 20 | context opened twice (`tl-a`) | 5,003.74, measured | 693 | known as tl-fA |
| 21 | `o` for the transaction too (`tl-o-all`) | 5,099.52, measured | 686 | 1 bit under p3 (687, 5,028.70), and about 71 dearer to run |
| 22 | an opener for any tag, so it opens the bound with its start as well (`tl-anytag2-J`) | 5,063.18, measured | 694 | saves 20 bits at the bound, pays 22 at the purpose and 5 in the opener |
| 23 | the same with #sndPair (`tl-anytag2-A`), and with the transaction opened by it (`tl-anytag-J`, `-A`) | 5,135.68; 5,132.27, 5,216.86, measured | 691; 693, 690 | fewer bits, more steps an opening |

## The assumptions of H1 to H3
- "No name does two jobs": in shop and swap the lambda count above says which names could. Only `k` can, and its price is the skips.
- H3 didn't count the skips in the other openings. Its 197 against 217 is 20 bits; the five skips are 20.
- The joint search (`x-398a15/knots/j1.sh`) still hasn't run. It wouldn't see the skips either: it needs all six openings in its test.

## What would have to change
- Shop: "back" with two skips, or a second use for a returned handler.
- Swap: "back" with one.
- A contract with two or fewer other openings through `o`, and one search over records: there "back" should win (counted).
- Time-lock: p3 (687 bits) needs 8 bits less for at most 10 lovelace more to run.
