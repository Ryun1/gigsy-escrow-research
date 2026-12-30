# Round 2 design: safer than Round 1, 9,336 lovelace (164 bytes)

Not a Round 1 entry: it follows different rules, so the Round 1 judge would refuse it. Not posted. Not audited.

## The hole it closes
Round 1's contract only refuses a second lock of its *own*. Two different contracts can both count the same payout. Shown in the judge's
emulator: Round 1's contract and a second contract with the same rules each held 100 ADA, and one 100 ADA payout opened both. We don't know
whether that is how MoFayaz and ItsDaveB got in; neither has published how.

## The rules (`candidates/round2/aiken/validators/escrow2.ak`)
- Award: the poster signs; this is the only contract the transaction runs; the first output pays exactly what was locked, tokens included,
  to someone who isn't the poster.
- Refund: the poster signs; the transaction can only be valid after the deadline.
- The redeemer is the lock's position among the inputs. Past the end means a refund. The contract checks the position, so a wrong one fails.

## Why it is cheap
| Rule changed | What it removes |
|---|---|
| Only contract in the transaction | the search for a second lock (1,255 lovelace in Round 1) |
| Position given, then checked | the input search |
| Winner is the first output | the output search and the winner's address in the redeemer |
| Poster is the first required signer | the signer search |

With no search left, the recursion goes too.

## What it gives up
- An award can't share a transaction with any other contract, and can't settle two bounties at once (Round 1 couldn't do that either).
- The poster must be the first required signer listed. The ledger sorts them, so the app should list only the poster.
- The winner gets exactly the locked value; extras need a separate output.
- The app must change: redeemer, output order, one signer.
- Still open, as in Round 1: a poster can pay a second wallet or a script of their own. Fixing that needs an arbiter or the builder's agreement.

## Checked
- Judge's emulator with real transactions (`emu.mjs`): award 9,336, refund 8,663; 21 of 21 good transactions allowed, 22 of 22 attacks refused.
  The readable Aiken version gives the same answers at 505 bytes and 26,110.
- 100,000 random transactions against the readable version (`fuzz2.py`): 0 differences, 14,346 allowed.
- Every check removed in turn (`mut4.py`): each one caught, 45 to 812 times.
- The one-contract rule needs every script run to have an entry in the transaction's redeemers list. Read in cardano-ledger master
  (Babbage `transTxRedeemers`, used by Conway for V2 and V3): it copies the whole redeemer map, whatever the script's version. Native scripts have
  no redeemer, but they can't check payouts either. Master also mentions nested transactions for a later era; recheck the rule then.
- Not checked: a real Preprod transaction, or an outside review.

Golfed source `candidates/round2/hand4.src`, compiled `hand4.hex`. Optimiser runs in `candidates/round2/so/`.
