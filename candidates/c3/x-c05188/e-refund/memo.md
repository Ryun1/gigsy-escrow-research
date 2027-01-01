# Escrow: the refund (session c05188, e-refund, 31 December 2026)

**No find.** best-10174 (10,173.78, 1,463 bits) stands. The only idea that makes the program much shorter compares the two dates as bytes: 1,435 bits, but 47.2 dearer, and wrong for a deadline below zero.

`gen.py` writes and prices every file here. Right ones went through check.sh: 0 wrong of 14,046. "Run" is award / refund (control 2,662.6 / 1,405.0), prices are averages. No verify.sh, no full check, no search.

## Built
| File | Bits | Run | Price | Idea | Lacks |
|---|---|---|---|---|---|
| **UNSAFE-ser** | 1,435 | 2,662.6 / 1,763.3 | 10,220.97 | the bound whole against `Constr tag [deadline]`, both through #serialiseData, #lessThanByteString | 4 bits and 3.2 of run, or 12 bits with 40.8 to spend; and negative deadlines |
| through-opener | 1,463 | 2,662.6 / 1,466.4 | 10,204.48 | start by O (known, 10,205's way) | 30.7 of run |
| map-eaten-inside | 1,467 | 2,683.4 / 1,466.4 | 10,258.86 | tag 1 is `[O (\ s _ _ ..)]`: the bound comes as an argument, the map is thrown away inside | 4 bits and 41.1 |
| hands-head-named | 1,475 | 2,683.4 / 1,446.5 | 10,292.94 | next line with N named, five uses | 20 bits with 12.8 to spend |
| hands-head | 1,480 | 2,662.6 / 1,418.8 | 10,312.70 | tag 1's branch is only `(\ _ #headList)`: the refund gets a #headList, reads both dates with it, and the tag is proved because a map can't be applied | 17 bits |
| turned | 1,483 | 2,662.6 / 1,425.7 | 10,316.17 | deadline under the tag, start in the path | 20 bits |
| hands-reader | 1,485 | 2,662.6 / 1,467.3 | 10,336.94 | tag 1 gives "first of a list, as a number", used on both | 22 |
| fields-first | 1,483 | 2,707.8 / 1,425.7 | 10,338.75 | the bound's field list opened on both paths, its head read by the refund | 20 |
| reader-named | 1,485 | 2,683.4 / 1,467.3 | 10,347.32 | the same reader named outside | 22 |
| open-filler | 1,488 | 2,783.9 / 1,445.6 | 10,430.75 | start opened on both paths, the opener hands on two fillers if there's none | 25 |
| sig-reads | 1,520 | 2,724.9 / 1,417.9 | 10,563.40 | the signature's own #headList reads the start | 57 |
| subtract | 1,549 | 2,662.6 / 1,474.7 | 10,692.64 | sign of the difference | 86 |
| value-first | 1,563 | 2,745.7 / 1,467.3 | 10,818.48 | the tag's branch takes the path as its argument | 100 |
| UNSAFE-drop | 1,518 | 2,662.6 / 9,939.1 | 14,748.86 | start less deadline as a drop count, empty = good. Strict, but pays 1,957 cpu a millisecond; late refunds run out of budget | dead |
| UNSAFE-start-open | 1,443 | - | - | start opened on both paths by a third O. Refuses an award without a start, and the scored award has none | a repair of 12 bits; the cheapest found is 40 (fields-first) |

(`tmp.src` is an older copy of `hands-head-lit.src`, the two-literal form of hands-head.)

## By hand only
| Idea | Bits against now | Why it loses |
|---|---|---|
| bound compared whole with #equalsData | - | says equal, not later |
| byte order of the two field lists, or of bound and `[deadline]` | -44 | the first bytes differ (d8.. and 9f), so the answer is always the same |
| byte order of the whole range | +60 or more | three records to build, and at an equal start the bytes after it decide |
| byte order of the bare numbers | 0 | #serialiseData where #unIData was, so only dearer |
| difference as a `case` number | - | a large number has no branch, so one side of the answer is a refusal for all useful values |
| deadline as what a search waits for: W over the bound's fields | +60 | W wants a list still as Data, the fields aren't; and W has to end in #headList |
| refund as an award with other data | +0 at best | the two dates still have to be read (about 120 of its 132 bits); only the two choices, 38 bits, could go, and they prove tag and fields |
| opener's depth chosen by the path (`[O [O (case fs A R)]]`) | +50 | the signature is needed in both branches |
| third opening on "bound or another record, by the tag" | the old `(case tag red low)`, 43 bits | known, best-10289 |
| no third branch in O, `(case fs k k)` | +13 on UNSAFE-start-open | with the two [] behind the stack it serves an award without a start, but then not one with a start |
| the two leftover [] eaten by the refund's end | 0 | V3 wants unit, no list builtin gives it; `(\ _ _ unit)` is what it costs now |
| deadline as field `tag` of the datum: tag proved by the read | +31 and the datum's list named | the head is already taken off when the list gets a name |
| deadline as the datum's second field by N, as its fifth use | +42 | the poster's key is read twice |
| `Constr 1 []` compared whole | +60 | fields empty and tag 1 are both proved now for nothing |
| 6 as something in hand | - | no value on either path is 6; tag needs a second drop (+31) |
| range shut, each path opens it | +60 | r1, e-rows |

## What it means
- Byte order was checked against numbers on 20 pairs (`neg.py`). It's right for every number from 0 up, also past 2^64, and strict. It puts every negative number above every start. It takes an infinite start, which the ledger never makes; no start is refused.
- UNSAFE-ser passes all 6,002 of the judge's own cases: none has a negative deadline. **That isn't exactness**: ours.ak lets such a poster have the refund, `rules.js` accepts any whole number as a deadline, and here the money couldn't be taken back.
- check.sh can't run #serialiseData (the tool lacks it). Our 14,046 cases do hold negative numbers; UNSAFE-ser wasn't run on them.
- #serialiseData is the whole loss: its two calls add most of 358 to a refund.
- With bound and deadline list in hand, a refund's own text is 132 bits: comparison and two #unIData 45, reading the deadline 31, reading the start 52, dropping the map 4. Only byte order gets under any of these.
- The refund's slack against its bits can't be spent, because nothing of the award's is computed for the refund: what's shared (context, datum, range, signature) the award needs as well, apart from the bound's name and the deadline's list, which come free with the opener.

## What would have to change
A way to order two pieces of Data without opening them that costs under about 160 a call (#serialiseData: 208) and gets negatives right, or a repair of UNSAFE-start-open at 12 bits or less.

## Not checked
verify.sh, batch budgets, other purposes for every file. The second table is by hand. No machine search on any of these layouts, hands-head and UNSAFE-start-open included.
