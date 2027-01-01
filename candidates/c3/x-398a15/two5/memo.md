# two5: repairing UNSAFE-asc-d (398a15, 31 December 2026, on battery)

**No find. Nothing right reached 5,000.00.** The nearest from this idea is still `../two3/gap-after-d.src` (719 bits, 5,183.11). Nearest of mine: `peek-old-case.src`, 726 bits, 5,226.20, then `peek-p.src`, 715 bits, 5,238.50.

All prices are measured, before rounding (`p.py`), wrong out of 10,003. `gen.py`, `gen2.py`, `gen3.py` write the programs. They are layouts as written by hand; `moves.sh` ran 7 s each on a few (last section).

## How hits are counted
- UNSAFE-asc-d: behind the search waits: this signer y, the rest m, then one `unit`. A hit is `(\ m _ (case m q))`. The first hit eats m and `unit` and goes on. The second finds only m, so it stays a function, which `(\ _ unit)` accepts. The end of the keys takes y and m and leaves what's below alone.
- gap-after-d: the same, but the first hit hands on (first of m, m) instead of (first of m, rest of m).
- g668-5002: a hit returns m; the main line runs the search again on it. Two results, no counting.

## Why the end needs a memory
At the end of the keys the program has h, y, m and no keys. Right after a hit the signer y has seen only the later keys and must be tried again; after a full round he must be passed over. Both states look the same, (y, m), so an end that sees only those can't be right in both. Something must carry one bit from the hit to the end. The one way round that is `sorted.src`: the signers are sorted, so the bit can be read from the order of y and the next signer. It's right, and dear.
Endless loops don't remove the need: `[p h]` alone never gets past a stranger (1,297 wrong).

## What a repair may cost
| Wrong start | Price | Bits | Run | Wrong | Room to the next step |
|---|---|---|---|---|---|
| ../two3/UNSAFE-asc-d | 4,964.65 | 686 | 1,092.7 | 1,082 | 1 bit, 35 run |
| UNSAFE-asc-p (one start `p = (\ h _ l (case l [(case K h) h]))` that is also the end) | 5,020.04 | 682 | 1,148.0 | 1,082 | none: 687 needs 1,128 |
| UNSAFE-endless-old-lazy (`(\ y [p h y])` as the end) | 4,964.65 | 680 | 1,092.7 | 1,297 | 7 bits, 35 run |
| UNSAFE-endless-lazy (the same signer for ever, one start) | 4,911.27 | 664 | 1,127.3 | 1,297 | 7 bits and 88 run, or 15 and 44, or 23 and 0 |
| UNSAFE-endless | 4,911.97 | 644 | 1,260.0 | 1,297 | 19 bits and 0 run (663), or 27 bits if the run falls 44 |

The endless start is the roomiest, but passing over a stranger costs 18 bits at the least (asc-p), and then the second try is gone again.

