# two-of-three, second round, session 0d26ba (30 December 2026)

Best: `k5.src`, **5,089** (88 bytes, 681 bits, 159.0 steps), kept as `best-5089.src`. A different structure from 5,116: keys outside, signers inside, and at most one miss.

    s    = the signers' field, still closed, caught as the first cell of the dropped list
    g    = \ x m z: is key x among the signers? yes: answer m (the keys after x). no: [(case m z) h], the next key, with the inner search h as its z
    h    = \ y n h: one signer against x; self comes last, so [(case n h (case m z)) h] is both "next signer" and "next key"
    main = [(\ _ unit) [(case [(case KEYS g) g] g) g]]      find a key that signed, then another one after it

## The three things that made it cheaper than the older "keys outside" (s5, 5,311)
1. **Catch the cell.** `(case [#dropList 8 ..] (\ s _ ..))` and `[#unListData s]` where it's used: 13 bits less than `[(\ sg ..) [#unListData [#headList ..]]]`, about one step more. For a dropped field opened inside a loop in one place.
2. **The handler comes last** (k4): `\ x m z`, called `[(case LIST g) g]`. The same price as `[go go]` for the phases, but the miss may pass something else than g. Three keys and two hits allow one miss, so a delayed error will do: 4 bits less.
3. **One argument for both branches** (k5): the inner search also takes itself last, so `[(case n h (case m z)) h]` gives h to the next signer (its self) or to the next key (its z). 12 bits less than k4.

## A second miss
With two keys missing (only then), z is an inner search, not g. The run then goes round between the first two keys and never ends, or stops at an empty list: refused, in the first case because the budget runs out. `loop.py`: all 60 orders of three keys out of five people, all 32 sets of signers: 1,920 runs, none wrong; 420 of the 960 refusals are endless.
Why it can't open: a run only ends with a list when `x = y`. After a miss of the first key a, z is a's inner search Ha. If b misses too, Ha gets the last key c as a "signer": a = c is false for different keys. What follows is b against the signers again (missed already) or a or b against c (different). c is never compared with the signers and nothing else is.
Repeated keys, not the described datum: tried on 20 cases, the answers are the same as counting would give.
`k4.src` (5,133) ends every refusal by itself, if endless refusals are not wanted.

## Exactness
Only a spend, no datum, redeemer, several locks: exactly as in w-0d26ba/memo.md, the opening is the same (info's fields dropped by its own tag). Two hits are two different places in the datum's list, each equal to a signer.
Batches: `batch.py` uses only the first scored transaction (alice+bob, the two first keys). With keys outside, the dear case is a missing first key, so `batch_row.py` does the same for each scored transaction: no mismatch for k5, k5d, k4 in any. k5 reads each cosigner at most three times, 1,765 mem and 0.34M cpu a time (theirs 3,130 and 0.90M), so it's never dearer than theirs. k5d has no batch mismatch either (at most 68% of the cpu), but one lock costs more cpu than theirs from 6 cosigners on.

## Layouts
Wrong answers counted with moves.sh --check on 10,003 transactions: 0 for k1, k1d, k2g, d2, f1, o1, o4, o4d, k5, k5d. The others are priced only. "Batch" is batch.py.
| File | Price | Bits | Steps | What | Why |
|---|---|---|---|---|---|
| **k5** | **5,089** | 681 | 159 | above, on bytes | won; full check passed |
| k5d | 5,104 | 651 | 141.7 | k5 with equalsData | 4 bits over a byte (5,060) |
| k4 | 5,133 | 693 | 159 | handler last, a delayed error after a miss | 12 bits more than k5 |
| k4d | 5,148 | 663 | 141.7 | the same with equalsData | |
| k1 | 5,213 | 710 | 157.7 | 5,116 with the lists swapped, signers read once | 4.33 comparisons, not 4 |
| k1d | 5,273 | 680 | 140.3 | the same with equalsData | |
| k1i | 5,296 | 690 | 176.3 | signers read for every key | 20 bits less, 19 steps more |
| k1t | 5,349 | 730 | 159 | k1, the key's bytes opened once | too few comparisons a key |
| k2, k2g | 5,329, 5,264 | 726, 714 | 162, 159 | no recursion over the keys: `[s [s s]]` | the chain costs what `[e e]` costs |
| k2gd | 5,279 | 684 | 141.3 | k2g with equalsData | |
| k3 | 5,304 | 732 | 151.7 | one inner search built once, key's cell last | the key goes along with every signer |
| d1 | 5,575 | 733 | 190 | at most one miss, success when the keys run out | always 5 comparisons, three outer rounds |
| d2 | 5,504 | 718 | 192 | the same as a fold: state #unBData, a miss applies it to the key, a second one applies bytes and fails | same |
| f1 | 5,495 | 747 | 167 | fold over the signers, state `\ _ _ z z`, a hit is `[t t]` | FAILS batch |
| o1, o1d | 5,333, 5,334 | 736, 706 | 150, 134 | one recursion over both lists, key's tail last | FAILS batch; the keys are named in three places |
| o2 | 5,389 | 736 | 158 | the same on whole lists | opens the signers' cell every time |
| o3 | 5,336 | 746 | 144 | one recursion, signer's cell last | |
| o4, o4d | 5,354, 5,355 | 740, 710 | 153, 137 | o1 with the self-application shared | FAILS batch |
| b1 | 5,290 | 729 | 106.3 | u5's three tests as one bool | 2 bits less, 2.6 steps more than u5 |
| b2 | 5,369 | 791 | 115.7 | three tests on bytes | 60 bits |
| b3 | 5,625 | 766 | 129.3 | three tests and f1's state | |

## By hand only, dead
- Majority of three bools: about 150 bits over. Handlers for "one more" and "both must": 62 bits over.
- One comparison for three keys: `(x-a)(x-b)(x-c) = 0` needs bytes to integer and loops over the keys anyway; a remainder of the product isn't exact; a Value with the keys in it needs three insertCoin, 100 bits each. No builtin tests membership in a list of Data.
- The other keys first after a hit (saves 1.33 comparisons, about 32 bits' worth): about 105 bits.
- Sorted merge: the datum's keys aren't sorted.
- One opener for c, info, Some: 6 to 21 bits over here.

## For a machine search
`k5.src` first: 681 bits, **2 fewer is a byte (5,045)**. `k5d.src`: 651, 4 fewer is a byte (5,060). Then `k4.src` (693, 6 fewer), `k1.src`. Check finds with `batch_row.py 0`, `1` and `2` too, not only batch.py.

Files: `gen.py`, `gen2.py`, `gen3.py` write the programs, `p.sh` prices, `loop.py` tries second misses.
