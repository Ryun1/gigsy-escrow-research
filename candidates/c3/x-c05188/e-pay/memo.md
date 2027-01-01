# Escrow: the payment redone on d6b (session c05188, e-pay, 31 December 2026)

**No find.** Nothing right is under d6b (10,182.00, 1,460 bits, run 2,042.0). Nearest new right ones: `winner-from-fields.src` 10,216.62 (1,459 bits) and `value-in-hit.src` 10,225.55 (1,467 bits, run 2,041.5).
Measured = fractions/price.py, and check.sh on 17,418 cases for every saved file. Planned = planner/main.rs. Counted = by hand. No verify.sh, batch or full check.

## 1. What the payment reads (measured, `parts.py`)
Each piece replaced by its value in the scored award, as a constant. Run is on the award only; halve it for the price.
| Piece | Bits | Award's run | From | Proves besides |
|---|---|---|---|---|
| payment whole: search, expected output, outputs | 425 | 1,144.4 | | its #headList then reads the winner's key |
| expected output | 353 | 734.5 | the four below | |
| own value | 186 | 547.2 | inputs, own reference | |
| - own output, by its search | 147 | 425.0 | the same | |
| "no datum", `[#constrData kt ex]` | 47 | 38.1 | key's tag, rest after the winner | nothing after the winner |
| list of outputs | 41 | 42.5 | tx | |
| winner's credential | 56 | 59.9 | w | with `kt` as the output's tag: it's a key |
One redeemer and the redeemer's tag are proved by d6b's second value, not here. The whole branch `(\ w ex ..)` is 525 bits.

## 2. The planner
It finds the shortest term for the branch, given the names d6b has in scope and what lies on the stack. Steps: name the top value; `case` on a list or record; O; a `let` for 13 values; #headList, #tailList, #fstPair, #sndPair; either search standing in for a #headList; the input search handing over any list, or `true`; the payment search inside the input's hit; output and "no datum" with either tag; the key's tag or `ex` proved apart. #constrData partly applied, tests by parts and other forms of W aren't steps.
**Control:** it finds d6b's own branch at 525 bits, and the known d6b-n and "first field" totals.
**Result:** least is 524. Within 12 bits of that there are 54 terms, all priced: d6b's is the cheapest. The only one with less run is `value-in-hit`, 0.5 less for 7 bits.

| Named at the root | Branch | Whole program | |
|---|---|---|---|
| nothing | 524 | 1,459 | winner-from-fields, 10,216.62 |
| N = `(\ _ #headList)` | 504 | 1,459 | d6b-n, 10,202.78 |
| **#headList** | 515 | 1,467 | 10,260.62; d6b itself 1,468, 10,226.00 |
| F, first field by O | 501 | 1,456 | e-fetch's d6-O+FO, 10,264.17 |
| N and F; #headList and F | 487; 495 | 1,469; 1,470 | totals counted |
| S, second field by O; with N; with F | 501; 488; 478 | 1,479; 1,479; 1,476 | totals counted |
| hit is N, so every search eats a value first | 531 | about 1,506 | its signature is +36, counted |
**#headList named** pays 3 bits a use and has 5 uses; it needs 8 to break even. Payments that use it more cost more than that: see the H column.

