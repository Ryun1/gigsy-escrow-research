# Same-step swaps: the table, and every pair of them on all eight (f4d10f, arch/micro, 30 December 2026)

RESULT_LINE

## The figures checked
Baselines with 0 wrong, priced as the judge does (it averages mem and cpu, rounds both, then rounds the price up). All agree with the task's figures, except counter, which moved.
| Contract | Price | Bits | Bits it can still grow | Too much by |
|---|---|---|---|---|
| swap | 6,229.178 | 847 | 0 | 0.18 |
| counter (best-7775) | 7,774.860 | 969 | 6 | 0.86 |
| secret | 2,233.333 | 317 | 2 | 0.34 |
| owner (not clean) | 3,306.508 | 478 | 1 | 0.51 |
| escrow (best-10289, short constant) | 10,288.569 | 1,471 | 0 | 0.57 |
| time-lock | 4,995.644 | 699 | 4 | 0.65 |
| shop | 5,934.713 | 788 | 3, and 3 more before its first empty string | 0.72 |
| two-of-three | 5,086.734 | 686 | 1 | 0.74 |

## The table
Measured by `table.py` on small programs, both ways round, v3-costs.json. Steps cost 6.924 each and are included.
| Change | From | To | Bits | Steps | Lovelace |
|---|---|---|---|---|---|
| head by one-branch case | `[#headList L]` | `(case L (\ h _ h))` | +7 | +1 | -0.918 |
| tail by case | `[#tailList L]` | `(case L (\ _ t t))` | +7 | +1 | -0.811 |
| #dropList 1 for #tailList | `[#tailList L]` | `[#dropList 1 L]` | +22 | +2 | +14.900 |
| tail kept where a head went (a pick turned round) | `[#headList L]` | `[#tailList L]` | +0 | +0 | -0.107 |
| drop one place less | `[#dropList 8 L]` | `[#dropList 7 L]` | +0 | +0 | -0.141 |
| drop before taking the tail | `[#dropList 8 L]` | `[#dropList 7 [#tailList L]]` | +19 | +3 | +28.364 |
| branch of case, then one place less | `[#dropList 8 L]` | `(case L (\ _ [#dropList 7]))` | +6 | +1 | +6.783 |
| second element | `[#headList [#tailList L]]` | `(case L (\ _ #headList))` | -13 | -2 | -21.582 |
| element n: case for the head | `[#headList [#dropList 8 L]]` | `(case [#dropList 8 L] (\ h _ h))` | +7 | +1 | -0.918 |
| open a tag-0 record | `(case (case [#unConstrData x] #dropList) (\ a _ a))` | `(case [#unConstrData x] (\ _ f (case f (\ a _ a))))` | +5 | +1 | -1.722 |
| fields by #sndPair | `(case [#unConstrData x] #dropList)` | `[#sndPair [#unConstrData x]]` | +2 | +1 | +10.362 |
| tag by #fstPair | `(case [#unConstrData x] (\ t _ t))` | `[#fstPair [#unConstrData x]]` | -3 | +0 | +12.077 |
| <= for <, sides swapped, branches swapped | `(case [#lessThanInteger 3 5] unit unit)` | `(case [#lessThanEqualsInteger 5 3] unit unit)` | +0 | +0 | -0.105 |
| sides of < swapped | `[#lessThanInteger 3 5]` | `[#lessThanInteger 5 3]` | +0 | +0 | +0.000 |
| = for <= | `[#lessThanEqualsInteger 3 5]` | `[#equalsInteger 3 5]` | +0 | +0 | +0.613 |
| subtract for <= | `[#lessThanEqualsInteger 3 5]` | `[#subtractInteger 3 5]` | +0 | +0 | +4.194 |
| new = old + 1 by adding | `(case [#subtractInteger 5 4] error unit)` | `(case [#equalsInteger 5 [#addInteger 4 1]] error unit)` | +37 | +4 | +31.525 |
| smaller integer constant | `7` | `0` | +0 | +0 | +0.000 |
| a bool where an integer picks a branch | `(case 0 unit unit)` | `(case false unit unit)` | -7 | +0 | +0.000 |
| #equalsData sides swapped, unlike sizes | `[#equalsData x (data 00)]` | `[#equalsData (data 00) x]` | -4 | +0 | +0.000 |
| keys as bytes for #equalsData, both still Data | `[#equalsData x x]` | `[#equalsByteString [#unBData x] [#unBData x]]` | +30 | +4 | -44.104 |
| keys as bytes, one side read outside the loop | `[#equalsData x x]` | `[#equalsByteString $ [#unBData x]]` | +22 | +2 | -61.137 |
| bytes put back into Data to compare | `[#equalsByteString [#unBData x] $]` | `[#equalsData x [#bData $]]` | +0 | +0 | +71.737 |
| #nullList, then case | `(case L false true)` | `[#nullList L]` | -10 | +1 | +14.137 |
| one entry: #chooseList for a head | `(case L (\ h _ h))` | `(case L (case M (\ _ #chooseList)))` | +36 | +5 | +49.675 |
| one redeemer by #nullList | `(case L (case M (\ _ #chooseList)))` | `(case (case M (\ _ #nullList)) error [#headList L])` | +20 | +2 | +17.466 |
| pick by #ifThenElse for a checked head | `(case true error [#headList L])` | `(case L [#ifThenElse true])` | -5 | +0 | -2.301 |
| #ifThenElse for case on a bool | `(case true unit unit)` | `[#ifThenElse true unit unit]` | +20 | +5 | +40.159 |
| three arguments at once | `[#lookupCoin $ $ [#unValueData x]]` | `(case (constr 0 $ $ [#unValueData x]) #lookupCoin)` | +7 | -1 | -6.924 |
| two arguments at once | `[#equalsInteger 3 5]` | `(case (constr 0 3 5) #equalsInteger)` | +13 | +0 | +0.000 |
| the ADA by walking | `[#lookupCoin $ $ [#unValueData x]]` | `(case (case [#unMapData x] (\ p _ p)) (\ _ v (case (case [#unMapData v] (\ p _ p)) (\ _ n [#unIData n]))))` | +64 | +14 | +52.349 |
| name for a function that's used once, against let | `[(\ y y) x]` | `(case (constr 0 x) (\ y y))` | +16 | +1 | +6.924 |
| loop: self last, first cell a hit | `[(\ s (case L [s s])) (\ s h t unit)]` | `[(\ s [(case L s) s]) (\ h t s unit)]` | +0 | +0 | +0.000 |

What the table says:
- **Only four changes are free of bits and cheaper**: tail for head (0.107), one place less in #dropList (0.141), <= for < (0.105), and the #ifThenElse pick for a checked head (2.30, and 5 bits less). All four are already used wherever they fit.
- The order of #equalsData's sides never matters: it pays by the smaller side. Neither do the sides of <, nor the size of an integer below 2^63.
- The paying changes with bits: 5 bits for 1.72 (open a tag-0 record with two `case`s), 7 for 0.92 (head), 7 for 0.81 (tail), and **new: 10 bits for a whole step, 6.92** (`(case (constr 0 a b c) f)` for `[f a b c]`, three arguments or more; each argument past three saves another step and costs 3 bits less). With two empty strings among the arguments, as in the shop, it's 7 bits.
- **New: naming `#headList`** costs 11 bits when it's written four times, and saves a step each time it runs, less what the name costs. On time-lock that is 4 steps net, 27.7 lovelace. It misses by 17.
