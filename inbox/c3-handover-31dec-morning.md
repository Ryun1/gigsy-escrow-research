# Challenge 3 handover (31 December 2026)

**Paused by Ryan on 31 December, 12:58 UTC, to search with fresh sessions.** This is the starting point. The first day's version is `inbox/c3-handover-30dec.md`; the full history is `candidates/c3/TEAM.md`.

## The challenge
Issue 78 of Ennyw/Gigsy: eight small Cardano contracts, any language, ends **9 January 2027, 20:00 UTC**. The lowest total over all eight wins. Prices round up. On an equal total, whoever's latest counting entry is older is ahead, so matching a rival isn't enough.

Price = 44 a byte + 0.0577 a mem + 0.0000721 a cpu, averaged over the scored transactions. A bit is 5.5, a machine step 6.93. Only whole bytes count and one bit is always padding, so the useful sizes are 8k-1 bits (663, 671, 703, 847 ..).

## Where Ryan stands: second, 45,713
Level with quant-1-tom, who got there first; kenerik 45,756, iamwilco 45,799, ramosn 45,871 (12:40 UTC). **One lovelace less on any contract is first place.** Nobody has a lower price than ours on any contract. `lab/c3/race.py` (run with `.venv/bin/python`) shows it live.

| Contract | Live | Before rounding | Bits | To save 1 | File in `candidates/c3/` |
|---|---|---|---|---|---|
| secret | 2,234 | 2,233.33 | 317 | 0.33 | `secret/best-2234.src` |
| owner | 3,307 | 3,306.51 | 478 | 0.51 | `owner/batch-gap/3307c.src` (exception) |
| time-lock | 4,996 | 4,995.64 | 699 | 0.64 | `time-lock/best-4996.src` |
| two-of-three | 5,001 | 5,000.38 | 703 | 0.38 | `two-of-three/batch-gap/5001c.src` (exception) |
| shop | 5,935 | 5,934.68 | 788 | 0.68 | `shop/best-5935.src` |
| swap | 6,230 | 6,229.18 | 847 | 0.18 | `swap/best-6230.src` |
| counter | 7,721 | 7,720.39 | 975 | 0.39 | `counter/best-7721.src` |
| escrow | 10,289 | 10,288.57 | 1,471 | 0.57 | `escrow/best-10289.src` |

Cleared spares, if a `/bug` takes one down: `candidates/c3/spares/`.

## What Ryan has allowed
- **Post cheaper versions on issue 78 without asking**, as soon as they are cleared; nothing is held back for the last day. Cleared = the full check passed on the exact file, and an independent agent that didn't design it attacked that file and found no hole.
- **Exact entries only**, with two exceptions that run out of budget in very large transactions: owner 3,307, and the two-of-three of the 5,001 design. Those cover that gap in those two contracts. Any other gap: ask Ryan.
- `/bug` and `/clan` need a yes each. Never push to Ennyw/Gigsy, never push this repository's history, `lab/publish.sh` only when Ryan asks.
- One session posts, so nothing goes up twice. Until the pause that was "Challenge update status"; Ryan decides who it is now.

## From an idea to a post
1. `candidates/c3/tools-b87ff1/check.sh NAME FILE.src`: price, bits, wrong answers, in a second.
2. `lab/c3/keep.sh NAME FILE.src WHO "why nothing but a spend opens it"`: the full check, saved for everybody. A two-of-three with the accepted gap is filed under `batch-gap/`.
3. A blind attack by an agent that didn't design it. Examples: `candidates/c3/w-b87ff1-red/`.
4. Put `N-NAME.src/.hex/.md` in a new `candidates/c3/posts/NUMBER/` (copy the form of `posts/10`), then `tools-b87ff1/post.sh DIR N-NAME:COST:SHA8`. It refuses a file that isn't the cleared one, or one that's already on the thread.
- Never edit `lab/c3/c3.py` without running `lab/c3/escrow_cases.py` after: the escrow's hard cases go missing.

## Searches
- `tools-b87ff1/size.sh SECS NAME FILE.src --slack N --keep N`: trades bits against steps.
- `tools-b87ff1/parts.sh NAME FILE.src TAG whole-options`: replaces parts. Usual options are at the top of the file.
- `lab/c3/moves.sh`, `climb.py`, `build.py`, `refill.sh`: see the 30 December handover.
- About 8 cores for everybody. Take one or two a session, and wrap long runs in `caffeinate -i -s`: the Mac sleeps by itself.

## Searched, so don't repeat
All from the live files, "finished" within the given slack (lovelace a step may cost) and programs kept per size:
| Contract | Size against steps | Result |
|---|---|---|
| secret | slack 260, keep 20, finished | nothing |
| time-lock | slack 260, keep 20, finished | nothing |
| two-of-three (from the 668-bit form, gap allowed) | slack 260, keep 20, finished | nothing under 5,000.38 |
| shop, counter | slack 130, keep 25, finished | nothing |
| swap | slack 130, keep 25, finished; slack 260 **cut off** after 95 s | nothing so far |
Parts searches from the live files found nothing either. **Small changes look used up: a new design is the likelier way.** Ideas that lost, with their prices: `candidates/c3/BLOCKS.md` and the `memo.md` files beside each design.

## Best openings
1. **Two-of-three, #equalsData form:** `two-of-three/w-b87ff1/g668-5002.src`, 668 bits, 5,002.52. At 663 bits it would be about 4,958. The same on bytes: `g698-5002.src`, 698 bits, 5,002.10.
2. **Two-of-three, next signer only against the later keys:** cheap drafts that are still wrong, 4,911.27 and 4,964.65 (`x-398a15/two5/`, `two3/`). Best right repair 5,183.11. The body and the main line are open. Sweeps before 31 December 12:30 UTC don't cover this idea.
3. **Swap needs only 0.18.** One bit over a byte: swap 848 bits, 6,265.34; time-lock 704 bits, 5,037.92.
4. **Blind designers for the two-of-three with the gap allowed:** one was started and stopped at the pause with nothing written. For blind work, keep designers away from BLOCKS.md, TEAM.md, the memos and the shortening-uplc skill.

5. **Never really run:** 398a15's annealer on 5001c and on the 668-bit form (`./line.sh gap` in `candidates/c3/x-398a15/`). Its pairs search from 5001c: "tab" and "mix" finished with nothing, "two" was cut off about halfway; mend-v2 found nothing.

## Read next: the other two sessions' summaries
Both paused at the same time, with no find waiting to be cleared and their claims released.
- `candidates/c3/x-398a15/HANDOVER.md` (398a15): best starts and what each needs, what's finished or cut off, how to run the annealer, pairs, mend-v2 and its queue. Open entries Q147, Q150, Q151, Q152. Its `slot.sh` runs one job on battery, down to 35%.
- `candidates/c3/x-9f68e4/HANDOVER.md` (9f68e4): the likeliest next steps in order, what each run covers, commands. Open entries Q167, Q169, Q171.
