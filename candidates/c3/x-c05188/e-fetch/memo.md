# Escrow: from the context to the values (session c05188, e-fetch, 31 December 2026)

**No find.** With best-10174's own helpers (O and W) and its last step, no order of opening the planner covers is shorter than 1,463 bits, and the 15 orders that tie cost the same to run. The fewest bits with other helpers is 1,456, at 190.9 more run.
**Nearest: `d6-J1.src`, on e-pairs' d6b: 1,457 bits, 10,233.47, 0 wrong of 17,418.** It wins with 2 bits less and 16.5 less run (1,455 allows 2,077.0). d6b itself is nearer in price (10,182.00, 1,460 bits).
"Measured" is check.sh (14,046 cases) or price.py on the two scored paths; "planned" is the planner's bits, not built. No verify.sh, no full check.

## 1. Who uses what
Uses are places in the program. Run of the whole: award 2,662.6, refund 1,405.0.

| Value | Award | Refund | Used by | Could the name go? |
|---|---|---|---|---|
| inputs | 1 | - | own value's search | no: it comes first and is used deepest |
| transaction from field 1 | 2 | 1 | outputs; `[#dropList 6 tx]` | no, two uses |
| context after the transaction | 1 | 1 | `case` for the redeemer | only with a helper for `case l k`: 46 bits, saves 6 a use |
| redeemer | 1 | 1 | opened once | the same |
| its tag, its fields | 1 each | 1 each | what the path gets; which path | no |
| list with the info; list with the optional datum | 1 each | 1 each | `case` | as above |
| own reference | 1, read once an input | - | input test | no |
| poster | 2 | 1 | signers; "winner isn't the poster" | no |
| rest of the datum | - | 1 | deadline | no |
| bound | - | 1 | start | no |
| closed flag, as a list | 1 | - | end of the payment | constant instead: +83 (e-rows) |
| signers and what follows | 1 | 1 | signature, redeemers | no |
| winner / after the winner / key's tag | 2 / 1 / 2 | - | payment, key | no |
| four leftovers (three [], the upper bound) | 0 | 0 | nobody | 4 bits each, and nothing eats one for less |

So only the poster, tx, the winner and the key's tag are used twice; every other name is one lambda and one variable, 16 bits.
What only one path needs is already opened only there (start, deadline, winner, outputs). Each opening left on the shared part serves both: the range gives the bound to one and the flag to the other, the info gives the datum to both.

## 2. The planner (`plan3.py`, `orders3.py`, `near.py`)
A shortest-path search over (names so far, values waiting on the stack). Steps: name the top value; O or another helper on it; by hand `case` on any list or record that can be written from the names; a `let`; #dropList by a number or by the tag; #sndPair. In the last step each value is written the shortest way from what is named. So it covers orders (range first, redeemer last, tx opened last), the opening inside a branch (same bits, wherever it stands), and one drop serving two needs.
It takes best-10174's W, payment and last step as given. Controls: it finds 10,173.78 and n9's 10,194.55 as the best for {O} and {O, N}, and ownvalue/f1's -4.

| Helpers (o-*.src) | Bits | Award / refund | Price | Wrong | The order |
|---|---|---|---|---|---|
| O | 1,463 | 2,662.6 / 1,405.0 | 10,173.78 | 0 | live; 15 orders tie, nothing else within 5 bits |
| O+N | 1,462 | 2,683.4 / 1,425.7 | 10,194.55 | 0 | n9 |
| O+FO | 1,459 | 2,744.8 / 1,487.1 | 10,255.95 | 0 | FO = `[O (\ h _ h)]`, "first field", for the key and the start |
| Os+N | 1,459 | 2,792.1 / 1,510.3 | 10,291.22 | 0 | opener by #sndPair |
| **Os+FO** | **1,456** | 2,865.6 / 1,583.8 | 10,364.70 | 0 | both; the fewest bits found |
| O+D | 1,471 | 2,745.7 / 1,488.0 | 10,300.86 | 0 | D opens two deep: context and tx, option and datum, range and lower bound |
| O+F | 1,479 | 2,704.1 / 1,446.5 | 10,303.32 | 0 | first field, opened by hand |
| O+M | 1,479 | 2,766.5 / 1,508.8 | 10,365.64 | 0 | M opens the head of a list: info and option without names |
| Od+N | 1,482 | 2,759.9 / 1,410.2 | 10,357.04 | 3 | opener drops by the tag, so info gives the datum at once; the award opens info again for its own reference |
| Od+F | 1,483 | 2,794.5 / 1,431.0 | 10,384.74 | 3 | the same, F for the own reference |
| O+E | 1,485 | 2,745.7 / 1,488.0 | 10,388.86 | 0 | E opens a list's head two deep |
| J+F | 1,519 | 2,776.7 / 1,518.2 | 10,595.46 | 0 | J hands over two fields and the rest, no O |
| O+J | 1,531 | 2,814.8 / 1,535.5 | 10,711.11 | 0 | J saves 59 on context, info and datum, costs 129 |

