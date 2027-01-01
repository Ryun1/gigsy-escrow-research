# Escrow: award and refund sharing more (H-E4, session 9f68e4, 31 December 2026)

**No find.** Nothing under best-10289 (10,288.57, 1,471 bits). keep.sh was never run, because nothing qualified.
Two results are worth having: a new layout family that is much cheaper to run (`s8-named.src`, **10,305.90**, 230.5 steps), and `pick3.src`, whose real size is right but whose padding isn't.

## The near misses
Prices from `moves.sh --check`, 0 wrong of 14,046. "Real" is the size without the padding before the data constant.
| File | Price | Bits (real) | Run | Lacks |
|---|---|---|---|---|
| s8-named | 10,305.90 | 1,493 (1,493) | 1,989.9 | 17.4 of run at this size (2 bits free) |
| pick3-named | 10,309.36 | 1,492 (1,492) | 1,993.4 | 20.9 of run (3 bits free), or 5 bits |
| s8h | 10,312.82 | 1,490 (1,488) | 1,996.8 | 1 real bit and the 2 of padding |
| pick3 | 10,316.28 | 1,494 (1,487) | 2,000.3 | only the padding: at 1,487 it would be 10,272.3 |
All four pass all eight checks of verify.sh (verify-leads.log, verify-named.log). No full check.
Under Round 2's weights verify.sh prices the awards at 11,030 (pick3-named), 11,037 (s8-named), 11,044 (pick3), 11,051 (s8h), against our 11,038 there. Round 2 is closed for entries, so that's only a note.

**Where they come from.** w3-0d26ba's s8 keeps the range closed and opens the last record by hand for both paths. The credential (award) or the bound (refund) is then used only once, so it needn't be named by the opener: `(case [#unConstrData w] (\ _ #headList))` is the same 52 bits as `[O (\ c _ ..) w]` and saves about 9 steps on both paths (10,374 to 10,313). pick3 uses the redeemer's tag three times: where to start, what to take out, which test.
**s8-named, pick3-named:** `#headList` named, six uses. 5 bits more, 6.9 less to run. In s8h and pick3 the added bits land exactly on the padding.

## pick3's padding
Condition: at most 1,487 bits and at most 16.2 more to run. Size before the constant has to move by 3 mod 4 (7 mod 8 without the moves of 4), at no real cost.
Each rewrite built alone and measured (`shifts.py`, `shifts2.py`, programs in `shifts/`):
| Rewrite | Before | After | Real | Run |
|---|---|---|---|---|
| credential named by the opener (= pick2) | -12 | +12 | 0 | +61.4 |
| 1, 2 or 3 leftover empty lists dropped by the last branch, `(\ _ unit)` (b87ff1) | -4, -8, -12 | +4, +8, +12 | 0 | 0 |
| opener's list twice, `(case (case .. (\ _ f f)) k)` | 0 | 0 | 0 | 0 |
| s8's form (= s8h) | -107 | +108 | +1 | -3.5 |
| the same, poster's key second in the equality | -119 | +120 | +1 | -3.5 |
| deadline by `(case dl (\ d _ d))` | +7 | 0 | +7 | -0.5 |
| `#headList` named, all six uses | -1 | +6 | +5 | -6.9 |
| `[#equalsData cre]` named | -22 | +27 | +5 | +13.9 |
| `(\ _ #headList)` named, three uses | -6 | +12 | +6 | +20.8 |
| option taken by `#headList`, not `case` | -17 | +30 | +13 | +21.7 |
| outputs by `#tailList` and `#headList` | 0 | +13 | +13 | +10.8 |
| shared start opened on the spot, by `#dropList` | +64 | -42 | +22 | -39.8 |
| opener by `#sndPair` | 0 | -3 | -3 | +84.6 |
All combinations of up to four, with every number of uses for the two namings, 10,395 in all: **none wins**. Within +16.2 of run the least is 1,490. The only way to 1,487 is `#sndPair` with s8's form, 81 to run. Sizes were added up, not built, for the combinations.
**Why it's hard:** every move that costs nothing is a multiple of 4. Pieces that would do, if they could cross for nothing (sizes 3 mod 4): `(case tag red rg)` 43, `#chooseList` 19, the refund's `#headList` 15, the opener's definition 79. By hand count, crossing costs: the first 22 (built), a definition before the body 16, the refund's `#headList` 24, `#chooseList` about 20.
Searches on pick3: every part of 12 to 48 bits (87 of 87 complete), nothing; moves.sh 224 s, only the 0.46 of the deadline; moves.sh on s8h 255 s, nothing. On s8-named and pick3-named every part of 12 to 58 bits but one (90 of 91, 90 of 90), nothing. b87ff1's own searches are in candidates/c3/escrow/w-b87ff1.

