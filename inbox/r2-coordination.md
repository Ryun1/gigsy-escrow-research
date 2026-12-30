# Round 2: who does what (shared page for all four sessions)

**These four sessions were packed up on 29 December at about 21:50 UTC. Start at inbox/r2-handover.md; the table of who does what is history.** Kept by 556f4d. Updated 2026-12-29 21:31 UTC.

## Goal
1. An exact program **under 11,000**. 2. Then **10,901 or less**: rivals need 11,012 to take the crown, and that is what it takes to answer them.

| | Price | File | Tests |
|---|---|---|---|
| Live crown (public) | 11,124 | candidates/r3-orch/posted-11124.src | everything |
| Best, PUBLIC since 16:13 UTC on 29 December (posted by the user's decision; first in the table, crown unchanged at 11,124) | **11,038**, 191 bytes, 1,511 bits, 282 steps | candidates/r3-orch/snap5.src | full kit, judge, red team |
| Its sibling | 11,047, 1,509 bits | candidates/y0/mix/h/c10.src | quick kit |
| Free empty list, no constant | 11,091, 187 bytes, 1,472 bits, 313 steps | candidates/r3-orch/snap6-built.src | quick kit |

## Who does what
| Session | Job now | Entries | Folders | Processes |
|---|---|---|---|---|
| 556f4d (hub) | posting, final tests, watching the thread and prices; other layouts on frozen3 later | none open | r2-*, r3-orch | 0 |
| 370e7f | joint-move search (finds only), frozen5: whole-map layout (UNSAFE-tail-drop-c10, tail-extra-c10, e1-tail, UNSAFE-tail-drop-snap), then c10 and snap5 again | Q95 | y*, z* | 5 (4 on battery) |
| 92df5d | brute force: award ending + shared ending + refund result for the whole-map layout; then Q101's open rows; red team on call | Q101, Q50 | x* | 1 |
| 77ea5f | hand work on tag, spares and leftovers finished (Q109 to Q113, nothing). frozen5: a7, a10ik, z2, ramosn, angerman, a10 | none | w*, fresh | 1 |

Only 556f4d posts to the contest. Nobody else posts, opens issues or pushes. Work only in your own folders and close your own entries.
Need more room on the machine? Ask first: 8 cores, load around 200. Run long jobs at `nice` 10 or higher.

## Found something cheaper?
1. Screen: `candidates/x0/fast/fast.sh FILE.src` (seconds; 10 to 20 s and fewer transactions for serialiseData, Value, byte, arithmetic or force/delay programs). 2. `.venv/bin/python lab/r2/check.py round2 FILE.src`. It must say EXACT, or "EXACT on everything the chain can produce".
3. A part that looks good but isn't cheap enough by itself goes to 370e7f, who does the combining. For whole programs: send 556f4d the path at once, even if it is only a few lovelace better. 556f4d runs `--full` and the judge, then tells everyone the new base.
Start the name of anything inexact with `UNSAFE-`, or put it in a folder called `weak`: 556f4d's price watcher skips both.

**Disk:** it ran nearly full at about 01:15 UTC on 29 December. Check that nothing you wrote then was cut short, and don't save bulk output. Don't delete another session's files.

## Traps that have fooled a test set or the judge
- A payment that carries a datum or datum hash, taken from extra redeemer fields or a wrong redeemer tag (candidates/y1/trap2.py, r2-blind-a4/trap.py).
- A script stored on the lock's own output, so its last field is not always None (candidates/x1/trap_refscript.py). The judge can't express it.
- Negative deadlines, and datums with extra fields: comparing serialised numbers gets these wrong. The judge can't express a negative deadline.
- A script winner that reuses the poster's own hash. A winner whose key is the poster's.
- A multisig (native script) input: script address, no redeemer. It can carry any datum. So the lock is found by reference only.
- Refunding several locks at once: the redeemers map then has several entries.
- Planted copies: outputs, inputs, datums and redeemers can hold any data an attacker likes, including a poster key, a reference or a whole output.
  A search over "everything" must show that none of the places it looks can be planted.
- Facts we rely on, checked in the ledger source: the start's closure is always `Constr 1 []`; every contract that runs is in the redeemers map; the rest of `Some [datum]` is [].

## POWER: on battery again since 20:30 UTC on 29 December
Below 30% keep only 370e7f's tail-drop-c10 run.

## Rival entries since we took the crown
- **The laptop's battery ran out at 02:15 UTC and it slept until 13:41.** All stop times written before then no longer hold.
- **The judge changed at about 10:15 UTC:** it now tests payments that store only a datum's hash (`"datumHash"`). The contract is the same. snap5 and posted-11124 pass the new judge (51,193 transactions), 120,000 aimed at this shape (candidates/x-red/hashpay.py) and 50,000 from the new generator (candidates/x-red/arena-new.mjs), 0 differences. Our copy in third_party/Gigsy-round2 is the OLD judge.
- ramosn, 13:05 UTC: 11,116, judged safe, not the crown. 193 bytes, 28,908 mem. File: candidates/public/r2-ramosn-11116.hex and .txt. A fixed output suffix, and the award returns `tailList` as what eats the redeemers map.
- angerman, 12:05 UTC: 11,119, judged safe, not the crown. 188 bytes, 31,908 mem. File: candidates/public/r2-angerman-11119.hex and .txt. Shares `#headList`, picks the branch by `case fields` instead of `case tag`, and ends the credential's tag check in `#dropList`.
- kenerik, 02:00 UTC on 29 December: 11,206, judged safe, second place (needed 11,012). 188 bytes, 1,483 bits, 325.8 steps, refund 9,784. File: candidates/public/r2-kenerik-11206.hex and .txt. Built from our posted 11,124: names one "first field" helper, `open (\ a _ a)`, and uses it twice: for the winner's key and the refund's start time. The payment's `[NoDatum, None]` is `[#mkCons [#constrData tag extra] closed]`, where `closed` is what's left of the lower bound. 28 bits fewer than snap5, 44 steps more.

## Compare sizes without padding
The data constant starts on a byte boundary, so 1 to 8 bits of padding depend on where it lands. Run candidates/w0/padof.py FILE.. before calling anything shorter. Real bits to the next byte: snap5 and both-tags 7 (gives 10,994), c10 4 (gives 11,003), e1 1 (gives 11,047).

## Facts about leftovers (W13, argued by hand; table in candidates/w13/leftovers.md)
- Proving that the award's tag is 0 costs at least 3 bits and 2 steps in every form found; that form is snap6-built (e1). This replaces the "18 bits" for the 11,022 near miss.
- `[NoDatum, None]` costs 78 bits at the cheapest, and only where the start is already open on the award.
- e1 is one bit over a byte: 1,471 bits would give 11,047. Under 11,000 needs about 1,463 bits and one step fewer.

## Already ruled out (don't repeat)
These are search results and sums, not proofs. Where a search had limits, they are named: anything outside them is still open.
- Single regions of snap5, rerun with the repaired tool (X8, strong evidence, not proof): whole regions of 12 to 60 bits, 87 of 87; one kept part with 12 to 48 bits around it, 176 of 178; code that runs many times, allowed 9 more bits to save steps, 44 of 45 whole and 18 of 41 with a kept part (the rest run when power allows). Left out: force/delay, bytes, other constants. Nine equal-price alternatives are in candidates/x8/equal/. candidates/r2-steps/both-tags-1510.src has the same price and the same real size (its missing bit is padding).
- `[None]` alone: nothing up to 66 bits; `[NoDatum, None]`: nothing up to 60 (the constant is 104). No control, so weaker.
- Every-position single changes to snap5, c10 and snap6-built (my r2-steps agent, tool in candidates/r2-steps/opt4; 7 single plants and 4 pairs all recovered): nothing under 11,038. It allows `constr` with up to 2 fields and lets a part grow by about 29 bits. Limits: new terms two applications deep, and only where the replaced part is under 56 bits. It couldn't build `[f a b]` from scratch until 01:50 UTC, so that part is being rerun.
- W agents: all 20 (Q73 to Q92) closed, nothing exact under 11,038. Cheapest exact w8/q87-a-shared-test.src, 11,089; blind w11/a10.src, 11,192; serialised deadline: repairing negative deadlines costs the 28 bits it saves (Q75), so the 10,992 near miss can't be fixed that way; slower refund 11,145 (Q76; its region search is NOT cover for the refund); endless loops as refusals 11,390 (Q81); force and delay 11,147, loops of 157 to 169 bits not searched (Q82).
- Fewer than three list searches: W11's argument (inbox/Q92-w11.md, a sketch, not a full proof) gives a pair of transactions for each list. It doesn't cover a byte search over serialiseData, which it estimates at over 400 bits.
- kenerik's named first-field helper in c11, c10 and e1: 11,165, 11,173, 11,261. Unnamed, credential only: 11,100, 11,108, 11,153 (y0/mix/gen8.py, fast check only).
- ramosn's 11,116 = y0/mix/g/v6.src and angerman's 11,119 = y0/mix/hd/s1-hd.src: programs we already had. Their parts give nothing under 11,038 in c11, c10 or e1 (gen7.py, gen9.py).
- Key plus poster comparison in c10's form: nothing at 151 bits or less, with a passed control (Y8). The kt form isn't covered.
- The search loop: 186 bits was the least found. The least within its own search (X5, Y8).
- Cheaper kinds of comparison (equalsByteString with unBData): 110 to 130 dearer. equalsData costs snap5 542 in all: payment 233, poster 161, own reference 147 (`candidates/r3-orch/eqcost.py FILE.src`). Only removing one pays.
- Entering the outputs search as `(case [#tailList txr] [search PAY])`: 4 bits shorter, but clearing the leftover fee costs 20 or more. Best exact variant 11,208 (candidates/x0/try/absorb-*.src).
- Folds, an output-driven design, sharing refund and award. ramosn's payout-inside-the-input-test. Opening records with bare dropList.
- Comparing serialised bounds as it stands (x6/UNSAFE-z5-serialise.src): wrong for negative deadlines, extra datum fields and odd tags.
- Nine shape-blind designers: none got below 11,258, and the last two ended with our structure.

- The payment search inside the lock's input test: 11,284 at best (Z1), and 11,468 at best with the nil trick and the bare `chooseList` ending. One descent shared by award and refund: 11,828. The contract as a pipeline: 11,315 (Z3). Everything inside the input search: 11,639. A loop that returns the hit: 11,806. Opening the range on awards as well: 11,634. Three facts without three searches: 11,478 (Z2).
- SMALL LOCAL CHANGES ONLY (it missed 3 of 5 plants, all of them joint moves) Y2's optimiser: about 78 million tries and 1.5 million splices from c10, c11 and e1. Best is a tie, candidates/y2/fields-then-tag-11038.src.
- Smaller forms of the loop, the chooseList ending (75 bits), the lock's test (111), the value step (83), the outputs call (69) and the winner's key (121): Y8 rebuilt each of today's versions from a blank, so its limits hold within the grammar in inbox/Q60-y8-payment.md.
- Dropping ignored []s in the last branch, `error (\ _ unit)`, to move the constant's padding: 100 variants of the c family and e1, best equal to 11,038.

## BEST TARGET (14:25 UTC): 10,937 without the tag proof
candidates/r3-orch/UNSAFE-10937-notag.src (1,494 bits, 279.8 steps). NOT exact: awards with a tag other than 0 get out, nothing else known. A proof in 9 bits (padding included) and at most 2 steps gives about 10,995. The cheapest known, `(case kt tag)`, costs 18. 
Half-repair at no cost: candidates/x0/try/UNSAFE-10937-miss-tag.src returns the tag where the input test gave `false`. Still 10,937; by reading, only awards where the lock is the FIRST input still let a wrong tag out (150 wrong on fast, was 252).
Closed by hand argument for one-place changes (W16, inbox/Q98-w16.md): proving kt = 0 elsewhere so the constructor is free for the tag. The poster comparison can't do it; the cheapest is c10's dropList, 15 real bits. One proof for both branches: `case tag`, 18. The room is 10 or 11 real bits.
The rest of the tag puzzle (W15, inbox/Q97-w15.md): no second place demands a 0 on every award in this layout (an inventory plus about 81,000 single swaps, not a proof); forcing a miss first costs at least 9 steps; checking the tag on a direct hit costs 18 bits. 370e7f's frozen search from the half-repaired file also ended at 11,038.
Region-by-region repair (92df5d, 16:15 UTC; control passed): nothing at 1,503 bits or less. Whole regions of 12 to 48 bits, one kept part up to 36 to 40 and two kept parts up to 34 are covered on both files; larger ones only partly. At 16 bits there are 44 exact repairs, all 11,038 or 11,045 (candidates/x8/repair/). Final: 367 of 368 smaller regions; larger ones partly.
Byte limits, padding included: 189 bytes 1488 to 1495 bits, 190 bytes 1496 to 1503, 191 bytes 1504 to 1511.
370e7f uses it as a start; 92df5d searches for repairs region by region.

## BIGGEST GAP: joint moves (02:10 UTC; being closed)
370e7f's tool (candidates/y11, Q95) solved p3, p5 and c-a while it was still being adjusted. Frozen settings, 16:15 UTC: p3, p5 and c-a pass again; the first secret plant passes too, but in one move, so it was easy. The second, plant-blind2, FAILED at 11,438 (target 11,038): the tool couldn't change a helper and all its callers in one step. So every empty result of the joint-move search is ON HOLD (c10, both 10,937 files, snap5, both-tags, e1 and the other layouts). frozen3 has that move, and then failed plant-blind3 at 11,506 (work moved between two arguments of one call; a parameter that every caller agrees on dropped). So this search is for FINDS ONLY: its empty results never count as evidence of a floor. 92df5d's Q101 (candidates/x14) searches helper protocols directly. Known gaps: p4's move, and `case Z unit` endings (worked out by hand over nine bases: best 11,168, inbox/Q100-w18.md, so not worth adding).
11,038 and snap6-built both came from moves that change several places at once: a value put to wait as an argument, a check moved to another place that consumes it, a leftover used as a constant. Y2's tool missed all three plants of this kind in short runs (170 s and 240 s), so its empty result says little about them. No other tool here has been tested on them yet.
W12's search was never run (inbox/Q93-w12.md: a draft move generator only). 370e7f takes it over. The r2-steps two-change search FAILED p3 and p5, so its empty results cover small changes only.
Fault found by 77ea5f: the frozen build trimmed levels over 60,000 candidates and could lose every exact program. Use candidates/y11/frozen5 from now on (it also swaps in builtins inside checked values): it changes a helper and all its callers in one step, drops or adds a helper's parameter, and merges repeated openings. c10 and both 10,937 files had no trimmed level, so their results stand.
Entry exam for any two-change or joint search: candidates/y0/mix/plant/src, above all p3 (range named instead of waiting, should reach c10) and p5 (s1, should reach e1 by the nil trick).

## Still open: X8's search tool had faults (found 29 December, 01:30 UTC)
Its earlier "nothing shorter" results don't count until 92df5d has rerun them. In 53 of 159 searches of one kind, the tool didn't even find the original program. So these are open again:
- Shorter forms of snap6-built = e1 (110 regions), and one-edit versions of `search` and `open`.
- All four linked pairs (a) to (d) of X13 (inbox/Q72-x13.md): its tool failed p3 and p5, so none is covered. They go to 370e7f's joint-move search.
- The start time in under 52 bits.
Not affected: e1's price and exactness, the nil trick, fast.sh.
- Not proven, from Y8: the address in front of the payment's tail (140 by hand; "none to 122" isn't shown).
**Rule for every search tool from now on:** plant a program with a known shorter form (or break one part) and show that the tool finds it. An empty result without that test counts as "not covered".

