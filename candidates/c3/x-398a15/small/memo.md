# H17 time-lock and H18 owner (398a15, small, 30 December 2026)

**Nothing cheaper on either contract, and no clean owner below 3,349.59.** Prices are measured with `pr.py` (our engine with the three array builtins added; it agrees with moves.sh on 3,306.508 and 3,349.590). It runs the judge's 6,002 transactions, not the 4,000 extra uses `--check` adds. Nothing went to keep.sh.

## H17: the deadline in the loop's end, or in a value the search returns
**Lost. The count below settles it for programs with this contract's two decisions.**

| File | Price | Bits | What the search hands out | Why it lost |
|---|---|---|---|---|
| best-4996 | 4,995.644 | 699 | unit | |
| `t-hit-unidata` | 5,104.415 | 719 | `#unIData`, applied outside to the deadline | +20 bits, +20.8 run: the rest of the transaction needs a name and its own #headList |
| `t-hit-lessthan` | 5,104.415 | 719 | `[#lessThanInteger START]`, applied outside | same |
| `t-hit-list` | 5,104.415 | 719 | the rest of the datum, opened outside | same |
| `t-end-wrong-type` | 5,236.415 | 736 | the same, and the last signer (Data) at the end, which #headList refuses | +17 more: an end that refuses is free today |
| `t-end-value` | 5,532.575 | 776 | goes on to the end, hands out what it carries: the owner, or after a hit the rest of the datum (counter t7756's pattern) | +77 bits, +97 run: "found" has to be carried |
| `t-end-test` | 5,532.575 | 776 | the test itself in the end branch | same |

All 0 wrong of 6,002. batch.py is clean on `t-hit-list` and `t-end-value`; not run on the others.

**The count.** The program takes two decisions, the time and the hit. Each has one good branch. One of the two must be `unit`; the other may hand back a function that eats a waiting value, which saves that value's name (16 bits, 2 steps). best-4996 uses that place for the signers, synth's tie for the deadline. A value returned to the caller takes the same place and saves less, because the value waiting there still has to be named.
The end of the signers would be a third place, but:
- as a refusal it costs 0 bits today (`case` with one branch), so a wrong type there is at least 1 + 12 bits more;
- as the good end it needs to know whether there was a hit, so the loop carries a value: +57 bits here.

`near/time-lock-704.src` and `swap-new/timelock/t2.src` are the same layout: read side by side, only the names and the place of the outer binding differ. Its odd bit isn't in the loop's end or in a returned value.

## H18: owner outside the searched class
A program at 471 bits may run at most 6.2 steps more than 3,307 (43.5 lovelace).

### Where the 478 bits are (hand count, adds up)
| Header, `\ c` | Context into tx and rest | Signers from tx | Key from rest | Loop without tests | equalsData, case, unit |
|---|---|---|---|---|---|
| 28 | 62 | 108 | 132 | 100 | 48 |

### Each entry of synth's "leaves out" list
| Entry | File | Price | Bits | Verdict |
|---|---|---|---|---|
| Array for the signers' field | `o-array8` | 3,337.518 | 478 | same bits as #dropList, 31 more to run |
| Array for a field of rest | `o-array-key` | 3,569.108 | 513 | +35 bits |
| Array of the signers, counted down by index | `o-array-index-loop` | 4,558.793 | 637 | +159 bits: the index costs a subtraction and a constant |
| Arrays for signers and key, clean layout | `o-array-fields-by-tag` | 3,648.276 | 526 | +41 bits on 3,350 |
| Bytes: key cut out of the purpose's CBOR | `o-UNSAFE-slice` | 3,753.948 | 472 | 6 bits less, 1 short of the byte, 447 more to run, and wrong: see below |
| Bytes: cut out of the option's CBOR | `o-slice-option` | 3,768.185 | 527 | +49 bits, +198 run |
| Pick by #ifThenElse | `o-pick-fold` | 3,788.729 | 515 | both sides run, so it always walks to the end |
| Pick by #chooseList | count | | | it needs a list whose emptiness decides something. Here that's only the end of the signers, free today |
| Building Data | `o-wrap-signer` | 3,554.192 | 519 | the option stays closed (40 bits saved), wrapping each signer costs 81 |
| Three helpers | `o-three-helpers` | 4,239.590 | 599 | +121 bits |
| A helper inside another | `o-helper-in-helper` | 3,951.625 | 534 | +56 bits, +337 run |
| Values as sets | count | | | signers are a list, not a map, so a loop has to build the Value: today's loop plus #insertCoin and #lookupCoin |
| Strings | count | | | nothing in the context is text, and a hash is seldom valid text, so #decodeUtf8 would fail |
| A failing builtin as the test | count | | | a failure ends the program, and a miss has to go on. As the end of the list it's used already |
| A value carried from round to round | owner-two | | | 16 to 36 bits, measured there |

All 0 wrong of 6,002. batch.py finds mismatches on `o-wrap-signer`, `o-slice-option` and `o-pick-fold`; not run on the others in this table.

**The hole in `o-UNSAFE-slice`.** The key is at byte 47 of the purpose only if the output's index is below 24. From 24 on the index takes 2 or 3 bytes, and the real owner is refused. It also has no purpose check: other uses, such as a certificate, may carry chosen bytes at that place (argued, not built). No test catches either. #serialiseData also costs far too much for any cut to pay: 69 lovelace before size counts, and 15 for each unit of size.

### The exception in synth's class: a value helper of three openings with an opener
f4d10f's search left this form open for all of owner and half of time-lock. By count it can't pay on either.
- **Owner**: there are four records to open. The only chain of three is context, purpose, option, and it's needed once. A helper used once costs its binding and its call, over 20 bits, and saves nothing.
- **Time-lock**: two chains of three can share one body, range to start and purpose to datum, if each step takes the head after dropping by the tag. The body is 141 bits, 149 with its binding, and replaces a 64-bit helper: 41 bits more by hand.

| File | Price | Bits | |
|---|---|---|---|
| `t-chain3` | 5,236.521 | 740 | the helper alone: +41 bits, +21 run, as counted |
| `t-chain3-opener` | 5,939.192 | 839 | with an opener for the context and the transaction: 82 bits for two uses. Not polished |

Both 0 wrong of 6,002, batch.py not run. Other pairs of chains need a different field at the same step, so they can't share a body.

### Clean 3,307
Needed: 479 bits, so 1 more than 3,307, and at most about 3,252 mem and 1,980,467 cpu a miss.

A value read outside the loop has to be named. What each way costs against reading it inside:
| Way | Bits | Known from |
|---|---|---|
| option by `case` on its list, in place of #headList: 26 for 19 | +7 | measured, 3,350 |
| the same, if the leftover [] could go for nothing | +3 | hand count |
| info's fields by `case` on its pair, no tag check | +11 | measured, owner-new |
| the key's fields by `case` on its pair | +20 | hand count |
| any value by lambda | +20 | measured, owner-two |
| info's fields with the tag check: `o-hoist-fields`, 3,568.049, batch.py clean | +40 | measured |

So even with the leftover [] free it's 2 bits over. 1 bit needs something else in the program to give up 2 bits as well.
Nearest in steps: `#tailList` for #dropList takes 35,048 cpu off a miss, and one step less would then be enough (hand count: 1,978,626 cpu, 3,193 mem). But the known way to write it, `tail-for-drop`, adds a step and 4 bits.

### Search with the batch budget in the price
`clean/` is lab/c3/moves with one addition: each program also runs with one more signer in front, and pays 20 plus 30 a step for what goes over the budget. `clean.sh FILE.src --secs N`, `sweep.sh SECS FILE..`. A price with a penalty isn't a real price.

**The control failed at first, and that showed a gap in lab/c3/moves.** Neither 3,307 nor owner-two's 3,459 reached 3,350: both stopped at 3,395.69 (a price with a penalty). The reason: `ekt` in `gen.rs` calls the kind of `(case PAIR #dropList)` and `(case PAIR (\ _ #headList))` unknown, because the builtin there still waits for what the `case` hands it. A `case` on such a list could never be moved outwards, and that is the step from 3,307 to 3,350. Six lines in `clean/src/gen.rs` (marked "(clean)") repair it, and both starts then reach 3,349.59. lab/ is unchanged.

After the repair (`fix-*.log`):
| Start | Time | Ends at | |
|---|---|---|---|
| 3,307 (control) | 45 s | 3,349.59 | the known clean best |
| key-by-lambda, 3,459 (control) | 45 s | 3,349.59 | the same |
| best-3350, wider (width 200, slack 160) | 120 s | 3,349.59 | nothing better |
| owner-new/p1 | 60 s | 3,397.85 | not clean by itself, the price holds a penalty; lost |
| owner-new/o1 | 60 s | 3,475.0 | nothing better |
| owner-two/rest-on-stack | 60 s | 3,573.7 | nothing better |

The last three don't come back to 3,350 either, so in this time the search only knows the surroundings of its start. It says there's nothing clean near 3,307 and 3,350; it doesn't say there's nothing.

The repaired search on the other best programs, without the batch budget, 75 to 80 s each: **nothing cheaper on any of the eight.** Time-lock from best-4996, synth's tie and tl-fA (which stays at 5,003.7); near/time-lock-704 goes back to 4,995.64. Secret, two-of-three, shop, swap, counter and escrow stay where they were (`tl-*.log`, `all-*.log`). Those runs are short; the gap was open in every earlier moves.sh run.


## Not checked
- The 4,000 extra uses of `--check`, for the files made here. They all lost on price.
- Loops of another kind (H1's work), and any program that is neither one of these nor in synth's class (synth is a search with lemmas; f4d10f corrected its bound and got the same answers).
- The counts are arguments over the shapes named, not proofs.

## What carries over
- **Arrays**: `(\ _ #listToArray)` with `[#indexArray .. n]` has exactly the bits of `[#headList (.. [#dropList n])]` and costs 31 more to run here. Never worth it for one field.
- **#serialiseData** can skip several records at once in few bits, but it's too dear on anything bigger than a small number, and positions move with the size of numbers.
- **A search's hit** can return a function only as often as there are decisions besides the last one. Count them before looking for a new layout.
- **Bits to share a value in a loop**: 12 for the mention plus what binds it, less the reader it replaces. Binding by `case` in place of a #headList is the cheapest, 7.

## Housekeeping
A command of mine left `x-f4d10f/owner-two/key-by-lambda.tok` in another folder (cases.py writes beside its input). A hook allows `rm` only under /tmp, so it's still there. It's harmless and can be deleted.
