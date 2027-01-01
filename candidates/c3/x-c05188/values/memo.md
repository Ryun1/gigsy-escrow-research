# Builtins used for their side effects: shop, swap, secret (session c05188, agent `values`, 31 December 2026)

**No find.** Nothing is under a live price. The nearest exact builds are the shop at 6,037.85 and the swap at 6,447.00. One more build ties the live swap, but it needs an amount above 0, so it's marked UNSAFE.

"Measured" is the judge's own machine through `run.py` (a copy of x-13b178's) or `few.py` (the scored transactions and every 20th of the rest, 302 in all). "Counted" is by hand, not built. Live programs through the same tool: 5,934.68, 6,229.18, 2,233.33.
Files: `probes.py`, `probes.out` (32 side effects), `drops.out`, `v/*.src`. `v/shop-drop.src.old` is the unlabelled copy of `UNSAFE-shop-drop.src`.

## Side effects, confirmed on the judge's machine
| Builtin | Fails on | Doesn't fail |
|---|---|---|
| #unValueData | amount 0, wrong order, a key twice, an empty inner map, keys that aren't bytes, anything but a map | negative amounts |
| `[#unValueData [#mapData TAIL]]` of the redeemers | two redeemers or more | one: an empty Value |
| #mkCons of an ADA pair onto that TAIL, then #mapData and #unValueData | two redeemers or more | one: a Value with only the ADA |
| #lookupCoin | - | an absent or 40-byte key gives 0 |
| #insertCoin | a 33-byte key (with amount 1) | replaces; amount 0 deletes |
| #valueContains | a negative amount on the right | an empty right side is true |
| #unionValue, #scaleValue | - (not pushed to overflow) | adds; by 0 gives an empty Value, by -1 negates |
| #serialiseData of a map | - | first byte is 160 + the number of entries (1 and 2 tried) |
| #sliceByteString | - | clamps both ends |
| #consByteString, #readBit, #integerToByteString | 256; a bit past the end; a width too small | width 0 of 0 is the empty string |
| #chooseData | gives nothing until it has all six | |
| **#dropList** | - | past the end [], negative keeps all, **but it charges 1,957 cpu for each unit of its number, whatever the list's length** (`drops.out`). A drop by lovelace runs out of budget |

## Ideas
"Over" is bits over the live program.