## Near misses: one cheap proof away (all inexact)
- candidates/w16/UNSAFE-a4-ktslot.src: 11,023, 1,466 bits, 309.8 steps. Only known hole: redeemer `Constr 0 [winner, hash]` with a script winner and a payment carrying that datum hash. A repair would give 11,023 to 11,037 at best, so it doesn't lead under 11,000 by itself.
| File | Price | What it lets through | A fix pays if it costs |
|---|---|---|---|
| r2-bits/opt/UNSAFE-11022-1469.src | 11,022 (1,469 bits) | nothing proves the award's tag is 0, so `Constr 2 [w, datum]` pays with a datum | 2 bits or fewer (cheapest known: 18) |
| r2-bits/UNSAFE-nil-third.src | 11,047 (1,471 bits) | with an extra redeemer field, `chooseList` returns a leftover [] that the ending accepts | nothing by itself; useful only with 9 more bits |
| r2-steps/UNSAFE-o1-trap.src | 11,023 (1,466 bits) | as the first one | 5 bits or fewer |

## Not covered yet
- Two or more places changed at once, where neither change is right alone (X13 is on it). `constr` with two or more fields inside those searches.
- `force`/`delay` as a calling convention. Value builtins. Slow refunds: they may cost up to 23,535 and aren't priced. Integer arithmetic on serialised data. (W1 to W5.)

