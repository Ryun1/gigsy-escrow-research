# Rival entries for secret, owner, time-lock: parts compared with ours (session 0d26ba, 30 December 2026)

Nothing under our bests. One part is worth keeping: **ramosn's opening of a record with two lambdas**. On time-lock it lands one bit short of a win.
Prices before rounding come from `raw.py NAME FILES`. `grid.py` (owner, secret) and `tl.py` (time-lock) write every combination tried here.
Usable bits before the next byte: secret 2, owner (3,350) 2, time-lock 4, two-of-three (5,087) 1, swap 1, counter 4, shop 0, escrow 0.

## Parts that differ
Bits and lovelace are against our way of doing the same job; lovelace leaves out the bits.
| Part | Who | Bits | Run | New? |
|---|---|---|---|---|
| open a tag-0 record `(case [#unConstrData x] (\ _ f (case f (\ a r ..))))` for `(case (case [#unConstrData x] #dropList) (\ a r ..))` | ramosn, owner | +5 | -1.72 | the form was known (owner b2, f1), but not tried on time-lock |
| head as `(case X (\ h _ ..))` for `#headList`, on info and option | iamwilco, quant, ramosn, secret | +7 each | -0.92 each | known |
| loop: `\ s x (case T (\ r (case r [s s])) (\ _ unit))` | ramosn, owner and time-lock | +4 | 0 | known, never better than naming r once |
| loop tied inside the branch: `(case L [(\ g [g g]) STEP])` | quant, owner and time-lock | 0 | 0 | a tie; other start for a search |
| `[(\ g c BODY) G]` for `(\ c [(\ g BODY) G])` | ramosn, Ennyw, quant, time-lock | 0 | 0 | a tie |
| a miss hands on `unit` or `(\ _ error)` instead of the function itself | Ennyw, owner and time-lock | -2, -4 | - | **wrong**, see Holes |
| tag checked by `case`: `(\ t (case t error #tailList))` | ramosn, secret | +27 | +19.7 | known |
| context tag checked: `(\ t (case t #tailList))` | quant, secret | +18 | +13.9 | not needed |
| option by its own tag: `[#headList (case O #dropList)]` | Ennyw, ramosn, secret | +15 | +22.5 | known (l11) |
| opener `(\ k x ..)`, chained four deep from `(case [#tailList r] [o [o [o K]]])` | iamwilco, time-lock | 707 in all | 139 steps | known (p1 to p4: 686 bits, 136 to 145 steps) |
| `[error 0]` as filler to reach 47 bytes | iamwilco, secret | | | 331 bits and 2,319.50 without it |

## Transplants
- **time-lock**, ramosn's opening on the context (`time-lock/ctx1-dat0-last-in-head.src`) or on the datum (`ctx0-dat1-..`): 704 bits, 120 steps, 12,618 mem, 4,242,216 cpu, 5,037.92. 90 bytes hold 703 bits. **With one bit less it's 4,993.92, so 4,994.** 0 of 10,002 wrong in moves.sh --check. On both: 709 bits, 5,036.20. With quant's loop: the same. With the head as a case too: 711 bits, 5,037.00.
  By hand I didn't find the bit. Tried on paper: the info from the named fields, `(case f (\ _ g))`, with the transaction as `[#headList f]`: 703 bits by count, but a step more and a headList for a dropList, so about +6.
- **owner**, 24 combinations of opening, place of the datum, loop, tie and leftover list. Best that passes batch.py: 3,349.59 (485 bits), four ties. Two-lambda opening with the datum outside: 490 bits, 3,391.87 (3,347.87 if it were 3 bits less). Everything at 62 bytes reads the key in the loop and fails batch.py.
- **secret**, 50 combinations: best 2,233.33, twice (check inside or outside the `case`: a tie).

## Key outside the owner's loop, under 487 bits: argued, not proved
3,307's program is 478 bits. A name for the key costs at least a lambda (4), a use (12) and a way to bind it: an application (4), so 498; or `case` on [key], 22 more, so 500; or naming the datum's fields and `#headList` inside, 498. Threading it through the loop: 514. Naming a one-element list by `case` pays for itself only where a `#headList` goes, which is what 3,350 does with the option (+7). None of the rivals has another way.

## Secret, builtins outside the model: argued from the types, nothing run
floor.py knows unConstrData, headList, tailList, dropList, fstPair, sndPair, unBData, sha2_256, equalsByteString. For the others in protocol 11:
- **Take (tag, fields), (head, tail) or a list:** constrData and mkCons put back what `case` took apart. listToArray with indexArray needs two forced builtins and a number for a headList. chooseList, nullList, listData, chooseData lead nowhere near the element.
- **Compare bytes:** what would pay is a test that's false, 0 or fine only when the bytes are equal: it saves `error` and a branch, 5 bits, and then a `case` for a headList fits (319 bits, about 2,232.4). lessThan and lessThanEquals are one-sided (UNSAFE-hash-not-less). xorByteString with countSetBits gives 0 for equal bytes but costs about 25 bits more, net. No builtin fails on unequal bytes; the signature and curve ones need keys or points; lookupCoin and valueContains need a value.
- **Return unit:** none.
So 2,234 stands as far as I can see.

## The same as ours
- quant's secret 2,234 (317 bits): our program, with the `case .. error unit` inside.
- iamwilco's and quant's owner 3,307: our batch-gap/3307 (arguments of equalsData swapped, or the loop tied elsewhere).

## Holes (nothing posted)
- **Ennyw, owner 3,328 and time-lock 5,126: only the first two signers count.** Spend with a right datum (and a start late enough), signers [A, B, owner] in sorted order: the organiser's opens, theirs refuses. `holes.py`: right for 0 or 1 before the owner, wrong from 2 on.
- **quant and iamwilco 3,307, ramosn 3,349, owner: big batches.** By batch.py, for example 72 owner locks spent together with 67 other signers, 4,824 places before the owners in all, about 12,700 bytes: the organiser's fits 10G cpu, quant's and iamwilco's need 10,000,027,368. 472, 472 and 468 such batches. Sizes are counted, not serialised.
- Time-lock of ramosn, quant, iamwilco: no difference in odd.py, no batch. Secret: no difference on any ledger-possible case of attack.py; most differ on impossible shapes only, as ours does.

## Not checked
any.sh or keep.sh on anything (nothing was under our best); their older entries' sources in Rust, Ada and so on were read only in part and never run; no machine search.
