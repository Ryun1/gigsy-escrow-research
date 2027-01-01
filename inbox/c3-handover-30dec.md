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

## Open since 18:00 UTC, 30 December: where we stand at 18:15 UTC
| | Contract | Theirs | Ours, checked |
|---|---|---|---|
| 1 | secret | 6,416 | 2,234 |
| 2 | owner | 9,630 | 3,370 |
| 3 | time-lock | 14,414 | 5,168 |
| 4 | two-of-three | 14,370 | 5,446 |
| 5 | shop | 25,072 | 6,601 |
| 6 | swap | 26,204 | 6,822 |
| 7 | counter | 23,277 | 10,497 |
| 8 | escrow | 24,511 | 10,301 |
| | all eight | 143,894 | 50,439 |

Files: `candidates/c3/NAME/best-PRICE.src`. One pass of the tools each, so expect more. **Contracts 2 to 8 are posted at these prices (18:17 UTC, on Ryan's word to post what we had; copies and links in `candidates/c3/posts/1/`), and we hold all seven crowns. Anything new needs a fresh yes.**
- **Secret isn't posted: the bot can't see it.** It only finds a contract of 100 or more hex characters, and ours is 84. `candidates/c3/secret/readable/pad5.src` (never-run padding, wrapped twice in `pad5.w.md`) reads at 2,454 through the bot's own code and passes any.sh. Waiting for Ryan's choice.
- **Other uses, argued in words.** secret, owner, two-of-three: `#dropList` by the purpose's tag leaves a datum only for a spend. time-lock, shop, swap: the datum is read as the first field of the second field's record, which in a certificate is a credential with one field, and they need two or more (a proposal's is a number, and the rest have no second field). counter: our own reference is never equal to a certificate's index, a policy, a credential or a voter. escrow: Round 2's checks.
- **The escrow is Round 2's contract.** The judge passes programs we proved wrong there, so any.sh now runs `candidates/y11/verify.sh` on it too. If escrow.cases is ever made afresh, run `lab/c3/escrow_cases.py` (the wrong programs are in `candidates/c3/escrow/known-wrong.tok`).
- **Sessions:** 0d26ba does layouts by hand in `candidates/c3/NAME/w-0d26ba/`, f4d10f cross-contract ideas in `candidates/c3/x-f4d10f/`, 9cebac22 the searches and `lab/c3`.

## Search tools, updated 30 December, 17:10 UTC
**First, once they open: `lab/c3/auto.sh`.** It strips Aiken's wrapping from the organiser's own contracts and restructures them: a checked price for all eight in about four minutes, nothing written by hand (practice: roughly 25% to 73% off). Needs `ROUND3_DRAFTS` unset. go.sh uses those stripped versions as starts too.

Then write the contract's checks in a `.spec` (one or two lines; the notation is at the top of `lab/c3/build.py`, six examples in `candidates/c3/practice/*.spec`, ready lines in `candidates/c3/SPECS.md`), then `lab/c3/go.sh LEVEL FILE.spec`. About three minutes from a description to a checked contract, so run it in the background. LEVEL is the contract's id.
- `lab/c3/build.py LEVEL FILE.spec..`: tries thousands of ways to open the records and order the checks. Beat every layout I'd written by hand. Give it `(alt A B)` wherever there are two ways to say something: it only tries what the spec offers.
- `lab/c3/moves.sh LEVEL FILE.src [SECS]`: restructures a whole program (shares, inlines, moves work out of loops, reorders), several steps deep. Beat climb.py on all five practice contracts, and reached its results from hand-written starts. It can't repair a wrong program.
- `lab/c3/climb.py LEVEL FILE.src..`: takes each part of a program out and tries every replacement of the same size or less, from the 10 best at once. Ends with any.sh and keeps `candidates/c3/LEVEL/best-PRICE.src`. It improves a layout, it doesn't invent one, so start it from several.
- `lab/c3/any.sh LEVEL FILE..`: the full check. Two things are new: 20,000 tougher transactions (`lab/c3/hard.mjs`: many signers, everyone renamed, more payments and inputs) and other uses built the way an attacker would, with signers, payments and datums that match the certificate.
- `lab/c3/rivals.py`: reads issue 78, never posts. Keeps every contract entered, tests it with our tougher tests, and shows the table beside our best. `--watch 60` waits for a new entry.
- `lab/c3/refill.sh`: one pass of climb's search. Builtins it doesn't try unless the program uses them: name them with `--with`. No force, no delay.
- `candidates/c3/BLOCKS.md`: the cheapest way found for each common job, and what practice taught us.
- Practice contracts: `lab/c3/practice`. Set `ROUND3_DRAFTS` to its `drafts` folder, and **unset it for the real ones**.
- **The search does drop the purpose check when no test needs it.** Sometimes that's right, because a certificate can't have the datum's shape. Say why in words each time, before posting.

## A gap in the judge
It only ever tries a contract as spending, minting or withdrawing. `candidates/c3/warm-up/loose.src` doesn't check what it's used for, opens as a certificate or a proposal, and **the judge passes it**. The organiser's contracts refuse those, so ours must too: exact entries only. any.sh catches it, with that file as the control.

## Warm-up (not scored)
Theirs 6,294. Ours: w4 2,562, w2 2,711, w3 2,824, w1 2,916, all passing everything. What it shows: straight builtins beat opening every list with `case`, and beat a helper, when a contract opens only three records. Comparing whole Data costs less than taking two integers out.

## If the timer didn't run
A background timer in session b87ff1 runs open.sh at 18:00:15 UTC. If it's gone, run it by hand.