## 3. Payments built (measured; price, bits, run)
| File | As it is | #headList named | N named | Wrong |
|---|---|---|---|---|
| d6b | 10,182.00, 1,460, 2,042.0 | 10,226.00, 1,468 | 10,202.78, 1,459 | 0 |
| winner-from-fields: address opened off the stack by O | 10,216.62, 1,459, 2,076.6 | 10,260.62, 1,467 | 10,281.39, 1,465 | 0 |
| value-in-hit: the search hands over [value ..], its own #headList takes the value | 10,225.55, 1,467, 2,041.5 | 10,273.01, 1,478 | 10,290.32, 1,473 | 0 |
| constr-kt-named: one #constrData partly applied, used twice | 10,229.47, 1,465, 2,045.5 | 10,273.47, 1,473 | 10,250.24, 1,464 | 0 |
| output-changed: our output opened by O, address and tail replaced | 10,324.39, 1,480, 2,052.4 | 10,368.39, 1,488 | 10,345.16, 1,486 | 0 |
| own-first: own output fetched before the winner is opened | 10,324.39, 1,480, 2,052.4 | 10,368.39, 1,488 | 10,301.16, 1,479 | 0 |
| nested-true: outputs searched inside our input's hit, then `true` | 10,331.31, 1,484, 2,059.3 | 10,371.85, 1,489 | 10,352.08, 1,483 | 0 |
| equals-search-named: `[W [#equalsData X]]` as a function, for signature and outputs | 10,365.93, 1,485, 2,093.9 | 10,409.93, 1,493 | 10,386.70, 1,484 | 0 |
| nested-open: the same, our output opened by O in the hit | 10,374.85, 1,491, 2,058.9 | 10,418.85, 1,499 | 10,439.63, 1,497 | 0 |
| output-fields-changed: #headList of #tailList on its field list | 10,392.02, 1,500, 2,032.0 | 10,436.02, 1,508 | 10,456.80, 1,506 | 0 |
| search-opens-redeemer: the payment's #headList takes the winner from the redeemer | 10,423.23, 1,497, 2,063.2 | 10,419.77, 1,502 | 10,444.00, 1,496 | 0 |
| credential-by-drop: key's tag proved by #dropList | 10,522.02, 1,515, 2,074.0 | 10,566.02, 1,523 | 10,542.79, 1,514 | 0 |
| nested-key-in-hit: the input's hit hands over the key | 10,623.54, 1,534, 2,087.5 | 10,664.07, 1,539 | 10,644.31, 1,533 | 0 |
| UNSAFE-lists-compared: `#listData` of each output's fields | 10,569.54, 1,520, 2,077.5 | 10,613.54, 1,528 | 10,546.31, 1,519 | 6 let out |
| UNSAFE-address-then-rest: address, then the rest as a list | 10,626.13, 1,525, 2,134.1 | 10,670.13, 1,533 | 10,646.90, 1,524 | 6 let out |
| UNSAFE-any-credential | 10,247.32, 1,459, 2,107.3 | 10,294.78, 1,470 | 10,312.09, 1,465 | 106 let out |

## 4. Cheap wrong versions
Room = bits and run left under 10,173.00.
| File | Price | Bits, run | Wrong | What it lacks (read from the program) | Room |
|---|---|---|---|---|---|
| **UNSAFE-first-output** (new) | 9,762.26 | 1,375, 2,106.3 | 853: 840 let out, 13 refused | one function finds "the second field of what starts with X", for our input and for the winner's output. Only the first output to the winner counts, and only its value; datum, script, key's tag and fields after the winner unchecked | 72 and 14; 64 and 58; 56 and 102 |
| UNSAFE-payment-n3 (e-pairs' d6b-n3) | 9,990.44 | 1,429, 2,026.4 | 224: 63, 161 | awards with a start; fields after the winner | 34 and 6; 26 and 50; 18 and 94 |
| UNSAFE-payment-n4 (e-pairs' d6b-n4) | 10,129.36 | 1,452, 2,033.4 | 161 refused | awards with a start | 3 and 43 |
first-output is far from exact: comparing the whole output costs 85 bits more than it, against 72 of room.

## 5. By count only
| Idea | Why not |
|---|---|
| outputs opened on the shared part | 25 bits saved, about 52 spent |
| every hit is #tailList | the signature +64 |
| both searches as one walk | the loop can't be entered again from a hit with another list |
| outputs outside, inputs inside | that's d6b: the value is an argument, worked out once |
| staking or upper bound as "no script" | same 16 bits as `closed`, and wrong |
| "no datum" ready made | no field is always Constr 0 []; the bound's is wrong for an award with a start |

## What would have to change
d6b's payment must be 5 bits shorter at under 35 of run, and by the planner no rearrangement of these steps is more than 1 bit shorter. So it takes a new step: a source of `Constr 0 []` under 47 bits that still proves `ex`, or the own output under 147.

## Not checked
- The planner's cut-offs rest on lower bounds I wrote by hand. Several were too high at first; I corrected those that a check on solved states showed. That check can't see a state that was cut off, so "least is 524" isn't a proof. The stack is limited too: nothing more is opened with 3 values waiting.
- Its runs from 16 bits over the least on didn't finish.
- Which wrong cases fall under which hole: read from the programs, not listed.
- UNSAFE-first-output wasn't given to the repair tool.

## Files
gen.py (all programs), parts.py (section 1), priced.py (prices a planner list), planner/ (Rust source, `within-12-bits.txt`). Flags: N, H, F, S name a helper, Q is the N hit, k, x and u drop a proof.
