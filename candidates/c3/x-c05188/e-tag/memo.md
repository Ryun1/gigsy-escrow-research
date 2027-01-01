# Escrow, the redeemer's tag (session c05188, agent e-tag, 31 December 2026)

**No find. The tag is now proven for 11 bits instead of 15: `two-a.src`, 10,209.74, 1,458 bits, 0 wrong of 14,046. It needs 3 bits less at up to 7.2 more run** (at 1,455 bits the same run is 10,165.74).

Prices and wrong answers are check.sh's where a file is named, the rest is counted by hand. `build.py` writes the programs, `wrong.py FILE.src [--all]` lists wrong cases by redeemer.

## 1. The 11 bits
    [(\ m [(case tag [#equalsData cre] [#lessThanEqualsInteger START])
           (case fs (\ w ex KEY) DEADLINE)]) SIGNATURE]          in (case .. unit)
e-sign's frame ends both paths in a comparison where false is good. Here the redeemers map is named once, outside both paths. Then the **tag** picks one side of the comparison, already waiting, and the **fields** pick the other.
The choice costs 19. The two paths each had an application and a lambda for the map and now share them, 8 bits. The live way shares one application, 4.

| File | Price | Bits | |
|---|---|---|---|
| **two-a** | 10,209.74 | 1,458 | as above |
| two-b | 10,209.74 | 1,458 | fields pick `[#equalsData KEY]` or `[#lessThanEqualsInteger START]`, tag picks `cre` or the deadline |
| two-t | 10,221.93 | 1,458 | the map's tail is named, `[O [#chooseList t] w]` |
| UNSAFE-p-ctl | 10,107.89 | 1,447 | the same frame without the tag, 40 wrong |

**Why two-a is right, by redeemer**
| | no field | one field | more |
|---|---|---|---|
| tag 0 | `#equalsData` gets a number: refused | the award | `Constr 0 [..]` is no output's datum: refused |
| tag 1 | the refund | `#lessThanEqualsInteger` gets a key: refused | the same |
| 2 and up | no branch: refused | the same | the same |
- Signature: an argument, so evaluated on both paths. One redeemer: the pick gives a list if there are two, and #unConstrData refuses it. A refund never opens the map.
- Credential tag 0: the payment's own tag is `kt`. Tag 1: no output has it, with an extra hash either.
- START is read only under tag 1, so an award passes without a start. DEADLINE is read only without fields.
- Other purposes: the text up to the datum is the live program's. Argued from that, not run beyond the cases.

## 2. The 32 cases of UNSAFE-1448-T
| Redeemer | Cases | Why |
|---|---|---|
| `Constr 0 []`; `2 []`; `3 []`; `7 []` | 14; 10; 2; 4 | a refund never looks at the tag. One of the `2 []` is the second lock of a transaction with two |
| `Constr 1 [winner, hash]` | 1 | `Constr tag ex` is then an output's datum hash |
| `Constr 2 [winner, datum]` | 1 | the same with an inline datum |
**coord-f46f26/repair/two/pick-tagex.src has the last two as well**, so its award doesn't prove its own tag. A repair of a refund's tag alone isn't exact.

## 3. More slack on the old start
UNSAFE-1448-T opens the start with O. With FIND-10174's reading, `UNSAFE-floor` is 10,124.67 at 1,448 bits, same 32 wrong: 7 bits and 48.3 of run to spare instead of 17.6 (to 10,173.0). Its named form is 10,101.44, 1,447 bits.

## 4. Where else a tag can be eaten
Bits over the same frame without a tag.
| Place | Bits | Proves | File, price |
|---|---|---|---|
| What the path is given (live; or the choices swapped) | +15 | all | ctl, swap 10,173.78 |
| the same with the map's tail falling into `(case tag #chooseList (\ _ DEADLINE))` (9ee18e's question) | +15 | all | p-pk 10,221.93, 1,462, 0 wrong: 29 off the address, 29 on the choice |
| Refund returns it | +18 | a refund | UNSAFE-ret 10,219.54, 2 wrong; ret-outer 6; ret-miss 4; ret-both 1 |
| the same, winner's hash by `(case CRED #dropList)`, tag in both payment slots | +33 | all | ret-kdrop 10,318.79, 0 wrong |
| each path its own half, e-sign's frame | +38 | all | p-halves 10,346.06, 0 wrong |
| tag as index into [redeemers, deadline], `[#headList [#dropList tag [#mkCons SIGNATURE dl]]]` | +70 | all | p-index 10,603.21, 0 wrong. Both paths then unwrap their own Data |
| chosen where the start is read, `(case [#unConstrData bnd] (case tag . .))` | +43 | all | bnd 10,382.75, 0 wrong. The award has to throw away tag and fields of the bound |
| Eaten where it falls, `(case REDEEMER #dropList)` | **-5** | nothing | UNSAFE-drop 10,082.46, 1,443, 300 wrong |
| a refund gets #headList as a function under tag 1 | +32 | all | fun 10,312.70, 0 wrong |
| path by tag, refund returns its fields; or #nullList | +36; +55 | all | fs-last 10,314.46; null 10,416.46, 0 wrong |
| the tag picks both whole sides | +14 | all but a refund's fields | UNSAFE-whole 10,202.81, **1,461** bits, 212 wrong. The 1,453 I was given is a miscount: START and DEADLINE need their own two applications |
| no field gives the tag, and it picks the refund; the same inside O (13 bits, no steps) | +39; +12 | a refund and its fields | UNSAFE-pick 10,321.44, 6 wrong; UNSAFE-otag 10,230.98, 10 wrong |
| whole redeemer against the `True` in `closed` | +41 | a refund and its fields | UNSAFE-true 10,478.77, 10 wrong |
| tag picks the bare builtin, both paths feed it the same arguments | - | all | UNSAFE-p-bare 10,268.52, 1,466. **Pays with two redeemers when the deadline is 0** |
| the same with the poster's key fed in | - | not tag 0 without fields, two redeemers | UNSAFE-p-tail 10,421.29, 2 wrong |
| start less deadline, `< tag`: the only 1 I found on a refund | - | one-sided | UNSAFE-minus 10,454.27, 23 wrong |

**The 14,046 cases miss UNSAFE-p-bare's hole.** I made the case by hand: the scored award with deadline 0 and a second redeemer; the reference refuses, p-bare lets it out. two-a, two-b and two-t refuse it. The case set needs it. (Its one listed wrong case is a datum whose deadline isn't a number.)

