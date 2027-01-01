# Handover from session 398a15 (paused 31 December 2026, 12:59 UTC, at Ryan's request)

The other session's handover: `candidates/c3/x-9f68e4/HANDOVER.md` (class search, escrow port, shop and swap).

Nothing of mine is running. **No find is waiting to be cleared.** Paths are from this folder (`candidates/c3/x-398a15/`) unless they start with another. The rules, the board and who posts are in `inbox/c3-handover.md`.

## Where the 20 ideas stand
One win: H10 (Q154), counter 7,734 to 7,721, posted. 15 refuted: Q145, 146, 148, 149, 153, 155 to 164, each with a memo.md in its folder. Four open, claims released so a new session can claim them:

| Entry | Idea | State |
|---|---|---|
| Q147 (H3) | loop and opener searched as one | `knots/`. Nothing found, not complete: s2-251, s2-259, jj214 with 0 right, j198 with 4 right. Go on with `./slot.sh knots/j1.sh` (330 s a turn) |
| Q150, Q151 (H6, H7) | breeding programs, spare bits | `breed/`. Counter and two-of-three done, nothing. 8 jobs left in `breed/jobs/` (escrow first, its library is repaired). `cd breed && ../slot.sh ./batch.sh`, about 9 minutes a turn. The control hasn't passed unattended |
| Q152 (H8) | annealer | `anneal/memo.md`. Nothing under a live price. Jobs below not run |

## Best starts (0 wrong of the quick tests unless it says so)
| Contract | File | Bits | Price | Needs |
|---|---|---|---|---|
| two-of-three | `anneal/starts/two-5001c.src` (live) | 703 | 5,000.38 | 0.38 |
| two-of-three | `anneal/starts/two-668.src` | 668 | 5,002.52 | 5 bits less at up to 41 more run, or 2.52 less run at up to 671 bits |
| two-of-three, WRONG | `two5/UNSAFE-endless-lazy.src` | 664 | 4,911.27 | pass over strangers: 7 bits and 88 run, or 15 bits and 44 run |
| two-of-three, WRONG | `two3/UNSAFE-asc-d.src` | 686 | 4,964.65 | a repair for 1 bit and 35 run; best right repair `two3/gap-after-d.src`, 719 bits, 5,183.11 |
| two-of-three without the batch gap | `two4/n651.src` | 651 | 5,103.58 | no use for the total now 5,001 is live |
| escrow | `anneal/starts/esc-s8.src`, `esc-pick3n.src` | 1,493, 1,492 | 10,305.90, 10,309.36 | 17.4 and 20.9 less run, or 6 and 5 bits less |
| escrow, designed blind | `anneal/starts/esc-l10.src`, `esc-a11.src` | 1,521, ? | 10,636.17, 10,675.85 | not annealed yet; v4a and l9 came down to 10,668.60 and were still falling |
| shop, swap, designed blind | `anneal/starts/shop-halign.src`, `swap-ga.src` | 799, 862 | 6,000.13, 6,320.40 | not annealed yet |
| counter | `count-hand/t1.src`, `count-synth/found/e7746-tail-returned.src` | 965, 977 | 7,751.63, 7,746.03 | 975 bits from the second is about 7,702 |

Two-of-three may have the large-batch budget gap (Ryan, 31 December 11:59 UTC); so may the live owner 3,307. Everything else stays exact.

## Finished, cut off, not run
- **5001c (31 December, 12:58 UTC):** pairs tab and mix complete, nothing; "two" cut off at about half; mend-v2 nothing; annealer stopped after seconds, so not searched.
- **Two-of-three by hand:** 49 programs in `two3/memo.md`, 33 in `two5/memo.md`, exact work in `two2/memo.md`. The way of keeping the keys and the "one bit of memory" argument are there and in `candidates/c3/BLOCKS.md`.
- **Annealer:** counter 14.0 M tries, two-of-three 12.0 M (exact starts) and 9.1 M (all on disk), escrow 3.4 M, 6.5 M from s8 and pick3n, 3.3 M blind: nothing under a live price.
- **count-synth:** all 30 counter forms and the looser-bound checks, nothing, except `loose-w_vr` and `loose-wvr`, which were too long to finish.

## Running the tools
Everything over 10 seconds goes through `./slot.sh COMMAND`: two at a time on mains power, one on battery, nothing new under 35%.
- **The whole queue, in order:** `./line.sh gap` (two-of-three), and beside it `./line.sh rest` (escrow, then the rest; waits for the first). Finished jobs are in `resume/done.txt` and aren't run again.
- **Annealer:** `NOBATCH=1 TAG=name anneal/blind.sh SECONDS CONTRACT PRICE_TO_BEAT START.src ..`; results in `anneal/tmp/CONTRACT-name.out` ("FOUND" is a hit) and `anneal/arch/`. It prices the batch rule into two-of-three unless NOBATCH is set. Control: swap 6,822 to 6,229.29 in 60 s. It fails to get the counter from 7,756 to 7,734 and the shop from 6,601 under 6,002.
- **Pairs (two changes at once):** put START.src in `pairs/seeds/`, make the .tok with `.venv/bin/python lab/c3/cases.py tok FILE.src`, then `./slot.sh pairs/all.sh NAME` (counter) or `TARGET=5000 ./slot.sh pairs/twoof.sh NAME` (two-of-three, with mend-v2). **No control has ever been passed**, so "complete, nothing" is weak: on shop 5,946, tab and mix completed without finding 5,935 (it may be more than two changes away); "two" there and the escrow control never ran.
- **mend-v2 (break and repair):** 9f68e4's, `candidates/c3/x-9f68e4/r1-superopt/mend/`. It failed two fair controls; its "nothing" says little.
- **A find:** `lab/c3/keep.sh` (the full check), `two2/batch3.py` for two-of-three, `candidates/y11/verify.sh` for the escrow, then a blind attack by an agent that sees only the program and ours.ak.
- **Known gap in lab/c3/moves:** it can't move a `case` out of a list reached by `(case PAIR #dropList)`. Fixed copy: `small/clean/`; lab itself is unchanged.
