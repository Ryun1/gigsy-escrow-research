# "Is this key in the signers" done another way (c05188 / signers, 31 December 2026)

**Nothing wins.** Nothing clean under 3,349.59 on the owner, nothing under 4,995.64 on the time-lock. Nearest: time-lock at 5,001.76 (703 bits) and 5,003.74 (693 bits). "Measured" is `check.sh`: 0 wrong of 10,002 for every file here. "Counted" is by hand; for 9 of the 10 files built, the hand count gave the measured bits. batch.py was not run: no program came under 3,310.

## Time-lock (best 699 bits, 4,995.64)
A win needs 703 bits for 0.64 less to run, 695 for at most 43.3 more, or 687 for at most 87.3 more.

| File or idea | Bits | Price | Against the best | Idea, and why it lost |
|---|---|---|---|---|
| t-fields-named | 703 | 5,001.76, measured | +4 bits, +6.1 run | the datum's field list is named through its pair, `(case PAIR (\ _ f ..))`: no `#dropList` (-21 bits, -29 run), but the owner is `[#headList f]` (+19, +29) and the time `(case f (\ _ #headList))` (+6, +7). Same bytes as the best |
| t-context-twice | 693 | 5,003.74, measured | -6, +52.1 | tx and rest unnamed: `[g [#unConstrData c]]` is the open transaction, `(case [#unConstrData c] (\ _ #tailList))` the rest. A byte less, but too dear. Same price as the older tl-fA |
| t-context-pair-named | 698 | 5,051.04, measured | -1, +55.4 | the same with c's pair named |
| t-context-twice-fields | 697 | 5,053.85, measured | -2, +58.2 | the first two together; they simply add up |
| t-opens-by-case | 706 | 5,038.73, measured | +7, -0.9 | `case` for the time's #headList, its leftover [] eaten before the signers are picked |
| t-later-fields-wait | 726 | 5,147.50, measured | +27 | the transaction's later fields wait and the hit eats them. The rest reaches the pick as one value, so it needs a second `case` |
| time test in the hit, the rest of the datum waiting there | 728 | counted | +29 | the range and the list after it need names in the loop, and a miss has to eat what waits |
| one reader for both times | 715 | counted | +16 | both are `[#unIData (case P (\ _ #headList))]`, but that's 64 bits to define for two uses |
| a helper that gives the first field instead of the open pair | 720 | counted | +21 | 24 less on the range, 12 less on tx, 57 more from info to the datum |

Adding these up with the known swaps (nested opening, +5 bits and -1.72, possible twice) never lands in a window:
- t-context-twice has 2 bits free and needs 8.8 less to run.
- t-fields-named needs 6.8 less to run at the same bits.
- time-lock-704 needs 1 bit. The pieces come in 4, 6, 7, 10, 11, 12, 15 and 18, so one bit alone means a variable turned into an unforced builtin, or a second branch gone. I found no place for either.

## Owner (exact best 485 bits, 3,349.59; live 478, 3,306.51)
Needed: 479 bits with a miss of at most 27 steps (it's 31 in the live one), or 471 bits with up to 6 steps more on the scored path.

| File or idea | Bits | Price | Why it lost |
|---|---|---|---|
| o-both-by-case | 492 | 3,392.67, measured | signers' field and option both by `case`: +7, -0.9, because each leftover list needs its own eater |
| o-context-twice | 496 | 3,469.83, measured | tx and rest unnamed, key read each round: +18 on the live one |
| o-context-twice-clean | 503 | 3,468.91, measured | the same with the option bound outside: +18 on the exact one |
| o-key-list-opened | 509 | 3,502.36, measured | the list [key] is bound with the loop function and opened in the round; miss and hit each eat its [] |
| `(case KEYLIST [#equalsData x])` as the whole test | 481 | counted, WRONG | `case` also hands over the [], and a bool can't take it: always refuses |
| compare what's left of the signers, `[#listData l]`, with the list [key] | - | WRONG | true only if the owner is the last signer |
| wrap the signer, with the leftover [] as nil: `[#constrData 0 [#mkCons x n]]` | 517 | counted | +32 for the test |
| repeat instead of recurse: a round names what's next once, a Church number makes the rounds | 530 | counted | the knot costs 68 bits; this costs 16 plus about 104 for a big enough number, and builds all rounds in advance |
| fold the signers into one value, then ask once with the key | 550 or more | counted | the only structure a builtin can search is a Value, one #insertCoin a signer. I found no exact question to ask of joined bytes or a product |
| walk by #headList and #tailList, cells not opened | 510 | counted | the list is named twice: +32 on the live one |
| start with a made-up first cell, so no separate start | 492 | counted | `[g g c L]` is 14 more than `(case L [g g])` |
| start on the context's own fields, tx as the first cell | - | argued | the round has to tell a transaction from a signer |
| signers are sorted | - | argued | allows stopping early, but the equality test is still needed |
| a cheaper miss at the live size | - | counted | loop and test are 12 steps; the key's 19 fall by 1 when the tail holding the info is named, for 20 bits |

**Why a name costs 7 bits at least, in every form I found.** A value from outside costs its mention (12) and its lambda (4), and what binds it has to take something away. `case` in place of a #headList is the cheapest: 16 + 6 + 4 for the leftover [] - 19. Laziness, a half-applied builtin or the loop's own argument all still pay the 16. Binding by application is 20.

**Swapping the function side gains nothing.** #equalsData waiting for its signer is the same size, and it can't be the branch itself, because `case` hands it the tail as well.

This is an argument over the shapes I know, not a proof.

## What would have to change
- Owner: a builtin that says whether a list of Data holds a given one, or a way to bind the option for 1 bit instead of 7.
- Time-lock: 8.8 of run off t-context-twice for at most 2 bits, or 4 bits off the best for up to 6 steps.

## Not checked
- batch.py and the full check, on any file here.
- The purposes in words. `--check` refuses all its other uses. The time-lock files take info's second field without a tag check, as the best one does. t-fields-named and t-context-twice-fields also skip the datum's own tag.
