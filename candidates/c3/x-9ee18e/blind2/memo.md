# blind2: two-of-three from nothing, fewest steps first (31 December 2026)

**Verdict.** No find. Best is `f4.src`, 5,000.38 at 703 bits: equal to the live price, not under it. `f1.src` (668 bits on Data) prices 5,002.52, also equal to the live Data figure in the brief.
I have not read either live file, so I don't know whether the programs are the same; bits and price are.

Not read: other candidates' files, skills, inbox, docs, state, memory folder. My session context did show the one-line memory index and git status; neither describes a program. I also read lab/uplc.py past line 80 and the first 75 lines of lab/c3/cases.py (evaluator and case loader, no designs).

## Measured (check.sh; run and steps from prof.py on the three scored transactions; 0 of 10,003 wrong unless said)
| File | Price | Bits | Run | Steps | Principle | Part to blame |
|---|---|---|---|---|---|---|
| f4 | 5,000.38 | 703 | 1,040.4 | 135 | f3, context opened with a lambda pair instead of #dropList | nothing spare: 703 is a full size |
| f3 | 5,002.10 | 698 | 1,042.1 | 134 | f1 on bytes | 5 bits wasted by rounding |
| f1 | 5,002.52 | 668 | 1,218.5 | 118 | first key cell built once and used for both signers; key list written once inside `k`, rebuilt only for an outsider | 3 bits wasted by rounding |
| f2 | 5,044.79 | 673 | 1,216.8 | 119 | f1 with f4's opening | rounding |
| e1 | 5,090.52 | 686 | 1,218.5 | 118 | f1 before `k`: keys bound, `case K [M M]` written twice | 18 bits in the outsider branch |
| e2, e3 | 5,155.29 | 688 | 1,239.3 | 121 | outsider branch gets the visitor by a second self-application / from the stack | 20 bits, 3 steps |
| d1 | 5,159.75 | 680 | 1,287.8 | 128 | signers outside, keys inside, a hit returns the rest of the signers, done twice | loop over keys rebuilt per signer |
| k1b / k1d | 5,169.35 / 5,184.47 | 698 / 668 | 1,209 / 1,400 | 155 / 138 | f with the roles swapped (keys outside) | 4.33 comparisons, and the slow branch is taken by scored transactions |
| t1 | 5,242.83 | 684 | 1,370.8 | 140 | what to do on a hit is a parameter; no `(\ _ unit)` | two fixpoints built |
| d2 | 5,271.99 | 680 | 1,400.0 | 140 | d1 with the roles swapped | 4.33 comparisons |
| d3 | 5,286.04 | 742 | 1,106.1 | 101 | no loop over keys, three variables | 62 bits more than d1 |
| s1d / s1b | 5,330.04 / 5,637.62 | 746 / 836 | 1,106 / 930 | 101 / 117 | as d3, cell made once | three written comparisons; s1b is the least run I reached |
| m1d / m1b | 5,530.20 / 5,588.58 | 765 / 795 | 1,218 / 1,101 | 132 / 143 | merge: after a hit, try the next signer on the keys after the hit, then on all keys | 97 bits to carry the count and the retry |
| UNSAFE-r1 | (5,266) | 688 | 1,350.1 | 137 | count folded from the right | refuses 1,255 right ones: three signers make it `case` a unit with two branches |

Regenerate with gen.py, gen2.py, gen3.py.

## Least work (counted by hand)
- Alice, bob and carol are in hash order in the datum, so a merge needs 2, 3, 3 comparisons (2.67). Any one fixed key order needs 4 for signers outside, 4.33 for keys outside.
- The miss a merge saves is worth about 170 on Data, 147 on bytes, so 1.33 misses are worth about 36 to 41 bits. The cheapest complete merge I found costs 97.
- Opening the context: 321 bits and 48 steps in every design. Five other ways (named openers, path numbers, one opener folded over the path) counted 340 to 353.

## Where f1's 668 bits go
Version 24, opening 321, outsiders about 75 (branch 54, plus `k` in place of a plain binding, 20 bits and 3 steps), count to two 62, the rest the key cell.

## What would win
- From f3: 3 bits off anywhere, for at most 41 of run (5 steps); or 5 more bits for 2.1 less run.
- From f1: 5 bits off for at most 41 of run; or 3 more bits for 2.5 less run.
- The outsider branch `(\ _ r (case r [k M]))` is never run by scored transactions, so 3 bits off it in f3 wins with no change in run. That is the open part I would give a search: signer p, rest r on the stack, M, x, t, k in scope; it must return what is left of r after its first signer who holds a key.

## New against the memos
Not checked: a blind designer may not read them.

## Not checked
verify.sh, the judge, the full check, and how many signers fit in the budget. No machine search was run. The "what would win" figures are arithmetic from the brief's table, not built.
