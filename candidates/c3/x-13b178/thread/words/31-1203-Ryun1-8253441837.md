/cheaper 4 in UPLC

This is @quant-1-tom's [5,001](https://github.com/Ennyw/Gigsy/issues/78#issuecomment-8239183806) design with one `case` moved, so the same price. All credit for it to them.

Two known differences from the reference:
- It opens the list of keys again for every signer who isn't one of the three, so a very large transaction (69 locks with 26 signers, or 16 locks with 112) can run out of budget where the reference still fits.
- If a lock lists the same key twice, the reference lets that one person open it and this doesn't. The contract asks for three different keys, so that's outside its rules.

5858010100299375400322001488c8c8c9269937586ae864dd500248d5ec24020800a0023001222293371e6eb8004dd7001ce400a6008009229001980380300032001149bac937546ae864dd54801495d0aaf612574298008009
