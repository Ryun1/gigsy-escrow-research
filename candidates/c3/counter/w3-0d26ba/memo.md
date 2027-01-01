# counter, third design round (w3-0d26ba, 30 December 2026)

## Structures written down before reading the earlier memos (counts by hand, against 982 bits / 265 steps)
1. **k as a loop argument**, `[W o]` being the finished loop, so K's walk and the "never" walk share one start: +16 bits (the miss hands k on), 5 steps less.
2. **k waiting on the stack under the loop** (`\ z l`, nil gives `(\ k k)`): the miss is free, the hit must take rest and k and put them back: +24.
3. **A hit hands the "never" walk to its continuation** (`[k [z z unit]]`): no G, but +36 bits.
4. **No G, `[W o unit]` written out**: -4 bits, a second opening of our output, about +8 steps.
5. **The search is its own fixed point** (`[W W x]`, no inner tie): 21 steps of starting gone, +48 bits.
6. **new - old as an index**: only 1 may land on the right field. `[#dropList [#multiplyInteger 8 (new - old)] T]`: 0 or less gives the reference inputs (a List, #unMapData fails), 2 or more runs past the 16 fields. Exact, but +8 bits, +2 steps and a multiplication over `(case diff error X)`.
   Also as the index of the value in the output's fields [address, value, datum, script]: +31.
7. **The redeemers' tail walked by the "never" search** (`[G [G unit TAIL]]`: nil gives unit, a pair can't be opened): +30 over the pick.
8. **The whole expected output compared**: not exact, the organiser allows any reference script on the output. Own datum from our own output instead of the info: not exact, our datum may be locked by hash.

## Result
`rs.src`, kept as `../best-7775.src`: **7,774.86** before rounding, 969 bits, 259 steps, 124 bytes. It was 7,858.21 at 982 and 265.
Full check passed (keep.sh); --check 0 wrong of 10,002; attack.py 117 and attack2.py 72, no difference (`at.sh FILE.hex` runs both here).

```
J = \k x. open record x, give k its first field and the rest
W = [J (\key V _ k. loop)]     the _ takes the [] that `case` on a one-element list leaves
loop cell = [J (\a (case [= a key] (\_ [z z]) (case V k)))]
    the cell's other fields r and the rest of the list t stay on the stack. A miss drops r. A hit names nothing:
    k gets V's head, V's tail, then r and t from the stack
info:       (case [#tailList q] W)       own output: (case r W), r being the input's other fields, [output]
K:          \val _ r, new datum = (case r (\ v (case [= v val] error #headList)))
```
Where the 13 bits come from: loop -18 (`\ r` 4, `(case r ..)` 18 gone; `\ _` 4 back). `_` in W +4, info by `case` -4, own output by `case` +2,
the first continuation names one thing less -4, K names one less -4, and the value test on r is 91 bits instead of 80, +11.

## Built and tested (all 0 wrong of 10,002 unless it says otherwise)
| File | Before rounding | Bits | Steps | What, and why it lost |
|---|---|---|---|---|
| **rs** | **7,774.86** | 969 | 259 | above. 2 bits over the next byte |
| rs_o2 | 7,810.64 | 967 | 270 | rs with `(case r W)` written twice instead of named: 2 bits less, our output opened twice |
| kf | 7,852.18 | 963 | 276 | k before the record. Then the [] of `case` and the r of a miss land in the same place, so one `\ _` in the loop serves both: 4 bits less than rs_o2. But G can't be shared. Attack files: no difference |
| kf_t | 7,852.18 | 963 | 276 | kf, the inputs' rest left on the stack and eaten by `(\ _ unit)` at the end of the last walk: level |
| stk | 7,881.44 | 986 | 262 | structure 2. k under the list, nil gives unit, `[G unit]` is just G. The hit's swap is 24 bits. Attack files: no difference |
| rs_ite | 7,881.33 | 984 | 262 | rs with the older `#ifThenElse` pick, r's two fields named: 15 bits. Priced only |
| tailG | 7,934.51 | 986 | 271 | structure 7 on rs: redeemers' tail through the search |
| stk_o2 | 7,951.83 | 982 | 278 | stk without G. Priced only |
| handZ | 7,992.40 | 1,005 | 265 | structures 1 and 3 on rs: a hit passes the loop on, k goes round |
| kV | 7,993.32 | 1,004 | 264 | lead 1: `[k V]`, both continuations open V. 2 bits won, 37 lost |
| UNSAFE-listopener | refuses | 1,002 | | J opens the head of a list, nil gives unit. WRONG as written (a leftover [script] reaches the pick), and it would open when no output is ours. 33 bits over rs anyway, so not repaired |