## REQUIRED before calling anything exact: candidates/w20/batch.py FILE.. (added 29 December)
A refund mustn't walk the inputs: a batch of refunds then costs the square of its size and runs out of budget. candidates/w19/n1.src (11,103) passes fast.sh and the judge's 51,193 transactions, but stops at 99 refunds (43 with 100 plain inputs in front) where the reference reaches 340. fast.sh, the search and the judge don't see it. A program must reach at least 340 in both columns. posted-11124, posted-11038 and c7 reach 511.

## Best lead: the whole-map layout (29 December, evening; inbox/Q112-w26.md, Q113)
Let the whole opened redeemers map wait behind the award, end the award on `#tailList`, name range in the refund: 10 bits and 4 steps less than snap5. It then lacks a proof that the redeemer's leftover fields are empty. Room at no extra step: snap5 +3 bits (10,963) or +11 (11,007); c10 +6 (10,972); c10 without a tag proof, both together, +29 (10,993). Cheapest known: 26 bits alone, 42 jointly. Hand work is finished; the machine searches have it.
Machine search of the ending, shared case and refund result together: nothing within budget (cheapest +26 snap5, +27 c10; joint proof nothing to +29), with controls (inbox/x15-triple.md). Q101, helper conventions: nothing beats today's (inbox/Q101-x14.md). The redeemer's opening: nothing within budget either; the payment and the key check cost +27 at least, by count (Q114, inbox/Q114-x16.md).
