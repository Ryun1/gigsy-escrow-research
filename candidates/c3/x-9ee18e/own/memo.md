# The leftover tail as the dummy (session 9ee18e, orchestrator, 31 December 2026)
Two-of-three. fuse's unit trick (`(case unit X)` is X) crossed with blind1's spare tail (`case LIST (\ x ..)` with one lambda leaves the tail on the stack).
In e2u the outer step `E = (\ h _ m (case m [(case KEYS h) h]))` needs a dummy for `_`. Opening the option with `(case OPT (\ o [E B]))` puts its empty tail exactly there, and naming o makes the keys 67 bits inside E.
All measured with check.sh only, 0 wrong of 10,003.
| File | Price | Bits | Run | What |
|---|---|---|---|---|
| u1 | 5,036.22 | 669 | 1,252.2 | e2u with the tail as dummy. Needs 6 bits less (663 allows 1,260), or 36 less run at up to 671 bits |
| u1b | 5,035.80 | 699 | 1,075.8 | the same on bytes: 36 less run at up to 703 bits |
| u3 | 5,074.17 | 651 | 1,378.2 | no unit: `w = [E B tail]` takes a list, main is `[w [w S]]`, the keys are opened twice. Needs 4 bits and 30 run less (647 allows 1,348), 12 bits less (639 allows 1,392), or 74 run less for 4 bits |
| s3, s3b, s1, s1b | 5,138, 5,123, 5,153, 5,138 | 651, 681, 669, 699 | | u3 and u1 with keys outside: more comparisons and the end of a list reached in scored runs |
| u2 | 5,196.83 | 688 | | tail of [redeemer, purpose] as the dummy: a second walk to it costs 19 more |
| u4 | 5,182.94 | 669 | | everything under the option, tail swallowed by main |
u5 is a broken try (refuses 4,723).
By hand, what's left in u1: `_` in E (4 bits), `unit` with its application (14), w's binding (8) and uses (24), the wrapper (18). A scalar and a dummy together from one `case` would save the 14: #unConstrData gives them in the wrong order (tag first).
Not checked: people.mjs, batches, any search.

## Around u1design/n1 (all 0 wrong of 10,003, none useful)
After a hit, go on with the same signer on the later keys and let the end of the keys fetch the next signer; the spare tail t counts the hit, so no retry is needed. It is small but the keys are dug out twice and 17 comparisons run instead of 8.
| File | Price | Bits | What |
|---|---|---|---|
| g1 | 5,714.54 | 658 | rest of the walk named once, `[(\ v (case EQ v (\ m t [v m]))) [(case n h E) h y]]`; v is run before the comparison |
| g1b | 5,625.91 | 688 | g1 on bytes |
| g2 | 5,715.68 | 674 | the walker without its signer named, so nothing runs early |
| g3 | 5,812.61 | 674 | g1 with the rest of the signers as a fifth name |
g5 is n1 again (control, 5,063.12).
