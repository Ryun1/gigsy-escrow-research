# Code golf as people practise it (KEY golf, Q180, session 13b178, 31 December 2026)

**No find. Nothing here is under a live price, and nothing went to keep.sh.** Best new layout: `a-sig-ob.src`, two-of-three, 5,161.75 as written; the search took `a-sig.src` to 5,156.88. The live one is 5,000.38. One thing to keep: `a-sig.src` is right at **660 bits**, 2 fewer than the smallest signers-outside program before it (e2-dig-d, 662), but it costs 1,490 to run where 1,260 is allowed at that size.

Prices are before rounding, by `price.sh` (398a15's p.py: price, bits, steps, 10,003 quick tests). `gen1.py` and `gen2.py` write the programs. "Count" = bits by hand, never built. All of it is on two-of-three except where a line names another contract.

## Built
| File | Price | Bits | Run | Wrong | Trick | From | Why it loses |
|---|---|---|---|---|---|---|---|
| c668 | 5,002.52 | 668 | 1,218.5 | 0 | control, the known form | | |
| a-sig | 5,230.26 | 660 | 1,490.3 | 0 | the loop takes a list and closes over its element, so the inner end is the outer loop itself, `[q q]`, 28 bits against 54, and the element isn't handed on; main is `[q q [q q S]]` | carrying nothing in the loop (Haskell point-free tips; "every case in one rule", Prolog tips) | keys dug out for both signers: about 272 more |
| a-cell | 5,232.72 | 664 | 1,448.7 | 0 | the same with `case` outside the function | | the same |
| a-sig-o, a-sig-ob | 5,162.17, 5,161.75 | 667, 697 | 1,378.2, 1,201.8 | 0 | a-sig with the option named by `case` (7 bits); on Data, on bytes | | 162 too much to run at 671 bits, 118 at 703 |
| a-sig-b | 5,229.84 | 690 | 1,313.8 | 0 | a-sig on bytes | | |
| a-key, a-key-s, a-key-sb | 5,352.36, 5,233.12, 5,218.00 | 660, 667, 697 | 1,612, 1,449, 1,258 | 0 | the same with keys outside; signers' field named | | 4.33 comparisons, the end of a list reached in scored runs |
| a2-sig, a2-key | 5,274.26, 5,410.21 | 664 | 1,490, 1,626 | 0 | a-sig with the function handed on last (Tromp: "Nil M N = N, and N gets itself as third argument") | BLC page | the end has to drop it: 4 bits, no step saved |
| a-three | 5,359.80 | 676 | 1,531.8 | 0 | three keys: the inner knot replaced by `[t [t [t t]]]` (numerals as loops) | BLC and SKI answers | a miss 16 bits less, the start 32 more |
| d-sig | 5,395.32 | 681 | 1,523.3 | 0 | a hit is a bare builtin, `#listData`, 11 bits against 16, and one opener undoes it | point-free tips; my own step | the opener costs 18, the hit saves 5 |
| c-stack | 5,284.83 | 708 | 1,280.8 | 0 | no wrapper: what a hit does waits under the signers | Underload, "put values into the program" | a hit 36 bits, not 16; the wrapper is only 18 |
| c-arg | 6,089.49 | 821 | 1,469.5 | 0 | the hit's continuation is the starter's parameter | the same | keys written twice (147 bits); with one starter the count is 688 |
| t-sig | none | 695 | | refuses 4,723 | the list stays whole on the stack and a hit is `#tailList` | Forth, "leave the junk" | broken as written; right it's 711 bits (count) and a #headList a comparison. Not a candidate |

`size.sh`, 45 s from a-sig (slack 260, keep 20; 62 opened, 14,598 priced, **not finished**): 5,230.26 to 5,156.88 (710 bits, run 1,152.88). It found a-cell's size and run by itself. The same search from a-sig-o and a-cell was queued and I stopped it before it ran, so those two are unsearched.

## By count only (bits against the 668 form)
| Trick | Source | Count | Verdict |
|---|---|---|---|
| `a == b ? a : c`, `a ? b or c : b and c` | Stack Overflow 3076078 | three membership answers always, keys by name 66 bits | known: `maj*` in x-398a15/two, 6,316 and up |
| add the answers, compare with 2 | the same | 49 bits a hit against 16, no early exit | loses |
| join the lists, look for a repeat twice | "first duplicate", set intersection (codegolf 74888) | the join alone is about 136 bits | loses |
| all hits give `true`, a missing key gives the keys left, then `case R1 LOOP true` | "fail is a value" (Prolog, Haskell list tips) | about 47 more, always 5 comparisons, and `[]` is ambiguous when the last key is missing | loses, and wrong without more |
| the end gives the missed signer back, `#mkCons`, 15 bits against 54 | Haskell `(:)` tip | goes round for ever on a stranger | known (t2-grid) |
| drop one thing for every missing key, fail on the second | "leave the junk" | always 5 comparisons | known: d6, n6 |
| a value that is both the self and the end (`a a` as "or") | Church booleans in BLC (codegolf 190325) | that is a2-sig | built |
| several fixpoints from one knot (codegolf 229602, 266083) | | that is r2-lambda's s2 | known |
| `last$x:[y|b]`, choose by building or indexing a list | Haskell tip 96371 | that is our pick with #chooseList or #ifThenElse | known |
| "uses itself last", "reverse" and "divides" in Tunney's list | justine.lol/lambda | the self-last loop, and a queue that turns: putting an element back needs #mkCons at the end of a list, over 100 bits | loses |
| BC and SKI shuffling (codegolf 233116, 28758, 105991) | | a variable is 12 bits at any distance, so shuffling only pays where it removes a binder; a named B or C costs 24 to 32 bits before its first use | loses everywhere |
| **several arguments at once**, `(case (constr 0 a b c ..) f)` for `[f a b c ..]` | my own, from tuples as arguments (Prolog tip 108132) | bits: +16, 13, 10, 7, 4, 1 for 1 to 6 arguments; steps: +1, 0, -1, -2, -3, -4. Bits measured with uplc.py, steps counted by hand, not run. A step is worth 1.26 bits, so it pays from **6** arguments (level at 5) | the live programs apply at most 3 at once (`spine.py`), so nowhere |

Swap, shop, owner, time-lock, secret and counter: I built nothing on them. By reading, their loops already use every trick above that fits: self last, the hit as a bare builtin or unit, a failure for a missing branch, a pick for a condition. Nested loops where a-sig's idea applies exist only in the two-of-three.

## Sources
Read, the text and the code where there is some (Stack Exchange through its API; copies in `../dl/golf/`):
- Tips pages on codegolf.stackexchange.com: Binary Lambda Calculus 224871, lambda calculus and friends 233477 (one answer each, neither about writing terms), Underload 109652, Forth 68446, Lisp 79719, Common Lisp 89226, Racket and Scheme 77129, OCaml 37590, Clean 154046, Lean 236157, Curry 245961.
- Tips pages where I read the titles and only some answers: Haskell 19255 (58 answers), Jelly 70916, Prolog 67023, Factor 75610.
- Questions: 233116 (fork), 197337 (on), 28758 (biSp), 105991, 53250 (first part), 198840, 233464, 240326, 55231, 229602, 266083, 190325, 74888, 23888, and the BLC and Lazy K answers listed in `../dl/golf/se/ans-blc.json`; Stack Overflow 3076078.
- https://justine.lol/lambda/ (its program list), https://tromp.github.io/cl/Binary_lambda_calculus.html (in part), https://esolangs.org/wiki/Lazy_K and Binary_lambda_calculus (first part only).

## Not covered
- anarchy golf (golf.shinh.org): only its language table; solutions weren't read. code.golf: only its wiki pages for Haskell, Scheme, Forth and OCaml (language syntax, nothing for us); solutions there aren't public to us and weren't looked for. The API searches for Joy, Unlambda, Coq and SKI tips pages gave none.
- Downloaded and only searched for words like "shorter" and "trick": Unlambda (Madore and the wiki), Underload's wiki page, Oleg's lambda page, Marvin Borner's data structures.
- Coq proof-term golf: nothing found. Lean's tips are about tactics, not terms.
- batch.py, people.mjs and keep.sh on any file here: none is a candidate.

## What would have to change
a-sig has 3 bits free under 663 and must lose 230 of its run. Opening the keys once would do it, but the cheapest known way to keep them is 7 bits (the option, 112 saved) or 18 to 20 (the list).

**31 December, later:** the longer size.sh runs from a-sig, a-sig-o, a-sig-ob and a-cell were stopped in the queue before they ran, to free the shared slot. All four are still unsearched beyond the unfinished 45 s on a-sig.
