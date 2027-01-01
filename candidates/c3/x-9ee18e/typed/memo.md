# typed: a search over control skeletons that goes by the kind of every value (two-of-three)

1 January 2027, 15:05 UTC, STOPPED on purpose: the work is being wrapped up. Verdict: nothing under 5,000.375. The tool works, and the controls with step and start open pass (g668, u1 and u3 with the round too). Main together with step and start has not passed a control.

**Finished to the end:** everything in the two lists below, ksy-1-PSR-L, and 12 of the 18 "s as any function" groups: all six name orders on the u1 and the u3 build.
**Open:** the six g668 groups of "s as any function" (the first has 3,760 of 13,973 parts done after 4,000 s of CPU, the other five not started), ksy-3-PSR-L (not started with a state file), sky-g-PSR-L (409 of 13,831 parts).
**To carry on,** from this folder and without slot.sh in front:

    ./all.sh long2.txt

It passes over what's finished and carries on from state/. Since 1 January long.sh takes the slot for one 10-minute stretch at a time (stretch.sh) and goes to the back of the line. One stretch by itself was tested; going round a second time through the line was not, so look at long.log after the first 20 minutes. A part that needs more than one whole stretch starts from zero each time, so on one thread a very large part might never finish: if the number of parts stands still in long.log, run with SECS=1800 or on mains.
**First thing to do:** finish the six g668 groups on mains with the lid open. They cover the nearest right program (g668, 668 bits, 5,002.52) with the self slot used as a helper.

## Design

A program with holes is run on a few small cases, all at once. A hole is only filled when a case that must open gets to it and looks at its value, so the kind that's wanted (function, list, key, signer) is known and everything else is left out. Arguments nobody looked at stay open. Cases that behave alike run as one and split only at a comparison or the end of the signers. Partial programs are cut by a lower bound on bits and running cost. A finished program is then run on every order of up to 5 signers; the ones that fail are added to the small cases. Peak memory was 2.8 MB on one 13-million-node run (no table), with a hard stop at 1.5 GB in the program.

## The four controls, bin/v20, all finished

| program | open | limit | found | size |
|---|---|---|---|---|
| g668 | step, start, end | 5,002.6 | 5,002.49 | 39 million nodes, 7.5 s (v16) |
| u1 | step, start, round | 5,036.3 | 5,036.19 | 5 million, 0.9 s |
| u1 | step, start, round, hit | 5,036.3 | 5,036.19 | 9 million, 2.5 s |
| u3 | step, start, round | 5,074.3 | 5,074.14 and the better 5,063.88 | 41 million, 7.5 s |
| n1 | hit, end | 5,063.2 | 5,063.09 | 0.3 million, 0.1 s |
| n1 | hit, miss | 5,063.2 | 5,063.09 | 12 million, 3 s |
| n1 | step, start | 5,063.2 | 5,063.09 | 152 million, 37 s |
| g668 | step, start, round (with end) | 5,002.6 | 5,002.49 | 62 million, 17 s (v21) |

sweep.py cuts every subterm, and every pair, out of seven known programs: 928 found again, 0 missed, 325 ran out of their one second and say nothing.

## Under 5,000.375: finished, nothing

- g668 with step, start, end open; u1 with step and start; u1 with start and main; u3 with step and start; n1 with hit and end; n1 with hit and miss.
- The option opened round the step, main as in u1 or u3, with step, start and round open, and again with the hit open too: all six orders of the names. 2 to 13 million nodes each.

- The same with main outside the step, as in g668 (step, start, round, hit open): all six orders, 117 to 122 million nodes each.
- n1 with hit and outer step (374 million nodes), hit, end and outer step (503 million), hit and named round (116 million).
- With step, start and round open, g668 and u1 kinds, all six orders, the limit raised to 5,030: g668 is the only program there is. n1 with hit and end, or hit and miss: none under 5,030.
- A forced builtin named once (measured on g668 with check.sh, all exact): #headList 5,046.52, #dropList 5,097.44, both 5,141.44. It adds 11 bits for #headList and the running cost stays the same.

These count only within the class: one comparison (key first), tx and r not usable, at least 12 comparisons in the scored runs (8 for n1), at least 10 steps between comparisons, and for the second group s is the walk itself or the step, step and start at least 76 bits together, the round at least 73 and using s twice.

