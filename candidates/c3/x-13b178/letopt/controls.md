# Controls, written before the search was built or run (31 December 2026, 14:10 UTC)
Looked at the files first. Two of the three named steps aren't sharing steps, so a fairer one stands in.
- (a) as named: 6,822 -> 6,321. The two differ in the way to the datum (6,822 goes through `second element as a record`, 6,321 through #tailList), in the loop (named list against the branch of case) and in the end. No sharing step turns one into the other. Fairer (a'): 6,321 with `o` written out at every opening; pass = `o` and 6,321's own price or less. The run from 6,822 is kept as a report, not a pass mark.
- (b) as named: 5,446 -> 5,116 swaps the loops (keys inside signers against signers inside keys), Data for bytes, and three named keys for a list. Not a sharing step. Fairer (b'): the live 5001c with its starter `v6` (a helper with a hole that takes the loop) and its named search `v7` written out; pass = 5,000.38 or less.
- (c) escrow with W and O written out, two names at once; pass = 10,173.78 or less.
- (d) added: counter 7,721 with J and W written out, two names at once; pass = 7,720.39 or less.
"Written out" is done by the tool itself (knots kept), and it's told nothing about the helper.

## The three faults found in refill, checked against this tool (14:30 UTC)
The tool shares no code with refill.
1. No `case` on a kept piece inside a larger part: not this fault, but a like one. `push` (moving a name past a `case`) didn't move past a `case` on a kept name. Fixed about 14:12 UTC, before the first control gave a result.
2. A 4-bit piece standing in for false, unit or error: not there. Nothing stands in for a constant, and a name costs its real 12 bits.
3. A refused transaction with several redeemers never becoming a sharp test: not there. A program is judged on the whole transaction (all its runs together, right if one refuses), on every stored case, and nothing is judged run by run.

## A fault of this tool's own (found 14:30 UTC, being fixed)
The estimate, not the judge, was wrong in three ways: a step missing for each extra parameter; a builtin's run cost lost when its last argument is left off (fixed about 14:15 UTC); and since that fix a check worked out once outside a loop is still charged once a round. The last hides sets, W and O on the escrow included, from the 14:15 version on. So control (c) must be run again with the final tool, and no "nothing" counts before that.

## Final tool (14:34 UTC): two more faults of its own, found by the controls and fixed
- The limit used to skip sets counted each name's saving alone, plus what a pair saves in each other's text. Two names can also open the way for each other in the program itself (W and O do), so the right pair was skipped. Now every pair is worked out, so 2 names are complete. For 3 and more, the limit has a 1,000-lovelace margin for what three do together; 40 lost control (d), and 300, 1,000 and 2,500 gave the same answers on counter and escrow.
- Controls run again with that tool (full writing-out, nothing said about the helpers): (a') 6,320.40, (b') 5,000.38, (c) 10,173.78, (d) 7,720.39: **all four pass**. (a') takes 1 name, (b') and (c) 2, (d) 3.

## Second search, `--reshare` (14:43 UTC, named before running it on the escrow)
A change to the shared program (every move of tools-b87ff1's search, helpers' own text included), then everything written out and shared again the best way. The plain search over changed cores (`--climb`) can only change one copy of a helper, so it only covers the glue: 442 right forms round 10,174, nothing.
- (e) escrow 10,205 to 10,173.78 or less.
- (f) escrow 10,289 to 10,205 or less.
Both steps are other sessions' finds, and I haven't looked at how they were made beyond the program texts. If one isn't reached it says how far this goes, not that nothing is there.
