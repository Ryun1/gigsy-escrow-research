# Walker: one recursive routine for the whole program (30 December, x-f4d10f/arch/walker)

**No find; nothing was handed in to keep.sh.** Best stays swap 6,229.178, shop 5,934.713, time-lock 4,995.644. `mk.py` writes every file, `p.sh FILES` prices and tests, `steps.py` lists bits and steps. All files below: `moves.sh --check`, 0 of 10,002 wrong. None had the full check, and no budget check was run.

| Design | Swap (847 bits, 157 steps to beat) | Shop (788, 157) |
|---|---|---|
| back: the opener hands its continuation back, so the search needs no name of its own | 6,312.26 (847, 169) | 6,028.15 (785, 170.5) |
| deeper: the same, and one continuation opens info, option and datum by calling itself | 6,381.50 (844, 179) | 6,140.47 (795, 181.5) |
| one: a single routine opens, tests and goes on; an opening is a search that hits at once | 6,859.13 (952, 159) | 6,531.02 (890, 160.5) |
| list: a single routine on lists, no function applied to itself, a miss is the routine's own name | 6,920.89 (931, 187) | 6,636.78 (875, 188.5) |
| help: the search as a helper `j LIST TEST` that isn't applied to itself; a miss is just `j` | 6,314.72 (853, 163) | 6,030.61 (792, 164.5) |
| miss1: rest and self wait on the stack, a miss is just `s` | 6,314.72 (853, 163) | 5,986.61 (791, 164.5) |
| miss1b: the same, a miss after each test, no `false` | 6,314.72 (854, 163) | 6,023.69 (799, 163.5) |

"back" and "deeper" were built before by 0d26ba (swap/w2-0d26ba) at the older 6,321 level; these are the same ideas with the one-redeemer pick.

## Why merging loses
1. **What a loop costs in names.** The search's own machinery (start, self, miss, hit) is 106 bits on the swap. The leanest merge, "back", takes 40 off the start, then pays 16 for the opener to pass its continuation on and 4 for each of six handlers that get it: 24. That's an exact tie, and 12 steps (83 lovelace) dearer. It would win in bits only where fewer than five other records go through the opener. Swap and shop have five.
2. **Openings and elements don't have the same shape.** An element has a rest to go on with; the context has none, and the transaction's rest is needed. So "one" writes the first two openings out (about 32 bits each more), and needs a bool as its answer, a self-application and a `case` at the end: 105 bits more. Its steps are good (159).
3. **"list"** needs no self-application, but hands on whole field lists: each record needs a `case` to split it (26 bits) and leaves two things to skip instead of one.
4. **Fields by searching instead of dropping:** counted only. Fields have no test that can say no without failing: every un-builtin fails outright. #chooseData needs five more branches.
5. **A walker that goes on opening while there's one field** (info, option, datum): counted only, about 100 bits against the 40 it saves. "deeper" is the cheap form of it.

## Counter-7775's search on the swap
| File | Price | Bits, steps | |
|---|---|---|---|
| swap-stack | 6,381.95 | 870, 160 | only the address named; the other fields and the rest wait on the stack |
| swap-stackn | 6,381.95 | 870, 160 | the datum chain's three empty lists stay down too: 12 bits moved, none saved |
| swap-stackd | 6,358.72 | 858, 163 | the same with a miss as `s` |
| swap-stackb | 6,293.95 | 849, 160 | the output's fields named, only the rest waits (0d26ba's and swap-new's "list" form) |

It loses 23 bits here. In the counter a hit hands the waiting fields on unread, so their name is saved. The swap's second test reads them, so they need a name anyway, and it can miss as well, so `[z z]` is written twice. Swap-new's list form already had the half that applies.

**Endings.** In all four, both misses leave exactly the rest of the list (stackd: the rest and self) under the search. The list's `case` has one branch, so an empty list and a last output that misses both fail. `unit` stands in one place only, behind both tests.

## Time-lock
| File | Price | Bits, steps |
|---|---|---|
| tl-list: the search takes the list | 5,016.42 | 701, 122 |
| tl-help, tl-self | 5,081.19 | 705, 125 |

Its opener works on second elements and its list holds bytes, not records, so opener and search share nothing. The best has 4 usable bits spare: 703 is the limit.

## Machine search (moves.sh, 45 s each, through slot.sh)
- shop-back: nothing. swap-deeper: 6,373.66.
- swap-stackb and tl-list fell back to 6,229.18 (847 bits) and 4,995.64 (703 bits): the known prices, no lower.

## Worth keeping
- **A search that isn't applied to itself:** `j = (\ l k [(case l k) k])`, 62 bits once with its binding. Then a loop is `[j LIST (\ x (case TEST j HIT))]`, where HIT first drops the rest and k. By count about 44 bits of machinery a loop against 100, so it pays from two loops of different kinds in one program. One loop: 6 bits dearer. Two-of-three has two, but by count comes out about 22 bits over 5,087, because the inner loop needs an ending of its own and "two hits" starts it twice. Not built.
- `[(\ s [s LIST s]) (\ l s [(case l (\ x (case TEST s HIT))) s])]`: a miss for 12 bits instead of 46, start dearer. For a search with three or more places that miss.
- A `case` with two branches takes a bool, never `()`: a routine that answers "hit" to itself has to answer false.
- Each count above was made by hand before building; the ones I built came out as counted.
