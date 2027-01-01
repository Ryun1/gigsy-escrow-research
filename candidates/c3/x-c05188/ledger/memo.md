# Facts of the script context as shortcuts (session c05188, ledger, 31 December 2026)

**No find; nothing went to keep.sh.** Every value our programs need lies in one place, or in a second one that is further away or isn't always there. No fact removes a check. One new layout ties the swap to within 0.11: `w-info-as-value.src`, 6,229.29, 847 bits.

"Measured" is `tools-b87ff1/check.sh`: price, and 0 wrong of 10,002 unless the row says otherwise. None had the full check. "Counted" is by hand, or by `bits.py`, which gives a road's bits with every name at 12. `mk.py` writes the programs, except `w-848-info-as-value` (made in the shell the same way).
Sources: IntersectMBO/cardano-ledger master, `Conway/TxInfo.hs`, `Alonzo/Plutus/TxInfo.hs`, `Babbage/TxInfo.hs`, read today; rows marked f are from `x-f4d10f/facts/memo.md` and weren't read again. Master can be ahead of protocol 11.

## 1. The fields, and what the ledger promises
| Field | Promised (rule) | Only in the tests |
|---|---|---|
| 0 inputs | ascending, no repeats (`Set.toList`), ours among them f | each from its own transaction |
| 1 reference inputs | ascending; none is also spent, from protocol 11 (`checkReferenceInputsNotDisjointFromInputs`) | |
| 2 outputs | in the order the sender chose; may be none | nearly always a last one with the change |
| 3 fee | a number | 0.3 ADA or a bit more |
| 4 mint | ascending, no ADA entry, can be negative (`transMintValue`) | never negative, one name a policy |
| 5 certificates, 13 proposals | in the sender's order | always empty |
| 6 withdrawals | a map, credential to amount | always of 0 |
| 7 range | lower: tag 0 with no field, or tag 1 with a time; always closed. Upper: tag 1 or 2 (`transValidityInterval`) | whole seconds (on a real network that follows from its slot length, not from a rule) |
| 8 signers | ascending, no repeats, may be none (`transTxBodyReqSignerHashes`) | few |
| 9 redeemers | one entry for each Plutus script that runs, in the order of its purposes, so never empty (`transTxRedeemers`, f) | |
| 10 datums | the ones in the witnesses, by hash (`transTxWitsDatums`) | only those of hashed inputs |
| 11 id | 32 bytes | the same every time |
| 12 votes | a map. A key can vote, so it isn't empty just because one script runs | always empty |
| 14, 15 treasury, donation | an option; a donation of 0 is none | always none |
| redeemer | anything | |
| purpose | spend: reference, option. Mint, withdrawal, vote: one field. Certificate, proposal: a number, then a record | no certificate, vote or proposal |

## 2. Every place that holds what we need
| Value | Place | Bits | Usable? |
|---|---|---|---|
| datum | info's second field, then the option's first | 107 written out; 54 on time-lock with g | the one that's always there |
| | own output in the inputs | 112, after finding our input | no: a lock can hold a hash instead |
| | datums map | 132 | no: only for a hash, and others can be in it |
| | the only redeemer entry | - | no: it has our reference and the redeemer, not the datum |
| start | range, lower, kind, first | 147; 99 with g | the only place. The upper bound is later than the start, so it proves nothing |
| signers | field 8 from the front | 87 | yes |
| | the tail after the range | 19, then #unListData | in use on time-lock |
| | from the end | - | 8th from the end, no nearer |
| | a wallet's address among the inputs | - | no: a spent wallet coin does mean its key signed the transaction, but the signers field holds only those the sender listed, and the organiser reads that |
| outputs | field 2 from t (the transaction without its first field) | 37 | yes; 72 from all the fields |
| number of redeemers | field 9 | 87 to the map, see `x-398a15/field9` | the only place. Native scripts have no entry, so no other field counts Plutus scripts |
| our reference | info's first field | 52 | yes |
| | key of the only entry | 97 with the map in hand | dearer |
| redeemer | context's second field | 31 | yes |
| | value of the only entry | 57 with the map in hand | dearer |
| ADA | #lookupCoin with two empty strings | 99 | yes |
| | first entry twice (ADA always comes first) | 107 | dearer: `s-first-heads` |
| token amount | #lookupCoin | - | walking the map needs a search of our own |

## 3. Refusals that come free from a shape
In use already in the bests (no bits left to win):
- a mint, withdrawal or vote has no second field; a certificate's or proposal's doesn't have the datum's shape;
- no start has no field; a missing datum has no field; an empty list has no branch;
- a tail where Data is wanted (the one-redeemer pick).

Free, and no use for them here:
- A hash is bytes: #unConstrData, #unIData and #unListData refuse it. Useful only where a datum is read from an output (counter, escrow).
- The mint has no ADA entry, so #lookupCoin with empty strings gives 0 on it: a 0 for 99 bits, against 18 for the constant.
- #unValueData refuses the redeemers map and the withdrawals, whose keys aren't bytes. The votes too. That separates kinds of map, which we never need.
- A number below 0 is refused by #integerToByteString and #replicateByte. For `start - opens` the result still has to be used up; `case` on #lessThanInteger refuses for 6 bits and a step.

