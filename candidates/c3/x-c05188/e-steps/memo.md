# Escrow: d6b counted step by step (session c05188, e-steps, 31 December 2026)

**No find.** Start: `e-pairs/d6b.src`, 10,182.00, 1,460 bits, run 2,042.0. It needs 18.0 less over the two paths together, at up to 3 bits more. The smallest change I found that saves that much costs 20 bits.
Measured = fractions/price.py and check.sh (17,418 cases). Counted = by hand. No verify.sh, batch or full check.

## Where the run goes (`tr.py FILE.src` traces every term; full output `trace-d6b.txt`)
A step is 6.92. Steps are of the machine, lovelace includes builtins.
| Part | Award: steps, lovelace | Refund: steps, lovelace |
|---|---|---|
| start, argument, W and O bound | 8, 61.1 | 8, 61.1 |
| O's body, 10 steps and 3.6 a call | 9 calls: 90, 663.5 | 7 calls: 70, 510.0 |
| W's body, 19 steps a call and its test's builtin | 3 calls: 57, 698.6 | 1 call: 19, 215.8 |
| from the context to the last `case` | 52, 373.2 | 52, 373.1 |
| last comparison | 80.5 | 3.2 |
| `(case fs AWARD REFUND)` without what O and W do in it | 72, 655.6 | 13, 104.8 |
| second value (tag, map, deadline, poster's key) | 16, 130.0 | 20, 153.3 |
| **Sum** | **295 steps, 614.4 of builtins, 2,662.6** | **182 steps, 155.5, 1,421.4** |
- Every search hits on its first entry, on both transactions. A miss is never paid for, so work moved into the miss branch is free of run.
- #equalsData is 64.8 and 1.97 a unit of the smaller side: own reference 98.2, payment 204.5, signature 80.5, winner against poster 80.5. That's 463.7 of the award's 614.4.
- #dropList's constant 6 costs 0.85 of its 9.5. #headList 7.84, #tailList 7.73, #unConstrData 3.6, #unMapData 3.6, #unIData 3.3, #constrData 3.4, #mkCons 7.1.
- **Paid on a refund and thrown away:** #unMapData (2 steps and 3.6, 17.4 in all), the head of the redeemers (in proving the signature), `\ _`, and `closed`. **On an award:** `bnd` only, a lambda.
- Against the live program: the award is equal step for step. d6b's refund has 3 steps more and 4.3 less of builtins, 16.4.

**The ties (e-left's `d-*`, `orders.txt`):** ctl, all-end, info-end, info-later, dl-late, range-first and datum-inside have the same counts on each path, 295 and 182 steps with the same builtins. They only change the order, so none has a cheaper step to offer by itself.

## Changes, by saving
Change against d6b. Run is the average of both paths.
| File or idea | Bits | Run | Award / refund | |
|---|---|---|---|---|
| w-tied-once: W's knot tied at the let | +29 | -41.5 | -83.1 / 0 | measured, right |
| w-self: W handed to itself at each call | +41 | -41.5 | -62.3 / -20.8 | measured, right |
| key-as-bytes: winner against poster by #equalsByteString | +30 | -22.1 | -44.1 / 0 | measured, right |
| the signature by bytes, `(\ s [#equalsByteString [#unBData cre] [#unBData s]])` | +50 | -23 | -23 / -23 | counted |
| value-by-tail: own value by #headList of #tailList | +20 | -20.4 | -40.7 / 0 | measured, right |
| UNSAFE-list-picks: `(case LIST (case fs ..))`, no map on a refund | +15 | -9.1 | -0.8 / -17.5 | measured, **lets out 154**: an award with tag 1 |
| UNSAFE-list-picks-null: the same, #nullList as its end | +14 | -5.5 | +6.4 / -17.4 | measured, the same 154 |
| map-late: #unMapData under tag 0 | +20 | +1.7 | +20.8 / -17.5 | measured, right |
| headlist-named | +8 | 0 | -13.8 / +13.9 | measured, right |
| let-by-constr: W and O bound by `(case (constr 0 W O) ..)` | +13 | 0 | 0 | measured, right |
| hit-reads-deadline: the search's #headList reads redeemers or deadline, picked by tag | +60 | +29.4 | | measured, right |
| tail taken after the tag, `[#tailList [(case tag #unMapData (\ _ D)) M]]`, D the datum's whole list | 0, and D must be had whole | refund +11 | | counted |
| second value is field `tag` of [poster, deadline] | +35 or more | | | counted. Tag 1 with a winner then gets "not equal" and passes, so the tag needs a proof of its own as well |
| deadline by #headList in the branch, tag 1 gives `false` | +10 | +7.4 | refund +14.8 | counted |
| argument order and size in #equalsData | 0 | 0 | | it charges the smaller side |

## W's knot in part (asked by the coordinator)
Six of W's 19 steps tie the knot: `[(\ p [p p]) (\ s ..)]`.
| Form | Bits | Steps |
|---|---|---|
| once per use | 0 | today's form |
| at the let | +29 | 6 less a call, 6 once: 12 less on the award, 0 on the refund |
| W handed to itself, `[W W test raw]` | +41 | 3 less a call: 9 and 3 |
| tied loop on (head, tail) under a wrapper that opens the list | +36 or more | 0: the test is handed over again each time |
| loop on an opened list, callers open it | +64 | the signers come raw off the stack and need a lambda |
**No partial form comes near 3 bits.** The 29 is all in the miss branch: `(case t [s s])` is 46 bits, because the test is already caught inside. Tied outside the test, the loop has to be given the test again and a raw list, `[s s test [#listData t]]`, 75. Which search uses it doesn't matter: all three on the award go round once, and a tie used by one search saves nothing.
Untied on the first round (only the miss ties it) needs the loop's body twice, or a name for it, which is w-self.

## A fact for other contracts
`(case (constr 0 a b c ..) F)` against `[F a b c ..]`: steps 2 against one an argument, bits +13, +10, +7, +4, +1 for 2 to 6 arguments. It wins run from 3 arguments on, a step for each. The escrow has no function given more than two that are ready together.

## Why it stays here
- Bits cost far more than run here: the best exchanges give 1.0 to 1.4 of run a bit, and 3 bits must bring 9.
- One lambda off both paths would give 13.8 of the 18.0 and 4 bits back. e-left closed those.
- The refund alone would need #unMapData gone (17.4) and 0.6 more, for 3 bits. Moving it costs 20, for the lambda that gives the map a name.

## Machine
Repair tool with `--fast` (it then keeps a longer equal part if it runs cheaper), each part allowed 3 bits more, on three ties (`fast.sh`, `fast.txt`). Whole parts 12 to 60 bits: 95 of 95 complete on each. One piece kept, 12 to 48 bits: datum-inside 145 of 155, range-first 147 of 158, dl-late 126 of 130. Nothing.
**No control passed:** mine (`control.txt`, find O again from d-sndpair) stopped at its time limit before it reached O. So this is weak evidence. d6b itself was run by f46f26 (BLOCKS.md, 15:30 UTC), so I didn't repeat it.

## Not checked
- The counted rows. Frames other than d6b and its ties.
- That nothing is left is an argument over these places, not a proof.

## Files
`tr.py` (tracer), `build.py` (all variants, `table.txt`), `orders.py` (`orders.txt`), `fast.sh` (`fast.txt`).
