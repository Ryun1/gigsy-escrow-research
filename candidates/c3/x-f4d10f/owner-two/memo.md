# owner, the angles nobody had built (f4d10f / owner-two, 30 December 2026)

**Nothing wins.** No clean program under 3,349.59, and nothing under 3,306.51 even without the batch test. Nothing new lands within 3 bits of 479 or 471, except `tail-for-drop` (482 bits), which is neither clean nor strict. keep.sh was not run. No machine search: every layout is written out in `gen.py` and `gen2.py`; `t.sh NAME` prices and tests.

Confirmed in the judge's data: the owner is the first signer in both scored transactions, so a miss costs only bits and batch budget.

## Built and measured
All have 0 wrong of 10,002. "Miss" is mem and cpu for each signer before the owner; the limit is about 3,252 and 1,980,467.

| File | Bits | Price | Miss | batch.py | Idea, and why it lost |
|---|---|---|---|---|---|
| `ref3307` | 478 | 3,306.51 | 3,265, 2,029,674 | 472 mismatches | known |
| `ref3350` | 485 | 3,349.59 | 1,965, 1,528,118 | clean | known |
| `fields-under-hit` | 485 | 3,349.59 | 3,265, 2,029,674 | 470 mismatches | signers' field taken by `case`, the later fields wait on the stack and the hit eats them. +3 for the `case`, +4 for the eater |
| `option-case-in-loop` | 485 | 3,349.59 | 3,333, 1,962,524 | 597 mismatches | `case` for one #headList of the key, inside the loop: cpu gets under the limit, mem goes further over |
| `tail-for-drop` | 482 | 3,356.38 | 3,393, 2,008,669 | 1,379 mismatches | #tailList for #dropList in the loop: 21,005 cpu less, 128 mem and 4 bits more. Drops the check by tag too, so not exact without a purpose argument |
| `option-under-m` | 487 | 3,370.36 | 1,965, 1,528,118 | clean | the list on the stack, one eater `(\ r n unit)` for the tail and the leftover [] |
| `rest-on-stack` | 494 | 3,394.51 | 3,565, 2,077,674 | 3,509 mismatches | c4 of w-0d26ba again, now with the cost of a miss. The scored path costs exactly 3,307's, but a miss must give rest back: 16 bits |
| `option-under-search` | 501 | 3,437.59 | 2,265, 1,576,118 | clean | the same with the option: 16 bits over 3,350 |
| `rest-and-bytes` | 508 | 3,438.40 | 3,729, 1,046,633 | 5,302 mismatches | 3,307 with #equalsByteString |
| `key-by-lambda` | 498 | 3,459.28 | 1,301, 1,324,380 | clean | the key bound once: 20 bits, 3 steps (known as c2, here for its miss) |
| `test-by-lambda` | 498 | 3,459.28 | 1,101, 1,292,380 | clean | `[#equalsData KEY]` bound, waiting for its signer. The cheapest miss with #equalsData |
| `info-by-lambda` | 498 | 3,459.28 | 2,833, 1,882,524 | clean | only the info bound: the same 20 bits |
| `key-by-case` | 500 | 3,460.08 | 1,301, 1,324,380 | clean | `case` on [key]: 22 bits |
| `bytes-compared` | 515 | 3,481.49 | 2,429, 545,077 | clean | 3,350 with #equalsByteString. The run is 44 cheaper, one byte; the two unBData are 30 bits, four bytes |
| `headlist-named-inside-key` | 505 | 3,502.36 | 1,633, 1,455,530 | clean | misnamed: option by `case`, its field list bound too. #headList isn't named |
| `key-handed-on` | 514 | 3,547.28 | 1,601, 1,372,380 | clean | an argument of the recursion: `\ k` 4, given at the start 4, handed on 16, used 12, so 36 bits |
| `test-handed-on` | 514 | 3,547.28 | 1,401, 1,340,380 | clean | the same with the waiting test |
| `datum-handed-on` | 514 | 3,547.28 | 2,265, 1,576,118 | clean | the same with the option |
| `pick-ifthenelse` | 507 | 3,563.29 | 2,466, 1,684,167 | clean | the pick `[#ifThenElse TEST HIT MISS]` with the list on the stack: 20 bits more than `case`, and both sides are built every round |
| `list-on-stack-test-handed` | 516 | 3,568.05 | 1,401, 1,340,380 | clean | the test handed on, with the list on the stack |
| `list-opener` | 514 | 3,631.98 | 1,301, 1,324,380 | clean | `[w [w [info]]]` is [key]: 79 bits to define |
| `option-consed` | 539 | 3,727.88 | 1,965, 1,528,118 | clean | #mkCons puts the option in front of the signers, one `case` binds both |
| `key-consed` | 539 | 3,727.88 | 1,301, 1,324,380 | clean | the same with the key |
| `pair-opener` | 528 | 3,738.75 | 4,301, 2,334,887 | 7,453 mismatches | one pair-to-pair opener by the tag, for context and info |
| `first-round-apart` | 569 | 3,813.74 | not measured | not measured: batch.py stops, it assumes every miss costs the same | the first test stands outside, a miss enters an inner search: the test and the tie are there twice |
| `UNSAFE-nil-loads-signers` | 560 | 3,865.75 | 2,565, 1,624,118 | clean | the leftover [] makes the recursion load the signers. At the end of the list it loads them again, so it ends by running out of budget, not by failing |

