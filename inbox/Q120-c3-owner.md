# The owner: 3,350 (best-3350.src). 3,307 has a budget gap

**best-3307.src and best-3370.src aren't exact: see "The budget gap" at the end.** The sections before it describe 3,307, whose answers are right when the budget isn't in play.

`best-3307.src`: 478 bits, 2 spare, 61 steps, 62 bytes, 6,401 mem, 2,901,111 cpu. Passes `lab/c3/any.sh owner` (exit 0), and agrees with ours.hex on the 14,592 odd contexts of `attack.py`.

## What changed
1. **The loop is itself the branch of `case`.** Old: `\ self l (case l (\ x (case TEST [self self] (\ _ unit))))`, started with `[go go LIST]`. New: `\ self x r (case TEST (case r [self self]) unit)`, started with `(case LIST [go go])`. 2 bits and 3 steps less when the answer is in the first cell, because the next cell is only opened in the branch that isn't taken. An empty list still fails by itself: there's no second branch.
2. **The context is opened with `(case (case [#unConstrData c] #dropList) (\ tx rest ..))`**, 5 bits less, a step less, but dropList's run on top. Alone it won nothing (480 bits is still 63 bytes: at least 1 bit of filler is needed). Together with 1 it gets under a byte boundary.

## How often the loop runs
Alice's hash (177f..) sorts before Dave's (895d..), so the first signer is the owner in both scored transactions: exactly one test, no recursion. What's inside the loop costs no more than outside, and needs no name.

## Where the money goes (the same in both scored transactions)
A bit is 5.5, a step 6.93.
| Group | Bits | Steps | Bits and steps in lovelace | For |
|---|---|---|---|---|
| version, 2 bytes of wrapping, filler | 24 + 16 + 2 | 3 (start, the context) | 252 | |
| `\ c`, open the context, `\ tx rest` | 66 | 10 | 432 | |
| signers: open tx, drop 8, head, unListData | 108 | 14 | 691 | |
| tying the loop: `\ go (case .. [go go])` | 42 | 6 | 273 | |
| `\ self x r` | 12 | 3 | 87 | |
| `case #equalsData x` | 38 | 5 | 244 | |
| the key: rest, info, datum, key | 132 | 19 | 858 | |
| `case r [self self]` | 46 | 0 | 253 | the second signer onwards |
| unit | 10 | 1 | 62 | |
| **sum** | 478 + 18 | 61 | 3,151 | |
| builtins' own runs | | | 156 | equalsData is about half of it |

## Every layout
| File | Price | Bits | Steps | Why |
|---|---|---|---|---|
| b1 = best-3307 | 3,307 | 478 | 61 | |
| c1-self-last | 3,307 | 478 | 61 | the same with self as the last argument: `[(case r s) s]` |
| b2 | 3,349 | 483 | 62 | new loop, context opened with two lambdas |
| c6-sig-by-case | 3,350 | 485 | 62 | head of the signers' field by `case`; the loop swallows the leftover list. Saves headList's run (7.5), costs a lambda and 7 bits |
| b3-loose-purpose | 3,357 | 482 | 62 | tailList instead of dropList by the tag: dearer and less strict |
| a0 = best-3370 | 3,370 | 485 | 65 | |
| a1 | 3,372 | 480 | 64 | old loop, new opening of the context |
| c4-rest-flows-last | 3,395 | 494 | 61 | the loop is closed and gets [redeemer, info] last, straight from the context's `case` |
| d3-second-of-anything | 3,404 | 485 | 70 | one helper `\ _ l [unConstrData (second of l)]` opens the info from the context's fields and the datum from the info |
| c5-loop-takes-list | 3,460 | 496 | 64 | the loop takes the list, names the rest |
| c2-key-outside | 3,460 | 498 | 64 | a name costs a lambda, an application and a variable: 20 bits and 3 steps |
| d1-helper-datum-and-key | 3,480 | 494 | 72 | `\ x [headList (case [unConstrData x] dropList)]` gives the datum from the info, then the key from the datum |
| d4-datum-as-option | 3,555 | 519 | 64 | wrapping the signer as Some and comparing it with the datum |
| c3-bytes-key-outside | 3,592 | 528 | 68 | equalsByteString: two unBData (15 bits, 2 steps and a run each) and a name cost more than the 78 it saves |
| d2-helper-three-openers | 3,603 | 503 | 81 | a list-to-list opener, used on tx, info and datum |
| d5-context-opened-twice | 3,633 | 527 | 67 | signers and info each from the context |

