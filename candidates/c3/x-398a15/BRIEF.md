# Brief for the agents of session 398a15 (Challenge 3, from 30 December 2026, 22:30 UTC)

**Goal.** Eight small Plutus V3 contracts, scored as raw UPLC. We're level on the total with a rival who copies what we post. The usual layouts and searches have run dry, so each of you tests new ideas (H1 to H20, below). A real gain is a program that is exact and cheaper *before rounding up*, even by 1 lovelace.

**Price** = ceil(44 x bytes + 0.0577 x mem + 0.0000721 x cpu), averaged over the contract's scored transactions. A bit is 5.5 and a machine step 6.92, but only whole bytes count, and one bit of padding is compulsory.

| Contract | Before rounding | Bits (usable spare) | Best file |
|---|---|---|---|
| secret | 2,233.333 | 317 (2) | candidates/c3/secret/best-2234.src |
| owner | 3,306.508 (3,349.59 clean) | 478 (1) | candidates/c3/owner/batch-gap/3307c.src; best-3350.src |
| time-lock | 4,995.644 | 699 (4) | candidates/c3/time-lock/best-4996.src |
| two-of-three | 5,086.734 | 686 (1) | candidates/c3/two-of-three/best-5087.src |
| shop | 5,934.713 | 788 (3) | candidates/c3/shop/best-5935.src |
| swap | 6,229.178 | 847 (0) | candidates/c3/swap/best-6230.src |
| counter | **7,733.43** (ramosn's layout, posted 22:42 UTC; target 7,733.00) | 974 (1) | candidates/c3/counter/w-b87ff1/r7734.src. See orch/counter-targets.md. Before that 7,755.63, best-7756.src. Before that 7,774.860, 969 bits, best-7775.src |
| escrow | 10,288.569 | 1,471 (0) | candidates/c3/escrow/best-10289.src |

One bit over a byte (last figure: how much more the program may cost to run once that bit is gone): escrow/w-0d26ba/early-w.src 1,472 bits, 22.0; x-f4d10f/arch/micro/near/swap-848.src 7.66; near/time-lock-704.src 1.08; near/shop-792b.src 0.20; near/counter-976.src 0.06.

## Read first
`.claude/skills/shortening-uplc/SKILL.md` (tricks, prices), `candidates/c3/BLOCKS.md`, the head of `lab/uplc.py` (notation), `candidates/c3/x-f4d10f/arch/REVIEW.md` and the memos your task names. Contracts: `candidates/c3/NAME/ours.ak`, `rules.js`. Then don't rebuild what a memo already measured.

## Tools
- `lab/c3/moves.sh NAME FILE.src --check`: price and wrong answers in a second or so. Needs 0 wrong.
- `.venv/bin/python candidates/c3/x-f4d10f/profile/prof.py NAME FILE.src`: a program as a tree with the price of each part. `x-f4d10f/law/waste.py FILE.src`: bits, spare bits, padding lost at constants.
- `--check` isn't enough by itself. Escrow: `sh candidates/y11/verify.sh FILE.src`. Owner, time-lock, two-of-three: `.venv/bin/python lab/r2/tohex.py FILE.src`, then `.venv/bin/python candidates/c3/w-0d26ba-orch/batch.py NAME FILE.hex`. Two-of-three also `candidates/c3/w-0d26ba-orch/people.mjs`.
- `arch/all/escrow-10289-*.src` compiles a byte too long: use the best file above.

## Rules
1. Write only in your own folder, `candidates/c3/x-398a15/YOURS/`. Copy a tool there to change it. Never edit lab/, third_party/, state/ or somebody else's folder. Delete nothing that isn't yours.
2. **Load reached 75 on 8 cores at about 22:29 UTC: builds, batches of --check and anything else that isn't a single quick command also go through slot.sh, never in parallel.** The computer is shared with other sessions and is busy. Anything over ~10 seconds of CPU goes through `candidates/c3/x-398a15/slot.sh COMMAND..` (two slots for all of us), single-threaded, at most 9 minutes a run, resumable where you can. Nothing may outlive you. Stop programs only by their own process id. Keep files small: the disk has 19 GB left.
3. **Exact only.** It must accept and refuse exactly what the organiser's contract does on any transaction the real ledger allows, with a datum of the described shape and any redeemer: mint, withdrawal, certificate, vote and proposal uses, missing datums, hash datums, more than one redeemer, long lists. Never drop a check because no test catches it. A program with a hole is named `UNSAFE-*`, with the hole described.
4. A search tool needs a control: show it finds a known answer again before you believe that it finds nothing.
5. Cost an idea by hand first (bits and steps, as a table), then build it. If it loses, find which part is to blame, change that, and try again: at least three real variants before you call it dead. "It can't work, because of N bits and M steps" is a good result. Report prices you measured as measured, and hand counts as hand counts.
6. Nothing leaves this machine: no posting, no messages to other sessions, no git commits, no `ar` commands. Don't start agents of your own.
7. An exact find below the best: run `lab/c3/keep.sh NAME FILE.src 398a15 "why nothing but a spend opens it, and why the rest is exact"` once, through slot.sh. Tell me the result as printed.

## Hand back
`memo.md` in your folder, one section per hypothesis: verdict, table of variants (file, price before rounding, bits, steps, why it won or lost), what was not checked, and what would have to change. Then a reply under 250 words: finds with paths and checks run, best near miss, what carries over to other contracts.

## News, about 22:30 UTC: the counter's new layout (quant-1-tom, 7,757, polished by b87ff1)
"Exactly one" without a second walk of its own: the search over the outputs returns the matching output's datum list *as a value*. A second match calls that list as a function and fails; no match leaves a function where `case` wants a list. The continuation v11 is itself passed on as what follows a hit. Read t7756.src. Already searched from it: whole parts of 12 to 62 bits, and with one piece kept up to 48.

**About 22:30 UTC:** quant-1-tom is at 7,756 too, posted first (22:28), so the counter now has to be **7,755.00 or less before rounding**: 0.64 under t7756, which has 983 bits of 983 usable. Tom's saving opens the context's list with two `case`s, b87ff1's reaches the redeemers by a `case` on #dropList: each is 7 bits for about a lovelace, and together they go over the byte unless 6 bits come off elsewhere.

**23:05 UTC: our own new layout.** count-hand/u0.src, 975 bits, **7,720.39** before rounding (being checked and attacked, not posted). An output hit does no work, it only starts the search again with its own fields as the continuation; all the work sits in the end-of-list branch, which only the last walk can get through, because only there is the continuation a list. See count-hand/memo.md. Its next byte is at 967; t1.src there has 965 bits at 7,751.63. New target for the counter: 7,720.00 or less.

## The hypotheses
| | Contract | Idea | Agent folder |
|---|---|---|---|
| H1 | all with a loop | A machine search over closed terms finds a list-search loop below 117 bits or 11 steps | knots |
| H2 | shop, swap, counter, escrow | The same finds a record opener below 74 bits, or one leaving no [] behind | knots |
| H3 | same | One term, or two that call each other, does both jobs for less than the two together | knots |
| H4 | all | Among all 101 builtins, half-applied as a case branch or a hit handler, there's another trick like #chooseList's pick | census |
| H5 | shop, swap, counter | A builtin can eat the leftover [] arguments, or put them to use, for less than `\ _` each | census |
| H6 | all | Breeding: parts exchanged between the thousands of right programs on disk give a cheaper one | breed |
| H7 | the five near misses | One bit comes from odd-sized changes made two or three at a time, padding at constants included | breed |
| H8 | shop, swap, counter, escrow | Annealing with wide slack (200 to 400 over the best) reaches layouts the beam searches can't | anneal |
| H9 | counter | Searching whole programs from nothing finds a counter below 7,774.86 | count-synth |
| H10 | counter | One walk that works out the rest first proves "one and no other", without the second search | count-hand |
| H11 | counter | Inputs and outputs in one run of the loop, which changes its own key after the first hit | count-hand |
| H12 | two-of-three | One loop over both lists: the end of the signers moves on to the next key | two |
| H13 | two-of-three | The knot j that isn't applied to itself, shared by the two loops | two |
| H14 | shop, swap | Datum and output opened in step by one routine, first fields compared, rests handed on | pay |
| H15 | shop, swap | The amount's answer goes into the address comparison, so there's one answer and no `false` | pay |
| H16 | shop, swap | The one-redeemer check is what ends the loop, not something picked inside it | pay |
| H17 | time-lock | The deadline test in the loop's hit or end, aimed at the one odd bit of the 704s | small |
| H18 | owner | Loops outside the searched class (a carried value, a pick, arrays, strings) reach 471 bits | small |
| H19 | escrow | early-w's one bit, with 22 lovelace to spend | escrow |
| H20 | escrow | a1 (2 bits to go) and m5 (5 bits) with tricks found since: picks, hits that bind nothing | escrow |
