# Attack on counter best-7859.src (30 December 2026)

No hole found. Nothing ran on a node. sha256 of the hex text 772607ac076c53f81799a61aedbed3e6fbde2e5d1b15d92efe9f8fd3ae108ef6.

Trace: unit comes only from `[G unit]` at the end of the outputs, built only when the subtraction gives exactly 1, and that needs both picks. Value changed: the pick is [reference script], a list, and unConstrData fails. Second redeemer: the pick is the rest of the datum's fields, a list, and unIData fails. No datum has no fields, a hash gives bytes. A second output to us applies unit to a value. For other purposes no input matches and the result is a function, which V3 refuses.

`out.txt` has the results of `attack7859.py 15000 a` and `scalus.mjs`: 25,323 contexts, 10,293 of them on scalus, 0 different; 19 of 19 mutants caught.

The grids set the outputs exactly, without a change output, so amounts don't always balance; neither program reads anything that shows it. Not covered: as in `../s5946/memo.md`.