## The data
- Signers: only bytestrings, sorted, no repeats, so whole Data can be compared. The order doesn't help find one, and nothing else in the transaction holds them. Not finding any means an empty list or its end: both fail free.
- The datum Some(key) has the same shape as a key credential, Constr 0 [key]. No use here (signers are bare hashes), perhaps in shop or swap.
- The info's tag (1) is what must be dropped to get from [own reference, datum] to [datum].
- The key's record has tag 0, so `#dropList` on it gives [key]; the head of that is 15 bits more than `(\ _ #headList)`.
- No builtin searches a list of bytestrings; the Value and Map ones refuse it. Using the redeemer as an index isn't exact: any redeemer must do.

## A lower limit, argued, not proved
Four records must be opened (context, tx, info, datum): 4 x (15 + 6) = 84 bits. Choosing the fields: tx and rest 15 + 8, signers 4 + 37 + 19 + 15, info 37 (rest included), datum 15 + 19, key 19, variables c and tx 24 = 212, and the `\ c` 4 and the second `case` 6. The test 38, the binders 12, unit 10. The tie: a fixed point needs the function twice outside and twice inside, 36 + 28, and `case` on the list twice, 6 + 18. With the version: 478. Each piece is the shortest I know, and sharing any two repeated pieces costs more than it saves:
- `#headList` 4 times saves 3 a use and costs 23; `(\ _ #headList)` twice 7 a use and costs 27.
- openers: 60 to 79 bits to define, 16 a use, and only two or three uses fit. The closest, d3, is 7 bits and 9 steps over.

The next byte needs 471 bits, 7 fewer. Below 3,307 at the same size needs a step or a cheaper builtin with 1 bit to spend. I found neither.

## Exactness
| ours.ak | here |
|---|---|
| `expect Some(owner)` | None is Constr 1 []: head of an empty list fails |
| owner is bytes | not bytes, or the wrong length: never equal to a signer, so refused as well |
| `list.has(signers, owner)` | every signer is tried in turn; the end of the list, or an empty one, has no branch and fails |
| `else fail` | dropping as many fields as the info's tag: mint (0) leaves the policy, whose head is bytes, not a record: fails. Withdrawal 2 of 1 field, certificate 3 of 2, vote 4 of 1, proposal 5 of 2: nothing left, headList fails |

So the purpose is refused without any ledger rule. The redeemer is never looked at. Other inputs, outputs, reference scripts, staking parts and amounts aren't looked at by either contract.
Budget, one lock alone (many locks: see the end): 600 signers with the owner last use 2.0M mem, 1,200 use 3.9M, of 16.5M; a transaction of 16 kB can't hold 600.

## Worth a machine search
best-3307.src, c1-self-last.src, d3-second-of-anything.src, c4-rest-flows-last.src.

## The budget gap, and 3,350
3,307 reads the key again for every signer: 3,265 mem and 2,029,674 cpu for each one before the owner, theirs 3,130 and 903,053. With many locks and many cosigners in one transaction, theirs fits the budget and ours doesn't.

**The fix: `best-3350.src`** (485 bits, 3 spare, 62 steps; the same as e1-datum-outside). `[#headList X]`, with X = [datum], becomes `(case X (\ d n ..))`, put around the whole loop. That costs 7 bits and a step and saves headList's run, wherever the `case` stands, so standing outside the loop is free. Inside the loop only the datum is opened: 1,965 mem and 1,528,118 cpu a signer. In the worst batch it uses 61% of the mem and 77% of the cpu.

