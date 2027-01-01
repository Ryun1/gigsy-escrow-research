# Tricks from small lambda terms (R2, session 9f68e4, 31 December 2026)

**No find. Nothing went to keep.sh.** Best result: a new layout for two-of-three, `two__s2.src`, 5,145.78 (710 bits, 149 steps), 59.05 over the best. Shop, swap and escrow: every trick loses, except `swap__tie.src`, which ties at 6,229.18.

Prices are before rounding, measured with `p.py` (engine and `moves.sh --check`). "By hand" marks what I only counted. `gen.py` to `gen5.py` write the programs. The `*__k.src` files are controls and give the known best prices. 0 wrong on --check unless the table says otherwise.

## 1. Two-of-three
| File | Price | Bits | Steps | Trick | Part to blame |
|---|---|---|---|---|---|
| (best) | 5,086.73 | 686 | 159 | | |
| **s2** | **5,145.78** | 710 | 149 | two functions from one knot | 24 bits more, 73 less to run |
| s2x | 5,147.50 | 705 | 148 | s2, context opened with #dropList | 2 bits over the byte |
| s2x-d | 5,162.62 | 675 | 131 | s2x, compares Data | 4 bits over the byte; 191 more to run |
| s2i | 5,167.63 | 703 | 155 | s2, signers opened where used | opened again for the next key |
| s3 | 5,199.16 | 723 | 144 | s2, the start written twice | 13 bits |
| s4, s4-d | 5,211.07, 5,226.19 | 701, 671 | 163, 146 | z takes the list of keys | the start runs again for every key: 108 more to run than s2x |
| s1i, s1 | 5,211.45, 5,254.53 | 723, 730 | 145, 146 | staged, `[g g]` inside | the outer function is handed on through the stack |
| s5, s5-d | 5,231.84, 5,246.96 | 701, 671 | 166, 149 | itself last, end of signers is `z` | needs a dummy argument, which eats the 20 bits saved |
| staged | 5,268.38 | 734 | 148 | the walk is a value waiting for its key | end of signers 62 bits |
| s2l | 5,286.84 | 730 | 151 | s2, list named, not its Data | 20 bits |
| s6, s6-d | 5,332.43, 5,347.55 | 721, 691 | 162, 145 | s5 staged | 20 bits |
| wait, wait-ff | 5,447.82, 5,491.82 | 741, 745 | 167 | handlers wait on the stack, a hit eats one | a hit is 46 bits, not 12 |
| staged-j | 5,460.23 | 750 | 163 | staged, "go on" named | the name costs more than it saves |
| annih, annih-stack | 5,711.36, 5,796.91 | 763, 771 | 186, 192 | a hit is `[c n]`, a miss `[n c]` | naming the walk over the other keys, about 58 bits by hand |
| taba, taba-n | 5,736.60, 5,850.28 | 751, 776 | 201, 192 | the other keys first, combined on return | taba compares every key |
| staged-ff | none | 731 | | broken try | 1,340 wrong (opens 171). Not a candidate |

**s2:**
```
z = (\ p (case SIGNERS [p p]))      r = [z P]      main = [(\ _ unit) (case (case KEYS r) r)]
P = (\ p x sr k (case EQ [(case sr [p p] (\ _ kr (case kr [z p]))) k] (\ kr kr)))
```
`[p p]` goes on with the signers, `[z p]` starts them again for the next key. r is a value that waits for its key, so there's no outer function, and main opens the signers once for two searches.
- Same tests on the same values as the best. Purpose and datum are read as in the best. An empty list of keys or signers fails at a `case` with one branch.
- To win at about the same running cost it needs 695 bits, 10 less than s2x. By hand I found none: dropping the wrapper, a hit that goes on by itself, and the whole key list as the argument each cost 11 to 40 bits more.
- `moves.sh` 75 s on s2x and on s2x-d: both come back to 5,145.78, no lower.

## 2. Shop and swap
| Trick | Shop: price, bits | Swap: price, bits | Part to blame |
|---|---|---|---|
| (best) | 5,934.68, 788 | 6,229.18, 847 | |
| tie: `(\ p [p p])` on the opened body | 5,945.07, 789 | 6,229.18, 847 | shop: a miss costs more steps |
| stack: a function for each answer | 5,978.68, 796 | 6,273.18, 855 | 8 bits, no step saved |
| one-b: one branch for hit and miss | 6,146.31, 808 | 6,437.34, 866 | a hit gives a half-applied loop, so a wrapper is needed |
| one: the same, itself last | refuses 3,100 | refuses 3,154 | the opener is applied to the loop and fails |
| gen-n: address first, amount tested on return | 6,168.53, 824 | 6,469.95, 880 | naming the way on |
| gen: the same, written twice | 6,191.76, 836 | 6,493.18, 894 | the second miss |
| cell: the opener takes a list and gives fields and tail | 6,760.85, 911 | 7,034.57, 967 | fields have to be opened again; the context isn't in a list |

