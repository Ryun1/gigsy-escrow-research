# R1: published methods, and one built: break and mend (31 December 2026)

**The method works on old programs and finds nothing on the current best two-of-three or (as far as searched) escrow.** From three older programs `mend` makes in one step a known improvement that `moves.sh` doesn't make in a minute; it fails a fourth control, where three places change. On two-of-three every break in its class was searched to the end; on the escrow, all dropped checks and a third of the other breaks. No find, so nothing went to keep.sh.

Papers, links and ranking: `lit.md`.

## The idea
Drop something a program needs, and see whether some *other* place can do its work for less.
1. **Break**: every node becomes one of its own parts, or a value already in scope, or loses its second branch. Nobody asks whether it's still right.
2. **Localise** (angelic execution, from program repair): stop the machine at each other place. If a transaction that now goes wrong ends without passing there, that place can't mend it, whatever stands in it.
3. **Mend**: fill the place with every term up to a weight. Pieces of the deleted code, and of what stood there, count as one small node whatever their size (FrAngel's fragments). Two filters keep it small: a part that fails on an allowed transaction is dropped, and a heavy term must hold exactly one deleted piece (linear use).
4. A mend counts when it's right on all of the contract's transactions.

Why it's new here: `refill` searches one region and can't bring in code from outside it. `moves.sh` and `join` make listed moves. `anneal` passes through wrong programs, but has the #chooseList pick written in as a move. `mend` isn't told about it.

## Run it
`../slot.sh ./mend.sh NAME FILE.src --guard --w 33 --each 1.5 --secs 200 -v` (only dropped checks, deep), or without `--guard` at `--w 26` (every break). `--slack 40` also keeps dearer programs, which `polish.sh NAME LOG` hands to moves.sh. Source: `mend/src/main.rs`, 177 lines; the machine (`m.rs`, `t.rs`) is refill's. Build: `cargo build --release --target-dir target2` in `mend/`, run with `MEND=target2/release/mend`.

## Control
Baseline: `lab/c3/moves.sh` for 60 s from the same starts (`base/`). Settings for `mend`: `--guard --w 33 --each 1.5`, nothing narrowed (`control/`). All finds: 0 wrong of 10,002 by `moves.sh --check`.

| Start | moves.sh, 60 s | mend | Later known step | Time |
|---|---|---|---|---|
| swap 6,321 | nothing | **6,265.34**, 862 to 848 bits | 6,230 (the same pick, plus polishing) | 24 s |
| shop 5,990 | nothing | **5,934.79**, 799 to 790 bits | 5,946, then 5,935 | 5 s |
| counter 7,905 | nothing | **7,858.21**, 987 to 982 bits | 7,859 | 16 s |
| counter 7,937 | not run | nothing | 7,905 | 28 s |

What it did, in its own words: `broke: (case [#tailList MAP] error K) -> K`, `mended: [#headList v] -> (case v (case MAP (\ _ #chooseList)))`; and on the counter `[#headList D] -> (case D [#ifThenElse TEST])`.

How far to trust it:
- Swap was used while building. The first version missed it (terms were cut short); the two filters fixed that. Shop and counter 7,905 were first run after the settings were frozen.
- I knew the pick when I chose the weights, and 33 is just enough for it. So the control shows the tool holds and finds it, not that weight 33 is right for something unknown.
- Counter 7,937 fails for a reason: the known step drops the check *and* opens the datum another way, so two more places change. By hand the nearest one-place mend is `[(case MAP (\ _ #chooseList)) v17 v18]`, weight 40, about 20 bits dearer.

## Correction (31 December, 06:45 UTC)
`mend-v1` counts the room for a mend in bits only: the old part, plus what the break saved, plus slack / 5.5, less 1. It leaves out the running cost that a dropped part also saves. So **"nothing" from v1 means no program up to the start's own length**: 1 bit less at `--slack 0`, 1 bit more at 12, 2 more at 17 to 20, 6 more at 40. A longer program that wins on running cost was never made. v2 prices the broken program itself, and allows 60 lovelace where it no longer runs.

## Real runs (v1)
| Run | Breaks | Pairs of break and place | Ruled out by angelic runs | Weight | Cut short | Best |
|---|---|---|---|---|---|---|
| two-of-three 5,087, every break | 571 of 571 | 35,625 | 12,294 | 26 | 0 | 5,086.73, itself |
| the same, dropped checks | 40 of 40 | 2,311 | 848 | 33 | 0 | 5,086.73, itself |
| escrow 10,289, dropped checks | 9 of 9 | 1,078 | 671 | 33 | 0 | 10,288.57, itself |
| escrow 10,289, every break, part 0 of 3 | 996 of 996 | 118,925 | 53,258 | 20 | 0 | 10,288.57, itself |

Logs in `real/`. The start came back out of every run, and on two-of-three so did known programs: 5,088.46 (681 bits, best-5089's price and size) and 5,145.85 (656 bits, #equalsData for #equalsByteString, which BLOCKS.md says breaks the batch budget; not run through batch.py here).
**Not searched:** parts 1 and 2 of 3 of the escrow's breaks (`./real.sh esc-all-1 escrow ../../escrow/best-10289.src --w 20 --each 0.2 --slack 20 --part 1/3`, 94 s of processor time for part 0), the escrow above weight 20, and the present best of the other six contracts. `polish.sh` was written and not used: there was nothing new to polish.
The computer slept through most of the night, so the queue, not the search, set how much got done.

## What the class covers, and doesn't
Covered: one break of the listed kinds that saves 9 to 200 bits, then one other place (up to 200 bits) refilled by any term within the weight. Weights: variable or piece 6, builtin or constant 8, application 3, case 5 or 6, lambda 3.
Not covered:
- two places mended for one break; the same change at every use of a helper;
- a break that saves nothing by itself, or puts something longer in;
- new functions that use their argument in the middle: only `\ _ t`, `\ x x`, `\ x _ x`, `\ x [x t]` and `\ x (case x t)`;
- mkCons, constrData, listData, bData, hashes, Values as sets, and numbers other than 0 and 1, unless they're in a kept piece;
- terms are merged when they agree on 6 to 10 sample transactions, up to three visits each. A mend can be lost if it only differs elsewhere.
So "nothing" means nothing in this class, by test on samples, and isn't a proof.

## If somebody goes on
1. **Two mends for one break**: angelic runs already say which pairs of places could do it together. That's the counter 7,937 step. Perhaps a day.
2. **Same mend at every use of a helper**: one hole number at several places, which the machine allows already.
3. Run it on every new layout first: under a minute, and it finds what moves.sh can't.

## Second round (31 December, stopped at the hand-back)
Near misses with v1 (weight 18 to 24, dropped checks 33, slack 12), logs `step/`: swap-848, time-lock-704, shop-h5-false, early-w, t1. Every listed break was run, 3 places were cut short, and nothing came under a best. From time-lock-704 it reached 4,995.64, our own best.
pick3 (slack 17): dropped checks and part 0/3 of the breaks, nothing under 10,316.28. `shift.py START LOG..` shows how finds lie around the Data constant.
`mend-v2` (source `mend/src/main.rs`; v1's is `mend/main-v1.rs.txt`) chains two steps through right programs up to 130 dearer. Counter 7,937 to 7,904.51 passes, with `--only-names --guard --wr 17 --eachr 0.15 --mid 110 --first 0.5 --w2 22 --secs 10`. It was built with that control in view.
Not run: `step0.sh` from pick3-all-1 on (pick3 parts 1 and 2, all of s8h) and all of `step2.sh` (three controls, two of them held out, then two-of-three 5,087, b87-e, escrow 10,289, counter 7,721). `vet.sh NAME BEST LOG..` checks finds.

## Added by the main session, 31 December 2026
The two untuned controls for mend-v2 were run (`step/v3-ctl-two.log`, `step/v3-ctl-tl.log`, about 70 s of search each). **Both failed.**
- two-of-three 5,116 (5,115.33): nothing cheaper, though 5,089 and 5,087 are known. That step swaps which list is outside, so it's a hard one.
- time-lock 5,168: only 5,167.46, though 4,996 is known.

So a "nothing" from mend-v2 is no evidence that a layout is at its floor. The runs on pick3-1490a, two-of-three 5,087, escrow 10,289 and counter 7,721 were stopped to free the core, and weren't finished.
