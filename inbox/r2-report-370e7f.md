# Round 2: report of session 370e7f, 28 to 29 December 2026

Result: 11,153 when we started, **11,038** now (`candidates/y0/mix/h/c11.src` = `r3-orch/snap5.src`, 191 bytes, 1,511 bits, 281.8 steps), kept in reserve.
The hub session reports its full test and the judge passed. On the way, y6's 11,124 was posted by the hub and holds the crown. Neither goal (under 11,000; 10,901) was reached.

## Where 11,038 came from
1. n4, the research agent's constant-keeping design (11,124).
2. Y1: `#chooseList extra rest X` checks two leftover lists at once, if nothing accepts X.
3. The join: a refund needs the validity range next anyway, so the range waits as X. 16 bits saved.

## The 13 experiments, all closed as refuted
| Entry | Idea | Best | Kept from it |
|---|---|---|---|
| Q53 Y1 | order of waiting arguments | 11,082 | step 2 above |
| Q54 Y2 | optimiser and crossover | 11,038 (tie) | c10 and e1 turn into each other, nothing between |
| Q55 Y3 | folds | 11,818 | |
| Q56 Y4 | failing builtins as checks | 11,213 | table of when each builtin fails |
| Q57 Y5 | learned helpers | 11,119 | finds `open` and `search` again to the bit |
| Q58 Y6 | one equality for several searches | 11,309 | r2, the 11,124 that was posted |
| Q59 Y7 | contract run backwards | 11,960 | |
| Q60 Y8 | synthesis of loop, opening, payment | 11,090 | least sizes, with unsettled ranges; two lack a control (see the correction) |
| Q61 Y9 | blind, one helper | 11,790 relaxed | shared descent; found the fast checker's constr fault |
| Q62 Y10 | blind, no function arguments | 11,596 relaxed | shared ending |
| Q67 Z1 | refund-centred, from principles | 11,284 | padding move |
| Q68 Z2 | search-centred, from principles | 11,478 | loop that eats a spare argument |
| Q70 Z3 | pipeline, from principles | 11,315 | inner hit returned as the outer result |

## Combinations tried after the reports
| Combination | Best | File |
|---|---|---|
| `#headList` named once in the c family | 11,077 | y0/mix/gen3.py |
| Z3's nested payment search, nil trick, chooseList ending | 11,468 | y0/mix/gen4.py |
| Z1's padding move on 17 programs, 100 variants | 11,038 (equal) | y0/mix/gen5.py |
| Z2's spare-argument loop for the outputs entry | 11,416 | y0/mix/gen6.py (c2 and c10 not built) |
| Winner's key compared as bytes | 11,179 | priced only |

## Reading
Inside this layout every method stops at 11,038: hand work, enumeration, annealing, crossover, helper learning, and five designers without our programs.
None of that is a proof. Unsettled: Y8's three size ranges, and edits deeper than three at a time.
A gain needs a layout that removes a whole part. The hub's list of parts and prices, and the W agents (Q73 to Q92), are the place to look next.

## Correction, 29 December 01:35 UTC
Session 24830 withdrew X8's "one kept part" and one-edit results, and calls its whole-region results (87 on 11,038, 110 on e1) and "no `[None]` up to 60 bits" unproven until a rerun: its tool failed to find the original in many searches.
So, on this page, no conclusion may rest on X8's region searches. The evidence left for "this layout looks finished" is Y1, Y2, Y5, Y8 and the designers, and it is weaker than it read:
- Y8's tool rebuilds today's version from a blank for the loop, the award ending, the lock's test, the value step, the outputs call and the winner's key. Those results stand within their grammars.
- It hasn't been shown to rebuild today's key plus poster comparison (152 bits) or the address part (140 by hand). "None to 148" and "none to 122" are untested claims until it does. A control run for the first is in `candidates/y0/mix/control-F152.txt`.
- Y1's router and Y5's helper search both arrive at the known best designs by themselves.
- Open again: single regions of 11,038 and e1, small edits to the two helpers with their uses refitted, and a cheaper `[None]`.

