# M1: unused rules of the machine, the encoding and the ledger (session 9f68e4, 31 December 2026)

**No find; nothing went to keep.sh.** I found no legitimate rule that makes any of the eight cheaper. Two rules are new to our notes (the gap between two strings, and "an amount is above 0"). Neither saves a byte.

"Measured" means on the judge's machine or our engine; "count" means bits counted by hand. Sources were read on 30 December from the master branches of IntersectMBO/plutus, IntersectMBO/cardano-ledger and cardano-foundation/CIPs. Master can be ahead of protocol 11, so everything about evaluation was also run (`probes2.out`).

## Files
- `probes2.py`, `probes2.out`: 35 rules `law/probes.py` left out, on the judge's machine and on cardano-cli's own. No difference in any.
- `all.sh` queues `control.sh`, which runs `swaps.py` on what's listed in it; results are in `swaps-NAME.txt`. `ctl-c.src` is unused.
- `swaps.py NAME FILE SLACK`: every change of one node within SLACK bits (any leaf the engine knows, all its builtins with too few forces too, arguments and branches reordered, a part put in place of what holds it, wrappers). `known.sh` is its control: it undoes a known saving in the secret, and `swaps.py` finds it again. Two or more changes at once are not covered.
- `shop-gap-a` to `-f.src`: the gap idea.

## The table
| Rule | Source | Where it could pay | Bits and steps | Tried? |
|---|---|---|---|---|
| `case` on a constant works on unit (1 branch), bool (1 or 2), integer (any), list (1 or 2), pair (1). Not on Data before protocol 12, nor on bytes, strings, Values, arrays, functions | `Default/Universe.hs`, `caseBuiltinDefault` | all in use | - | probes; nothing left |
| One branch on a bool is meant for this: "strictly to save size" | same, comment | in use | -5 bits | in use |
| `case` hands over head and tail, or both halves, with no step charged | `Cek/Internal.hs`, `HeadSpine`, `FrameAwaitFunConN` | in use | 8 bits, 2 steps a time | in use |
| `constr`'s number picks the branch; too few branches fail | same, `MissingCaseBranchMachineError` | written in the program, so it says nothing new | 13 + 1 a field | probe |
| Forces come before arguments; a force after one fails. A builtin short of a force may be passed about | same, `forceEvaluate`; probes | sharing a half-forced builtin | a name is 12, a force 4 | count: no |
| A result may be applied further only if it's a function | same, `applyEvaluate` | the five pickers | - | census did it |
| Steps all cost 100 mem and 16,000 cpu; `error` and choosing a branch are free; the start is 100 and 100 | same, `stepAndMaybeSpend`; cost list | - | - | law did it |
| #equalsData costs by the smaller side: 64.81 + 1.97 a unit of size. The order of its arguments doesn't matter | cost list 68 to 70; probe: 1,241,942 cpu both ways | none: an equality needs the whole of both | 0 | probe, swaps |
| Size of Data is 4 a node plus its content; a tag counts nothing | `ExMemoryUsage.hs`, `sizeData` | none | 0 | read |
| #dropList costs 0.141 a place, by the size of the number, negative too; past the end it gives [] | probe | counter, shop, swap: reach field 9 from field 3 (`#dropList 6`), 0.28 less | +20 bits to name that list | count: no |
| `<=` is 0.105 cheaper than `<` | cost list | time-lock | 0 | wrong when both times are equal |
| V3 succeeds only with the constant unit | CIP-117; `Eval.hs`, `processLogsAndErrors` | - | 10 bits, a step | law did it |
| `[C0 [], C1 []]` as a list constant, not #unListData of a Data constant | `Universe.hs`, `encodeUni`; probe: 232 mem and 57,933 cpu less | escrow | 9 or 17 bits more, 17.5 less to run | count: loses 1 to 2 bytes |
| A constant pair of strings opened by `case` into #lookupCoin | same | shop | 10 more at best | count: no |
| The type of an empty Value is 11 bits, as long as `false` | `encodeUni`, tag 13 | shop, swap: the miss becomes "no such coin" | 0 | count: a tie, and see 3 |
| **Bits lost before the second of two strings can be filled by code between them** | flat's filler; `waste.py` | shop: 5 bits, 2 needed | see 2 | 6 programs, all lose |
| #lookupCoin gives 0 for a coin that isn't there, over-long names too; #unValueData refuses zeros and wrong order | CIP-153; `Value.hs` | shop, swap | see 3 | count |
| ADA is always the first entry of an output's value; the mint has no ADA entry | `Alonzo/Plutus/TxInfo.hs`, `transValue`; `Conway/TxInfo.hs`, `transMintValue` | shop | 95 bits against 81 | `shop-gap-e`, `-f` |
| The redeemers are in the order spend, mint, certificate, withdrawal, vote, proposal. A spend's own entry is `C1 [reference]` with its redeemer | `Conway/Scripts.hs`, `ConwayPlutusPurpose`; `Babbage/TxInfo.hs`, `transTxRedeemers` | counter, escrow: reference or redeemer from the one entry | the context's own are nearer: about 16 against 40 or more | count: no |
| Inputs and signers sorted, no repeats; no input also looked at | `Set.toList`; `checkReferenceInputsNotDisjointFromInputs` | two-of-three, counter | - | facts did it |
| Without a start, the lower bound's fields are exactly `[C0 [], C1 []]` | `transValidityInterval` | escrow's constant | - | not usable: an award may have a start |

Arrays (CIP-138) and pairings (CIP-381): nothing in the eight has a use for them; the atlas priced arrays. CIP-85 is `constr` and `case`. CIP-91 is a proposal about forces that the cost list doesn't follow: a force is still a step.

