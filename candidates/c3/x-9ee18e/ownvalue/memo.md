# Escrow: the own value and the payment (agent ownvalue, session 9ee18e, 31 December 2026)

**No find.** Nothing right is under 10,173.78: the nearest right program built here is `a1.src`/`a2.src`, 10,343.86 (1,483 bits), and it lands on c05188's fe2-n5 to the bit.
**Two cheap wrong ones for the repair tool:** `UNSAFE-n4.src`, 10,121.14, 1,455 bits, one hole (it refuses awards with a start time), and `UNSAFE-n1.src`, 9,991.98, 1,436 bits, two holes. By hand I found no repair that fits.

## Built (check.sh, 14,046 cases; run = price less 44 a byte)
| File | Price | Bits | Wrong | Structure | Part to blame |
|---|---|---|---|---|---|
| ctl / n9c | 10,173.78 / 10,194.55 | 1,463 / 1,462 | 0 | controls: live, and live with N = `(\ _ #headList)` named | |
| a1 | 10,343.86 | 1,483 | 0 | joint search: the outputs' search inside the input's test, every test a bool, c05188's shorter search. The outer search hands over the winner's key | `[(\ _ true) INNER]`, 19 bits |
| a2 | 10,343.86 | 1,483 | 0 | the same, poster test in the hit; the same as fe2-n5 | `true` and the thrown-away outer result |
| b1 | 10,489.45 | 1,509 | 0 | as a1, but the hit's `true` is the one-redeemer proof (`#nullList` on the map's tail) | the map needs a name, two lambdas, and the last case its own true |
| c1 | 10,509.83 | 1,499 | 0 | the search hands over the element; `[N x]` turns an unwanted result into #headList, 16 bits | the signature: its list needs a name, +36. Payment +16, own lookup only -15 |
| k1 | 10,576.70 | 1,532 | 0 | search by a key (equality inside it), own loop for the input, knot shared | the second loop |
| e1 | 10,886.71 | 1,575 | 0 | every search answers `true` and is asked by `case` | signature, and the key's list |
| h1 | 10,936.02 | 1,577 | 0 | own reference from the redeemers map's only entry | the way to it, and the map's name |
| n2 | 10,526.65 | 1,521 | 0 | lower bound opened once, its field list named | +58 over n9 |
| UNSAFE-l1 | 10,556.36 | 1,482 | 0 | own input looked up at once, on both paths | +20 and the refund's run. Marked unsafe because every refund in a batch then walks the inputs, which ours.ak doesn't: budget not tested |
| UNSAFE-g1 | 10,827.66 | 1,559 | 6 | payment tested in two parts, address and rest | both sides built; the key's tag isn't proved any more |
| f1 | 10,255.95 | 1,459 | 0 | `F = [O (\ h _ h)]`, first field through the opener, for credential and start: 44 bits to define | -4 bits, +82 run |
| **UNSAFE-n1** | 9,991.98 | 1,436 | 182 | payment's last two fields = the lower bound's whole field list | below |
| UNSAFE-n3 | 10,026.21 | 1,432 | 182 | live, datum slot = the bound's kind | below |
| **UNSAFE-n4** | 10,121.14 | 1,455 | 131 | n3 with `(case ex error ..)`: nothing after the winner is proved | below |
`gen.py`, `gen2.py`, `gen3.py` write them.

## The cheap wrong family
Without a start the lower bound is `Constr 0 [Constr 0 [], Constr 1 []]`, and those fields are exactly [no datum, no script]. The scored award has no start, so the payment's tail comes for nothing.
- Hole 1: an award with a start is refused (131 cases; ours.ak never reads the time on an award). The bound's kind is then `Constr 1 [time]`. Fix sits in the datum slot (`bnd` in n3 and n4, head of `lf` in n1).
- Hole 2 (n1, n3): `Constr 0 [winner, extra]` is let out (51 cases), because `ex` isn't used. Fix: anything that fails unless `ex` is [].
- Room: n1 1,439 bits with 181 more run, 1,447 with 137, 1,455 with 93, 1,463 with 49. n4: 52 of run at 1,455, 8 at 1,463.
- The known repair, `[#constrData kt ex]`, closes both holes at once for 43 bits against 12 for `bnd`: that is the live program. So a repair must give `Constr 0 []` in under 35 bits with `ex` proved, or under 12 + 8. I know no field that always holds `Constr 0 []`: the upper bound's flag is False only with a finite end, an output's datum and the staking part are the payer's choice.

## The facts asked for
**What the reference compares:** the first input whose reference is ours; its output's second field; an output equal to `Constr 0 [winner, value, no datum, None]`. So V is needed whole, and only V.
**Our value elsewhere:** only in the inputs. Fee, mint and the other values give it at best as a sum; a spent input can't be a reference input as well.
**Our input by something other than the reference:**
| By | Exact? |
|---|---|
| the only script input (an award has one redeemer) | no: a native script's input has a script credential and no redeemer |
| the only input with our datum | no: anybody can copy the datum, also to a wallet |
| our script's hash | exact on an award, but it isn't in hand |
| place in the list | no |
| the map's only entry, `Constr 1 [own]` | exact on an award, h1 |
Two of these locks in one transaction: an award needs one redeemer, so all of the above leaves double satisfaction as it is.
**Whole records:** the input holds the script's address and the output's script, neither in hand, so it can't be built. The output can, and is.

## Why a bool lookup doesn't pay (argument, checked against a1)
With bool tests the only thing known after the search is that our input exists, which a spend already proves. So the value must be used inside the test. From n9: search -3; `(constr 1 res)` out, `[#headList res]` in, +5; the inner search's result turned into true, +19. In all +21, and a1 is n9 + 21. A win needs 1,455: 28 bits less than a1. So c05188's 3 bits aren't reachable this way unless the inner search's result is itself the bool, and then the signature pays for it (e1).

## By count only
| Structure | Bits against live |
|---|---|
| search returns the list from the hit on, `[#mkCons h t]` | +16 in the search, +18 a use for two uses, before the signature |
| search as a right fold, step gets element and accumulated answer | about +93, and always walks to the end |
| input search with a hit that swallows the inner result, `(constr 1 INNER)` | -5 on a1, but the rest of the list stays on the stack before it; no hit branch serves both kinds |
| outputs outside, inputs inside, inner search answering true or false | as e1 or worse: signature +66 |
| own input by its credential's tag | dearer than the equality, and wrong |
| `(data ..)` for no datum | 50 or more against 43 |
| #dropList by the redeemer's tag on [redeemer, info] | proves the tag, but costs 31 against 15 now |

## New against the memos
The bound's field list as payment tail (e1-blind had only its last cell); `F` through the opener at 44 bits (the memos count 64); `[N x]` as "ignore x, give #headList", 16 bits; the reason a bool lookup costs 21.

## Not checked
verify.sh, full check, batch budgets, other purposes: nothing right came within 100. No search or repair was run. The counts are by hand. Exactness of a1 to n2 rests on the quick check.
What the wrong cases are is reasoned, not listed one by one: n4's extra check removes all 51 let out, so those are the extra field; that its 131 refusals are all awards with a start, and that g1's 6 are script winners, I read from the programs.
