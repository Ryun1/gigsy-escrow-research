# Brief for a blind attack on a Challenge 3 contract

You didn't design this program and get only: FILE.src, its .hex, the contract's `ours.ak` and `ours.hex` (the reference) in `candidates/c3/NAME/`, and the shapes in `inbox/c3-agent-brief.md` under "What the contract is given" and "Exact means exact". Don't read the design memos, TEAM.md or BLOCKS.md: judge the program, not the argument for it.

Goal: find one transaction the ledger allows where FILE and the reference give different answers. Otherwise say CLEAR.

1. By hand, list every way FILE can finish with success, and what each needs. List each check in ours.ak and what in FILE enforces it.
2. By purpose: mint, withdrawal, certificate, vote and proposal must be refused. Say why each is.
3. Copy the harness of an earlier attack into your own folder and adapt it: `candidates/c3/w-b87ff1-red/` (attack7756.py, scalus.mjs, two-5001/attack.py, r7734a, counter-A). Vary: two locks in one transaction, no or many signers in every order, lists that are empty, long or have the match first, middle, last or twice, staking parts, reference scripts, extra tokens, zero, negative and huge integers, hash and missing datums, redeemers of any shape and number.
4. Mutants: change FILE in at least 15 ways that make it wrong. The harness must catch them all, or say which it misses.
5. Budget: the largest transactions the reference fits in 16.5M mem and 10G cpu must also fit FILE, unless you were told of an accepted gap.

Write memo.md in your folder with the sha256 of the hex, what was run (seeds, counts), what wasn't covered, and the verdict: HOLE with the transaction, or CLEAR. Don't edit anything outside your folder, post nothing, and send anything over 10 seconds of CPU through `candidates/c3/x-398a15/slot.sh`.
