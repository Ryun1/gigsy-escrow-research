# Escrow: other last steps (session c05188, e-last, 31 December 2026)

**No find.** e-pairs' d6b (10,182.00, 1,460 bits, run 2,042.0) is still the nearest right layout. Nearest new right one: **`reader-three.src`, 10,262.56, 1,462 bits, 0 wrong of 17,418**. Nearest new wrong one: `UNSAFE-end-in.src`, 10,191.22, 1,459 bits, 9 wrong; so even with its holes it's over the live 10,173.78.
Measured = check.sh (17,418 cases) and fractions/price.py. Counted = by hand; every count I then built came out to the bit. `gen.py` and `gen2.py` write the files, `which.py` lists wrong cases with their datum. No search, verify.sh, batch or full check.

## 1. Why the last step is hard to shorten: a budget
Whatever the layout, these are needed, in bits: signature 65; the start 71; #unMapData, #unIData, #lessThanEqualsInteger, #equalsData 15 each; `cre` and `dl` 16 each; `\ w ex` 8; a choice by tag 15 and by fields 15. Together 266, and the end `(case .. unit)` 16. What a layout adds is joins:
| Layout | Joins | Made of |
|---|---|---|
| two-a, two-b | 44 | map's name 20, one redeemer through O 5, `#headList dl` 19 |
| d6b | 46 | #tailList 19, `\ _` 4, `\ d _` with d 24, a two-way case -1 |
| pick, p-pk, reader-three, convert-three | 48 | |
| tail-tag (wrong) | 45; 41 with the first field shared | |
**A win needs 41 joins with no more than 35 of run over d6b.** Opening the winner's address by `[O [#chooseList t] w]` is 36 of averaged run by itself, a refund's start through O 31 to 54. So only one of those fits, and no shared first-field reader does.

## 2. A small reader used three times
| Reader, third use | Bits against d6b | Run | |
|---|---|---|---|
| **made by the tag**: after an award's map `#chooseList TAIL`, else "first, as a number"; used for the winner, the start, the deadline (`reader-three`) | +2 | +80.6 | 0 wrong. Proves tag, one redeemer, signature |
| **the converter chosen by the tag**: `(\ h _ [(case tag #unConstrData #unIData) h])`, same three uses (`convert-three`) | +2 | +92.1 | 0 wrong. The tag costs 11 here, not 15; one redeemer needs `(case t error cre)`, 23 |
| own reference or start by one reading, `first of (case tag INFO bnd)`, on two-a (`own-or-start`) | +53 | +89.3 | 0 wrong. It does tie tag to path without a list pick, as 9ee18e says. But info has to be fetched, 35 bits for a variable, and the reading named |
| winner's credential or start, `first of (case tag [#headList fs] bnd)` (`first-of-either`) | +34 | +37.2 | 0 wrong. One reading less saves 56, ties the tag; `#headList fs`, the name and its uses take it back |
| takes #unIData or #unConstrData as argument, `(\ f d _ [f d])` | +24 with three uses | - | counted: 48 to define, 8 saved a use |
| the same with the opening inside, `(\ f [O (\ h _ [f h])])` | +16 with two uses | - | counted: 64 to define, 24 saved a use; there's no third record |
| deadline and start as a list of two, one reader | +61 | - | counted, `(case [#mkCons START dl] (\ s l ..))` 197 for 136 |
| poster's key as first of the datum | +32 on two-b | - | counted: key read twice, and the deadline is then a second field |
| own reference as first of the map's key | +39 on tail-first | - | counted, `[f [#fstPair h]]` 55 for 16. Would prove an award's tag |
| winner as first of the redeemer | +28 | - | counted: `case fs` hands it over for nothing |
| the output or the input | - | - | the value is a second field; the input's rest is needed too |
| N a fifth time | +5 | - | nothing under e-rows' purpose. Bool searches (N in W) save 3 and need our value without `constr 1 res` |
All first-field readers save 23 or 24 a use, and only three first fields are read alone: winner's, start, deadline (as a list).

## 3. Last steps, built
In the tables: yes = right answer, else what refuses it, **open** = wrongly let out. "Many" = more than one map entry. Tag 2 and up has no branch in any of them.
| File | Bits | Award / refund | Price | Wrong |
|---|---|---|---|---|
| UNSAFE-end-in, -end-tag, -end-kt | 1,459 | 2,673.2 / 1,429.2 | 10,191.22 | 9, 12, 160 |
| UNSAFE-tail-tag, -tail-kt | 1,459 | 2,734.6 / 1,403.9 | 10,209.28 | 6, 154 |
| UNSAFE-tail-first-in, -tail-first | 1,455 | 2,755.4 / 1,511.4 | 10,229.39 | 9, 12 |
| UNSAFE-fields-take-list | 1,467 | 2,734.6 / 1,403.9 | 10,253.28 | 6 |
| **reader-three** | 1,462 | 2,734.6 / 1,510.5 | 10,262.56 | 0 |
| UNSAFE-choose-answer | 1,466 | 2,739.8 / 1,429.3 | 10,268.52 | 52 |
| **convert-three** | 1,462 | 2,744.0 / 1,524.3 | 10,274.15 | 0 |
| UNSAFE-end-drop, -end-tag-cre | 1,474 | 2,695.7 / 1,429.2; 2,687.1 / 1,443.1 | 10,290.47; 10,293.07 | 6 each |
| **path-by-fields-or-map** | 1,478 | 2,734.6 / 1,404.9 | 10,297.74 | 0 |
| **tail-drop** | 1,474 | 2,757.1 / 1,403.9 | 10,308.53 | 0 |
| UNSAFE-tail-first-drop | 1,470 | 2,777.9 / 1,511.4 | 10,328.63 | 6 |
| **first-of-either** | 1,494 | 2,732.8 / 1,425.6 | 10,395.19 | 0 |
| **own-or-start** | 1,513 | 2,837.0 / 1,425.6 | 10,579.32 | 0 |

