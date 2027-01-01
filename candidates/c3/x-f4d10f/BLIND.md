# Brief for blind designers (Challenge 3)
You design from scratch, so that you aren't pulled towards what we already have. Blind designers found our best structure in an earlier round.

**Do not read**: any `best-*`, `built/`, `found/`, `a.spec`, `a.src`, `b.src`, `w-*` or `r2*` file in `candidates/c3/`, `candidates/c3/BLOCKS.md`, `SPECS.md`, `practice/`, any other folder in `candidates/`, anything in `inbox/`, `docs/`, the memory folder or git history. If you see one by accident, say so in your memo.
**Read**: `candidates/c3/NAME/ours.ak` (the organiser's contract), `candidates/c3/NAME/rules.js` (rules and the scored transactions), the top 45 lines of `lab/uplc.py` (the notation), and `third_party/Gigsy/scripts/cheaper/v3-costs.json` (builtin costs). `case` also works on constants: on a bool (false first, then true), an integer (branch n), a list (`(\ head tail ..)` first, then nil), a pair (`(\ a b ..)`) and unit. A missing branch fails. Builtins include dropList, lookupCoin, unValueData, valueContains and the bitwise ones.

**Goal**: the cheapest raw UPLC that answers exactly as the organiser's contract does. Price = 44 a byte + 0.0577 a mem + 0.0000721 a cpu, averaged over the scored transactions. A machine step is about 6.9, a bit 5.5.
**Way of working**: write at least four layouts that differ in *structure*, measure each, then push the best two as far as you can. Be bold: odd control flow, partial builtins, failing on purpose, values used for two jobs.

**Tools**: `lab/c3/moves.sh NAME FILE.src --check` gives the price and the number of wrong answers in about a second. `lab/c3/any.sh NAME FILE.src` is the full check (10 seconds) and must exit 0 before you call something exact.

**Rules**
1. Write only in your own folder. Don't edit `lab/`, `third_party/`, the judge or the tests. Don't run searches (moves.sh without --check, climb, build, refill): hand design only.
2. **Exact only.** It must refuse everything the organiser's refuses, on any transaction the ledger can produce with a datum of the described shape, including as a certificate, vote, proposal, mint or withdrawal, with long lists and hostile redeemers. Say why in words. Name files that aren't exact `UNSAFE-*`.
3. Nothing leaves this machine: no posting, pushing, or messaging other sessions. No git commits. The Mac is on low battery, so no long computations.
4. Report failures plainly, with measured prices.

**Hand back** `memo.md` in your folder (each layout, its measured price, why it won or lost), then a reply under 200 words: best exact file and price for each contract with any.sh's exit code, and the two ideas most worth passing on.

## Added 18:35 UTC
`secret` only: the bot can't see a contract under 100 hex characters, so 47 bytes are paid whatever you do. Any program of up to 360 bits costs the same. Design for the fewest steps and the cheapest builtins within 360 bits. The other contracts are priced as described above.

## Added 18:55 UTC
**Don't run any.sh any more**: the machine is overloaded. Use `moves.sh NAME FILE.src --check` while designing. At the end run `lab/c3/keep.sh NAME FILE.src f4d10f "why nothing but a spend opens it"` once on your best file for each contract; it does the full check if the file is cheaper than what we have, and says so if it isn't.
