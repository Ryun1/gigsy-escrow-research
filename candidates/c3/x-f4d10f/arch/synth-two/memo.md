# Two-of-three from nothing: a search over loop programs

RESULTS_HERE

## What counts as right

The organiser's contract counts the keys in the datum that are among the signers and wants two or more. The datum is described as three different keys; the ledger gives the signers sorted, each once. So: accept exactly when at least two of the three keys are among the signers. Strangers can stand anywhere among them, and the keys can be in any order relative to the signers, because the datum isn't sorted. Datums with a repeated key, or with more or fewer than three, are outside the description. Our 5,087 answers like the organiser's on every list of up to three keys, also with repeats; on lists of four it differs (96 cases refused that theirs opens, 141 opened that theirs refuses, all out of the described shape).

The search tests every program on every list of up to five different signers out of three keys and three strangers, in every order. A find is then written out in full and has to pass `check.sh`: moves.sh --check, batch.py, batch_row.py 0, 1 and 2, people.mjs, and `attack.py` (5,236 cases of my own: strangers, orders, any three of seven people as keys; then odd datums for information).

## How it works

The price splits in two, so the search does too.

1. **Openings** (`loopdp two-of-three`, `table.sh`, `core/open.txt`): my copy of the sibling's search, taught to stop as soon as both lists are at hand. It gives the cheapest openings for each pair (how often the keys' list is asked for, how often the signers'), so digging the signers out again for every key is one of its choices (first row of the table below). `junk.py` makes the openings that leave one or two values waiting on the stack, as Ennyw's does.
2. **Loops** (`core/`, `core2`): takes a program with holes and runs it on the three scored transactions. A hole is filled only when the run reaches it, and what's done with a value (apply it, take it apart, choose by it) is only decided once the value is known. So every choice is checked at once by what it does. Everything written and every step run is priced, and a branch that can't come in under the limit any more is cut.

Every price includes the rounding to whole bytes, with the best opening for that core.

## Controls

| Control | Result |
|---|---|
| Old controls for owner and time-lock (`control.sh`) | all found again |
| Two-of-three with main, the miss and the hit open (shape K-g01r-h01r) | finds 5,086.71 (5,086.73 measured), nothing else up to 5,088 |
| The find written out by `whole.py` | 5,086.73, 686 bits, 0 wrong, clean batches: the program we hold |
| Same core with the next opening | 5,088.46, 681 bits: `best-5089.src` |
| Signers dug out per key | 5,207.70, 674 bits: `w4-0d26ba/c1.src` |
| Known cores (`known.sh`): 5,116, k4, u6, d6, t6 | right, each at its price |
| Ennyw's 5,074, and UNSAFE-v6 | rejected, as they should be: the first refuses valid spends, the second opens too much |
| Bounds on and off (`sound.sh`) | the same right programs both ways, 6 small starts, up to 5,230 |

## The bounds, and which are only argued

A shape's search is cut by a lower bound, so a bound that's too high would hide a winner. What each one says:

- **Comparisons.** Any program needs at least 8/3 on average. With the keys' loop outside it's 13/3, with 8/3 reads of the signers; with the signers' loop outside 12/3, with 6/3 reads of the keys. Argued by going through the three scored transactions, not proven by machine.
- **The first comparison** (`--first`), **from one comparison to the next in the inner loop** (`--glue`) and **by way of the outer loop** (`--extra`): counted by hand from the shape's own text. A function call costs its name, its arguments (two at a time at best, when a case hands over a list's two parts) and one step for each further name.
- **`--body`**: after a hit the next comparison that's needed has a new outer cell, so every inner round follows a miss and costs at least what the miss does, as far as it's written (`least`).
- **`ge`**: every run ends with a hit, which costs what's written there.

They're tight: 5,087, 5,116, k4, u6 and t6 meet them exactly, with a limit 0.01 over their price (`control2.sh`). That control caught one bound that was a step too high while I was making them.

## What the class covers

- One comparison in the text, on bytes. Each of the two lists asked for in one place. Everything else is names, calls, function literals, cases on lists and on the comparison, `unit`, and failing.
- **K and S shapes** (`shapes.py`, 144): two nested loops, keys outside or signers outside. Each function gets up to two more values, before or after its cell, and may leave its list's rest unnamed. Main, how the inner loop begins, the miss and the hit are all open. A list, a function or any value may be handed on changed to the next round.
- **L shapes** (`shapesB.py`): the outer function takes a list instead of a cell, with up to two more values, with or without a branch for the empty list.
- **J shapes**: one knot `(\\ l k [(case l k) k])` shared by both loops.
- O (the inner function made once, outside the outer one, and handed the key) and F (one function for both loops) are written down in `nOF1.txt`.

## What it leaves out

- Two or more comparisons in the text, and equalsData. With 13/3 comparisons equalsData saves 30 bits (165) and costs 191 more to run, so it needs a program with fewer comparisons.
- Function literals written out as an argument, `[f (\ a ..)]`: `--lits 1` allows one, the main sweep allows none. Literals as the result of a branch are in.
- Counting (a number that's added up), filtering one list by the other, and builtins on lists other than case: `--rich` allows headList and tailList, not searched.
- Values that keep one kind only: a name that's a list in one round and a function in another is not tried (Ennyw's kind of trick; `--nosort` allows it).
- Helpers shared between the openings and the loops. Helpers inside the openings never pay: 1,450 sets tried, the best 81 dearer.
