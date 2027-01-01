# bytype: "let the condition choose the kind of value" on the counter and the two-of-three (session 9ee18e, 31 December 2026)

**No find. Twelve new programs, all 0 wrong in check.sh, none under a live price.** Nearest: `c-gate.src` 7,826.86 (counter, live 7,720.39) and `t-stack.src` 5,213.13 (two-of-three, live 5,000.38).
The principle paid on the escrow because one fact was tested twice, once a path. Neither of these two has a fact that's tested twice, and what a test costs above its comparison is already 0 to 16 bits.

Prices, bits and wrong answers are measured (check.sh: 10,003 and 10,002 cases). Run = price less 44 a byte. "Count" is by hand, never run. `mk.py` writes the programs, `cnt.py` gives the bits of a piece.

## Counter: every test, and what it costs above its operands
| Test in u0 | Bits above the operands | What could be handed a wrong kind instead |
|---|---|---|
| difference is 1, `(case D error unit)` | 11, and `unit` 10 | a #dropList count is the only builtin at hand that takes the number. 12 more where a head follows, 7 less for a tail, but then 2 and up must fail as well. The one list where all three cases come out right is [redeemer, info], "exactly the last is left" (c-drop): 61 more |
| value, `(case EQ error #headList)` | 11 | #ifThenElse as the pick on the redeemers route (c-gate): the gate falls from 11 to 6, but the free #headList on the stack is lost: 15 more |
| one redeemer, the pick | 16 | it is this principle already: a wrong count hands #equalsData a list |
| no second output | 0 above the restart (`S` named, `(\ _ _ S)`) | a second hit applies a value to a list: already by kind |
| output found, input found | 0 | the end opens k, a handler there: already by kind |
| spend with a datum | 0 | an empty list has no branch |

Constants: 8, `unit`, `error` twice. `error` is 4 bits, the smallest term there is, so a wrong kind in its place saves nothing; only the `case` round it can go. Unused binders: J's tag; the leftover [] in W; three in the input's handler; two in `(\ _ _ S)`; four `\ _` before a list builtin.
Half-applied: `[#equalsData key]` 20 bits more to name (count). The subtraction can't wait for the old number: the arguments are the wrong way round and give -1.

| File | Price | Bits | Run | Principle | Part to blame |
|---|---|---|---|---|---|
| c-u0 | 7,720.39 | 975 | 2,264.4 | control | |
| c-gate | 7,826.86 | 990 | 2,282.9 | the value test picks the redeemers field or a list, which #unMapData refuses | the rest of the output's fields needs a name again, 16, and a `case` |
| c-gate-t1 | 8,078.10 | 1,023 | 2,358.1 | the same on t1, our value named by W | W now needs T as an argument |
| c-drop | 8,143.49 | 1,036 | 2,335.5 | the difference is a drop count on [redeemer, info] | 23 for the drop, 27 for "nothing after", q named once more |
| c-own | 8,302.34 | 1,060 | 2,362.3 | the walker is its own handler: a hit is `[k V]`, and the found output's fields come off the stack as the new V. No restart | S's name was only 40 to 50 bits; without the leftover [] both records must be opened by #headList (about 20 each), and the old number needs its own opening (22) |
| c-own-m | 8,323.12 | 1,060 | 2,383.1 | the same, `(\ z [z z])` named | two uses only pay for the name |

## Two-of-three: every test
g668: opening, signers and keys 345, the rest 323.
| Test or part | Bits | By kind? |
|---|---|---|
| comparison and its `case` | 50 | needed |
| next key or end, `(case n [h h] END) y` | 63 | a list being empty, both branches do work |
| end of the keys | 54, and 20 for the name p | below |
| signers run out | 0 | no branch |
| two hits | 16 for the hit, 18 for the second start | a hit's list is a list for `case`; refusal is free |
| `(\ _ unit)` | 18 | a result that isn't unit is a refusal, so it could go if the second hit left unit by itself: t-list-state-w |

