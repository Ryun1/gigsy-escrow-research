# Toolbox for a trick-aware, shape-blind designer (X11, X12)

You get facts and tricks, never a program. Value = 5.5 lovelace a bit + about 6.9 a machine step + builtin costs. Every fact here was tested or read in the ledger's source.

## Costs
Bits: var 12, lam/app/force/delay/error 4, builtin 11 (headList, tailList, dropList, mkCons, ifThenElse, nullList 15; chooseList 19, all with their forces), case 5 + 1 a branch, constr 13 + 1 a field, small integer 18, unit 10, bool 11, `(data HEX)` 10 + 1 to 8 padding + 16 + 8 a byte. Bytes are rounded up: score with the real pricer.
Steps: one for each app, var, lam, case, constant, builtin and force evaluated.

## Ledger facts (always true in a V3 context)
- Context fields: transaction, redeemer, purpose. A spend is Constr 1 [own reference, Just datum], or None if there's no datum. Mint, withdraw and vote have one field; certify and propose start with an integer.
- Transaction fields in order: inputs, reference inputs, outputs, fee, mint, certificates, withdrawals, validity range, signers, redeemers map, datums, id, votes, proposals, treasury, donation.
- An input is Constr 0 [reference, output]. An output is Constr 0 [address, value, datum, script]; the datum slot is Constr 0 [] (none), Constr 1 [hash] or Constr 2 [datum]; the script slot is Constr 0 [hash] or Constr 1 [] (none). An address is Constr 0 [credential, stake]; a key is Constr 0 [hash], a script Constr 1 [hash].
- The range is Constr 0 [lower, upper]; lower is Constr 0 [bound, closed], where closed is ALWAYS Constr 1 [] (the same Data as "no script"); bound is Constr 0 [] or Constr 1 [time]. So the tail of the lower bound's fields is always exactly [None].
- References among inputs are unique. The redeemers map holds exactly the scripts that run, so it's never empty while we run.
- A lock may carry a stored script and may be a datum-hash lock. A datum can have any constructor tag (the reference ignores it), extra fields, and a negative or huge deadline.

## Every check is needed (proved with a counterexample each)
poster signed; winner is a key; winner isn't the poster; redeemer tag 0 with exactly one field, or tag 1 with none; one redeemers entry (award only); own input by whole reference; the whole payment compared; start strictly after deadline (refund only, no start fails).

## Places where a check costs almost nothing
- The constructor number of the expected payment, or of its datum slot: must be 0 to match a real output.
- `dropList tag fields` used as `case (unConstrData x) dropList`: removes tag-many fields, so a later headList fails when the tag is 1 on a one-field record.
- A list as the subject of `case L bad good`: only [] reaches `good`; a non-empty list applies `bad` to its head and tail. An integer subject 1, or true, also reaches `good`. So one `case` can judge a boolean, a list and a number.
- A search whose test returns a list: [] counts as found. So a nested search that returns "whatever must be empty" makes that emptiness check free.
- `chooseList A B dead` = B when A is empty, else dead; its arguments may simply be waiting on the application spine. `dead` can be any Data already at hand: `case` on Data fails.
- `ifThenElse BAD x` as a branch of `case map`: gives the first entry when BAD, the remaining entries when not.
- `[constrData 0-valued-tag extra]` as "no datum" proves `extra` is empty, ONLY if that tag is proved 0 elsewhere. Otherwise it's a hole: `Constr 1 [winner, hash]` pays with a datum hash.
- Running off the end of a list, a missing case branch, unIData on non-integers, constrData on a negative number: all fail for free.

## Mechanics
- `case L f` hands head and tail to f; leftover arguments wait on the spine for whatever the body returns. A hit in a search can return an identity, a bare builtin such as headList (which eats the next waiting argument), a value passed in, or a tail.
- `\k x. case (unConstrData x) (\_ fs. case fs k)`, partly applied to k, is itself a case branch or a continuation, so it chains.
- The smallest known loop: `case (unListData raw) [(\q. q q) (\s h t. case (test h) (case t [s s]) HIT)]`, 186 bits to define, 254 with three uses. No smaller one exists with one test and one list opened a round.
- Swapping the two arguments of equalsData moves the padding of a later Data constant.
- Comparing serialised numbers is NOT order-preserving for negatives. dropList with a hostile count blows the budget. Interpreters for packed paths, arrays, Value builtins and byte builtins all lost badly.

## What comparisons cost (added 00:45 UTC)
equalsData is the dearest thing on a priced award: about 200 lovelace for a whole output, 98 for a whole reference, 80 for a key hash. A good program spends about 540 on it, as much as 78 steps or 98 bits. equalsByteString is about 2 and unBData about 3, but unwrapping costs bits (unBData + app + var = 27) and steps at each use.
`.venv/bin/python candidates/r3-orch/eqcost.py YOUR-FILE.src` lists every builtin's calls and price per award. Run it only on your own files.
