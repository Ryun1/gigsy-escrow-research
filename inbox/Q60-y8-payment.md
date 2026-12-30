# Q60 (y8), part 3: the payment, by machine

**Result: no new best, and no rewrite of the payment that saves bits at a fair price. The outputs lead (4 bits less) has no free absorber for the winner's key.**
K, the last two fields, was fixed (X8 has it). Nothing priced under 11,047, so no `--full` or judge run.
"Complete to N" means every term in the stated grammar up to N bits was tried. The grammars are var, lam, app, one- and two-branch case and the listed builtins.

## Fragments
| Fragment | Today, bits | Searched | Verdict |
|---|---|---|---|
| Lock test that hands over the output (`syn5 T`) | 111 | complete to 118 | least; next is 115 |
| Lock test that hands over the value itself (`syn5 TM`) | none | none to 138, complete | ties at 150; **139 to 149 not settled** (149 timed out) |
| Search result to value (`syn4 D`) | 83 | complete to 88 | least, one way |
| Output to value in front of the tail (`syn7 B`) | 86 | complete to 92 | least, one way |
| Call round the outputs (`syn4 C`) | 69 | complete to 69 | least, one way |
| Winner's fields to credential, w in front of a list, and the rest (`syn7 A`) | 141 by hand (140 with `open`) | none to 122, complete | **123 to 139 not settled** |
| Credential and outputs to the winner's key, tag judged (`syn6 G`) | 121 | complete to 121 | least, one way |
| The same with the poster comparison (`syn6 F`) | 152 | none to 148, complete | **nothing saves 4 bits or more**; 149 to 151 not searched |

- The locked value is 182 = 32 (`[[search T] ins]`) + 111 + 39 (outer opener). A test that reaches the value saves only at 149 or less. Best by hand is 157.
- G and F rest on an assumption used for pruning: search, PAY, transaction and credential (and poster in F) each appear, and at least two more leaves
  are needed (one with another hit), each a list builtin or a bound variable, not a second copy of a name. Their grammar has no mkCons, chooseList, nullList or constr.

## Outputs entered as `(case [#tailList txr] [search PAY])` (X12's lead)
- It needs the key in 117 bits, or key and poster comparison in 148. With `#headList` as the hit there is nothing under 121, and nothing with the comparison at 148. The rest list was in the test data, fee included.
- Other bare hits (chooseList, tailList, nullList, dropList, identity): nothing under 121 either. dropList ties at 121:
  `[#headList (case [#unConstrData cred] [[search E] (case txr (\ _ #headList))])]`. The other searches would need refitting for it; not built.

## By reasoning, not by search
- The hit is `#headList`, so its result is one Data value. `constr 1` must carry exactly one field, a list. A function or partial builtin as the field fails.
- An argument waiting behind the search would be applied to a Data value, so it fails too. A miss that pushes head and tail spoils a later hit.
- Building the expected output inside the lock's test costs an extra mkCons, since only the head of the hit's list gets out.
- Each output field needs its own mkCons. Naming mkCons costs 59 bits against 45, naming constrData 59 against 54.
- `case OUTS [search E]` gives the hit the rest of the outputs, so the credential's fields can't be what it eats.

## Whole programs (fast check: 0 wrong of 143,416 where marked)
| File | Change | Award | Bits | Steps | Check |
|---|---|---|---|---|---|
| `v1-e1-inside` | value reached inside the lock's test | 11,090 (e1: 11,091) | 1479 (e1: 1472) | 313.8 | 0 wrong |
| `v1-c10-inside` | the same on c10 | 11,090 (c10: 11,047) | 1517 (c10: 1509) | 282.8 | priced only |
| `v2-e1-wopen` | w read as `[#headList fields]`, credential by `open` | 11,116 | 1471 | 322.8 | 0 wrong |
- `v1` costs 7 or 8 bits and one step but fewer builtin units: about 1 lovelace less where the bits fall in padding. It is worth trying on a finished program with 7 spare bits.
- `v2` gives e1 its 1 real bit and one byte, but 10 more steps cost more than the byte saves.

## Checks on the tool
- G finds today's 121-bit term. F's own term (152) was not reached: that run would pass the time limit. F differs from G only by the comparison.
- The bound in `syn7 A` was too high for a while; `a124.txt` and `a134.txt` come from that version and are not used. `a122.txt` is from the corrected one.
- Machine load was about 150, so several runs were cut short by their time limit.
