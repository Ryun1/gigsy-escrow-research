# Escrow: two separate programs first, then merged (31 December 2026)

**No find.** Best merge built here is m2, 10,513.99, against 10,288.57. verify.sh and keep.sh were not run: nothing came within 100.
What's useful is the arithmetic: alone, the award costs 9,721 and the refund 5,615, average 7,668. best-10289 pays 2,621 more for being two in one, and the table below says where.

"Measured" = the checker's price and answers on its 14,046 cases. For a one-path program the right answers are "ours says yes, and it's that path" (`split.py`, `one.sh`), priced on that path's own scored transaction. That's a quick check, not a proof.

## 1. The two programs alone (measured)
| File | Price | Bits | Run | Idea |
|---|---|---|---|---|
| **a5** (award) | **9,721.01** | 1,311 | 2,417 | best-10289's search and opener; tag by one `case`, winner named, constant payment tail, `#chooseList` for leftovers and the map's tail |
| a9 | 9,753.57 | 1,313 | | the same, each proof its own `case` |
| a1 | 9,790.25 | 1,311 | | winner opened by the opener |
| a6, a7 | 9,953.19; 9,978.43 | 1,336; 1,328 | | tag and leftovers proved in the payment, the key by dropping the credential's tag |
| a8 | 10,106.43 | 1,333 | | a6, [None] from the lower bound instead of a constant |
| g1 | 10,294.02 | 1,417 | | time-lock's "second as a record" helper in place of the opener (refuses 2 cases, a datum with tag 1) |
| **r5** (refund) | **5,614.82** | 791 | 1,171 | time-lock's helper and loop. The context's fields are kept whole: `[g f]` is the opened redeemer, `(case f (\ _ g))` the purpose |
| r6 | 5,622.03 | 790 | | r5, the leftover fields tested by `#nullList` |
| r1 | 5,669.01 | 805 | | time-lock's own start, 14 bits more |
| r8, r7 | 5,952.25; 6,061.02 | 811; 831 | | best-10289's opener, time-lock's loop |
| r9 | 6,373.48 | 877 | | r8 with the shared search |
| r10 | 6,529.87 | 898 | | r9, redeemers map opened too |
r1, r2, r5 and r6 refuse one case, a datum with tag 3. Like g1's, that's outside the promised shape. I hand-tuned these, no search: they are the best I have, not proven least.
**The two want different tools.** The award wants the opener that hands on field and rest (helper g costs it 106 bits), the refund wants g and its own loop.

