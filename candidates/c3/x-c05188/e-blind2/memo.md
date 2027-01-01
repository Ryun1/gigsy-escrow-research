# Escrow from scratch, blind (session c05188, e-blind2, 31 December 2026)

**No find.** Cheapest right program: `m3-ending-by-path.src`, 10,317.52, 1,487 bits (made after reading d6b). Cheapest written blind: `Z1.src`, 10,321.84, 1,484 bits. d6b is 10,182.00 at 1,460, the best 10,173.78 at 1,463.
**Blind, I arrived at the same family**: the same opener, the same search that always hits with `#headList`, the signature handing over the redeemers map, `closed` as the "no script" list. That's evidence the family is the natural one, not that it's the best.
Measured = check.sh (17,418 cases) and fractions/price.py. Counted = by hand, not built.

**What I read, and when.** Until A, B, B2, B3, C1, D, D2, E1, Z1, Z2, A2 and C4 were built: only the five files the task named and tools (check.sh, slot.sh, moves.sh, refill.sh, climb.py, auto.sh, polish.sh, cases.py, escrow_cases.py). Then ESCROW.md, e-pairs/memo.md, d6b.src, UNSAFE-d-single.src, 9ee18e's oneredeemer/memo.md (first 80 lines) and w-address-pick.src.

## Frames
| # | Outermost, what's shared | Searches in the text, what each hands back | One redeemer / tag | Bits, price |
|---|---|---|---|---|
| A | shared trunk, fields split last; payment inside the input test | one, called three times; a hit returns an argument: rest of the list, the map's empty rest, `poster == key` | the map's empty rest is the payment search's answer, so "found" and "one" are one value / tag in both payment tags | 1,513, 10,502.04 measured |
| B, B2, B3 | the same trunk; input, payment, key in a row | one, three times, always `#headList`: map, locked output, winner's key | pick at the locked output / winner's address / key | 1,488, 1,481, 1,488; B2 10,346.06 measured |
| D, D2 | payment inside the input test | as B; the input search gives the winner's key, the payment search opens the winner's address | pick at the value | 1,495, 1,488; 10,358.45, 10,358.90 measured |
| Z1, Z2 | as B and D2, last `case` wants index 1 | as B | an award returns the map's empty rest, a refund its own tag | both 1,484, 10,321.84 measured |
| C1, C4 | the input walk is a loop of its own | a keyed search twice, one loop | pick / Z's ending | 1,551, 1,554; 10,663.44, 10,683.22 measured |
| E1 | no opener, every record by hand | as B | as B | 1,725, 11,441.15 measured; run 1,849, the least |
| F1 | signature last, its hit is the final `unit` | one, three times, hit `unit` | `#nullList` on the map | Z1 + 64 counted |
| F2 | outputs drive: the redeemer compared with `Constr 0 [address of the output]` | as A | the comparison proves tag, one field and address | + 45 or more counted: choosing the path then costs 69 |
| F3 | opener that gives three fields at a time | as B | as B | + 75 counted |
| F4 | opener that returns the tag when there's no field, so the refund falls out of it | as B | the award's tag is lost | dead: no proof of tag 0 |
| F5 | the search returns the element | three | own `case` | + 73 counted |
| F6 | tag splits first, each path takes the fields itself | as B | as B | + 21 counted |

## Where the bits are (`jobtable.py`, every bit and step charged to one job; it adds up to the files)
Bits, then run on the award and the refund. The rows leave out the 24 bits of the header; the sums have them.
| Job | d6b | B2 | D2 | A | Z1 |
|---|---|---|---|---|---|
| opening records | 344, 955.8, 802.2 | 344, 1,040.0, 802.2 | 344, 947.9, 802.2 | 344, 955.8, 802.2 | 344, 955.8, 802.2 |
| the search itself | 193, 719.4, 236.6 | the same | the same | 194, 711.6, 236.6 | as d6b |
| signature | 69, 70.2, 70.2 | the same | the same | 69, **62.3, 62.3** | as d6b |
| winner isn't the poster | 79, 80.7, 0 | **51**, 129.0, 0 | **68**, 154.3, 0 | 102, 196.8, 0 | 89, 175.1, 0 |
| winner is a key | 25, 39.2, 0 | 36, 46.9, 0 | 36, 46.9, 0 | 36, 46.9, 0 | 36, 46.9, 0 |
| own input and value | 190, 264.4, 13.8 | the same | 192, 283.7, 13.8 | 199, 293.0, 13.8 | as d6b |
| payment | 251, 285.2, 6.9 | 255, 299.9, 6.9 | 251, 285.2, 6.9 | 251, 285.2, 6.9 | 255, 299.9, 6.9 |
| one redeemer | 26, 39.1, 31.3 | 76, 79.8, 13.8 | 68, 79.8, 13.8 | 51, 59.0, 20.8 | 41, 45.2, 38.2 |
| tag and fields | 98, 93.6, 79.8 | **87, 65.9**, 79.8 | **87, 65.9**, 79.8 | **87, 65.9**, 79.8 | **82, 65.9**, 79.8 |
| deadline and start | 141, 13.8, 156.6 | **140**, 13.8, 167.7 | the same | the same | the same |
| the half comparison's second value | 4, 87.5, 10.1 | **0** | **0** | **0** | **0** |
| last case | 16, 13.8, 13.8 | 16 | 16 | 16 | 21 |
| **Sum** | **1,460**, 2,662.6, 1,421.4 | **1,481**, 2,743.3, 1,404.9 | **1,488**, 2,681.0, 1,404.9 | **1,513**, 2,704.1, 1,403.9 | **1,484**, 2,670.4, 1,429.3 |
d6b runs its comparisons in the "second value" row, mine in "poster" and "deadline". Read those rows together.

