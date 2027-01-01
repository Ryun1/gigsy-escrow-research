# Escrow, fresh design round (w3-0d26ba, 30 December 2026)

**No find.** Nothing exact under best-10289 (10,288.57 before rounding, 1,471 bits, 248.5 steps). keep.sh and the attack harness were not run, because nothing qualified. No machine search.
The structures were written down (`structures.txt`) after reading ours.ak and best-10289.src, before the earlier memos. So this wasn't blind to the present program.

## What must be established
- Award: poster signs; tag 0, exactly one field; winner's credential is a key and not the poster's; exactly one redeemer; our input by reference, its value; one output equal to [winner, value, no datum, no script].
- Refund: poster signs; redeemer is Constr 1 []; a finite start later than the deadline.

## Built and measured
Files come from `gen.py`, `gen2.py` and `gen3.py`. "Wrong" is moves.sh --check, 10,002 transactions.
| File | Price | Bits | Steps | Wrong | Idea | Why it lost |
|---|---|---|---|---|---|---|
| s8 | 10,374.21 | 1,494 | 241.5 | 0; verify.sh passes | the third opening shared (winner's credential / start's bound), range opened only on a refund | opening the range outside costs 20 bits less, but the credential's fields need a name (20) and the refund a #headList (19); 7 steps back |
| s1s5 | 10,480.76 | 1,500 | 252.0 | 0 | lower bound opened for all: its rest is [None]; NoDatum = constrData tag rest, which proves tag and rest; award body split off on the field list | no constant and no padding, but two last openings and the ending `(case tag mt f)` |
| s6 | 10,544.98 | 1,511 | 253.0 | 0 | the address's leftover ([staking] / []) is the chooser, the redeemer's leftover proved in NoDatum's place | the chooser costs exactly the same as now; the proof costs 40 bits |
| ite | 10,963.09 | 1,569 | 262.5 | 0 | the good answers made opposite (award false, refund true), so #ifThenElse picks the list | fields, leftover and map tail all need names |
| z1 | 10,792.34 | 1,567 | 245.0 | 0 | counter's walker for the inputs alone | a second loop, 96 bits for 3.5 steps |
| w2 | 11,186.43 | 1,595 | 276.5 | 0 | counter's walker for all three searches, every opener pushes one thing, the hit is an argument | plain lists pay for the push and the hit |
| UNSAFE-w1 | 10,290.58 | 1,454 | 261.5 | 506 refused | the same, plain items through `(\ k k)`, nothing pushed | see below |
| UNSAFE-ite-map | 10,588.27 | 1,514 | 254.5 | 339 let out | ite without the one-redeemer check | not exact, and still dearer |
| UNSAFE-s6-rest | 10,288.57 | 1,471 | 248.5 | 0 (!) | s6 without the proof of the leftover | lets `Constr 0 [w, extra]` through. moves.sh --check misses it; verify.sh catches it (fast.sh 767, hostile tags 4) |

## The counter's finder (best-7775) here
- Only the own-input search walks records. The signers are bytes, and the output has to be compared whole: a payment that fits by address only must walk on.
- One finder for all, `W opener key raw`: 17 bits less, because the input's test (111 bits) becomes `O own` and the hit's #headList takes the waiting fields. 13 steps more, because the plain searches go through an opener too. That alone is 2 lovelace dearer than best-10289.
- It isn't exact. A missed input leaves its fields on the stack; a missed signer or output leaves nothing. So the miss must drop one thing for records and none for plain items. Dropping in both cases loses the list waiting for the hit (the redeemers, the winner's key). Repairs were built later, see the next section: the cheapest is 58 bits (my first hand count of 43 was too low). It has 1 spare bit.

