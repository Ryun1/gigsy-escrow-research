# Brief: is there a cheaper pair of helpers? (W19, W20, W21; 29 Dec, from 19:25 UTC; stop 20:45 UTC)

Repo root: /Users/xxxx/auto-research/gigsy-escrow-research. Work from there.
`candidates/x0/base-11038.src` is the best exact contract: 191 bytes, 1,511 bits, 281.8 steps, 11,038. It rests on two helpers:
- `search test raw`: the first item of a Data list that passes the test; a hit returns `#headList`, which takes the next waiting argument.
- `open k x`: `case (unConstrData x)`, then `case fields k`; the field tail and anything else wait as further arguments. 87 bits, 10 uses at about 16 bits each.
Every design that got near 11,038 uses this pair. **Your question: is there another pair (or one helper, or three) that covers the same work for less?** You each have a different family.

## Method: paper first, almost no processor time
1. At least four real variants. For each, a table: bits and steps for every part, set against 11,038's same part, with a total for the whole contract. A saving in one part isn't a result.
2. Price of a count: 44 x bytes (5.5 a bit; bytes = bits / 8 + 1 rounded down, + 2) + about 6.9 a step + builtin costs. Check your method first by counting 11,038 and comparing with `run.sh price`.
3. Best count over 11,150: don't build. Report the count and the one part that sinks it, then try a variant that attacks that part.
4. Best count 11,150 or less: write the whole contract, price it, test it. Tidy is not needed: a search finishes layouts. It needs an exact, whole start.

## Prices
Bits: variable 12; lambda, application, force, delay, error 4; builtin 11 (headList, tailList, dropList, mkCons, ifThenElse, nullList 15; chooseList 19); case 5 + 1 a branch; constr 13 + 1 a field; true/false 11; unit 10; small integer 18. A Data constant starts on a byte boundary (1 to 8 padding bits).
11,038 by part (bits): search with its binding 193; open 87 plus 16 a use; locked value 182; payment around it 202 (NoDatum and None 104 of it); refund branch 178; not-poster 121; dropList to the range 53; outputs 37.

## Facts to respect
- Three list searches are needed: signers, inputs, outputs (inbox/Q92-w11.md).
- An award must prove: redeemer tag 0 and one field only; winner's credential a key (its tag is 0 or 1 on chain) and not the poster; poster signed; one redeemer in the map; the exact payment (address, value, no datum, no script). A refund: tag 1, no fields, start after the deadline, poster signed. Never add a check the reference doesn't have, and never drop one because tests miss it.
- Proving the award's tag has cost 15 to 18 bits in every exact design so far.
- Leaving the range waiting as an argument saves 16 bits against naming it.
- `case` on a boolean takes at most two branches; a third makes it fail.
- Transaction fields, counted from 0: 0 inputs, 1 reference inputs, 2 outputs, 3 fee, 4 mint, 5 certificates, 6 withdrawals, 7 validity range, 8 signers, 9 redeemers. In the program `txr` is what follows the inputs, so `dropList 6 txr` starts at the range.

## Read
This file; `candidates/w0/BRIEF.md` (contest, tools, rules; its stop time and slots don't apply); `candidates/x11/TOOLBOX.md`; the program above; `candidates/w13/leftovers.md`; the reference `third_party/Gigsy-round2/bounty/round-2/validators/escrow.ak` and `plain.ak`; and the earlier memos named in your task, which lost: start from why. Don't open the folders or memos of the other two agents of this round (w19, w20, w21; Q102, Q103, Q104) or Q101, or `candidates/w0/SECRET`.

## Rules
- Tools: `sh candidates/w0/run.sh price FILE..` freely; `sh candidates/w0/run.sh fast FILE` for single runs only. No searches, no enumerations, no `full` or `judge`: the laptop is on battery and an exam is running.
- Anything exact under 11,038: also `run.sh check`, `candidates/y1/trap2.py`, `candidates/x1/trap_refscript.py`, `candidates/x10/witness.py`, and say so first in your answer.
- Claim your entry before you start: `bin/ar --session wN claim QNN --why "..." --max-runs 6`; keep the token. Don't close it.
- Write only in `candidates/wN/` and `inbox/QNN-wN.md`. Name inexact files `UNSAFE-*`. No git, no posting, nothing sent to a website, no subagents. Don't read `.env`. Don't stop processes you didn't start. `rm` works only under /tmp: overwrite instead.
- Memo under 50 lines: counts (also the losing ones), measured and estimated kept apart, what sank each variant, what wasn't covered. Say "closed" only for what an argument covers, and give its assumptions.
- Final answer under 300 words: claim token; best count with bits, steps and price; best exact file with price and test level, if built; the part that sinks the family; any piece worth moving into 11,038.
