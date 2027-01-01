# The escrow's checks, cut out and put back (session c05188, 31 December 2026)

What each check of best-10174 (10,173.78, 1,463 bits) really costs. `cuts.py` writes the programs, `check.sh` priced them; wrong answers out of 14,046, all of them let out.

| Cut out | Price | Bits | Wrong | The check costs |
|---|---|---|---|---|
| poster's signature | 9,812.12 | 1,439 | 559 | 361.66, 24 bits |
| winner isn't the poster | 9,991.12 | 1,434 | 72 | 182.66, 29 bits |
| deadline | 9,925.76 | 1,417 | 113 | 248.02, 46 bits |
| the whole payment | 7,405.03 | 1,057 | 1,784 | 2,768.75, 406 bits |
| nothing after the winner | 10,173.78 | 1,463 | 105 | 0 |
| redeemer's tag (9ee18e's UNSAFE-1448-T) | 10,155.37 | 1,448 | 32 | 18.41, 15 bits |

Not cut: one redeemer (f46f26 has it). The value alone can't be left out: the whole output is compared, so it's in "the whole payment".

Repairs: `e.sh`, log `real.log`, with coord-f46f26/repair after its third fix. Controls under 10,173.9 passed for signature, poster, deadline, payment and extra: each finds 10,173.781 again.

**Tool changes:** the repair tool got a larger table at 14:35 UTC and second branches inside loops at 14:39. `rerun.py` repeats every run older than the tool; only `rerun.log` and what real.log ran after 14:39 count.

## State at 15:15 UTC, 31 December
- real.sh stopped after "extra t2" (its sets on the live frame were mostly done; `tag` with two kept pieces wasn't). rerun.py, nfam.sh and sopen.sh never started: their starts belong to the live frame, and d6b (x-c05188/e-pairs) is a nearer one. So the runs in real.log made before 14:39 rest on the older tool and count as weak.
- floor.log: UNSAFE-floor (the live frame without the tag, 10,124.67), tool of 14:39, under 10,173.7: whole parts to 42 bits and one kept to 22 complete, larger ones partly: nothing.
- two.log, two3.log: two-a, two-b, two-t, under 10,173.7: whole parts to 48, one kept to 30, two kept to 36, three kept to 28, all complete: nothing. Control passed on two planted steps.
- d6n.log: the wrong neighbours of d6b (d6b-n4, d6b-n3, d-single), under 10,173.0, tool of 14:39, control passed at 10,182.004: nothing. Per-run counts of complete parts are in the log; the larger parts are only partly searched. Growth limit 24 bits, see below.
- **Limit of every e.sh run:** `--slack 24` lets a part grow by 24 bits in the search (a given piece counts as 4). A start under 1,431 bits may grow by more and still win, so "complete" leaves the last bits open for: d6b-n3 (rerun with 34, n3s.log), d-single (f46f26 runs 25 to 33), and on the live frame no-deadline (1,417) and no-pay (1,057).
- share.log: d6-J1, d6-O+FO and d6b-n (right variants of d6b with one shared helper), under 10,173.0, up to 7 bits of growth: nothing. d6-J1 and d6-O+FO: whole parts to 56, one kept to 40 (3 of 180 regions open on d6-O+FO), two kept to 30. d6b-n: two kept to 30 only, the rest is f46f26's lane. No control of its own in this run; the same tool passed on d6n.sh and on planted steps before.
- n3s.log: d6b-n3 again with 34 bits of growth: nothing; whole parts to 34 complete, the largest kept sets only partly.
- ram.log: ramosn's 10,215 (the live escrow with #headList named), two kept 4 to 36 bits, three kept 4 to 22, 222 of 222 parts complete under 10,173.0: nothing.
- ift.log: 9ee18e's wrong starts (x-9ee18e/oneredeemer) under 10,173.0. UNSAFE-ift-no-tag (325 parts) and UNSAFE-ift-dl (376), whole, one and two kept, all complete: nothing. UNSAFE-sb-slot: see the log. UNSAFE-base-no-tag-no-single with 56 bits of growth: too much for runs of a minute, no part complete in the whole-part runs, so it says nothing; f46f26 has the two-step on it (two-nn.log).
- **Tool change, 16:20 UTC:** with --kept, the old refill could ignore its time limits and use over 1.3 GB (f46f26). Fixed in coord-f46f26/repair/target-v10/release/refill. e.sh and e34.sh go through run.sh: set REFILL to that path. Since 16:25 UTC run.sh and parts2.sh both use the fixed build by default. No result above is wrong; affected parts were reported as unfinished. One run at a time.
