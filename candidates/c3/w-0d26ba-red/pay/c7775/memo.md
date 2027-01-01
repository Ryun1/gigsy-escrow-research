# Attack on counter best-7775.src (30 December 2026)

No hole found that the ledger allows. Nothing ran on a node. sha256 of the hex text 001f5ae7964c96a873ce89bb1267007e83979a0f1f42483a52db2ff623b0f036.

Trace, with what waits at each point:
- `W x` binds the address or reference, the other fields, and drops one waiting argument: the info list's [] in the first search, our input's empty rest in the second. Then k and the list.
- First search. A miss drops that input's [output] and goes on with the rest of the list. Nothing else waits. The end gives k, the info's closure, with nothing to apply it to: a function, refused by V3. A hit: k gets the option and [], opens the datum, and `\ n _ _ r _` takes exactly n, [], [], [our output] and the other inputs. No datum: `case []` fails.
- Second search, for an output to us. The end gives G's closure, again with nothing waiting: refused. A hit: `\ val _ r` takes our value, our other fields and the output's fields; the rest of the outputs waits, whatever the datum or script, since they are inside one list.
- The value test gives an error, or #headList on [datum, script]. Then the pick by the redeemers: the new number, or a list, on which unIData fails. The difference has to be 1.
- Last search, with k = unit. A miss drops one again. A hit applies unit to our value: error. The end is unit with nothing waiting.

Results in `out.txt`: `attack7775.py 15000 a CASES`, then `scalus.mjs CASES`.
The one difference in the run is an info the ledger can't make: tag 0 (a mint) with a spend's two fields. A second one, tried by hand: an option with tag 5 around our datum. Ours opens both, the organiser's refuses. The opener ignores tags, as in 7,937 and 7,859. A mint's info holds only a policy id, and no other purpose's first field can equal an input's reference.
27 of 27 mutants caught. Three refuse everything, so they're weak evidence: the ones where a hit drops or repeats what waits.

The contexts file isn't kept (43 MB); the command makes it again. The grids set the outputs exactly, without a change output, so amounts don't always balance; neither program reads anything that shows it. Not covered: as in `../s5946/memo.md`.
