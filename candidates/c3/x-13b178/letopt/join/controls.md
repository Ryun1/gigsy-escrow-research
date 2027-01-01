# Joining control, named before any run (31 December 2026, 16:52 UTC)
Split: every `(case L (\ a r X))` of a live program, one at a time, turned into `[#headList L]` and `[#tailList L]`. Keep the right ones that got dearer, join, share with `l5`. Pass = the live price again (escrow 10,173.78; two-of-three 5,000.38) from every such start. It shows the step finds a known join, not that a better one exists.
First try on the escrow gave no start: its lists are opened inside helpers. From 16:53 UTC the split is also done on the written-out form; nothing else changed.
Result, 16:52 UTC by the clock: passed, 5 of 5 escrow starts and 1 of 1 two-of-three starts. (The two times typed above were guesses; both were between 16:50 and 16:52.)

# Random 300 of the escrow forms (written 21:40 UTC by the clock, before the run)
run.sh shares only the 1,500 cheapest of 35,450 right forms. Then a random 300 of the other 33,950 (seed 13178, line numbers in escrow-rnd.ix), as f46f26 asked: sharing helps most where a program repeats itself, which isn't always where it's cheapest beforehand. Cut-off 100 instead of 40, since the estimate was over the true price by up to 35 in the first pieces. Rule: if nothing comes within 50 of 10,173.78, the other 33,650 are left, and the memo says so.
Checked 21:40 UTC: in the first 300 starts 13,933 re-shared programs were priced and none was right. Looked into with -v on start 1: they all come from written-out forms where the early check `m` had been moved, the known fault; the forms that keep that name are right and were searched too, with nothing inside the cut-off.

# Two planted controls inside the 1,500 (written before their pieces ran; f46f26 asked for the first)
Made by plant/make2.py. The drawn split program went through join.py and the screen like any other; its cheapest right joined form was planted. Not tried in the sharing step beforehand.
- A: the live 10,173.78 with its opener written out, one joined list split: planted at 11,736.46, number 948. Pass = 10,173.78 comes out of that start.
- B: two-a (10,209.74), opener written out, early check `m` kept, one list split: planted at 11,883.64, number 1207. Its fully written-out form is wrong, like that of most of the 1,500, so it tests the case the count is about. Pass = 10,209.74 from that start.
Numbers drawn (seed 131782) from 900 to 1,499. They push two forms (old numbers 1,498 and 1,499) out of the 1,500: plant/displaced.tok, to be shared separately. The random 300 were drawn before this and are unchanged.
Known in advance: the l5 call on two-a itself gives 10,209.74 at these settings; on the planted forms nothing was run.
Honest limit: both plants are 1,400 dearer than the 1,500 (10,283 to 10,338), so they're easy to spot by price.

**Result (15:03 UTC, 1 January 2027, work being wrapped up):**
- **A FAILED inside the run**: start 948 was read and searched, nothing came out. Looked into afterwards: two right joined forms cost exactly 11,736.46, and the one planted joins that list in another place than the live program, so sharing can't reach the live one from it. Its twin (line 2 of plant/A-two.tok) does give 10,173.78 at the same settings, but that was tried after the failure and outside the run, so it isn't a pass.
- **B never ran** in the run (its piece hadn't started). Outside the run its form gives 10,209.74.
- Replacement A2 = the twin, planted at number 1,306 (seed 131783, from 1,208 to 1,499). It's known to work on its own, so it only tests that the run itself treats it properly. It pushed out a third form.
