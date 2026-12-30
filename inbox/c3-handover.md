# Challenge 3 handover (30 December 2026, 16:10 UTC)

Issue 78 of Ennyw/Gigsy. Eight small contracts, all open 30 December 18:00 UTC, end 9 January 2027 20:00 UTC. Any language; the bot only sees the compiled program. Rules: ANY-LANGUAGE.md in the organiser's repository.

**Allowed by the user so far: getting the tools ready with the warm-up. Nothing may be posted on issue 78 (no `/cheaper`, `/clan`, `/bug`) without a yes.** Round 2's standing permission doesn't cover it.

## Scoring
- Price as in Round 2: 44 a byte + 0.0577 a mem + 0.0000721 a cpu, averaged over the contract's scored transactions.
- Your number is all eight added up, a missing one counting at the organiser's price. Lowest wins. Each contract also has its own crown, for the cheapest.
- No 1% rule: 1 lovelace less takes a crown, and the earlier entry wins a tie. So a rival can copy a posted entry and shave it.
- `/bug` takes a wrong contract off the board. An unsafe entry can be lost that way.
- The judge: 20,000 random transactions seeded by the entry, plus past bugs. Datums always have the described shape; redeemers can be anything.

## Tools (lab/c3)
- `lab/c3/open.sh`: updates the organiser's code (third_party/Gigsy-round3, not in git), unlocks what has opened, writes `candidates/c3/NAME/ours.{ak,hex,src}` and `rules.js`.
- `lab/c3/any.sh LEVEL FILE..`: price, bits and steps; the bot's own judge; 3 more seeds of 20,000; and every use the judge never tries. Four files take about 10 seconds. It must exit 0 before anything is called exact.
- `lab/c3/any.sh list`: what's open, with the price to beat. `.venv/bin/python lab/c3/c3.py src FILE.hex`: a compiled program as readable .src, for rivals' entries.
- New in the notation: `(bytes HEX)` and `nil` (an empty list of Data). Checked byte for byte against Aiken; snap5 still compiles to exactly what we posted.

## A gap in the judge
It only ever tries a contract as spending, minting or withdrawing. `candidates/c3/warm-up/loose.src` doesn't check what it's used for, opens as a certificate or a proposal, and **the judge passes it**. The organiser's contracts refuse those, so ours must too: exact entries only. any.sh catches it, with that file as the control.

## Warm-up (not scored)
Theirs 6,294. Ours: w4 2,562, w2 2,711, w3 2,824, w1 2,916, all passing everything. What it shows: straight builtins beat opening every list with `case`, and beat a helper, when a contract opens only three records. Comparing whole Data costs less than taking two integers out.

## If the timer didn't run
A background timer in session b87ff1 runs open.sh at 18:00:15 UTC. If it's gone, run it by hand.