## Counted by hand only, against rs (969)
| Idea | Bits | Why |
|---|---|---|
| nil gives `unit` instead of k | -2 | would be the byte, but then "no output at our address" also ends in unit with nothing under it. A guard under the list is still there when the good walk ends, so it needs k and t swapped (stk) or 14 bits or more. Not exact without one |
| lead 1 for one side only: K takes V whole | +13 | `[#headList V]` 19, a lambda less 4, loop 2 less |
| lead 1, the info's side only | +20 | `(case V [J ..])` inside a lambda, 22 |
| lead 2: J by tag (-5) with the new datum opened by `(case [#sndPair ..] pick)` | +23 | that alone is 28 more than J, and the info still loses its reference (tag 1 drops it). No other place holds our reference in a tag-0 record's first field |
| `(case L ..)` inside W | +18 | 22 once, 2 saved at each of two uses |
| J hands over the whole field list | over +20 | 14 less in J, but the context, the transaction and W each open it again for 18 to 22 |
| W hands the loop to a continuation | +40 | both callers get longer |
| `[#equalsData key]` bound instead of key | +20 | J binds key, not a lambda with an argument, so the binding has to be paid for |
| #equalsByteString | | neither references, addresses nor values are bytes |
| "+1" as an index: `[#dropList [* 8 diff] T]` | +8 | exact, but a multiplication and 2 steps too |
| "+1" by building `I (n+1)` and #equalsData | about +26 | and 75 or more to run |
| redeemers' pick moved to the outputs, r, the option | +13 to +24 | the datum's J needs a two-argument function there anyway, so that's where the pick is nearly free |
| the match and the "never" walk as one, continuing after a hit | +16 to +20, on stk | also walks the other input: about 28 steps and an equalsData |
| output compared whole | | not exact: any reference script is allowed |

**T, q, n, r: can they stay on the stack?** r and t do now, in the loop. r in the two continuations is on top of the stack already, but a list can only be opened by a `case` that
names it. T is used twice. q would need the redeemer skipped by a function that takes a list. n is wanted last, under everything else. Counts: 18 to 24 bits more each.
**The value's coin search**: the present program has none, it compares values whole with one #equalsData.
**6 bits are free at 969** (975 fits 124 bytes). `(case X (\ h _ h))` for #headList is 0.91 cheaper but 7 bits, one too many.

## Why rs is exact
| ours.ak | rs |
|---|---|
| `Some(count) = datum` | J opens it; None has no first field |
| one redeemer | the pick: a second one gives J's rest, a list, and #unIData fails |
| own input | first field = the info's first field, whole. References are unique |
| an output at our address | whole address. None found: K comes back, a function, not unit |
| no second one | G with `unit`: a hit applies unit and fails, the end gives unit |
| same value | false is an error |
| inline n + 1 | a hash is bytes, #unIData fails; no datum has no field; the difference must be exactly 1 |

Other purposes: the info's first field is a policy, a credential, an index or a voter, never an input's reference (bytes and an index in one record). No hit, so the first continuation comes back, a function.
The [] that `_` drops is always []: q's tail is [info], an input's other fields are [output]. The redeemer and the reference script are never read.
Budget: 400 inputs and 250 outputs, 1.74M mem and 1.20G cpu; the one-redeemer rule keeps other scripts out.

## For a machine search
rs, rs_o2 (exactly 967), kf (963: 4 bits free for steps, or 4 over the next byte), stk.
