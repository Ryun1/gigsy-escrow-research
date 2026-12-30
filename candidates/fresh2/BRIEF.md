# Design the cheapest exact version of a small escrow contract

You are one of three designers working separately. **Your value is that you haven't seen anyone's design.** Work from the repo root, /Users/xxxx/auto-research/gigsy-escrow-research.

**You may open only** the files in `candidates/fresh2/`: this brief, `plain.ak` (the rules, readable), `escrow.ak` (the same rules, as published) and your own folder. Run only the three commands below.
Don't open or list anything else: not `candidates/`, `inbox/`, `docs/`, `lab/`, `state/`, git history, the memory folder, the other designers' folders, or the contest's page. If a memory note or project file already in your context mentions prices or layouts, ignore it, and say in your report what you saw.

## The task
Write a Plutus V3 UPLC program (1.1.0, protocol 11), a function of one Data argument (the script context), that returns unit or fails, and gives exactly the published contract's answer on **every transaction the ledger can produce**. It's a friendly contest on a test network: anyone may post a transaction your program gets wrong. **Exact first, cheap second.** The published contract costs 25,818. The target is **under 11,000**. As a yardstick, that is 190 bytes (1,503 bits at most) with about 283 steps and about 690 of builtin costs (2,640 of run cost in all), or any trade between them. More than ten designers have stopped between 11,040 and 11,500, nearly all with the same few parts, so a good version of the obvious design isn't what is needed.

Price = 44 lovelace a byte (5.5 a bit) + about 6.9 a machine step + builtin costs, averaged over 12 ordinary awards: two inputs with the lock first or last, one signer, the winner's payment first or second, change last. Refunds aren't priced, but may not cost more than 23,535.

## Commands
- `sh candidates/fresh2/tool.sh price FILE.src..`: price, bits, steps. Instant, use it freely.
- `sh candidates/fresh2/tool.sh fast FILE.src`: about 143,000 transactions in a few seconds. One file at a time. "0 WRONG" is wanted.
- `sh candidates/fresh2/tool.sh verify FILE.src`: price, fast, and tests for hostile redeemers, large batches of refunds and large awards. About a minute, so only for your best versions. Read its output; it doesn't stop on a failure.
No searches or enumerations of your own: the machine is busy. This is work for paper and thought.

## Notation
`(\ x y body)` lambda; `[f a b]` application; `(case s b0 b1 ..)`; `(constr n a b ..)`; `(let (x e y e2 ..) body)` nested bindings, in order; `#name` a builtin with its forces included; `(! x)` force; `(~ x)` delay; `12`, `$` (empty bytes), `unit`, `true`, `false`, `error`; `(data HEX)` a Data constant as CBOR; `;` starts a comment.

## What things cost
Bits: variable 12; lambda, application, force, delay, error 4; builtin 11 (headList, tailList, dropList, mkCons, ifThenElse, nullList 15; chooseList 19); case 5 + 1 a branch; constr 13 + 1 a field; true/false 11; unit 10; small integer 18; `(data HEX)` 26 + 8 a byte + 1 to 8 padding. A `let` name costs 8 and each use 12.
Steps: one for each application, variable, lambda, case, constr, constant, builtin and force evaluated.
equalsData is the dearest builtin: about 200 lovelace on a whole output, 98 on an output reference, 80 on a key hash. Others cost a few lovelace to a few tens.

## Ledger facts you may rely on
- Context: Constr 0 [transaction, redeemer, purpose]. A spend is Constr 1 [own reference, Constr 0 [datum]], or Constr 1 [] in second place if there's no datum. Minting, withdrawing and voting have one field; certifying and proposing start with an integer.
- Transaction fields from 0: inputs, reference inputs, outputs, fee, mint, certificates, withdrawals, validity range, signers, redeemers (a map), datums, id, votes, proposals, treasury, donation.
- Input: Constr 0 [reference, output]. Output: Constr 0 [address, value, datum, script]. Datum slot: Constr 0 [] none, Constr 1 [hash], Constr 2 [datum]. Script slot: Constr 0 [hash], or Constr 1 [] for none. Address: Constr 0 [credential, stake]. Credential: Constr 0 [hash] a key, Constr 1 [hash] a script.
- Range: Constr 0 [lower, upper]. Lower: Constr 0 [bound, closed], closed is always Constr 1 []. Bound: Constr 1 [time] when finite, else Constr 0 [].
- Input references are unique. The redeemers map holds exactly the scripts that run, so it's never empty while we run; native-script inputs have no entry in it.
- A lock can carry a stored script, or be locked by datum hash. A datum can have any constructor tag (the contract ignores it), extra fields, and a negative or huge deadline.