## Repairing UNSAFE-w1, and s8 with the finder (second task, `gen3.py`)
**The drop count on a miss is the whole cause.** rep-m differs from UNSAFE-w1 only in how a miss is dropped, and it goes from 506 wrong to 0. The opener pushes one thing more for an input than `(\ k k)` does for a plain item, however the body is written, so an argument has to make up the difference.
Exact below means 0 wrong of 10,002 on --check only; no verify.sh, no full check.
| File | Exact? | Price | Bits | Steps | How |
|---|---|---|---|---|---|
| UNSAFE-w1 | no, 506 refused | 10,290.58 | 1,454 | 261.5 | nothing |
| rep-d2 | yes | 10,736.04 | 1,512 | 275.0 | plain items push `#headList` (opener bound once), a miss always drops one, the hit gives back what it's handed; rest of the list on the stack |
| rep-d | yes | 10,824.04 | 1,530 | 275.0 | the same with the rest of the list named |
| rep-m | yes | 10,816.12 | 1,538 | 267.5 | the miss as an argument: `(\ k k)` or `(\ r _ r)` |
| rep-i | yes | 10,880.89 | 1,546 | 270.5 | rep-m, the identity bound once |
| rep-z | yes | 10,989.66 | 1,562 | 273.5 | plain items push the list that waited |
| z1 | yes | 10,792.34 | 1,567 | 245.0 | two finders |
| UNSAFE-s8-w1 | no, 506 refused | 10,376.22 | 1,477 | 254.5 | s8 with UNSAFE-w1's finder |
| s8-rep-d2 | yes | 10,777.69 | 1,535 | 268.0 | s8 with rep-d2's |
| s8-rep-z | yes | 10,888.92 | 1,557 | 265.0 | s8 with rep-z's (it has the key's fields named already) |

- Room: 1 bit at 184 bytes, or 9 bits at 185 with 47 lovelace of steps to find. The cheapest repair is 58 bits and 13.5 steps.
- s8 and the finder add up exactly (-17 bits, +13 steps on both), so the 7 steps s8 saves are lost again and it's dearer than best-10289 even while wrong.
- The finder pays on the counter because everything it searches there is a record. The escrow has one such search against two of plain items.

## The three findings passed on (counted by hand, not built)
1. Hit-only things waiting on the stack: already done for the signers and outputs; for the inputs it's UNSAFE-w1.
2. `[#equalsData cre]` bound: the opener binds cre, not a lambda of ours, so it needs its own let. 59 bits against 54.
3. #equalsByteString for the poster: both sides are Data here. 80 bits (440) for all three comparisons, to save at most about 110; 30 bits (165) for the winner's alone, to save about 20.

## The questions
- **Steps.** From w-0d26ba's profile of 10,301: of an award's 292 steps the opener takes 101 and the finder 55; of a refund's 187, 81 and 19. The award opens the range for nothing and the redeemer twice, about 10 steps (35) each. Not opening the range costs 20 bits or more (s8; m1-range is 24).
- **Expected datum and constant.** [None] is free as the lower bound's rest, but NoDatum and reaching that rest cost what the constant does (m2: 1,469 bits, 75 lovelace of steps more). An unbounded start's fields are exactly the constant, but an award may have a start.
- **One finder.** All three calls are needed. Each hit's #headList is used.
- **#unListData inside the finder.** Outside it, 15 bits at each of three calls; inside, 27 once. The tie made once at the let: +29 bits for 6 steps.
- **Parting.** On the fields: s1s5. On the credential's tag instead of the redeemer's (counted): lets out an award whose fake winner is Constr 1 [big number]. One dispatch with the descent named: +38.
- **Failing for free.** Already so everywhere but the last `error`, 4 bits.

## Counted only
- Lists picked by the tag, `(case (case tag f U) K)`, second #dropList for the signers: +41. With the context's rest instead of the fields: +16 and an extra leftover.
- Drop-by-tag opener: 5 bits less, but info and Option have tag 1: +60 or more (drop-opener.src of w-0d26ba, 10,521).
- `#dropList (start - deadline) rest` as the refund's test: the cost grows with the number of milliseconds, so it runs out of budget.
- Refund returning its bool to the last case: the fields then need their own test, about +27.

## Room
Without padding best-10289 is 1,469 bits, so a byte takes 6 real bits (1,463), and 2 bits are free for steps. The cheapest step I know costs about 5 bits. s8 is 1,488 without padding and needs 9 less for 1,479.

## Not checked
Any full check (keep.sh, any.sh), the attack harness, a real node. verify.sh ran on s8 and UNSAFE-s6-rest only. Round 2's layouts were not repriced again: w-0d26ba did 5,126 programs under these weights.