## 4. Order and size
- **Signers ascend.** The walk could stop at the first signer above the owner. It never pays: both scored transactions hit at once, and the test needs both keys as bytes. `t-ascend`.
- **ADA first, amounts above 0 in an output.** Says nothing about the price in the datum, which the organiser's contract lets be 0 or less.
- **#equalsData** costs by the smaller side. For equal values both sides are the same size, and a hit has to compare the whole address or key, so no smaller thing will do.
- **#dropList** costs 0.141 a place. The swap is 0.18 too dear, so two places fewer would do. That needs a list that starts two fields later, at no bits: `w-drop7` tries one field later and loses 33 bits.
- **#tailList for #headList** saves 0.107. Three of them are 0.321; the secret needs 0.334.

## 5. The ideas
Bases: time-lock 4,995.64 (699 bits, 119 steps), shop 5,934.68 (788, 157), swap 6,229.18 (847, 157), secret 2,233.33 (317), owner 3,349.59 (485).

| # | Idea | Price | Bits | Why it lost |
|---|---|---|---|---|
| 1 | **swap: info taken out as a value**, `[[o [o [o F]]] (case i (\ _ #headList))]`: one leftover [] less to skip. `w-info-as-value` | **6,229.29**, measured | 847 | a tie but for #headList in place of #tailList, 0.107 |
| 2 | the same on the 848-bit swap, `w-848-info-as-value` | 6,265.44, measured | 848 | the same 0.107 |
| 3 | the same on the shop, `s-info-as-value` | 5,978.79, measured | 792 | 4 bits more, at the strings' alignment |
| 4 | time-lock: drop 6, let g open the range from the withdrawals' cell, `t-drop6` | 5,417.20, measured | 755 | the list needs a name, and the signers are then 72 bits away |
| 5 | time-lock: stop at the first signer above the owner, `t-ascend` | 5,513.65, measured | 783 | 84 bits, and no miss in the scored transactions |
| 6 | time-lock: keys as bytes, since signers and owner are both bytes, `t-bytes` | 5,127.54, measured | 729 | 30 bits (4 bytes, 176) for 44 less run |
| 7 | time-lock: `<=`, `UNSAFE-t-le` | 4,995.54, measured, 1,292 wrong | 699 | refuses when start = opens. With whole seconds it would still need 1 taken off, and 0.105 isn't 0.64 |
| 8 | shop: ADA is the first entry, twice, `s-first-heads` | 5,991.33, measured | 799 | same as `shop-gap-e` and `2-walk`: 11 bits |
| 9 | the same with `case` for every step, `s-first-twice` | 6,230.26, measured | 833 | 45 bits |
| 10 | shop: the empty name from the value's own first key, `s-name-from-value` | 6,595.15, measured | 881 | 87 bits for a name the constant gives in about 24 |
| 11 | swap: name the fields from 2 on, so the redeemers are 7 away, `w-drop7` | 6,491.39, measured | 880 | 0.141 less for 33 bits |
| 12 | secret: compare as Data, the datum's #unBData gone, `c-as-data` | 2,311.08, measured | 317 | same bits, #equalsData runs 78 dearer |
| 13 | owner: keys as bytes, `o-bytes` | 3,481.49, measured | 515 | 30 bits |
| 14 | owner: the transaction's tag as the number to drop, `o-info-first` | 3,510.87, measured | 506 | 21 bits |
| 15 | shop, swap: our reference or redeemer from the only entry | counted | +26 to +45 | neither contract needs them, and the context's own are nearer |
| 16 | time-lock: the end of the range in place of the start | - | - | wrong: a transaction that starts too early can end late enough |
| 17 | owner, time-lock: a wallet input at the owner's address as proof | - | - | wrong: the organiser reads the listed signers only |
| 18 | shop, swap: "no votes, certificates, proposals, mint or withdrawals" for "one redeemer" | counted | five fields for one | wrong too: native scripts and keys fill those fields without a redeemer, and a second lock is an input |
| 19 | time-lock: refuse by a negative number | counted | 9 or more | a refusal by `case` is 6 bits and a step |

## 6. What would have to change
- **Swap: 0.18.** There are now two tied layouts, 847 bits each, 0.107 apart. Idea 1 read backwards is a trade: where an opener gets `(case l (\ _ #headList))`, `(case [#tailList l] [o ..])` with one more skipped [] is 0.107 less at the same bits. Two such places would win. The present best has already made the one trade there is.
- **Time-lock.** A second place for the start, or a list in hand that begins at field 6 or 7. The ledger has neither.
- **Shop.** The number of redeemers nearer than field 9. The ledger has it nowhere else.

## Not checked
- No full check and no search from any file here, `w-info-as-value` included. It makes the same tests as best-6230 in the same order, so I expect it to be exact.
- Rows marked f, and that a master source equals what protocol 11 runs.
- The bits in table 2 are of the road alone. Handing a value on without a name can make one cheaper inside a program.
