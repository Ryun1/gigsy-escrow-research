# H19 and H20 on the escrow (agent escrow, session 398a15, 30 December 2026)

## Verdicts
- **H19 (early-w, one bit less): no**, for every combination of the known parts and for every glue between them that my planner's moves can write. No find.
- **H20 (a1 needs 2 bits, m5 needs 5): no**, same evidence. The nearest is a1 with `(\ _ #headList)` named: 1,480 bits, 10,339.56, one bit over a byte, and 7.0 too dear even without that bit.
- **A third family: none found.** Not ruled out: see the last sections.
- Nothing here is cheaper than 10,288.569, so neither verify.sh nor keep.sh was run on anything.
Best near miss: skelA (early-w with the winner from the fields), 1,471 bits, 10,300.553, 12.0 too dear.

## What a win needs
The best has no usable bit left. By size, the run cost a program may have and still beat it:
| Bits, padding included | Run cost allowed | Nearest exact program |
|---|---|---|
| 1,463 | 2,148.5 | none |
| 1,471 | 2,104.5 | best-10289 itself (2,104.6), skelA (2,116.5) |
| 1,479 | 2,060.5 | early-w with 7 bits spare (2,081.9), m5s |

## early-w and best-10289 by part
Measured with prof.py; bits are exact, run in lovelace averaged over the award and the refund.
| Part | Paths | early-w bits, run | best-10289 bits, run |
|---|---|---|---|
| S | both | 185, 464 | 185, 464 |
| O | both | 79, 630 | 79, 667 |
| redeemers map with the poster's signature | both | 76, 74 | 76, 74 |
| `[#dropList 6 tx]` | both | 53, 51 | 53, 51 |
| own value | award | 143 + 35, 105 + 20 | the same |
| last two payment fields | award | 78, 40 | 100, 12 (2 bits are padding) |
| outputs | award | 37, 21 | 37, 21 |
| winner's credential, with its tag | award | 67 + 4, 42 | 27 + 4, 16, and two shared openings |
| refund's own code | refund | 138, 75 | 92, 50 |
| choosing the path | both | 19 | 19 + 43 |
| ending | both | 21 + 19 + 16 | 21 + 19 |

What every exact program has to prove beyond the searches: the credential's tag is 0 (K), the redeemer's tag is right (T), nothing after the winner (ex), one redeemer (tail), no field in a refund's redeemer (fs). There are two free places in the payment (its constructor, and the datum slot's constructor with its fields) and one ending. The layouts differ only in who goes where:
| | Payment's constructor | Datum slot | Ending | Left over |
|---|---|---|---|---|
| early-w | K | T, [] | `#chooseList`: ex, tail | nothing |
| a1 | T | T, ex | `#tailList` | K by `#dropList`, 15 bits |
| m5 | K | T, ex | `#tailList` | T by its own `case`, 18 bits |
| m1 (best) | K | constant | `#chooseList`: ex, tail, fs | T by two `case`s, one of which joins the two openings |

## H19 and H20: every combination of known parts
`combos.py`: 26,088 programs, 10,449 of at most 1,500 bits, all priced and tested; 1,509 are right (0 wrong of 14,046). Parts exchanged: redeemer opened first, before or inside; path chosen by fields or tag; winner named, opened by O or taken from the fields; K by slot or `#dropList`; who fills the two slots; two endings; four things pushed as the refused value; four ways to reach the start; two return values; own value and deadline in two forms; `(\ _ #headList)` named or not; m1 with constant or built tail.
Least run cost at each size (only these sizes exist under 1,485):
| Bits | Run | Over the limit by | Layout |
|---|---|---|---|
| 1,470 and less | - | - | none right |
| 1,471 | 2,104.57 | 0 | m1, the best |
| 1,472 to 1,479 | 2,081.48 | 21.0 | early-w, 7 bits spent for 0.46 |
| 1,480 | 2,067.56 | 51.0 | a1, `(\ _ #headList)` named |
| 1,481 | 2,046.79 | 30.2 | a1 |
| 1,483 | 2,063.23 | 46.7 | m5s |
| 1,484 | 2,042.46 | 25.9 | m5 |

