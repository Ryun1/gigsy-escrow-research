# Round 2 handover (29 December 2026, evening)

**Challenge 3: see `inbox/c3-handover.md`.**

**30 December, about 16:20 UTC: everything here is being made public** at github.com/Ryun1/gigsy-escrow-research, at the user's request ("publish it all, we will work with other participants"). It's one clean commit; the full history stays on this machine because its commits carry a work email. To update it: `lab/publish.sh DIR` into a clone of the public repo, check, commit there with the GitHub no-reply address, push when the user asks. Never push this repo's own branches.

**30 December, 15:08 UTC: THE CLOSE MOVED TO TONIGHT.** Ennyw (comment 8225146964, and 8cb8cc2 in the code): entries close **30 December, 18:00 UTC**, not 4 January; robberies run until 31 December, 18:00 UTC. Challenge 3 (issue 78) opens at 18:00 UTC tonight. Checked in the bot's code (crown.mjs, bot.mjs), unchanged for Round 2 otherwise:
- We hold the crown (11,124) until someone posts 11,012 or less before 18:00, or robs it. We have nothing that answers 11,012.
- Robbed before 18:00: the thief gets an hour, even past the close, and must post less than the cheapest contract still standing (now our 11,038). If they don't, the crown goes to that contract.
- Robbed after 18:00: nobody can post a fix; the crown goes straight to the cheapest contract still standing.
- Any older mention of 4 January or of asking by 3 January below is out of date.

**30 December, 14:10 UTC:** three fresh designers (inbox/Q116-118-fresh2.md) and a new layout joined from one of them (inbox/Q119-x18.md): exact at 11,112, near miss at 10,940 with one hole. Best is still 11,038. Challenge 3 was added to the organiser's repository; I read the diffs (c9d5021, 9f4c29e) and Round 2's judge, thread and closing time are unchanged. The designers' part of `inbox/HANDOFF-w-ideas.md` doesn't include these yet.

**30 December 01:01 UTC: angerman posted 11,047** (comment 8205495820). The bot called it safe, second of the contracts still standing, no crown (11,012 needed). From its posted source it is the same layout as our unposted c10 (`candidates/x0/try/c10.src`): same two helpers, same order, same constant, same price. So a rival now stands where we do and needs the same last few bits. Nothing in it is new to us. The frozen5 queue has finished with nothing under 11,038 (inbox/Q95-y11.md).

Read this first, then:
- `inbox/r2-coordination.md`: all facts, rulings and near misses.
- `inbox/HANDOFF-w-ideas.md`: every architecture idea and why it lost.
- `inbox/r2-handover-92df5d.md`: how to run the brute-force, region and helper searches, the fast check and the red team, with controls.
- `inbox/Q95-y11.md` (top) and `inbox/Q99-w17.md`: how to run the joint-move search, and what's left in its queue.

 Sessions 556f4d (hub), 370e7f, 92df5d and 77ea5f stopped at about 21:50 UTC so that fresh sessions can take over.

## Where things stand
- Challenge: issue 47 of Ennyw/Gigsy. Entries close **2026-12-30 18:00 UTC** (moved from 4 January), then 24 hours of robberies only.
- **We hold the crown at 11,124.** Our **11,038** is also posted and first in the table; it doesn't replace the crown, which takes 11,012 or less. Nothing is in reserve: `inbox/r2-entry-ready.md` is the 11,038 post.
- Rivals: ramosn 11,116, angerman 11,119, kenerik 11,206, odinfree 12,236. They too need 11,012. If the crown is robbed and not fixed, it goes to the cheapest standing contract, now our 11,038.
- The goal is an exact, safe entry **under 11,000**, then 10,901 or less (what answers a rival who takes the crown at 11,012).
- Last thread comment seen: 8225146964 (Ennyw, the new closing time).

## Posting: what the user has allowed
- Standing permission, in the user's words: "yes, post it straight away if someone takes the crown". It covers our best fully tested entry, on that thread only, when a rival has taken the crown. First check that it beats the new crown by 1% (`floor(crown*0.99)`) and survives any new attack. If it can't win, don't post; tell the user.
- Everything else needs a yes first: improvements while we hold the crown, a last entry before the deadline, `/break`, other threads.
- A fresh session should confirm with the user that this still holds for it. Only one session posts.
- **Confirmed by the user on 29 December, about 22:15 UTC: session b87ff1 is the only poster**, with this same standing permission.
- Exact entries only. Never drop a check because the tests miss it. Never push to Ennyw/Gigsy or open issues there.

## Before calling anything exact
1. `candidates/y11/verify.sh FILE.src`: price, fast.sh, trap2, trap_refscript, witness, refund batches, large awards, hostile tags.
2. `.venv/bin/python lab/r2/check.py round2 FILE.src --full` (about 2 minutes). 8 differences marked impossible are expected (a refund with an empty redeemers map).
3. The CURRENT judge (see below): 51,193 transactions, about 80 s.
4. `candidates/r3-orch/arena.mjs` and `candidates/x-red/arena-new.mjs` for random attacks; a red team that didn't write it.
The kit and the judge both passed a design that runs out of budget on 99 refunds (w19/n1), so step 1 isn't optional. Not run on anything: the node's own evaluator.

