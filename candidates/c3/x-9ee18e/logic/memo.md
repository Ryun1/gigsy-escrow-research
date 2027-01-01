# Other statements of "two of three" (session 9ee18e, KEY logic, 31 December 2026)

**No find.** Seven right designs built, none under 5,300; the live ones are 5,000.38 and 5,002.52.
Two new ones have about as little logic as the live program (323 and 339 bits against 323), but they run 460 to 620 dearer: one makes more comparisons, both dig a list out again.

Prices, bits, steps and run are measured (`../../x-398a15/two5/p.py`), with 0 wrong of 10,003 unless marked UNSAFE. "Count" means by hand, never run. No searches, no people.mjs, no batch checks: nothing is a candidate.
`gen.py` writes every program, `parts.py` splits the bits. `-d` compares Data; without it, bytes. Signers = the transaction's list; keys = the datum's.

## Where the bits are
All `-d` programs share: opening 90, keys 147, signers 108. That's 345; the rest is logic. g668-5002: 668 = 345 + 323, run 1,218.5, 117 steps, 4 comparisons.
Room in the 663-bit size: 318 bits of logic at a run of 1,260.

## Built
c = comparisons in an average scored run (by hand).
| File | Price | Bits | Logic (-d) | Steps | Run | c | Statement | The part to blame |
|---|---|---|---|---|---|---|---|---|
| in3-d | 5,308.51 | 743 | 398 | 104 | 1,128.5 | 4 | "one of these three" written out on a half-applied test; a walk that returns the rest and simply fails at the end, run twice | three keys opened by name, the hit written three times. 13 steps fewer than live, 75 bits more |
| back-r-k, -k-d | 5,385.07, 5,385.48 | 737, 707 | 362 | 154, 138 | 1,205, 1,382 | 4 | hits counted on the way back (below), keys' list named | the name, 20 bits |
| back-r, -d | 5,414.03, 5,414.45 | 717, 687 | 342 | 171, 155 | 1,366, 1,543 | 4 | the same, unnamed | keys dug out for every signer |
| miss-tail-l, -l-d | 5,459.69, 5,548.21 | 718, 688 | 343 | 184, 164 | 1,412, 1,632 | 5 | at most one key missing, on the way back, signers' list named | five comparisons |
| one-walk-k-d | 5,520.23 | 704 | 359 | 160 | 1,516 | 4 | one-walk, keys' list named | |
| **one-walk-d** | 5,549.20 | 684 | **339** | 177 | 1,677 | 4 | ONE walk for both lists (below) | 60 steps more: keys dug out for each signer, the test asked through a function |
| **miss-tail**, -d | 5,580.83, 5,625.35 | 698, 668 | **323** | 207, 187 | 1,621, 1,841 | 5 | miss-tail-l, unnamed | five comparisons, signers dug out three times |
| miss-back-s, -s-d | 5,616.56, 5,661.08 | 756, 726 | 381 | 176, 156 | 1,349, 1,569 | 5 | the same, state unit, then a function; a second miss is a `case` on a function and fails | the step to the next key is written twice |
| miss-back, -d | 5,737.71, 5,782.23 | 736, 706 | 361 | 199, 179 | 1,558, 1,778 | 5 | the same, signers unnamed | |
| one-fold-d | 6,662.26 | 713 | 368 | 287 | 2,614 | 6 | one fold for both lists, inner answer = what is done to the count | no early stop, and the fold carries two arguments |
| turn2-d | 6,922.17 | 928 | 583 | 181 | 1,686 | 4.33 | keys as arguments that turn at the signers' end; a hit puts (b, c, b); an invalid transaction runs for ever. Two keys wait on the stack | opening three keys, handing them on, and the count still needs two values |
| turn, -d | 7,135.98, 7,195.10 | 990, 960 | 615 | 212, 195 | 1,592, 1,783 | 4.33 | all three named | |
| UNSAFE-back (-o, -k; -d) | 5,294.61 to 5,429.49 | 672 to 748 | 327 at best | 130 to 169 | | 4 | way back: true (no hit), false (one), unit (two) | **refuses 1,255**: a third signed key is a `case` with two branches on unit, which fails |

