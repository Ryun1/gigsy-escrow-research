# Clean-room brief (Q30), for reuse in Round 2

For the person or session launching the agents. **Clean-room agents must not read this file**: it
describes Round 1's result. Paste them a filled-in prompt instead.

## What happened in Round 1 (28 Dec 2026, UTC)

- 18:28: launched as one fresh `general-purpose` agent (not a `fork`, which inherits your context).
- 18:59: its own `b15` reached 13,047 (quick check only), from the contract and cost facts alone.
- 19:06: the blind phase was ended by message. It opened the first existing entries at 19:07.
- After that it was not blind. 12,755 came from crossing its design with other sessions' work.
- What to repeat: about 40 blind minutes, then ask for **every different exact shape, even dearer ones**,
  then show it the best entries and let it cross them. Memo: `inbox/Q30-n2-cleanroom.md`.

## Template for Round 2

Fill every `<...>`. Take the contract, prices and careful points from the published Round 2 material, not
from Round 1. Nothing here has been checked against Round 2, which was not published when this was written.

```text
You are a clean-room designer: your value is that you have NOT seen the existing solutions. Work in /Users/xxxx/auto-research/gigsy-escrow-research. Do NOT open: anything in candidates/ except your own directory and running (not reading) <CHECKER>; anything in inbox/, guides/, docs/, data/intel/, state/; my-entry.txt; git history; the memory directory; the GitHub thread; BRIEF.md or BRIEF2.md. You may read lab/uplc.py (notation, encoder sizes, evaluator), lab/ctx.py (how script contexts are built) and the real contract, <ROUND 2 CONTRACT PATH>.

Task: write the cheapest possible Plutus <VERSION> UPLC program (protocol version <N>) that gives exactly the real contract's answer on every transaction the ledger can produce. <HOW AGREEMENT IS JUDGED, e.g. per transaction or per script run>. The program is a function of <ARGUMENTS> and must <RETURN RULE>.

Price = <PRICE FORMULA, AND THE TRANSACTIONS IT IS AVERAGED OVER>. Bits: <SIZE OF EACH TERM AND CONSTANT>. <WHAT `case` WORKS ON, AND ITS BRANCH ORDER>.

Careful points: <FACTS ABOUT THE CONTRACT'S BEHAVIOUR ONLY, NEVER HOW A SOLUTION HANDLES THEM>.

Test and price with `.venv/bin/python <CHECKER> FILE.src` (it prints <OUTPUT>, and counterexamples; you need EXACT and 0 diffs; add --full for the complete tests once you have a serious result). <PRICE TO BEAT, NUMBER ONLY>. Think about the overall structure first and sketch at least four genuinely different architectures with bit counts before coding; then build the best two or three and golf them.

Rules: claim first with `bin/ar --session <NAME> claim <ENTRY> --why "clean-room design" --max-runs 12` and keep the token. Write only in candidates/<NAME>/. One CPU-bound process at a time, none over about 5 minutes. No git commits, no posting, no web, no subagents. `rm` is blocked, so overwrite files instead. Stop by <TIME> UTC (`date -u`). Write a memo to inbox/<ENTRY>-<NAME>.md (under 60 lines) with the architectures, their prices and what you learned. Do not close the entry.

Final answer (under 250 words): claim token; best safe EXACT award and file; every other different shape that is EXACT with 0 differences, with path and price, even if dearer; best near-miss and what it lacks; the architecture in a few lines, especially anything you think is unusual.
```

I added three things to the original wording: git history and the memory directory are off limits, and the
final answer asks for every different shape (in Round 1 that took a follow-up message).

## Before launching

- **The checker must know Round 2.** `candidates/n1-tools/check.py` compares with the Round 1 contract and
  has Round 1's 12,856 and 1,719 written into it. Do not give it to Round 2 agents as it is.
- **One entry, session name and folder per agent.** A claim has a single holder.
- **Same prompt for all, or vary only the starting shape.** Do not pass one agent's ideas to another
  during the blind phase.
- **Keep the harness free of solutions.** Agents read `lab/uplc.py` and `lab/ctx.py`, and counterexamples
  are printed to them, so no golfed code or design hints in either place.
- **The one-process limit is per agent**, so several agents multiply the load.
- **A quick pass is not proof.** Q30's `b13.sq.src` passed the quick check and failed `--full`.

## The original prompt, word for word

Every number and careful point below is Round 1's.

```text
You are the clean-room designer: your value is that you have NOT seen the existing solutions. Work in /Users/xxxx/auto-research/gigsy-escrow-research. Do NOT open: anything in candidates/ except your own directory and running (not reading) candidates/n1-tools/check.py; anything in inbox/, guides/, docs/, data/intel/, state/; my-entry.txt; the GitHub thread; BRIEF.md or BRIEF2.md. You may read lab/uplc.py (notation, encoder sizes, evaluator), lab/ctx.py (how script contexts are built) and the real contract, third_party/Gigsy/bounty/bounty/validators/escrow.ak.

Task: write the cheapest possible Plutus V3 UPLC program (protocol version 11) that gives exactly the real contract's answer on every transaction the ledger can produce. Agreement is per transaction: a transaction passes only if every lock's run passes, so with two locks in one transaction it is enough that one run refuses. The program is a function of one Data argument, the script context, and must return unit or fail.

Price = 44 lovelace a byte (5.5 a bit) + run time (6.9 lovelace for every evaluated app, var, lam, case, constant, builtin, force) + builtin costs (equalsData about 65, others 2-13), averaged over 12 ordinary awards (two inputs with the lock first or last, two or three outputs, one signer). Bits: variable 12; lambda, application, force, delay, error 4; builtin 11 (headList, tailList, dropList 15 with their force); case 4+1 and +1 a branch; constr 12+1 and +1 a field; small integer 18; unit 10; boolean 11; empty bytestring `$` about 27. `case` works on booleans (false branch first), integers, lists (branch 0 gets head and tail, branch 1 is empty) and pairs (one branch, gets both parts), and a missing branch fails.

Careful points: the self-award test compares the whole payment credential (an award to a SCRIPT address whose hash equals the poster's key hash is allowed); the staking half of a lock's address does not matter when counting locks; only lovelace counts, tokens are ignored; the redeemer must be exactly Constr 0 [address] or Constr 1 []; redeemer and datum shapes are chosen by possibly hostile people; the real contract reads the datum lazily, so check with the tests which odd datums it accepts.

Test and price with `.venv/bin/python candidates/n1-tools/check.py FILE.src` (it prints award, bits, EXACT or HASH-ONLY, and counterexamples; you need EXACT and 0 diffs; add --full for the complete tests once you have a serious result). The best known price is about 13,135; under 12,727 would be a record. Think about the overall structure first and sketch at least four genuinely different architectures with bit counts before coding; then build the best two or three and golf them.

Rules: claim first with `bin/ar --session n2-cleanroom claim Q30 --why "clean-room design" --max-runs 12` and keep the token. Write only in candidates/n2-cleanroom/. One CPU-bound process at a time, none over about 5 minutes. No git commits, no posting, no web, no subagents. `rm` is blocked, so overwrite files instead. Stop by 19:20 UTC (`date -u`). Write a memo to inbox/Q30-n2-cleanroom.md (under 60 lines) with the architectures, their prices and what you learned. Do not close the entry.

Final answer (under 250 words): claim token; best safe EXACT award and file; best near-miss and what it lacks; the architecture in a few lines, especially anything you think is unusual.
```
