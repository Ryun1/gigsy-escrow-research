# Counter, blind design
Every price is from `moves.sh --check`; every file listed was right on all 10,002 test transactions. Best: `l12.src`, 8,112, 1,021 bits, 269 steps.
I read none of the files on the "do not read" list. I listed the file names in `lab/c3/work/` once and opened only `counter.json` there. keep.sh showed me nothing of our best file.

| File | Price | Bits | Structure | Why it won or lost |
|---|---|---|---|---|
| l1 | 9,786 | 1181 | One walker with a state for both lists. A match turns the state from a handler into unit; a second match applies unit and fails; no match returns a function, which is refused | "Exactly one" costs nothing extra. Fields opened clumsily |
| l2, l2b, l2h | 9,339 / 9,557 / 9,270 | 1128 / 1160 / 1133 | The walker is the branch of a `case`, so it takes key and leftovers straight from a field list | Saves the lambdas at both uses |
| l4, l4d, l4h | 9,274 / 9,260 / 9,232 | 1153 / 1156 / 1158 | l2 with fields opened by hand in the loop | Faster, longer: small gain |
| l5, l5i | 9,146 / 9,195 | 1131 / 1156 | Helper on an item, not on a list | Better |
| l6, l6b, l6bn | 8,843 / 8,814 / 8,783 | 1095 / 1089 / 1084 | `case l (\h ..) k`: the case itself applies the loop to the tail | Saves a lambda, an application and a variable, in the loop |
| l7, l7n | 8,608 / 8,578 | 1113 / 1108 | A match leaves the loop and its handler gets the rest. Inputs drop it, outputs walk on with state unit | 24 bits longer than l6bn, 34 steps and one equalsData fewer |
| l8 | 9,264 | 1154 | No handlers: a function returns the match's leftovers | Values have to be bound again at each use |
| l9 | 9,043 | 1116 | Fold from the right. An empty rest is the function I, a match gives unit, and the datum check uses "the rest" where it needs I | Neat, but walks every input |
| l9b | 8,708 | 1120 | l9 with early exit | 12 bits over l7n |
| l10 | 9,270 | 1107 | Lockstep: one comparer for address and value; a mismatch walks on and ends on a function | Shares the comparison, but each of three walks starts with a dummy equalsData |
| l11 | 8,221 | 1037 | l7 with `J k x` (k gets the first field of x and the rest), k first | 71 bits off: most lambdas over x disappear, even the script's own |
| **l12** | **8,112** | 1021 | l11 with the walker bound behind J: `[W x k list]` | 16 bits off |
| l12b | 8,185 | 1017 | l12 without sharing `[W o]` | 4 bits off, slower |
| l12c | 8,155 | 1028 | l12, redeemers' tail checked with a case | 7 bits more |
| l13 | 8,174 | 1017 | The redeemers' tail goes through the walker too, so one walker serves three lists | 4 bits off, 10 steps more |
| l14 | 8,317 | 997 | l12 without early exit | 24 bits off, but the change input is walked |

A byte is only saved at 1,015 bits, so l12 needs 6 bits less for the next 44. Not found by hand.

## Why l12 should be exact (full check not finished)
- **One script**: the tail of the redeemers has to be empty, or it's an error.
- **Only a spend**: the first field of the script info has to equal an input's reference. A policy (bytes), a certificate or proposal index (a number), a credential or a voter (one field) never does. The input walk then ends on its handler, a function. A V3 script has to return unit, so that's refused.
- **Datum**: the second field of the script info is opened. None has no fields and fails. A hashed input datum works as in the organiser's, because it isn't read from the input.
- **Exactly one output**: the first output at our address goes to the handler. The rest is walked again with unit as the handler: another match applies unit and fails, the end gives unit. No match at all ends on a function and is refused. List length doesn't matter.
- **Value and datum**: equalsData on the whole value. The output's datum has to hold a number exactly one higher: no datum has no field, a hash is bytes, and both fail. The reference script isn't compared, as in the organiser's.
- **Redeemer**: never read.

## Worth passing on
1. An opener with the continuation first: `J k x`. Compositions like `[J [J F]]` need no lambda, and `case list [J k]` opens the first item and passes the tail on.
2. A match that leaves the loop with the rest of the list. "Exactly one" is then a second walk with unit as the handler.

## Not finished
- **The full check never ran to an end on l12.** I ran keep.sh once. It waited, then was stopped from outside (exit 143, not by me), gave no verdict and added no line for l12 to finds.tsv. I didn't start it again: load was 171 and several keep.sh runs were waiting. any.sh was never run on any file here. So "exact" rests on the 10,002 quick tests and the reasoning above.
- **No longer blind from 18:50 UTC.** Listing the running processes to see what had happened to keep.sh printed another session's command, with part of the atlas folder's memo: idioms, prices, and a counter at 8,045 (`atlas/cw5.src`) that it says uses the walker from this folder. All designs here were finished before that, and I designed nothing after it.

## Correction by the orchestrator, 30 December 19:06 UTC
The counter kept at 7,937 is session 0d26ba's `counter/w-0d26ba/W01.src`: same design and price as `planner/cl1.src`, terms in another order. W01 passed the full check. cl1 itself passed only `--check` (0 wrong of 10,002). Any summary saying cl1 passed the full check is wrong.