What one exchange costs (`swaps.py`), so which pairs could make the odd bit:
| Exchange | Bits | Run |
|---|---|---|
| winner from the fields, not named | -1 | +34.62 |
| `(\ _ #headList)` named, 4 uses (a1, m5) | -1 | +20.77 |
| the same, 3 uses (early-w); 2 uses (m1) | +6; +12 | +20.77 |
| winner opened by O | 0 | +30.70 |
| redeemer's place | 0 | 0 |
| value taken out inside the hit; deadline by `case` | +7 each | -0.46 |
| K by `#dropList` (early-w to a1) | +9 | -35.14 |
| T by its own `case` (early-w to m5) | +12 | -39.47 |
| refund opens the bound itself (early-w) | +20 | -20.31 |
| m1's joined openings (early-w to m1, padding in) | -1 | +22.64 |
| built tail for m1's constant | +18 | +54.08 |
early-w needs -1 bit for at most 22.6, or -21.4 of run for at most 7 bits. a1 needs -2 bits for at most 13.7, m5 -5 for at most 18. The only exchanges that lose bits lose 1 and cost 20.8 (a1 and m5 only), 34.6, or 22.6, and the last is the best itself. early-w has three uses of `(\ _ #headList)`: a fourth that cost no bit would give 1,471 bits at about 2,102.7, two lovelace under the best. I found none: the cheapest place for one costs 5 bits (the purpose as `(case cr ..)`).

## A machine check: the whole glue as a planning problem
`glue.py` keeps S, O and the big parts (own value, payment, comparisons, the signature with the map) as text with holes and searches everything between them: every order of opening, what's named and what waits, both ways to choose the path, joined openings and joined comparisons, all slots, every ending. It has exact bits and run, a lower bound for what's still to do, and lists every plan within a set distance of the least.
| Run | Plans within 30 lovelace of the least | Tested right | Different prices |
|---|---|---|---|
| S and O, from the datum on (`glue.py`, `glue-1/`) | 338 | 338 | 7: early-w (the least), a1, m1, m5, skelA, a1 with the map's tail named (10,321.84), m1 with 6 bits more padding |
| The same, and the last case in five other places, where what the records leave behind is still on the stack as a refused value (`glue4-inline/`) | 2,021 | 2,021 | the same 7 |
| `(\ _ #headList)` named as well, all six places (`glue4-snd/`) | 3,204 | 3,204 | 9 bits-and-price pairs, least 10,330.70 at 1,478 |
| `first = (\ z (case [#unConstrData z] (\ _ #headList)))` named, with and without the one above, all six places | none | - | the least is over 30 away; `first1.src`, the best of the first kind, is right at 10,448.33, 1,497 bits |
The model was 21.7 a use too kind to the named `(\ _ #headList)` while the third row ran, so that list is longer than it had to be, never shorter; prices are the tester's. Corrected before the fourth row, where `first1.src` comes out at 139.6 over early-w by the model and 143.9 when priced.
Control: the first run returns all five known layouts, with nothing cheaper. That's a control of the search, not of the moves: I wrote the moves knowing those layouts. It did catch a fault: an earlier version cut early-w off by a wrong lower bound, and its results were thrown away. A program that beats the best must be within 17 of early-w's smooth cost (5.5 a bit + run), so within these moves there's no better one.
The model isn't exact on padding: it counts the constant's about 11 too dear, which is why the lists go to 30 and not to 17.

