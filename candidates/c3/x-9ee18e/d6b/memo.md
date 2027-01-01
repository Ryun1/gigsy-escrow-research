# Escrow: our own reference with the opener by #dropList (agent d6b, session 9ee18e, 31 December 2026)

**No find, and I think this way is closed for d6b's frame.** Cheapest way back to the reference: 19 bits over d6b (`UNSAFE-n-cr`, 10,321.27, 1,479 bits); the old number on the same scale is 39. It needs 24 bits less and refuses datums with a tag other than 0.
**The nearest right one is `x-n-cr-two.src`, 10,562.77, 1,526 bits, 0 wrong of 17,418.** The opener that drops by the tag can't open a datum of any tag; opening it by hand costs 44 to 47 bits, more than the 31 the opener saves in all.
Measured = `check.sh` (17,418 cases) and fractions/price.py. Counted = by hand. No verify.sh (nothing within 100), no batch or full check, no search.

## The sum
| | Bits |
|---|---|
| opener by #dropList | -5 |
| info, `Some`, datum opened in one chain `[O [O [O K]]]`, no names for info's fields | -26 |
| d6b without the reference's name | 1,417 + X, X = the bits it takes to read the reference |
| room for X | **38** at up to 8 more run (1,455 bits) |
| room for X with a datum of any tag | **none** (38 - 44) |

**Why X can't reach 38 (an argument, not a search).** Only two records hold our reference: info `Constr 1 [own, datum]` and the redeemers map's key `Constr 1 [own]`. Both have tag 1 and the reference first, so this opener always drops it. So it takes a second #unConstrData (15 with its application), a `case` (6), something that takes the first field (19, or 12 as a name) and the record itself (12 or more). That's 45 with `(\ _ #headList)` named (naming nets -1 with five uses), even if info had a name for nothing. A named "first field of" is 64 bits to define, saves 24 at each of two other uses, and is 28 here: 44. The record doesn't come for nothing: 30 or 31 bits, not 12.

## Built, against d6b (1,460 bits, award 2,662.6, refund 1,421.4)
All UNSAFE files here refuse the same 3 cases, a datum whose tag isn't 0, and nothing else, unless noted.
| File | Price | Bits | Award | Refund | How the reference is read |
|---|---|---|---|---|---|
| **UNSAFE-n-cr** | 10,321.27 | +19 | +97.3 | +5.3 | N = `(\ _ #headList)` named; info is `(case cr N)`, 30 bits; X = 63 |
| UNSAFE-n-more | 10,361.81 | +20 | +90.3 | +5.3 | the same from `[#headList more]`, 31; as e-left's |
| UNSAFE-f-more | 10,392.96 | +20 | +131.9 | +26.1 | F = "first field of" named: winner, start, reference |
| UNSAFE-i-more | 10,385.03 | +28 | +69.6 | -15.5 | written out, X = 71. The same program as e-left's |
| UNSAFE-i-bound | 10,391.50 | +29 | +61.7 | +5.3 | info named once, used twice |
| UNSAFE-y-cr | 10,487.89 | +37 | +131.9 | +39.9 | one opening for two paths, N named (below) |
| UNSAFE-y-more | 10,463.65 | +39 | +104.2 | +19.1 | the same, written out |
| UNSAFE-hand-snd | 10,405.37 | +39 | +5.1 | +1.7 | info opened by hand, #sndPair: the old 39 |
| UNSAFE-hand-two | 10,393.29 | +42 | -7.0 | -10.4 | info opened by hand, two cases. The only one that runs less |
| UNSAFE-d3 | 10,515.58 | +43 | +159.6 | +67.6 | n-cr with `D = (\ k [O [O k]])` named, three uses |
| UNSAFE-fl | 10,528.88 | +44 | +160.5 | +5.3 | "first field of a list's head" named: winner from the redeemer's fields, reference from `more` |
| UNSAFE-n-ofs | 10,473.28 | +46 | +43.3 | +11.3 | info's field list named, both fields read from it |
| UNSAFE-d4-tx | 10,691.39 | +53 | +335.2 | +67.6 | D also opens winner, credential, key |
| UNSAFE-d4-mk | 10,789.84 | +68 | +356.1 | +67.6 | the same, the key put back in a list for the payment's hit |
| UNSAFE-map-key | 10,756.70 | +88 | +155.3 | +26.1 | from the map's only key |
| UNSAFE-whole-info | 10,951.60 | +116 | +193.2 | +26.1 | `info == Constr 1 [r, Some datum]`, built for each input |
| **x-n-cr-two** | 10,562.77 | +66 | +74.8 | -17.2 | n-cr, datum's fields whatever its tag, by two cases. **0 wrong** |
| x-n-cr | 10,574.86 | +63 | +86.8 | -5.1 | the same by #sndPair. 0 wrong |
| x-i-more | 10,594.63 | +72 | +59.2 | -25.9 | i-more, datum by #sndPair. 0 wrong |
| UNSAFE-hole-first-input | 9,614.30 | -92 | | | takes the first input as ours. A test for ours may cost 87 bits and 118.7 of run, or 95 and 74.7, with the datum's tag let be |
In every file but hand-*, y-*, n-ofs and whole-info the reference is read again for each input looked at. Not tested for budget with many inputs.

