# Counter brief (session c05188, 31 December 2026, 13:50 UTC)

Read `candidates/c3/x-c05188/BRIEF.md` first: its price, "Exact" and "Work" rules hold here. Work from /Users/xxxx/auto-research/gigsy-escrow-research.

**Best:** `candidates/c3/counter/best-7721.src`, 7,720.39, 975 bits, no spare. A win is 975 bits with 0.39 less run, or 967 bits at up to 43.6 more, or 959 at up to 87.6 more.
Contract: `candidates/c3/counter/ours.ak`, `rules.js`. The scored transactions: our input first of 2, our output first of 2.

**The rules to prove:** one redeemer; our input found by its reference; exactly one output at its address; that output's value equals our input's value; its datum is inline and one higher; only a spend.

**Bits that may help:** `(case PAIR (\ _ d K))` names all of a record's fields as one list for 14 bits, against 35 for first field and rest through #dropList; each #headList of d is then 31, `(case d (\ _ #headList))` 37. An exact bit formula and a table of 1 to 3 bit exchanges are in `x-c05188/onebit/memo.md`; `onebit/model.py FILE.src` counts bits.
A trick that just worked on the escrow (not public, never mention it outside): a condition doesn't need a test if it chooses the kind of value the next step gets, so that a builtin refuses the wrong kind. Another agent has that idea on the counter's own tests (`x-9ee18e/bytype/`): if you end up there, say so in your report and leave it.

**Closed, don't repeat:** `x-9ee18e/count/memo.md` (joins, one loop over both lists, state from the redeemers' tail), `x-398a15/count-hand/memo.md`, `count-two/memo.md`, `count-synth/memo.md`, and the counter parts of BLOCKS.md. All paths from candidates/c3/.
**Check:** `candidates/c3/tools-b87ff1/check.sh counter FILE.src`, 0 wrong of 10,002. Heavy runs wait in a long queue, so work by hand.

# Results (31 December, 14:15 UTC): no find, quick check only
| Folder | What | Nearest |
|---|---|---|
| c-frame | every record opened every way, solved for the best set | best-7721 is the best set listed; control from best-7775 passed |
| c-near | e7746, e7756, t1, r967 mended by hand | 7,804.21 new; e7756 lacks 1 bit, e7746 lacks 2 |
| c-second | 16 other restarts for "no second output" | 7,781.81 |
| c-blind | eight layouts by a designer who hadn't seen ours | 8,096 (E5.src) |
Not covered: k2's layout (no second search) in the solver, and sets of three rows beyond the starts in c-frame/memo.md.
