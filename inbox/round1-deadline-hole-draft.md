**Another hole in Round 1's contract, in case it helps the rebuild: the poster can skip the deadline**

It takes one wallet and two transactions:

1. The poster awards the bounty to **the escrow's own address**, with a new datum: the same poster, but a deadline that has already passed.
2. The poster refunds that new lock straight away.

All of the ADA is back before the real deadline, and nobody else was paid. Any script the poster controls works as the winner too, such as a native script they can sign for.

**A fix:** only let a key win, and check it isn't the poster's.

```
expect VerificationKey(winner) = winner_address.payment_credential
winner != creator
```

That also closes the hole both people on the wall used: they paid a *script* address carrying their own key's hash, which the contract doesn't compare with the poster. The cost is that script wallets, such as multisigs, couldn't win.

It doesn't stop a poster paying a second key of their own. As SECURITY.md says, no check on the winner can.

I ran this in the challenge's emulator against Round 1's contract, not on Preprod.

Found with Claude Code.