## 2. The identity, and best-10289 by it
Take smooth price = 5.5 x bits + run (add about 94 for a real price). Let a and r be the bits only the award or only the refund runs. Then exactly
**merged = (alone award + alone refund)/2 + 5.5 (a + r)/2 + (slack of the award + slack of the refund)/2**,
where a path's slack is what the merged program costs it, without the other path's own code, above the program alone. `parts.py` prints it.
| Program | Bits: both, award, refund, never run | Runs | Own code | Slack, award | Slack, refund | Own code + slack |
|---|---|---|---|---|---|---|
| best-10289 | 794, 512, 104, 61 | 2,679, 1,530 | 1,694 | 285 | 641 | 2,620 |
| early-w | 726, 547, 138, 61 | 2,673, 1,491 | 1,884 | 191 | 528 | 2,603 |
| s8-named | 832, 483, 117, 61 | 2,531, 1,449 | 1,650 | 236 | 741 | 2,627 |
| pick3 | 834, 476, 123, 61 | 2,538, 1,462 | 1,647 | 226 | 770 | 2,643 |
| m5 (f4d10f's) | 704, 565, 154, 61 | 2,663, 1,422 | 1,977 | 175 | 478 | 2,630 |
| rc-a | 686, 588, 178, 61 | 2,453, 1,491 | 2,106 | 84 | 528 | 2,718 |
**Known layouts trade one for one.** Five layouts with very different sharing (704 to 834 bits in common) end within 40 of each other. More sharing turns own code into slack and gains nothing.

Where best-10289's slack is, by taking parts out one at a time (`gen_abl.py`, measured, so rounding to bytes is in; halved, as it counts in the price):
| Step | Costs |
|---|---|
| refund: shared opener for g (r5 to r8) | 169 |
| refund: shared search for its own loop (r8 to r9) | 211 |
| refund: opens the redeemers map (r9 to r10) | 78 |
| refund: names, openings and ending it doesn't need (r10 to abl-s) | 111 |
| both: **the second choice, `(case tag red low)`** (abl-s to abl-r 95, abl-b to abl-a 95) | **190** |
| award: opens the time range (abl-c to abl-b) | 91 |
| award: opens the redeemer a second time (a1 to abl-c) | 109 |
| award: winner through the opener, not by hand (a5 to a1) | 35 |
The shared helpers (380) can't go without a second loop or opener. **The part to attack is the second choice**, 43 bits and 21 lovelace of run on both paths: a 35-bit way to have `red` on an award and `low` on a refund, at the same run, takes a byte off and wins. The award's double opening is what that choice buys.

## 3. The merges (measured, all on 14,046 cases)
| File | Price | Bits | Principle | Part to blame |
|---|---|---|---|---|
| m2 | 10,513.99 | 1,535 | common prefix to the signature and map, then two separate programs | payment tail as a constant, and the refund's three openings of its own: own code 2,167 |
| m5 | 10,566.18 | 1,521 | the way down is a list: the redeemer's fields, or the lower bound's when there are none, `(case fs (\ _ _ fs) LL)` | the choice itself is 6 bits cheaper than now, but LL as a list costs 38 more and naming fs 20; 50 bits in all after 2 of padding |
| m3 | 10,623.57 | 1,549 | common suffix: path first, signature and map last | m2 plus 14 bits, some of it padding: the map's tail must be taken by hand |
| m6 | 10,917.65 | 1,560 | path chosen by a builtin: redeemer = the lower bound's own True (Constr 1 []). Proves the refund's redeemer in one test | 75 of equalsData on both paths, and the award still has to open the redeemer |
| m1 | 11,039.25 | 1,639 | told apart at once, nothing shared but helpers | slack of the award only 14, own code 2,954 |
| UNSAFE-m4 | 10,507.75 | 1,497 | the refund as an award whose search looks for something else: the test given to the output search is the payment, or the deadline | refuses a refund that pays nobody (the 4 wrong cases). Least own code of all (1,383), but the refund's slack is 1,188 a half: it runs the search and the key comparison for nothing |
Counted or already known:
- One path as the fallback at the end of the other's list. In the opener's end: known, skip-o, 10,490 (x-9f68e4/e4-sharing); by my count the award's tag is then unproved and needs the redeemer opened again, 27 bits and up. In the search's end: a refund would have to run the award's input and output searches first, and its redeemer has no winner to build a payment from. Dead by count.
- Tag as an index: `[#dropList tag [#mkCons red [#dropList 6 tx]]]` 70 bits against 43 for `case`.
- Paths told apart late, by type or by one equality: known (skip-type 10,822, eq-s8-named 10,357).

## 4. Floor
Not a proof: it holds if a5 and r5 are the cheapest alone, and if own code can't fall under the least seen here (award 382 bits in UNSAFE-m4, refund 74: the comparison with both numbers in hand, and its branch).
| Assumption | Floor, as a price |
|---|---|
| no slack at all | 7,574 + 1,254 + 94 = about 8,920 |
| no slack, but the refund uses the shared opener and search (r9) | about 9,300 |
| best-10289 | 10,289 |
So with these helpers about 990 is theoretically open, but every layout so far sits at the same 2,600 to 2,720 of own code plus slack.

## What's new
- The identity and the table by it; the two programs alone; the price of each forced share.
- `(case f (\ _ g))` and `[g f]` with the context's fields kept whole: 14 bits less than time-lock's start when the redeemer has to be opened too. On the time-lock itself it's 4 bits more (t1.src, 5,001.76, 703 bits, against 4,995.64, 699). For any contract that opens redeemer and purpose with that helper.
- A finite range's lower bound always carries a ready-made Constr 1 [], so a refund's redeemer can be compared with it. Loses here.
- The fallback list, m5.

## What would have to change
- m5: a list whose head opens to the start, already in hand on a refund, without naming it: it needs 58 bits less to reach 1,463.
- best-10289: the 43 bits of `(case tag red low)` in 35. A machine search could keep everything else fixed and look for a term of at most 35 bits there, with red, low, u, dl, tag, tx and the map's first entry in scope. I'd expect nothing: single regions have been searched before.
- early-w is still the least by smooth price (10,178 against 10,195): one bit.

## Not checked
No verify.sh, no full check, no machine search. The one-path programs only on their quick cases. a5 and r5 may not be the least.

## Files
`split.py` (makes award.cases, refund.cases), `one.sh` (price a one-path program), `why.py` (shows a wrong case), `parts.py` (the identity), `floor.py`; `gen*.py` write the programs. abl-*.src are best-10289 with parts removed: right for one path only, not contracts. UNSAFE-a2, a3 and r3 are broken drafts; UNSAFE-a4 lets out a redeemer with a datum hash as extra field; t1 is a time-lock.
