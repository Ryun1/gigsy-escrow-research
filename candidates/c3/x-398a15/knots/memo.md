# knots: a machine writes the helpers itself (H1, H2, H3; 30 and 31 December 2026)

**No program got cheaper and nothing went to keep.sh.** The hand-made loop and openers are the smallest in the classes searched. H3's joint search and the counter's scanner never ran: the Mac slept in both rounds and the queue stood still. They're ready to start (see "To go on").

A step is 6.92 lovelace, a bit 5.5. "Measured" here means measured by my enumerator's own machine (steps and builtin costs), not by moves.sh. **I priced no real program.**

## The tool (`enum/knots.rs`)
A term starts as a hole. The machine runs it on small lists or records, and fills a hole only when it meets one, every way the class allows. What never runs costs 4 bits (`error`). Terms with a wrong answer are dropped at once.
- Class: variables, lambda, application, `case` with one or two branches, `error`; builtins and numbers where stated. Force and delay are in the code but no run used them. `#unListData` and `constr` are not covered.
- Left out as never smaller: a bound name used less than twice, `(\ x [f x])`, bindings that can move outwards. The first one can save steps, so "fastest" means fastest without such a name.
- The hit's action may only run once the test has said yes.
- Lists tried: empty, m, mm, hm, mhm, mmhm, hh (m a miss, h a hit).
- Control: it finds the known loop, `o` and `J` again, each at its known size.

**Why it's fast: a count that holds for every loop.** A term that searches a list of any length needs two different names that carry a function, each used twice. (One alone can't copy itself: it occurs once, and only it could make the copy.) It also needs a name for the element, one for the rest of the list, a lambda for each of the four, a `case` for the list, a two-way `case` for the test, and the test's application.
That's 121 bits with `[T x]` (16), so 105 without. The known loop is 123 in the same count, 107 without the test, 117 with `unit`.
**Assumption:** no name does two of these jobs. Without it (`poly=1`), sizes up to 100 bits were searched completely: nothing.

## H1: loops. No smaller loop with a hit that needs no arguments; the known forms are the floor
No builtins. Bits include `[T x]` and what the caller writes, except the applications to waiting values. T is the test, H the hit.

| Waiting on the stack | Smallest, bits (steps: hit first; miss, then hit) | Cheapest when the first element hits |
|---|---|---|
| nothing | 121 (14; 24), H gets the rest | 123 (11; 21), H gets the rest |
| nothing, H gets nothing | 123 (12; 22), the known loop | the same |
| list | 117 (14; 24) | the same |
| cell from a `case` | 117 (11; 21) | the same |
| T | 137 (17; 28) | 139 (14; 25) |
| H | 137 (17; 27) | 139 (14; 24) |
| T then H, or H then T | 153 (20; 31) | 155 (17; 28) |
| T, list | 133 (17; 28) | the same |
| T, cell | 133 (14; 25) | the same |
| H, list | 133 (17; 27) | the same |
| H, cell | 133 (14; 24) | the same |
| list, H (H gets nothing) | 137 (18; 28) | the same |
| cell, H (H gets nothing) | 133 (15; 25) | the same |
| T, H, list | 149 (20; 31) | the same |

- Smallest sizes and the third column are complete searches in this class. In every one the empty list and a list without a hit fail by themselves.
- **121 bits** is form A of `x-f4d10f/loops` when the hit eats the rest, so no `\ _`.
- **123 bits and 11 steps** is the known loop with the rest named only in the miss: `[(\ g (case L [g g])) (\ s x (case T (\ r (case r [s s])) H))]`. A step less if the hit eats the rest. With `unit` as the hit it needs `\ _`, 4 bits more.
- A test that says false for a hit gives the mirror image, same bits and steps, in the modes run.
- Not finished: "cheapest with one miss" was cut off after 12 s in every mode. "List then T" and "cell then T" gave nothing before the time ran out. The other orders of three, self as an argument (`[W W ..]`), and an end that hands back a value of its own weren't run. Two runs outside the table gave 153 bits for T, list, H and 149 for T, cell, H.

## H2: openers. None below 74 bits; one new size for any tag
Complete to 92 bits with #headList, #tailList, #dropList, #unConstrData, #sndPair, #fstPair, #ifThenElse, #chooseList and the numbers 0 and 1, for k first and the record second, on records of tag 0 and 1:

| What k gets | Bits | Term |
|---|---|---|
| tag, all fields | 53 | `(\ k x (case [#unConstrData x] k))` |
| all fields | 57 | `(\ k x (case [#unConstrData x] (\ _ k)))` |
| first, rest; tag 0 only | 74 | `o` (from the run without #sndPair, k first to 88 bits, record first to 88) |
| **first, rest; any tag** | **76** | `(\ k x (case [#sndPair [#unConstrData x]] k))` |
| first, rest; any tag, fewer steps | 79 | `J`, 1.75 steps (12.1 lovelace) an opening less than the 76 |
| first only, or rest only | 76 | `[k (case [#unConstrData x] (\ _ #headList))]`, or #tailList |
| second, rest | 78 | `(case (case [#unConstrData x] (\ _ #tailList)) k)` |

- Record first and k second costs the same bits and steps.
- **The 76-bit opener in the real programs, by hand count only:** escrow early-w would go from 1,472 to 1,469 bits and save a byte (44), with 22 lovelace to spend. But at least 5 records are opened, so at least 60 more to run: it loses. Counter r7734 would go from 974 to 971, and the next byte needs 967. The files are ready in `real/`, unpriced.
- `K all` saves 17 bits once and costs 22 at each use that wants first and rest, so it loses from the first such use (by hand).
- Not searched: the chain context, purpose, Some, datum as a whole, with every helper tried on it. `helpers.py` does that; it was never run and is untested. Openers that take a list were only listed to 72 bits, and nothing there opens the record inside for less than 72. No numbers but 0 and 1.

## H3: opener and loop together. Loops with `o` are at the floor; the joint search didn't run
**Loops over records with `o` in scope**, complete to 143 bits (no builtins, `o`'s own 74 not counted, T gets the first field):

| Hit gets | Bits | Steps, hit first |
|---|---|---|
| rest | 141 | 30.8 |
| element's other fields, rest | 141 | 29.8 |
| element's other fields, rest | 143 | 26.8 |
| rest | 143 | 27.8 |
| nothing | 143 | 28.8: the shop's loop, letter for letter |

Nothing at 139 or less. So the shop's loop can't shrink in this class.

**One term for both jobs: by count only.** Apart they cost 74 + 143 = 217. The one thing they can share is the name that carries a function: the opener hands k back to itself. That's the walker's "back" form: about 90 + 107 = 197, 20 less, but every other opening pays 4 for a `\ _`. Shop and swap have five others, which makes it a tie, as `arch/walker` measured. On r7734 I count it a loss too, because the list's `case` with its second branch has to be written twice.

**Second round (31 December, 01:38 to 03:08 UTC): nothing ran.** The Mac was asleep except for about a minute in every sixteen, and my one ticket in slot.sh never got a turn. So these three are ready but **not compiled, not run and not tested**:
1. Control: loop, `o`, `J`, and the counter's present scanner put through the tool (`p/sk.txt`).
2. Joint search: opener and loop as one term, in three conventions: k first (`p/j.txt`), the term applied to itself (`p/jj.txt`), the record first (`p/jx.txt`). The helper is held to 96 bits, both together to 214, against 217 apart. `j` has a control of its own: it has to find the walker's form at 197.
3. The scanner of `counter/best-7721.src` (`p/s2.txt` with two uses of `J`, `p/s1.txt` with one).

Loops with `J` in scope (`p/r-J.txt`) weren't run either.

### The scanner of best-7721, by hand
`[J (\ key V _ k [(\ z [z z]) (\ z l (case l [J (\ a (case [#equalsData key a] (\ _ [z z]) (case V k)))] END))])]`, called as rec, [], k, list. The search stands for END by `[G k V]`, G free.

| Part | Count | Bits |
|---|---|---|
| names read | z 4, k 2, V 2, J 2, key, a, l | 156 |
| lambdas | key V _ k z z l a _ | 36 |
| `case` | 7 + 7 + 6 | 20 |
| #equalsData | 1 | 11 |
| applications | 9 | 36 |
| **all** | | **259** |

The next byte needs 251. By the count at the top, z 4, key, a, l and all nine lambdas are needed (if no name does two jobs). The only names read more often than that are k, V and J, once each. So 8 bits less most likely means losing one of those three reads:
- **k or V:** the two reads are in the hit and in the end. One read for both means leaving the value on the stack through every miss, and a miss would have to put it back.
- **J:** one opening for the key's record and for the rows.

I found no way to do either by hand. That's an argument, not a search.

What the search accepts: a hit that gives k, then V (whole, or head and tail), then the row's other fields and the rest of the list last; an end that gets k and V. The real END reads V under a lambda, so a find has to be put into the program and priced with moves.sh.

## To go on
With the Mac awake, from this folder: `../slot.sh ./j1.sh`. One turn, about 5 and a half minutes: it compiles, runs the four controls, then the scanner and the joint search. Results in `out/t-*.txt`, a summary in `out/turns.log`. Look at `out/t-c-*.txt` first: if a control fails, the rest means nothing. A second turn picks up what didn't fit.
`real/` (the 76-bit opener in escrow and counter) is still unpriced: `../slot.sh ./price.sh`.

## What would have to change
- H1: a name that does two jobs at once, above 100 bits, or a loop with builtins in it.
- H3: a program with fewer than five other openings through the same helper, or an extra argument those openings can use.