| File | Price | Bits | Run | Principle | Part to blame |
|---|---|---|---|---|---|
| **t-stack** | 5,213.13 | 699 | 1,253.1 | the opened walk waits on the stack in two copies. The end of the keys takes one and puts it back, a hit takes one. The keys are dug out once and p has no name | hit 49 and end 58, almost the same term twice |
| t-data | 5,253.12 | 701 | 1,293.1 | a hit is `#listData` (11 bits for 16), first and second list opened by one helper | the helper: 38 more, the hit saves 5 |
| t-arity | 5,264.06 | 706 | 1,260.1 | the second hit finds one argument too few and stays a function, which the wrapper takes as well as a list | the hit, 58 |
| t-list-state-w | 5,284.83 | 708 | 1,280.8 | what a hit does waits below the search, first a function and then `(\ _ unit)`: no wrapper | hit 20 more, main 20 more |
| t-half-once | 5,433.13 | 743 | 1,253.1 | the signer travels as `[#equalsData y]`, made once a signer | the conversion stands twice, 47 each; it saves 15 bits in the test |
| t-half | 5,575.34 | 723 | 1,483.3 | the same, unnamed | digs twice as well |
| t-list-state | 5,719.54 | 738 | 1,539.5 | hits counted in a list that runs out (the context's rest), the empty list gives unit: no wrapper | the hit digs the keys out again |

### The dummy in e2u-so-0-d (678 bits): not removed
At the end the step gets `h y m`, at the start `h . unit`. Ways to let the kind decide (count):
| Way | Bits against e2u | Why |
|---|---|---|
| `[E B unit]`, the step opens its second argument by `case` | not possible | at the end that argument is the signer, Data, and `case` doesn't open Data |
| no dummy and no unit, the walk waits half applied | -18 | that's e2 (660): the waiting function digs again for each start, 237 to run |
| the signer goes along as a list whose first is him | over +25, and a #headList a comparison | then `case` opens it, but the walk needs him whole |
| signer left under the walk instead of dropped | not possible | needs him below m, and `case` puts him above; what's left is applied to the answer |
| a hit's m bound too, so the end can be given `h m` | +20 | miss hands m on |
| a value that pushes (anything, unit) by one `case` | none in the context | #unConstrData pushes (0, fields): right kinds, wrong order |

### How small a repair has to be
Without p's name g668 is 594 bits with the end left out. So at 663 bits and a run of 1,260 an end may cost 69 bits, if start, hit and main stay as they are. t-stack's end costs 58 and fits, but the copies on the stack cost 14 in main and 33 in the hit. **t-stack lacks 36 bits at the same run.**
One shared step `N = (\ m w [(case m w) w])` with end `(\ _ N)` and hit `(\ m _ [N m])` counts to 700, so sharing gains nothing.

## Escrow: remaining tests (count only, nothing built)
| Part of FIND-10174 | Idea | Bits |
|---|---|---|
| poster signed, poster isn't the winner | one named `[#equalsData cre]`, used twice | +5, and about a step more |
| poster isn't the winner | 6 above the comparison, and the `#tailList` in it is the award's ending | nothing to gain |
| deadline | opened by `case` | +7 (their n7: 10,217.32) |
| final `(case R error unit)`, 21 | one branch if both paths gave false, 0 or unit: -5. The refund can be turned round only if the start is the first argument, and it's the one that arrives last. The award's empty list is the second branch whatever is done; #nullList gives true | none |
| two leftovers `nil _`, 8 | let them reach the final value: `(\ _ unit)` costs the 4 it saves | 0 |
No idea here is worth a build.

## New against the memos
- **When the principle pays: when the same fact is tested on two paths, or a comparison waits where its last value arrives anyway.** One test alone costs 11 bits (good answer second) or 6 (good answer first), and a pick by #ifThenElse 6, so there are at most 5 bits in it, and only where a `#headList` on a list written out follows.
- Counting by copies of the walk on the stack (t-stack): digs once with no name for the outer step.
- `case` on the two-element list [redeemer, info] after `#dropList D` proves D = 1 without a branch for 0 or 2 (c-drop). Dear here.
- A walker whose hit is `[k V]` can be its own handler and swap old and new fields by itself (c-own).

## What would have to change
- t-stack: a hit and an end that differ in one place only, together at most 71 bits (now 107). Open part for a search: those two, with the walk's start and main fixed. I don't expect it.
- c-gate: 23 bits at about 25 more to run. No.
- For e2u the open part stays what fuse/memo.md says.

## Not checked
people.mjs, batches, attack.py, the full check: nothing here is a candidate. No search was started and nothing was polished, so each price is an upper limit for its layout. The tables of ways are what I could think of, not a proof.