`shop__pick`, `swap__pick` were not priced: they are the best layout again.

## 3. Escrow
| File | Price | Bits | Steps | Trick | Part to blame |
|---|---|---|---|---|---|
| nest-o | 10,481.42 | 1,501 | 250.5 | the output search runs inside the test that finds our input | turning its result into `true`, reading the output's field |
| nest | 10,481.88 | 1,500 | 250 | the same, plainly | 29 bits |

By hand: a hit that hands the element to a waiting function costs well over 50 bits net, since the signer search has a list waiting and not a function.

## 4. One continuation, different numbers of arguments (the coordinator's question)
I found no single named theorem. The nearest forms:
- Tromp's 162-bit interpreter runs `list (\bit0. bit0) isvar next`: handlers wait on the stack and each case eats as many as it needs.
- Its `vararg` term, and Danvy's "Functional Unparsing", where the control string decides how many arguments follow.
- Push/enter evaluation (Marlow and Peyton Jones): the function called decides how many waiting arguments it takes. The UPLC machine behaves like this. My reading, from a search summary.

**It doesn't pay on shop, swap or escrow.** It needs a hit that goes on with the same loop. There a hit stops.
- Shop, swap: built (`one-b`), 20 and 19 bits more.
- Escrow, by hand: the branch is 4 bits shorter, but a hit must be #headList for the list that waits, and `[s s]` isn't.
- "Leave it under the walk" proves "no second". These three ask "at least one".
- Counter: I built nothing. By hand, k2 without the inputs after ours is still about 80 over at 953 bits, before paying for the stop.

## 5. Sources
Read (the parts that matter, not every page):
- Tromp, Functional Bits: https://tromp.github.io/cl/LC.pdf ; programs: https://github.com/tromp/AIT (ait/int.lam, ait/vararg.lam, rosetta/mutrec.lam, numerals/eq.lam, lists/)
- Kiselyov, fixpoint combinators: https://okmij.org/ftp/Computation/fixed-point-combinators.html
- Danvy and Goldberg, There and Back Again: https://www.brics.dk/RS/05/3/
- Danvy and Nielsen, Defunctionalization at Work (opening pages): https://www.brics.dk/RS/01/23/
- Lynn on Kiselyov's translation: https://theory.stanford.edu/~blynn/lambda/kiselyov.html
- Launchbury and others, hyperfunctions (opening pages): https://arxiv.org/pdf/1309.5135

Only the abstract, a search summary or a skim: Danvy, Getting There and Back Again https://fi.episciences.org/9356/pdf ; Danvy, Functional Unparsing https://www.brics.dk/RS/98/12/ ; Marlow and Peyton Jones https://www.microsoft.com/en-us/research/publication/make-fast-curry-pushenter-vs-evalapply/ ; Mogensen's self-interpreter https://www.cambridge.org/core/journals/journal-of-functional-programming/article/efficient-selfinterpretation-in-lambda-calculus/4727ED102FD8F5C5950EBBFE776E8C69

| Trick | From | Where |
|---|---|---|
| several functions from one knot | Kiselyov; Tromp's mutrec | s2 |
| a started walk as a value | staging, my own step from there | staged, s1 to s6 |
| `T = \x y. y x`, two folds that cancel | Tromp's numerals/eq | annih |
| recurse on one list, return along another | Danvy and Goldberg | taba, gen, nest |
| handlers on the stack | Tromp's int.lam | wait, stack |

By argument only:
- Hyperfunctions and convolution pair two lists in step. Our lists are in unrelated orders.
- Combinators: a variable costs 12 bits at any distance, so rules that shorten indices gain nothing.
- Church lists: `case` on a list is already the cheaper form.

## 6. Not checked
- `batch.py` on s2 ran and is clean: no batch that fits theirs misses ours, at most 43% of mem and 13% of cpu. It uses the first scored transaction only. No other file had it. people.mjs, any.sh and keep.sh weren't run on anything.
- The escrow files had only --check, no verify.sh.
- No polish on shop, swap or escrow files.

## 7. What would have to change
s2 needs a hit for 6 bits instead of 16, or an end of the signers for about 44 instead of 54. The layout pays more the more searches share one list.

Leftovers: `b.txt` (an unfinished escrow text) and `escrow__last.src` (a copy of the best) mean nothing; a hook refused the delete.