## The W pieces combined, 29 December
`candidates/y0/mix/gen7.py` prices all 96 mixes of: loop (shared test loop; keyed loop with the inputs in place, W6; inputs in place, W9), opener (any tag; drops tag-many fields, W7),
`two = \k [open [open k]]` (W4), tail (constant; nil and the bound's closure), winner's key (two ways), and argument order. It reproduces c10, c11 and e1 at their known prices, which is its control.
| Change against c11 (11,038, 1,511 bits, 281.8 steps) | Best | Bits | Steps |
|---|---|---|---|
| `two` | 11,145 | +8 | +9 |
| keyed loop, inputs in place | 11,523 | +91 | -6 |
| inputs in place only | 11,565 | +104 | -7 |
| opener that drops fields | 11,579 | +102 | -13 |
| dropping opener and keyed loop | 12,029 | +191 | -19 |
24 of the 96, all with the constant tail, were run in the fast check: 0 wrong. The others are priced only (among them every mix of inputs in place alone with the dropping opener).
Reading: each piece buys steps at 8 to 15 bits a step; a step is worth about 1.25 bits. The costs add up when pieces are joined, they don't cancel.
Not in the generator: W8's `lessThanInteger datumTag scriptTag`. It needs both slots opened, about 54 bits by W8's own count, and only 16 are free.

## Planted tests of Y2's optimiser, 29 December
Five exact programs, each longer than a version we know (`candidates/y0/mix/plant/`). Beam (`superopt.b6`): 170 s, one thread, 0.3 to 3.8 million tries. Walk (`superopt.p search`, Y2's own settings): 240 s, one thread, 1.3 to 4.0 million proposals. Y2's real beam runs had about 14 million a seed.
| Plant | Known form | Beam | Walk |
|---|---|---|---|
| p1, one eta step | c10 | found | not run |
| p2, two small changes | c10 | half | found |
| p3, range named instead of waiting | c10 | no | no |
| p4, v1-c10-inside (value step 8 bits longer) | c10 | no | no |
| p5, y6/s1 (without the nil trick) | e1 | no | no |
So Y2's empty result covers small local changes. It says little about joint changes such as a value put to wait or a check moved to another sink, which is what gave 11,038 and e1. The runs were short, so a longer one might find more.

## kenerik's helper (11,206, public), 29 December
`first = open (\ a _ a)`, named, for the winner's credential and the refund's start (`candidates/y0/mix/gen8.py`, all 0 wrong in the fast check). Best with the named helper: c11 11,165 (+8 bits, +13 steps), c10 11,173, e1 11,261. Unnamed for the credential alone: same bits, +10 steps: 11,100, 11,108, 11,153. It doesn't pay in any of the three.

## The programs between, 29 December
`candidates/y0/mix/path/`, all 0 wrong in the fast check. The way to both best designs goes uphill, which is why searches made of small steps miss them.
| Path to c11 | Price | Bits | Path s1 to e1 (rebuilt afterwards) | Price | Bits |
|---|---|---|---|---|---|
| n4 | 11,124 | 1,527 | s1 | 11,133 | 1,481 |
| leftovers to chooseList, `(\ _ error)` last (Y1) | 11,135 | 1,525 | map opened outside, chooseList, nil | 11,246 | 1,503 |
| the range waits instead of `(\ _ error)` | 11,091 | 1,513 | the bound waits instead | 11,158 | 1,487 |
| equalsData's arguments swapped | 11,047 | 1,509 | kt | 11,091 | 1,472 |
| kt, `case tag` | 11,038 | 1,511 | | | |
X8's real route to e1 went through X6's unsafe z2 (11,022, 1,469 bits), not through s1.
Correction from 82134: the 115 uphill limit I suggested is in true price. On smooth price (bits x 5.5 plus running cost) s1 to the next program is +145.5, because s1 has 7 spare bits and the next has 1. Use at least 170.
The last step to c11 is about 2 dearer on smooth price and wins only through spare bits, so rank on smooth but keep the best true price visited.

## Y8's control for the key and poster comparison, 29 December
`syn6 F 152`: complete in 794.5 s, 516 million nodes, exactly one term at 152 bits or less, and it's today's (c10's form). So the tool can rebuild it, "none to 148" now has its control, and 149 to 151 is closed too.
Limits: this one part, in the tool's grammar, against its test data, for programs built like c10. It says nothing about the kt form, where the tag moves into the payment.
Still without a control: the address part ("none to 122", 140 by hand).

## ramosn 11,116 and angerman 11,119 (public), 29 December
Same price, bits, steps, mem and cpu as two programs of ours: ramosn = `candidates/y0/mix/g/v6.src`; angerman = s1 with `#headList` named once (`candidates/y0/mix/hd/s1-hd.src`). Both 0 wrong of 24,161 on the kit engine.
| Part | c10 / c11 | e1 |
|---|---|---|
| `#tailList` eats the redeemers map | v6, 11,116: extra then needs its own check, 16 bits more than c11 | s1, 11,133 (s2 11,124): extra is proven by NoDatum |
| `#headList` named once (`gen9.py`) | 11,077 at best (+3 bits and -2 steps against its own plain form) | 11,121 (+8 bits, -2 steps) |
| `case fields` picks the branch | c10 has it; c11's `case tag` is what lets kt pay | already in e1 |
| `#dropList` ends the credential check | c10 has it; c11 uses kt | 11,158 (kt is 15 bits shorter) |
