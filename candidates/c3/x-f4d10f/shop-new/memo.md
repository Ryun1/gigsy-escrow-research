# Shop with the picked-element trick, 30 Dec 2026
**Find: `g00-v-as-let-le.src`, 5,946 (5,945.07 before rounding), 788 bits, 158.5 steps, against 5,990.** Kept by keep.sh as candidates/c3/shop/best-5946.src (full check). The idea is from ../swap-new/memo.md and isn't public.

## Every use of the trick
| Where | Picked when there's one redeemer | Picked otherwise | What fails on it |
|---|---|---|---|
| `(case val (case REDEEMERS (\ _ #chooseList)))`, val is the output's fields after the address | the value (Data) | the fields after the value (a list) | #unValueData, which wants Data |

It's always used before `unit`: `unit` is a branch of the comparison, the comparison needs the lookup, and the lookup needs unValueData. An output with another address never reaches it, and goes on to the next one; an empty list of outputs fails. An empty redeemers map fails in `case`.

## Why nothing but a spend opens it
The purpose's fields are dropped by its own tag. Only a spend leaves the datum option; a mint leaves its policy, which unConstrData refuses; the others run out of fields.

## Next byte: 783 bits
- 786 is the least of 192 orders (mk2.py; q0 to q9). The padding of the two empty strings is 1 bit above its least.
- The guard on the price in place of the value has the same size. The guard on the outputs is 14 bits dearer.
- Refill of 12 to 48 bits from 786 found nothing. Two of those runs shared a log by mistake, so count it as done once, not twice.
