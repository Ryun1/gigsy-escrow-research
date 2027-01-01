# The owner's three spares (red team, 30 December). No hole found in any

`spares.py` (20 seconds) does everything; output in spares.out. 9,298 contexts, 7,107 possible, 408 of those opened by theirs, all four programs on scalus; each spare: 0 holes, 62 impossible contexts that differ. Mutants (engine.py, all contexts): j 12 of 12, n 14 of 14, c3 12 of 12.

All three share 3,350's opening: `#dropList` by info's tag leaves [Option] for a spend, [policy] for a mint, [] for the rest.
- **j**: `(case X (\ d n s x r ..))` gets d and n and is then the loop itself. [] fails there, before the loop. The policy (bytes) fails at unConstrData in the first turn, no signers fail at `case`. n is never used.
- **n**: `(case X (\ d LOOP))` gives LOOP's result the tail of X. LOOP can answer one thing only: a hit's `(\ n unit)`. A turn that misses goes on with both arguments in hand or fails, so no half-applied function comes out. The tail is [] for every spend (two fields, tag 1). Whatever stood there would be dropped unread, as in 3,350.
- **c3**: the key is read before the loop, as bytes. Nothing but a spend with a datum gets that far: [] fails at headList, the policy at unConstrData, None at headList of its fields.

Budget, exactly linear up to 250 strangers before the owner, strangers after cost nothing:
| | one lock: mem, cpu | a stranger before the owner |
|---|---|---|
| theirs | 19,027, 6,048,007 | 3,130, 903,053 |
| j and n (as 3,350) | 6,469, 2,833,961 | 1,965, 1,528,118 |
| c3 | 7,165, 1,966,070 | 1,533, 289,197 |

j and n: owner locks alone are safe (at most 78.9% of the cpu), dearer in cpu than theirs from 6 strangers, so 3,350's gap beside heavy foreign scripts stays. c3: both parts are under theirs in both, so no batch or mix can fit theirs and not c3.

Not covered: a real node, eras after Conway, locks judged together.

# Added later: owner 3307c, time-lock p3, two-of-three k4. No hole found but 3307c's known batch gap
Outputs: b3307c.out, p3.out, k4.out, k4-missed.out (b3307c.py, p3k4.py, k4-missed.py).
- **3307c**: 3,307 with the loop taking itself last. Reads the datum in the loop, so [] or a policy fails in the first turn, and no signers at `case`. Same costs and the same 472 failing pairs of locks and signers as 3,307: fewest locks 47 (105 signers), fewest signers 68 (72 locks). One lock with 123 signers takes 2.5% of the budget.
- **p3**: o = `\ k x`: open record x, drop fields by its own tag, give k the first and the rest. info, Option, datum hand K2 the owner, [opens], [] and []. A mint's policy fails at unConstrData, [] (None and the other purposes) at `case`. Range and lower bound hand KK the kind, [closed], [upper]; `case false` gives headList, which takes the range's leftovers, the first of them the signers. No start fails at headList. Dearer in cpu than theirs from 13 strangers.
- **k4**: 5,089 with a delayed error as z after a miss. A second miss applies it to a key, which fails, so nothing is endless. Every part of its cost is below theirs.
- k4's mutants missed: "a second miss allowed (z = g again)": the extra try can only reach k3, whose hit answers [], and the second search fails on []. "Last field, whatever the purpose": as for 5,089. Neither differs on a possible context.