- **B2, 21 more:** one redeemer +50, credential +11, payment +4; poster -28, tag -11, deadline -1, second value -4. The naming of the map (8) and the pick, with the opener call that replaces the key's own, all count as "one redeemer".
- **D2, 28 more:** one redeemer +42, credential +11, input +2; poster -11, tag -11, deadline -1, second value -4.
- **A, 53 more:** poster +23, one redeemer +25, credential +11, input +9, search +1; tag -11, deadline -1, second value -4.

**The whole gap is d6b's list.** `(case tag #tailList (\ _ dl))` proves the tag for 11 bits more than mine, gives the path its second value, and so pays for "one redeemer" (26 against 41 to 76) and lets the credential's tag sit in the payment (25 against 36).

## My cheaper cells: can they move to d6b?
| Cell | On d6b | |
|---|---|---|
| tag, -11 bits and -27.7 on an award (both payment tags are the redeemer's, a refund asks `(case t error ..)`) | **No: +15 bits, 1,475, 10,281.25**, `m1-tag-in-both.src` | measured. The credential then needs its own drop, and d6b's `case tag` can't go, because it also picks the list |
| tag, -16 (Z1's ending, each path returns its proof) | **No: +37 bits, 1,497**, `m2-ending.src`; +27, 1,487, with whole comparisons, `m3-ending-by-path.src` | measured. The half comparison and this ending don't fit together: a common last value is `(case tag zm tag)`, 43 bits |
| poster, -28 in B2 and -11 in D2 | not a saving: the key's opener is charged to "one redeemer" in B2, the payment search opens the address in D2 | the comparison with the poster's key named is 31 bits beside the winner's key everywhere |
| signature, -7.9 of run on both paths (A) | **No: 40 bits or more** | counted. The search must return an argument, and then the input and the payment lose their `#headList` (19 each) |
| second value -4, deadline -1 | the other side of the same choice | |
| search -7.8 and opening -7.9 on an award (A, D2) | nothing to move: a name in place of #headList, and one #headList charged elsewhere | |

**The pick at the winner's address:** B2's form is no cheaper. It's the same text as `w-address-pick.src`, `[o (case MAP (\ _ #chooseList)) w]`. B2 without it is 1,445 bits (`UNSAFE-B2-no-single.src`), so 36 bits, as on d-single (1,422 to 1,458). The run is 55.5 on both frames.

**Machine:** polish.sh on Z1 (label c05188-blind2-Z1): the 25 s size search stays at 10,321.84, and 111 of 111 parts of 8 to 60 bits have no cheaper replacement. Nothing else of mine was searched here; the coordinator searched A, B2 and D2.

## Two holes worth knowing
- **`kt` as the payment's own tag, with the redeemer's tag only in the datum slot** (`UNSAFE-a1-credential-tag-as-constant.src`, 2 wrong): `Constr 2 [winner, datum]` is paid if an output holds that datum. The redeemer's tag needs both payment tags or a proof of its own. d6b has one.
- **An opener that drops by the tag** (`UNSAFE-n1-datum-tag.src`, 3 wrong) refuses datums whose own tag isn't 0; ours.ak allows them.

## Not checked
verify.sh, the full check, batch budgets, the other purposes run one by one (the case set has 4,000 of them, all refused), and no blind attack. The counted frames F1 to F6 weren't built. onebit/model.py stops on programs with a `constr`; I used jobs.py and price.py for those.

## Files
build.py to build5.py write the frames, moves.py the step 4 programs, jobs.py and jobtable.py the table, wrong.py shows the wrong cases, q.sh prices.
