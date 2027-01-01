# Two places open at once: g668, e2u, u1, u3 (session 9ee18e, agent fuse, 31 December 2026)
No program under 5,000.00. All searches are core2 (9f68e4's core/p18, copied to core/ here). "Finished" means nothing in that shape at that limit; CUT OFF says nothing.

## Budgets
Win: 663 bits at run 1,260, 671 at 1,216, 679 at 1,172. Fixed parts of g668/e2u: 481 bits, so names, round, end, E and start may total 182, 190 or 198 (g668 187, e2u 197).
Run: 663 bits allow 5 steps more than g668; 671 needs at least 1 step fewer; 679 needs 7 fewer.
In scope: B: x key, n rest of keys, h signer, y rest of signers, w walk, p outer function. Hit: `(\ m m)` returns the walk on (n or h, y). End: gets m (and h, y by order) and must return what the next run takes.

## Ruled out by argument
- Signer first (names y x n h, or h y x n): the start has to rebuild an opened cell, about 60 bits.
- Names x n y h: h has to go between y and m, 36 bits or more, saves nothing.
- y kept in the closure: the keys are named or dug for every signer (measured in ../table.md).
- m as a parameter of B: 16 bits or more, nothing back.
- 679 bits with g668's skeleton: needs 7 steps fewer; about 10 are used and at least 7 needed.

## u1 and u3 (u.sh; table core/open.txt by tab.py: keys from the named option, its tail a on the stack)
The table is fitted to two programs: it gives u1 5,036.22 and u3 5,074.17, as measured by check.sh. Any other opening of the lists is outside it.
Names x n h y fixed. Limits 5,000.005.
| Open | u1 | u3 | Control |
|---|---|---|---|
| start + end | finished | finished | start alone finds u1 (finished) and u3 (cut off after finding it); both open together: no control |
| E + end | finished | CUT OFF | none: E alone at u1's price cut off without finding it |
| main + start | finished for mains to 43 bits | same runs | start open: u1 found, finished; u3 found, then cut off at 10 s |
| E + start | CUT OFF | CUT OFF | FAILED in 50 s, both |
| E + round | CUT OFF | CUT OFF | FAILED in 50 s, both |
main + start is one split for both programs: u3's shape with u1's main and unit in the start is u1.
ml.out: 422 mains of up to 43 bits (lists.py: walk at least twice, SIGNERS once, no builtins, no case with three branches), start open from 28 bits naming p and b. 410 finished, 0 right, 0 cut off. The other 12 crash the tool; read by hand, each hands SIGNERS to a function that drops it, so the signers are never read. Mains of 44 bits and more weren't run (633 of 44 to 46 bits).
E + start by listing the starts (slist.tsv): one small start with E open isn't finished in 20 s, and there are 308 starts of up to 46 bits.

## g668 and e2u (run.sh, log.txt)
Finished, nothing: e2u's E with start and end open; signer-first E with start and end open; g668's outer step `(\ q (case KEYS [q q]))` with start of 28 bits or more and end of 30 or more naming p, and with an end that doesn't name p.
CUT OFF: everything open; g668's step with ends of 12 to 29 bits naming p; outer step open with start and end bounded (its control at 5,002.53 also failed in 55 s). Left there: two blind designers came out at g668.

## How the runs were made
f.sh, g3.sh, g4.sh and g5.sh chained runs of up to 55 s outside the slot, about 16 minutes in all; g3 and g4 were stopped by me part way. The main + start list went through slot.sh.
