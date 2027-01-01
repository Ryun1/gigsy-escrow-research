# Rounds 1 and 2 read again for Challenge 3 (Q178, session 13b178, 31 December 2026)

**No find.** Nothing here is under a live price, so keep.sh was never run. The nearest right program is still the old 10,300.55 escrow, 12 over the live 10,288.57.

## Sources
| Source | Read |
|---|---|
| Issues [20](https://github.com/Ennyw/Gigsy/issues/20) and [47](https://github.com/Ennyw/Gigsy/issues/47) | every rival's text and UPLC. Not the bot's replies, our own posts, or ramosn's Python build scripts in issue 20 |
| Issue [16](https://github.com/Ennyw/Gigsy/issues/16) | about the first two thirds of the text; it's about attacks, no programs |
| Pull requests | all titles; the text of 25, 45, 46, 61, 80, 87. No contracts entered in those |
| Repository JSON files (our three local copies) | 29 more programs, all decode. They look like compiler output by size; I didn't read them one by one |

43 different entries decode: `entries/NAME.src`. The 29 are in `repo/`. The ten from Round 2, priced on the Challenge 3 escrow, are all right on the quick test: angerman 10,315.32, ours 10,317.52, kenerik 10,399.68, angerman 10,419.93, ramosn 10,494.83, then dearer.

## Ideas in those rounds
| Idea | From | Known | Where it could pay | Verdict |
|---|---|---|---|---|
| Each lock checks only the inputs before (or after) its own | Ennyw | yes | counter | no use: shop, swap and counter already allow one redeemer |
| An output that pays too little is turned into something that can't match | Ennyw, ramosn, odinfree | half | shop, swap | built for the shop: 809 bits, 6,219.33. Every output's value gets read |
| Skipped elements compared as the recursion returns | iamwilco, ramosn | yes | counter | neither built nor counted; BLOCKS.md has a stack trick for the same job |
| Whole purpose rebuilt round each input's reference | ramosn | yes | counter | not built; the datum is compared for every input |
| Key credential built from the award's own 0 and [] | thenic95, ramosn | yes | escrow | doesn't prove the winner is a key, which this contract needs |
| Leftover 0 or [] used as a constant | thenic95 | yes | shop, swap | `false` is 11 bits, a name 12. No empty string is in hand |
| `[None]` taken from the lower bound | kenerik, us | yes | escrow | in the 10,300 to 10,322 family |
| A hit hands back a waiting builtin | us, angerman, ramosn | yes | all | in use |
| Round 2's record opener everywhere | odinfree | yes | time-lock | built: 717 bits, 5,352.31; dropping by the tag, 706 bits, 5,252.18 |

## Which refuted ideas does the new price turn round?
None. For the seven small contracts a bit against a step is weighed as in Round 2, so nothing turns there. Only the escrow changes: a step on the award alone is worth 3.47, not 6.93, and refund steps now count.
0d26ba had already repriced 5,987 old files; `bydir.txt` gives the cheapest per folder (`bydir.py`). **Its first line, r2-steps 10,010, is wrong: 559 bad answers.**

| Entry, folder | Round 2 | Now | Over the live price |
|---|---|---|---|
| y8 (e1 family) | 11,091 | 10,301 | 12 |
| Q97, Q64 (w15, r2-bits) | 11,091 | 10,310 | 21 |
| Q96 (w14) | 11,038 tie | 10,315 | 26 |
| Q48 (x6) | 11,124 | 10,318 | 29 |
| Q44 (x2) | 11,132 | 10,322 | 33 |
| Q100 (w18) | 11,168 | 10,346 | 57 |
| Q119 (x18) | 11,112 | 10,375 | 86 |
| Q109 (w23) | 11,181 | 10,497 | 208 |
| Q103 (w20, h2-refund-early-s1) | 11,190 | 10,499 | 210 |
| Q49 (x7) | 11,220 | 10,529 | 240 |
| Q43 (x1) | 11,352 | 10,762 | 473 |
Rechecked today, best file of 49 folders: 48 have 0 wrong of 14,046, the bad one is r2-steps (`recheck.log`). Q43's wasn't rechecked. The best file now isn't always the one that was best in Round 2.
Round 2's own order hardly matters now: 11,038 falls to 10,372 because its 40 extra bits (220) bought steps on the award only.
Q75 (deadline as bytes): serialising costs 193 or more a time against the 28 bits (154) it saved, so it loses on the time-lock too. Count only.

## Wrong programs under the live price, and the room to repair them
Prices measured today. Room is what a repair may add and still win.
| File | Price | Bits | Hole | Room | Cheapest known repair |
|---|---|---|---|---|---|
| x18/UNSAFE-d1 | 10,187.91 | 1,454 | winner may be a script | 9 bits and 56 run, or 17 and 12 | 36 bits. `case` on the tag by hand: `v/esc-tagidx.src`, 1,535 bits, 10,635.76 |
| r2-steps/UNSAFE-o1-trap | 10,219.54 | 1,466 | `Constr 1 [winner, hash]` | 5 bits and 69, or 13 and 25 | 15 bits (a1), or 18 (own `case`) |
| r2-bits/UNSAFE-cand | 10,222.60 | 1,469 | not looked into | 2 bits and 65, or 10 and 21 | - |
| w16/UNSAFE-a1-miss | 10,250.24 | 1,467 | the same, when our lock is the first input | 4 bits and 38 | none found |
| w15/UNSAFE-P1 | 10,253.29 | 1,469 | tag 1 or 2 with a datum | 2 bits and 35 | 15 bits |
By hand I tried the tag in the input test, on the end of the payment, as an index into the datum (+70) and before `#tailList` (+18). None fits. Padding could move these a few bits.

**An opener that drops by the tag, for the whole escrow (count only).** It proves the winner is a key and the redeemer's tag by itself. It gains 5 bits, and 26 on the way to the datum. It loses about 60 for our own reference, 20 for the refund's time and 15 for the winner's key: about 64 bits more than the live one. The redeemers map also holds our reference, but reaching it there costs 66.

## Brief's five questions
- **Open records in fewer bits:** no. The known openers are 79, 76 and 74 bits, and the shorter two lose elsewhere.
- **Share one search:** Round 2's shared search is already the escrow's and the counter's.
- **Prove "only one":** Round 1's way needs several locks.
- **Compare several fields at once:** only where every field is fixed, as in the escrow's payment.
- **Finish in unit:** Ennyw's search that ends in unit is already in our notes.

## Search
`search.sh` was to trade bits against steps from six Round 2 layouts. **Its control failed:** 90 s from 10,300.55 opened 18 programs and didn't reach 10,288.57. I stopped it there, so a1, a2, v1, c1, kenerik and skelC were not searched. It's no evidence either way.

## Not checked
The full check or verify.sh on anything; the swap form of the "too little" trick; the counter ideas beyond a count; other sessions' unfinished work on the two-of-three.

## What would have to change
- o1-trap: a proof of the redeemer's tag in 5 bits, however slow up to 69 lovelace.
- a1: 2 bits less for at most 13.7 more to run. early-w: 1 bit less for at most 22.6 (398a15's figures).
