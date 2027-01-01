# Atlas of idioms (Q129, session f4d10f, 30 December 2026)

Every row below was run on the judge's own machine (scalus 1.5.0, protocol 11, `v3-costs.json`), with good and bad inputs. **Net** = 5.5 a bit + run cost; bits and run leave out `K`, what comes next. Run is the average over the good inputs only. A name in hand costs 12 bits and a step, as in a program. Constants that hold bytes (`$`) move a few bits with alignment. Make it again: `.venv/bin/python candidates/c3/x-f4d10f/atlas/atlas.py [WORDS OF A JOB]` (a second). A row marked WRONG lets a bad input through, and is there as a warning.

## Which builtins exist
Tags 0 to 100 all decode and evaluate as bare builtins. I ran arrays (`listToArray`, `indexArray`, `lengthOfArray`), `insertCoin`, `lookupCoin`, `valueContains`, `unValueData`, `scaleValue`, `readBit`, `countSetBits`, `xorByteString`, `andByteString`, `byteStringToInteger` and `expModInteger` on arguments; the rest of the rare ones were only loaded. **`multiIndexArray` (tag 101) and up don't exist.** `case` works on integers, booleans, unit, lists and pairs; not on Data ("before protocol version 12"), Values, arrays or bytes. The result must be the unit constant: true, 1 and `constr 0` are refused.

## What beats BLOCKS.md (each is a rewrite)
1. **b = a + 1** as Data: `(case [#subtractInteger [#unIData b] [#unIData a]] error K)`. The difference is the branch number. 84 bits against 121 for building a + 1. For an inline datum `o`, take the integer out with `(case [#unConstrData o] (\ _ #headList))`: 124 bits against 202, run 136 against 266. No tag check is needed: no datum has no field, and a datum hash holds bytes, which unIData refuses.
2. **Integers in hand, equal**: `(case [#subtractInteger a b] K)`, 49 against 54. If they are still Data, compare them whole.
3. **Say a comparison so that false is the good answer**: one branch, 5 bits less. `a >= b` is `(case [#lessThanInteger a b] K)`.
4. **Skip one, then two names**: `(case [#tailList l] (\ a r K))`, 45 against 52 for two cases.
5. **Datum fields straight from the purpose**: with `op = (\ k x (case (case [#unConstrData x] #dropList) k))`, `[op [op [op (\ a r _ _ K)]] PURPOSE]`. The purpose's tag 1 drops the reference, the option's 0 and the datum's 0 drop nothing. Only a spend survives. 80 bits against 115.
6. **Member of a list**: the loop is the branch of `case` (session 0d26ba found this too): 162 against 164 bits, run 319 against 340.
7. **A search that hands back the rest of the list** (`t` on a hit) can be run again on it: two of three is `[(\ f [(\ _ unit) (case (case SIGNERS [f f]) [f f])]) LOOP]`, with the three keys as an inner loop, not three names.
8. **Exactly one match**: evaluate the rest first and let the ending be anything that isn't unit: `[(\ r (case TEST r (case r error unit))) (case t [s s] nil)]`. 227 bits against 304 for two loops.
9. **ADA of a small value**: `[#lookupCoin $ $ [#unValueData v]]`, 152 against 159 bits, net 21 less. With tokens in the value unValueData gets dearer (about 7.6 a node), so it can lose there.
10. **Check a head, take the second**: `(case l (\ h (case TEST #headList)))`, a waiting builtin instead of a name (from time-lock 4,996), 91 against 111.

## What never wins here, and why
- **Arrays**: `[#indexArray [#listToArray l] n]` has the same 72 bits as dropList and head, and 25 more run. Asked twice (fields 2 and 9) it's 5 net better than naming at best, a tie.
- **valueContains**: needs a second Value, so insertCoin and an empty one: 197 bits or more against 156 for lookupCoin. Both ways round for equality: 1,301 against 449.
- **xor and countSetBits as "0 when equal"**: 109 bits against 54. The 5 bits saved on the branch don't pay for two builtins and `true`.
- **byteStringToInteger** to compare keys: 139 bits against 54, and 310 run against 122.
- **Two equalities in one**: joining the bytes runs cheaper (169 against 244) but takes 176 bits against 108; lists of two take 242.
- **A Value as a set of keys** (two of three): 646 bits against 334.
- **lengthOfArray as "exactly one"**: gives 1, but tailList is 14 bits less for the same job.

## Contracts (moves.sh --check: 0 wrong of 10,002 each; full check only where it says so)
| Contract | Price | File | What did it |
|---|---|---|---|
| counter | 8,045 | `cw5.src` | 1, plus blind-count's shared search `W` and inversion's builtin that waits. From my own line: 9,964 (1 alone), 9,070 (op), 8,822 and 8,497 (8, `cnt6-old.src`) |
| swap | 6,320 | `swap9.src` | inversion's sw7 with 4. My own line: 6,800, 6,758, 6,672, 6,629, 6,473 (`swap8.src`) |
| shop | 6,142 | `shop8.src` | 5 and 9. Loses to profile's 6,044 |
| two-of-three | 5,160 | `two7.src` | 7. Same price as inversion's tt11. 680 bits: one bit less saves a byte |
| time-lock | 4,996 | `tl5.src` | ties the best. `op` loses here: 5,252 (`tl6.src`), a Finite bound has tag 1 |
| owner | 3,307 | `owner1.src` | ties the best |

Lost: counter with one helper for both loop starts 8,559 (`cnt10`); datum opened in place 8,557 (`cnt11`); plain `op` for two of three 5,193 (`two8`, 15 bits less but more run). I tried nothing on escrow or secret. The restructuring search never ran on any of these: slot.sh was on hold, then the coordinator asked for less load.

### Why nothing but a spend opens them
- **swap9, shop8**: `op` drops as many fields as the tag. Mint (tag 0) leaves the policy, bytes, which unConstrData refuses; withdrawal, certificate, vote and proposal (2 to 5) run out of fields. A search with no match runs into `case` on an empty list and fails. The redeemer itself is never read. More than one redeemer leaves a tail, and `error`.
- **cw5**: the first search needs an input whose reference equals the purpose's first field. That's bytes (mint), a credential, a number (certificate, proposal) or a voter, never an output reference. No match hands back a handler, which then meets a list and fails. After a match the third search runs over all the outputs that are left: another one at the address makes dropList take a Data for a list, and fails. Only the end of the list gives back the waiting `[#dropList 6]`, which goes on to the redeemers.

## The table
