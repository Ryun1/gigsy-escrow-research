# Drafts for the coordinator's search (paths from candidates/c3/x-c05188/e-blind2/)
All measured with check.sh, before rounding. Written blind: no escrow .src, memo, BLOCKS, TEAM or ESCROW read. None is under 10,260 yet; they're here because the layouts differ.

| File | Price | Bits | Wrong of 17,418 | Layout |
|---|---|---|---|---|
| B2.src | 10,346.06 | 1481 | 0 | One search, called three times, always hits with `#headList`. The signature search gives the redeemers map, the input search the locked output, the payment search the winner's key. "One redeemer" is proved while opening the winner: `[o (case MAP (\ _ #chooseList)) w]` |
| D2.src | 10,358.90 | 1488 | 0 | Payment tested inside the input search: the input search hands back the winner's key, the payment search opens the winner's address. 1 bit over a byte |
| B.src | 10,358.90 | 1488 | 0 | As B2, but "one redeemer" is proved while opening the locked output. 1 bit over a byte |
| B3.src | 10,358.90 | 1488 | 0 | As B2, but "one redeemer" is proved while taking the winner's key. 1 bit over a byte |
| D.src | 10,358.45 | 1495 | 0 | As D2, value taken by `case` |
| A.src | 10,502.04 | 1513 | 0 | The search takes what a hit returns as an argument. Payment inside the input search; the empty rest of the redeemers map is the payment search's answer, so it proves "one redeemer" and "found" together. 2 bits over a byte |
| C1.src | 10,663.44 | 1551 | 0 | Keyed search for signer and payment, the input walk a loop of its own |
| Z1.src | 10,321.84 | 1484 | 0 | B's searches with a new ending: the last case wants index 1, an award returns the empty rest of the redeemers map, a refund its own tag 1: `(case EQ zm)` and `(case LTE t)` under `(case X error unit)`. 5 bits over a byte |
| Z2.src | 10,321.84 | 1484 | 0 | Z1's ending with the payment inside the input search |
| E1.src | 11,441.15 | 1725 | 0 | No opener at all; runs for 1,849, the least of all |
| m3-ending-by-path.src | 10,317.52 | 1487 | 0 | Made after reading d6b: d6b's payment with Z1's ending, each path returns what it still has to prove. No spare bits |
