# "Exactly one output at our address", other ways (c-second, session c05188, 31 December 2026)

**No find.** `counter/best-7721.src` (u0 below, 975 bits, 7,720.39) stands. The nearest new program is `e-twice.src`: 975 bits, 7,781.81.
The restart costs 74 bits. Only writing the search twice is under that (72, count-two's u4, about 11 steps more). The others move the cost into the loop or the first calls.

`mk.py` writes the programs, `outs.py FILE..` is the outputs test: 307 transactions with 0 to 5 outputs at our address, in every place among the others, right ones and wrong ones (old number, other value, no datum, a hash). "Measured" is check.sh, 0 wrong of 10,002; all files also have 0 wrong of 307. My bit counts by hand agreed with every program built. No full check, attack.py or large batch was run.

## What the 74 bits are
`[(\ S [S (\ _ _ S)]) (case r W)]`: naming 8, first call 16, `(\ _ _ S)` 20, making S 30.
With W as it is, no name leaves 34 + K. K has to restart with the output's fields as k, so it needs S, W with our output, or the loop itself. A bare name (12) would do if a hit handed over just what that name takes: 28 bits less. Every way I found to arrange that costs 48 or more elsewhere (first six rows below).

## Built (measured; bits and run against u0)
| File | Price | Bits | Run | Idea | Where it's lost |
|---|---|---|---|---|---|
| e-twice | 7,781.81 | 0 | +61 | e7746 with the search written twice and no name: exactly the 2 bits it lacked | our output opened twice |
| inputs-rest-is-refusal | 7,830.08 | +13 | +22 | the answer has to be unit, so the pick is `[#chooseList TAIL unit]` and takes the rest of the inputs, still on the stack, as its other answer: a second redeemer answers with a list | the pick no longer replaces a #headList |
| starter-is-k | 7,961.16 | +36 | +21 | a hit hands k the loop's own z, `(case V [k z])`, and the first k is the starter itself, `(\ z _ _ [z z])` | output search is 74 again; k carried in a miss +16, the hit +16, the input handler +4 |
| skips-by-case | 7,995.78 | +36 | +55 | S skips two arguments and so is its own k; `(case r S)` supplies two for 18 bits (count-hand's u8 paid +86) | both first calls +28, two lambdas +8 |
| search-is-k | 8,061.57 | +45 | +77 | a hit is `[k key V]`, so W's own body is k and restarts itself | the input handler has to open V (+26), the record opener at both calls (+25), the hit +14, W -20 |
| found-is-key | 8,112.50 | +49 | +84 | the third walk starts from what the hit left: its address is the key, its fields V, our value k. The end compares k with V's first | the same places, and K 36 |

## Counted by hand (bits against u0)
| Idea | Bits | Why |
|---|---|---|
| k takes the skipped place: `S v rest R t` with k = rest, R an argument of its own for the end | +43 | W needs our output without the leftover [], and each first call a dummy |
| a hit is `[k V]`, W skips one more | +48 | +27 with our output opened twice; the input handler opens V, +22 |
| a hit is `[k x]`, x the record we search for, k = W: `W x R t` restarts by itself | +62 | outputs alone -11, but x must be named (+16) and the old number read out of info again (+55) |
| hit is plain k, S its own k | +91 (count-two) | the old number would have to cost 73, the cheapest I found is about 145 |
| foldr: the rest checked first, the hit combines | | the inputs after ours would be walked too, about 303 to run. When only the hit does it, it's e1 (981 bits, 7,860.40) |
| state's type refuses a second hit: the first makes it a number, the second does #unIData on it | | needs a state, so s1's frame: 961 bits, 7,807 even with a free stop |
| the count and "one higher" in one number | unsafe | two outputs with chosen numbers add up |
| `[#dropList DIFF MAP]` empty for "one higher" and "one redeemer" | unsafe | a difference of 2 passes too |
| length, filter, comparing the whole rest | | a3 in x-9ee18e/count: 1,235 bits |
| END as another walk, `[z z]`, so that one search eats several lists | | it ends in a function, never in an answer |
| `[S [S DIFF]]` over the redeemers' tail and then the rest (e7746's frame) | +11 | 26 for the check where e7746 pays 17 |

## At least once, and one loop for both searches
- **At least once costs 0.** At the end k is still a handler, and whatever opens k refuses it.
- **Stop at the hit, or go to the end:** in u0 the loop is the same and only k differs: input handler with one `\ _` for the rest (4 bits), output handler `(\ _ _ S)` (20) with S named (24: 8 for the let, 16 for the first call).
- Loop handed over by the hit: +36. State in the loop: 953 to 961 bits for the whole program, but about 300 to run for the input after ours.

## Facts for others
- The script's answer has to be unit, so a leftover on the stack can be the bad answer of a #chooseList. It saves a `\ _` (4 bits) where a pick on the final unit is wanted anyway.
- `(case LIST f)` is the cheapest way to pass two arguments nobody reads: 18 bits against 32.
- `[k z]` with `(\ z [z z])` as k restarts a loop without naming it, where the loop takes its state after z.

## What would have to change
- e7746 at 975 without opening our output again (7,702), or e-twice with 61.5 less run.
- A hit that gives the inputs the old number and the outputs a bare restart, for under 20 bits in all.