## 1. Where the reference can be reached
At the last `case` with the dropping opener; bits with N named. The map and `y` serve an award only.
| Place | Names there | Bits for the record | Bits for the reference |
|---|---|---|---|
| info, through the context's list | `cr` = [red, info] | 30 | 63 |
| info, through its tail | `more` = [info] | 31 | 64 |
| info by name | needs a lambda and an argument, +20 | 12 | 45 (65) |
| redeemers map's key | none, the map has to be named and the pair opened | 70 or more | about 110 |
| inputs | `ins`, but which one is the question | - | - |
Left by the chain, in order: poster, `[deadline]`, then three []: `Some`'s, info's after the drop, and `more`'s. None holds the reference.

## 2. Comparing something else
| Compared | Bits against X = 63 | |
|---|---|---|
| info whole with `Constr 1 [r, Some datum]` | +97 | measured |
| the map's key with `Constr 1 [r]` | +45 or more; the key itself is about 77 | counted |
| the whole map with `[(Constr 1 [r], red)]`: our input and one redeemer in one equality | about 145 more than both separately | counted |
| field lists, by #listData | +30 or more | counted; the input's list has the output behind the reference |
| input's datum with ours | shorter | wrong: anybody can lock the same datum elsewhere |
| input at a script, with one redeemer | shorter | wrong: a native script needs no redeemer |

## 3. What the dropping opener proves, call by call
| Record | Tag | Still right? | New for nothing |
|---|---|---|---|
| context, transaction, range, bound, input, output | always 0 | yes | nothing |
| info | 1 | gives `Some datum` alone | only a spend gets through: a mint leaves its policy, bytes; withdrawal, certificate, vote and proposal leave nothing. d6b has that too, through shapes, so it frees no check |
| option | 0, None is 1 | yes, None fails as before | nothing |
| datum | the locker's choice | **only for tag 0** | a proof nobody wants |
| the bound's kind (now by hand) | 1 with a start | no, the time is dropped | must stay by hand |
| winner, credential (now by hand) | 0 | yes | **the winner is a key**: `[O [O (\ key _ _ ..)] w]` is 60 bits for 77, script winners drop their hash |
The last one looked best: it frees `kt`, and gives D its fourth use. It loses because the payment's hit is `#headList`, which now eats the credential's field list and so hands over the key. With the key by name that list is gone; another costs 23 to 47 bits (d4-*).
"No field after the winner" and "one redeemer" aren't touched by the opener.

## 4. Openers in between
| Opener | Bits against today's | |
|---|---|---|
| by #sndPair, keeps both fields | -3, run +96.7 | measured by others |
| gives the tag on, `(\ k x (case [#unConstrData x] k))` | -26, then +26 for each of the seven or more uses that want head and tail | counted |
| a list's head opened, tag and fields given (`H l`), for red and info | 83 to define; the front part is 7 less than d6b's if it replaced O, but context, range, input and output then cost 120 more | counted |
| leaves the record under its fields | +16, and a lambda at every call | counted |
| O with the number to drop as an argument | +16 or more a call | counted |
| both openers named | +54 at least | counted: the second saves 26 |
| two calls joined, D | +8 with three uses; +24 in n-cr | measured |
Only info wants its first field kept; the datum wants its tag ignored; all others don't care.

## One new thing for the solver
**One opening for the award's reference and the refund's start** (y-*): `Y = first field of (case tag INFO bnd)`. The tag picks the record and the fields pick the path, so a tag that doesn't belong to its path gives a time where a reference is wanted (no input found) or a reference where a number is wanted (refused). That **ties tag to path without the list pick**. Here it's +11 on i-more and +18 on n-cr, since d6b's list pick proves the same and has to stay for the deadline.

## What would have to change
- A datum always of tag 0, and X = 38. The first is the rule's to say, the second I argue can't be had here.
- For a frame that names info anyway, X is 45, and the opener still saves 31: that's 7 bits short, not 24.

## Not checked
The counted rows. Long input lists (budget). Orders where red is opened after the datum. The 38-bit argument is about reading the reference; it doesn't cover a frame that finds what was locked without it.

`gen.py` writes and prices all; `which3.py` lists wrong cases; `prices.txt`, `check.txt` outputs.