**Current judge.** `third_party/Gigsy-round2` is the OLD judge (before about 10:15 UTC on 29 December). To rebuild the current one: clone https://github.com/Ennyw/Gigsy into an empty folder outside this repo (checked at commit b5f55af), link or install its node_modules, copy `candidates/r3-orch/judge/ours.mjs` to its `scripts/round2/`, then `node scripts/round2/ours.mjs FILE.hex ..`. `lab/r2/tohex.py FILE.src` writes FILE.hex next to the source.

## Watching (stops with the old session; start again)
- Thread, contract, judge and rules: `candidates/r3-orch/watch.sh $(cat candidates/r3-orch/watch.args)`. It exits on any change or after 8 hours; `watch.beat` is its heartbeat.
- Any exact program under a price in the work folders: `.venv/bin/python candidates/r3-orch/hunt.py 11038`.

## What today settled
| Question | Answer |
|---|---|
| Joint-move search (Q95) from snap5, c10 and both 10,937 files, builds frozen to frozen4 | all end at 11,038. Finds only, never evidence of a floor: it failed two of four unseen plants |
| Other ways for `search` and `open` to talk to callers (Q101) | none beats today's; nearest 11,126 |
| Contract inside the own-input search (n1, 11,103) | unsafe: runs out of budget at 99 refunds. Best safe form 11,214 |
| Other helper pairs (Q102 to Q104) | 11,082 (same family as snap5), 11,190, 11,822, 12,307 |
| Three fresh designers with our tricks but not our layout (Q106 to Q108) | 11,430, 11,503, 11,395 |
| Search hit that returns whatever waits (identity hit, Q109) | best 11,181; can't be counted under 11,038 |
| Unused ledger guarantees (Q110, Q111) | 7 new ones, none saves a bit |
| Award endings that eat spare arguments | none free; one near miss at about 11,017 on paper |

## Best open leads, in order
1. **The whole-map layout** (inbox/Q112-w26.md, Q113-w27.md, x15-triple.md). The opened redeemers map waits behind the award, which ends in `#tailList`: 10 bits and 4 steps less than snap5. It then lacks a proof that the redeemer's leftover fields are empty. Room: +3 bits on snap5 (10,963) or +11 (11,007, enough for the crown); +6 on c10 (10,972); +29 for that and the tag together on c10 (10,993). All assume good padding. The ending has been searched: nothing under +26. **Finished 29 December, 22:25 UTC (Q114, inbox/Q114-x16.md):** the redeemer's opening has nothing within budget (by machine, controls passed); the payment and the key check cost +27 at least (by count and argument, not searched). What's left of this lead is frozen5 on its files (lead 2).
2. **frozen5 on that layout and again on snap5 and c10** (inbox/Q95-y11.md, top section). Earlier builds never looked at endings inside checked values, where most of the award sits.
3. **10,937 without the tag proof** (`candidates/r3-orch/UNSAFE-10937-notag.src`): room 9 to 11 bits, cheapest known 15.
4. **c10 needs 4 real bits at no extra step** for about 11,003.
   **Region repairs of the whole-map files, a4 and a1, and the withdrawn region searches on e1 (Q115, inbox/Q115-x17.md): nothing in any finished region.** Use candidates/x16/refill22, never refill20 with --link: it reached 55 GB.
5. Weakest part of what's been searched: a new `search` and a new `open` changed together.

## Honest odds
Every tool and every hand design ends at 11,038 or above. Under 11,000 needs a proof nobody has found, or a layout nobody has thought of. What has worked before: an agent that hasn't seen the work, and ledger facts, not polishing.

## Not in the commit (still on this machine)
Compiled programs, Rust build folders, downloaded ledger sources and some very large debug logs: see `candidates/.gitignore`. Kept on purpose: the frozen search programs, whose hashes are recorded, `candidates/x0/fast/refill` and `kitcases.pkl` (fast.sh uses both) and `candidates/y2/work/cases` (every search build reads it).

## Entries left open
- Q50: closed on 30 December, 09:03 UTC (refuted, cell), by b87ff1.
- Q95 and Q99 are queued because their searches aren't finished. Q72 and Q93 are queued and undecided: Q95 took over their question.
- `candidates/w0/SECRET` holds the hidden tests and their answers. They're no longer blind: a new build needs new ones.

## Practical
- The laptop was on battery from 20:30 UTC. The 60 W charger can't carry a full load: about five searches at nice 10 or higher, and keep the lid open.
- Other projects use this machine too: stop only what you started.
- Q65 (blind design b1) was stopped by a safeguard: don't restart it.
