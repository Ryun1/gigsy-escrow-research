# Q35: review of the Round 2 contract (escrow2)

**Verdict: safe with changes. Don't propose it as it stands.** A poster can still get the ADA back before the deadline with one wallet and two transactions, and two refunds in one transaction break one of the project's four published promises. Two small rule changes fix both. A poster paying another key of their own stays open, and no on-chain rule here can close it.

**Recommended rules:** (1) the winner must be a key, never a script; (2) "only contract in the transaction" applies to refunds too. Award 9,336 → 9,702 lovelace, refund 8,663 → 9,097, 164 → 172 bytes.

The compact and readable versions agreed on every case below, so "allowed" and "refused" cover both unless stated. All runs are local: the judge's emulator at protocol version 11 (the version Preprod reports today). No transaction was sent.

## How to rerun (from the repo root)
| Command | What it shows |
|---|---|
| `bun candidates/r2-review/attacks.mjs candidates/r2-review/fixed.hex` | every numbered case, on compact, readable, Round 1 and the fixed version. `ONLY=1` picks cases by prefix, `WHY=1` prints the failing script |
| `python3 candidates/r2-review/datum_diff.py` | odd datums, positions, redeemers, addresses and purposes, compact against readable |
| `bun candidates/round2/emu.mjs candidates/r2-review/fixed.hex candidates/r2-review/fixed-readable.hex` | price of the fix. It reports two "wrongly refused": the double refund, which the fix refuses on purpose |
| `python3 candidates/r2-review/fix_check.py 60000` | the fixed compact version against its readable version and the original |
| `bun candidates/r2-review/app_lib.mjs` | the contract in the Lucid version the app ships |

## Findings

### 1. High: the poster can take the ADA back early by "awarding" it to a script (cases 1, 1b, 1c)
Seen in the emulator with submitted transactions:
1. The poster awards 100 ADA to the escrow's own address, with a new datum: same poster, deadline 0.
2. The poster refunds that new lock. All of it is back before the real deadline.

It also works through an always-true script (1b) and through a native script the poster signs for (1c). **Round 1's contract allows all three.** By its code, the challenge bot (`fair.mjs`) would call the first transaction fair, because the output isn't the poster's hash.

- **Fix:** require a key: `expect VerificationKey(winner) = paid.address.payment_credential`, then `winner != creator`. All three are then refused.
- **Refusing only the escrow's own address isn't enough:** 1b and 1c would still work.
- **Cost:** +366 lovelace on an award. Script addresses, including multisig wallets and DAOs, can't win. The app should say so when a builder enters one.

### 2. High for this challenge, harmless to users: two late refunds in one transaction (case 14)
Promise 4 in `CHALLENGE.md` is "One transaction can't empty two locks". Escrow2 checks for a single contract only on awards, so a poster can refund two expired locks together. I ran the bot's own check on that transaction: "One transaction emptied more than one lock." Round 1 refuses it. Nobody loses money, but anyone could claim a break with two locks of their own.

- **Fix:** move `expect [_] = tx.redeemers` above the award/refund split. No extra bytes; +82 lovelace on a refund.
- **Cost:** refunds go one per transaction, as in Round 1, and can't share one with another contract.
- **Or** reword promise 4 and change the bot. I'd change the contract.

### 3. High for the write-up: the draft describes the wrong hole
Both Round 1 breaks are readable on-chain (`3808c7d9…56ed3`, `e9cc9261…16f66`). Each paid 5 ADA to a **script address whose hash is the poster's own key hash**. Round 1 compares the winner with `VerificationKey(creator)`, so `Script(creator)` passes. Case 1e repeats it: Round 1 allows it, escrow2 refuses it.

- Neither break used two contracts sharing a payout, which is the hole `round2-design.md` and `round2-proposal-draft.md` lead with. That hole is real in the emulator, but it isn't how either of them got in.
- The posters didn't get that ADA back. Spending it needs a script that hashes to their key hash, which nobody can realistically find. Both outputs were still unspent when I checked. The bot calls it broken because no other hash was paid.
- **Fix:** lead with the credential mix-up, and credit MoFayaz and ItsDaveB with finding it.

### 4. Medium: the compact version doesn't run in the app's current Lucid
The app ships `@lucid-evolution/lucid` 0.4.27. Its built-in evaluator stops with "Default Function not found - 88" on the compact version, so the app can't build an award. The readable version works there.

- **Fix:** upgrade Lucid and pass it an evaluator that knows protocol 11, as the judge does (0.8.9 with scalus). `localUPLCEval: false`, which asks the chain provider instead, may also work; I didn't test it.

### 5. Medium: "nothing else can count that payout" is too strong (case 6)
A different contract can read the winner's output as a reference input in a **later** transaction. I built one (`aiken/validators/receipt.ak`): one 100 ADA payout opened escrow2, then released 100 ADA from the second contract to the poster. The fixed version allows this too. That second contract is the badly designed one, since a payment proof should name its bounty.

- **Wording to use:** "No other Plutus contract can run in the same transaction, so none can count the payout there."

