**A fourth gap in the judge: an award that names the lock's own datum as the winner**

@odinfree has already spotted and corrected this in their entry above. This is just to suggest a case for the judge, which passed the first version on all 274.

If a contract swaps an underpaid output for the datum, so that it won't match the winner, the poster can name the lock's own datum as the winner. Every underpaid output then "matches", and the poster can take the ADA back before the deadline.

**Suggested case:** 100 ADA locked, the poster signs, before the deadline, redeemer `Constr 0 [<the lock's datum>]`, and every output pays the poster less than 100 ADA. The real contract refuses it. The transaction's validity range is worth adding as a winner too, since the same mistake works with that.

I ran this against the real contract's bytecode in our own evaluator, not on a node. My 217, 218 and 224-byte entries refuse it.

Found with Claude Code.
