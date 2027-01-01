# shop by hand (Q125, session c3-shop-0d26ba, 30 December 2026)

- **5,990**: `shop-5990.src` = `h0.src`, 102 bytes, 799 bits, no usable spare bits, 158 steps. Right on the 10,002 quick cases and all of `attack.py`; handed to keep.sh (see `finds.tsv` for the result). It's near-5990 with its missing bit found: the redeemers check wraps the info list, `(case (case T error [#tailList ri]) CHAIN)`, not the chain, so the last bit of that `case` falls before the empty strings. Same bits, same steps, one byte less. Its hit is just the unit. Ten arrangements reach it (`combos4.py`).
- **6,118, passed the full check** (any.sh, exit 0): `best-6118.src` = `c2.src`, all this session's own. 839 bits, 146 steps.
- **6,000, not through the full check yet**: `cand-6000.src` = `g0.src`, 799 bits, 159.5 steps. Right on the 10,002 quick cases and on `attack.py`. It combines f4d10f's shop-6044 and shop-m with this session's choices. f4d10f's `law/shop-m.src` is also 6,000 (5,999.8 against 5,999.7 before rounding), so g0 brings nothing new in price.

## Layouts (all right on the quick cases)
| Layout | Price | Bits | Steps |
|---|---|---|---|
| base | 6,601 | 927 | 151.5 |
| a1: loop as the branch of `case`, `#dropList` for tag-0 records, `#lookupCoin $ $` | 6,472 | 911 | 140 |
| a2: a1, the amount by walking the map | 6,529 | 918 | 146 |
| a3: one opener for all six records | 6,518 | 891 | 155.5 |
| a4: a1, one list of the transaction's fields named | 6,442 | 903 | 141 |
| a5: a3 likewise | 6,422 | 875 | 154.5 |
| b1: opener takes a list; a miss returns the list, a hit the redeemers' tail | 6,326 | 848 | 157 |
| b2: b1's loop, a1's opener | 6,559 | 913 | 143.5 |
| b3: b1 with the price moved behind the empty strings | 6,282 | 846 | 157 |
| c1: the opener `(\ h _ ..)` is itself a branch, `(case LIST e)` | 6,119 | 839 | 146 |
| **c2**: c1, outputs and rest named together | **6,118** | 839 | 146 |
| c3: c2, one shared miss | 6,125 | 839 | 147 |
| c4: c2, the amount by walking the map | 6,219 | 853 | 152 |
| c5: c2, opener that takes what comes next last | 6,321 | 851 | 162.5 |
| c6: c2, the loop as the branch of `case`, redeemers first | 6,329 | 871 | 151 |
| f4d10f's shop-6044: opener takes what comes next FIRST | 6,044 | 804 | 159.5 |
| d1: that, the outputs' tail bound before the test, info by `(case [#tailList ri] ..)`, outputs handed through | 6,044 | 800 | 159.5 |
| **g0**: that, the loop written in as the branch (from shop-m) | **6,000** | 799 | 159.5 |
| **h0**: near-5990, a hit the unit, the redeemers check round the info list | **5,990** | 799 | 158 |
| near-5990: d1, the loop handed to itself last (from sh8) | 6,034 | 800 | 158 |
| e: the opener hands each continuation itself, `[k k]` | 6,083 | 799 | 171.5 |

`combos3.py` prices 138 arrangements of the last layout together. It's a fixed product, not a search. Twelve reach 6,000 or 6,001.

## Why
- **Opener with what comes next first**, `o = (\ k x (case (case [#unConstrData x] #dropList) k))`: `[o K]` is a branch, so no field list needs a name. It costs 13.5 steps over c2 and saves 40 bits.
- **c2's own trick**, `(case X (\ _ [s s]) unit)`: a miss makes X the whole list (never empty, its first output was just opened), a hit the redeemers' tail. In the o layout it needs the list named, and by my count costs about 15 bits more there.
- **Padding.** The two empty strings align to a byte, so bits before and after them fill separately (`slack.py`). Handing the price first or second moves 46 bits across. A one-branch `case` that encloses the strings has its last bit after them: that one bit is what makes g0 a byte shorter than d1.
- `near-5990.src` was one bit short of a byte, after the strings. `shop-5990.src` closes it.

## Where the money goes in c2 (bits, from `parts.py`)
version and `(\ c` 28, opener 64, context 41, transaction 69, datum 105, loop start 67, loop 57, opening an output 44, address 62, "enough" 38, amount 112, price 46, redeemers 106. `prof.py FILE.src` gives the running cost by kind for each scored transaction.

## The data
- ADA: `#lookupCoin $ $ [#unValueData v]` against the double headList: 14 bits and 6 steps (c2 against c4). It relies on ledger values being sorted with no zero entries, as swap's does.
- `#valueContains` needs the price made into a Value and fails on a negative one: counted at over 100 bits, not priced.
- Address: compared whole. Script or key and the staking part all count.
- "Address equal and enough" as one number: an output to somebody else must count as less than any price, and prices have no lower limit.
- Redeemers: I found no other field that says how many scripts run.
- Tags: the info's own tag is what gets dropped, which is the purpose check. No other use pays.
- Too small a payment can't be an error: a later one may be enough.

## Exactness (h0, and the same for g0, c2, d1, shop-6044, shop-m)
| Check in ours.ak | Enforced by |
|---|---|
| spending, with a datum | info opened by dropping its own tag. Spend (1) leaves [option]. Mint (0) leaves the policy, not a record. Withdrawal (2), certificate (3), vote (4), proposal (5) have 1, 2, 1, 2 fields: nothing left, and a one-branch `case` fails. No datum: Constr 1 [], nothing left |
| exactly one redeemer | the tail must be empty, else `error` (c2: else the loop fails on it) |
| address equal | `#equalsData` on the whole address |
| price at most the ADA | `lessThanInteger ada price` is false (g0: `lessThanEqualsInteger price ada`) |
| any output | both kinds of miss go on; the end fails in `(case r ..)` with one branch |

The redeemer is never read. `attack.py` compares with the organiser's contract on 5,820 more transactions, no difference for h0, c2, d1, d2, d5, g0, g1, shop-6044 and shop-m: six addresses (staking key, script, pointer), prices from -10^30 to 2^200 with 0 and -1, no outputs, a small payment before a good one, split payments, 14 redeemers, two and three scripts, no datum, every other purpose.

Budget (limit 16.5M mem, 10G cpu), h0: 250 outputs 0.62M and 0.50G; 200 small payments to the seller 0.93M and 0.74G; 200 with 100 tokens each, far more than fits in a transaction, 1.38M and 4.64G. It needs more cpu than the organiser's when there are many tokens, and always fits.

Not checked: that real ledger values are always in the order unValueData wants (taken from the brief); nothing ran on a node; no machine search was run.

## Worth a machine search
`shop-5990.src` (the next byte needs 8 bits), `h1.src`, `cand-6000.src`, `c2.src` (another shape).
