# The escrow's pieces, for a search that changes several places at once (c05188, 1 January 2027)

Numbers marked (m) are measured on d6b by e-one/cells.py or e-joins/parts.py with fractions/price.py; (a) is an argument from hand work or a search, not a proof. Run is award / refund; the price takes their average. A bit is 5.5, a machine step 6.92, sizes count in whole bytes: 1,447, 1,455, 1,463.

**Targets:** under 10,173.00. That's 1,463 bits with average run up to 2,033.0; 1,455 with up to 2,077; 1,447 with up to 2,121.
| Program | Bits | Run | Price |
|---|---|---|---|
| live, escrow/best-10174.src | 1,463 | 2,662.6 / 1,405.0 | 10,173.78 |
| e-pairs/d6b.src | 1,460 | 2,662.6 / 1,421.4 | 10,182.00 |
| e-tag/two-a.src | 1,458 | average 2,069.7 | 10,209.74 |

## d6b, every bit given to one job (m; the sum is exact)
| Job | Bits | Award / refund | Shortest known elsewhere |
|---|---|---|---|
| version and frame of the encoding | 24 | | |
| W and O themselves | 272 (their run is with whoever calls them) | | no shorter pair that pays (a, e-wo) |
| opening context, transaction, datum, redeemer, range | 338 | 924 / 924 | least for any order with O alone (a, e-fetch's planner) |
| signature | 65 | 279 / 279 | 65 |
| tag and fields | 46 | 42 / 28 | |
| one redeemer | 41 | 53 / 31 | 36 for the whole proof on the same frame, w-address-pick (1,458 bits in all, +55.5 run) |
| winner isn't the poster | 23 | 94 / 0 | 23 (a, e-pairs) |
| deadline and start | 133 | 0 / 146 | 125 inside range-arg's opener, which costs 16 elsewhere |
| payment | 502 | 1,257 / 0 | award branch 524 bits against d6b's 525 (a, e-pay's planner, finished to 12 bits) |
| end | 16 | 14 / 14 | |

## Terms by themselves (m)
| Term | Bits | Run where it's used |
|---|---|---|
| `[W [#equalsData cre]]` on the signers | 61 | 272.1 on both |
| start as a number, `[#unIData (case [#unConstrData bnd] (\ _ #headList))]` | 67 | 77.1 |
| start as Data | 52 | 59.9 |
| winner's credential as Data | 52 | 59.9 |
| winner's key with the whole payment round it | 498 | 1,250.4 |
| a name: tag, O, W | 12 | 6.9 |

**Both facts "tag fits the path" and "one redeemer" together:** floor program x-9ee18e/oneredeemer/UNSAFE-base-no-tag-no-single.src, 1,407 bits, 2,609.7 / 1,391.0. Room 48 bits at 76.6 of average run, or 56 at 32.6. Live uses 56 and 33.4, d6b 53 and 41.6, two-a 51 and 69.3.

## What's already searched
- The last step alone, by price: e-joins/memo.md section 2 (known parts complete, several new ones cut off) and its cuts in section 3.
- One place at a time round d6b, 900 variants: BLOCKS.md. Known rows in every combination: e-pick/memo.md.
- So what's new is two or more places together: last step with the signature's hit, with the payment's slots (datum tag, datum's fields, own tag), or with what O hands on (`ex`, `closed`, `nil`, `dl`).

## Cases and traps
- 45 small cases that separate the known wrong programs: at the head of e-joins/pj.cpp, in its own value format. Final word: check.sh (17,418), then coord-f46f26/deadline/extra_field.py and sweep.py.
- A start may be missing (then the bound is `Constr 0 []`), the datum may have a third field, the datum's own tag may be anything, an award may have any time range, a deadline may be 0 or below, tag 2 and up must be refused, and the redeemers' map may have more entries.
- `[O (\ _ #headList) x]` is the second field, `(case [#unConstrData x] (\ _ #headList))` the first.
