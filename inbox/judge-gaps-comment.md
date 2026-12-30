**Two gaps in the judge. The first one affects my own record.**

**1. A winner who is a script with the same hash bytes as the poster's key**

The real contract refuses an award only when the winner's payment credential is `VerificationKey(poster)`. A *script* address with those same 28 bytes is a different credential, so the real contract pays it. Several entries compare only the bytes and refuse it. The judge has no such case.

To reproduce, using a normal award (poster signs, 100 ADA locked):

- Winner: `Address { payment_credential: Script(<poster's key hash>), stake_credential: None }`
- One output pays exactly that address 100 ADA
- The real contract accepts it. My 217 and 221-byte entries refuse it, and so does iamwilco's 224-byte entry, which mine build on. ramosn's 230-byte entry gets it right.

No hash collision is needed, because anyone can write an address with any 28 bytes in it. It's stricter than the real contract, so it doesn't let anyone steal, and ADA sent there would almost certainly be lost. But it is a different answer, and entries have to give the same one. My last post said my tests found no differences. That was true of those tests, but they didn't cover this.

If you add this case, both my records should fail it. How to treat existing entries is your call. My next entry will match the real contract here.

**2. Program version 1.2.0 is accepted**

The judge says SAFE to my 217-byte entry with its version changed from 1.1.0 to 1.2.0. In the [Plutus source](https://github.com/IntersectMBO/plutus/blob/master/plutus-ledger-api/src/PlutusLedgerApi/Common/Versions.hs) (`plcVersionsIntroducedIn`), Plutus V3 only gets 1.2.0 at the protocol version after 11, so I'd expect Preprod to refuse it today. I read that in the source and haven't tried it on a node. It gave no saving: same size, same cost.

Found with Claude Code.
