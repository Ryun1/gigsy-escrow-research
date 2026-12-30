# Q18: exotic builtin census (n1-exotic, 2026-12-28): refuted

No builtin outside the usual dozen beats what the entries do. Best EXACT with one: `ada-head-exact.src` 13,195 (1764 bits), worse than
13,166 (`n1-object/v12-exact-lov-first.src`). Best HASH-ONLY: `ada-head.src` 12,918 (1714 bits; same as `r2-value/vc-strip.src`).
Files in `candidates/n1-exotic/`. Prices are from the judge's own machine (`ext.py` has its own encoder, checked against aiken).
Force counts of all 101 builtins and the failure cases were run there too (`probe.py`, `sem.py`). No official judge or `ar measure` run.

## Census (bits include forces, not the two or more `app`s; price = builtin alone, lovelace, at our sizes)
| Builtins | Bits | Price | Behaviour | Whole job? |
|---|---|---|---|---|
| listToArray / indexArray / lengthOfArray | 15 each | 8 at 4 fields, 30 at 16 / 19 / 17 | index < 0 or >= length fails; `case` on an array fails | field access: 34 bits a use against 16 for f0/f1. No |
| multiIndexArray | - | - | not in the cost list or in Scalus | not usable |
| unValueData | 11 | 31 (ADA), more with tokens | fails on zero, empty inner map, unsorted, duplicate or long keys, non-map | distinct keys only if already sorted by key; inputs are not |
| lookupCoin | 11 | 17 | absent = 0; both keys must be bytestrings, ADA needs `$ $` | ADA, as in the record |
| valueContains | 11 | 47 | false if short; fails on any negative amount | ADA and tokens together: UNSAFE alone |
| insertCoin / unionValue / scaleValue / valueData | 11 | 4-37 | insert 0 deletes; union drops zeros; scale is linear | cannot single out ADA without `$ $` |
| mapData, mkCons, mkNilPairData, mkPairData, constrData, listData | 11 (mkCons 15) | 2-7 | constrData fails on a negative tag | cut to ADA (97 bits); build Constr 0 [poster] (66) |
| dropList | 15 | 9 + 0.14 per item | negative count drops nothing | as a time gate: 508,000 for one hour in ms, and equality passes |
| integerToByteString, replicateByte | 11 | 88 / 13 | fail on negative (replicateByte also above 8192) | start >= deadline, not >: needs an extra -1. No |
| readBit, writeBits, countSetBits, findFirstSetBit, shift, xor, and/or | 11 | 7-21 | readBit fails out of range | needs bytes; lists give none |
| serialiseData | 11 | 255 signers, 379 address, 2,997 an input | the only list-to-bytes route | too dear; no substring search exists |
| slice, indexByteString, lessThan(Equals)ByteString, byteStringToInteger | 11 | 2-75 | index out of range fails, slice clamps | serialised amounts do compare in order, but +616 of run time |
| hashes, signatures, BLS, multi-scalar | 11 | hashes 17-182; signatures 3,000-4,000; BLS 3,800 to hash, 23,000 multi-scalar | signatures fail on wrong lengths | nothing to hash or verify here |
| chooseData, chooseUnit, trace, ifThenElse | 15 | 4-9 | | `case` is shorter |
| expModInteger | 11 | 57 | fails if the modulus is <= 0 or there is no inverse | no |

## Built and tested (quick test, 2,896 transactions; 0 differences unless said)
| File | Award | Bits | Idea |
|---|---|---|---|
| UNSAFE-contains / -exact | 12,265 / 12,542 | 1617 / 1667 | valueContains alone; 184 differences, demands the lock's tokens |
| ada-head / ada-case / ada-union | 12,918 / 12,961 / 13,191 | 1714 / 1721 / 1752 | cut the lock to ADA / in a branch / add the lock's tokens to the output |
| drop-f1 / array-f1 | 13,057 / 13,094 | 1741 | f1 through dropList / through an array |
| union-scale / insert-contains-e | 13,188 / 13,302 | 1763 / 1775 | one lookup of out - lock / put the lock's ADA into the output, then contains |
| map-twice2 | 13,434 | 1755 | open the two maps with one shared helper |
| array-tx / array-fields | 13,531 / 15,691 | 1823 / 2115 | transaction, or every record, as an array |
| value-count / value-count2 | 16,932 / 18,230 | 2195 / 2283 | count the locks in a Value keyed by credential hash, starting from the mint field |

## Exhaustive searches for each test on its own
All terms over the non-crypto builtins, by exact bits, merged when equal on the test vectors. Also `case` that opens a map, its first pair or a
credential. Not covered: other lambdas, or one term doing two jobs. No cheaper form exists there than:
- Lovelace, tokens ignored (`lovenum.py`, to 175 bits): 168 (union form); valueContains alone is 73. So the cut costs at least 95 bits,
  against about 57 needed hash-only and about 25 needed exact. With a shared reader (`sharedenum.py`): 171 by serialising (slow), 175 for lookupCoin.
- Exact self-award (`exactenum.py`, to 126 bits): 125, today's `[#constrData zero [#mkCons SIG nil]]`. The hash-only form is 75.
- Refund time and same credential (`jobenum.py`): 137 and 123 bits, both as in the record.

Rewrite beam (`beam1.py`, 2 rounds, about 18,000 candidates, stopped by its time limit) from the two exact files found nothing.
Open: a term that does two of these jobs at once, or a smaller skeleton. Local swaps of a single test are finished.