## 1. The counter's 0.39 and the time-lock's 0.64: every single change
`swaps.py` on the live programs. "Room" is how many bits more a change could cost. A cheaper builtin at the same size would show here.

| Program | Room | Changes made | Right on the scored | Exact on all 10,002 | Their effect |
|---|---|---|---|---|---|
| **counter 7,721** | 0 | 11,687 | 97 | 2: the sides of either #equalsData | 0.000 |
| **time-lock 4,996** | 4 | 8,639 | 595 | 1: the sides of #equalsData | 0.000 |
| secret 2,234 | 2 | 3,142 | 10 | 1: the sides of #equalsByteString | 0.000 |
| owner 3,350 | 2 | 5,320 | 494 | 1: the sides of #equalsData | 0.000 |
| shop 5,935 | 3 | 9,613 | 145 | 1: the same | 0.000 |
| swap 6,230 | 0 | 10,027 | 632 | 1: the same | 0.000 |
| two-of-three 5,087 | 1 | 7,898 | 266 | 2: the sides of #equalsByteString; #dropList for `(\ _ f f)` | 0.000; 5 bits less and 1.722 dearer, the known 5,088.46 at 681 bits |

The escrow wasn't run: the turn ran out of time. `arch/micro` tried all its single changes, with fewer builtins.

Of the changes that are only right on the scored transactions, one in the time-lock keeps the size and saves anything: `<=` for `<`, 0.105. In the counter there is none.

Prices of the machine, for anyone weighing a change (lovelace):
step 6.924; unConstrData 3.619; unListData 3.716; unMapData 3.622; unIData 3.342; unBData 3.299; headList 7.842; tailList 7.734; nullList 7.213; dropList 8 places 9.774; chooseList 11.435; ifThenElse 5.541; chooseUnit 4.662; subtractInteger 7.412; `<` 3.323; `<=` 3.218; equalsInteger 3.831; unValueData 37.9 for ADA alone, 68.1 with one token.

Why no equal-size change is left:
- **Counter.** Each builtin is the only one of its size that gives the right kind of value. The one dear place is #subtractInteger, 7.41 against 3.2 to 3.8 for a comparison, and no comparison says "exactly one more" without a constant and an addition (+37 bits).
- **Time-lock.** `<=` for `<` saves 0.105 and is wrong. Opening the context by two `case`s saves 1.72 for 5 bits, and 4 are free. All parts come in 4, 6, 10, 11, 12, 15 and 18 bits, so losing that one bit takes a change in two places. `arch/micro` ran those pairs.

## 2. The gap between the shop's two strings
A string starts with 10 bits and is then filled to a byte. The second starts 10 bits after a byte edge, so 5 bits are always lost there. The shop holds 780 real bits. Without that loss it would be 780 to 783, and 783 is a byte less. What can stand between is only a check whose failure may stop the program, and the shop has one: a single redeemer.

| File | Before rounding | Bits | Lost at the strings | What stands between | Why it loses |
|---|---|---|---|---|---|
| best-5935 | 5,934.68 | 788 | 3, 5 | nothing | |
| shop-gap-a | 5,989.75 | 798 | 3, 1 | `(case TAIL error $)` | 14 real bits more: the pick that did two jobs is gone |
| shop-gap-b | 6,032.94 | 807 | 3, 3 | the entry's tail named | 21 more |
| shop-gap-c | 6,153.14 | 817 | 3, 1 | #chooseList hands back the string | 33 more, three arguments |
| shop-gap-d | 5,999.46 | 796 | 3 | one string, named | 13 more real bits |
| shop-gap-e | 5,991.33 | 799 | none | no strings: first entry twice | 19 more |
| shop-gap-f | 6,034.41 | 806 | none | the same, the pick on another head | 26 more |

All are 0 wrong of 10,002 on `--check`; none had the full check.

The seller test could stand there too, as `(case SAME X $)` with X any other name, if a miss may read as 0 ADA. That is 19 bits plus X's own for today's 18, and fills the gap exactly when X is a name in hand (12 bits): 781 to 783 bits. **The shop has no byte string in hand**: every one is still Data, and opening one is 27 bits. It also needs section 3.

## 3. "The amount is above 0"
The judge's own description of a sensible datum has the price and the amount above 0 (`fits` in shop/rules.js and swap/rules.js). The organiser's contract itself takes any whole number, and with 0 or less it still wants an output at the address. I treated a program that needs this as not exact, as H15 did.
Even if it were allowed, it would only tie: two tests with one miss cost 7 bits and a leaf of 11, whichever side the leaf is on.

## 4. Which checks follow from others
I went through `facts/` section 4 against the sources again and found no check that's now redundant. Two readings to avoid: a single redeemer doesn't rule out native scripts, and our own input's datum may be a hash.

## 5. Malformed encodings, noted and not used
None found that a decoder tolerates and that saves bits. `law/` tried a missing filler, early filler and bytes at the end. The judge (not the node) accepts an unbound variable in code that never runs; it saves nothing.

## Not checked
- Changes in two places at once; `arch/micro` and `x-398a15/pairs` did those with their own lists, which hold fewer builtins.
- `swaps.py` on the escrow (not run).
- Bit counts marked "count" were not built. The empty Value and the list constant can't be written by our tools.
- The engine doesn't know arrays, insertCoin, scaleValue, unionValue or the bit operations, so `swaps.py` didn't try them as leaves.

## What would have to change
- Shop: a byte string already in hand at the test, and a ruling that prices are above 0.
- Counter: "one more" by a comparison, without the constant.
- Time-lock: any single bit.
