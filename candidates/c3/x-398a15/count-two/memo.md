# The counter, a second pair of eyes (count-two, session 398a15, 30 December 2026)

**Nothing beats best-7721 (u0: 975 bits, 250 steps, 7,720.39).** Thirteen new programs, all right on all 10,002 test transactions (`moves.sh --check`). `mk.py` writes all but k1 and k2, which are files of their own.
c2, k2, g1 and u3 also went through `counter/w3-0d26ba/attack.py` (117) and `attack2.py` (72): no difference. The others had only --check. No keep.sh, since nothing won.

## Built (measured)
| File | Before rounding | Bits | Steps | Layout | Why it lost |
|---|---|---|---|---|---|
| c2 | 7,817.83 | 976 | 260 | the first output hit checks the value and starts S with the leftover fields; the end is just `k`; pick on the outputs list | 1 bit over the byte. 10 steps more: J opens the new datum |
| c1 | 7,822.13 | 989 | 252 | the same, end `[#headList k]`, datum opened by `case` | 14 bits: the hit has to open the output's fields (22) that u0's end opens |
| u3 | 7,824.87 | 982 | 261 | u0, end gives the leftover fields whole, J opens them | `(\ x x)` and J's extra argument |
| c4 | 7,947.38 | 992 | | c2 on t1's W | W opens our value on both runs |
| c3 | 7,974.90 | 1,009 | | c1, datum opened before the third walk | |
| q2 | 7,951.67 | 1,001 | 258 | hit hands over `[z z]`, shared by hit and miss: `[(case = (\ g _ g) (case V k)) [z z]]`; the rest waits on the stack, end is a bare #headList | first output handler takes five arguments (124 bits) |
| q3 | 7,958.70 | 1,007 | 259 | q2 with u0's end | the same |
| q1 | 7,974.90 | 1,013 | | q2 without sharing `[z z]` | sharing is worth 12 bits |
| k2 | 8,133.88 | **953** | 310 | no restart: a hit leaves value and rest on the stack and goes on; the end calls k; a second hit's leftovers are applied to the final unit and fail; hit and miss are one branch | fewest bits of any right counter I know of, but it walks the inputs after ours (about 335) and takes about 29 more steps |
| k1 | 8,152.65 | 975 | 300 | k2 with two branches | |
| g1 | 8,482.40 | 987 | 316 | as k2, u0's end; "values differ" at the end means "this was the input" | handing k our output and the old datum there is 50 bits |
| u1, u2 | 8,765.00, 8,769.29 | 1,169, 1,182 | 242 | input search of its own; for the outputs k is loop state that starts as unit | a second loop costs far more than W's name (32) |

## New tricks, for BLOCKS.md
1. **`case` on unit with one branch is the branch itself, on a list it's the branch with head and tail.** So `(case (case TEST unit L) f)` calls f bare, or with L's two parts. In k2 it folds miss and hit into `(\ a R r (case (case TEST unit R) [z z r]))`: 22 bits less than two branches, about 1 step more for a hit and 5 for a miss. Useful wherever both branches go on with the same loop.
2. **Uniqueness by the stack.** `[z z r R]` leaves R under the walk. The end takes one; a second is applied to a finished value and fails. No restart, no name. The swap `(\ R r ..)` costs 38 bits over a plain `(case V k)`.
3. **A state that starts as unit:** `(case k [z z])` goes on with k = the hit's fields the first time. The second time k is a list and the walk goes wrong for certain: the loop gets the fields as its list, and an output's last field, None or a script hash, never leads to an end that accepts. (u1; --check only.)
4. **A pick costs nothing over `(case T (\ _ #headList))`:** `(case [#tailList T] PICK)` is the same 37 bits plus PICK.
5. Opening a leftover list's first record by `(\ R (case R [J (\ m _ _ B)]))` is 13 bits less than `#headList` and a plain `case` when the rest of the program hands on (k2), and 7 more when it returns values (u0).

## Counted by hand, against u0 (bits)
| Idea | Bits | Why |
|---|---|---|
| hit opens the output's fields for k, `(\ R (case R (case V k)))`, so S takes w itself | +34 | moves 22 bits, and S needs a dummy the first time |
| S as its own first k (`[S S OUTS]`, hit is plain k) | +91 | saves 26 in loop and k; reaching the old number apart from W costs 111 |
| inputs leave by handing the loop an empty list: hit is `(case V [z z])`, V = [datum] has an empty tail | +58 | works for the inputs only: an output record has three fields left, and a missing reference script stops the walk. The end must then serve both walks |
| the same, one end chosen by a false value test, k wrapped in constructors | +88 | |
| non-tail walk, the end gives #equalsData, which the hit needs | +62 | `(\ x r [J h x [z z r]])` is 60 over `[J h]` |
| direct style, input walk returns our output, old number from info | +59 | |
| k2 with a function that empties the inputs' list after the hit | 62 on k2 | 341, the walk it saves is 335 |
| J by `#dropList` | -5, and a step a use | info has tag 1, so its reference is lost; from the redeemers map it has tag 1 too: about +120 |
| J by `[#sndPair ..]` | -3 | same steps, a dearer builtin, 7 uses |
| redeemers' tail as a list the loop must find empty | at most -19 | the end would have to start another walk of itself |

## Why u0 is hard to move
Without the restart's name the floor is 28 bits lower (`(\ S ..)`, one more use, `\ _ _`). Every way round it makes the loop carry k (+16), swap two arguments (+38) or hand itself over (+32), and u0's end, which sees key, V and k for free, then has to be shared or rebuilt outside.
The input handler's four skips: the least I found is three (t1's `[k v]`), paid for in W.

## What would have to change
- k2 is 414 too dear at 953 bits. Without the inputs after ours it would still be about 80 over.
- c2 needs one bit; that alone gives about 7,774.

## Not checked
No machine search: my moves.sh runs on c2, u3 and k2 waited 14 minutes for a slot and I stopped them, so nothing here has been polished. The moves-*.log files are empty leftovers.
The hand counts were not built. The "80 over" and "29 steps" for k2 are estimates from the 335.
