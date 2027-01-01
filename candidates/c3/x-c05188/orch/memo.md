# Putting a cut check back (session c05188, 31 December 2026)

**14:10 UTC: every row below is weaker than it says.** The tool never branched on a given or kept piece inside a larger part, and every run here gave it a piece. f46f26 fixed that, the depth of a piece's own lambdas, and missing cases with more than one redeemer, by 14:17; `redo.sh` repeats all of them, controls first, into `redo.log`. Use that log, not this table.

Tool: `coord-f46f26/repair/run.sh`. It needs `--room` as large as the check, or it drops the repair without a word. `repair.py red|addr|amt` and `tlrep.sh` make the runs; logs `repair-*.log`.
Runs: `--room 480 --slack 24`, the check (or the redeemers map) as a ready piece, whole parts of 4 to 34 bits (time-lock 40), then one piece kept with 4 to 20 (24) bits rebuilt.

| Check cut out | Layouts | Result |
|---|---|---|
| one redeemer | four swaps, two shops | nothing under 6,229.1 or 5,934.6; whole parts complete, all but 2 of the kept ones |
| address | the same six | nothing. Two pieces kept, 4 to 26 bits rebuilt (`rr.sh`, `repair-k2.log`): about 8 in 10 parts complete. Controls passed: 5,934.68 and 6,229.18 found again |
| amount | all six | **not covered**: with the right piece and two pieces kept, the control finds neither 5,934.68 (limit 5,936) nor 6,229.18 (limit 6,230). Reason unknown: on the shop the region that holds the answer finishes with 11 solutions, all thrown out later |
| time | best-4996, t-context-twice, t-fields-named | nothing under 4,995.1, complete |

Controls: swap-loop without the redeemer check gives 6,229.18 in two places at a limit of 6,235; best-4996 without the time test gives 4,995.64 at 4,996.
The piece is one fixed term, so a check written differently, or split over two places, isn't covered.
