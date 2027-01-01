# One spine: the escrow driven by a table or a single walk (fold, session 9ee18e, 31 December 2026)

**No find.** Nothing here is near 10,288.57 except the control. A table costs 77 bits or more on this contract, because a call to the shared finder is already the cheapest table entry there is.
**Where tables start to pay (measured on a toy, `even.py`):** demands waiting on the stack, with a finder that hands itself back, beat calls from the 4th independent plain search on. Demands as a Data list never do.

## Measured
All `check.sh escrow`, 0 wrong of 14,046. That isn't proof; no verify.sh, no full check (nothing within 100). `gen.py` writes every file. Run = price less 44 a byte (bytes = bits / 8 rounded up, plus 2).
| File | Price | Bits | Run | Principle | Part to blame |
|---|---|---|---|---|---|
| ctl-s8h | 10,312.82 | 1,490 | 1,996.8 | control: the known s8h rebuilt by gen.py | - |
| kt-test | 10,469.05 | 1,514 | 2,021.0 | shared descent; the last test is chosen by the credential's tag, the payment by the redeemer's | the credential's fields named and passed on |
| rows-constr | 10,760.75 | 1,567 | 2,048.8 | one choice by tag picks a row (start, test, what to do), `case` hands it over | row and its names, 77 bits |
| rows2-constr | 10,801.29 | 1,570 | 2,045.3 | rows of two: start, and one handler for the third record | the same, 80 |
| rows2-stack | 10,910.06 | 1,587 | 2,066.1 | the row goes on the stack, the opener eats the start, the handler waits under it | 97 |
| rows2-call, rows-call | 10,910.06; 10,920.44 | 1,588 | 2,066.1; 2,076.4 | the shared walk is a function called with a row | 98 |
| any-fail | 10,913.52 | 1,589 | 2,069.5 | the finder only says "there is one"; the payment is looked for inside the input's test | the hit no longer hands on the next field or the value, so signers, map and value are named |
| any-plain | 10,994.59 | 1,606 | 2,062.6 | the same, the list's end answers false | 17 bits for the end |
| any-any | 11,158.23 | 1,612 | 2,182.2 | "any payment in any list the transaction has left": outputs never fetched | against any-plain 6 bits and 120 of run more: `#listData` and a second finder call cost more than the 37-bit fetch |
| self-back | 11,297.68 | 1,646 | 2,145.7 | the finder hands itself back, next demand waits on the stack | the payment depends on the input found, so the finder needs its name after all |
| demands-once | 12,946.97 | 1,881 | 2,475.0 | flat Data list [payment, outputs, poster, signers]; one loop; the refund's list is the award's tail | second loop, and 46 bits an entry against 20 a call, 26 with the `case` that puts calls in order |
| demands-list | 13,208.51 | 1,921 | 2,516.5 | the same, loop named | the same |
| demands-fused | 13,278.82 | 1,994 | 2,190.8 | the same, one loop for items and demands, inputs by the old finder | five values passed round |

## Where a table breaks even
n independent searches (key i in list i), bits and price from lab/uplc.py's machine, each hit on the first item (`even.txt` has n to 8, and one miss a search):
| n | written out | calls | finder handing itself back | Data list |
|---|---|---|---|---|
| 1 | **298, 1,968** | 358, 2,360 | 398, 2,629 | 525, 3,473 |
| 2 | 543, 3,594 | **460, 3,241** | 482, 3,418 | 647, 4,603 |
| 3 | 788, 5,219 | **562, 4,122** | 566, 4,206 | 769, 5,732 |
| 4 | 1,033, 6,845 | 664, 5,002 | **650, 4,995** | 891, 6,861 |
| 5 | 1,278, 8,471 | 766, 5,883 | **734, 5,783** | 1,013, 7,991 |
- One more search costs 102 bits by call, 84 on the stack, 122 in a Data list (naming its key and list, 52, is in all three). So the stack saves 18 a search and costs 58 once (40 net at n = 1); the Data list costs 20 more each time and never catches up.
- With one miss a search the same order holds, and 4 is still the first n that pays (5,677 against 5,685).
- **Conditions:** the answer of one search isn't used by the next, and a hit has nothing to hand on. The escrow fails both: the payment needs the input's value, and today's hit (`#headList`) hands over the redeemers map and the value for nothing.
- **Rows (by count):** a column costs 18 bits in a row (two entries, a lambda, a use) and 19 as its own `(case tag A B)`. One bit a column against some 50 fixed, so about 50 columns. The escrow has three.
- **Fields of the transaction:** measured earlier (x-f4d10f/arch/table): nine far fields in one open record. The escrow has two.

## Least overhead on three searches
4 bits and 84 lovelace (the toy, n = 3), if the searches were independent. For the escrow's own three it's more. By build 57 bits (self-back against any-fail, near the same shape), and that shape is itself 99 over s8h.
The reason: a call is a name and two applications, 20 bits and 3 steps. An entry needs at least its two applications, 8 bits, so it can save 12, or 18 with the `case` that puts one call after another. Everything that makes the loop go on by itself has to come out of that.

## Counted by hand only
| Idea | Bits against what it replaces |
|---|---|
| inputs and outputs in one walk | shares only the opener call; e4's `rec` (11,693) is this |
| payment as our own output with the address changed | only the value is common: 0 saved, the datum and script fields have to go too |
| pick3 with the start chosen as a list, `(case (case tag cr L) [O K])`, to cross the constant | +39, wanted 0 |
| body choosing by shape (list or record) | c-cell and d-exists did it in Round 2 (inbox/Q49-x7.md), +1,607 and +4,245 lovelace |
| opener that leaves the tag as a third value | +16 once and 4 for each record that doesn't want it; saves one opening of 37 at most, and a refund's redeemer has no first field to open |
| refund searching the outputs with a test that's always true | needs an output to exist, and no shorter |

## New against the memos
- The break-even numbers above.
- **A free place in the shared-descent family** (`kt-test`): if the last test is chosen by the credential's tag and the payment by the redeemer's, the payment's constructor needn't prove the credential's tag. A script winner gets as far as the time test, and `#unIData` fails on its hash. A made-up credential `Constr 1 [number]` would pass that test, but then the payment has to match a real output, and no real address looks like that. Choosing both by the credential's tag is wrong (known: a made-up number opens it with no payment). I found nothing to put in the free place: there the redeemer's tag, the extra field and the map are already proved for nothing.

## Not checked
verify.sh and full check on anything; budgets on long lists; the exactness of kt-test beyond the argument above and the 14,046 cases. No machine search on any file. The row and hand counts weren't built beyond what the table shows.

## What would have to change
- A contract with four or more plain independent searches: use `stack, keys` in even.py.
- rows-constr: 88 bits off the row at the same run (1,479 bits). The row itself is about that size, so no search will find it.
- kt-test: 35 bits at the same run (1,479 bits), with the opening of the third record as the open part. Not worth a search unless somebody has a use for the free place.
