# The counter's near misses, taken apart and crossed (c-near, session c05188, 31 December 2026)

**No find.** `counter/best-7721.src` (u0, 975 bits, 7,720.39) stands. Nearest new program: `ite-open-rest.src`, 979 bits, 7,804.21. Fewest bits: `kfirst-pick-opener.src`, 963 bits, 7,852.18.
`mk.py` writes the ten programs, `tab.py FILE` prints the parts of 45 to 129 bits. "Measured" is check.sh; each file has 0 wrong of 10,002. Five of them (kfirst-pick-opener, ite-open-rest, ite-open-rest-o, tail-walked, t1-tail) also have 0 wrong of 307 on `c-second/outs.py`. No full check, no attack.py, no large batch, no search.

## The four programs in parts (bits / steps / builtin cost on the scored runs, average)
Each row stands alone; they overlap and leave out the glue. Tests, constants and unused binders of u0: `x-9ee18e/bytype/memo.md`.
| Part | Job | e7746 | e7756 | t1 | r967 |
|---|---|---|---|---|---|
| whole | | 977 / 246 / 523 | 976 / 247 / 527 | 965 / 259 / 527 | 967 / 259 / 527 |
| record opener J | opens every record | 79 / 80 / 29, 8 runs | same | 79 / 90 / 33, 9 runs | same as t1 |
| body of the loop's `\ a` | address or reference equal; hit or next | 112 / 28 / 307 | same | 110 / 28 / 307 | 126 / 31 / 307, opens the other fields too |
| route to the redeemers map | | 87 / 11 / 21 | same | same | same |
| one redeemer, beyond the route (bits, count) | | 13: tail by case 6, refusal 7 | 12: pick for a #headList | 5: pick through J, a ninth J run | 5, as t1 |
| value test with its refusal and what follows | | 69 / 8 / 118 | 66 / 7 / 110 | 69 / 8 / 118 | 66 / 7 / 110 |
| outputs list | | 52 / 7 / 12 | same | same | same |
| info | our reference and the old number | 49 / 6 / 8 | same | same | 53 / 7 / 8 |

## Why the four stay where they are (counts)
Take the redeemers check out and these frames are left: t1 869 bits, r967 871, u0 872, and 873 for e7746, e7756 and t7775. The route adds 91 with its application. The known checks add:
| Check | Bits | Run, about | Needs | Fits |
|---|---|---|---|---|
| pick through J | 5 | 87 | a record of which only the first field is wanted | t1, r967, t7775 |
| pick for a #headList | 12 | 30 | a #headList on a list written out | u0, r7734, e7756. t1 has none |
| tail as the third walk's k | 13 | 14 | a third walk with a k written out | e7746. t1, r967 and u0 give the output's own fields there |

- **e7756 less 1 bit** is u0: our value read by #headList in place of a name is -1 bit for +7.84, all that e7756 had to spend.
- **e7746 less 2** would be that exchange twice, or a lambda less with an application turned into a case. The output's fields are read as first and rest, but the rest is never named, so there's nothing to undo.
- **t1 and r967** run nine J's of ten steps. The ninth is the pick. A plain opening of the new datum costs 7 bits or more, and u0 is what that gives.

## Built (measured)
| File | Price | Bits | Idea | Why it lost |
|---|---|---|---|---|
| kfirst-pick-opener | 7,852.18 | 963 | **k before the record, `W = (\ k [J (\ key V LOOP)])`: the opener's leftover [] and a missed element's fields become one unread argument of the loop, 4 bits less.** Search written twice, pick through J | our output opened twice: run 2,440, and 2,308 would win |
| kfirst-tail | 7,932.12 | 991 | e-twice with k first | the tail waits on the stack, so it needs a name: +20 |
| kfirst-name | 8,046.49 | 985 | k first, `S = (\ k (case r [W k]))` | +16 against t7775, and dearer |
| tail-walked | 7,873.11 | 986 | the redeemers' tail as one more list for the shared search: a pair is no record, so a second redeemer fails | 22 bits against e7746's 13 |
| t1-tail | 7,875.57 | 993 | cross: e7746's check in t1's frame | t1 saves at the end of the list, which e7746 can't use |
| r967-tail | 7,875.68 | 995 | cross: e7746's check in r967's frame | the same |
| ite-open-rest | 7,804.21 | 979 | e7746 with the value test as the pick of the redeemers field (bytype's c-gate, 7,826.86, was this on u0) | 5 less at the test, 7 more to name the output's other fields and open the datum through J |
| ite-open-rest-o | 7,825.08 | 977 | the same on r967's hit | two bits less than the last, 21 dearer |
| ite-head-twice | 7,816.34 | 991 | the same, value by #headList | +14 |
| ite-opener | 7,878.65 | 984 | the test picks through J: `[J [#ifThenElse TEST] datum]`, 12 bits less there | the datum has to be fetched again: +19 |

## Counted by hand
| Idea | Bits | Why |
|---|---|---|
| `[#dropList [#multiplyInteger 8 DIFF] T]` proves "one higher": 0 or less gives the reference inputs, 2 is past the end | +8 | right by reading, but a builtin (15) for a refusal (7). DIFF + 7 is unsafe: the next field, the datums, is a map too |
| DIFF as the loop's list: 1 takes the end branch as [] does, 2 fails | +9 | a name (16) for a refusal (7) |
| `#chooseList TAIL unit`, the rest of the inputs as the bad answer, for e7746's outer case | +12 | the pick is 23 |
| k as loop state; the input's hit leaves the loop through `(constr 0 HANDLER true)` | about 972 before any redeemers check | old number and our value have to be fetched apart from W. The frames above are 869 to 873 |
| an opener that hands over all fields as one list | -22, then +44 for context and transaction, +38 in the loop | the loop reads two heads a round |
| list first, k left under it on the stack | +36 | the hit has to turn three arguments round |
| J written out in the loop | +47 | saves about 9 steps, 62 |

## A hole in count-synth
Its list PLAIN in `synth/src/main.rs` (values a test may pick) has no REDD. So its "none" doesn't cover the value test as the pick of the redeemers field. By hand (bytype and here) that's 84 or more too dear.

## What would have to change
- k first saves 4 bits in any frame that writes every k out and opens our output anew. The second opening is what's too dear.
- For ite-open-rest: 4 bits less and about 40 less to run.

## Not checked
The sums of three were read against the programs, not fitted by machine. Nothing was polished, so each price is an upper limit for its layout.
