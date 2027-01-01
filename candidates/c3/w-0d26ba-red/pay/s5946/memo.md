# Attack on shop best-5946.src (30 December 2026)

No hole found when the datum has the described shape. Nothing ran on a node. `shop-5946.hex`, sha256 of the text 3c0ad5601177af10636ce96daad6f47b7bac9afe4b3685e77a5e15a5b5b82fdf.

Trace: `unit` is only the hit branch, behind `lessThanEqualsInteger price (lookupCoin "" "" (unValueData PICKED))`. PICKED is the output's value when the redeemers have no second entry, else the list [datum, reference script], on which unValueData fails. The three empty lists that wait (rest of the option, of the info list, of the context) are taken by `\ seller rest _ _ _`. Misses never read PICKED; no outputs left is a one-branch `case` on [], an error. An empty redeemers map fails too, and the ledger can't make one while a script runs.

Results: run `attack5946.py 15000 b`, then `scalus.mjs cases.txt`. No difference in either run (seeds a and b). 22 of 22 mutants caught; "opener ignores tags" refuses everything, so it's weak evidence.

A gap I found and closed: in the first run every row of outputs was followed by a change output, so a hit on the last output was rarely tried. The mutant "guard only when there is a later output" was caught late because of it. The rows without change close it.

Notes, none possible on the ledger or none of the described shape: an output with 0 ADA written out and a price of 0 (the organiser's opens, ours refuses; an output always holds ADA); a datum with tag 1 (they differ both ways, as for 5,990).

Not covered: a node, Preprod's ledger version, fees, minimum ADA and size of each random transaction, 2 of 11 certificate kinds, 5 of 7 governance actions.
