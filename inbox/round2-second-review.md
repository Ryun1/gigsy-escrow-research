# Second review of the Round 2 escrow (escrow2, changed version)

**Verdict: I found no way to break the changed contract. It's fit to offer as the basis for a safer one, using the readable version, but it isn't a drop-in replacement.** Before it's offered, correct three comments in the source and add Aiken tests (it has none). Before Gigsy switches to it, the app needs changes, or bounties already locked drop out of its reach.

No transaction I tried let the poster out early (other than by paying another key of their own), moved ADA without the poster, or counted one payout twice in the same transaction. All of this ran locally; nothing was sent to a network.

## Findings

### High: none

### Medium 1. Switching contracts strands existing bounties in the app
Run: `bun candidates/r2-review2/migrate.mjs` (the app's own `escrow.ts`, unedited, with the new contract swapped in)

| Step | Result |
|---|---|
| Lock a new bounty | works |
| Award or refund a new bounty | fails: the app still sends the old redeemers |
| Award or refund a bounty locked before the switch | fails: "Escrow funds not found on-chain" |

`escrow.ts` knows only one contract address. The ADA isn't lost, because the poster can still build the transaction another way, but the app can't.

**Fix:** keep the old contract and address for old locks, and choose by where the lock sits. For the new contract, awards use Lucid's `kind: 'self'` redeemer and refunds use a fixed number such as 999. The challenge scripts and `test-escrow.mjs` need the same change.

### Medium 2. The compact version doesn't run in the app
Run: `bun candidates/r2-review2/app.mjs`

- The app ships Lucid 0.4.27. The compact version failed all 12 awards and all 12 refunds there ("Default Function not found - 88").
- It also fails in Lucid 0.8.9 with the default evaluator. It needs an evaluator set to protocol 11.
- The readable version worked in every setup, once the redeemers were changed.

**Fix:** offer the readable version. It costs more: 25,274 lovelace per award against 9,702, by the project's pricing.

### Medium 3. Three comments in `escrow2.ak` say too much or too little
- **"No other contract can count the same payout"** is true only within one transaction. A badly designed contract can still read the payout as a reference input in a later one. I reran the first review's case 6, and the fixed version allows it.
- **"A second wallet of their own"** should be "another key of their own". The poster's own stake key works as the winner, from the same wallet.
- **"The creator signs"** should say the creator must be the first required signer. The ledger sorts signers by key hash, so listing the builder too makes the transaction fail whenever the builder's hash is lower.

### Medium 4. The new contract has no tests
The current `escrow.ak` carries its own Aiken tests; `escrow2.ak` has none. Add at least: script winner, second output, tokens kept, a second redeemer on an award and on a refund, wrong position, negative position, and a refund exactly at the deadline.

### Low 5. Honest awards that work today and won't any more
- **A builder paid at a script address, such as a multisig wallet.** Today's contract pays it; this one refuses (`bun candidates/r2-review2/extra.mjs`). The rule is needed, because a script can hand the ADA straight back. The app doesn't check for this, so the poster would see a raw script error. It should refuse such an address when the builder enters it.
- **A lock that also holds tokens.** The app pays only the ADA, so the award is refused. Pay `utxo.assets` instead.

### Low 6. The two versions differ in one case that can really happen
A late refund with a huge position number (2^63 or more) works in the readable version and runs out of budget in the compact one. At 6,000,000 it still works, but the compact fee rises to about 1.03 ADA. A fixed 999 avoids this. Run: `bun candidates/r2-review2/big.mjs`

### Low 7. Lucid 0.4.27 sometimes refuses to build an award
Finding the lock's position depends on which wallet coins are used. With wallets of only 1.0 to 1.4 ADA coins and collateral lowered to 1 ADA, 3 of 90 awards stopped with "Coin selection had to be updated after building redeemers". It stops safely: none of the 153 awards that were built had a wrong position. With slightly larger coins, all 90 worked in each library. Run: `bun candidates/r2-review2/stress.mjs 90`

### Low 8. An older variant sits beside the fixed files
`fixed-key-only.hex` and `fixed-key-only-readable.hex` lack the one-contract rule on refunds, and their names are easy to confuse. Leave them out of anything shared.

## Limits no on-chain rule here can remove
- **The poster pays another key of their own.** Only a third party's agreement, such as an arbiter's signature, would stop it.
- **The builder's own ADA funds the payout.** The builder must sign that transaction. I submitted one, and the builder ended 0 lovelace better off. Today's contract allows it too.
- **The builder's address can carry the poster's stake key.** The builder controls the ADA; the poster gets the staking rewards until it moves. Today's contract allows it too.
- **A bad datum can lock ADA for good:** no datum, or a creator that isn't a real key hash. With only the deadline malformed, an award works and a refund never does. The app writes valid datums.

## What I checked
- **The files match the source.** `escrow2.ak` compiles to `fixed-readable.hex` and `fixed.src` encodes to `fixed.hex`, byte for byte.
- **71 emulator cases on each version**, from a list written before I opened the first review (`my-attack-list.txt`). 53 had an expected answer and all matched; the other 18 record how odd datums behave, and both versions agreed. Run: `bun candidates/r2-review2/attacks.mjs`
- **The project's own 15 attacks**, with redeemers translated. 14 are refused. The other, "name one winner and pay another", opens because the new redeemer names no winner; the project's fairness check calls it fair. Run: `bun candidates/r2-review2/ours.mjs`
- **120,000 generated contexts**, comparing both versions with the rules written out in Python. The two differed 353 times, always on an address or time range the ledger can't produce. The only looseness that can really happen is in the datum: an extra field, or another constructor number, is accepted by both. Aiken's own evaluator agreed on 1,199 of 1,200 sampled runs; the other was the huge position in finding 6. Run: `python3 candidates/r2-review2/diff.py 60000 11` (then `12`)
- **Limits:** a lock beside 151 other inputs, a lock with 110 tokens, the smallest lock the chain allows, and lock and coin at outputs 2 and 10 of one transaction all work. Run: `bun candidates/r2-review2/limits.mjs`
- **The contract run for another purpose** (mint, withdrawal, certificate) is refused.
- **Preprod today** reports protocol 11 and the same version 3 costs the tests use (read from Koios, epoch 334).

## Compared with the first review
I agree with its two changes, and its results reproduce: prices of 9,702 and 9,097 lovelace, and every case refused that its fix was meant to refuse. Differences:
- It found no difference between the two versions. There is the one in finding 6.
- It warned that the next ledger era's nested transactions could slip a contract past the one-contract rule. In the draft source it saved, that looks narrower: version 3 scripts can't run in an inner transaction, script guards can't sit beside one, and an inner script sees only its own outputs. So an inner contract could run unseen, but I found no way for it to count the outer payout. Recheck when that era is final.
- It didn't cover the switch-over (finding 1), the missing tests (4) or the coin-selection error (7). The comment in finding 3 is still in the source, although it had already suggested better wording.

## What I couldn't check
- A real node, a real Preprod transaction, or real wallets (whether they reorder outputs or add signers).
- The emulator doesn't rerun scripts when a transaction is submitted; they run while it's being built. I checked positions in finished transactions separately (finding 7).
- Votes, proposals and version 1 or 2 scripts beside an award: I reran the first review's cases but wrote none of my own.
- The ledger source: I read the copies the first review saved and didn't fetch them again.
- Byron addresses, and `localUPLCEval: false` in the app's Lucid.
