# H9: a search over whole counters, from nothing (count-synth, session 398a15, 30 and 31 December 2026)

**Verdict: nothing at 7,720.00 or less in the class below.** All 30 forms of the shared search finished at 7,720.3, and u0 (7,720.39, 975 bits) comes out as the cheapest. The search finds u0, r7734 and t1 from nothing. It also wrote two right layouts that nobody had, both dearer.
No keep.sh: no find.

## How it works (`synth/src/main.rs`)
A counter runs one straight path when it accepts, and every other way out is an error. So a program is a state and a list of moves.
- **State:** which values have a name, what waits on the stack and in what order, which facts are still to prove (one redeemer; no second output; same value; one higher; the end has read its k), what value is wanted.
- **Moves:** name or drop the top of the stack; open a record or a list; push a value, a list or a handler; a builtin; start or use a finder; name a finder or a list; test. Handlers wait on the stack with their own names.
- **The shared search W** is given, not searched. A form says what a hit hands over and in what order; `costs.py` measures each on both scored transactions (`forms.txt`).
- **The end of the list is searched too** (u0's trick): any program that sees key, V, k and what had a name before the first walk. That includes calling k there.
- Best-first by a lower bound on what's left, kept for each state. Costs are added exactly.

## Controls
| Control | Result |
|---|---|
| price five known programs along their own path | exact: t7756 7,755.63; t7775 7,774.86; r7734 7,733.43; u0 7,720.39; t1 7,751.63 |
| find t1 from nothing (`x_vr`, under 7,751.7) | found, the only answer; the same with every bound 0.5% lower |
| find u0 (`w_vr`, under 7,720.5) | found, the cheapest |
| find r7734 (`wvo`, end only returns k) | found, the only answer |
| find t7775 (`w_vr`, end only returns k) | found at 7,774.86, behind e7746 and a 976-bit program at 7,756.55 |
| t7756 itself | not listed: 7,756.55 has 7 bits less for 0.92 more, so it hides t7756 |
| bound never above the true cost | no violation in any run of the last engine (`synth-v3`) |

7,859 and 7,937, the layouts before those, were not looked for.

**A hole the first full run showed.** It printed 7,665.17 at 956 bits. Its end ignores k, so a walk that finds nothing gives unit: `--check` counts 4,886 of 10,002 let out wrongly. Now the end has to read k as a list or as data, where a handler fails. Any "work at the end" idea needs this check: **the end must fail when k is still a handler.** With a read written out, `(case k (\ _ _ ..))`, that program is 26 bits longer and loses.

## What was searched
Under 7,720.3, all complete, no answers:

| Forms | What a hit hands over |
|---|---|
| wvr, w_vr | V opened, rest whole (u0, t7756) |
| wVr, w_Vr | V whole, rest whole |
| wvo, w_vo, wVo, w_Vo | rest opened too (r7734) |
| wrv, w_rv, wrV, w_rV, wov, w_ov, woV, w_oV | the rest first |
| xvr, x_vr, xrv, x_rv, xvo, x_vo, xov, x_ov | W also opens V and names its first field (t1) |
| yr, y_r, yo, y_o, yxr, yx_r | only the element's other fields; W may be its own k |

`_` skips a leftover argument. w_vr has two answers under the linear bound, 7,746.03 and 7,756.55, both over the target after rounding to bytes.
22 of the forms ran on the engine before the k rule and before two small bound fixes (`runs/`). That engine allowed more programs, so "none" carries over, but for those two bounds. The other eight ran on the last engine: w_vr and wvr in the queue (`runs3/`), w_ov, wrv, wvo, w_vo, wov and w_rv by hand, with no log kept.

## Programs
| File in `found/` | Before rounding | Bits | Layout | Why it lost |
|---|---|---|---|---|
| e7746-tail-returned.src | 7,746.03 | 977 | the redeemers' tail is the third walk's k; the end returns it, and `(case .. error unit)` round the whole program wants it empty | 2 bits over 975, so a byte more. At 975 or less with the same run it would be about 7,702 |
| e7756-count-in-end.src | 7,756.55 | 976 | value test in the hit; the new number is read in the end, with the datum opened by a plain `case` | 1 bit over, the same size and price as b976 |
| UNSAFE-end-ignores-k-7665.src | 7,665.17 | 956 | the hole above | `--check`: 4,886 wrongly let out. By reading: mints, and no output of ours |
| UNSAFE-end-ignores-k-7745.src | (7,745.92) | 977 | the same hole | not even a closed program: its end uses `redd`, which is named too late. The engine lets the end see redeemers' names from the handlers. That only makes the search wider |

Both right ones: 0 of 10,002 wrong with `--check`, and no difference in `attack.py` (117) and `attack2.py` (72).
**e7746 is the best near miss: 2 bits.** f4d10f's pairs search hasn't had it.

## What else can move into the end?
The search tried every split of the work between hit, handler and end. Under 7,720.3 there is none but u0's, which is 0.09 over that. Value test and number both in the end (u0) beat the number alone (e7756) and neither (e7746).

## Left out
- W as anything but the 30 forms: other loops, k before the record, a hit that goes on without a restart (count-two's k2), two different searches.
- The context opened any way but by J with nothing named. By hand count the others cost over 200 more.
- More than two handlers waiting at once: the program counts these cases, and none came up in the runs of the last engine.
- A handler pushed before the end and used in it before k is read; a useless read of k other than `(case k ..)` or J.
- Code shared between places other than W, J and named finders. Builtins with a name of their own (by hand: loses).
- `knots`' 76-bit opener for any tag: 3 bits less, about 12 more for each of some seven openings. By hand it loses. It wasn't run.

- **Not run: the Mac slept from about 00:12 UTC and the queue stood still.** Looser bounds on the big forms (`loose-*`), the forms whose first bound is already over the target searched at 7,790 (`far-*`: w_rV, wrV, x_rv, xrv, yx_r and two more; for the first five "none" rests on that first bound alone), and a list of all layouts under 7,765 for the pairs search (`jobs-near.txt`).

## What would have to change
- A new way to search the list, as r7734 and u0 were. Within these 30 the arrangement round it is settled at this target.
- Or 2 bits off e7746.

## To go on
`./ctl.sh` prices the known programs. `../slot.sh ./turn3.sh`, then `../slot.sh ./turn-near.sh`, repeated, do the runs that are missing. `./synth-v3 --w FORM --beat PRICE --step 1000 --show 12` searches; run it from this folder. A new form is one line in `costs.py`, then `costs.py > forms.txt`. `build.py FORM 'TERM' FILE.src` turns an answer into a program and runs `--check`.
On this disk `w_rv` and `w_rV` are the same file name: logs write CapV for V.

## Reruns, 31 December 05:45 UTC (398a15)
With both small bound fixes in (`synth-v3`), every t7720 job of jobs.txt ran to its end in the slot: nothing at 7,720.3 or less. So the 22 forms that ran before the fixes are covered. Still to run: the looser bounds (`loose-*`, `far-*`), which test the first lower bound, and most of `near-*`.