## Every one of these checks is needed
Poster signed. On an award: redeemer Constr 0 with exactly one field; the winner's credential is a key and not the poster's; exactly one entry in the redeemers map; the lock's own input found by its whole reference; an output equal to the whole payment (address, value, no datum, no script), at any position. On a refund: redeemer Constr 1 with no fields; a finite start strictly after the deadline; the redeemers map may have many entries.
Redeemers and datums come from hostile people and may hold any piece of the transaction.
**Three facts:**
1. Three lists need searching: signers, inputs and outputs.
2. A refund mustn't walk the inputs. Many refunds can share a transaction, and the budget for all runs together is 16.5M mem and 10,000M cpu: the published contract manages 340.
3. The award's tag must be proved to be 0. A known trap is `Constr 1 [winner, hash]`, paid with that datum hash, when leftover redeemer pieces stand in for parts of the expected output.
Never drop a check because the tests miss it. If one is redundant, name the ledger rule that makes it so.

## Trick sheet (the examples are made up and have nothing to do with escrows)
1. **`case` feeds functions.** `(case xs f)` on a list calls `[f head tail]` and fails if the list is empty; a second branch handles the empty list. On a pair it passes both parts; on a constr, its fields. So `(case xs [f 3])` calls `[f 3 head tail]`: a branch may be a function already given some arguments.
2. **Packing arguments.** `(case (constr 0 a b c d) f)` is `[f a b c d]` in two steps instead of four applications.
3. **Self-application as a loop.** The last item of a list of numbers: `(case xs [(\ s [s s]) (\ s h t (case t [s s] h))])`. The branch `[s s]` gets the next head and tail from `case`.
4. **Bare builtins as branches.** Are both parts of a pair equal? `(case pair #equalsData)`. Put a list back together: `(case xs #mkCons)`.
5. **`case` on booleans and numbers.** false takes the first branch, true the second; a number picks its branch. A missing branch fails. On a boolean, more than two branches fail.
6. **Waiting arguments.** In `[(case flag f g) 5]` the 5 waits and goes to whichever branch is taken, so it's written once. A branch that ignores it needs a `(\ _ ..)`.
7. **A waiting argument that makes one path fail.** `(case [#chooseList spare rest 7] error unit)` passes only when both lists are empty: a non-empty `spare` returns 7, and `case` has no eighth branch.
8. **`#chooseList` as an ending.** `[#chooseList xs a b]` is a when xs is empty, else b. Given fewer arguments it's a function that takes the rest later.
9. **Demanding or ignoring leftovers.** `(case xs error unit)` passes only on an empty list. `(case xs (\ h _ h))` takes the first item and ignores the rest.
10. **A hit that returns a function.** A lookup needn't return what it found. If a hit returns `#headList`, the lookup then takes the head of whatever list waits as the next argument.
11. **A checked value doing a constant's job.** A number that must be 0 can stand where a 0 is needed in something compared later: if it isn't 0, the comparison fails.
12. **Failing for free.** Running off the end of a list, a missing branch, unIData on something that isn't a number: no `error` needed.
13. **Data constants.** `(data 80)` is an empty list and `(data 9f0102ff)` the list [1, 2], as Data. A constant starts on a byte boundary, so moving what comes before it (for example swapping the two sides of an equality) changes the padding by up to 7 bits.
14. **Bytes.** Only whole bytes are paid for: 1 bit too many costs 44, and 7 bits saved may save nothing.

## Your ban
The message that started you names one usual part you may not use. It's there to push you somewhere new, not to be worked around: if your replacement is the banned part under another name, it doesn't count.

## How to work
1. Under the ban, sketch at least five really different organisations, with bits and steps for each part. Compare whole contracts, not parts.
2. Build the best two as whole, exact programs, still under the ban.
3. Put them aside and redesign from zero once more, still under the ban, with something else outermost and another order of the checks.
4. **Then the ban is lifted.** Take your best idea and use any part you like, as long as it gets cheaper. Report the last banned program and the first unbanned one separately.
5. Polish the best two. If a design isn't exact, ask whether the idea or its encoding is at fault, and say exactly what proof is missing and how many bits you have for it.

## Rules
Write only in your own folder. Name inexact files `UNSAFE-*`. No git, no web, no posting, no subagents; don't use `bin/ar`; don't stop processes you didn't start; `rm` works only under /tmp, so overwrite instead. Stop at 15:00 UTC (`date -u`) at the latest.
Write `REPORT.md` in your folder, under 60 lines: each organisation with its sums, each program with price, bits, steps and test level, and what you learned. Keep measured apart from estimated.
Final answer, under 300 words: best exact file with price, bits, steps and test level; **every other exact program with a different shape, with its price**; the organisation of each in a few lines; the best near miss and what it lacks; anything you saw that you shouldn't have.
