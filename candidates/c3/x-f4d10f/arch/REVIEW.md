# Do all entries share one architecture? (30 December 2026, f4d10f)

Read from the 35 current entries on the thread (`all/*.src`, made by `grab.py`), and `anatomy.py`.

**Yes.** Every entry of every player has the same five parts:
1. Open records from the outside in: unConstrData, then `case` on the field list, handing on first field and rest.
2. Reach later fields by #dropList with a constant or with the record's own tag.
3. Search a list by a function applied to itself, handing on element and rest.
4. Test one field at a time (equalsData or equalsByteString), then `case` on the bool.
5. End in unit, with failure left to a builtin that gets the wrong type.
What differs: where helpers sit, order of the tests, who names what. The larger contracts add one shared opener `\ k x (case (case [#unConstrData x] #dropList) k)`, as argument of a function that takes no context.

## Where the bits go (our best eight)
| | bits | names | lambda | apply | case | builtins | constants | names used once | bytes' share of the price |
|---|---|---|---|---|---|---|---|---|---|
| secret | 317 | 11% | 6% | 13% | 10% | 48% | 4% | 3 of 3 | 83% |
| owner | 478 | 23% | 8% | 11% | 12% | 36% | 6% | 5 of 7 | 82% |
| time-lock | 699 | 31% | 9% | 12% | 11% | 29% | 4% | 9 of 12 | 79% |
| two-of-three | 686 | 33% | 11% | 11% | 12% | 25% | 4% | 9 of 13 | 76% |
| shop | 788 | 30% | 9% | 14% | 8% | 25% | 10% | 8 of 12 | 75% |
| swap | 847 | 33% | 10% | 14% | 9% | 28% | 5% | 9 of 14 | 76% |
| counter | 982 | 40% | 13% | 15% | 7% | 20% | 3% | 15 of 22 | 70% |
| escrow | 1,471 | 38% | 10% | 13% | 8% | 19% | 5% | 18 of 28 | 80% |
(shares from a rough count per node; good to a point or two)

So the larger the contract, the more it pays for moving values about, not for checking. A name read once costs 16 bits (4 to bind, 12 to read) = 88 lovelace and a step.

## Tried already, and lost
Build the expected record and compare once (`whole/`); equality saturation (`saturate/`); arrays, Value builtins as sets (`atlas/`); byte strings of the whole context (serialiseData, 193 to run alone); Church numerals for repeats (`loops/`); unrolled searches (`blind-two/`); blind designs from nothing (`blind-*`), which landed on the same five parts.

## Never built, now under way
| Folder | Architecture |
|---|---|
| `arch/table/` | The path is data: a constant list or string, one reader walks it |
| `arch/stack/` | No names: values stay on the machine's stack, handlers eat them in order |
| `arch/walker/` | One recursive routine opens, skips and searches |
| `arch/synth/` | Whole program generated from nothing with loops as known parts (done for secret only, `floor/`) |
| `arch/micro/` | Not an architecture: same-step swaps worth a fraction of a lovelace, to break the ties |

## Results
- **table: lost, for good reasons** (`table/memo.md`). Offset list 9,511 on counter and 11,807 on escrow; pattern matcher 11,908 and 17,805. An ordinary opening is 16 bits; one table entry is 13 bits and 22 steps, so no program length makes it pay.
- **Sixth design, from session 0d26ba's counter (7,775):** a search whose hit binds nothing; the element's other fields and the rest of the list stay on the stack. It attacks the cost found above (values read once).
- Trap: `all/escrow-10289-*.src` compiles a byte longer (10,333). Use `candidates/c3/escrow/best-10289.src`.
- **walker: lost** (`walker/memo.md`). Merging opener and loop saves 40 bits and pays 40 back: best swap 6,312 (847 bits, 12 steps over), best shop 6,028 (785 bits). It could save bits only with fewer than five other records through the opener.
- Counter 7,775's search doesn't carry over to swap: its second test reads the waiting fields and can miss too, so the miss is written twice (870 bits).
- To try elsewhere: `j = (\ l k [(case l k) k])`, loop `[j LIST (\ x (case TEST j HIT))]`, a miss is 12 bits. By count it pays from two different loops in one program.
- **stack: lost, one good lead** (`stack/memo.md`). Shop 5,965.84, swap 6,273.18. A value can stay unnamed only if it's the last argument of what the function returns; swap and compose helpers never pay. 570 orders priced by formula: smallest shop 786 bits (783 needed), swap 847 (839).
- Lead: time-lock `stack/tl-fA.src`, 693 bits (a byte less), 5,003.74, context opened twice; needs 8.74 less. refill to 59 bits and moves.sh (80 s) find nothing; parts over 60 bits ran out of time. Designer in `tl695/`.
- Escrow's quick check was too weak from 20:55 to 21:09 UTC (hard cases lost), repaired by b87ff1; escrow searches from that window need a rerun.
- tl-fA, second search by b87ff1: nothing. Front 693 bits 5,003.74; 700 at 5,046.82; 704 at 5,057.12. 102 of 122 parts of 12 to 56 bits with two pieces kept complete; one region of 60 to 80 bits unfinished. Counter's loop on shop by count: 127 bits round the test against 125.
- **synth: no cheaper program, but the method works** (`synth/memo.md`). From nothing it finds the best known secret, owner (clean and not) and time-lock, and nothing cheaper in its class (see "What the class covers"; argued bounds, not a checked proof). A second time-lock at 4,995.64: the loop inside the argument that gives the deadline. Next: shop and swap in `synth-pay/`, two-of-three in `synth-two/`.
- **tl695: nothing at 4,995.0 or less** (`tl695/memo.md`, by building and counting, not a proof). 11 kinds of program outside synth's class built; best 5,011.95 (`head-D.src`, #headList named once, 710 bits). Two `case`s for a #dropList would save 1.72 on the live program but cost 5 bits, and 4 are free. Naming #headList saves bits only from 8 uses; no live program has more than 4. Time-lock is parked.
- **synth on owner and time-lock is matched by tl695 (nothing outside its class either); micro: no hit** on the eight (`micro/memo.md`), five programs one bit over a byte, handed to session 398a15 with the counter's layouts.
- **Seventh design, quant-1-tom's counter (7,757, 7,756, 22:24 UTC):** the search returns the hit's fields as its result; a second hit or none gives the wrong type. Pairs from six starts for 7,755 (`rival/late/`): nothing; b976 with table pairs being finished.
- **synth-pay: nothing cheaper for shop or swap** (`synth-pay/memo.md`). From nothing it finds programs at 5,934.68 and 6,229.18; nothing below in its class. The counter's loop is 31 and 65 dearer. Not covered: swap with a 3-chain value helper plus an opener, two value helpers, other ways to read the amount, helpers with a number or that call each other, loops that carry a value.
- **Correction:** synth's first bound could be too high for openers and multi-record helpers. Fixed and rerun, same answers for owner and time-lock, except that a value helper of chain 3 plus an opener is still open (owner, half of time-lock).
- A search that carries or returns a value, on shop and swap: at least 1 bit net dearer, by build and count (session 398a15, `x-398a15/pay/memo.md`, H15; best swap 848 bits at the same run cost).
