# Numbers and tags as control flow: swap, shop, time-lock (session c05188, numbers, 31 December 2026)

**No find; nothing to hand in.** Nearest: `b2-tl-datum-list.src`, time-lock at 5,001.76 with 703 bits. It fits the byte the best uses and is one machine step (6.92) too dear: 5,001.76 - 6.92 = 4,994.84 would win.

"Measured" is `check.sh`: price, bits, 0 wrong of 10,002. No file had the full check or a batch check. "Counted" is by hand: `case` 5 + 1 a branch, name 12, false 11, unit 10, error 4, number 18. `ck.sh NAME FILE..` prices files here.

## Measured
| # | Idea | File | Price | Bits | Why it lost |
|---|---|---|---|---|---|
| 1 | time-lock: the datum's fields as one list, taken from the pair by `case`, so no #dropList and no second `case`; owner is its head, read in the loop | `b2-tl-datum-list` | 5,001.76 | 703 | 4 bits and 1 step more than the best |
| 2 | time-lock: context opened twice, `g` on the pair (tag, fields) gives the open transaction | `b1-tl-context-twice` | 5,003.74 | 693 | known price (synth, tl-fA). 6 bits less, 52 more to run; 43.3 allowed. 2 bits spare |
| 3 | 1 and 2 together | `b3-tl-both` | 5,053.85 | 697 | 2 bits over 695 |
| 4 | time-lock: hit and miss share one branch: next list, or `unit`, which stops the search at a function | `c4-tl-next-list-or-stop` | 5,139.03 | 717 | the function has to be turned into unit outside, 18 bits |
| 5 | time-lock: one helper for time and record, the un-builtin is its argument; `g` is that helper half applied | `c5-tl-helper-takes-unbuiltin` | 5,258.39 | 725 | two names; built on 1 |
| 6 | shop, swap: the opener hands its continuation back as a last argument, and goes on opening while the record's rest is empty (list length for the count 3) | `a1-swap-selfopen`, `a2-shop-selfopen` | 6,381.50; 6,140.47 | 844; 795 | same as f4d10f's walker "deeper", found again: 152 to 160 dearer to run |
| 7 | shop: tail of the redeemers is the answer: nil is branch 1 (hit), more entries or `false` branch 0 | `c2-shop-tail-is-answer` | 6,077.85 | 811 | the amount test needs its own two-way `case` and `false`; the pick costs 16 |
| 8 | shop: the answer, 0 or 1, is the number to drop from the redeemers map; 0 keeps it (branch 0), 1 leaves the tail | `c3-shop-drop-by-answer` | 6,386.44 | 851 | bool to number costs 7 + 36 |
| 9 | shop: the value's text between the two empty strings, to use the 5 lost bits: `(case (constr 0 $ V) [#lookupCoin $])` | `c1-shop-strings-apart` | 6,022.68 | 800 | `constr` and `case` cost 13 more than two applications |

## Counted
| # | Idea | Against today | Why |
|---|---|---|---|
| 10 | `unit` for `false` in the join | - | `case` on unit takes exactly one branch, so hit and miss would have to share it: that's 4, and `[s s]` as the branch is 82 bits against 81 before the 18 outside |
| 11 | `error` for `false` | - | ends the search; a good output may still follow |
| 12 | `(case EQ r ..)` with r as "miss", so `case` hands over head and tail itself (18 bits less for the miss) | wrong | r is [] at the last output, and [] is also branch 1: "nobody paid" opens. With one branch it's 4 |
| 13 | A bool eaten by a builtin, not by `case`: `[#andByteString EQ policy $]` should be the policy if EQ, else the empty string (so 0 tokens) | +23 | an application each, plus the string. Also needs an amount above 0. Behaviour from the documents, not run |
| 14 | Quotient of coin and price as the branch: 0 miss, 1 hit | wrong | 2 and up has no branch, a price of 0 fails |
| 15 | #dropList by coin less price, or by the quotient | wrong | cost grows with the number, so a big overpayment is refused |
| 16 | The misses as a waiting function `j = (\ l s [(case l s) s])`, rest and self left on the stack, so each miss is a name | +6 on a loop | the hit has to eat two values, 8 bits |
| 17 | The rest's answer worked out first and named, used at both misses | +33 | the empty list needs an answer too |
| 18 | "Redeemers' tail is empty" by a type: `[#unionValue V [#unValueData [#mapData TAIL]]]` fails if an entry is left | +52 | four builtins for a pick of 16 |
| 19 | The leftover [] of the openers as arguments of the hit, not skipped before the loop | 0 | 4 bits each either way |
| 20 | A counter of our own for 7 or 8 (tag, bool, list length) | none | the context's free tags are 0, 1 and 2; each extra drop costs 23 and its number. A number costs 18 whatever it is |
| 21 | First signer round started by hand with a value that never matches (the range), so `case LIST` stands once | +14 | `[s x r s]` names s twice as today and adds two applications and x |

## What this says
- **The join is 18 bits**: `case` with two branches (7) and the cheapest leaf that picks branch 0 (`false`, 11). `[]` or a tag in hand is 12, `constr 0` 13. Everything smaller ends the search. x-9f68e4/p1-amount had the same table; I found no way round it.
- **A list as the answer** mixes badly: cons gives two extra arguments, nil needs a second branch, and a pair or unit refuses one. So a value can't be "pair or list" or "unit or bool" in one `case`.
- **Bool to number costs 43 bits** (`case` and two constants), so list positions only pay where the number is already a tag.

## Worth keeping
- `(case PAIR (\ _ d K))` names all fields of a record for 14 bits, against 35 for head and rest by #dropList. Then the head is 31 a use, not 12, and element 1 is 37, not 31. It pays when the head is used once and nothing waits.
- `[#dropList TAG MAP]` then `(case .. MISS HIT)` joins "tag is 1" and "one entry" in one `case`. 46 bits with `error`, 39 for the pick and a tag test: no gain, but the other way round (tag 0 and more than one entry) isn't covered by the pick.

## What would have to change
- Time-lock: one step less in `b2` at the same bits, or 8.8 less to run in `b1` for at most 2 bits.
- Swap, shop: a two-way answer below 11 bits, or a comparison that already gives a number.

## Not checked
- No search from any file here; moves.sh on `b2` would be the first thing to run.
- Batch budget of `b2`: it takes the datum's head again for every signer (a #headList on a list in hand).
- Ideas 13 and 18 use builtins our engine doesn't know; argued only.
