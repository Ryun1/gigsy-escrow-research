# Escrow: the search W and the opener O as a pair (session c05188, e-wo, 31 December 2026)

**No find.** Nothing right is under 10,173.78 (1,463 bits, run 2,033.8). The new forms of W and O either tie or cost at least 20 bits more.
Measured = `check.sh escrow`, 14,046 cases. Counted = by hand, not built. Run is the average over the two scored paths, in lovelace, as a change from the live program; bits too.
No verify.sh, no full check, no search.

## Built (`build.py` writes them all)
| File | Price | Bits | Run | Wrong | Idea | Why it loses |
|---|---|---|---|---|---|---|
| ctl, n9 | 10,173.78, 10,194.55 | 0, -1 | 0, +20.8 | 0 | controls; n9 has N = `(\ _ #headList)` named | |
| left | 10,173.78 | 0 | 0 | 0 | info's leftover [] stays on the stack and is dropped after the datum | moves the lambda |
| selflast | 10,173.78 | 0 | 0 | 0 | knot `[(\ p [(case L p) p]) (\ h t s ..)]` | same size, same steps |
| knot | 10,326.55 | +20 | +20.8 | 0 | `(\ p [p p])` named, shared by the knot and the loop | `[U s]` is no shorter than `[s s]` (28 each), so only one use pays |
| fee2 | 10,363.63 | +26 | +13.8 | 0 | outputs come off the stack, the hit gives the fee, N eats it and takes the key | tx has to be opened twice to reach the outputs, 44 against 37, and N costs 19 |
| fee2-n | 10,384.40 | +25 | +34.6 | 0 | the same, N named | |
| opens | 10,970.80 | +102 | +225 | 0 | W holds the equality and gets an opener; every element comes with the list its hit needs (signature: rest of tx; payment: the key's fields; input: its own fields), so misses and hits are uniform | C = `(\ l k x [k x l])` is 64 to define, and both lists need names |
| UNSAFE-w1 | 10,175.79 | -18 | +90 | 589 refused | the same without the list | a missed input leaves its fields. Dearer than the live program even while wrong, so a repair would have to be free and faster too; the cheapest of the seven known costs 58 bits (w3-0d26ba) |
| UNSAFE-unit | 10,173.78 | -1 | 0 | 589 refused | `unit` for `false` as the input test's miss | our evaluators refuse a `case` on unit with two branches |
| UNSAFE-fee, UNSAFE-fee-n | - | +4, +3 | - | 1,133 refused | my first form of fee2 | gives W a list instead of the outputs: a slip, not an idea |

## Built by others, same questions
| Idea | Bits | Run | Where |
|---|---|---|---|
| W with plain bools, `(\ s h (case [test h] (\ t (case t [s s])) N))` | +20 | +38.1 | ownvalue/a1 |
| the hit is the element itself | +36 | +116.0 | ownvalue/c1 |
| equality inside W, own loop for the input, knot shared | +69 | +6.9 | ownvalue/k1 |
| hits answer `true` | +112 | +96.9 | ownvalue/e1 |
| "first field" through O | -4 | +82.2 | ownvalue/f1 |

## By count only (none within 60 lovelace)
Steps are rough, for the parts that change; award / refund.
| Idea | Bits | Steps | Why |
|---|---|---|---|
| knot tied once, at the let; callers open their list | +50 | about -12 / 0, +2 a round | #unListData at three calls, and signers need a name |
| W recursing on itself without `\ p`, callers write `[W W ..]`, list wrapped again by #listData | +41 | more each round | -7 in W, +16 at each of three calls |
| W given a list whose head is the raw list | +55 or more | +6 / 0 | signature -6, but W +22, the fee to eat +4 net, inputs need `[#mkCons ins tx]`; the rest then lies under the input's hit, so it's still wrong at +55 |
| W given the key, `[#equalsData x]` once | -15 for two uses, input unserved | | the input needs "first field equals", which is k1 or UNSAFE-w1 |
| hit = `[#mkCons h]`, the caller picks | +67 | +8 / +4 | +12 in W, +18 a use |
| hit = `#tailList`, so the award ends in it | +76 | +10 / +5 | the signature then has to fetch the redeemers itself, +36; the key's fields need a name, +36 |
| hit = unit, asked by `case` | +57, input unserved | | signature +41, payment +21, W -5 |
| signature with a dummy, so every hit can be N | +33 | +4 / +4 | +36 for the signature against -3 in W |
| second opener that drops its record's leftover | +48 | +3 a use | 64 to define, 4 saved at each of four uses |
| opener with its arguments turned, `[O x K]` | +16 a chained use | +2 a use | `[O [O K]]` works only with K first |
| opener without the inner `case`, `(\ k x (case [#unConstrData x] (\ _ k)))` | -22, then +22 a use that names head and tail | | seven such uses |
| two openings in one as D, needs a fourth use | +8 | | the only fourth place is winner, credential, key: that loses the key's tag, which proves it isn't a script |
| last `case` with one branch | -5 | | the refund turns round for nothing (`<=` the other way); the award can't, its good answer is the empty list |

**O's nine calls.** Context, transaction, info, `Some`, datum, range, bound: seven, both paths. Input and output: two, award only. Each record is needed and isn't on the stack in any other form. By hand instead of by O costs 42 to 47 bits and saves 9 to 21 of run (4 to 10 on the input) (e-rows).

## What fits `constr 1 res`
The hit must take its list from the test for the input, and from the stack for the other two. `#headList` with all three names taken (`\ s h t`) does that at 15 bits. Anything that leaves `t` on the stack puts it between `res` and the hit, or before the waiting list. So the bool form and `constr 1 res` can't be combined.
**What the bool form is worth:** 3 bits in W with N named, 4 with n9's own bit, at +20.8 run: 1,459 bits if a bool lookup cost nothing extra. It costs 21 now. To win, a lookup would have to be 4 bits *shorter* than today's `constr 1` one, with under 23.2 more run.

## What would have to change
- 8 bits at under 44 of run. No row here or in e-rows has fewer bits and little run: n9 -1 / +20.8, f1 -4 / +82, #sndPair opener -3 / +97.
- UNSAFE-w1 is the only large saving in the pair (18 bits), and its opener calls on plain items eat it.
- I think the pair is at its floor for this frame. That's an argument from these counts, not a proof.

## Not checked
verify.sh, batch budgets, other purposes for every file. The counted table. Whether the ledger agrees with our evaluators on `case` over unit with two branches (it only matters for 1 bit).