By count only:
| Idea | Bits | Why it loses |
|---|---|---|
| index into the datum's own list | about +80 | the list has to be named beside the key |
| index into [redeemer, info], or tag inside `[#dropList 6 tx]` | +35 or more | both paths need the info, and the signers at one place |
| `#dropList` by the time | - | right even when equal (start less deadline, one-entry list), but charges by the millisecond |
| award's and refund's halves of the comparison each chosen, as `(case tag #equalsData #lessThanEqualsInteger)` | +24 on two-a | the first argument needs a choice of its own |
| own input as the only one at a script (one redeemer means one script input), so the reference isn't needed | +26 on two-a, with O by #dropList | the address has to be opened to its credential; value and tag both named |

## 5. The 3 bits
two-a's last expression: signature 61, start 67, deadline 46, winner test 27, one redeemer 36 (and the map's lambda and application, 8), two choices 46, the comparison and joins the rest. I found nothing 3 bits shorter that keeps the run:
- one redeemer: by a test of its own it's +8; `#tailList` for `case` +13; on the winner instead of the address about +20.
- `[#equalsData cre]` now stands twice (signature and tag 0). Named it's +5; a third use would make it -10.
- `(\ _ #headList)` has three uses here, so naming costs +6.
- O by #dropList is -5, but our own reference then costs about 29.

## Not checked
verify.sh, batch budgets, the full check and the judge on any file; the counted rows. No search was run.
