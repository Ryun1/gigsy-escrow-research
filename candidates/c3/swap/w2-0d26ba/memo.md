# swap, second round with fresh eyes (session 0d26ba), 30 December 2026

**Nothing under 6,321.** Three really different structures come out at exactly 6,321 (862, 862 and 863 bits, 158 steps), two more within 150. A layout needs 855 bits at 158 steps to be a byte cheaper.
Files: `gen.py` (512 combinations of the structural choices, priced in one process; `gen.out` is the table), `sk.py` (the layouts written out, one .src and .hex each), `attack.py` (the first round's, 12,000 cases), `budget.py`.

| File | Price | Bits, steps | Structure, and why it won or lost |
|---|---|---|---|
| g-in | 6,321 | 862, 158 | turned round: outputs outside; info, option and datum opened inside the loop, for each output. Moving the chain costs nothing, the loop runs once when scored |
| g-hit | 6,321 | 862, 158 | datum's list walked only when the address is equal; the walk sits in the true branch, `false` otherwise, so a small payment goes on |
| g-maker | 6,321 | 863, 158 | the datum as a function from an output's value to the address it must be at: the maker if the amount is enough, else the policy, which is never an address. One equalsData decides |
| g-maker-one | 6,329 | 862, 158 | the same, name by headList and amount by a second case: 1 bit less, 7.5 more to run |
| g-in-one | 6,329 | 861, 158 | the same change on g-in |
| g-hit-choose | 6,339 | 860, 159 | g-hit, with chooseList ending on a leftover [] |
| g-list | 6,350 | 863, 161 | g-in-one with a search that takes the list: 2 bits, 3 steps more |
| back | 6,404 | 862, 170 | opener hands its k back after the fields, loop has no binding. Saves 36 bits in the loop, costs 16 in the opener and 4 for each of 5 leftovers: a tie in bits, 12 steps dearer |
| deeper | 6,473 | 859, 180 | like back, and one k opens info, option and datum: `(case fields DATUM [o k first])`, fields left over means it's the datum. No leftovers, fewest bits of all, 22 steps dearer |
| twice | 6,541 | 897, 158 | the miss written in both branches, no `false`: 46 bits against 11 |
| inside | 6,564 | 904, 155 | search takes the record with the opener inside (counter's). Pays only when the search is used twice; here once |
| look | 6,583 | 902, 164 | `[#lookupCoin [#unBData p]]` handed on as the fields arrive: a partial function has to be named and applied, 20 bits a field |
| drop | 6,792 | 934, 167 | amount as a drop: what's left of [amount] after dropping amount - quantity (0 or less drops nothing) |
| again | 6,803 | 937, 164 | search by address with its own recursion, run again when too small: a second recursion |
| walk | 6,906 | 943, 179 | a walker that feeds each field to the look-up: 81 bits for two fields that cost 26 each |

Counted on paper only:
- One function that opens the first record of a list, tests it, else goes on, for every level: about 1,024 bits.
- A function that opens the head of a list (`\ x _ fields`): the chain to the datum gets 2 to 6 bits cheaper, context, transaction and output 75 and 38 dearer.
- A shared "second element" (`(\ _ #headList)` as a name): 7 bits a use for 27, only 2 or 3 uses.
- Redeemer list first, info as a leftover argument of the loop: a miss has to hand it on, 16 bits.
- Both tests in one with an amount that can't be reached: `false` is 11 bits, any number 18, and it's wrong for amounts of 0 or less. With valueContains: refuses negative amounts, and dearer.
- Expected address as `head (drop (amount - quantity) fields)`: would save the choice, but fails instead of going on when 4 or more are missing.
- Loop picking "rest or []" for one case with `[s s]` and the ending: 13 bits more, and the end of the list would open it.

## Why it's flat
312 of the 512 combinations have 158 steps and differ by a bit or two. Moving the datum's chain, the walk, the redeemers check, the self argument (first, last, or `(\ s [s s])`) or the order of the two tests only moves the same lambdas and variables. The only things that change the count: headList and a second case for name and amount (-1 bit, +7.5 to run), chooseList for the ending (-1 bit, +1 step), one k for the datum's three openings (-3 bits, +10 steps, and only with the opener that hands k back).

## Checks
- `attack.py`, 12,000 cases (3,276 accepted, 1,558 with amount 0 or less): all 15 files above agree with the organiser's.
- `moves.sh --check`, 0 of 10,002 wrong: g-hit, g-hit-choose, g-in, g-maker, g-list, back, deeper. The other eight not run.
- `c3.py other`, 6,840 other uses all refused: g-hit, g-hit-choose, g-in, g-maker, back, deeper.
- Budget: worst measured of g-hit, g-in, g-maker, back, deeper is 13.0% of mem and 11.2% of cpu (200 outputs), the organiser's 34% and 21%. g-maker reads the value of every output, not only the maker's; 300 outputs to others is 3.2M mem, 1.3G cpu. Full 5,000-byte values at other addresses: `budget2.py`, see its output (g-maker the only one that reads them).
- `any.sh` not run on any of them: none is under the best, so nothing was handed in.

## Worth a machine search
`g-maker.src`, `g-in.src`, `g-hit.src` (other corners of the same plateau), then `g-hit-choose.src` (860). `deeper.src` for its trick.