## What's new
1. **A count in a list that's already in hand.** The context's rest `r` = [redeemer, purpose] has exactly two elements. Going back up the recursion a hit is `[#dropList 1]`, which does nothing on []; [] at the end means two or more, and `(case X error unit)` checks it. For misses it's `#tailList` alone, 15 bits: a third miss fails by itself, and `(case X (\ _ _ unit))` wants one element left. No numbers, bools or second start.
   The inner search answers with a function, `(\ v v)` or `#tailList`, applied to the outer recursion's answer, so the outer step is written once.
2. **One walk for both lists** (`one-walk-d`), `W = \ p u ..`: p is asked of an element, u gets the rest after a hit, the end is `false`. Inner: `[W [#equalsData y] (\ _ true)]`. Outer: `(case S [o (\ r (case r [o (\ _ unit)]))])`, o = W on "y is in the keys".
   A result that isn't unit is a refusal, so the end's `false` needs no check and the wrapper goes. 684 bits. The nearest before, "any" in x-f4d10f/blind-two, was 725 before trimming (I didn't check which comparison it used, so the 41 isn't a clean difference).
3. **Why states on the way back can't end in unit cheaply** (by reasoning): three may have signed, so the hit's function must leave unit as it is. `case` on unit allows one branch only, and one branch then makes everything unit. So a count on the way back needs a final test, 21 bits or more.

## Not built
| Statement | Known or counted | What kills it |
|---|---|---|
| every pair of keys has a signer | built before: x-398a15/two/cnf-d, 798 bits, 6,171.84 | logic of 453, 130 over live. One hit serves two pairs only, so it takes three searches |
| the same with pairs that turn, count | logic about 450 | two tests 100, a miss that hands on three keys 94, two hits 136 |
| the pairs by one walk over the keys | count | three loops inside each other, and still two tests |
| two of the three proofs share a search: a ? (b or c) : (b and c) | x-398a15/two/maj-rest-d, 738; x-13b178/cape/andor-d, 800 | the two halves differ, so both are written out |
| spare on the stack, the second miss finds none | two-of-three/w2-0d26ba/d2 and w3-0d26ba/d6 (692 bits, 5,389), cape's miss-in | five comparisons |
| a number as the branch, a sum | cape's count-in-d, 725 bits, 5 comparisons | numbers are 18 bits each |
| signers' first or last treated differently | by reasoning only | the datum's order is free, so neither end says anything about a key |
| keys left over as a set, three comparisons instead of four | x-398a15/two5/shrink, 822; as functions, count: one cell 154, building about 90, the signers' walk about 90 | rebuilding the set on every miss |

**Turning isn't worth having here** (by reasoning). Its point is that nobody counts twice although both lists begin again for ever. But walking one list once and beginning the other again gives that for nothing: a hit hands on the rest. Endless walks pay only for a statement made of independent proofs, which is the pairs, 130 bits over.

## Crosses
- Way back + one outer step (back-o) + list count = back-r. It keeps 4 comparisons but lies 19 bits and 324 run over g668.
- One walk + list count = one-fold-d: worse than either, as a fold can't stop early.
- Written-out keys + list count, count only: worse than in3-d, as its three hits each grow.
- in3 on bytes, keys taken out of Data once, count: about 803 bits at a run near 865, 5,397.

## What it would take
| Program | To win |
|---|---|
| in3-d | 56 bits less and 0.5 less to run (687 allows 1,128). Open parts: the opening of three keys (66 bits) and the three hits |
| one-walk-d | 21 bits and 417 of run. Digging the keys out once saves 161 for 20 bits (one-walk-k-d), so no |
| back-r-d | 24 bits and 283 of run |
| miss-tail-d | 5 bits and 581 of run |
None is near enough for a machine search. If one is run anyway: in3-d with everything after the three names open.

## Not checked
- 0 wrong of 10,003 isn't proof. people.mjs, batch.py and any.sh weren't run on anything here.
- That the 1,255 of UNSAFE-back are exactly the three-signed cases is by reasoning; back-r, which counts differently, has 0 wrong.
- Hand counts in "Not built" may be 10 or 20 bits out. No polishing with moves.sh, so each built figure is an upper bound for its layout.
