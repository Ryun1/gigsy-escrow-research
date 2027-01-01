# Q136 profile: where the room is (session f4d10f)

**Use:** `.venv/bin/python candidates/c3/x-f4d10f/profile/prof.py NAME [FILE.src] [--full] [--per]` prints a program as a tree with bits, run and price. `prof.py all`: padding and the next byte for the current bests. `prof.py parts NAME [FILE]`: totals for each `@label` in the source. `many.py NAME FILE..`: prices only. `pads.py FILE..`: bits lost to aligning bytestrings. `oracle.py`: makes TABLE.md (all 86 parts ranked, and what's left if a kind of work were free).

The tree plus the fixed part (version, padding, CBOR head, start) matched the engine's price on all eight programs, within 0.03 (shop; the engine rounds its averages to whole units). Everything was measured on the 18:20 UTC bests. Several are already beaten, so rerun `prof.py` on the newer ones before aiming at a row.

## Padding (18:20 bests)
| | price | bits | spare | bits to lose for the next 44 |
|---|---|---|---|---|
| secret | 2,234 | 317 | 3 | 6 |
| owner | 3,370 | 485 | 3 | 6 |
| time-lock | 5,168 | 726 | 2 | 7 |
| two-of-three | 5,446 | 758 | 2 | 7 |
| shop | 6,601 | 927 | 1 | 8 |
| swap | 6,822 | 974 | 2 | 7 |
| counter | 10,497 | 1,503 | 1 | 8 |
| escrow | 10,301 | 1,471 | 1 | 8 |

Bits to lose = bits mod 8, plus 1. Flat always pads with at least one bit.

## What the table says
- Reaching the context, the datum and the transaction is about a third of the total. Loops and comparisons are about 8,000 each.
- "Free" is an upper limit, not a forecast: the job still has to be done.
- Running loops costs only about 1,300 of all eight. The bits of loops matter, not their steps.
- Builtins' own run cost is about 2,650 in all, so a slower builtin with fewer bits is often right.

## Scored paths
| | what the scored transactions do | tried |
|---|---|---|
| secret | no loop; words of 11 and 3 bytes | nothing |
| owner | 1 or 2 signers, the owner first: one round | nothing |
| time-lock | 1 signer, one round; start is finite, end once infinite, once finite | nothing |
| two-of-three | 2 signers, both of them in the datum; pairs (1,2) (2,3) (1,3): two rounds, never a miss | ending each test in its own branch: 18 less run, 2 bits more, no gain (5,428 against 5,403) |
| shop | seller's output first, then second (after 5 ADA to someone else) | amount before address: 26 dearer (6,114 against 6,088) |
| swap | maker's output first of 2; 2 or 3 policies in it | the shop's 6,088 layout: 6,408, loses to 6,321 |
| counter | own input first of 2, own output first of 2, then one output that isn't ours | one loop for all three walks, below |
| escrow | award: own input, signer and payment all first. Refund: signer first | nothing new; Round 2 covered it |

## The attacks
| file | price | bits | run | status |
|---|---|---|---|---|
| two-of-three-5403.src | 5,403 | 751 | 1,178 | `[#headList D]` for a record list used once, instead of `(case D (\ a r ..`: 7 bits |
| two-of-three-5243.src | 5,243 | 682 | 1,371 | beaten by x/law's 5,160 (680 bits: one bit short of the next 44) |
| counter-9151.src | 9,151 | 1,250 | 2,154 | beaten by 0d26ba's 8,309 |
| shop-6044.src | 6,044 | 804 | 1,512 | built on x/inversion's sh5 (6,088). x/inversion has 6,044 too (sh7) |

All four are right on about 10,000 transactions in `moves.sh --check`. **None has been through any.sh**: slot.sh refused every time (battery). Don't call them exact yet.

**two-of-three.** Search the signers for anyone in the datum's list and return the rest; do it again on that; then unit. Two nested loops replace opening the datum and three written-out tests (76 bits less, 193 more run). Fewer than two matches runs out of signers and fails. The ledger's signers have no repeats.

**counter.** One loop finds our input by reference, our output by address, and checks that no other output matches. Its last argument is what a hit is given to *and* what an empty list returns. In the last walk that is `unit`: the end of the list succeeds, a hit applies unit and fails. In the earlier walks it's a function, so the end of the list gives no unit and fails. The datum is compared as a number: only an inline datum can have a number as its first field (none has no field, a hash has bytes).

**shop.** `(case t (\ _ t (case t ..` is `(case [#tailList t] ..`: 7 bits. Swapping `lessThanEquals` for `lessThan` with the branches turned round saved 2 bits of bytestring alignment.

Why these should refuse other uses. Shop: dropping as many fields as the purpose's tag leaves the datum only for a spend; a mint leaves its policy, which isn't a record, and the rest run out of fields. Two-of-three: the option is reached the same way. Counter: our reference has to match an input's, which no policy, credential or index does. Long lists only mean more rounds, and the redeemer is never read.

## What lost
- two-of-three: datum opened inside the loop 5,272 (662 bits, 1,532 run); counting with a continuation 5,331; second-record helper on the 5,160 layout 5,207 (7 bits more).
- shop: the usual loop shape on the 6,044 layout 6,065 (3 bits more, alignment took it back).
- escrow (2nd and 4th in the table): no new program made.

## Carries over
1. A loop's end value and its hit handler can be one argument. 2. A search that returns the rest of its list can be called again. 3. Skipping one element: `#tailList`, not a second case. 4. Each `$` costs 19 to 26 bits depending on where it falls: check pads.py.

One sweep that priced many files (about two minutes) ran outside slot.sh while on battery, against rule 2.
