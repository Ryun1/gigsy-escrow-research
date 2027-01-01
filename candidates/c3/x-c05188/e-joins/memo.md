# Escrow: every last expression by price (session c05188, e-joins, 31 December 2026)

**No find.** `pj.cpp` tries every last expression from a set of parts, by size, cut on bytes and both paths' run. With today's parts, up to 1,463 bits and under 10,260, only three programs are right: the live one with its tie (10,173.78), d6b (10,182.00) and two-a (10,209.74). With the new parts nothing came in under 10,173.7, but eight of those runs didn't finish (section 2).
"Complete" always means within the cuts of section 3. Some of those are arguments, not proofs.

## 1. Controls, on the final build
| Run | Finds | Price, bits, run | check.sh |
|---|---|---|---|
| n-both | live program's tie | 10,173.78, 1,463, 2,033.8 | 0 of 17,418 |
| n-both | d6b | 10,182.00, 1,460, 2,042.0 | 0 |
| n-named-pick | two-a | 10,209.74, 1,458, 2,069.7 | 0 |
| ctl-no-pick (#tailList removed, so no list pick) | nothing | | |
The live program and its tie have the same table and price, so one stands for both; a run with fewer parts printed both. `ctl-no-pick` and `c1` ran on an earlier build: same cuts, slower lookup.
With fewer parts, also right: d6b with #headList named (10,226.00, 1,468), the live tie with `[#equalsData cre]` named (10,231.63, 1,468), d6b with `tag` put in the datum's place by the slot rule.
**No control passed for:** `(case X #chooseList)` as the ending (UNSAFE-end-in), two-name lambdas, and `(case MAP [#ifThenElse SAME])` (ift-constr, 1,477 bits). Short tests of the first and third stopped on time.

## 2. What's covered
The base is: the signature's result, `tag`, `fs`, `cre`, `dl`, `ex`, the start as a number, the payment with tags kt/kt, tag/kt or kt/tag, true, false, both comparisons, #equalsData, #unIData, #unMapData, #headList, #tailList, #chooseList, #ifThenElse, #nullList, #dropList, constr 0 or 1 with one field. Both ways round: false good, true or [] good. The first two rows go to 10,260, the rest only look under 10,173.7. All go to 1,463 bits.
| Run | Added | State | Right |
|---|---|---|---|
| n-both | - | complete | live, d6b |
| n-named-pick | map named, winner's address opened by any function | complete | two-a |
| w-lists | `nil`, `closed`, `unit`, "good if it doesn't fail" | complete | none |
| w-named-pick | the same without `unit`, map named, pick | complete | none |
| w-named | the same, map named, no pick | complete | none |
| w-hl | #headList named at the root | complete | none |
| w-test | `[#equalsData cre]` named | complete | none |
| w-bytes | #equalsByteString, #unBData | complete | none |
| w-left-ite | the leftover [] taken by #ifThenElse | complete | none |
| w-left-list | the leftover [] taken by #chooseList | **stopped on memory** at size 225 of about 400 | none so far |
| w-start | the start as record, pair, field list or number, #unConstrData | **stopped on terms** at 125 | says little |
| w-unit | each path gives `unit` itself | **stopped on terms** at 275 | none so far |
| w-slots | any term in the payment's tag, datum tag, datum fields or datum; #constrData, `bnd`, `red`, `nil` | **stopped on terms** at 125 | says little |
| w-two | lambdas with two names, `(\ w F)` on the fields | **stopped on terms** past 125 | says little |
| s-slot-o | any term as the payment's own tag | complete | none |
| s-slot-d | any term as its datum's tag | **stopped on time** (60 s) at size 300 of about 390 | none so far |
| s-slot-l | any term as the datum's fields | **stopped on time** (60 s) at 300 | none so far |
| s-slot-w | any term as the whole datum, `bnd` | **stopped on terms** at 125 | says little |
| s-constrdata, s-bnd-red (1 January) | `nil` with #constrData; `bnd` with `red` | complete | none |
| the rest of s2, and s3, in group2.sh | `(\ w F)`; two-name lambdas by false and by true; `unit` on each path; s-slot-d again, longer | **not run**: taken out of the line at 00:32 UTC, `./queue2.sh s2 s3` starts them | |

Never tried: constr with two fields, constr round a function (switches BIG and WRAP), `[#constrData kt]` itself (`kt` is only known inside the payment), `w` or the credential as a leaf, three-way cases, the signature search's other forms except the named test: by e-sign they cost 41 bits or more, and a program may spend 47 on all its joins (bits over the required parts).

## 3. Cuts
**Sound for a program that uses all the required parts:**
- Size and run of the parts still missing are added to what's there. One bit of slack for a two-way case (-1); a program needing two such cases later could be cut.
- A term gives way to one that's no longer, no dearer on either scored path, equal on every case that must pass, and equal or failing on the others.
- A function or constr that's thrown away; a choice that's always the same.

**Not proofs:**
- Required: signature, start, deadline, tag, `fs`, `cre`, payment, one equality, one comparison, #unMapData.
- Named-variable terms: at most 20 bits of joins and size 80 (24 and 112 in c1 and ctl-no-pick), one variable at a time, bound only to the values listed in `sc`.
- Each half of a two-way case must serve all good awards or all good refunds. A branch for some refunds only isn't found.
- One idle lambda directly on another term, no more. No comparison with `tag` as the first number, no start as a count.
- constr only round a value that's no function and no two-way choice.
- The signature's map, the winner's key and the start may not be thrown away.
- Everything is judged on 45 made-up cases. Whatever is right there goes through check.sh.

## 4. Wrong programs under 10,130
None has fewer than four mistakes on the small cases. All of them leave out a whole check, so none is a near miss. A wrong program that leaves out a part is only listed if it still fits after that part is charged, so the list isn't full. The third run for these, with the leftover [] taken by #chooseList (h-left-list), stopped at its term limit with none so far.
| File | Price | Bits | Award / refund | Wrong of 17,418 | Lets out |
|---|---|---|---|---|---|
| UNSAFE-tail | 9,391.13 | 1,328 | 2,648.8 / 1,261.6 | 368 | refunds at any time; script winner with a hash |
| UNSAFE-no-date | 9,486.06 | 1,346 | 2,662.6 / 1,261.6 | 362 | refunds at any time |
| UNSAFE-no-date-pick | 9,513.33 | 1,346 | 2,734.6 / 1,244.1 | 362 | the same |
| UNSAFE-start-only | 9,914.94 | 1,421 | 2,647.9 / 1,342.0 | 160 | refunds with any start; two fields with tag 1 or 2 |
| UNSAFE-many-redeemers | 9,934.20 | 1,422 | 2,623.5 / 1,404.9 | 492 | awards beside other contracts (e-pairs' d-single) |

## 5. Slips
- `w-two` peaked at 1,651 MB, over the 1.5 GB allowed: the limit counted terms, not values and tables. Since then it stops at 1.3 GB of real memory.
- The seven tickets w1 to w5, n1 and h1 ran outside the slot, as the coordinator allowed. The rest went through it.

## Not checked
extra_field.py and sweep.py, verify.sh, batches and other purposes, on any file here. Nothing new was right, so there was nothing to run them on.

## Files
`pj.cpp` (options at the head of main), `run.sh`, `group.sh` (the seven tickets), `group2.sh` and `queue2.sh` (the parts), `runs.txt`, `sol-*.txt`, `log-*.txt`, `parts.py` and `hl.py` (bits and run of the fixed parts), `real.py` (lines into programs, with check.sh; NAMED=1, HL=1, TEST=1 as in the run), `diffs.py`, `unsafe.py`. Prices agree with price.py within 0.03, except three lines in sol-h-* that have no payment. tmp-*.src and `old/` can go.