| File | Price | Bits | A signer: mem, cpu | batch.py |
|---|---|---|---|---|
| best-3307 | 3,307 | 478 | 3,265, 2,029,674 | 472 mismatches |
| **best-3350 = e1** | 3,350 | 485 | 1,965, 1,528,118 | none |
| e3-nil-eaten (the leftover empty list goes to the unit's lambda) | 3,350 | 485 | the same | none |
| e2-inline-swap (the same `case` inside the loop) | 3,350 | 485 | 3,333, 1,962,524 | 597 mismatches, by mem |
| e4-head-named | 3,395 | 489 | 2,965, 1,981,674 | 1 mismatch |
| e6-info-fields-outside | 3,400 | 489 | 2,397, 1,675,268 | none |
| e5-test-outside (`[#equalsData key]` named) | 3,460 | 498 | 1,101, 1,292,380 | none |
| c2-key-outside | 3,460 | 498 | 1,301, 1,324,380 | none |
| c3-bytes-key-outside | 3,592 | 528 | 1,533, 289,197 | none, and never dearer than theirs |

**Can 62 bytes (479 bits) do it?** I don't think so. With 1 bit to spend, a signer must lose about 49,000 cpu and 13 mem. Taking work out of the loop costs at least 7 bits (a `case` in place of a headList), 20 with an ordinary name; naming headList costs 11 and still misses by one batch. The loop's own steps (tie 5, two lambdas, the test 5) have no shorter form I know. Argued, not searched.

**slope.py is too generous to us.** `batch.py` here corrects two things:
- Size. It allows 200 bytes for the rest and 53 a lock. A transaction can do with about 98 and 52: no output (all of it goes to the fee), the script held by one of the locks themselves so there's no reference input, redeemers in the list form (16 bytes, not 17). Even with one output (39 bytes), 48 locks and 105 signers fit.
- Owners. It gives every lock the same number of signers before its owner. Locks may have different owners, so the places can add up to anything in between.
For 3,307 the count goes from 29 to 472, and the limits get tighter: about 1.98M cpu and 3,252 mem a signer (at 48 locks, 4,979 places in all). Its budget figures (16.5M mem, 10G cpu) and its cost lines are right: cost is exactly linear in the number of signers. My sizes are counted by hand, not made with a real serialiser.

**What's left.** Both scripts look only at batches of this lock alone. From 6 others before the owner on, 3,350 uses more cpu than theirs for one lock (3,307: from 3). So beside other, heavy contracts in the same transaction, one could still be built that fits with theirs and not with ours. Closing that too means equalsByteString: c3-bytes-key-outside, 3,592, never dearer than theirs in either. It's 1 bit over a byte boundary; I didn't find the bit.

Checked for best-3350: price, `moves.sh --check` (0 of 10,002 wrong), `attack.py` (0 differences in 14,592), the other uses (6,878 refused), slope.py and batch.py. Not any.sh, as asked. Worth a machine search: best-3350.src and c3-bytes-key-outside.src, each find through batch.py.

## Trying for 3,348 or less (a rival has 3,349, which fails batch.py on 468 batches)
Not found. best-3350 is 3,349.59 before rounding, the rival's 3,348.79. A 63-byte program holds 487 bits.
| File | Price | Bits | Steps | |
|---|---|---|---|---|
| f1-lambdas-datum-outside | 3,392 | 490 | 63 | context opened with `(\ t fs (case fs (\ tx rest ..)))`. 3,347.87 if it were 3 bits smaller |
| f2-tie-in-branch | 3,350 | 485 | 62 | `(case SIGNERS (case [datum] (\ d n [(\ g [g g]) STEP])))`: a tie, another start for a search |
| f7-sndpair | 3,360 | 487 | 63 | context opened with sndPair: a step more than dropList |
| f3-second-opener-inside | 3,398 | 485 | 69 | `\ q [unConstrData (second of q)]`; reads the datum in the loop |
| f5-drop-opener | 3,544 | 500 | 76 | `\ q (case [unConstrData q] dropList)`, four times |
| f4-second-opener-outside | 3,550 | 505 | 72 | |
| f8-next-opener | 3,674 | 523 | 77 | `\ k x (case (case [unConstrData x] dropList) k)`, on context and info |
Trades by hand from 485 bits: a headList for a `case` is +7 bits, -0.92; the context's dropList for two lambdas +5 bits, -1.72; needed: -1.1 in 2 bits. Neither the tag 0, the full field list nor the leftover [] replaces anything that's paid for: the only number is 8, and the only thing that takes a list without using it is `(\ _ unit)`, a tie.