| # | Idea | Contract | Bits, price | Over | Why it lost |
|---|---|---|---|---|---|
| 1 | The redeemers' tail becomes the empty Value an #insertCoin starts from: checker and starting value in one | shop | 816, 6,196.97 measured (0 wrong of 6,002) | 28 | the pick costs 16 bits over the route to the map. This is 21 for the tail, 15 for #unValueData, and #valueContains with #insertCoin over #lookupCoin |
| 2 | the same | swap | 871, 6,447.00 measured (0 of 6,002) | 24 | the same |
| 3 | #unionValue of the output's Value with that empty one | shop | 827, 6,215.24 measured | 39 | two more builtins and a second #unValueData |
| 4 | The ADA entry put on the redeemers' tail, then one #unValueData: converts and refuses a second redeemer | shop | 850, 6,370.70 measured | 62 | reaching the entry is 65 bits by itself |
| 5 | First byte of the serialised redeemers, minus 161 | shop | 860, 6,907.35 measured | 72 | two numbers, and about 500 to serialise |
| 6 | The pick by #ifThenElse on #nullList | shop | 803, 6,037.85 measured (0 of 6,002) | 15 | #chooseList already is that test |
| 7 | One redeemer picks a *constant*: the empty string out of a one-string list | shop | 820, 6,139.30 measured | 32 | the list's type is 16 bits, and the value's #headList comes back |
| 8 | A wrong address gives an empty Value, so #lookupCoin's 0 is the miss and one comparison answers both | swap | UNSAFE, 847, 6,229.18 measured | 0 | an exact tie: an empty Value and `false` are both 11 bits. Needs an amount above 0 |
| 9 | the same, both ways round | shop | UNSAFE, 792 and 790, 6,045.77 and 6,001.93 measured | 4, 2 | same real bits, worse filling at the strings, and #lookupCoin runs on a miss |
| 10 | Comparison as a list: `[#dropList (price - ada) L]` with L of one element is L when paid and [] when not | shop | UNSAFE, 832, 6,259.99 measured | 44 | #subtractInteger comes on top, and the cost of a big drop refuses good transactions |
| 11 | #dropList on the redeemers map itself, so the comparison also counts them | shop | counted, about +39 | 39 | two redeemers and one lovelace short leave one entry: wrong too |
| 12 | A hit or miss chooses the next list (`r` or `unit`), not a bool | swap | counted, +19 | 19 | `r` twice, and the end must turn the loop itself into `unit`. `UNSAFE-swap-next-list.src` (866 bits) is a broken build of it |
| 13 | #unMapData as the miss: an output's value always gives a list that isn't empty, so `case` takes the miss branch | both | counted, 0 or more | 0 | 11 bits, as `false`; the miss branch then gets two arguments it doesn't get from the other test |
| 14 | #mapData of the tail as a Data that equals something | both | counted, +5 | 5 | no field here must be an empty map |
| 15 | #nullList of the tail, 14 over a literal `true` | both | counted, -2 | -2 | still no `true` on the good path; `false` on the bad path leaves a hole (x-398a15/field9) |
| 16 | #tailList of the redeemers as the miss value: [] is a miss, more fails | both | counted | | closes field9's hole on the wrong-address path, but a hit on the first output never looks |
| 17 | The ADA by a helper that opens a map's first pair, used twice | shop | counted, 131 bits against 81 | 50 | binding it is 84 |
| 18 | Strings and value handed to #lookupCoin by `case (constr 0 ..)` | shop | counted, +10, one step less | 10 | one bit of it falls in the gap between the strings |
| 19 | Datum name in place of the policy for a wrong address | swap | counted, +1 or more | 1 | needs the name bound, and a name can itself be a policy |
| 20 | Hash compared as Data | secret | 317, 2,311.08 measured (0 of 6,002) | 0 | #equalsData runs 78 dearer |
| 21 | xor, count the bits: equal is 0 | secret | 342, 2,407.50 measured | 25 | a builtin and `true` more |
| 22 | as numbers, subtracted | secret | 372, 2,773.52 measured | 55 | two builtins and two `true` more |
| 23 | one hash as the key of a Value, looked up with the other, as policy or as name | secret | 423 and 420, 2,918.02 measured | 106, 103 | #insertCoin and its arguments |

## The question on the secret
A test whose good answer is false or 0 saves exactly 5 bits (the `error` and its branch). `UNSAFE-secret-one-side.src` uses `<` for `=`, so it's wrong, but it prices that perfect case: **312 bits, 2,233.35, the same byte as today.** 311 are needed. So even a hash check that gave 0 at the size and cost of #equalsByteString wouldn't win. It would have to be a bit smaller too, and 11 bits is the smallest builtin.
No builtin fails because two strings differ: #unValueData fails on *equal* or falling keys, never on "not equal".

## Why the one-redeemer check doesn't get cheaper
Its tail is a list of pairs. The builtins that take one as it is: #chooseList, #nullList, #headList, #tailList, #dropList, #mkCons, #listToArray, #mapData. The pick hands the tail to #chooseList and replaces a #headList, 16 bits over the 87 of the route. Only #mapData is smaller (11 against 19), and its Data is of use only through #unValueData, 15 more.

## Why the ADA doesn't get cheaper
A Value opens only by #lookupCoin, #valueContains and #valueData. #lookupCoin needs two strings, and the shop has no bytes in hand. The shop's real count is 780 bits (x-9f68e4); the live file loses 3 and 5 at the strings. 778 real bits win with either 5 less before the strings and up to 3 more after, or the other way round.

## What would have to change
- Swap: a miss value of 10 bits or less that `case` takes with two branches. `unit` is 10, but allows only one branch.
- Shop: 2 real bits, on the right side of the strings.
- A ruling that amounts are above 0 gives only the tie in 8. It frees where the address test stands; I didn't search from there.

## Not checked
- Rows without "of 6,002" were run on 302 transactions only (swap rows in 8: all 6,002). Nothing had the full check, as nothing is cheaper.
- Counted rows were not built.
- No search ran. The ties in 8 could be starting points for one, if amounts above 0 are ever allowed.
- The curve, signature and other hash builtins: no use seen, not probed.
