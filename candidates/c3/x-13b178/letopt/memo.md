# Exhaustive sharing search (letopt, session 13b178, Q194, 31 December 2026)

**No find. All four sharing controls pass. Sharing the escrow 10,174 any other way, with up to 4 names chosen at once, gives nothing under 10,173.78.** The next best is 10,194.55 (1,462 bits, `(\ _ #headList)` named as well), which is agent proofs' n9.
A second search, which changes the program first and then shares it again, failed both its controls, so its "nothing" says little.
Escrow only, as the coordinator asked. Counter, swap, shop and two-of-three were only used as controls.

## What it does
`tool/` (Rust; `run.sh` for one file). It takes a right program, writes out every helper and name (recursion knots stay), and lists every shape that occurs at two places or more, with 0 to 3 holes, in every order of the holes. For a set of helpers, the cheapest way to write the program is worked out exactly in bits, with steps from the measured run, including calls that leave their last arguments off. Every pair of helpers is worked out in full. For 3 and 4 names a limit with a 1,000-lovelace margin skips the hopeless ones. What's within the slack is written out, priced and tested on every stored case.
- Holes may be functions or continuations. Kinds of name: a function, a value worked out once (placed high or low), a delayed term.
- Forms tried of each program: as it is, names bound as late as possible, and the sides of an equality in either order.

