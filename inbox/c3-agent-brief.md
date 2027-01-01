# Brief for the Challenge 3 contract agents (session 0d26ba, 30 December 2026)

You own ONE of eight small Plutus V3 contracts. Make the cheapest **exact** raw UPLC version of it, and understand every field it reads. Repo: /Users/xxxx/auto-research/gigsy-escrow-research (run everything from there).

## Price
44 a byte + 0.0577 a mem + 0.0000721 a cpu, averaged over the contract's scored transactions (`score:` in `candidates/c3/NAME/rules.js`). So a bit is 5.5 and a machine step 6.93. Only whole bytes count: note the spare bits `price` prints, but **you can only use that number minus one** (the encoding always ends with at least one padding bit). Lowest wins; 1 lovelace is enough.

Builtin costs (lovelace): run = the builtin itself; machine = its node, forces and applications; size = its node, forces and applications in bits x 5.5. Arguments are extra (a variable is 12 bits and a step).
| | run | machine | size |
|---|---|---|---|
| unConstrData unListData unMapData unIData unBData iData bData | 3 to 4 | 14 | 82 |
| headList tailList nullList | 7 to 8 | 21 | 104 |
| dropList | 10 | 28 | 126 |
| mkCons | 7 | 28 | 126 |
| sndPair fstPair | 12 | 28 | 126 |
| constrData | 3 | 21 | 104 |
| equalsData | **75 to 105**, by the smaller side | 21 | 104 |
| equalsByteString, lessThan(Equals)ByteString | 2 | 21 | 104 |
| integer comparisons | 3 to 4 | 21 | 104 |
| addInteger subtractInteger multiplyInteger | 7 | 21 | 104 |
| lengthOfByteString / indexByteString | 2 / 1 | 14 / 21 | 82 / 104 |
| chooseList / ifThenElse / chooseData | 11 / 5 / 9 | 42 / 35 / 55 | 170 / 148 / 214 |
| sha2_256 / blake2b | 23 / 16 | 14 | 82 |
| serialiseData | 193 or more | 14 | 82 |
Sizes in bits: variable 12, lambda/apply/force/delay 4, builtin 11, error 4, unit 10, bool 11, small integer 18, case 5 + 1 a branch, empty bytestring 10 + padding to a byte + 8.
`case` works on constants (protocol 11): on a bool (false first), an integer (picks the branch; out of range fails), a list (cons branch first, gets head and tail; nil second), a pair, unit. A missing branch fails, so `(case [#lessThanInteger a b] X)` goes on only when a >= b, and `(case L (\ x r ..))` refuses an empty list for free.

## What the contract is given
ctx = Constr 0 [tx, redeemer, info].
tx = Constr 0 [0 inputs, 1 reference inputs, 2 outputs, 3 fee (I), 4 mint (Map), 5 certificates, 6 withdrawals (Map), 7 validity range, 8 signers (List of B, sorted, no repeats), 9 redeemers (Map purpose -> redeemer), 10 datums (Map), 11 tx id (B), 12 votes (Map), 13 proposals, 14 treasury amount, 15 donation].
info for a spend = Constr 1 [own reference, Option datum]. Minting Constr 0 [policy]; rewarding Constr 2 [credential]; certifying Constr 3 [index, certificate]; voting Constr 4 [voter]; proposing Constr 5 [index, proposal].
input = Constr 0 [reference, output]; output = Constr 0 [address, value, datum, reference script]; address = Constr 0 [credential, Option staking]; output datum: Constr 0 [], Constr 1 [hash], Constr 2 [datum].
value = Map policy -> Map name -> amount, sorted, lovelace first with policy "" and name "", always there in an output. validity range = Constr 0 [lower, upper], a bound = Constr 0 [kind, closed]; kind = Constr 0 [] / Constr 1 [time] / Constr 2 []; the lower bound is always closed, a finite upper bound always open.
How the judge builds all this: `third_party/Gigsy-round3/scripts/round2/world.mjs` (contexts).