## Long runs

bin/v25 with --state FILE writes down every finished part and carries on from there. Checked (ctl25.sh): u1 with step, start and round (4,194 parts), g668 with step, start and end (13,013) and the finished ksy-3-PSRH (4,149) give the same finds and the same parts on 1 thread, on 5, and after kill -9 with half a line left in the file; the killed runs agree to the node. The 1.5 GB stop counts the whole process, so all threads together.
long.sh NAME UNDER ARGS runs one search to the end in stretches of 10 minutes (5 threads on mains, 1 on battery); all.sh does a list. The versions from before 1 January, which held the slot from start to end, are in old/.

| group under 5,000.375 | parts | nodes | CPU | result |
|---|---|---|---|---|
| ksy-1-PSR-L | 4,810 of 4,810 | 4.36 billion | 57 min | FINISHED, nothing |
| sky-g-PSR-L | 409 of 13,831 | over 2.7 billion | over 43 min | OPEN; parts are very uneven (biggest 351 million nodes), so 15 CPU hours is only a guess |
| ksy-3-PSR-L | 345 of 4,594 in an old run without a state file | 1.5 billion | 19 min | OPEN, starts from zero; guess 4 CPU hours |

s as any function (--kind n=L only):

| group | limit | result |
|---|---|---|
| ksy-3-PSR, s used twice | 5,000.375 | FINISHED, nothing, 9 million nodes |
| ksy-3-PSRH, s used twice | 5,000.375 | FINISHED, nothing, 29 million |
| ksy-3-PSR, s used twice | 5,100 | FINISHED, 5 right programs, best 5,063.88 (known), 117 million |
| ksy-3-PSRH-1s, ksy-1-PSR-1s | 5,063.95, 5,036.3 | controls: found 5,063.88 and 5,036.19, then cut off |
| sky, kys, yks, syk, ysk and ksy, each with -3-PSRH-1s and -1-PSRH-1s (12) | 5,000.375 | FINISHED, nothing; 31 to 705 million nodes, 26 s to 11 min of CPU |
| ksy-g-PSRH-1s | 5,000.375 | OPEN, 3,760 of 13,973 parts, 5.0 billion nodes, 67 min of CPU, 0 right |
| sky, kys, yks, syk, ysk with -g-PSRH-1s (5) | 5,000.375 | NOT RUN; by the first one, several CPU hours each |

It wasn't split by the size of s: the groups are small enough whole.

Sizes of what is still untouched, guessed from the first 1 to 5 percent of the parts: main with step and start (fg-PSM about 2.5 CPU hours, fu-PSM about 2); main with step, start and round (ksy-1-PSRM about 14, ksy-g-PSRM about 100); n1 with hit, step and start (N-HES about 7), n1 with hit, round and step (N-HRE about 15); two comparisons with --eqs 2 --glue 0 (under an hour each, but --eqs 2 has no control yet). The whole program open (all.t): not one part of 4,850 in 14 s, hopeless.

What the names mean: ORDER-BUILD-OPEN. ORDER: x n = k, s, y. BUILD: g = step outside main (g668), 1 = the option opened round the step (u1), 3 = the same with main as in u3. OPEN: P step, S start, R round with the end, H hit, M main. -L: no least sizes stated at all, s need not be used. -1s: s used at least once, step and start at least 76 bits, round at least 57.

## Counted by hand, not run

- Signer first ([#equalsData y] made once and handed round): turned back into the plain form it has the same bits and at most two steps more per comparison, less two per signer: about 32 at most. So a plain search up to about 5,033 covers it. For s as the walk itself or the step that has been done to 5,030 only.

## Withdrawn: every search result from before bin/v20

j1.log and j2-BAD-BOUND.log don't count, nor does any "finished, nothing" noted before 16:25: the tool cut off right programs. Six faults, all shown by controls that failed: (1) a comparison was charged at its start but counted at its end, so runs waiting on an open argument paid twice; (2) the steps fetching its arguments were charged and still owed; (3) --glue and --first were both owed before the first comparison; (4) bits of missing uses, a hole's least size and "needs one more step" were added up though the same bits can serve all three; (5) a missing use was priced at 16 bits, but as the nil branch of a case already there it costs 13; (6) templates naming a macro could never be satisfied, so all of gt.py's searched nothing.