**The tail family** (the best idea here). The tag picks a list whose tail is empty in every good case: `(case [(case tag #unMapData (\ _ dl)) SIGNATURE] (\ h t ..))`. `t` empty proves one redeemer on an award and is always so on a refund, however many redeemers. `h` is the deadline, and a map's pair isn't a number.
| | no field | one | more |
|---|---|---|---|
| tag 0 | #unIData on a pair | yes; many: a list where the winner's credential should be | Constr 0 [x] is no output datum; **open for a script winner with a hash** (-tag files) |
| tag 1 | yes, many too | payment asks for tag 1 (-tag), Constr 1 [] (-in); **open** in -kt | **open with a hash** in the -in files |
Closing that one hole costs 15 bits every way I found: the credential's tag as a drop (`tail-drop`), or `(case tag cre ..)` (`-end-tag-cre`). A longer list for tag 1 costs 35 (`[#mkCons X fs]`), nothing after the winner by #chooseList 15.
`tail-first` shares the first-field reader, now good on both paths: 4 bits less, 64 more run.

**The end family: the end checks a list.** `(case X #chooseList)` in place of `(case X unit)`; on the stack lie `t`, `unit`, and the option's leftover [], which is the wrong answer. So a leftover is used, and its lambda goes. The check costs 19 bits against 15 through O (the bits come out level, as the list needs no name), and runs 61 less on an award and 25 more on a refund. It needs a list that's empty on both paths. It also refuses a datum with a third field, 6 cases, where ours.ak and d6b allow the refund.

| Others | tag 0: none, one, more | tag 1: none, one, more |
|---|---|---|
| reader-three | start comes as Data, not a number; yes, many: a list for the credential; no such output datum | yes; #unIData on the credential; the same |
| convert-three | #unConstrData on a number; yes, many: `error`; no such datum | yes; #unIData on the credential; the same |
| path-by-fields-or-map (tag 1 gives the redeemer's own fields: empty is the refund) | `case fs` has no branch; yes, many: list; no such datum | yes; Constr 1 [] is no datum; `t` isn't empty |
| first-of-either | #headList of []; yes, many: `error`; no such datum | yes; #unConstrData on a number; the same |
| own-or-start | #unIData on a reference; yes, many: list; no such datum | yes; no input has a number as reference; the same |
| UNSAFE-choose-answer (#chooseList gives the award's whole answer, the deadline is the wrong one) | **open if start is 0**; yes, many: a number, **open if deadline is 0**; no such datum | yes; #lessThanEqualsInteger on a bool; the same |

## 4. By count only (joins; a win needs 41)
| Last step | Joins | |
|---|---|---|
| path by tag, both ends #chooseList, the refund's on `dl` | about 100 | and a refund's fields are open |
| tag picks #chooseList or `(\ _ _ _ [LE START])`, answers on the stack | 76 | |
| `[#chooseList L cre DL]` for d6b's `(case L J cre)` | 81 | |
| tail against `dl` picked, named, read twice | 77 | |
| end checks `(case tag TAIL fs)` | 77 | right for tag, fields and map but `0 []` |
| tag 1 hands over [bound, fields of the redeemer] | 99 | proves a refund's fields and an award's tag |
| list for both is `fs` or `dl`, path by fields | 59 | |
| path by d6b's list, end checks `fs` or `ex` | about 112 | closes e-pairs' p-list, which `(case fs .. error)` does for 23 |
| winner's credential and start opened by one `case`, payment's #headList reads both | 52 before the signature | |
| comparison with the deadline first | - | no builtin says "not less": the good answers would differ |
| dates by #serialiseData | - | wrong below zero (e-refund) |

## 5. What would have to change
- d6b: joins of 41, so 5 off. Its three two-way cases (tag, fields, list) already use both branches; what's left is #tailList and the reader `\ d _`.
- The tail family: an award's tag for nothing. Then `tail-*` is 1,459 and needs 36.3 less, `end-*` 1,459 and 18.2 less. So that alone isn't enough either.
- **For other contracts:** `(case X #chooseList)` as the end, with a leftover [] as the wrong answer, is a list-is-empty check for 19 bits if that list comes off the stack. I haven't tried it on swap or shop.

## Not checked
verify.sh, batches, other purposes, blind attack, on any file. The counted rows. The budget in section 1 is an argument over the joins I know, not a proof: no program tried all last steps.
