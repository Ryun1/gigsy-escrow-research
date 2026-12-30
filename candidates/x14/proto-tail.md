
## Splitting and joining helpers

- **Two `search`es for good:** a second one costs at least 170 + 8 bits; all three callers' glue together is 135 to 139, so no split of callers can pay. Built elsewhere: 12,159 with nobody moved, 11,286 for a shared loop taking the hit (`x0/try/ident/1-*.src`).
- **One helper out of the other, or a shared part:** naming any repeated piece of code costs +4 at best (`[s s]`), then +6, +8, +25. Region searches inside `search` with `open` in scope (15 of 15 regions, 12 to 62 bits, and 8 of 8 with one kept part to 44) and inside `open` with `search` in scope (7 of 7) found nothing cheaper.
- **Miss and recursion:** 557 one-edit variants of `search` at the signers, to +12 bits: only `empty-unit`, `miss-unit` (+11 each) and an unused parameter (+4, then +12 a caller) work. Self passed, list branch and caller-tied knot: `branch`, `branch-self`, `list`, `knot-test` above, and inbox/Q60-*.md.
- **`open`, one edit away:** 356 variants tried on the input test; the best that works is +11 (`unit` in the empty branch).

## Identity hit (Q109, W23)

Not rerun here at the coordinator's word: inbox/Q109-w23.md, sections 2 and 5, best whole contract 11,181 (`candidates/w23/e.src`). As a control from outside this tool, I searched its inputs caller on e.src with the wider region, in two holes: the value's place needs 70 bits (nothing at 69 or less), the call 32 + 16 for opening the item = 48. **118 against snap5's 113: +5, as W23 counted.** In snap5's own nesting the same convention stays at +19 in each of the three forms found (test answers `constr 1 res`, the output's fields, or the value), so the 14 bits come from putting the award inside the input test, not from the call. Not reached: both places in one region (complete to 54 of the 74 bits it would need).

## Rows that 14 bits off the inputs would bring to today's level

The three `given-k` and `cps` are now finished or bounded well over. Even with +5 for inputs, `given-k` stays at 1 + 19 + 19 + 5 = +44. That leaves `miss-unit` and `empty-unit` (+11): their inputs were searched again with wider regions, see the c10 and wider table below.

| Row | Inputs region | Result |
|---|---|---|
| miss-unit, empty-unit | the call and all that's round it, `open` free, test kept | least is today's 71; nothing to 63. To win they need 60 or less |
| the same | what the test answers | 26, as today (`constr 1 res`); no other form to 56 bits |
| the same | the whole test, call kept | nothing to 71 of today's 111: open from there |

## The same on c10 (`x0/try/c10.src`, 11,047 built; `UNSAFE-10937-*` not run)

c10's signers and inputs regions are the same code as snap5's; the outputs caller has the tag in scope and takes the key hash by `#dropList`. All numbers against c10's own 1,509 bits.

| Protocol | Signers | Outputs | Inputs | Total | Built |
|---|---|---|---|---|---|
| today's | +0 | +0 | +0 | +0 | 11,047 |
| miss-unit, empty-unit | +0 | +0 | +0 | +11 | 11,135, exact |
| knot-test | +0 | +0 | +0 | +33 | 11,323, exact |
| K-headList | +22 | +15 | +13 | +54 | no |
| id | +19 | +19 | +19 | +58 | no |
| given-k (three orders) | +19 | over +4 | +19 | at least +44 | no |
| given-h | +23 | over +4 | +23 | at least +67 for this test | no |
| cps | over +24 | over +4 | over +16 | at least +33 | no |
| the 43 other hits that take the item | as on snap5 (same code): over +26 | dropList +0, the rest +21 or more | not rerun | helper and outputs alone: +16 or more; dropList at least +27 by its signers | no |

The tag comes free on c10 only from the redeemer, not from a helper, and the two 10,937 files already have it at hand; what they lack is the check of it (15 to 17 bits), which no convention here supplies. So none was tried on them.

## A new `search` and a new `open` together

Only the inputs caller uses both, so elsewhere a pair costs the sum of its parts. 14 `search` protocols x 13 `open` protocols on the inputs caller (today 87 bits round the test's body): nothing at 53 bits or less in 181 of 182, one cut short. With what the helpers and other callers already cost, a pair has to come in at 53 or less to reach 11,038, except `miss-unit` or `empty-unit` with `drop-k` (58 or less) or with `dblown` (74 or less); those four are complete to 55 only. **This region has no passing control:** the searcher runs out of table room at 63 bits and so can't find today's own 87 in it. Read the pair rows as weak evidence.

## Built programs

All exact in fast.sh (0 of 143,416 wrong) unless marked; `candidates/w20/batch.py` gives 511 refunds in both columns for every one (340 needed). "Structure" = the nesting or order of the checks, against snap5.

| File in best/ | Price | Bits | Steps | Helper change | Structure |
|---|---|---|---|---|---|
| (cA.src, cK.src: the controls) | 11,038 | 1511 | 281.8 | none | the same |
| swept-p-empty-unit-3 | 11,082 | 1516 | 281.8 | `search` with a written-out `error` for the empty list | the same |
| swept-side-sec-0 (and -1, -2) | 11,103 | 1519 | 284.8 | `\_ #headList` named; binding order from the sweep | the same |
| open-unit | 11,126 | 1522 | 281.8 | `open` with unit in the empty branch | the same |
| p-empty-unit, p-miss-unit | 11,126 | 1522 | 281.8 | `search` answers unit | the same |
| c-empty-unit, c-miss-unit | 11,135 | 1520 | 281.8 | the same, on c10 | c10's |
| side-double | 11,145 | 1519 | 290.8 | `\k [open [open k]]` added | the same |
| side-sec | 11,147 | 1523 | 284.8 | `\_ #headList` named | the same |
| side-second | 11,191 | 1530 | 284.8 | `[open (\_ #headList)]` named | the same |
| side-first | 11,253 | 1531 | 294.8 | first field named | the same |
| side-sec-double | 11,254 | 1531 | 293.8 | two added | the same |
| c-knot-test / p-knot-test | 11,323 / 11,358 | 1542 / 1544 | 295.5 | recursion inside | c10's / the same |
| p-K-headList | 11,409 | 1563 | 290.8 | hit drops an argument | the same |
| p-id | 11,453 | 1575 | 290.8 | hit is the identity | the same |
| UNSAFE-q-miss-last, UNSAFE-c-miss-last | - | 1535 / 1533 | - | refuse valid awards (4,314 wrong) | - |

None of the first six (open-unit and the five side-*) differs from snap5 in structure, only in a helper and the calls to it.

Region searches on them (open-unit, p-empty-unit, side-double, side-sec, and W23's e.src): all regions of 12 to 48 bits complete. With one kept part, to 36 bits complete on the first four, to 50 bits 154 to 160 of 175 to 191 complete. With two kept parts to 40 bits, 120 to 136 of 128 to 145. Whole regions of 48 to 70 bits: 1 to 3 of 3 to 5. They led back to 11,038 from open-unit and p-empty-unit, never under it, and found nothing cheaper on side-double and e.src.
