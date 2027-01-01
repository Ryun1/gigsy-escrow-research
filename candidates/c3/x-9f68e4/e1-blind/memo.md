# E1, blind designer, escrow

**Verdict: no find.** Best exact layout: `l10.src`, 10,636.17 before rounding, 1,521 bits (193 bytes), 252.5 steps on average. The best known is 10,288.57 with 1,471 bits: I'm 347.6 dearer, 308 of it bytes (193 against 186) and 40 run.

Designed from ours.ak, rules.js and the price list. I also opened tool scripts in lab/c3 (moves.sh, cases.py, c3.py, the head of escrow_cases.py), listed the functions of lab/r2/engine.py (its folder is off limits for reading; only names and signatures) and used its interpreter for my own case checker, and the header of prof.py. No other program was read. `prof.py all` also showed me the best's bits, steps and run, not its code.

## Measured
All rows are `moves.sh --check` on 14,046 cases. Bits and price are measured.

| File | Price | Bits | Wrong | Structure | Part to blame |
|---|---|---|---|---|---|
| l4.src | 11,438.02 | 1,642 | 3 refused (datum constructor other than 0, outside the described shape) | opener `case (unConstrData d) dropList`: drops as many fields as the tag, so a script winner fails by itself | loses `own` and the start time, which sit under tag 1; every value named |
| l6.src | 11,077.00 | 1,554 | 0 | opener that hands head and tail to a waiting function: the program itself is `[O [O K]]`, with no outer lambda | sndPair in the opener |
| l7.src | 10,956.16 | 1,557 | 0 | l6, pair opened by `case` | wallet check through the payment found |
| UNSAFE-l8.src | 10,660.30 | 1,526 | 6 let in | the credential's tag builds NoDatum | hole: `Constr 0 [script address, H]` makes "datum hash H", so a script can be paid |
| l9.src | 10,759.54 | 1,541 | 0 | l8 mended with dropList on the credential | the final comparison |
| **l10.src** | **10,636.17** | **1,521** | 0 | each branch hands back a function waiting for the signer that was found: award `equalsData hash`, refund `\_ ..` | the three lets 304 bits, the way in 289 |
| a11.src | 10,675.85 | 1,528 | 0 | split on the tag, not on the field list; credential's tag used for both zeros | two openings of the field list, +22 against 15 saved |
| b11.src | 10,860.28 | 1,572 | 0 | search answers unit; the payment search sits inside the input test | turning unit into true and back |
| c11.src | 10,782.29 | 1,543 | 0 | a "first field" function, hash read from the payment found | the extra function doesn't pay with 4 uses |

`verify.sh l10.src`: passed every quick check (0 of 143,416 wrong; refund batches 511 against the reference's 340).
Machine tidy (`moves.sh`, 200 to 240 s) found nothing on l9 or l10. On l7 it found 10,857.4, which l9 and l10 beat. The run on a11 didn't happen: slot.sh was on hold (battery). b11 and c11 weren't tidied either.

## Ideas that paid (bits counted by hand, the sum agrees with the measured size)
1. The lower bound's closure is always True = `Constr 1 []` = None. So the tail of the lower bound's fields is the list `[None]`, the end of the expected payment: no constant. NoDatum is `constrData tag t`, t being what follows the winner, so "exactly one field" is checked for nothing. About -35 bits.
2. Opener in waiting style, `O k d`, and `[O [O K]]` as the whole program. About -40.
3. Branches that wait for the signer. The search result is forced and is the creator, so nothing is named. About -14.
4. `\_ headList` as one shared function: second of a list by `case`, first field by `case (unConstrData d)`, and "do this, then take the head". About -15.

## Counted by hand only, all losing
Paths as lists of numbers (steps); an opener taking a list (+4, more steps); lists instead of head and tail (+57); search with the equality inside (+8 to +38, inputs need a view); own reference from the redeemers map (+23 to +49); refund's tag as an index into `[creator, deadline]` (+25 to +40).

## Not checked
Judge and full run (candidates/y0/run.sh); keep.sh not run, as nothing is below the best. Point 1 of the ideas rests on how the ledger builds the interval; every test context agrees, but I checked no ledger source.

## What would have to change
58 bits: 1,463 bits with l10's run (2,144.2) would be 10,284.2, just below the best. Parts at their floor in this family: search 190, opener 87, way in 289, redeemer count 75, input search plus value 159. One of them has to vanish, not shrink.
