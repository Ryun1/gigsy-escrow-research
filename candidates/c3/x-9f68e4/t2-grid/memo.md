# T2: two-of-three as a walk over a grid (session 9f68e4, 31 December 2026)

**No find.** Nothing exact under 5,086.73, so nothing went to keep.sh. Best exact walk here: `r1.src`, 5,110.87 (718 bits), 24.2 over. It is the same program as `t1-class/h/v2-b.src`, reached separately.

The idea that paid: begin the inner walk **once**, as a value that waits for the outer element, and leave the rest of the outer list on the stack. Bits and price are measured with `p.py`; every file has 0 wrong of 10,003 (`moves.sh --check`).
"Cosigner" is the mem for one more unrelated signer standing after the first match. The limit is between 6,495 (98.4% of the budget) and 6,795 (102.7%).

Sizes: 687 bits is 88 bytes (3,872), then 695, 703, 711, 719. To win: run cost under 1,170 at 695 bits, 1,126 at 703, 1,082 at 711, 1,038 at 719.

## Built
| File | Price | Bits | Steps | Run | Cosigner | Walk | The part to blame |
|---|---|---|---|---|---|---|---|
| **r1** | **5,110.87** | 718 | 136 | 1,062.9 | 6,395, clean | signers outside, keys' walk begun once (g), signer handed on last, g waits on the stack | handing g on: 32 bits in main, 58 for the end, 20 for a hit |
| r4 | 5,090.10 | 716 | 133 | 1,042.1 | 6,795, FAILS 102.7% | the end begins again on the named keys' list (= e716) | beginning again: 4 steps a cosigner |
| po | 5,045.18 | 705 | 134 | 1,041.2 | 7,991, FAILS 120% | one function p begins the walk, for start and end; only the option is kept, by `case` | keys dug out of the option each time |
| pod | 5,045.60 | 675 | 118 | 1,217.6 | FAILS 112% of cpu | po with #equalsData | three comparisons a cosigner |
| UNSAFE-p-sig | 5,002.10 | 698 | 133 | 1,042.1 | 9,291, FAILS 140% | p, nothing kept (= tom's, 5 bits less) | the same |
| pl, pd | 5,110.87, 5,155.67 | 718, 720 | 136 | 1,063 | FAIL 107%, 111% | p, the list named / its closed cell kept | naming costs 20 bits |
| r4d, r1d, pld, pdd | 5,090.52 to 5,156.09 | 686 to 690 | 117 to 120 | 1,218 to 1,240 | FAIL 103 to 107% of cpu | the same on Data | r1d is nearest: 103.15% |
| UNSAFE-N-sig, -l | 5,250.61, 5,221.65 | 692, 712 | 169, 152 | 1,335, 1,174 | FAIL 140%, 107% | the walk hands itself on last, so the end is the outer step N itself | N isn't a value: it begins again for each hit |
| c1 | 5,221.65 | 714 | 152 | 1,173.6 | 7,095, FAILS 107% | hit and end are one value `(\ _ [(case m z) z])`: the end eats the walk, a hit eats a waiting unit | made anew for every signer |
| b1 | 5,323.49 | 734 | 154 | 1,187.5 | 6,395, clean | r1, outer step named | the name costs more than it saves |
| q1, q2, q3 | 5,503.04, 5,514.58, 5,818.27 | 789, 789, 862 | 136, 138, 124 | 1,059, 1,071, 978 | not known | after a hit the next signer meets the keys after the matched one first, then all | the hit is about 90 bits; saves at most 85 |
| n1, n4, p-key | 5,169.17, 5,166.87, 5,169.35 | 716, 716, 698 | 144, 144, 154 | 1,121, 1,119, 1,209 | 2,065, clean | keys outside, in the forms of r1, r4, p | 4.33 comparisons, and the end of a list is reached in scored runs |
| N-key, -s, -l | 5,351.09, 5,231.84, 5,312.26 | 692, 699, 712 | 183, 166, 165 | 1,435, 1,272, 1,264 | see below | N, keys outside | as N-sig |
| n1d, n2, n2d, n3, n3d, n5, n6 | 5,156.89 to 5,330.14 | 686 to 736 | 126 to 146 | | not run | variants of n1 | n3 falls to 5,145.78 with moves.sh |

n5 is n1 with the walk handing itself on last, n2 has the walk built beforehand, n3 begins it again at the end.

## By hand only (bits against r1 unless said)
- One branch for hit and miss (`case` on unit): the miss needs a second branch for the end of the list, which a unit can't have. With hits that walk on, all three keys are always looked at: 63 over k5.
- Counting by stack depth, a hit eats one g: `(case m z)` fails when the last signer is the second match; `(case m z unit)` repairs it, +13.
- The second hit ending in unit without the wrapper: a continuation on the stack about +40, a bool as state about +43. `#chooseList` on the leftover list instead of the wrapper: 47 bits against 18.
- `#mkCons` as the end gives the list back with the missed signer on it: goes round for ever.
- The signer's bytes taken out once: +20, 4 steps less a comparison, 7 more a signer.
- The walk opening its list inside, `(\ h l y (case l ..))`: +14. The whole signers' cell handed on: +35.
- One knot for both loops, self handed on with signer and rest: +14 or more.

## Not checked
- q1 to q3: batch3.py printed only its first order and stopped; I didn't read the error (output was filtered). Likely its straight-line test, as the first cosigner costs more than the next. Their batch safety is unknown.
- people.mjs (1,860 cases, 0 wrong) ran on r1, q1, q2, q3, n1, n4 and p-key only. N-key and N-key-l were clean in batch.py's two orders, not run in batch3.py's three; N-key-s had neither.
- moves.sh: 80 s on n1, n3 and n4, 100 s on r4 and r1. In r4 it found only programs that dig the keys out for every signer.
- The hand counts weren't built. No proof that 718 is the least for this walk.

## What would have to change
7 bits off r1 at up to 2.8 steps more, with at most about 1 step more a cosigner. Or about 2 steps a cosigner and half a scored step off r4, which has 2 bits free. Or r1d with 8 steps fewer a cosigner and 9 bits less.

Files: `gen.py`, `add.py` to `add7.py` write the programs (r1d and r4d were made from r1 and r4 with sed), `p.py` prices, `t.sh NAME` adds batch3.py, `b.py` counts the bits of a piece. Logs in `log/`; `ref/` holds copies of others' programs, for comparison only.