## Controls (named in controls.md before the first run)
| Control | Names | Result |
|---|---|---|
| (a') swap 6,321 with `o` written out | 1 | **passes**, 6,320.40 |
| (b') two-of-three 5,001 with its starter and its search written out | 2 | **passes**, 5,000.38 |
| (c) escrow 10,174 with W and O written out | 2 | **passes**, 10,173.78 |
| (d) counter 7,721 with J, W and the last step written out | 3 | **passes**, 7,720.39 |
| (a) swap 6,822 to 6,321; (b) two-of-three 5,446 to 5,116 | | not sharing steps, replaced before any run (reasons in controls.md) |
| (e) escrow 10,205 to 10,174, second search | | **fails**: levels 1 and 2 finished, the third cut off |
| (f) escrow 10,289 to 10,205, second search | | **fails**, cut off in level 2 |

(a') to (d) were passed again with the final tool (`tool/bin/l5`). Each is a program the tool wrote out itself and then had to put back, so they show it finds sharing that exists, not that a better sharing exists.
Faults found on the way, all fixed: controls.md. Of the three faults in refill, none was here as such; one like the first was, and was fixed before the first control result.

## Escrow runs
| Run | Covers | Result |
|---|---|---|
| live4 | 10,174, up to 4 names, 12 written-out forms (W, O, both or neither kept), 2.5 million sets, finished | nothing under 10,173.78; then 10,194.55 |
| part0 to part6 | all 1,007 different right programs within 250 that were on disk at 14:21 UTC, up to 3 names, finished | nothing within 40 but the known ones |
| new4 | 73 programs other sessions wrote up to 14:55 UTC, up to 4 names, 4.0 million sets, finished | three got cheaper than they were: 10,233.47 to 10,212.70 (1,460 bits), 10,248.48 to 10,204.48, 10,248.94 to 10,208.40 |
| new5 | the 131 cheapest of 199 different ones written after that, up to 15:40 UTC, up to 4 names, cut off | nothing under 10,173.78 |
| climb | changes to the written-out 10,174 (glue only), 442 right forms, cut off | nothing |
| re2-10174 | one change to 10,174 (up to 330 dearer), then up to 3 names, 164 forms, finished | nothing; one form got cheaper by re-sharing |
| re3-10174 | one and two changes (each up to 90 dearer), 2 names, finished; a third cut off at 11 of 40 | nothing |
| frames0, frames1 | the same from six near frames, one change finished, two cut off | nothing |

"Different" means different once everything is written out.

## Near misses
- c05188's d6b, 10,182.00, 1,460 bits: sharing it differently gives nothing. It still needs 5 bits at up to 35 more run. With `(\ _ #headList)` named it's 1,459 bits, 10,202.78, as c05188 has.
- The 1,457-bit frame (c05188's d6-J1, 10,233.47) is cheaper shared another way, 10,212.70, but at 1,460 bits, so it moves away from the byte.

## Not covered
- A case's own names as the shared thing: `[#headList L]` and `[#tailList L]` turned into one `(case L (\ a r ..))`. The tool keeps the openings a program has.
- A helper handed on through its own self argument; more than 3 holes; a computed argument that would have to be delayed.
- The third fault of the second search: it can't move work from a continuation into the argument that waits for it, which is the 10,205 to 10,174 step.
- Real runs on counter, swap, shop, two-of-three, time-lock, owner and secret. The lists of right starts are ready in `lib/` (`jobsB.sh` has the commands; use `tool/bin/l5` and `--from 2`).

## Sources
github.com/a9lim/blam, commit 9a70747: read `docs/classical/golf.md` in part and the first 420 lines of `src/cli/golf/letopt.rs` (of 1,080); nothing run. Its search shares equal closed parts and moves single parts; the holes, the step prices and the pair limit here are ours.

## Correction by 13b178 (31 December, 16:50 UTC): a fault in the escrow runs, found on review and made good
**The runs with `--only-full` (part0 to part6, new4, new5) first write out every name. If a program works a value out early on purpose, because that is a check, the written-out program is wrong, and so is all it can be shared to. The tool said nothing about it.** Found on c05188's e-tag/two-a (10,209.74), whose `m` is the signature check on a refund: 98 re-shared versions priced, none right. So "nothing" in the table above didn't count for such programs. The live 10,174 isn't affected (live4 kept every choice of names, and its written-out form is right).
- Counted over all 1,279 programs (orch/count.sh): 71 affected, 1 of the 1,007, 4 of new4's 73, 66 of new5's 199.
- Done again with up to 5 of their own names allowed to stay, every subset, and up to 3 new ones, finished (orch/redo.sh): nothing under 10,209.74. Three of the 71 aren't right programs to begin with.
- new5's cut-off is made good: the 68 programs it never reached were done the same way, finished (orch/rest.log). Best 10,173.78: two dearer programs (10,365.64 and 10,388.86) come down to the live price, none under it.
- d6b, d-datum-inside and d-datum-inside-n: not affected; same settings, finished, best 10,182.00.
So: 10,174 is closed for up to 4 names (2 names complete, 3 and 4 with the limit above). Every other frame that was on disk by 15:40 UTC is closed for up to 3 names.
Anyone using this tool: leave out `--only-full`, or run with `-v` and look for "right false".

# Q203: sharing on the two-of-three, and joining on both (13b178, 15:03 UTC, 1 January 2027)
**No find. The two-of-three part is finished. The escrow part is open: it was stopped after 1,050 of 1,800 planned starts, and its control inside the run failed.**
Joining = two uses of the same list (head, tail, drop, or a case on it) become one `(case L (\ a r ..))`, then every way to share names is tried. Tool: join/join.py, then tool/bin/l5. Controls and rules: join/controls.md.

## Two-of-three: finished
| What | How much | Best |
|---|---|---|
| Sharing, up to 3 names | 1,800 programs, all finished | 5,000.375, the live one itself; then 5,002.10 |
| Sharing, up to 4 names | the 200 cheapest, all finished | same |
| Joining, then sharing up to 3 | 1,965 programs, 633 with a pair, 3,148 right different forms, all finished | 5,045.18 |
The live program has no such pair. 3 names use a cut-off that was tested on controls, not proven. The joining control had only one start here (5,382.96 back to 5,000.375).

## Escrow: open
1,998 programs within 250 of the live price gave 35,450 right different forms.
| Group | Shared | Result |
|---|---|---|
| The 1,500 cheapest before sharing (10,283 to 10,338) | 1,050 starts finished: 1,049 of these forms and plant A. Another piece was stopped after 53 (join/stopped), not counted | nothing within the cut-off, 40 over live by the tool's estimate |
| Random 300 of the other 33,950 | **0** | not started |
| The rest, 33,650 | 0 | left out on purpose: about 12 hours |

**The two checks f46f26 asked for:**
1. **Count of starts with a right written-out form: not done.** In those starts 33,000-odd re-shared programs were priced and none was right. In the one start I took apart, the wrong ones came from written-out forms where an early check had moved, and the right forms were searched too. Each program's own names were allowed to stay in every start, but how many starts had a right form with at least one name written out hasn't been counted.
2. **Planted control: done and failed.** Plant A (the live program in disguise, number 948) didn't come back. It was a badly chosen plant: of two joined forms at the same price I took the one that joins in a different place. Its twin comes back to 10,173.78, tried only afterwards and outside the run. Plant B (two-a, with the early check) was never reached in the run; on its own it comes back to 10,209.74.

**So the 1,050 empty starts aren't evidence yet that joining has nothing on the escrow.** The five earlier controls passed as their own run, with all their joined forms.

## To carry on
```
/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-13b178/letopt/join/resume.sh
```
It goes through slot.sh, skips pieces that are finished, and does numbers 1,050 to 1,499 (plants B at 1,207 and A2 at 1,306), the three forms the plants pushed out, the random 300, and the count over the first 1,050. About 35 minutes of waking time; only its syntax has been checked, it hasn't been run. Passes if escrow-r1200.tsv has both 10,209.74 and 10,173.78. Nothing right within 50 of 10,173.78 in the random 300: leave the rest. Then, if most starts have a right form, close Q203.
