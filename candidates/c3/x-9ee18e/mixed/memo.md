# mixed: one walk over elements of mixed kinds (session 9ee18e, 31 December 2026)

**No find. Nothing under a live price, and no new layout close to one.**
**Walking a record's fields with a searching loop can't pay here: one wrong element costs 28 to 51 bits when every scored run passes it, and the most a walk can save on it is about 22.**

"0 wrong" is check.sh only (10,003 transactions for two-of-three, 14,046 for the escrow). No other check was run on any file.

## The measurement behind the verdict (`miss.py`, evaluated with lab/uplc.py on made-up lists)
| Loop | One wrong element in front | In bits |
|---|---|---|
| escrow's W, whole element, on signers | 156.7 lovelace, 11 steps | 28 |
| two-of-three, one signer against the keys | 191.3, 16 steps | 35 |
| escrow's W on whole outputs | 249.1, 11 steps | 45 |
| counter, first field of each input | 281.9, 26 steps | 51 |

The brief's 25 bits counts little more than the comparison; going round again is the other half. The number is for an element passed on every scored run. Passed on one of the escrow's two, it's half; on one of three for two-of-three, a third.

What reaching a field costs by the ordinary way (hand count, 12 for the list's name included):
| Way there | Bits | Elements passed | A walk would cost |
|---|---|---|---|
| second element, `(case l (\ _ #headList))` | 37, against 27 to 31 for the first | 1 | 28 to 51 |
| `[#headList [#dropList 8 l]]` | 72, any n up to 63 | 8 | 224 to 408 |
| last of the context, last of info, only one of Some | about 132 in the live program | 3 | 84 or more, plus the loop and the change from record to list |

So "start earlier and rely on wrong elements never being equal" is right about the ledger and loses on price. "End later" is free on scored runs, but only two-of-three has an end branch that no scored run reaches (54 bits), so that's the only place where the principle has room.

## Designs
Live: two-of-three g668 5,002.52 (668 bits); escrow 10,288.57 (1,471); counter 7,720.39 (975).
| File | Contract | Price | Bits | Principle | Part to blame |
|---|---|---|---|---|---|
| t-start | two-of-three | 5,274.26 | **664** | start, end of the keys and going on after a hit are one function `q = \ s l (case l (case KEYS [s s]))`; main is `[f [f SIGNERS]]`, the end `(\ _ [q s])` | KEYS is dug out for each search: two digs a scored run, 272 more run |
| t-start-once | two-of-three | 5,152.83 | 684 | the same, keys opened once for each `[q s]` | the extra lambda pair, 20 bits |
| t-start-named | two-of-three | 5,201.29 | 684 | the same, keys named outside | the name, 20 bits, and opening them again at each search |
| t-op | two-of-three | 5,241.84 | 672 | one opener for context, transaction, info and option | the opener costs 82 bits and its steps; four uses don't earn it |
| t-last | two-of-three | 5,913.98 | 752 | a walk to a record's last field, three times: context, info, option. It compares nothing, so it's the cheapest walk there is | the walk is 84 bits over, and it visits 6 elements. Even so 912 over |
| e-h | escrow | 10,712.62 | 1,527 | the search hands back the element itself, so the inputs' test is just `[O (\ r _ [#equalsData r own])]` and "second field" serves twice | saves 43 bits in that test, but signers and payment live off the waiting `#headList`: two `(\ _ #headList)` wrappers and a name |

t-last refuses everything but a spend: mint ends on bytes, a withdrawal on a hash, a vote on a credential or bytes, a certificate on bytes, a number or a record, a proposal on its governance action, a record. None is a list, so #unListData fails. (By reading; check.sh has no certificates, votes or proposals.)

## Counted by hand only
| Idea | Contract | Bits against the live one | Why |
|---|---|---|---|
| the keys' loop itself walks the context's fields, and the end opens the last element | two-of-three | over +80, and 3 to 6 comparisons | context, info and option are records, then a list, then bytes: the end needs a #chooseData with its five branches |
| flatten the whole context and look for keys | two-of-three | not exact | keys occur in addresses too |
| look for a signer in the fields from 8 on, not in the signers | two-of-three | not a layout | the fields still have to be entered, by a type test |
| one inner "is it a key" that gives true or false | two-of-three | +25 | a second knot |
| inputs flattened to reference, output, reference, .. so that `[#equalsData own]` is the test | escrow | over +70 | saves 83 in the test; the flattening loop is over 150, and W gives `#headList` without the list it should go into |
| the hit is `[k h]`, k handed in | escrow | +60 | an argument in all three uses |
| a loop of its own for the inputs, without `constr 1` | escrow | +90 | the loop again |
| the hit rebuilds a list, `[#mkCons h]` | escrow | over +30 | signers and payment then need the second element |
| the purpose taken from the redeemers map (one entry, `Constr 1 [ref]`), which also proves one redeemer | counter | about +106 | the pick leaves the end (-99), but the number is still only in info; and a hit's `(case V k)` fails on an empty V |
| a miss doesn't drop the element's other fields but walks them | counter | not possible | the walk opens records, and a value is a map: it fails on ordinary outputs |
| the output search starts in the inputs | counter | no gain | right (no address equals a reference), but 51 bits for each input passed. count-hand's g1 and s1 built it: 335 dear |

## Bigger wholes
- Two-of-three: signers and keys are the only places with the hashes; no whole holds "two of them" while strangers may sign.
- Counter: own output with n + 1 would be one comparison, but the reference script is free in ours.ak (x-f4d10f/whole found the same).
- Escrow: the payment is one already. The own input can't be: its output isn't known before it's found.

## What's new against the memos
- The price of a wrong element, by loop. Any idea that walks to a field can be thrown out by it without building.
- t-start: main, end and start as one function on Data, 664 bits. two5's asc-p uses one start that's also the end, but on the later-keys idea; I didn't find this form on g668's.
- e-h: a hit that gives the element, priced on today's escrow.

## What would have to change
- t-start: at 663 bits its run must fall from 1,578 to 1,260, at 655 to 1,304. The second dig is about 270 of that. So: one bit off anywhere **and** the keys dug once for nothing. A machine search could take q as the open part, with body, end and main fixed. I don't expect it: the two ways I built to dig once both cost 20 bits.
- e-h: 56 bits and 424 lovelace over. It needs signers and payment to accept an element where they now take `#headList`.
- A walk pays only if a wrong element costs under about 22 bits, or a contract's field sits where the scored runs don't pass anything.

## Not checked
Batches, people.mjs, verify.sh, the full check; no search was started; no counter program was built, only counted.
