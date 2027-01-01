| Move (the value it starts from not counted) | Bits | Steps | Builtins | Lovelace, once |
|---|---|---|---|---|
| mention of a name | 12 | 1 | 0.0 | 73 |
| `[#unConstrData x]` | 15 | 2 | 3.6 | 100 |
| `[#headList x]`, `[#tailList x]` | 19 | 3 | 7.8 | 133 |
| `(case x (\ _ #headList))`: second element, or first field of a pair | 25 | 4 | 7.8 | 173 |
| `[#dropList 7 x]` | 41 | 5 | 9.6 | 270 |
| `(case pair (\ _ [#dropList 7]))` | 47 | 6 | 9.6 | 310 |
| `(case pair #dropList)`: by the tag | 21 | 3 | 8.8 | 145 |
| `[#dropList TAG x]`, the tag already named | 35 | 5 | 8.8 | 236 |
| `[#sndPair pair]` | 23 | 4 | 12.1 | 166 |
| `(case pair (\ _ y y))` | 26 | 4 | 0.0 | 171 |
| `(case x (\ a b ..))`: names both | 14 | 3 | 0.0 | 98 |
| name a value, `[(\ v ..) x]` | 8 | 2 | 0.0 | 58 |
| name `#headList`: once | 23 | 4 | 0.0 | 154 |
| name `#tailList`: once | 23 | 4 | 0.0 | 154 |
| name `#unConstrData`: once | 19 | 3 | 0.0 | 125 |
| name `#dropList`: once | 23 | 4 | 0.0 | 154 |
| name `#sndPair`: once | 27 | 5 | 0.0 | 183 |
| helper `(\ x [#unConstrData (case x (\ _ #headList))])`: once | 64 | 3 | 0.0 | 373 |
| its call `[g x]` | 16 | 9 | 11.5 | 162 |
| helper `(\ x [#unConstrData [#headList x]])`: once | 58 | 3 | 0.0 | 340 |
| its call `[g x]` | 16 | 8 | 11.5 | 155 |
| helper `(\ x (case [#unConstrData x] #dropList))`: once | 60 | 3 | 0.0 | 351 |
| its call `[g x]` | 16 | 8 | 12.4 | 156 |
| helper `(\ x (case [#unConstrData (case x (\ _ #headList))] #dropList))`: once | 85 | 3 | 0.0 | 488 |
| its call `[g x]` | 16 | 12 | 20.2 | 191 |
| helper `(\ x (case [#unConstrData x] (\ _ y y)))`: once | 65 | 3 | 0.0 | 378 |
| its call `[g x]` | 16 | 9 | 3.6 | 154 |
| helper `(\ x (case x (\ _ #headList)))`: once | 49 | 3 | 0.0 | 290 |
| its call `[g x]` | 16 | 7 | 7.8 | 144 |
| opener `(\ k x (case [#unConstrData x] (\ _ y (case y k))))`: once | 87 | 3 | 0.0 | 499 |
| its call `[open (\ a b ..) x]`, a and b named | 28 | 15 | 3.6 | 261 |
| the same, on a loop's element or the context itself, eta-reduced | 8 | 12 | 3.6 | 131 |
| opener by tag `(\ k x (case (case [#unConstrData x] #dropList) k))`: once | 82 | 3 | 0.0 | 472 |
| its call, a and b named | 28 | 14 | 12.4 | 263 |
| an opener inside an opener, `[open [open K]]`, extra | 20 | 13 | 3.6 | 204 |
| a waiting tail taken by `[#dropList 6]` at the end, instead of being named (extra) | 21 | 2 | 9.5 | 139 |
| a waiting tail taken by `#headList` at the end (extra) | 11 | 1 | 7.8 | 75 |