## The memory, and where it was put
| File | Price | Bits | Run | Wrong | Memory carried by | Why it lost |
|---|---|---|---|---|---|---|
| ../two3/gap-after-d | 5,183.11 | 719 | 1,135.1 | 0 | m whole, its first by #headList | 33 bits, 42 run |
| peek-old-case | 5,226.20 | 726 | 1,134.2 | 0 | the same as `(case m (\ a _ [q a m]))` | the coordinator's point 1: 7 bits MORE than #headList, not 5 less |
| peek-p | 5,238.50 | 715 | 1,190.5 | 0 | the same, on asc-p | 4 bits less, 55 more run |
| peek-case | 5,281.58 | 722 | 1,189.6 | 0 | the same by `case` | 7 bits more |
| pick | 5,238.50 | 719 | 1,190.5 | 0 | the test picks what is done to q | 4 bits more than naming q |
| inline | 5,275.88 | 742 | 1,095.9 | 0 | no name for the next walk | run only 3 over asc-d, but 56 bits |
| peek-old-inline | 5,498.34 | 788 | 1,054.3 | 0 | the same on the old form | run 38 BELOW asc-d, 102 bits more |
| same-key | 5,481.05 | 743 | 1,301.1 | 0 | the hit goes back to the same key (nobody matches twice) | a comparison more after a hit |
| late-y | 5,534.66 | 755 | 1,266.7 | 0 | other order of arguments: rest first, signer last | the start must turn the pair round |
| cells | 5,394.96 | 735 | 1,259.0 | 0 | the signer as a list, opened in the test: `[q m m]` | a #headList for every comparison |
| UNSAFE-env | 5,112.66 | 698 | 1,152.7 | 294 | what the round itself knows: whole list handed on, the end uses the rest seen by the round that made it | by reasoning: right after a hit at the first or last key, wrong after one at the second |
| env-rest | 5,511.48 | 757 | 1,243.5 | 0 | the same with the rest handed on too | 59 bits more |
| constr | 5,427.43 | 749 | 1,203.4 | 0 | the rest wrapped with its first in a constr | 34 over peek-p |
| two-lists | 5,499.13 | 758 | 1,231.1 | 0 | a second list behind the first; the end takes from one and leaves the other, so they alternate | the first phase needs a second list too |
| phase | 6,379.13 | 918 | 1,231.1 | 0 | a number 0, 1, 2 behind the search | numbers are 18 bits |
| twice-env | 5,684.51 | 794 | 1,196.5 | 0 | the end is a name from outside the body: all keys, all keys again, then the next signer | costs nothing a key, but two knots |
| twice-arg | 6,210.30 | 838 | 1,502.3 | 0 | the end handed on from key to key | 20 bits and 2 steps a key (hand count) |
| two-bodies | 6,065.42 | 878 | 1,137.4 | 0 | two bodies from one function b(what a hit does); the second search tries one later key, then all keys | the hit must build the next walk |
| first, ko-first | 6,821.72, 6,645.48 | 949, 910 | 1,497.7, 1,541.5 | 0 | a yes/no for "this is the walk's first element"; only then the later ones alone | digs again on the ordinary path |
| ko-peek-p | 5,693.95 | 715 | 1,646.0 | 0 | keys outside (lists swapped) | signers dug out for every key |
| UNSAFE-ko-p | 5,275.01 | 682 | 1,403.0 | 772 | keys outside, no repair | |
| swap | 7,177.45 | 1,024 | 1,413.4 | 0 | second search with the roles swapped, keys going round for ever | the inner list must be handed on |
| shrink | 6,041.97 | 822 | 1,422.0 | 0 | none: the keys left over are the state, a miss puts them back with #mkCons | a second loop |
| again | 8,097.13 | 1,208 | 1,321.1 | 0 | on failure the whole search again, hits then going to all keys | two starts, a flag, digging written several times |
| UNSAFE-last-again | 5,483.27 | 771 | 1,127.3 | 346 | next signer while there is one, then the last one for ever | wrong when a stranger comes after the pair |
| sorted | 6,407.27 (6,254.5 after 7 s of moves.sh) | 938 | 1,127.3 | 0 | the signers' order (above) | #lessThanByteString, two #unBData, #mkCons |

UNSAFE-asc-g (5,131.27, 710 bits, 1,082 wrong) is the wrong start in the form that last-again and sorted use.
Some of the large ones write K (the keys, dug out) more than once, so they aren't fair floors: a name would take a good deal off. By hand I don't expect any of them below 750 bits, but that wasn't built.

## What it comes to
- The cheapest way found to carry the bit is m itself, 33 bits. Next is 40 (`case`), then 53 and up.
- So a right one needs a start of about 654 bits at a run of 1,086 or less (33 bits and 42 run under 687 at 1,128). asc-d is 686 at 1,093, that's 32 bits too many. No other start here is close.
- "Use the later keys alone only after a hit at the first key" is right without a second try, but the scored bob + carol hits at the second key, and knowing "first" costs more than m whole.
This is an argument about the layouts I could think of, not a proof about all programs.

## Searches (moves.sh, 7 s, width 30, slack 250)
- inline: 5,275.9 -> 5,238.5, peek-p's price, found by itself (the control).
- peek-p, two-lists, ../two3/gap-after-d, twice-env: nothing better.
- sorted: -> 6,254.5.
- UNSAFE-endless-lazy, asked to repair: nothing right, stopped by itself after 2 s.
Too short to prove anything.

## Not checked
people.mjs, batch.py and attack.py on the right ones: none is a candidate. No exhaustive search of the body: with the test fixed about 155 bits are open, too much on battery.
