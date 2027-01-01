# Equality saturation for UPLC (Q137)

## What it is
An e-graph of **values**, not of code. A program is read in by running it on unknown inputs, so names, lets, helpers and case binders vanish. What stays is values, tests (`If`), list tests (`LC`) and loops. The cheapest program is then searched for over states: (value wanted, names in scope, values waiting on the stack, how often it runs). Names, sharing, eta, stack order and pulling things out of branches therefore need no rewrite rules: they are choices in that search. Every program printed was run on all of the judge's transactions; no rule is trusted.

Run it: `./run.sh NAME FILE.src --off eq --passes "rho,secs,secs per part,how many:.."` (through `slot.sh`; `./go.sh OUT CPU ARGS` does that). `--with F.tok` says whether another program is in the graph, `--show` lists steps the search never tries and bounds that are too high, `--outside` forbids work inside a loop that the start doesn't do there.

## Control (`ctl.sh`, start: owner 3,958, about 5 s of computing each)
| | measured |
|---|---|
| without the loop-as-branch rule, before the own-tag rule | 3,369.6 (485 bits): reaches 3,370 |
| the same, after the own-tag rule | 3,371.3 (480 bits): misses it by 1.3 |
| with the loop rule, before the own-tag rule | 3,348.8 (483 bits) |
| with both rules | 3,306.5 (478 bits): reaches 3,307 |

Two things to know about these numbers. The own-tag rule was **read off the 3,307 program** after `--with` showed that program wasn't in the graph, so 3,306.5 shows the engine can hold and find it, not that it would have discovered it. And the search prices bits, not whole bytes, which is why 480 bits lost to 485 bits (60 bytes against 61, but dearer steps).

## Rewrites moves.sh doesn't have (to check against its present state)
1. **Loop as a branch**: `[(\ s [s s L]) (\ s l (case l (\ x r B)))]` = `[(\ g (case L [g g])) (\ s x r B')]`, `[s s r]` in B becomes `(case r [s s])`. (From the coordinator.)
2. **Open a record by its own tag**, where the tag is always 0: `(case [#unConstrData c] (\ t fs (case fs (\ a r B))))` = `(case (case [#unConstrData c] #dropList) (\ a r B))`. Measured on owner f1: 3,391.9 -> 3,349.6 (490 -> 485 bits, 2 steps less, one dropList more).
3. **A test before a loop moved to the loop's end**: `(case T error LOOP)` = the loop with `(case T error unit)` at its end, and back.
4. **A loop's end taken out**: a loop that ends in `[g a]` = a loop that ends in `g`, with `a` waiting outside.
5. **Any end but unit is failure**: `(case l BODY error)` = `(case l BODY #headList)`, also `false`, or no branch at all.
6. **A test inside a value the rest can't do without**: `(case T error (case L B))` = `(case (case T error L) B)`.
7. **Don't name the tail**: `(case L (\ a r (case T .. [f r])))` = `(case L (\ a (case T .. f)))`. (From the coordinator.)
8. **A branch that returns a function** which eats what waits outside: `[(case x (\ a (case T A B))) w]` with A = `[#dropList 6]`. (From the coordinator.)
9. **A list's guard is free where its head or tail is needed anyway**: `(case l BODY error)` = `(case l BODY)`. (Probably known to moves.sh; kept here because the graph depends on it.)
10. **Kept from the search itself**: something solved with a name in scope that it doesn't use is solved without that name too. Without this the search never saw that rule 2 pays on f1.

Rules 3 to 6 come from reading the programs we have; I have no measured gain from any of them on its own. Rules 1 and 2 are measured (above).

## Results
| start | end | against our best |
|---|---|---|
| owner 3,958 | 3,306.5 (478 bits) | below 3,350 but not usable, see below |
| owner f1 3,391.9, with `--outside` | 3,349.6 (485 bits) | the same program as best-3350.src |
| secret 2,234 | 2,233.3 | the same program |
| escrow 10,289 | 10,288.6, nothing cheaper | no gain |
| escrow l7 10,341 | 10,340.6, nothing cheaper | no gain |

No find to hand in, so nothing went through keep.sh.

**How far each was searched** (`parts.sh`; a part is one state of the program; "to the end" = nothing cheaper exists for it in this graph, under the facts sampled):
secret 27 of 27, owner 3,350 **48 of 48** with 16 s of computing (`--outside`; 43 of 48 at the short setting), escrow 10,289 75 of 106, escrow l7 80 of 116. So 3,350 is the cheapest program in its own graph: these values and rules, one loop form, at most 4 values on the stack, no more work in the loop. The search prices bits, and 485 bits leave 3 unused in the last byte, so a program up to about 16 dearer before rounding could still win after it; that hasn't been searched. A gain on owner otherwise needs a rule or a value that isn't in the graph. The escrow parts not finished are the biggest ones, so for escrow this rules out small local changes and says nothing about another layout.

**3,306.5 can't be used.** It's the same design as the known 3,307: the info and the key are opened again for every signer. `batch.py owner` on best-3307.hex: **472 mismatches**, batches the organiser's contract can pay for and ours can't (up to 102.45% of the cpu). best-3350.hex: none (at most 77.45%). So 3,306.5 is a control and not a find.

## What breaks
- **It doesn't know about batches.** `--outside` only forbids work in a loop that the start doesn't do there. Always run batch.py on a find for a contract that searches the signers.
- **The lower bound is weak on big programs**: escrow is known to need at least 3,364 where the program is at 7,312 (code and steps without the fixed part). So from a poor start nothing is found, and only a start that is traced into the graph can be improved, part by part.
- **Reading in**: two-of-three 5,089 doesn't unfold (panic). Time-lock 4,996 is read in with a goal that's wrong on 73 transactions when its helper is kept. Shop 5,990 is read in rightly, but its test inside a value is floated out, so the program itself isn't found in its graph. Swap 6,321 and counter gave no answer in 10 s of computing. None of these five has been searched from its present best.
- **Order of guards**: every order of independent guards is its own form. Before guards on lists were dropped, time-lock went from 85 values to about 600.
- **Helpers that take a continuation** aren't found by comparing values. They have to be kept from the start (`kept:` in the output), so the engine can't invent or change one.
- **Whole bytes**: the search prices bits. It can pick 480 bits with dearer steps over 485 with cheaper ones, and the other way round.
- **Facts are from the judge's transactions** ("the tag is always 0", "this never fails"). They're good enough to search with and no proof: a find still needs the argument in words.

## If somebody goes on
Longer runs don't look like the thing that's missing for escrow (four passes changed nothing). In order: a stronger lower bound for big programs; reading in two-of-three, time-lock, shop, swap and counter; tests inside values as starting goals. Then for each contract:
`cd candidates/c3/x-f4d10f/saturate && cargo build -j 1 --release && ./go.sh OUT.out 280 NAME in/NAME-best.src --off eq --outside --helpers 2 --sinks 20 --passes 2.5,3,0.1,3:1.8,8,0.4,3:1.4,15,1,2:1.15,30,2.5,1`