### 6. Medium, known limit: another key of the poster's own (case 1d)
It doesn't need a second wallet. Paying the poster's own **stake key** used as a payment key is allowed, and any other address key from the same seed phrase would pass the same check. The fix doesn't change this. Only a third party's agreement would, such as an arbiter who signs. Say "a second key of their own", not only "a second wallet".

### 7. Low: the poster must sort first among required signers (cases 8, 8b)
If the builder is also listed and their key hash is lower, award and refund are both refused. Which one sorts lower is luck. Nothing is stuck: rebuild with only the poster listed.
- **Fix:** in the app, call `addSigner` for the poster only.

### 8. Low: the winner's output is only partly checked (cases 2, 3, 3b)
- The builder's payment key with the **poster's stake key** is accepted. The poster would earn the staking rewards until the builder moves the ADA, and the builder's wallet may not show it.
- A datum or a 6,000-byte reference script on the payout is accepted. The builder can still spend it, but spending a large reference script costs a higher fee.
- Paying a script with no datum can strand the ADA. Fix 1 removes this one.
- Round 1 allows all three. **Fix:** the app should pay the exact address the builder gave, with nothing attached.

### 9. Low: position quirks (cases 4, 5, 5b)
- A negative position acts as 0. It still has to pass every award check, so it's harmless.
- After the deadline, a past-the-end position is a refund even if the app meant an award: a transaction paying the builder 2 of 100 ADA went through. Before the deadline the same mistake is refused.
- A position inside the list is never a refund, so a refund built with "number of inputs" fails if the wallet then adds one.
- **Fix:** in the app, use Lucid's `kind: 'self'` redeemer for awards and a fixed 999 for refunds. A huge number costs more, because `dropList` is priced by its size.

### 10. Low: exact value means no top-up (cases 10, 10b, 12)
- A plain payout fitted even for a lock at the smallest ADA allowed (1.07).
- If that small lock's payout also carries a 100-byte datum, Lucid raises the ADA to the minimum and the award is refused. The app's 2 ADA floor and a plain payout avoid it.
- Any output placed before the payout is refused, so the app must add the winner first. Lucid puts change last.

## Checked and found fine
- **One redeemer means one Plutus contract.** Read in cardano-ledger master (`ee2f7091`, 24 Dec 2026; copies in `candidates/r2-review/ledger/`):
  - `hasExactSetOfRedeemers` (Alonzo Utxow, called from Conway's) refuses a missing or extra redeemer for any non-native script.
  - `getConwayScriptsNeeded` covers spending, withdrawals, certificates, minting, votes and proposals.
  - `transTxRedeemers` copies the whole map into the V3 context, whatever each script's version.
- **The same rule, run (case 7).** An award was refused beside a V1, V2 or V3 spend, a V1, V2 or V3 mint, a V2 or V3 withdrawal, a V3 certificate, a V3 vote and a V3 proposal guardrail. Each has a control, a late refund beside the same script, which the original contract allows, so the refusal comes from the rule. Aiken's own `tx simulate` agreed on three of them (V2 mint, V3 mint, V2 withdrawal; readable version).
- **V1 scripts** can't run beside an inline-datum lock at all; I tested them with a hashed-datum lock.
- **Native scripts** can share an award (tested with a mint). They have no redeemer, and they can't read outputs.
- **Anyone but the poster:** no transaction without the poster's signature moved a lock.
- **Compact against readable:** no difference in the targeted cases.
- **Datums:** missing or badly formed ones lock the ADA for good, as a missing one does in Round 1. If only the deadline is bad, an award still works and a refund never does. An extra field or a different constructor number is accepted.
- **Other shapes:** hashed datum, 60 different tokens, pointer stake part, and output 10 sorting after output 2 all behave.
- **The fix:** 60,000 random transactions, 0 differences from its readable version, nothing newly allowed. Everything newly refused had a script as the first output or didn't have exactly one contract. In `emu.mjs` it allows 20 of 21 good transactions (the other is the double refund) and refuses all 22 attacks.

## Is there a simpler rule?
Not one I'd swap in. Tagging each payout with its lock's reference would let awards share a transaction, and would close finding 5 for contracts that check the tag. It needs a datum on every payout and more code. The two changes above are smaller.

## Not checked
- A real Preprod transaction, or real wallets (Lace, Eternl, Vespr). I didn't test whether they reorder outputs or add signers.
- The ledger itself: the rule was read in source and run in two script evaluators, not on a node.
- **The next ledger era.** In the same source, a draft adds transactions inside transactions. The V3 context there is built from the outer transaction's redeemers only, and I saw no check in that file (`Dijkstra/TxInfo.hs`) that refuses inner ones. The one-contract rule could miss a contract there. Recheck before that era goes live.
- Collateral beyond the emulator's defaults, and Byron addresses.
- The fix has had only this review. It needs its own before it's proposed.

Files: `candidates/r2-review/` (`fixed.src`, `fixed.hex`, `fixed-readable.hex`, `aiken/validators/escrow2.ak`). `fixed-key-only.*` has fix 1 without fix 2 (9,702 award, 9,015 refund). `out/attacks.txt` is the last full run.
