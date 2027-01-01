# Shared brief for every agent of session f4d10f (Challenge 3)

**Goal.** Eight tiny Plutus V3 contracts (issue 78 of Ennyw/Gigsy). For each, the cheapest raw UPLC program that answers exactly as the organiser's does. Look for *extremely novel* ways, not polish: another session (9cebac22) already runs the local searches and a third (0d26ba) does hand layouts per contract.

**Price** = 44 a byte (flat bits rounded up to whole bytes) + 0.0577 a mem + 0.0000721 a cpu, averaged over the contract's scored transactions (`score:` in `candidates/c3/NAME/rules.js`). One machine step is about 6.9, one bit 5.5. Lowest total of all eight wins; each contract also has its own crown, and 1 lovelace counts.

**Best at 18:20 UTC, 30 Dec**: secret 2,234; owner 3,370; time-lock 5,168; two-of-three 5,446; shop 6,601; swap 6,822; counter 10,497; escrow 10,301. Look for a lower `candidates/c3/NAME/best-*.src` before you claim a gain.

## Files
- `candidates/c3/NAME/ours.ak`: the organiser's contract. `rules.js`: the rules, scored transactions and kinds of random ones. NAME: secret owner time-lock two-of-three shop swap counter escrow.
- Notation and evaluator: the top of `lab/uplc.py`. Examples: `candidates/c3/NAME/best-*.src`. Known idioms: `candidates/c3/BLOCKS.md`. Builtin costs: `third_party/Gigsy/scripts/cheaper/v3-costs.json`, `lab/r2/engine.py`. What failed for the Round 2 escrow and why: `inbox/HANDOFF-w-ideas.md`.
- `lab/c3/moves.sh NAME FILE.src --check`: price and wrong answers, about a second. Use this while designing.
- `lab/c3/any.sh NAME FILE.src`: the full check, about 10 seconds. It must exit 0 before you call anything exact. For escrow also `sh candidates/y11/verify.sh FILE.src`.
- `lab/c3/build.py`, `moves.sh`, `climb.py`, `refill.sh`: searches. Their heads say how to use them.

## Rules
1. Write only inside your own folder, `candidates/c3/x-f4d10f/IDEA/`. Don't edit `lab/`, `third_party/`, other folders, the judge or the tests. To change a tool, copy it into your folder. If a tool drops output into `candidates/c3/NAME/` by itself, that's fine.
2. **Anything that uses over ~10 seconds of CPU goes through `candidates/c3/x-f4d10f/slot.sh COMMAND..`** One at a time for each agent. It refuses on battery (exit 75): then think, design by hand and use `--check`, and try again later. Never go round it. Don't start anything that outlives you.
3. **Exact entries only.** Passing the tests isn't enough: a contract must refuse everything the organiser's refuses, on any transaction the ledger can produce with a datum of the described shape. Say in words why no certificate, vote, proposal, mint or withdrawal opens it, and why long lists and odd redeemers are fine. Mark a file that isn't exact `UNSAFE-*`. Never drop a check because no test catches it.
4. Nothing leaves this machine: no posting, commenting, pushing, or messaging other sessions. Reading public documentation is fine. No git commits.
5. Be honest about failures. "It can't work, because of N bits and M steps" is a good result; a vague "promising" isn't. Give measured prices, not estimates, wherever you can.

## What to hand back
Write `memo.md` in your folder: what you tried, each measured price, why it won or lost in bits and steps, and what carries over to other contracts. Then reply in under 250 words: the exact finds (path, price, any.sh exit code), the best near miss, and the techniques worth passing on.

## Added 18:35 UTC
- **`secret` is priced differently.** The bot only sees a contract of 100 or more hex characters, so 47 bytes are paid whatever we do. Any program of up to 360 bits costs the same; what counts is run time. The price to beat is **2,454**, not 2,234, and the only way down is fewer steps and cheaper builtins. Checked in the bot's code (`round2/words.mjs`, `round2/judge.mjs`). This applies to no other contract.
- **Hand in an exact find** that beats the best with `lab/c3/keep.sh NAME FILE.src f4d10f "why nothing but a spend opens it"`. It runs the full check and saves it for every session.
- Counter and escrow cost the most, so gains there are worth the most.
- **New loop, from session 0d26ba** (owner 3,370 to 3,307, `candidates/c3/owner/w-0d26ba/best-3307.src`): the search loop is the branch of `case` itself. `[(\ g (case LIST [g g])) (\ s x r (case TEST (case r [s s]) unit))]`. `case` hands head and tail straight to `[g g]`: 2 bits and 3 steps less when the first cell matches, and an empty list still fails for free. Its agents are applying it to every contract, so build on it, don't repeat it.
- **Full checks are allowed on battery**: hand finds in with `lab/c3/keep.sh` (it queues, one at a time). Only searches and long computations need slot.sh.
- **Profiler**: `.venv/bin/python candidates/c3/x-f4d10f/profile/prof.py NAME [FILE.src]` prints a program as a tree with the price of each part. `profile/TABLE.md` ranks all parts (as of 18:20). Reaching the context, datum and transaction is the largest cost, about a third of everything.

## Added 18:55 UTC: replaces what's said above about checks and bests
- **Don't run any.sh yourself.** The machine can't carry it. Design with `lab/c3/moves.sh NAME FILE.src --check` (a second), and hand in only what beats the best, with `lab/c3/keep.sh`: it runs the one full check. A dearer design worth recording needs only --check.
- **Bar now**: owner 3,307; time-lock 4,996; two-of-three 5,160; shop 6,044; swap 6,364; counter 8,287; escrow 10,301; secret 2,454 (run cost only). Sources: `inversion/{tl9,tt11,sw7,ct3}.src`, `profile/shop-6044.src`, `candidates/c3/NAME/best-*`. Read ct3 and shop-6044 before you design: a search returns its own hit handler at the end of the list, or hands back a builtin that eats what waits.
- **Escrow hasn't had any of these new ideas yet** and is now the dearest contract by 2,000.
- `lab/c3/loops.py FILE.. -o DIR` rewrites loops into the case-branch form.
