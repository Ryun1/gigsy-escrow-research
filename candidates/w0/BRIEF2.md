# Round two of the W agents: restructuring moves (29 Dec, from 02:10 UTC)

Read `candidates/w0/BRIEF.md` (rules, tools, traps), `candidates/x11/TOOLBOX.md`, `inbox/r2-coordination.md`, `inbox/r2-report-370e7f.md` and `inbox/Q53-y1.md`. BRIEF.md's rules hold, except the stop time: here it is 04:30 UTC.

## Why
The best exact program is 11,038 (`candidates/x0/base-11038.src` = c11 = snap5). Under 11,000 needs about 7 real bits or 6 steps. The real goal is **under 10,900**: about 30 bits.
Two earlier leaps came from JOINT changes: neither half is cheaper, or even right, alone. Y2's optimiser makes small edits and misses three of five planted programs of that kind. So no earlier "nothing found" covers them.
Three separate list searches are needed (inbox/Q92-w11.md): don't try to drop one.

## The moves (each keeps the program well scoped, each may be several places at once)
1. Put a value to wait: a named value becomes an argument that later code receives from the spine, or the reverse.
2. Move a check to another consumer: `case X [..]`, `#headList`, `#tailList`, `#chooseList`, `#ifThenElse`, `#dropList`, a constr or constrData field, or a branch applied to more arguments than it names.
3. Swap a constant, name or check for a leftover that always has that value ([] after the datum, `[None]` after the lower bound, tag 0, `fields`, `rest`), and the reverse.
4. Change a function's argument order together with every call.
5. Move an application, a lambda or a case into or out of case branches (all branches at once).
6. Name a repeated part, or write a named part back in place; eta-reduce and eta-expand.

## Starting points
`candidates/x0/base-11038.src`, `candidates/y0/mix/h/c10.src`, `candidates/x8/e1.src`, `candidates/w11/a10.src`, `candidates/w8/q87-a-shared-test.src`, `candidates/x9/q-r1-ite.src`, `candidates/public/r2-kenerik-11206.hex`.

## Honesty rules for a search
- A control comes first. Entry exam: `candidates/y0/mix/plant/src`: p3 must reach c10's price (11,047) and p5 must reach e1's (11,091). p1, p2 and p4 should reach c10 as well. An "empty" result counts only if p3 and p5 pass with the same settings.
- Say what was searched: starting points, depth, how many programs, what was cut off, and by what rule.
- Prices from `run.sh price` decide, padding included. Search on the smooth price (5.5 a bit + run time), as padding moves in jumps.
- Send anything exact under 11,038 to the orchestrating session at once, by finishing a tool call and naming it first in your final answer; screen it with `run.sh fast`, then `run.sh check`, then `candidates/y1/trap2.py`, `candidates/x1/trap_refscript.py`, `candidates/x10/witness.py`.