The three wrong ones of Od are honest cases with a datum of tag 1 or 3, outside the promised shape (as in escrow2's fd).
Od+N reads the own reference again for every input, so it would need a batch check as well.

Checked against 14,046 cases, FO's two against 17,418 (the case file grew at about 15:25 UTC).

**Any helper at all** (`helpers.py`, `anyf.py`). Generated: every helper that takes "what comes next" and the top of the stack (a record or a list), may take the list behind it too, and is made of `case`, O, #dropList by the tag, #tailList and names. Kept: those that hand over no value twice or beside something taken from it, and at most three lists. Beside O:
- all 404 for records up to 100 bits, and the first 278 of 325 for lists (sorted by size; the 47 missing are 98 to 100 bits): **none brings the program under 1,463**. The best floors are M 1,463 (really 1,479), M three deep 1,469, D 1,471.
- all 276 sets of O, Os or Od with up to two of thirteen named helpers (`least-012.txt`), and the first 100 of 1,965 sets with up to three (`least-part-aa.txt`): nothing under 1,459.

## 3. On d6b (10,182.00, 1,460 bits, run 2,042.0)
| File | Bits | Run | Price | |
|---|---|---|---|---|
| d6-O | 1,460 | 2,042.0 | 10,182.00 | the planner's best with d6b's last step is d6b's own order |
| d6-O+N | 1,459 | 2,062.8 | 10,202.78 | |
| **d6-J1** | **1,457** | 2,093.5 | 10,233.47 | J = `(\ d _ [#unIData d])`, "first as a number", named: d6b already has it once for the deadline, and `[O J bnd]` is the start, 44 bits for 67. Award +20.8, refund +82.2 |
| d6-O+FO | 1,456 | 2,124.2 | 10,264.17 | |
| d6-Os | 1,457 | 2,138.7 | 10,278.68 | |
| d6-J1s | 1,454 | 2,196.2 | 10,292.19 | J1 with the #sndPair opener |
| d6-O+D | 1,468 | 2,125.1 | 10,309.09 | |
d6-J1 is d6b but for the start's reading: no start gives `(case [] ..)` without a branch, as before, and only under tag 1.

## 4. By count only
| Idea | Bits | Why it loses |
|---|---|---|
| all fields of a record handed over one by one by a loop, so no leftovers, no drops | about +25 | and the transaction's 16 fields cost some 1,000 a path |
| bound opened by O on the shared part, with a second branch for no fields | +25 | the branch `[k fs fs]` is 45 bits |
| own reference from the redeemers map (one entry, `Constr 1 [own]`) with Od | more than Od+N | pair and record to open, against info alone |
| closed flag from donation or treasury | - | wrong: a transaction may carry them |
| [no datum, no script] from a range without a start (the same Data) | - | wrong: an award may have a start |
| our input known by its address, datum or being a script | - | wrong: native scripts, and a wallet output with the same datum |
| the leftover [] eaten by a builtin | - | a lambda is 4 bits, the shortest builtin 11 |

## 5. What would have to change
- Fetching alone doesn't give 8 bits: two deep, list and two-field helpers save 16 to 59 bits and cost 56 to 129.
- What pays is a last step that uses the same small reader more often. "First field" (FO) saves 24 a use and "first as a number" (J) 23; a third use of either at no extra bits would reach 1,440 or less.
- d6-J1 lacks 2 bits and 16.5 of run. Open parts: the winner's credential (52) and the three N's.

## Not checked
- verify.sh, large batches, other purposes, a blind attack, on anything here.
- Helpers over 100 bits, the last 47 list helpers, 1,865 of the 1,965 sets of three (stopped: the Mac was overloaded), a helper instead of O except those in the table, two generated helpers together.
- Other forms of W, the payment and the last step: the planner takes them as given.
Superseded scripts left in the folder: plan.py, plan2.py, orders.py, orders2/4/5.py, any.py, any2.py, any3.py, p.py; part-* and rest-* are lists of sets, empty .txt files are stopped runs.
