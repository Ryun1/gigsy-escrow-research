# Rivals' two-of-three, shop and swap, part by part (session 0d26ba, 30 December 2026)

Nothing here beats our best. No rival has a part that's cheaper than ours and fits. Prices are before rounding, from `raw.py CONTRACT FILE..`; `steps.py` lists the builtins of one scored run with their costs.
`same.py` compares programs with the names taken off.

## Small run costs (lovelace), for equal bits and steps
| Change | Gain |
|---|---|
| #tailList for #headList | 0.107 |
| #dropList one place less | 0.141 |
| #lessThanEqualsInteger for #lessThanInteger | 0.105 |
| one-branch `case` for #headList, tail named and unused | 0.92, 7 bits more |
| the same for #tailList | 0.80, 7 bits more |
| pair opening, `(case [#unConstrData x] (\ _ f (case f K)))` for `(case (case [#unConstrData x] #dropList) K)` | 1.72, 5 bits more, and the tag is no longer checked |

## Two-of-three (time, who, price; then what differs from k5)
- 1844 ramosn 5,424.3; 1904 quant-1-tom 5,381.2; 1913 Ennyw (our own u1); 1921 quant-1-tom 5,348.2: signers outside, three keys tested in line with a partly applied #equalsData. The old family. The continuation carried as an argument, the shared success branch: both dearer than a search that returns the rest.
- 1931 iamwilco 5,158.0, 685 bits, 129 steps: search that returns the rest, run twice, keys as the inner loop. The same program as our `x-f4d10f/loops/t6a.src`. Pair opening for the context. Data comparison: BREAKS BIG BATCHES, below.
- 1942 quant-1-tom 5,115.3: the same program as our best-5116. 1953 iamwilco: that with the two sides of the comparison swapped, same price.
- 1950 ramosn 5,086.7: k5 with the pair opening. Same price as our m5087 (which writes it `(\ _ f f)`), not the same program.

## Shop
- 1843 ramosn 6,527.1: opener without the tag (`(case x (\ _ f (case f k)))`), purpose opened by hand.
- 1904 quant-1-tom, 1913 Ennyw, 1914 ramosn, 1918 quant-1-tom, 6,152 to 6,294: tag opener; outputs by `(case [#tailList t] (\ outs rest ..))` with rest named and drop 6. 1914 gives the outputs' tail to whichever branch comes out; 1918 names it before the test.
- 1932 iamwilco 6,075.4: hoists the empty string, `[(\ e .. [#lookupCoin e e V]) $]`. New to us. The second `$` costs 24 bits, a name 12, but the binding costs 8 and 12 for the first use: 8 bits and 2 steps dearer. In our 5,990: 6,109.0 (`h0-one.src`).
- 1936 quant-1-tom 6,043.2: price by `(case rest (\ p _ ..))`: 7 bits for 0.92, filling free bits. Known. We have 0 usable bits.
- 1936 ramosn 6,044.3; 1953 iamwilco 6,044.2: the same with #lessThan or #lessThanEquals. Our 5,990 differs by the self argument last (1.5 steps) and the redeemers check round the info list (padding).

## Swap
- 1843 ramosn and 1913 Ennyw 6,569.6: the same program as each other. 1904 6,493.6, 1918 6,472.8 quant-1-tom, 1920 Ennyw 6,678.5: earlier forms of our layout.
- 1932 iamwilco 6,320.506: the same layout as best-6321, not the same program: #lessThanInteger with the sides swapped and the two hits the other way round, unused leftovers named in the datum's branch and not in the hit. Ours is 6,320.401.

## Transplants and sweeps
- `s1.src`, swap **6,320.011**, 862 bits, 158 steps: g-in with the info record reached by #tailList. Hit hands back `[#dropList 6]`. 0 wrong of 10,002 and of attack.py's 12,000. Still rounds up to 6,321: 158 cpu too many. The 512 combinations of w2-0d26ba/gen.py have the same floor, 6,320.011.
- `vary.py`: 96 arrangements of s1. Next below s1 needs 7 bits (we have 1): 6,363.1 with 869 bits.
- `vary2.py`: 72 openings for k5's loops: 5,086.734 (686 bits) is the lowest, then 5,088.456 (681). 128 arrangements for shop: 5,989.882 is the lowest.
- `vary3.py`: pair opening in the shared opener, with the own reference skipped by hand: swap 6,513, shop 6,226. Two-of-three with a helper `(\ p [#unConstrData (case p (\ _ #headList))])`: 688 bits, 5,179. Signers found again for every key: 674 bits, 5,208.

## Why the last fraction doesn't come
- Swap needs 0.012 less than s1. Every swap at equal bits and steps is already used; what's left of 3 #headList and drop 6 costs 7 bits a change.
- Two-of-three needs 0.734 less with 1 usable bit. The equal-bit changes give 0.107 or 0.141 each, and there aren't seven. From k5 (681 bits) 2 bits fewer is a byte: up to 5 more steps for those 2 bits would still win.
- Shop needs 0.882 less with 0 usable bits.

## Holes
- iamwilco 1931 two-of-three, batches: the first two keys sign, the others sort after the first of them. `batch.py` counts 347 batches that fit the organiser's budget and not theirs, e.g. 34 locks, 70 other signers, their places adding up to 2,357, 11,143 bytes: organiser's accepts, theirs needs 10.02G cpu of 10G and is refused. Rows 1 and 2: 538 and 437. Overtaken by their 5,116, which has none.
- Nothing else found: all refuse every other purpose (c3.py other), swap and shop agree with the organiser's on the attack.py sets.
