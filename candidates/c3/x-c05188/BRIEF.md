# Brief for the agents of session c05188 (Challenge 3, from 31 December 2026, 13:20 UTC)

**Goal.** A new trick, not polish: an odd use of a builtin, a data structure bent to our use, or a fact nobody used, that makes swap, shop, time-lock, secret or owner cheaper. 1 lovelace on any contract is first place. Work from /Users/xxxx/auto-research/gigsy-escrow-research.

Price = 44 a whole byte + 0.0577 mem + 0.0000721 cpu, averaged over the scored transactions (`score:` in `candidates/c3/NAME/rules.js`), rounded up. A bit is 5.5, a machine step 6.92. Usable sizes are 8k-1 bits.

| Contract | Before rounding | Bits (spare) | Must save | File in candidates/c3/ |
|---|---|---|---|---|
| swap | 6,229.18 | 847 (0) | 0.18 | swap/best-6230.src |
| shop | 5,934.68 | 788 (3) | 0.68 | shop/best-5935.src |
| time-lock | 4,995.64 | 699 (4) | 0.64 | time-lock/best-4996.src |
| secret | 2,233.33 | 317 (2) | 0.33 | secret/best-2234.src |
| owner (exact) | 3,349.59 | 485 (2) | 43.6, to pass the live 3,307 that has a budget gap | owner/best-3350.src |

One bit over a byte: `x-f4d10f/arch/micro/near/swap-848.src` (6,265.34) and `time-lock-704.src` (5,037.92). One real bit off either, for under 7.6 or 1.0 more to run, wins.

## Read first
`.claude/skills/shortening-uplc/SKILL.md`, `candidates/c3/BLOCKS.md`, `candidates/c3/x-f4d10f/atlas/memo.md`, `candidates/c3/x-9f68e4/m1-rules/memo.md`, the head of `lab/uplc.py` (notation), the contract's `ours.ak`, `rules.js` and best file, then the memos your task names. **Don't rebuild what a memo has measured.** Closed: arrays, valueContains, xor or countSetBits as equality, Values as sets, building the expected record, encoding tricks, small changes to the best files.

## Exact
Same answer as `ours.ak` on every transaction the ledger allows, any redeemer, for a datum of the described shape, and every use but a spend refused (mint, withdrawal, certificate, vote, proposal). Never drop a check because the tests miss it. A wrong program is named `UNSAFE-*.src`, with the reason in it.

## Work
- Write only in the folder your task names. Don't edit lab/ or anybody else's files, delete nothing, don't commit, post nothing, send nothing outside.
- Price by hand first: bits and steps against the part it replaces. Build only what comes within about 60 lovelace. `candidates/c3/tools-b87ff1/check.sh NAME FILE.src` (from the repo root, NAME such as swap) gives price, bits and wrong answers in a second.
- No searches. The Mac is on battery and shared. Anything over 10 seconds goes through `candidates/c3/x-398a15/slot.sh COMMAND`, one at a time; keep that for a real find.
- Don't spawn agents.
- Under a live price with 0 wrong: don't run keep.sh. Report the path at once; the main session hands it in.

## Finish
`memo.md` in your folder: each idea in a line with bits, steps, price (say "counted" or "measured"), and the reason it lost; then what would have to change. Aim for at least 12 really different ideas, and keep going past the obvious ones. Reply in at most 20 lines: best price and path, the near misses and what each lacks, any fact or block useful to other contracts, and what you didn't check.
