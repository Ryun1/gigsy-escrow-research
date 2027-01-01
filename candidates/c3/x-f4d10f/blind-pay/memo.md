# blind-pay: shop and swap

Prices are from `moves.sh --check`. Every layout below had 0 wrong of 10002. "Opener" = a function that turns a Constr into its field list.

| Layout | shop | swap | Why it won or lost |
|---|---|---|---|
| c: no opener, nested cases | 7112 | - | fastest first version, but 1013 bits: opening is written out six times |
| d: b with the lovelace taken out by hand (unMapData, head, sndPair) | 7204 | - | 298 dearer than b, so the Value builtins win |
| a: opener takes a Data, uses sndPair | 6906 | - | sndPair costs about 12 a call; `(case pair (\ _ f f))` is 3 bits longer and cheaper |
| b: opener takes a list and opens its head, uses sndPair | 6906 | - | the head call moves into the opener |
| `v/case-*`: b with `case` in place of sndPair, a loop over (output, rest), ctx's tag as the 0 | 6805 | 7039 | |
| `x/`: address and amount joined by `(case eq false LE)` | 6757 | 7039 | the datum price is only read for an output at the right address |
| `y/`: the same with the Data opener | 6745 | 7053 | level with the list opener |
| `x/*-k*`: tailList bound to a name | 6739 | 7039 | 7 uses: about 2 bits dearer, about 3 steps cheaper |
| `z/`: the opener is a case branch, loop over (output, rest) | 6641 | 6921 | saves a headList per opening |
| `q/`: the same, loop over a list | 6610 | not run | `(case l v)` in the loop too |
| **g: q with the redeemer count checked after a payment is found** | **6593.5** | **6900.3** | shop: the first empty bytestring lands with 1 bit of padding instead of 5 |
| gk: g with tailList named | 6664 | 6930 | crosses a byte, and spoils shop's padding |
| h: g with the opener written out in the loop | 6680 | 6967 | fewer steps, more bits |

Best: `shop-g.src` (911 bits, 114 bytes of program, 160.5 steps) and `swap-g.src` (974 bits). shop has no spare bit: the next byte needs 8 bits. swap needs 7.

## The two ideas
1. **The opener as a case branch.** `v = (\ h _ (case [#unConstrData h] (\ _ f f)))`, used as `(case LIST v)`: opens the first element without headList, for 2 bits more a use and 15 fewer in the definition. An empty list fails by itself.
2. **Join two tests through a constant.** `(case (case eq false LE) NEXT unit)`: 18 bits for "and", one copy of NEXT, and the second test isn't run when the first fails. With `lessThanInteger` turned round it's `true`, which moves the amount to after the empty bytestrings. Moving whole pieces across the empty bytestrings (the redeemer check has this freedom) picks their padding.

## swap
Everything carries over. Only the amount test differs: policy, name and amount come out of the datum inside the loop, after the address matched.
Other ways with the Value builtins, worked out on paper only, because the notation has no insertCoin, scaleValue or Value constants:
- `valueContains V (insertCoin policy name amount empty)`: about 16 bits longer than lookupCoin plus a comparison.
- shop as `valueContains V (scaleValue price oneLovelace)`: about 1 bit shorter, but valueContains costs about 60 against 22 for what it replaces.

Also worked out on paper only: a general "search a list with this test" function that also walks to the datum (longer by about 60 bits), and choosing the field by the Constr tag (info is tag 1 and the datum is its field 1; some and datum are tag 0, field 0). The tag trick is right but costs 35 bits to save 19.

## Why they're exact
- Spend: script info is `[ref, Some datum]`. Tail, open, open gives the datum's fields. No datum: None has no fields, so opening an empty list fails.
- Mint, withdrawal and vote have one field in the script info: its tail is empty and the case has no branch for that, so it fails.
- Proposal: field 1 is the procedure, whose first field is an integer, so unConstrData fails.
- Certificate: field 1 is the certificate. If its first field is a bytestring, unConstrData fails. If it's a credential, that gives one field, a hash: an output's address is never equal to a bytestring, so no output is accepted and the loop runs off the end and fails. (A delegatee or an amount is never the first field.)
- One redeemer: the tail of the redeemer map must be empty, otherwise `error`. It's checked before the only `unit`.
- One payment by itself: each output is tested alone and nothing is carried over. The loop has no branch for an empty list, so no match means failure. It has no limit on length.
- Address: equalsData on the whole address, stake part included.
- Amount: lookupCoin gives 0 for a missing token. The policy is 28 bytes and the name at most 32, as described, so it never fails on them. unValueData needs sorted keys without zeros, which is how the ledger writes an output's value.
- The redeemer is never read, so a hostile one changes nothing.

## Not done
- `any.sh` was stopped halfway when the coordinator asked. For shop-g its "other uses" part had finished (all 6916 refused). For swap-g it hadn't started.
- The final check is keep.sh: see the end of this file.
- I tried to delete my own old variants once; `rm` was refused, so they're still in `v/`. `keep.sh`'s text was read, no `best-*` file was.

## keep.sh results
- shop-g: **the full check never finished.** keep.sh was ended from outside (exit 143, SIGTERM, no output). Not run again, as the machine is overloaded and the rule is one run. It passes the 10002 quick cases and refused all 6916 other uses; the judge with extra seeds is still to do.
- swap-g: "about 6900 and right on the quick tests, but we have 6822: not kept", exit 0. So the full check was skipped, and its other uses are argued above but not tested. That line is how I learnt the 6822; I haven't seen the program.