## Exact means exact
The same answer as the organiser's contract (`candidates/c3/NAME/ours.ak`) on every transaction the real ledger allows, whatever the redeemer, when the datum has the described shape. Also for a mint, withdrawal, certificate, vote or proposal: those must be refused. The judge misses certificates, votes and proposals; the tests miss other things too. A difference only possible when the ledger forbids the transaction, or when the datum isn't the described shape, is fine: name the ledger rule. **Never drop a check because the tests miss it.** If a cheaper program is wrong somewhere, keep it as `UNSAFE-*.src` with the reason, and see whether the hole can be closed cheaply.

## Read first
`candidates/c3/BLOCKS.md` (cheapest known blocks), `candidates/c3/SPECS.md`, `inbox/c3-handover.md` (the tools), then your contract's `ours.ak`, `rules.js`, `a.spec` and best `best-PRICE.src`. The notation is at the top of `lab/uplc.py`. `inbox/HANDOFF-w-ideas.md` lists what a week on the escrow taught.

## Tools
- `F=x.src; .venv/bin/python lab/r2/tohex.py $F; .venv/bin/python lab/c3/c3.py price lab/c3/work/NAME.json ${F%.src}.hex`: price, bits, spare bits, steps, in a second.
- `lab/c3/moves.sh NAME FILE.src --check`: price and number of wrong answers.
- `lab/c3/any.sh NAME FILE.src`: the full check. It must exit 0 before you call anything passing. (The escrow also needs `candidates/y11/verify.sh FILE.src`.)
- **The Mac is on battery at 17%. Don't run searches (go.sh, moves.sh without --check, climb.py, build.py, refill.sh): another session runs those on the layouts you hand over.** One process at a time. `ROUND3_DRAFTS` must be unset.

## Rules
- Write only in `candidates/c3/NAME/w-0d26ba/`. Scratch files go there too. Don't edit lab/, other folders or existing files, don't delete anything, don't commit.
- Post nothing anywhere, send nothing to any outside service.
- Don't spawn agents. You hold the ar claim named in your prompt; don't close it, the orchestrator does.

## What to do
1. Take the present best apart: a table with every node group, its bits, its steps on each scored transaction, its cost in lovelace, and what it's for. Find where the money goes.
2. For every field and structure touched (and those nearby that aren't), ask what else could give the same fact more cheaply: another field holding the same thing, an order or uniqueness the ledger guarantees, a value already in hand (a tag, a leftover list, a bool, a unit), a comparison of a bigger whole or of a smaller part, building the expected thing instead of taking the actual apart, a failure that comes for free.
3. Design at least three really different layouts by hand, not small changes to the best, price each, and polish the good ones. Then do the bits: spare bits, argument orders, what a loop returns, what is inside or outside a loop (weigh by how often it runs in the scored transactions), eta-reduced helpers, sharing.
4. Attack your own best: list each check in ours.ak and say what in yours enforces it, then each purpose and why it's refused, then odd ledger-possible shapes (empty lists, several locks of this contract, reference scripts, a staking part, negative or huge integers, zero, long lists and the budget of 16.5M mem and 10G cpu, redeemers of any shape).
5. Write `memo.md` in your folder: the cost table, the facts about each data structure that helped or didn't, every layout with its price and why it won or lost, the exactness argument, and the layouts worth a machine search (paths).

Reply with at most 25 lines: best passing price and path (or none), the near misses with what they lack, the two or three facts that would help other contracts, and the paths worth searching. Say plainly what you didn't check.

## Keep it light (30 December, 18:35 UTC)
Four sessions share 8 cores. Keep every check, but prefix commands with `nice -n 10`, price many files in one process (`c3.py price DUMP a.hex b.hex ..`), run `moves.sh --check` only within about 150 of the best and the full check only on files that beat it. Hand in with `lab/c3/keep.sh NAME FILE.src 0d26ba "why nothing but a spend opens it"`.
