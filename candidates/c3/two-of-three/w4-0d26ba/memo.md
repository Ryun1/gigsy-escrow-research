# two-of-three, fourth folder (third round, fresh eyes), session 0d26ba, 30 December 2026

Nothing under 5,087. Structures were worked out before reading the memos in w2 and w3; several turned out to be theirs already.
"Built" = file here, priced with raw.py. "Count" = bits counted by hand, never run. Hand counts of k5, a1, b1, b2 and c1 agreed with the tool to the bit.
Reference: k5 = 681 bits = header 24, context 66, signers' cell 88, keys 147, comparison 73, loops 283.

## Built (suffix d = #equalsData, 30 bits less, about 44 lovelace a comparison more)
| File | Before rounding | Bits | Steps | What | Why it lost |
|---|---|---|---|---|---|
| c0, c0d | 5,088.46, 5,103.56 | 681, 651 | 159, 141.7 | control: k5, k5d | |
| c1, c1d | 5,207.72, 5,222.82 | 674, 644 | 176.3, 159 | k5, signers dug out of the transaction for every key | 7 bits less, 17.3 steps more. 0 wrong of 10,003 for c1 |
| b2, b2d | 5,283.78, 5,298.88 | 685, 655 | 187, 169.7 | one opener for all four records; context and transaction opened with nothing named | the opener's 82 bits don't come back, 28 steps more |
| b1, b1d | 5,362.12, 5,421.28 | 678, 648 | 199.3, 182 | b2, signers' cell dug out for every key | under 679 bits, 40 steps too many |
| d1, d1d | 5,493.56, 5,508.66 | 748, 718 | 166.7, 149.3 | the phase is how many arguments still wait: a hit is `(case m w unit)`; unit with arguments left over is a refusal, so no wrapper | a hit 29 bits more, a miss 32, lambdas 4 |
| a1, a1d | 5,539.85, 5,554.95 | 753, 723 | 167, 149.7 | no inner function: the signers left are the last argument, handed on unnamed | the signers' list is written out three times |
b, a and d were priced only: no wrong-answer count, no people.mjs, no batch check. c1 had the quick count only.

## By count
- **Pick by a test, `(case L [#ifThenElse T])`**: here the choice is between "go on with this function" and "return m". m is 12 bits and `(case T miss m)` 7 more, already the least. A pick pays only when the two answers are the head and tail of one list; hit and miss want m and a call. `[#ifThenElse T m n]` is 43 bits dearer than `(case T n m)`.
- **Pick by a length (`#chooseList`)**: no list's length says anything until it's built from hits, and building needs #mkCons (23 bits and its arguments) in a loop.
- **A miss kept in the data** (a list or the closed signers' field as a life, #tailList or an unwrap a miss): then the end of the keys must be a success, so all three keys are always looked at: 5 comparisons against 4.33. That's d6/n6 in w3 (692 and 706 bits, 33 to 36 steps more).
- **Order**: #lessThanByteString could stop a search for a missing key early, as signers are sorted, but the last step still needs an equality: a second test, 73 bits and up. A one-pass merge needs sorted keys; the datum's can come in any order (they happen to be sorted in the scored runs, which no exact contract may use).
- **Majority as "the first two answers agree, else the third"**: the state has three values (none yet, hit, miss), so two handlers and a start: well over 60 bits.
- **The dual, "find the first key that's missing, then no other"**: a miss on the last key and success both leave an empty list, so they can't be told apart without a flag; and it looks at every key.
- **A Value as a set** (insert the keys with 1, then the signers with 0, which removes them; one fold used twice): about 458 bits against k5's 356 for the same part, before the empty value's exact size. #insertCoin also takes four arguments.
- **One list, keys in front of signers, look for a repeat**: saves 27 bits of `[#unListData s]`, but joining the lists is a loop with #mkCons, about 100.
- **Signers outside with the "self last" trick**: 694 bits, and wrong: any number of signers may miss, and after one miss the argument is the inner search. With an honest self it's 5,116 (710 bits), which needs 703 for 5,071.
- **Signers outside on Data**: 680 bits, about 5,160; 679 would give about 5,116.
- **The wrapper** `[(\ _ unit) R]`, 18: `(case R unit)` needs R to be a unit, false, 0 or an empty constr, but both phases run the same code and the first must give a list. To drop the wrapper a unit leaf (10) and a choice between the phases must fit in 16 bits or fewer; a choice alone is 7 plus its scrutinee, 12.
- **Giving up `z`**: `z` costs 48 bits (lambda 4, use 12, two calls 32). Self-application made once at the start costs 68.
- **`\ t [t t]` for both loops**: 4 bits over.

## 0.73 lovelace at 686 bits
One usable bit is left there. Known trades: `(case X (\ h _ ..))` for #headList is 0.92 for 7 bits (681 + 7 = 688, one too many); the context opened without #dropList is 1.72 for 5 bits (that is best-5087). #tailList for #headList, one place less in #dropList and other comparisons are 0.1 to 0.15 each, and none fits a place here. A whole step for 6 bits or fewer: none found.

## Worth a machine search
None of these. c1 (674 bits, 3 over a byte) would only reach about 5,164.

Files: `gen.py` writes all the programs.
