# Every way to write each part, and the best set of them (session c05188, fractions, 31 December 2026)

**No find; nothing went to keep.sh.** No set of these rows gets swap, time-lock or shop under its price. The present best is the cheapest set in all three. The rows add up exactly, so this is settled for the parts listed here, and only for them.

| Contract | Best set | Goal | Nearest at another size, and what it lacks |
|---|---|---|---|
| swap | 6,229.178, 847 bits (the live one) | 6,229 | 855 bits: 6,264.42, lacks 35.4 of run. 839 bits: no set has fewer than 847 |
| time-lock | 4,995.644, 699 bits (the live one) | 4,995 | 710 bits (`#headList` named): 5,011.95, lacks 17.0. 693 bits (context opened twice): 5,003.74, 2 bits and 8.1 of run short of the byte below. 687 bits (swap's opener): 5,028.60, lacks 33.6 |
| shop | 5,934.713, 785 to 789 bits (the live one) | 5,934 | 795 bits (`constr` for the look-up): 5,971.79, lacks 37.8. 783 bits: 2 bits short, with 43.3 of run to spend on them |

`price.py` rounds the average mem and cpu as the judge does, so the shop reads 5,934.713 where check.sh says 5,934.68.

## How it works
- `pay.py` (swap and shop), `lock.py` (time-lock) and `lock2.py` (time-lock with swap's opener) write a program from one choice for each part.
- `solve.py NAME [old] [set=part:choice] [room=N] [run=W] [table] [all]` measures every row alone and every pair of rows (up to 2,883 programs, 0.25 ms each). It then goes through all sets, cutting a branch only when it can't win: a price is at least 5.5 a bit plus run. It takes 1 to 4 seconds. All sets within `room` of winning are built and priced, and the best twenty are written to `built/`.
- **Adding up:** singles plus pairs predict every built set from the present bests to 0.00. Starting from the time-lock's old form the guess is up to 38.5 too high, where three rows meet.
- **Control, passed:** `solve.py swap old` starts from best-6321.src and finds 6,229.178 as its best set, from two rows (the check at the value, the walk by `g`). `shop old` starts with the refusal check and the other loop, and finds 5,934.713. `time-lock old` starts with the rest named and the old loop, and finds 4,995.644.
- A pair that fails counts as excluded, even if a third row would mend it. So swap and shop were also solved from `info=head`, and time-lock from `hname=yes`.
- **Fewest bits, run ignored** (`run=0.001`): swap 847, shop 785, time-lock 693, or 686 with swap's opener.
- `front.py` priced the 5,906 .src files already in candidates/c3 and kept those right on a sample of 120 transactions. It shows no size where an older layout beats these sets by enough. The fewest bits known are 844 for the swap (`tools-b87ff1/out/check.86431.src`, 6,381.50).

## Checked
- check.sh on the best twenty sets of each contract: 0 wrong of 10,002. Many of the twenty are ties with the live program.
- Every row alone, on the same binary and the same transactions: `table-*.txt`, one line a row. All 312 rows that stand alone (swap 94, swap from info as a value 96, shop 73, time-lock 32, its second layout 17): 0 wrong of 10,002.
- No full check on anything.

## Swap: rows, one at a time (from 847 bits, run 1,477.178)
| Part | Way | Bits | Run |
|---|---|---|---|
| opener | `(\ k x (case [#unConstrData x] (\ _ f (case f k))))`, which then has to skip the purpose's reference | +31 | +17.221 |
| | the same, with the option taken out as a value (from info as a value) | +40 | -28.463 |
| purpose | opened by hand | +42 | -20.771 |
| | the option taken out as a value (from info as a value) | +35 | -19.853 |
| option | its datum by `(\ _ #headList)`, no opener | +40 | -21.575 |
| output | opened by hand; by two cases | +42; +47 | -20.771; -22.493 |
| context | transaction named, opened after the datum | +20 | +20.771 |
| info | as a value, `[F (case i (\ _ #headList))]`: this is `ledger/w-info-as-value.src` | 0 | +0.107 |
| | by two cases; by head of tail | +7; +13 | -0.811; +21.689 |
| leftovers | skipped by the ending, not the datum's branch | 0 | 0 |
| offer | opened inside the loop | 0 | 0 |
| loop | self last; old form; search takes the list | 0; +18; +2 | 0; +20.771; +20.771 |
| tests | amount first; `<` with the branches turned | 0; 0 | 0; +0.105 |
| | expected address (inputs or policy when too little) | +1 | 0 |
| | a miss of its own for each | +35 | 0 |
| offer's fields | **token's fields by a second case** | **+1** | **-7.842** |
| | walked outside the loop | 0 | 0 |
| | each by #headList and #dropList | +34 | +44.464 |
| redeemers check | at the name | 0 | 0 |
| | at the amount; the outputs; the info | +13 | +21.582; +21.582; +21.689 |
| | at the policy | +19 | +28.612 |
| | refusal before the loop, or at the hit | +14 | +11.064 |
| | at the ending, on a leftover [] | +13 | +21.689 |
| redeemers map | head by case | +7 | -0.918 |
| | `(case t (\ _ [#dropList 7]))`, or 7 and then the second | +6 | +6.783 |
| | 7 after #tailList | +19 | +28.364 |
| outputs | head of tail; two cases | +13; +27 | +21.582; +19.853 |
| | list from field 2 named, redeemers 7 away; 6 away | +20; +27 | +20.630; +19.571 |
| every other #headList | by case | +7 | -0.918 |
| look-up | `(case (constr 0 p n v) #lookupCoin)` | +10 | -6.924 |
| names | `#headList`; `(\ _ #headList)`; both | +11; +13; +27 | 0; +20.771; +20.771 |
| whole layout | opener hands itself back, new check: `layout-back-pick`, `layout-deeper-pick` | +1; -2 | +75.349; +144.585 |

Only one row has 5.5 x bits + run below zero: the token's fields, -2.34. No row but the last saves a bit, and it pays 72 a bit.

**The trade from the ledger's memo** (#tailList and one more leftover for a #headList before an opener, 0.107): the swap has one such place, the info, and the live program uses it. The outputs go to #unListData and the amount to #unIData, so nothing there can take a leftover. In time-lock's second layout it's worth the same 0.107 (5,028.70 to 5,028.60).

## Time-lock: rows (from 699 bits, run 1,035.644)
| Way | Bits | Run |
|---|---|---|
| context by two cases; datum by two cases | +5 each | -1.722 each |
| either by #sndPair | +2 | +10.362 |
| **context opened twice, not named** | **-6** | **+52.091** |
| opened context named | -1 | +55.395 |
| range first, datum in the comparison; helper bound outside | 0 | 0 |
| one of the helper's steps written out: info, option, or the lower bound | +24 | -20.771 |
| helper with a case for the head; as a branch of case; both | +27; +28; +35 | +99.264; +20.771; +16.181 |
| fields by #dropList twice; 6 after a case; 6 and the helper | +15; +26; +56 | +22.493; +27.553; +113.559 |
| signers' rest named; and opened by case | +20; +27 | +20.771; +19.853 |
| `opens` by case; start by case | +7; +27 | -0.918; +19.853 |
| `<=` with the branches turned (exact) | +5 | -0.105 |
| loop: self first; old; takes the list; self taken after the test | 0; +18; +2; +4 | 0; +20.771; +20.771; 0 |
| keys as bytes in the loop; owner opened outside | +30; +50 | -44.104; -23.334 |
| **`#headList` named** | **+11** | **-27.694** |
| `(\ _ #headList)` named; both | +13; +27 | +20.771; -6.924 |

Second layout, swap's opener (687 bits, 5,028.70): `table-time-lock-opener-layout.txt`. Best set 5,028.60.

## Shop: where it differs from the swap
Bits without the filler before strings (778 real bits). The full count moves by the filler, which is why sets were compared on real bits and then built.
| Way | Bits | Run |
|---|---|---|
| check at the price, leftovers skipped by the ending: 785 counted bits | 0 | 0 |
| `<` with the branches turned: 786 | 0 | +0.105 |
| loop with self first | 0 | +10.385 |
| amount before address | 0 | +87.136 |
| offer opened inside the loop | 0 | +171.192 |
| expected address | +1 | +168.764 |
| a miss of its own for each test | +35 | -6.924 |
| ADA by walking the map | +55 | +31.521 |
| `constr` for the look-up | +10 | -6.924 |

## Which rows exclude or change each other
Counts by part: `clash-NAME.txt`. The ones that matter:
- The other opener excludes opening the purpose by its tag, so it needs a skip or the option as a value.
- One check for the redeemers, in one place. At the info it needs the info as a value; at the ending it needs the leftovers there.
- Offer inside the loop excludes leftovers at the ending.
- The check at the amount is +13 and +21.6 alone, but free with the token's fields by a second case: the same 848 bits as the check at the value.
- In the shop, `constr` and the fillers interact in counted bits, not in real bits.
- Naming `#headList` gets 3 bits cheaper for each more place that has one. No row that adds one saves more than it costs.
- Context opened twice and `#headList` named help each other by 6.9: together 5.5 x bits + run is 45.0 above the best.

## What would have to change
- **Swap:** a row that saves bits at all. 8 bits at up to 43.8 of run; or 1 bit under 7.66 on top of the second case. All the rows here move the same lambdas and names about.
- **Shop:** 2 real bits, at up to 43.3 of run (6 steps). This is the least asked of the three. The self-returning opener costs too much and saves nothing here: `shop-self-price-named-lt.src`, 790 bits (782 real, against 778), 6,096.61, 162 more to run.
- **Time-lock:** 7 bits off the version with `#headList` named, for up to 26.9 of run, or 17.0 of run at up to 1 bit more.

## Not checked
- Parts not in the lists. The solver proves nothing about a way of writing I didn't think of.
- Sets of three where a pair fails and the third row mends it, apart from the second starts above.
- The other layouts of time-lock (k1, f1, n1, t1) weren't given rows of their own; `front.py` priced the files that exist.
