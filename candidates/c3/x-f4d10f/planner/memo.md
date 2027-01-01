# Planner: opening the script context as an exact problem (Q131, 30 Dec)

`fast.py NAME` prints the least plan for a template in contracts.py, over 341 helper sets (named builtins, 27 helper chains, two openers). Prices are measured by our own engine; the moves are in moves.md. `plan.py` is the slower search over whole sets of names, and `sweep.py` runs it.

## Is the model right?
- Predicted against measured price before rounding: equal to about 0.7 lovelace on every plan I compared without `$`. With `$` it's off by up to 7 bits, the padding of a bytestring, which the model leaves out.
- fast.py and plan.py gave the same least price on secret, owner and time-lock. On the bigger templates I only have fast.py's answer.
- fast.py leaves out: a tag named in one record and used as a number in another, and splitting one record's names between a loop and the code round it.
- **Not done as asked:** I didn't predict all eight best programs of 18:20. It rebuilds secret (2,234), owner (3,370) and escrow (10,301) to the bit and step. For the others it went straight to cheaper plans or to later bests.

## Results. "Least" means for this skeleton and these moves, not for the contract
| Contract | Least found | Bits | Helper | Against the best I saw |
|---|---|---|---|---|
| secret | 2,234 | 317 | none | same program. For run cost alone: secret-run.src, 2,452 at 47 bytes against pad5's 2,454 |
| owner | 3,307 | 478 | none | same price as 0d26ba's, which fails big batches; the bar is 3,350 |
| time-lock:left | 4,996 | 699 | second-record opener | same as 0d26ba's best |
| two-of-three | 5,404 | 746 | none | old loop; the new loops are at 5,116 |
| shop:left | 6,044 | 803 | opener by tag | others at 5,990 |
| swap:left | 6,321 | 862 | opener by tag | same as 0d26ba's d5 |
| counter:left | 8,111 | 1,023 | opener | cl2.src is 7,937 |
| escrow | 10,301 | 1,471 | opener | same as the best |

- **Escrow**: with its present skeleton, no other way of opening is cheaper; the next helper set gives 10,454. A gain has to come from another skeleton. I tried none.
- **Counter**: `cl1.src` and `cl2.src`, 7,937, 995 bits, 265 steps. It's blind-count's l12 with `(case T (\ _ #headList))` for `[#headList [#tailList T]]`, twice: 13 bits and 2 steps each. cl2 also lets the transaction's tail wait for `[#dropList 6]`: the same price. 0d26ba reached the same price separately (W01). The next byte needs 991 bits. An opener with sndPair is 3 bits shorter but, by count, 12 lovelace dearer a call.

## Strange plans
- Opening the purpose before the transaction: no difference, only what's in scope has a price.
- One helper generic over tags (`UG`): loses to the opener by tag (shop 6,269 against 6,044; swap 6,590 against 6,321).
- The tag as the number to drop: only `(case pair #dropList)` was ever chosen.
- Signers from the end, or a suffix list shared through a helper: not modelled.
- The waiting tail: 1 lovelace on counter and shop, when `[#dropList 6]` has to pick it up. With `#headList` it won 109 on time-lock (5,105 to 4,996).
- An opener put straight on the context or a loop's element saves 20 bits and 3 steps over naming it first. That's why openers win in shop, swap and counter.

## Limits
- The solver weighs the scored transactions only. On owner it puts work inside a loop that hits in round 1, and big batches then run out of budget. Give the loop a weight (owner:once uses 9).
- Of my own files only cl1, cl2 and secret-run were run with --check: 0 wrong of 10,002 each. The programs fast.py prints were priced, not checked.
- My first sweeps went over 10 seconds of CPU outside slot.sh.

## Correction by the orchestrator, 30 December 19:06 UTC
The counter kept at 7,937 is session 0d26ba's `counter/w-0d26ba/W01.src`: same design and price as `planner/cl1.src`, terms in another order. W01 passed the full check. cl1 itself passed only `--check` (0 wrong of 10,002). Any summary saying cl1 passed the full check is wrong.