## Counted only
- **One recursion from the info down to the key and then along the signers**: not built. The other session counted about 517 bits. It has to tell "still opening" from "searching" each round, by a flag handed on (16 bits or more) or #chooseData.
- **"Last element" walk**: in a spend the info is the last field of the context, the option the last of the info, the key the last of the option. One walk does all three, but it needs a second tie and a stop at bytes, my estimate is over 100 bits more, and it drops the check by tag.
- **Bigger things compared**: the option is `Constr 0 [key]`; every signer would have to be wrapped (d4 in w-0d26ba: 519 bits).
- **#chooseList in the loop**: I found no list there whose length decides anything.

## Why the first round being free doesn't help
A dearer first miss costs nothing, but what it finds must reach the next rounds, and every way I know costs bits:

| Way | Bits over 3,307 |
|---|---|
| by `case` in place of a #headList, outside the loop (I found this only for the option's list) | 7 |
| given back on the stack | 16, and the first round's code must be able to read it too |
| by lambda | 20 |
| as an argument of the recursion | 36 |

Clean at 479 bits needs a way for 1 bit. The other road is a shorter miss with nothing handed on: 12 of its 31 steps are the loop and the test, 19 read the key, and I found no reading in fewer at that size. The one-for-one swaps of builtins I tried trade cpu against mem, and 3,307 is over on both.
From 3,350 it's the reverse: 12 steps a miss to spare and nothing that turns them into bits, since everything before the test is on the scored path and after it there's only `(case r [s s])`.
This is an argument over the shapes I know, not a proof.

## Exactness
Nothing is handed in, so no file here had the full check. The files that open the info with `#dropList` by its tag have 3,350's purpose argument (owner-new/memo.md). `tail-for-drop` doesn't: it takes the info's second field, which a pool certificate also has.

## Worth passing on
- Something the hit needs and the test doesn't can wait on the stack under a search for nothing. It costs 16 bits as soon as a miss must give it back.
- `[#equalsData KEY]` bound instead of KEY costs the same bits and saves 2 steps (200 mem, 32,000 cpu) a round. Good where a batch budget is tight.
- #equalsByteString in place of #equalsData, both sides unwrapped: 44 cheaper to run for 30 bits (measured). With one side already bytes, by estimate: 15 bits for about 54 a scored test, so it would pay from the second scored test on.
