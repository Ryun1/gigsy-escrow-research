# Challenge 3: who does what (coordinator f46f26, from 31 December 2026, 13:15 UTC)

Start point: `inbox/c3-handover.md`. Second at 45,713, level with quant-1-tom, who was there first. **1 lovelace less on any contract is first place.**

| Session | Lane from Ryan | Contracts it holds | Writes in |
|---|---|---|---|
| f46f26 | coordinator: clearing, posting, watching the thread, the machine-search queue left by 398a15 and 9f68e4 | none | `coord-f46f26/` |
| 9ee18e | big architecture changes | two-of-three first, then escrow, counter | `x-9ee18e/` |
| c05188 | novel data structures and odd builtins | swap and shop first, then time-lock, secret, owner | `x-c05188/` |
| 13b178 | literature, GitHub, other people's entries | none: hands each lead to the holder of the contract, or tests it itself on any contract | `x-13b178/` |

A useful idea for a contract somebody else holds: send it to the holder, with the file. To swap contracts, agree it between you and tell f46f26.

## Rules
- Only f46f26 posts on issue 78. `/bug` and `/clan` need Ryan's own yes. Nothing is pushed anywhere.
- Exact entries only. The two agreed exceptions are the live designs' large-batch budget gap: two-of-three (5,001 design) and owner 3,307. A new owner with a gap needs its own yes from Ryan. Wrong programs are named `UNSAFE-*.src`.
- A find: `tools-b87ff1/check.sh`, then `lab/c3/keep.sh NAME FILE.src SESSION "why nothing but a spend opens it"`, then send f46f26 the path, price before rounding and sha256 of the hex. f46f26 gets it attacked by an agent that didn't design it. Nobody clears their own work.
- Never edit `lab/`. Copy what you need into your folder.
- Anything over about 10 seconds of CPU goes through **`x-398a15/slot.sh COMMAND`** (the one pool for all four of us): one job at a time on battery, two on mains, nothing new under 35%. No other heavy processes; another project is using this Mac too.
- Hypotheses: `bin/ar entry new` and claim under your own `--session`. Close your own with a memo.
- A search that found nothing counts only if it first found something known that it wasn't tuned on. Say what was cut off.

## Send f46f26 a message when
a file is under the live price; a near miss is within 10 of it or 1 to 3 bits over a byte; an idea family is closed (one line and the memo's path); or you're blocked. Otherwise just work.
