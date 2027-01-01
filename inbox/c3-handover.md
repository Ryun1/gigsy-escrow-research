# Challenge 3 handover (1 January 2027)

**Wrapped up on Ryan's word, 1 January 2027, 15:00 UTC.** Start here. Earlier versions: `inbox/c3-handover-31dec-morning.md` (searches of 30 and 31 December morning, still true) and `inbox/c3-handover-30dec.md`. Full history: `candidates/c3/TEAM.md`. What was tried and what it cost: `candidates/c3/BLOCKS.md`.

## The challenge
Issue 78 of Ennyw/Gigsy: eight small Cardano contracts, any language, ends **9 January 2027, 20:00 UTC**. The lowest total over all eight wins. Prices round up. On an equal total the older entry is ahead.

Price = 44 a byte + 0.0577 a mem + 0.0000721 a cpu, averaged over the scored transactions. A bit is 5.5, a machine step 6.93. Useful sizes are 8k-1 bits (695, 703, 1,455, 1,463 ..).

## Where Ryan stands: first, 45,598
quant-1-tom is level but later; kenerik 45,641, ramosn 45,785, iamwilco 45,799, angerman 46,059, Ennyw 46,161. **Anybody who saves 1 lovelace on any contract goes ahead of Ryan**, and so does Ryan clear of quant-1-tom. `.venv/bin/python lab/c3/race.py` shows the table. `candidates/c3/coord-f46f26/watch.sh` looks every 5 minutes and ends when a price changes; it isn't running now.

| Contract | Live | Before rounding | Bits | File in `candidates/c3/` |
|---|---|---|---|---|
| secret | 2,234 | 2,233.33 | 317 | `secret/best-2234.src` |
| owner | 3,307 | 3,306.51 | 478 | `owner/batch-gap/3307c.src` (exception) |
| time-lock | 4,996 | 4,995.64 | 699 | `time-lock/best-4996.src` |
| two-of-three | 5,001 | 5,000.38 | 703 | `two-of-three/batch-gap/5001c.src` (exception) |
| shop | 5,935 | 5,934.68 | 788 | `shop/best-5935.src` |
| swap | 6,230 | 6,229.18 | 847 | `swap/best-6230.src` |
| counter | 7,721 | 7,720.39 | 975 | `counter/best-7721.src` |
| escrow | 10,174 | 10,173.78 | 1,463 | `escrow/best-10174.src` |

Everything cleared is posted. Posted on 31 December: two-of-three 5,001 (12:03 UTC) and escrow 10,174 (14:05 UTC).

## What Ryan has allowed
- **Post cheaper versions on issue 78 without asking**, as soon as they're cleared: the full check passed on the exact file, and an independent agent that didn't design it attacked that file and found no hole. Nothing is held back.
- **Exact entries only**, with two exceptions for very large transactions: owner 3,307, and the two-of-three of the 5,001 design. Any other gap: ask Ryan.
- **Asked, not answered:** may a cheaper two-of-three of another design be posted if its large-batch gap is no worse than the live one's? Until there's a yes, ask.
- `/bug` and `/clan` need a yes each. Never push to Ennyw/Gigsy, never push this repository's history, `lab/publish.sh` only when Ryan asks.

## From an idea to a post
1. `candidates/c3/tools-b87ff1/check.sh NAME FILE.src`: price, bits, wrong answers, in a second.
2. Escrow only: `candidates/c3/coord-f46f26/deadline/sweep.py FILE.src` and `extra_field.py FILE.src` (0 differences wanted). They cover two holes that real drafts had.
3. `candidates/c3/coord-f46f26/repair/polish.sh NAME FILE.src 2` (escrow): brings a new layout down by itself.
4. `lab/c3/keep.sh NAME FILE.src WHO "why nothing but a spend opens it"`: the full check.
5. A blind attack by an agent that didn't design it: brief in `coord-f46f26/RED.md`, example in `coord-f46f26/find-10174/red/`.
6. Files in a new `candidates/c3/posts/NUMBER/`, then `tools-b87ff1/post.sh DIR N-NAME:COST:SHA8`.
- Never edit `lab/c3/c3.py` without running `lab/c3/escrow_cases.py` after, and then `sweep.py ANY.src --add`: the escrow's hard cases go missing otherwise.

## What's searched out
- **Escrow, one place at a time:** the live file and all 900 rewrites of the nearest other layout, d6b (`x-c05188/e-pairs/d6b.src`, 10,182.00, 1,460 bits). By hand on d6b: every check, the payment, the order, the ending. Four new layouts from scratch, nearest 10,311. Who did what: `x-c05188/ESCROW.md`, parts and floors: `x-c05188/PARTS.md`.
- **Two-of-three, one place at a time:** every right program we have under 5,060 (1,654 in `coord-f46f26/repair/two/o3.tsv`), and the 89 nearest with one to three kept pieces.
- **Two-of-three, several places at once:** the finished groups in `x-9ee18e/typed/memo.md`.
- **Naming a value once, joining two reads of one list:** two-of-three finished; escrow naming finished. Joining on the escrow is **not evidence yet**: its planted control failed (`x-13b178/letopt/memo.md`).
- The other six contracts were paused on 31 December, when Ryan said to focus on these two.

## Openings, likeliest first
1. **9ee18e's search that changes several places at once.** Two-of-three: six groups on g668, then ksy-3-PSR-L and sky-g-PSR-L; many hours, state saved: `./all.sh long2.txt` in `x-9ee18e/typed/` (without slot.sh in front). Escrow: only designed, not built (`x-9ee18e/etyped/memo.md`).
2. **Escrow's last expression, by price:** c05188's `x-c05188/e-joins/` and `e-joins2/`. Cut off: `(case X #chooseList)` as the ending, `unit` on each path, the datum slot. First run the controls of its new engine pj2 (command at the end of `e-joins2/memo.md`): only two-a has passed, on the build before a fix.
3. **Joining two list reads on the escrow:** `x-13b178/letopt/join/resume.sh`, about 35 minutes awake, syntax checked only. Look at the two plants first: `escrow-r1200.tsv` must show 10,173.78 and 10,209.74.
4. **Nearest windows:** two-of-three at 698 bits, 5,002.10, needs 3 bits with about 42 more run allowed; 668 bits, 5,002.52, needs 5. Escrow d6b needs 5 bits, or 9 less run at up to 3 more bits. Swap needs only 0.18 off.

## The Mac
- It sleeps when the lid is closed, even on mains, and `caffeinate` can't stop that. Every search stalls.
- Heavy jobs go through `candidates/c3/x-398a15/slot.sh`: two on mains, one on battery, none under 35%. It ran out of memory once at 16:05 UTC on 31 December; keep each job under about 1.5 GB.

## The sessions
f46f26 coordinated and posted; 9ee18e, c05188 and 13b178 searched. All were asked to stop and save at 15:00 UTC on 1 January. All three confirmed they stopped, with nothing cheaper unposted. Their last word is at the end of `candidates/c3/TEAM.md`.