## The seeds
| Seed | File | Price | Bits | Steps | Part to blame |
|---|---|---|---|---|---|
| 2 one equality for both: a time never equals the key, so the refund's test only has to fail | eq-s8-named, eq-s8h | 10,356.56; 10,363.48 | 1,495; 1,492 | 232; 233 | handing on some Data after the test, 18 bits, against 19 for a second choice by tag |
| 2 | eq-s8, eq-m1 | 10,468.87; 10,478.66 | 1,496; 1,489 | 243; 251.5 | the same |
| 3 tag three times | pick2, pick3 | above | | | padding |
| 1 and 3: no fields in the redeemer means the shared handler takes the bound | skip-k | 10,457.94 | 1,489 | 254.5 | handler named, range opened twice, two endings |
| the same by `case` on unit (398a15's trick 1) | skip-u | 10,461.40 | 1,489 | 255 | the same |
| the same inside the opener, `(case fs k k)` | skip-o | 10,490.25 | 1,487 | 265 | redeemer opened twice |
| 2 good answers opposite, a wrong one fails by type | skip-type | 10,822.29 | 1,554 | 256.5 | the award's ending steps over the bound |
| 5 an output's address, then its other fields | fields | 10,965.67 | 1,568 | 259 | second equality and record, 97 bits |
| 4 walker for records, signers by themselves | rec | 11,692.90 | 1,704 | 256 | second loop, and seed 5's test |
| range closed, best-10289's descent | m1r | 10,353.44 | 1,495 (1,489) | 238.5 | 40 bits for the bound, 20 saved |
| `#headList` named in best-10289, early-w | ref-named, early-named | 10,380.03; 10,353.93 | 1,485; 1,480 | 249; 245 | only 4 and 5 uses |

**Counted by hand only**
- Seed 1. The refund's check is already free: its fields are chooseList's third value and its tag is proved by the choice. So a list or constant that gave it would save nothing.
- Seed 3, tag as an index into [key, deadline]: `[#headList [#dropList tag ..]]` 66 bits against 43 for a `case`. For the redeemer and the next field, the same 66.
- Seed 6. On an award our reference is also the key of the only redeemer: 36 to 75 bits to reach against 12. The input could be recognised as the only script input, but native scripts break that. The bound's tail is always [None], and with one leftover list it makes the last two fields; known, best-10301.
- 398a15's trick 1 inside the search: hit and miss go on differently, so there's nothing to fold. For the inputs alone a second loop is about 100 bits more, and it walks past our input.
- Trick 2 (a hit leaves its fields under the walk): plain items leave nothing, outputs at the winner's address could leave several lists, and signers can't be walked to the end.
- **Proving both the redeemer's tag and "nothing after the winner"** (398a15's soft spot, room 5 bits). Whole redeemer against `[#constrData 0 [#mkCons w nil]]`: about 93 bits for the record alone. Tag in place of `false` in the input test: 1 bit, but it only looks when an input misses, so ours first gets by. Fields dropped by the tag: lets through `Constr 1 [x, w, hash]` and a refund with a field. Payment tag from the redeemer, datum slot from the credential: a script winner with a hash. Nothing within 5.
- **early-w, 1 bit less in search, opener or payment.** Self-application inside (`[w w test [#listData t]]`): 7 bits less in the search, 16 more at each of 3 calls. A fourth use of `(\ _ #headList)`: the search's hit saves only 3 where 7 are needed, the refund's time costs 13 more before any saving. Opener by `#dropList`: 5 less, our reference 33 or more. Nothing found.

## Mistakes to know about
- `mix/*v1*` are wrong (1,133 honest cases refused): a hand opening reads field 0 and the value is field 1. A hook stopped me deleting them. `s8hv`, `s8hvl` and `pick3v` are copies of them, wrong too.
- `shifts/kt-dispatch-PAY-tag.src` is wrong too (232 cases): a choice by the credential's tag lets the payment go unchecked.

- This disk ignores case in file names. For a while (from 07:11 to 07:32 on this machine's clock, 31 December) `s8h.src` held the version with `#headList` named. It's restored and equals `shifts/s8-form.src`; its verify.sh run was before that. `pick3H`, `refH`, `earlyH` are the same programs as the `-named` files.

## Not checked
No full check, attack harness or cosigner budget on anything here. verify.sh on the four near misses only. moves.sh on s8-named never got a slot and was stopped (`moves-s8-named.log` is empty, as is `verify-H.log`). The combinations were not built. early-w's three parts were counted by hand, not searched.

## What would have to change
- pick3: one free move of 3 mod 4, or 1 real bit before the constant.
- s8-named: 17.4 of run for 2 bits, which is 2.5 steps on both paths.
- Any layout whose record is opened for one single-use name: open it by hand.
