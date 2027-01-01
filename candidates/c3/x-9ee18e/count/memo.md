# Counter: other ways round than two searches in a row (agent count, session 9ee18e, 31 December 2026)

**Verdict: no find; the live 7,720.39 stands. The nearest new design is 199 dearer (a8, 7,919.79), and every new structure loses on bits and on run together.**
k2 and s1 can be closed: even if the walk over the inputs stopped at ours for nothing, they'd price 7,817 and 7,807.

`mk.py` writes all programs, `bound.py FILE..` gives bits, run and the price with a free early stop, `prof.py FILE [DEPTH]` gives bits, steps and builtin cost for each subtree.

## Designs
Built, priced with check.sh, 0 of 10,002 wrong unless marked. The two probes let out 370.

| File | Before rounding | Bits | Run | Principle | Part to blame |
|---|---|---|---|---|---|
| live (u0) | 7,720.39 | 975 | 2,264.4 | | |
| a8-free-nil | 7,919.79 | 999 | 2,331.8 | the record opener's own leftover [] is the third walk's state, so nobody writes it | the redeemers check has no cheap place left: 123 bits |
| a1-end-owns-all | 8,255.10 | 1,039 | 2,447.1 | handlers carry nothing, the output search is its own handler `[S S OUTS]`, the list's end proves everything | the old number fetched from info at the end, about 110 bits |
| a5-diff-picks-field | 8,361.70 | 1,047 | 2,509.7 | no "is it 1" test: the difference is the index of the field of our own output that the new value must equal. 0 or less gives the address, 2 the datum, 3 the script, more an empty list | our output opened again to have all its fields; the pick itself is 12 bits over a test |
| a7-one-loop-map-state | 8,509.15 | 1,088 | 2,393.2 | one loop over both lists. Its state starts as the redeemers' tail, and every hit needs an empty state: one check does "one redeemer" and "no second output" | telling input from output in the hit, state in every miss, self-application: about 110 bits |
| a4-map-is-state | 8,709.01 | 1,108 | 2,505.0 | the same, our reference taken from the only redeemer's purpose: `(case M (\ p (case p W)))` | n isn't there, so info is opened as well |
| a2-join | 8,885.59 | 1,105 | 2,681.6 | each output is looked up in the one-element list [our output]; the walk's state is what a hit does | a second loop, our output opened once an output |
| UNSAFE-a6-inputs-last | 9,292.25 | 1,166 | 2,780.3 | outputs outside, inputs searched inside for each | two loops, and outputs x inputs steps: right on the tests, but refuses large transactions the organiser's allows (see below) |
| a3-filter | 10,278.17 | 1,235 | 3,370.2 | a filter that collects, then a one-element check, for inputs and outputs | the found records are opened again, all lists walked to the end |
| UNSAFE-p1-no-redeemer-check | 7,062.79 | 873 | 2,134.8 | probe: the best frame without the redeemers check | lets a second contract run |
| UNSAFE-p2-free-nil-no-redeemer-check | 7,117.26 | 876 | 2,189.3 | probe: a8 without it | the same |

a1 to a8 also went through `w3-0d26ba/attack.py` (117) and `attack2.py` (72). Two differences:
- a4 accepts a "proposal" whose only redeemer is a spend's. The ledger can't build that: the running script's own purpose is always in the redeemers map.
- a6 refuses 400 inputs with 250 outputs. Our engine also stops it at 50 with 50 (its own limit of 60,000 steps, below the chain's), so where the real budget ends wasn't measured. Hence UNSAFE.

## k2: can its walk stop at our input?
It doesn't matter. Measured by taking the second input out of the scored transactions:

| | Bits | Run | Run with a free stop | Price then | Bits it would need |
|---|---|---|---|---|---|
| k2 | 953 | 2,765.9 | 2,449.4 | 7,817.4 | 935 |
| s1 | 961 | 2,697.7 | 2,395.0 | 7,807.0 | 951 |

The walk costs 317 and 303 here. "Outputs first, inputs last" needs our address before the input is known, so each output has to fetch it: that's a6.

## What the one-redeemer check may cost
It's about 658 of the 7,720. On p1 (873 bits, run 2,134.8) a check wins only if it adds no more than:

| Total bits | Bits | Run | Beyond the 87-bit route to the map (about 97 to run) |
|---|---|---|---|
| 967 | 94 | 173 | 7 bits, about 76 to run |
| 975 | 102 | 129 | 15 bits, about 32 to run |
| 983 | 110 | 85 | impossible, the route alone runs 97 |

Known ways, beyond the route: pick through the opener 9 bits, 87 run (t7775); pick in place of a #headList 16 (976 bits, one over); tail as the third walk's state 17 (e7746, two over). u0 is 16 as well and gets one bit back elsewhere.
So the open part is small and a machine could search it: **p1's file with one hole that takes the map, of at most 7 bits, or 15 bits and four steps**. It has to end in a refusal when the map's tail isn't empty. This holds for p1's frame only.

## What the one-redeemer rule gives
- Our own reference: yes, the only key's one field. It's also in info, which is needed for n anyway, so it saves nothing.
- Our address or value: no. A native script's input also has a script credential and no redeemer. n can't be read from the input either: it may hold a hash.
- The tail of the map is a list that must be empty. As a walk's first state it's checked by the same `case` that refuses a second hit (a7). It's the neatest double use here, but carrying a state costs more than the check.

## Counted by hand only
| Idea | Bits against u0 | Why |
|---|---|---|
| the difference as a #dropList count | +12 where a head follows, -7 where only a tail is wanted | `[#dropList DIFF L]` costs 16 over #tailList less a test of 23. Safe only if L fails at 0 and from 2 on. The places reached after both numbers are known (the redeemers map, the rest of the outputs) accept 2 or more |
| the difference reaches info in [redeemer, info] | | unsafe, a redeemer can copy info; and n comes from info |
| address and value compared field by field, the first mismatch is the datum | about +60 | saves the 42-bit value test, needs two more loop arguments |
| walk for ever, or the second hit undoes the first | 0 at best | a second hit is refused for nothing in u0, and `error` is 4 bits against 12 for any name |
| opener by #dropList, for e7746 (alone it would win: -5 bits, about +14 run) | +42 or more | info has tag 1 and loses its reference; every way round opens it separately |
| the same opener twice on info for n, search on a bare key | about +93 | info named, search given key and value separately |

## For the escrow (counts only)
Its searches ask "is it there", so uniqueness, states and ends don't carry over.
- A tag that must be 1 can be the count: `[#dropList tag L]` for `[#tailList L]` proves it and takes the tail in 7 bits less than a test with `error`. Only if L fails at 0 and from 2 on. The deadline is element 1 of the datum's fields, so `[#headList [#dropList tag FIELDS]]` would prove "refund", but it's about +17 against `[#headList dl]` and m5's 18-bit test, before naming the fields. Not a win as it stands.
- a5's idea in general: an index that picks the wrong field makes an existing #equalsData fail, so no test is written. Never on times or amounts, #dropList charges for its count.
- A leftover [] from the opener is a free empty list wherever one is wanted as a constant (21 bits); order the arguments so that it lands there.

## Not checked
- No machine search, no polishing of any file here, no full check (nothing won).
- The probes had check.sh only, the hand counts no run at all.
- The 87 bits for the route is the field9 agent's result, not checked again. The "about 97" is 11 steps and its builtins.

## What would have to change
A redeemers check inside the limits above, or 2 bits off e7746 (up to 18 more to run), or a new body for the shared search. Nothing I found that isn't two searches with one body comes within 199.
