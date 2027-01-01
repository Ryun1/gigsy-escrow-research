# Outside uses of the builtins and of `case` on constants (session 13b178, key builtins, 31 December 2026)

**No find; nothing went to keep.sh.** The closest build is a shop at 6,008.84 against 5,934.68. Three small facts are new to our notes, and none pays on the eight contracts.

"Measured" = on the judge's own machine (scalus, protocol 11, `v3-costs.json`) through `run.py` here, against the 6,000 dumped transactions. "Count" = by hand, not built.

## Tools here
- `run.py NAME FILE.src..`: price, bits, run and wrong answers with **every** builtin and any constant: `(raw TAGS BITS)`. It gives secret 2,233.33, shop 5,934.68, swap 6,229.18, two-of-three 5,000.38 and escrow 10,288.57 for the live files, as it should. It's not the full check.
- `frag.py`, output in `frag-table.md`: 9 jobs, our way against the outside ways. Its rows for our ways agree with the atlas (54 bits and 44 run, 49 and 45, 42 and 42).
- `probe.py`: which constants the judge's machine takes.
- Downloads in `../dl/builtins/` (168 MB, shallow, nothing run). `clone.sh`, `all-clones.sh` and `more-clones.sh` fetched them.

## Sources
| Source | Read |
|---|---|
| [plutus](https://github.com/IntersectMBO/plutus) 3fa6553 | code: all 31 constant-case conformance tests, 11 of the Value and dropList tests, `caseBuiltinDefault`, builtin tags, NQueens, part of linear-vesting, part of the BuiltinCasing test; text: docs on casing constants, builtin values, arrays, other optimisations |
| CIPs [109](https://cips.cardano.org/cip/CIP-0109), 121, 122, 123, 132, 133, 138, 156 | text: header only for 109 and 156, part of the motivation for the others |
| CIPs [153](https://cips.cardano.org/cip/CIP-0153), [168](https://cips.cardano.org/cip/CIP-0168) | text: specification of 153, motivation and specification of 168 |
| [Aiken stdlib](https://github.com/aiken-lang/stdlib) 8e43f28 | code: `value.ak`, the first half of `assets.ak`; list, dict, pairs, transaction and bytearray only by their builtin calls |
| [Aiken](https://github.com/aiken-lang/aiken) 6489ed0 | code: parts of `shrinker.rs`, acceptance test 135 |
| [catalyst-onchain-libs](https://github.com/input-output-hk/catalyst-onchain-libs) b756d9d (Plutarch) | code: List, ValidationLogic, Context, most of Utils, the second half of Value |
| [wsc-poc](https://github.com/input-output-hk/wsc-poc) 2e815a1 (Plutarch, protocol 11 Values) | code: the Value parts of `ProgrammableLogicBase.hs`, `Core/Builtins.hs` |
| [Plutarch](https://github.com/Plutonomicon/plutarch-plutus) 84f02d5 and [its rewrite](https://github.com/mlabs-haskell/plutarch) 21b9638 | code: `Case`, `Value`, `DerivedFun`; the rest by grep |
| [Scalus](https://github.com/scalus3/scalus) 9550f18 | code: Value intrinsics, start of the list and map ones; text: map lookup findings, Value encoding plan, start of the Value lowering design |
| [Midgard](https://github.com/Anastasia-Labs/midgard) 41284d8, [Hydra](https://github.com/cardano-scaling/hydra) 3432926 | builtin calls by grep only |
| [Aiken design patterns](https://github.com/Anastasia-Labs/aiken-design-patterns) 1e8d8ce, [ibc incubator](https://github.com/cardano-foundation/cardano-ibc-incubator) `native_value.ak`, [bullet](https://github.com/orbistry/bullet) `intention_utils.ak` | code: the Value benchmark and most of utils; whole file; first 200 lines without comments |
| GitHub code search | 17 searches: Aiken, Plutarch, Scala and UPLC files that use the new builtins; one never answered |
| Web | 2 searches, result summaries only: no write-up on small scripts with the new builtins |

## Leads
| What | Source | Known to us | Where | Result | Verdict |
|---|---|---|---|---|---|
| An empty Value constant is 11 bits, and the judge takes it | Plutus flat format, Scalus plan | counted in m1, never run | start of an #insertCoin chain | measured: 11 bits against 50 or more (count) for `[#unValueData (data a0)]` | new, right; lowers three atlas rows, none enough |
| One #valueContains against a Value built by #insertCoin | stdlib `contains`, Plinth docs, Scalus `containsAtLeast` | yes, with a dearer empty Value | shop, swap | measured: `v/shop-contains` 6,091.19 (800 bits), `v/swap-contains` 6,377.38 (863) | lost, +157 and +148. It also fails on a negative amount |
| The same for **two amounts in one output** | CIP-153 | no | none of the eight asks for two | measured: 242 bits, 345 run, against 274 and 311 for two #lookupCoin: 142 net less | **new block**, no use here |
| **Set difference: #insertCoin with amount 0 deletes a key.** Keys go into a Value with amount 1, signers with amount 0, by one shared loop; at most one may be left | wsc-poc (drops ADA so), stdlib `delete`, ibc `match` | no | two-of-three | measured: `v/two-delete-a` 5,695.76, 752 bits, run 1,428; `-b` 6,102.70, `-c` 5,910.85. 0 wrong of 6,003 | lost by 695. An #insertCoin is about 33 and its 5 arguments cost steps |
| Keys in a Value, #lookupCoin a signer, add, `(case sum error error unit unit)` | CIP-153, "casing constants" page | the Value yes (646 bits), the four-branch end no | two-of-three | measured: `v/two-value` 5,908.00, 822 bits | lost. The four-branch end is 37 bits against 53 for `<` 2, by count |
| Two strings from one pair constant into #lookupCoin | pair-05 and `addPair` tests | counted in m1 | shop | measured: `v/shop-pair` 6,008.84, 801 bits, run 13.84 less | lost: 13 bits more |
| A list constant for #unListData of a Data constant | flat format | counted in m1 | escrow | measured: `v/escrow-listconst` 10,411.79, 1,488 bits, run only 8.78 less (m1 says 17.5) | lost by 123 |
| #lookupCoin's strings given first, the Value last | half-applied builtins in Plutarch | half | swap | measured: `v/swap-half-lookup` 6,528.88, 889 bits | lost |
| ADA as first entry of the first entry | catalyst `plovelaceValueOfFast` | yes | shop | measured: 144 bits, 168 run, against 133 and 171 | lost |
| "Same value" as an empty difference: #unionValue with #scaleValue -1 | wsc-poc seize, Scalus `minus` | no | counter | measured: 151 bits, 365 run, against 54 and 195 | lost |
| xor, then #findFirstSetBit is -1 | NQueens benchmark | the count form | secret, owner | measured: 116 bits, 120 run, against 54 and 44 | lost |
| #integerToByteString or #replicateByte refuses a negative | Midgard's size check, conformance tests | "range failures", dead | time-lock | measured: 103 and 88 bits against 49 | lost; the second is wrong over 8,192 |
| #writeBits plus #countSetBits: all different, or n different | catalyst `pisUniqueSet`, CIP-122/123 | no | two-of-three | can't: it needs a list of integers, ours are Data. With a Value: 380 bits, 549 run, measured | lost |
| First key by #equalsData, later ones as bytes | catalyst `phasDataCS`, `ptxSignedByPkh` | yes (bytes from about 4 runs) | owner | not built: needs both forms | lost by count |
| Sum all outputs to an address with #unionValue, compare once | wsc-poc `accumulateOutputsAtCred` | no | shop, swap | not built | **wrong**: two halves would pass |
| Redeemers are sorted, so drop n-1 and look at one | catalyst `penforceNSpendRedeemers` | the order, yes | one-redeemer check | not built | wrong here: it counts spends, we need exactly one of any kind |
| Array as a table, #indexArray as a picker | CIP-138, Plinth docs | yes | - | atlas | lost |
| Whole-value cuts and counts: #policies, #keepPolicies, #dropPolicies, #assetCount; `case` on Data | CIP-168, data-01 to 05 | case on Data yes | - | - | not before protocol 12 |

## Why "is this key in this list" has no whole-list builtin
By type (count, from the 101 signatures): the builtins that take a list are #chooseList, #mkCons, #headList, #tailList, #nullList, #constrData, #mapData, #listData, #dropList, #listToArray, #writeBits and the two multi-scalar ones. The last three want integers or curve points, and nothing turns a list of Data into those without a loop. The others never look at what an element holds. Once the list is Data again only #equalsData and #serialiseData look inside: the first needs the whole list known, the second costs 193 or more before any byte search starts. #unValueData needs a map of maps with byte keys, and signers are a list. So a loop stays.

Equality in the same way: only an integer difference makes "equal" a number that `case` takes with one branch. For bytes and Data every other route needs at least one builtin more (79 bits against 54 for bytes).

## `case` on constants
The 26 conformance tests that aren't about Data agree with the atlas: one branch on a bool needs false, unit and pair need exactly one branch, a list one or two, an integer any number, and a negative one fails. `case` on a Value fails on the judge's machine (measured). No behaviour there that we don't use.

## Not checked
- `v/shop-miss-value.src` is only a copy of the live shop, left over: ignore it.
- None of the losing programs had the full check. `--check`'s 10,002 cases weren't used either: `run.py` uses the 6,000 dumped ones.
- Not read: the metatheory, ply, Helios, OpShin, Pebble, JuLC, Marlowe's code, the cost-model discussions, Midgard's pull requests, and most of Hydra. Plutarch-extra isn't in the Plutarch repository any more and I didn't look for it elsewhere.
- The multi-scalar and pairing builtins weren't priced: no input of the right type.
- Whether some mix of these with a new layout pays. I put each lead into the live layout, or for the two-of-three into a plain one of my own.

## What would have to change
- Two-of-three by set difference: about 49 bits and 390 of run. It would need longer lists in the scored transactions, where one #insertCoin a signer beats three comparisons.
- Shop with the pair constant: 10 bits. Its 13.84 of run is real.
- Any contract that asks for ADA and a token in one output should use one #valueContains.
