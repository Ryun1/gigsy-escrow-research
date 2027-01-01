# two-of-three, third round, session 0d26ba (30 December 2026)

Nothing under 5,087. Every other way found to tie the two loops costs the same bits as k5 or more; the one that costs the same is wrong and 6 steps dearer.

## Where k5's bits are (681, counted by hand, adds up)
version 24; context 66; signers' cell 88; keys 147; comparison 73; both loops 283.
The 283: wrapper `[(\ _ unit) ..]` 18; naming g 8; starting the inner loop 69 (27 of it `[#unListData s]`); inner lambdas and test 19; next signer 47; and **122 for how a key's hit, miss and the two phases fit together**. Only the 122 depends on the layout:

| File | Price | Bits | Steps | Outer lambdas and list | Hit | Miss | Phases | Sum | Wrapper |
|---|---|---|---|---|---|---|---|---|---|
| k5 | 5,089 | 681 | 159 | 12 | 12 `m` | 30 `(case m z)` | 68 | 122 | 18 |
| UNSAFE-v6: lists; a hit gives the identity, a miss self; `case` hands on the rest | 5,130 | 681 | 165 | 30 | 16 | 12 `p` | 64 | 122 | 18 |
| t6: a hit gives a closure that waits for the next self | 5,212 | 697 | 164 | 30 | 12 `p` | 48 | 48 | 138 | 18 |
| u6: what follows a hit is an argument, the last one is `(\ _ unit)` | 5,232 | 697 | 167 | 34 | 12 | 28 | 82 | 156 | 0 |
| d6: fold over the keys, ends in unit by itself | 5,389 | 692 | 195 | | | | | | 0 |
| n6: the same, state as an argument | 5,457 | 706 | 192 | | | | | | 0 |

t6, u6, d6, n6: 0 wrong of 10,003 (moves.sh --check). Not batch-tested, they're too dear.
**UNSAFE-v6** lets out 198 of 10,003: the first key signs, the other two don't. The second miss hands back a function that still waits, and the wrapper takes any value for a success. k5 is safe there because `(case [] z)` fails. A find in k5's family must keep that.

## The wrapper
- Success when the keys run out ends in unit for nothing (d6, n6), but looks at all three keys: 11 or 25 bits and 33 to 36 steps more.
- The last continuation gives unit (u6): self is then needed as a third argument, 16 bits more in all.
- `(case R unit)` is 16 bits, 2 fewer, but R must be a unit, false, 0 or an empty constr. R is a list here, because the first phase needs the rest of the keys and both phases run the same code. A two-branch `case` on the list: 35 bits.
- The unused tail in `(\ s _ ..)` can be the wrapper's argument instead: the lambda only moves, 0 bits.

## One tie for both loops (by count)
- `\ l f [(case l f) f]` as a helper: 62 bits to make, saves 4 on the phases and 22 inside: 36 over. Applied to g once: 20 over.
- `\ h [h h]` as a helper: 4 over, and then a miss needs its own argument: 20 over.
- Keys' handler with the next handler first, `[s [s X]]`: 16 over.
- One recursion over both lists: 88 over or more. The inner search made once, key last: 57 over.
- Opening the keys' and signers' lists inside the helper: 20 to 36 over.
- A hit that applies the same argument as a miss: after a miss that argument is the inner search, so the next hit goes on with the wrong function; it opens for too few signers, or refuses the second and third key.

## Openings (by count, besides the 72 in pay/memo.md)
One opener `\ x (case [U x] #dropList)` for all four records: 10 over. "First field of a record" for transaction, option and datum: 41 over. "Field n of a record": 43 over.

## Steps for bits
A step in each comparison is worth 30 lovelace, one for each key 18.5, and k5 has 6 usable bits. Found nothing at 6 bits or fewer: the key's bytes opened once is 16 bits and no gain (1.6 comparisons a key); signers' list opened once 13 bits; 0.92 for a #headList costs 7 bits.

## Not done
No search. The counts above without a file weren't built. I didn't find a proof that 122 is the least, only that these forms don't beat it.
