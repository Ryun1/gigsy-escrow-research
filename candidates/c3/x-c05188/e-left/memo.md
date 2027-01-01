# Leftovers against places (session c05188, e-left, 31 December 2026)

**No find. No throwaway lambda comes off either frame.** Starts: `e-pairs/d6b` (10,182.00, 1,460 bits, run 2,042.0; needs 5 bits less at up to 35 more run) and `e-tag/two-b` (10,209.74, 1,458 bits, run 2,069.7; needs 3 bits at up to 7.2).
Measured = check.sh, now 17,418 cases; that set catches UNSAFE-p-bare (51 let out), so the award with deadline 0 and two redeemers is in it. Counted = by hand. `build.py` writes every file: `d-` is on d6b, `a-` on two-b. No search, verify.sh, batch or full check.

## Why
A leftover falls off the stack for nothing only where a **function comes out in tail position**. In these frames the tail is `(case BOOL unit)`: the comparison is worked out as a scrutinee, with a stack of its own, so whatever lies under it reaches `unit`. All other takers of a list sit inside arguments, where the outer stack isn't seen; there a leftover has to be named (the lambda stays) and read (12 bits and an application).
The cheapest function that eats one list and goes on is `(\ _ ..)`, 4 bits. Any builtin is 11 or more, and must already be there with a free last argument. Of those, only `#chooseList TAIL cred [stake]` has one, and two-b's opener fills it already.

## Leftovers
info's [] (A), Some's [] (B), the option list's [] (C), the range's upper bound `[U]` (U). In d6b also the redeemers on a refund `(\ _ dl)` and the [] after the deadline `(\ d _ ..)`.

## Moving them (measured, 0 wrong, all the same price as the start to the cent)
| File, both frames | What |
|---|---|
| info-later | A dropped after the datum |
| info-end | A dropped at the end, `(\ _ unit)` |
| all-end | A, B, C dropped at the end |
| dl-late | the datum's rest stays on the stack until the range is open |
| range-first | range opened before the datum, U dropped before, g lies under B and C |
| **d-datum-inside** | **new freedom: in d6b the poster's key and the deadline are used only in the second value, so the datum can be opened in there.** 10,182.00; named N 10,202.78, 1,459 bits |

## Leftover against place
Change in bits and averaged run against the start.
| Leftover | Place | Bits | Run | | |
|---|---|---|---|---|---|
| A, B or C | `ex` in the payment's `[#constrData kt ex]` | 0 | 0 | UNSAFE-ex-nil | lets out 165: `ex` is the proof that nothing follows the winner. The lambda also stays |
| A, B or C | the input test's `false` | +1 | 0 | UNSAFE-miss-nil | an empty list takes the branch of a hit: 625 refused |
| U | end of the payment for `closed` | 0 | 0 | UNSAFE-end-upper | the upper bound isn't None: 1,169 refused |
| U | #chooseList's bad answer at the payment's end, `[#chooseList TAIL closed U]` | +40 | -9.9 | a-end-pick, 0 wrong | exact, U is no script reference, but `closed` and U both need names |
| A | `[#chooseList nil unit]` as the end | +35 | +46.1 | end-choose, 0 wrong | 39 to save 4 |
| A, B, C | `[#chooseData own unit ..]` as the end; it eats four | +37 | +36.3 | d-end-choosedata, price.py only (check.sh's tool can't read it) | even with four free leftovers it's +19 |
| any | `[#ifThenElse BOOL unit]` as the end, bad answer the leftover | +13 | - | counted | also needs true to be good |
| B, C | #chooseList's bad answer in d6b's second value | +35 | +83.3 | UNSAFE-d-choose: 45 let out | two redeemers fall into the deadline, and the comparison takes it |
| B, C | tail of the second value with the datum opened inside | +8 or more | - | counted | two empties lie there, #chooseList eats one, and the refund then has a list and not a number |
| A, B, C | `(\ _ #headList)` eats a [] in front of a wanted list | - | - | counted | needs the [] to lie *on* the list. [] always comes from the later opening, so the list must be older: only `more`, `dl` and g qualify. For `dl` the start would have to come out by the same step; `more` lies under the redeemer's fields, which aren't empty on an award |
| B, C with g | `#chooseList [] [] x` | +11 | - | counted | gives back a [], not x. With a full list first it gives x, but then x must be the rest of the program, pushed earlier |
| U with g | `[#chooseList closed]` eats U, gives g | +27 or more | - | counted | g comes out as a value, so `bnd` and `closed` are lost |
| d6b's [] after the deadline | the start's [] and this by one named `(\ d _ [#unIData d])` | -3 | +51.5 | e-pairs' d6i | known; lacks 2 bits and 16.5 of run |
| d6b's `(\ _ dl)` | a builtin that takes the map and gives a list | +15 or more | - | counted | `[#chooseList nil dl]` is the only one of the right type |
| start's [] | start by O | 0 | +30.7 | start-O, 0 wrong | moves the lambda from the tag to the [] |

## U without U
| Way | Bits | Run | |
|---|---|---|---|
| g and the range named, the comparison opens the range | +20 if U then fell away, and it doesn't | - | counted: the function waiting there wants a number or a key |
| signers from a second #dropList | +41 | +44.3 | e-sign |
| each path opens the range | +60 | -40.7 | e-rows |

## Openers that leave less
| File | Bits | Run | Price | |
|---|---|---|---|---|
| O with a third parameter that eats what follows | - | - | - | counted: 4 of its uses are followed by junk, 2 by something needed, the rest by nothing; it breaks the last two kinds |
| d-double: `(\ k [O [O k]])` named | +8 | +83.1 | 10,309.09 | with a drop built in it's +40 |
| sndpair | -3 | +96.7, two-b +102.8 | 10,278.68, two-b 10,268.45 | **two-b's has the 1,455 bits, and 95.5 too much run** |
| **UNSAFE-own-from-more**: O by #dropList, so info (tag 1) loses our reference and the datum is reached by `[O [O [O K]]]` | +28 | +27.0, two-b +27.9 | 10,385.03, two-b 10,369.63 | cheaper than the 39 e-pairs has. Our reference is read again from `more`, 71 bits for 12. N named: 1,480 bits, 10,361.81. Refuses 3 cases whose datum has a tag other than 0 |

UNSAFE-own-from-more in parts: opener -5; info's names, its `case` and one opening more -26; our reference +59. If the reference could be read in 38 bits (not 71) at up to 8 more run it would win on d6b. The redeemers map holds it on an award (`Constr 1 [own]`), but that costs 78 there.

## What would have to change
- A tail that's a function on both paths, with `unit` already inside it. Nothing here gives one under 13 bits.
- Our own reference in 38 bits, with O by #dropList.

## Not checked
The counted rows. Orders where red is opened after the datum were only counted (its three values are all needed). That no lambda comes off is an argument over these places, not a proof.
