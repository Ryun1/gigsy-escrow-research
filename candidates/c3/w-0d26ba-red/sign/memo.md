# Attack on owner 3350, time-lock 4996, two-of-three 5116, secret f2-filled (red team, 30 December)

**No hole found in any of the four, for transactions of these contracts alone or mixed with each other.** Beside a foreign script that uses a lot of cpu, owner and time-lock can miss the budget where the organiser's fit (known, numbers below).

Run from the repo: `attack.py answers` (output in answers.out), `attack.py budget` (budget.out), `control.py` (control.out holds the first run). Every context ran on scalus with the organiser's hex and with ours; engine.py gave the same verdict and cost on all of them. Contexts are built as Data, `ok` marks those a ledger allows.

| | contexts | ledger allows | opened by theirs | holes | mutants caught |
|---|---|---|---|---|---|
| owner | 8,791 | 6,960 | 350 | 0 | 5 of 6 |
| time-lock | 12,928 | 10,376 | 526 | 0 | 6 of 7 |
| two-of-three | 7,950 | 7,084 | 2,106 | 0 | 7 of 7 |
| secret | 7,641 | 6,330 | 42 | 0 | 5 of 5 |

secret/best-2234.src also gave no hole on the same 7,641 (its mutants weren't run).

## By hand: what arrives where
What `(case [#unConstrData info] #dropList)` leaves, used by owner, two-of-three and secret: mint [policy], bytes, and the next unConstrData fails. Withdraw (drop 2 of 1), certificate (3 of 2), vote (4 of 1), proposal (5 of 2): []. Spend: [Option datum]; None is Constr 1 [] and headList of its fields fails.
- **owner.** [] fails at `case .. (\ d n ..)`. For a mint d is bytes and is opened only inside the loop; with no signers the loop itself fails first. `[g g]` gets a non-empty list or fails. A step ends in unit, in the next step or in a failure; no function or list can come out. A signer is always bytes, so equalsData with the datum equals equalsByteString for any datum.
- **time-lock.** `g` takes a pair (first field) or a list (second element). On info's fields: mint, withdraw and vote have one field, headList of [] fails. Certificate: the certificate, then its first field, a credential Constr 1 [hash] (a script), dropList 1 leaves [], fails. A key credential would leave [hash] and fail at `headList r9`. Proposal: its first field is the deposit, a number, unConstrData fails. The Option's tag isn't looked at, but None has no fields. The start: no start is Constr 0 [], headList fails. `lessThanInteger start opens` true has no branch and fails; false gives headList, which then takes the signers. The loop: nil has no branch; the answer is unit or a function that gets s at once.
- **two-of-three.** ks fails for everything but a spend with a datum. h returns `m` (the signers after the match) or goes on; both searches fail on an empty list; the last list goes to `(\ _ unit)`. So: two different signers each equal to a key, which is the same as two keys having signed when keys and signers don't repeat. The ledger gives the signers as a sorted set. **Repeated keys differ** ([a,a,b] signed by a: theirs opens, ours refuses), outside the described datum.
- **secret.** Each `case` has error for nil. The inner result is always a bool: false is error, true is unit. A redeemer that isn't bytes fails in both.

## Where they do lean on the ledger (differences on impossible contexts only)
owner, two-of-three, secret open for `Constr 0 [Some datum]` or `Constr 2 [x, y, Some datum]`; time-lock for `Constr 0/3/5 [x, Constr n [datum]]`. A policy is always bytes, a withdrawal has one field, a certificate starts with a credential, a proposal with a number. Owner's mutant "second field of anything" is only different for pool certificates (their first field is bytes), and those never run a script.

## Mutants missed (both the same as the original on every possible transaction)
- owner, "purpose not checked (second field of anything)": differs on 74 impossible contexts only.
- time-lock, "no guard on the tag of what stands for the datum": differs on 8 impossible contexts only, because `headList r9` still refuses a credential.

## Budget
- **No size needed.** For owner and time-lock, each run's cpu as a part of the limit is at most 78.9% / 67.9% of theirs' mem as a part of the limit (up to 200 signers). So a batch that fits theirs can't pass that with ours, whatever its size and whoever owns the locks.
- Any mix of the four, up to 124 signers: at most 99.3% of mem (two-of-three) and about 78.4% of cpu.
- **two-of-three isn't "never dearer".** From 147 strangers between the two keys one lock of ours takes more mem than theirs (6,495 a signer against 6,260). It's safe only because at most 123 signers fit in 16,384 bytes (30 + 101 bytes each). Its memo should say so.
- Dearer in cpu for one lock: owner from 6 strangers, time-lock from 14.
- **Beside a foreign script** (possible, not run with a real one): 39 owner locks, 96 signers, the last owns all: theirs 12,338,703 mem and 3,581,683,638 cpu, ours 7,532,616 and 5,772,201,669, about 14.8 kB. A foreign script that takes 4.23G to 6.42G cpu and at most 4.16M mem fits beside theirs only. Time-lock, 37 locks and 98 signers: 5.09G to 6.39G cpu, at most 4.21M mem.
- batch.py: its sizes agree with my own count by hand, costs are linear, and different owners are covered. It tries one order of the datum and never a third key that signs; I ran all orders and thirds (1,530 arrangements): nothing dearer below 147 strangers.
- Control: owner/batch-gap/3307 in a batch of 48 locks and 105 signers on scalus: theirs 16,497,566 mem fits, 3307 needs 16,563,683 mem and 10.25G cpu, 3350 10,094,247 and 7.74G.

## Not covered
- A real node or a real serialiser: the shapes and sizes are from my knowledge of the Conway ledger and the brief, not from its code. scalus stands for the node.
- Eras after Conway (another context, more than two fields somewhere) and a larger transaction size (two-of-three from about 149 signers).
- The posted form of secret (f2-post.hex, wrapped twice).
- Only small lists and a handful of keys at random; no exhaustive proof, the argument above is by hand.
