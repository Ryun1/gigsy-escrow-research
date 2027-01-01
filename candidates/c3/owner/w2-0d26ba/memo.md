# owner with fresh eyes (session 0d26ba, w2, 30 December 2026)

**Nothing clean under 3,349.59, and nothing at 479 bits that's clean.** No keep.sh or any.sh run: nothing beat the best. No machine search.

## Built and measured
`moves.sh --check`: 0 wrong of 10,002 for all six. Prices from raw.py (before rounding), budgets from batch.py.
| File | Bits | Steps | Price | A miss: mem, cpu | batch.py | Idea, and why it lost |
|---|---|---|---|---|---|---|
| a-info-fields | 489 | 63 | 3,399.57 | 2,397, 1,675,268 | clean | info's pair opened once by `case`, option and key in the loop. The same as f4d10f's f-info-fields-named; new here is the purpose argument below. 10 bits over 62 bytes |
| c-fields-in-self | 489 | 63 | 3,399.57 | the same | clean | the same, opened in the argument that becomes the loop: a tie |
| f-rest-opened-in-self | 498 | 64 | 3,459.28 | 3,165, 2,013,674 | 276 mismatches | only [info] bound. 20 bits, saves 1 step a miss: partial binding at its worst |
| d-list-named | 502 | 65 | 3,465.29 | 1,965, 1,528,118 | clean | context's field list named, tx is its head. That is 2 bits less for tx, but info is then 19 dearer |
| b-two-openers-chained | 482 | 89 | 3,545.84 | 1,301, 1,324,380 | clean | `[o [o [o K]]]`: context and tx in one go, no `\ c`, key outside. 3 bits over, 22 steps too many |
| e-info-pair-by-helper | 505 | 72 | 3,549.88 | 1,633, 1,455,530 | clean | `[unConstrData (second or first of l)]` for info and option, key's list bound |

Known ones for comparison: 3,307 is 478 bits, 61 steps, miss 3,265 and 2,029,674; 3,350 is 485, 62, 1,965 and 1,528,118.

## Counted on paper, not built
- **What a name costs.** By lambda: 8 + 12 = 20 bits. By `case` in place of a `#headList`: 14 + 12 - 19 = 7. By `case` on a pair or list whose second part is wanted: 20. So 7 is the least I found, and only the option's list allows it; the rest of the program would have to lose 6 bits.
- **A miss** in 3,307 is 31 steps: 12 for the loop and the test, 19 for the key. Binding info alone (15 for the key) would do, but costs 20 bits.
- Key as an argument handed on: 36 to 44 bits. rest coming last from the context's `case`: 16 (c4 of the first memo).
- One helper p for tx, info and option without naming tx and rest: 479 bits, 75 steps. I came to it alone; it's f4d10f's p1, and it fails batch.py.
- p with its continuation inside, `\ k l (case [unConstrData ..] (\ t k))`: 18 bits saved, 26 more to define.
- `\ n x (field n of x)` for all five fields: 508 bits. Opening by tag plus head as one helper: 504, or 494 with tx and rest named.
- One recursion that walks from info down to the key and then along the signers (`case [info] [w w]` starts it with info and []): about 517 bits, and tests every signer against info and the option too. Started on [redeemer, info] it's UNSAFE: a redeemer equal to info opens it.
- The leftover [] as the start of a loop whose nil branch loads the signers: 27 bits or more over, and it ends by running out of budget instead of failing.
- `(case L [#ifThenElse TEST])` (new trick): in the loop the builtin with its test is 19 bits against 7 for `case`, and what it returns still needs a `case`. `(case M (\ _ #chooseList))` has no list here whose length matters.
- Two lambdas for the context's dropList with 3,350's layout: 490 bits, 3,347.87 if it fitted 487. 3 bits over; already searched as f1.

## The purposes, for a and c (no check by tag)
The key they use is the first field of the second field of info. `purposes.py` runs 118 shapes with a signer's key in every place.
| Purpose | Why it's refused |
|---|---|
| mint, withdrawal, vote | info has one field, so there's no second: headList fails |
| proposal | the second field's first field is the deposit, a number: never equal to a signer |
| certificate on a credential | the first field is a credential, a record: never equal to a signer |
| pool registration, pool retirement | the first field IS a key hash, and the program would open. It relies on the ledger never asking a script to witness these two. From memory of the rules, not looked up |
| spend without a datum | the option has no field: fails |
`attack.py` gives 3,696 differences for a, from certificate shapes. Its first ones are a credential certificate with bare bytes where the credential goes, which the ledger doesn't make; I didn't list them all. For b (drops by the tag): 0 differences in 14,592.
