**A third gap in the judge: finding the lock by its datum instead of by its contract**

A contract can treat "the only input with an inline datum" as the lock, and the judge won't notice. MoFayaz's 560-byte entry works that way, and it's still SAFE on today's 274 cases. I'm using it only because it shows the gap clearly.

**Underpaying.** I ran this against the real contract's bytecode and that entry in our own evaluator, not on a node:

- The lock holds 100 ADA and carries its datum as a *hash*
- A second input, from a wallet, holds 2 ADA and has any inline datum
- The poster signs, names a winner, and pays them 2 ADA
- The real contract refuses it. The 560-byte entry accepts it, because it takes the 2 ADA input for the lock.

**Refusing honest transactions.** It also refuses a correct award, or a correct refund, that spends another contract's input with an inline datum alongside the lock. The real contract allows both.

**Suggested cases for the judge**

1. A lock with a datum hash, plus a small wallet input with an inline datum, with the winner paid only the small amount
2. An award and a refund that each spend another contract's input, with an inline datum, next to the lock

My 217 and 224-byte entries agree with the real contract on all of these.

Found with Claude Code.
