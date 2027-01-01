
## What was run
`pairs/` (Rust, run through `run.sh`): takes a program, makes every change at every place, prices it as the judge does and tests it on all the stored transactions. "Micro" changes are the table's, plus every single name, builtin or constant put in the place of every other, arguments and branches swapped, dropped, wrapped or turned round: 1,600 to 11,000 a program. "Whole moves" are the lab search's own rearrangements, all of them and not a sample. About 320 million programs were made.

| Contract | Single changes | Table x any | Any x any | Whole move x any | Spread over right programs | Under the target |
|---|---|---|---|---|---|---|
| swap | all | all | all but a few | all | nearly closed (20 waiting) | 0 |
| counter 7,775 | all | all | all | all | closed | 0 |
| secret | all | all | all | all | closed | 0 |
| owner | all | all | 96% | all | closed | 0 |
| escrow | all | all | **not run** | 402 of 2,650 | closed | 0 |
| time-lock | all | all | all | all | closed | 0 |
| shop | all | all | 97% | all | closed | 0 |
| two-of-three | all | all | 98% | all | not closed (307 waiting) | 0 |

"Closed" means every right program reachable by single changes, within 50 to 90 lovelace counted by the bit, was opened; at most eight of one price were kept, so it isn't a proof.

## One bit over, five times
The nearest misses, each with its run cost already under the target. One bit less at no more than this cost wins.
| Contract | File | Bits | Bits too many | Room for the bit |
|---|---|---|---|---|
| swap | `near/swap-848.src`: the datum opened to the amount by a second `case` | 848 | 1 | 7.66, a whole step |
| escrow | `candidates/c3/escrow/w-0d26ba/early-w.src` (known; verify passes) | 1,472 | 1 | 22.0, three steps |
| time-lock | `near/time-lock-704.src`: context opened by two `case`s | 704 | 1 | 1.08 |
| shop | `near/shop-792b.src`: quant-1-tom's layout, value taken by `case` | 792 | 1 | 0.20 |
| counter | `near/counter-976.src`: one head by `case` | 976 | 1 | 0.06 |
Secret: 324 bits is 5 over. Two-of-three: 688 bits is 1 over but still 1.54 too dear; 651 bits is 4 over with 26 to spend.

I ran the pairs again from these (table x any, and whole move x any), and from quant-1-tom's shop (785 bits) and tl-fA (693): nothing. PENDING_LINE
For the shop I also placed the value's name at every level round the two empty strings, with every split of the unused names (`hand/shop.py`, 48 programs): the bits before and after the strings always add up to 757 and 756 is the most that fits.

## Not clean, or false
- **False escrow finds.** Between 20:55 and 21:09 UTC the shared test file had lost its hard cases, and 252 "finds" came out, down to 10,184. All 252 fail on the repaired file (150 or 151 of 14,046 wrong). They are one kind: the winner's credential is never opened, so an award to a script passes, and the poster's key is compared with something that is never equal to it. Example: `false/UNSAFE-escrow-10184.src`, which fails verify.sh at fast.sh and "hostile tags"; all are in `false/all.json`.
- **Ennyw's two entries under ours aren't exact.** Two-of-three 5,074 refuses 880 of our 10,003 transactions that the organiser's allows. Escrow 10,223 lets out 6 of 14,046 (already in `escrow-new/memo.md`).
- The owner's changes were tried with the others; none is cheaper, so there's nothing to report as not clean.
- `two-of-three/w-0d26ba/n5b.src` (697 bits) is near a byte too, but it already breaks the batch budget, so I left it.

## What carries over
- A tie won't be broken by equal-step swaps: they're used up. It takes one bit, not a cheaper builtin.
- Constants of bytes or Data split the program into parts that fill separately: count both sides (`hand/shop.py` does).
- `run.sh NAME smooth --secs 55 --slack 60 --same 2`, with `SRC=file.tok`, shows in under a minute how far any new layout is from each byte. Worth running on every new layout.