## The end of the shared search (the counter's u0 trick), 30 December
u0 gains because its third walk had to prove "and no other", which needs the end of the list. The escrow's three searches all ask "is there one", so a hit can stop. The things that must be absent are four: the winner's key isn't the poster's, no field after the winner, no second redeemer, no field in a refund's redeemer.
"Right" in this memo means 0 wrong of the 14,046 cases of `moves.sh --check`, which isn't proof of exactness.
All right on the 14,046 cases of --check, no verify.sh (none is near the best).
| File | Price | Bits | Idea | Why it lost |
|---|---|---|---|---|
| end/e1.src | 10,483.44 | 1,476 | Found told from not found by type. An own-input hit returns the list [our output] in place of `constr 1`: `case` then takes the miss branch, but with our output on the stack, and the walk goes on. The end is `(\ o _ o)`. In the other two walks nothing waits there, so the end hands back a function or a list and the next builtin refuses it | `constr 1` is 14 bits, the end 21: 7 more. Walking past our input costs 151 on average, for one more input |
| end/e2.src | 10,527.44 | 1,483 | e1, and the end takes the value out, so `[O (\ _ #headList) ..]` round the search goes | 7 bits more than e1 |
| end/e3.src | 10,727.79 | 1,542 | "The poster isn't the winner" as a search that finds nothing: S over the winner's key list, whose end is `#tailList` and counts the redeemers | the search wants a list as Data: making one costs 62 bits, the comparison it replaces is 37 |
Answers. (1) The type trick works here and stays exact, but the only thing it replaces is `constr 1` (14 bits), and an end that accepts costs 21. (2) A walk to the end costs an award about 300 an extra element (e1), 150 in the average, which is 27 bits: nothing now done elsewhere is that dear. The signers can't be walked to the end at all, since a refund does that search too. (3) The two empty-list proofs share one `#chooseList` (19 bits); the map isn't a list, so the search can't read it.

Note on `sieve/`: it is lab/c3/moves with one option added (`--sieve`: price a list of programs, stop each at its first wrong answer). It only prices and tests programs written by combos.py and glue.py. It never makes candidates, so the gap in `ekt` of its gen.rs doesn't touch anything here, and nothing was rerun for it.

## A third family?
**What each proof costs** (`relax.py`, `relax.log`: the planner's least cost when something needn't be proved, all of these UNSAFE and only counted, smooth cost against early-w's; the best is 17 above early-w):
| Not proved | Least | Bits |
|---|---|---|
| the credential's tag | 0 | 1,472 |
| the redeemer's tag | -79.4 | 1,466 |
| nothing after the winner | -79.4 | 1,466 |
| one redeemer | -10.3 | 1,478 |
| no field in a refund's redeemer | 0 | 1,472 |
| nothing after the winner, and one redeemer | -99.8 | 1,463 |
| all five | -99.8 | 1,463 |
| both tags | not finished: saves 101 at most | |
So K and fs are already free, and all five proofs together cost 100. Leaving out T or ex saves the same 79: either one is free by itself, and proving both is what costs. That 79 is the only soft spot I found in the glue.

**Other whole designs, counted by hand only (not built), against the best:**
| Idea | Bits |
|---|---|
| m1, the validity range opened for both paths and one shared opening | +26 |
| path chosen by the credential's tag | +19, and T is still unproved |
| path chosen by the redeemer's leftovers | +43 |
| a helper that opens a list instead of a record | +16 |
| a helper for "first field of" | +54; the planner agrees it's far off (built: `first1.src`) |
| O by `#dropList`: 5 bits less, proves K and T by itself | +28 for our own reference and +16 for the bound, whose tags are 1 |
| O with `#sndPair` | -3, but 12 a call, about +100 of run |

**Closing the cheap wrong ones by hand.** The 1,466-bit program at 10,219.54 (T, ex as the datum slot; it lets through tag 1 with a hash and tag 2 with a datum) has room for 5 bits and 69 of run, or 13 bits and 25. Its known closures: early-w 6 bits, skelA 5 bits and 81, a1 15, m5 18, the tag's own `case` 18, the tag as a drop count 31 to 35, adding the tags 31.

## What wasn't checked
- The planner starts at the opened datum (six places for the last case). Earlier orders (redeemer, purpose and transaction) were only varied in combos.py. `glue3.py`, meant for the whole program, never got a full run.
- S, O, own value, payment and the signature with the map are fixed text in the planner. It says nothing about other ones.
- Exactness beyond the 14,046 cases, and batch budgets, for any program here.
- The hand counts above.

## What would have to change
- A closure of the 1,466-bit program for 5 bits and at most 69 of run, or
- a fourth free use of `(\ _ #headList)` in early-w (1,471 bits, 1.9 under the best), or
- S, O or the payment (744 bits with the version) getting shorter: early-w uses all three, so one bit less there for under 22.6 of run is a win on it.

## Files
`combos.py`, `combos-1/` all combinations; `swaps.py` price of one exchange; `glue4.py` the planner (`glue.py`, `glue2.py` earlier ones), `t2.py` its control; `relax.py` cost of each proof; `sieve/` the tester; `end/` the end-of-search variants.
